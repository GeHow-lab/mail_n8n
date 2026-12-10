#!/usr/bin/env python3
"""红线自检：机器检查 plan.md 第 4.3 节的第 1、2、4 条。

用法：
    python3 scripts/check_redlines.py [仓库根目录] [--ids .local/n8n_ids.json]
        提交前模式（默认）。查三处内容：
          1) 暂存区（git 索引）里每个文件的内容——这就是下一次提交会写进去的东西；
          2) 磁盘上和暂存区不同的已跟踪文件（改了还没暂存的）；
          3) 磁盘上未跟踪、未被 .gitignore 忽略的新文件。
        另外查全部提交说明里有没有实例主机名和白名单 ID。

    python3 scripts/check_redlines.py [仓库根目录] --range main..HEAD
        阶段复核模式。对范围里的每一个提交，查它新增或改动的每个文件在该提交里的内容，
        以及该提交的说明。历史里出现过、又被后来的提交盖掉的残留也会报出来。

检查内容：
  R1 邮箱域名：出现的邮箱地址，域名只能正好是 example.com / example.org / example.net
     （子域名也算违规）。
  R2 实例信息：不能出现白名单 .local/n8n_ids.json 里的任何 ID 和实例主机名，
     也不能出现任何 *.app.n8n.cloud 主机名。白名单缺失时报错（加 --allow-missing-ids 降为警告）。
  R4 工作流 workflows/*.json：
     - 不能有能对外发消息的节点（按节点类型名单和发送类操作判断）；
     - 不能有"已发布"的标记（active 为 true、activeVersionId 非空、publicationStatus 不是未发布）；
     - 按 JSON 字段查实例残留，不依赖白名单：数据表引用必须按表名（mode 为 name）；
       节点凭证里不能有 id；任何位置不能有 cachedResultUrl、webhookId；
       顶层不能有 id、versionId、meta 这类实例字段；settings 里不能有 errorWorkflow、callerIds。

只用 Python 标准库，兼容 Python 3.9。
退出码：0 全部通过；1 有违规；3 运行出错（不是 git 仓库、范围写错等）。
输出：每条违规一行  FAIL <规则> <位置>:<行号> <说明>。不打印命中的 ID 本身。
位置的写法：<路径>（磁盘）、index:<路径>（暂存区）、<提交>:<路径>（范围模式）、commit:<提交>（提交说明）。
"""
import argparse
import json
import os
import re
import subprocess
import sys

ALLOWED_EMAIL_DOMAINS = ("example.com", "example.org", "example.net")
EMAIL_RE = re.compile(r"(?<![\w.+-])([A-Za-z0-9._%+-]+)@([A-Za-z0-9-]+(?:\.[A-Za-z0-9-]+)*\.[A-Za-z]{2,})")
N8N_CLOUD_HOST_RE = re.compile(r"[A-Za-z0-9-]+\.app\.n8n\.cloud")

# 能对外发消息或连第三方收发消息的节点（类型名去掉包前缀、去掉 Tool/Trigger 后缀，小写比较）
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

# 导出文件顶层不该有的实例字段
INSTANCE_TOP_KEYS = {
    "id", "versionId", "activeVersionId", "activeVersion", "meta", "parentFolderId",
    "publicationStatus", "scopes", "shared", "homeProject", "projectId", "triggerInfo",
    "isArchived", "createdAt", "updatedAt",
}
FORBIDDEN_KEYS_ANYWHERE = {"cachedResultUrl", "webhookId"}
FORBIDDEN_SETTINGS = {"errorWorkflow", "callerIds"}
# 资源定位器里必须按名字引用的参数（按 ID 引用会把实例里的对象 ID 带进文件）
NAME_ONLY_LOCATORS = {"dataTableId", "workflowId"}

BINARY_SUFFIX = {".png", ".jpg", ".jpeg", ".gif", ".pdf", ".zip", ".mp4", ".mov", ".ico"}


class GitError(Exception):
    pass


def git_bytes(root, *args):
    p = subprocess.run(["git", "-C", root] + list(args), stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    if p.returncode != 0:
        raise GitError(p.stderr.decode("utf-8", "replace").strip())
    return p.stdout


def git(root, *args):
    return git_bytes(root, *args).decode("utf-8", "replace")


def decode(data, path):
    if os.path.splitext(path)[1].lower() in BINARY_SUFFIX or b"\0" in data[:8000]:
        return None
    try:
        return data.decode("utf-8")
    except UnicodeDecodeError:
        return None


# ---------- 取要检查的内容 ----------

def sources_precommit(root):
    """返回 [(位置标签, 路径, 文本)]：暂存区内容、改了没暂存的磁盘内容、未跟踪的新文件。"""
    out = []
    index = {}
    for line in git(root, "ls-files", "-s", "-z").split("\0"):
        if not line:
            continue
        meta, path = line.split("\t", 1)
        mode, sha, _stage = meta.split()
        if mode == "160000":  # 子模块
            continue
        index[path] = sha
    for path in sorted(index):
        text = decode(git_bytes(root, "cat-file", "blob", index[path]), path)
        if text is not None:
            out.append(("index:" + path, path, text))
    # 已跟踪、磁盘上和暂存区不同的文件
    for path in git(root, "diff", "--name-only", "-z").split("\0"):
        full = os.path.join(root, path)
        if path and os.path.isfile(full):
            with open(full, "rb") as f:
                text = decode(f.read(), path)
            if text is not None:
                out.append((path, path, text))
    # 未跟踪、未忽略的新文件
    for path in git(root, "ls-files", "-o", "--exclude-standard", "-z").split("\0"):
        full = os.path.join(root, path)
        if path and os.path.isfile(full):
            with open(full, "rb") as f:
                text = decode(f.read(), path)
            if text is not None:
                out.append((path, path, text))
    return out


def commits_in(root, rng):
    return [c for c in git(root, "rev-list", "--reverse", rng).split() if c]


def sources_range(root, rng):
    out = []
    for c in commits_in(root, rng):
        short = c[:7]
        changed = git(root, "diff-tree", "--no-commit-id", "-r", "--root", "-z",
                      "--diff-filter=AMRC", "--name-only", c).split("\0")
        for path in sorted(p for p in changed if p):
            try:
                data = git_bytes(root, "show", "%s:%s" % (c, path))
            except GitError:
                continue
            text = decode(data, path)
            if text is not None:
                out.append(("%s:%s" % (short, path), path, text))
    return out


def commit_messages(root, rng=None):
    args = ["log", "--format=%h%x00%B%x01"]
    if rng:
        args.append(rng)
    try:
        log = git(root, *args)
    except GitError:
        return []  # 还没有任何提交
    msgs = []
    for entry in log.split("\x01"):
        if "\x00" in entry:
            h, body = entry.strip("\n").split("\x00", 1)
            msgs.append((h, body))
    return msgs


# ---------- 规则 ----------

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


def line_of(text, needle):
    i = text.find(needle)
    return text.count("\n", 0, i) + 1 if i >= 0 else 1


def check_emails(loc, text, fails):
    for ln, line in enumerate(text.splitlines(), 1):
        for m in EMAIL_RE.finditer(line):
            if m.group(2).lower() not in ALLOWED_EMAIL_DOMAINS:
                fails.append(("R1", loc, ln, "邮箱域名不是 example.com/.org/.net 本身：%s" % m.group(2)))


def check_instance(loc, text, ids, host, fails):
    for ln, line in enumerate(text.splitlines(), 1):
        if host and host in line:
            fails.append(("R2", loc, ln, "出现实例主机名"))
        elif N8N_CLOUD_HOST_RE.search(line):
            fails.append(("R2", loc, ln, "出现 *.app.n8n.cloud 主机名"))
        for i in ids:
            if i in line:
                fails.append(("R2", loc, ln, "出现白名单里的 n8n ID（长度 %d）" % len(i)))


def check_messages(msgs, ids, host, fails):
    for h, body in msgs:
        if (host and host in body) or N8N_CLOUD_HOST_RE.search(body) or any(i in body for i in ids):
            fails.append(("R2", "commit:" + h, 1, "提交说明里出现实例主机名或 n8n ID"))


def node_base(t):
    base = t.split(".")[-1].lower()
    for suf in ("trigger", "tool"):
        if base.endswith(suf) and base != suf:
            base = base[: -len(suf)]
    return base


def walk_fields(v, path, hits):
    """按字段找实例残留：禁用键、按 ID 引用的资源定位器。"""
    if isinstance(v, dict):
        for k, x in v.items():
            p = path + [k]
            if k in FORBIDDEN_KEYS_ANYWHERE:
                hits.append((k, "字段 %s 不该出现（%s）" % (k, "/".join(map(str, p)))))
            if k in NAME_ONLY_LOCATORS:
                if isinstance(x, dict):
                    if x.get("mode") != "name":
                        hits.append((k, "%s 不是按名字引用（mode=%s，%s）" % (k, x.get("mode"), "/".join(map(str, p)))))
                elif isinstance(x, str) and x and not x.startswith("="):
                    hits.append((k, "%s 是裸字符串，像 ID（%s）" % (k, "/".join(map(str, p)))))
            walk_fields(x, p, hits)
    elif isinstance(v, list):
        for i, x in enumerate(v):
            walk_fields(x, path + [i], hits)


def check_workflow(loc, text, fails):
    try:
        wf = json.loads(text)
    except ValueError as e:
        fails.append(("R4", loc, 1, "不是合法 JSON：%s" % e))
        return
    if isinstance(wf, dict) and isinstance(wf.get("workflow"), dict):
        fails.append(("R2", loc, 1, "是连接器原始返回（外面包着 workflow），不是脱敏后的导出"))
        wf = wf["workflow"]
    if not isinstance(wf, dict):
        fails.append(("R4", loc, 1, "顶层不是对象"))
        return
    # 发布标记
    if wf.get("active") is True:
        fails.append(("R4", loc, line_of(text, '"active"'), "active 为 true（已发布）"))
    if wf.get("activeVersionId"):
        fails.append(("R4", loc, line_of(text, '"activeVersionId"'), "activeVersionId 非空（已发布）"))
    ps = wf.get("publicationStatus")
    if isinstance(ps, dict) and ps.get("status") not in (None, "not_published"):
        fails.append(("R4", loc, line_of(text, '"publicationStatus"'), "publicationStatus 不是 not_published"))
    # 顶层实例字段
    for k in sorted(INSTANCE_TOP_KEYS & set(wf)):
        fails.append(("R2", loc, line_of(text, '"%s"' % k), "顶层有实例字段 %s" % k))
    for k in sorted(FORBIDDEN_SETTINGS & set(wf.get("settings") or {})):
        fails.append(("R2", loc, line_of(text, '"%s"' % k), "settings 里有 %s（指向别的工作流的 ID）" % k))
    # 节点
    for n in wf.get("nodes") or []:
        t = str(n.get("type", ""))
        name = str(n.get("name", ""))
        ln = line_of(text, '"name": "%s"' % name) if name else 1
        if node_base(t) in MESSAGING_NODE_BASES:
            fails.append(("R4", loc, ln, "能对外发消息的节点：%s（%s）" % (name, t)))
        else:
            op = str((n.get("parameters") or {}).get("operation", "")).lower()
            if op in SEND_OPERATIONS:
                fails.append(("R4", loc, ln, "节点 %s 的操作是 %s（发送类）" % (name, op)))
        creds = n.get("credentials")
        if isinstance(creds, dict):
            for ctype, c in creds.items():
                if isinstance(c, dict) and "id" in c:
                    fails.append(("R2", loc, ln, "节点 %s 的凭证 %s 带 id" % (name, ctype)))
                elif isinstance(c, str):
                    fails.append(("R2", loc, ln, "节点 %s 的凭证 %s 是裸字符串，像 ID" % (name, ctype)))
        hits = []
        walk_fields(n, [], hits)
        for key, msg in hits:
            fails.append(("R2", loc, ln, "节点 %s：%s" % (name, msg)))
    # 节点之外的位置（连线、settings 等）也查禁用键
    rest = {k: v for k, v in wf.items() if k != "nodes"}
    hits = []
    walk_fields(rest, [], hits)
    for key, msg in hits:
        fails.append(("R2", loc, line_of(text, '"%s"' % key), msg))


def is_workflow_file(path):
    return path.startswith("workflows/") and path.endswith(".json")


def run(root, ids_path, allow_missing_ids, rng=None, out=sys.stdout):
    fails, warns = [], []
    ids, host = set(), None
    if os.path.exists(ids_path):
        ids, host = load_ids(ids_path)
    elif allow_missing_ids:
        warns.append("没有白名单 %s，R2 只查通用主机名和 JSON 字段" % ids_path)
    else:
        fails.append(("R2", ids_path, 1, "白名单文件不存在，无法检查 ID（加 --allow-missing-ids 可降为警告）"))

    if rng:
        sources = sources_range(root, rng)
        msgs = commit_messages(root, rng)
        mode = "提交范围 %s（%d 个提交）" % (rng, len(commits_in(root, rng)))
    else:
        sources = sources_precommit(root)
        msgs = commit_messages(root)
        mode = "提交前（暂存区 + 未暂存改动 + 未跟踪新文件）"

    for loc, path, text in sources:
        check_emails(loc, text, fails)
        check_instance(loc, text, ids, host, fails)
        if is_workflow_file(path):
            check_workflow(loc, text, fails)
    check_messages(msgs, ids, host, fails)

    for w in warns:
        print("WARN %s" % w, file=out)
    for rule, loc, ln, msg in fails:
        print("FAIL %s %s:%d %s" % (rule, loc, ln, msg), file=out)
    wf_count = len([1 for _, p, _ in sources if is_workflow_file(p)])
    print("模式：%s" % mode, file=out)
    print("检查了 %d 份文件内容（其中工作流 %d 份）、%d 条提交说明，白名单 ID %d 个，违规 %d 条"
          % (len(sources), wf_count, len(msgs), len(ids), len(fails)), file=out)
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
