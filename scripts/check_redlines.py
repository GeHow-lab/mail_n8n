#!/usr/bin/env python3
"""红线自检：机器检查 plan.md 第 4.3 节的第 1、2、4 条。

用法：
    python3 scripts/check_redlines.py [仓库根目录] [--ids .local/n8n_ids.json]
        提交前模式（默认）。查：
          1) 暂存区（git 索引）里每个条目的内容和路径名——这就是下一次提交会写进去的东西
             （所有合并冲突阶段都查；符号链接查它记的目标路径）；
          2) 磁盘上和暂存区不同的已跟踪文件（改了还没暂存的）；
          3) 磁盘上未跟踪、未被 .gitignore 忽略的新文件（内容和路径名）；
          4) HEAD 能到的全部提交的说明和作者、提交者行（只查 R2）。

    python3 scripts/check_redlines.py [仓库根目录] --range main..HEAD
        阶段复核模式。不按 diff 挑文件，而是查这段范围里新出现的全部 git 对象：
          `git rev-list --objects --no-object-names <范围>` 列出从范围终点能到、从起点到不了的
          全部提交、目录（tree）和文件内容（blob），然后
          - 每个新 blob 读出内容逐个检查（普通文件、符号链接的目标路径都是 blob）；
          - 每个新目录逐条检查里面的文件名和子目录名；
          - 每个新提交检查说明和作者、提交者行（只查 R2）。
          报错位置是包含这个 blob 的一个提交和路径（按提交从旧到新找到的第一处）。
        这样合并提交里才出现的内容、类型变化（符号链接换成普通文件）、改名、删了又加、
        被后来的提交盖掉的内容，只要进过这段历史的某个提交，就都在检查范围里，
        不依赖 diff 的筛选条件。`--range HEAD` 查 HEAD 的全部历史，`--range=--all` 查所有引用。

检查内容（每份内容都看几种"视图"：原文；有 NUL 字节时去掉 NUL 后的文本（抓 UTF-16 之类）；
能解析成 JSON 时所有键和字符串值解码后的文本（抓 \\u 转义）；以上各自再做 URL 解码、
HTML 实体解码、Unicode NFKC 规范化、去掉零宽字符之后的文本。二进制、非 UTF-8 文件也查，不跳过）：
  R1 邮箱域名：出现的邮箱地址，域名只能正好是 example.com / example.org / example.net
     （子域名也算违规）。路径名也查。提交说明和作者行不查 R1（见 evidence/S0/selftest.md）。
  R2 实例信息：不能出现白名单 .local/n8n_ids.json 里的任何 ID 和实例主机名（不分大小写），
     也不能出现任何 *.app.n8n.cloud 主机名。白名单缺失时报错（加 --allow-missing-ids 降为警告）。
     另外，不在白名单里、但像 n8n ID 的片段也报错：单独成词的 16 位字母数字，同时含数字、大写、小写
     （启发式，n8n 的随机 ID 约 94% 满足；拦的是线索台之类别的对象的 ID 被误贴进来）。
     Git LFS 指针也报错（真实内容不在仓库对象里，查不到）。
  R4（和 R2 的字段检查）工作流：workflows/ 下的 .json（扩展名不分大小写）必须是合法的工作流 JSON；
     任何能解析成 JSON 的文件里，凡是带 nodes 列表的对象都当工作流查：
     - 形状按允许名单查（和 sanitize_export.py 的 validate_export 是同一个函数）：顶层、节点、
       凭证、连线、settings 只认列出的字段；数据表引用只认 {__rl: true, mode: name, value: 表名}；
       资源定位器（带 __rl 的对象）只认 dataTableId 和 model 两个参数；
       节点 id 必须是脱敏脚本按节点名算出的值；workflowId 等实例 ID 字段在任何位置都不许出现；
       webhook 路径不能是 UUID；active 必须是 false，不能有发布标记；
     - 节点类型只认允许名单 ALLOWED_NODE_TYPES（全名精确匹配）；名单外的一律报错，
       已知能对外发消息的类型单独说明；允许的节点里操作是 send 一类的也报错；
     - Code 节点的代码里有对外请求的常见写法（helpers、fetch、httpRequest、require、eval 等）报错
       （按关键字抓，只能抓明显的写法）。

只用 Python 标准库，兼容 Python 3.9。
退出码：0 全部通过；1 有违规；3 运行出错（不是 git 仓库、范围写错等）。
输出：每条违规一行  FAIL <规则> <位置>:<行号> <说明>。不打印命中的 ID 本身（位置里的路径也遮掉）。
位置的写法：<路径>（磁盘）、index:<路径>（暂存区）、<提交>:<路径>（范围模式）、
      commit:<提交>（说明）或 commit:<提交>（作者、提交者行）。路径名里的命中在位置后面标"（路径名）"。
"""
import argparse
import html
import json
import os
import re
import subprocess
import sys
from urllib.parse import unquote

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import sanitize_export as rules  # noqa: E402  两个脚本共用一套形状规则

ALLOWED_EMAIL_DOMAINS = ("example.com", "example.org", "example.net")
# 域名部分允许非 ASCII 字母（国际化域名），顶级域只认字母，避免把 pkg@1.2.34 这类版本号当成邮箱
EMAIL_RE = re.compile(r"(?<![\w.+-])([\w.%+-]+)@([\w-]+(?:\.[\w-]+)*\.[^\W\d_]{2,})")
N8N_CLOUD_HOST_RE = re.compile(r"[a-z0-9-]+\.app\.n8n\.cloud", re.IGNORECASE)
LFS_POINTER = b"version https://git-lfs.github.com/spec/"

# 允许出现在工作流里的节点类型（全名精确匹配）。都不能对外发消息。要加新类型：先确认它不能对外发消息，
# 再加进来，并在该阶段的证据里写一句。
ALLOWED_NODE_TYPES = {
    "n8n-nodes-base.manualTrigger",
    "n8n-nodes-base.code",
    "n8n-nodes-base.set",
    "n8n-nodes-base.if",
    "n8n-nodes-base.switch",
    "n8n-nodes-base.merge",
    "n8n-nodes-base.filter",
    "n8n-nodes-base.noOp",
    "n8n-nodes-base.stickyNote",
    "n8n-nodes-base.splitInBatches",
    "n8n-nodes-base.splitOut",
    "n8n-nodes-base.aggregate",
    "n8n-nodes-base.sort",
    "n8n-nodes-base.limit",
    "n8n-nodes-base.removeDuplicates",
    "n8n-nodes-base.summarize",
    "n8n-nodes-base.dateTime",
    "n8n-nodes-base.executionData",
    "n8n-nodes-base.stopAndError",
    "n8n-nodes-base.dataTable",
    "n8n-nodes-base.dataTableTool",
    "n8n-nodes-base.formTrigger",
    "n8n-nodes-base.form",
    "n8n-nodes-base.wait",
    "@n8n/n8n-nodes-langchain.agent",
    "@n8n/n8n-nodes-langchain.lmChatAnthropic",
    "@n8n/n8n-nodes-langchain.outputParserStructured",
    "@n8n/n8n-nodes-langchain.toolThink",
}
# 已知能对外发消息或连第三方收发消息的节点（类型名去掉包前缀、去掉 Tool/Trigger 后缀，小写比较）。
# 只用来给出更明确的说明；名单外的类型不管在不在这里都报错。
MESSAGING_NODE_BASES = {
    "gmail", "emailsend", "sendemail", "emailreadimap", "smtp", "slack", "telegram",
    "discord", "twilio", "whatsapp", "whatsappbusinesscloud", "microsoftteams",
    "microsoftoutlook", "mattermost", "sendgrid", "mailgun", "mailchimp", "mailjet",
    "postmark", "mautic", "rocketchat", "zulip", "matrix", "line", "signal", "pushover",
    "pushbullet", "pushcut", "gotify", "vonage", "messagebird", "plivo", "sms77",
    "facebookgraphapi", "twitter", "linkedin", "reddit", "googlechat", "webex",
    "ciscowebex", "httprequest", "toolhttprequest", "awsses", "awssns", "brevo",
    "sendinblue", "intercom", "freshdesk", "zendesk", "helpscout",
}
SEND_OPERATIONS = {"send", "sendandwait", "sendmessage", "sendemail", "reply", "post"}
CODE_NODE_TYPES = {"n8n-nodes-base.code"}
OUTBOUND_CODE_RE = re.compile(
    r"\bhelpers\b|\bfetch\b|httpRequest|\$http|XMLHttpRequest|WebSocket|\baxios\b|"
    r"\brequire\s*\(|\bimport\s*\(|^\s*import\s|\bfrom\s+\S+\s+import\b|\burllib\b|\brequests\b|"
    r"http\.client|\bsocket\b|\bsmtplib\b|\bpyodide\b|\beval\s*\(|\bFunction\s*\(|\bglobalThis\b|"
    r"\bprocess\.|child_process|\bconstructor\b",
    re.MULTILINE,
)


class GitError(Exception):
    pass


# 不让 refs/replace 换掉对象：查的必须是真正会被推出去的那个对象
GIT_ENV = dict(os.environ, GIT_NO_REPLACE_OBJECTS="1")


def git_bytes(root, *args, stdin=None):
    p = subprocess.run(["git", "-C", root] + list(args), input=stdin, env=GIT_ENV,
                       stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    if p.returncode != 0:
        raise GitError(p.stderr.decode("utf-8", "replace").strip())
    return p.stdout


def git(root, *args, stdin=None):
    return git_bytes(root, *args, stdin=stdin).decode("utf-8", "replace")


# ---------- 白名单 ----------

def load_ids(path):
    with open(path, encoding="utf-8") as f:
        data = json.load(f)
    ids, host = set(), data.get("instance_host")

    def walk(v, key=None):
        if isinstance(v, dict):
            for k, x in v.items():
                walk(x, k)
        elif isinstance(v, list):
            for x in v:
                walk(x, key)
        elif isinstance(v, str) and v and key != "instance_host":
            ids.add(v)

    walk(data)
    return ids, host


# ---------- 文本视图和文本规则 ----------

def json_strings(v, out):
    if isinstance(v, dict):
        for k, x in v.items():
            out.append(str(k))
            json_strings(x, out)
    elif isinstance(v, list):
        for x in v:
            json_strings(x, out)
    elif isinstance(v, str):
        out.append(v)
    return out


_NOT_JSON = object()


def parse_json(text):
    t = text.lstrip("\ufeff \t\r\n")
    if not t or t[0] not in "{[":
        return _NOT_JSON
    try:
        return json.loads(t)
    except ValueError:
        return _NOT_JSON


def decoded_variant(t):
    """URL 解码、HTML 实体解码、Unicode 规范化、去掉零宽字符。"""
    v = t
    if "%" in v:
        v = unquote(v)
    if "&" in v:
        v = html.unescape(v)
    return rules.normalize(v)


def make_views(data, parsed=_NOT_JSON):
    """[(视图名, 文本, 行号是否和原文对得上)]。第一个是原文。"""
    text = data.decode("utf-8", "replace")
    base = [("", text, True)]
    if b"\0" in data:
        base.append(("去掉 NUL 字节后", data.replace(b"\0", b"").decode("utf-8", "replace"), True))
    if parsed is not _NOT_JSON:
        base.append(("JSON 解码后", "\n".join(json_strings(parsed, [])), False))
    views = list(base)
    for label, t, lines_ok in base:
        d = decoded_variant(t)
        if d != t:
            views.append(((label + "再" if label else "") + "解码和 Unicode 规范化后", d, lines_ok))
    return views


def check_views(loc, views, ids, host, fails, emails=True):
    """原文里的命中逐行报；其他视图里只报原文里没有的命中（说明是被编码藏起来的）。"""
    seen = set()
    host_l = host.lower() if host else None
    ids_l = [(i, i.lower()) for i in sorted(ids)]
    ids_lower = {il for _, il in ids_l}

    def show_domain(dom):
        if (host_l and host_l in dom) or N8N_CLOUD_HOST_RE.search(dom) or any(il in dom for _, il in ids_l):
            return "<不打印>"
        return dom

    for vi, (label, text, lines_ok) in enumerate(views):
        note = "（%s才看得出来）" % label if label else ""
        new_keys = set()
        for ln, line in enumerate(text.splitlines(), 1):
            low = line.lower()
            hits = []
            if emails:
                for m in EMAIL_RE.finditer(line):
                    dom = m.group(2).lower()
                    if dom not in ALLOWED_EMAIL_DOMAINS:
                        hits.append((("R1", dom), "R1", "邮箱域名不是 example.com/.org/.net 本身：%s" % show_domain(dom)))
            if host_l and host_l in low:
                hits.append((("R2", "host"), "R2", "出现实例主机名"))
            else:
                for m in N8N_CLOUD_HOST_RE.finditer(line):
                    hits.append((("R2", "cloud", m.group(0).lower()), "R2", "出现 *.app.n8n.cloud 主机名"))
            for i, il in ids_l:
                if il in low:
                    hits.append((("R2", i), "R2", "出现白名单里的 n8n ID（长度 %d）" % len(i)))
            for tkn in rules.id_like_tokens(line):
                if tkn.lower() not in ids_lower:
                    hits.append((("R2", "idlike", tkn), "R2",
                                 "出现像 n8n ID 的 16 位字母数字（同时含数字、大写、小写；不在白名单里也拦）"))
            for key, rule, msg in hits:
                if vi == 0:
                    fails.append((rule, loc, ln, msg))
                    new_keys.add(key)
                elif key not in seen and key not in new_keys:
                    fails.append((rule, loc, ln if lines_ok else 1, msg + note))
                    new_keys.add(key)
        seen |= new_keys


# ---------- 工作流 ----------

def line_of(text, needle):
    if not needle:
        return 1
    i = text.find(needle)
    return text.count("\n", 0, i) + 1 if i >= 0 else 1


def node_base(t):
    base = t.split(".")[-1].lower()
    for suf in ("trigger", "tool"):
        if base.endswith(suf) and base != suf:
            base = base[: -len(suf)]
    return base


def find_workflows(v, out, depth=0):
    """找出 JSON 里所有"带 nodes 列表的对象"（包括连接器原始返回里包着的、数组里的、参数里嵌的）。"""
    if depth > 50:
        return out
    if isinstance(v, dict):
        if isinstance(v.get("nodes"), list):
            out.append(v)
        for x in v.values():
            find_workflows(x, out, depth + 1)
    elif isinstance(v, list):
        for x in v:
            find_workflows(x, out, depth + 1)
    return out


def check_workflow(loc, text, wf, fails):
    for rule, anchor, msg in rules.validate_export(wf):
        fails.append((rule, loc, line_of(text, anchor), msg))
    for n in wf.get("nodes") or []:
        if not isinstance(n, dict):
            continue
        t = n.get("type")
        t = t if isinstance(t, str) else ""
        name = n.get("name") if isinstance(n.get("name"), str) else ""
        ln = line_of(text, '"name": %s' % json.dumps(name, ensure_ascii=False)) if name else 1
        label = "%s（%s）" % (rules.show(name), rules.show(t))
        if t not in ALLOWED_NODE_TYPES:
            if node_base(t) in MESSAGING_NODE_BASES:
                fails.append(("R4", loc, ln, "能对外发消息的节点：%s" % label))
            else:
                fails.append(("R4", loc, ln, "节点类型不在允许名单里：%s（确认它不能对外发消息后再加进 ALLOWED_NODE_TYPES）" % label))
            continue
        params = n.get("parameters") if isinstance(n.get("parameters"), dict) else {}
        op = params.get("operation")
        if isinstance(op, str) and op.lower() in SEND_OPERATIONS:
            fails.append(("R4", loc, ln, "节点 %s 的操作是 %s（发送类）" % (rules.show(name), op.lower())))
        if t in CODE_NODE_TYPES:
            for s in json_strings(params, []):
                m = OUTBOUND_CODE_RE.search(s)
                if m:
                    fails.append(("R4", loc, ln, "Code 节点 %s 的代码里有对外请求的写法：%s" % (rules.show(name), rules.show(m.group(0).strip()))))
                    break


def is_workflow_path(path):
    return bool(re.match(r"(?i)^workflows/.*\.json$", path))


def check_content(loc, path, data, ids, host, fails, wf_path=None):
    """查一份文件内容。wf_path：这份内容是否位于 workflows/*.json（None 时按 path 判断）。"""
    if wf_path is None:
        wf_path = is_workflow_path(path)
    # 能不能解析成 JSON：先按 UTF-8；有 UTF-16 的字节序标记就按 UTF-16；有 NUL 字节再去掉 NUL 试一次
    candidates = [data.decode("utf-8", "replace")]
    if data[:2] in (b"\xff\xfe", b"\xfe\xff"):
        candidates.append(data.decode("utf-16", "replace"))
    if b"\0" in data:
        candidates.append(data.replace(b"\0", b"").decode("utf-8", "replace").lstrip("\ufffd"))
    text, parsed = candidates[0], _NOT_JSON
    for c in candidates:
        parsed = parse_json(c)
        if parsed is not _NOT_JSON:
            text = c
            break
    check_views(loc, make_views(data, parsed), ids, host, fails)
    if data.startswith(LFS_POINTER):
        fails.append(("R2", loc, 1, "是 Git LFS 指针：真实内容不在仓库对象里，查不到"))
    is_wf = False
    if parsed is _NOT_JSON:
        if wf_path:
            fails.append(("R4", loc, 1, "workflows/ 下的 .json 不是合法 JSON"))
        return False
    if isinstance(parsed, dict) and isinstance(parsed.get("workflow"), dict):
        fails.append(("R2", loc, 1, "是连接器原始返回（外面包着 workflow），不是脱敏后的导出"))
    found = find_workflows(parsed, [])
    if wf_path and not (isinstance(parsed, dict) and isinstance(parsed.get("nodes"), list)):
        fails.append(("R4", loc, 1, "workflows/ 下的 .json 顶层不是工作流对象（要有 nodes 列表）"))
    for wf in found:
        is_wf = True
        check_workflow(loc, text, wf, fails)
    return is_wf


def check_path(loc, path, ids, host, fails):
    views = [("", path, True)]
    d = decoded_variant(path)
    if d != path:
        views.append(("解码和 Unicode 规范化后", d, True))
    check_views(loc + "（路径名）", views, ids, host, fails)


def check_commit(root, sha, ids, host, fails):
    """提交对象：作者、提交者等头部行（不含 tree、parent 两行哈希）和说明，只查 R2。"""
    raw = git_bytes(root, "cat-file", "commit", sha)
    head, _, msg = raw.partition(b"\n\n")
    keep = [l for l in head.split(b"\n") if not (l.startswith(b"tree ") or l.startswith(b"parent "))]
    check_views("commit:%s（作者、提交者行）" % sha[:7], make_views(b"\n".join(keep)), ids, host, fails, emails=False)
    check_views("commit:%s（说明）" % sha[:7], make_views(msg), ids, host, fails, emails=False)


# ---------- 提交前模式 ----------

def read_disk(root, path):
    full = os.path.join(root, path)
    if os.path.islink(full):
        return os.fsencode(os.readlink(full))
    if os.path.isfile(full):
        with open(full, "rb") as f:
            return f.read()
    return None


def run_precommit(root, ids, host, fails):
    n_files = n_wf = n_paths = 0
    paths = set()
    for entry in git(root, "ls-files", "-s", "-z").split("\0"):
        if not entry:
            continue
        meta, path = entry.split("\t", 1)
        mode, sha, stage = meta.split()
        paths.add(path)
        if mode == "160000":  # 子模块：只是一个提交哈希
            continue
        loc = "index:" + path + ("（冲突阶段 %s）" % stage if stage != "0" else "")
        n_files += 1
        n_wf += check_content(loc, path, git_bytes(root, "cat-file", "blob", sha), ids, host, fails)
    for path in git(root, "diff", "--name-only", "-z").split("\0"):
        if path:
            data = read_disk(root, path)
            if data is not None:
                n_files += 1
                n_wf += check_content(path, path, data, ids, host, fails)
    for path in git(root, "ls-files", "-o", "--exclude-standard", "-z").split("\0"):
        if path:
            paths.add(path)
            data = read_disk(root, path)
            if data is not None:
                n_files += 1
                n_wf += check_content(path, path, data, ids, host, fails)
    for path in sorted(paths):
        n_paths += 1
        check_path(path, path, ids, host, fails)
    try:
        commits = [c for c in git(root, "rev-list", "HEAD").split() if c]
    except GitError:
        commits = []  # 还没有任何提交
    for c in commits:
        check_commit(root, c, ids, host, fails)
    return "提交前（暂存区 + 未暂存改动 + 未跟踪新文件 + HEAD 全部提交的说明和作者行）", n_files, n_wf, n_paths, len(commits)


# ---------- 范围模式 ----------

def ls_tree(root, tree):
    out = []
    for entry in git_bytes(root, "ls-tree", "-z", tree).split(b"\0"):
        if not entry:
            continue
        meta, name = entry.split(b"\t", 1)
        mode, typ, sha = meta.decode().split()
        out.append((mode, typ, sha, name.decode("utf-8", "replace")))
    return out


def run_range(root, rng, ids, host, fails, warns):
    commits = [c for c in git(root, "rev-list", "--reverse", rng).split() if c]
    objs = [o for o in git(root, "rev-list", "--objects", "--no-object-names", rng).split() if o]
    types = {}
    if objs:
        for line in git(root, "cat-file", "--batch-check", stdin=("\n".join(objs) + "\n").encode()).splitlines():
            parts = line.split()
            if len(parts) >= 2:
                types[parts[0]] = parts[1]
    new_blobs = {o for o in objs if types.get(o) == "blob"}
    new_trees = {o for o in objs if types.get(o) == "tree"}
    if not commits:
        warns.append("范围 %s 里没有提交（方向写反了？）" % rng)

    # 按提交从旧到新走一遍目录树，给每个新 blob 找到第一处"提交:路径"，顺便查新目录里的名字
    where = {}   # blob -> [(提交, 路径), ...]
    seen_trees = set()
    n_paths = 0
    for c in commits:
        tree = git(root, "rev-parse", c + "^{tree}").strip()
        stack = [(tree, "")]
        while stack:
            t, prefix = stack.pop()
            if t in seen_trees:
                continue
            seen_trees.add(t)
            for mode, typ, sha, name in ls_tree(root, t):
                path = prefix + name
                if t in new_trees:
                    n_paths += 1
                    check_path("%s:%s" % (c[:7], path), path, ids, host, fails)
                if typ == "tree":
                    stack.append((sha, path + "/"))
                elif typ == "blob" and sha in new_blobs:
                    where.setdefault(sha, []).append((c, path))

    n_files = n_wf = 0
    order = {c: i for i, c in enumerate(commits)}

    def first_seen(b):
        c, p = (where.get(b) or [(None, "")])[0]
        return (order.get(c, len(commits)), p, b)

    for b in sorted(new_blobs, key=first_seen):
        locs = where.get(b) or [(None, None)]
        c, path = locs[0]
        loc = "%s:%s" % (c[:7], path) if c else "blob:%s" % b[:7]
        sub = []
        n_files += 1
        wf_path = any(p and is_workflow_path(p) for _, p in locs)
        n_wf += check_content(loc, path or "", git_bytes(root, "cat-file", "blob", b), ids, host, sub, wf_path)
        more = len(locs) - 1
        for rule, l, ln, msg in sub:
            fails.append((rule, l, ln, msg + ("（同一内容另有 %d 处）" % more if more else "")))
    for c in commits:
        check_commit(root, c, ids, host, fails)
    return "提交范围 %s（%d 个提交，新对象 %d 个）" % (rng, len(commits), len(objs)), n_files, n_wf, n_paths, len(commits)


# ---------- 主程序 ----------

def mask(s, ids, host):
    """打印位置（路径）时，把里面的白名单 ID、主机名、*.app.n8n.cloud、像 ID 的片段遮掉。"""
    for i in sorted(ids, key=len, reverse=True):
        s = re.sub(re.escape(i), "<白名单ID>", s, flags=re.IGNORECASE)
    if host:
        s = re.sub(re.escape(host), "<实例主机名>", s, flags=re.IGNORECASE)
    s = N8N_CLOUD_HOST_RE.sub("<*.app.n8n.cloud>", s)
    for t in set(rules.id_like_tokens(s)):
        s = s.replace(t, "<像ID>")
    s = EMAIL_RE.sub("<邮箱>", s)
    return s

def run(root, ids_path, allow_missing_ids, rng=None, out=sys.stdout):
    fails, warns = [], []
    ids, host = set(), None
    if os.path.exists(ids_path):
        ids, host = load_ids(ids_path)
    elif allow_missing_ids:
        warns.append("没有白名单 %s，R2 只查通用主机名和 JSON 字段" % ids_path)
    else:
        fails.append(("R2", ids_path, 1, "白名单文件不存在，无法检查 ID（加 --allow-missing-ids 可降为警告）"))

    git(root, "rev-parse", "--git-dir")  # 不是 git 仓库就报运行出错
    if rng:
        mode, n_files, n_wf, n_paths, n_commits = run_range(root, rng, ids, host, fails, warns)
    else:
        mode, n_files, n_wf, n_paths, n_commits = run_precommit(root, ids, host, fails)

    for w in warns:
        print("WARN %s" % w, file=out)
    for rule, loc, ln, msg in fails:
        print("FAIL %s %s:%d %s" % (rule, mask(loc, ids, host), ln, msg), file=out)
    print("模式：%s" % mode, file=out)
    print("检查了 %d 份文件内容（其中含工作流的 %d 份）、%d 个路径名、%d 个提交的说明和作者行，白名单 ID %d 个，违规 %d 条"
          % (n_files, n_wf, n_paths, n_commits, len(ids), len(fails)), file=out)
    print("结论：%s" % ("通过" if not fails else "不通过"), file=out)
    return 0 if not fails else 1


def main(argv=None):
    ap = argparse.ArgumentParser(description="红线自检（plan.md 4.3 第 1、2、4 条）")
    ap.add_argument("root", nargs="?", default=".")
    ap.add_argument("--ids", default=None, help="白名单路径，默认 <root>/.local/n8n_ids.json")
    ap.add_argument("--range", dest="rng", default=None, help="阶段复核：提交范围，如 main..HEAD")
    ap.add_argument("--allow-missing-ids", action="store_true")
    a = ap.parse_args(argv)
    root = os.path.abspath(a.root)
    ids_path = a.ids or os.path.join(root, ".local", "n8n_ids.json")
    try:
        return run(root, ids_path, a.allow_missing_ids, a.rng)
    except GitError as e:
        print("运行出错（%s 是 git 仓库吗？范围写对了吗？）：%s" % (root, e), file=sys.stderr)
        return 3


if __name__ == "__main__":
    sys.exit(main())
