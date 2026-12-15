#!/usr/bin/env python3
"""红线自检：机器检查 plan.md 第 4.3 节的第 1、2、4 条。

用法：
    python3 scripts/check_redlines.py [仓库根目录] [--ids .local/n8n_ids.json] [--strict-history]
        默认模式（提交前跑）。查：
          1) 暂存区（git 索引）里的每个文件——这就是下一次提交会写进去的东西
             （所有合并冲突阶段都查；符号链接查它记的目标路径）；
          2) 磁盘上和暂存区不同的已跟踪文件（改了还没暂存的）；
          3) 磁盘上未跟踪、未被 .gitignore 忽略的新文件；
          4) 当前分支（HEAD）能到的全部提交的提交记录。

    python3 scripts/check_redlines.py [仓库根目录] --range main..HEAD [--strict-history]
        范围模式（阶段复核、推送前跑）。对 `git rev-list <范围>` 列出的每个提交（合并提交也算），
        用 `git ls-tree -r` 列出它的整棵文件树，每个文件按路径调用和默认模式同一个函数 check_file；
        再查这些提交的提交记录。不按内容去重，不按差异筛选，不跳过范围起点已有的内容。
        同一路径、同一内容只查一次（缓存的键是内容哈希加路径）。另外，范围里能到、却不在任何提交树里的
        文件内容（只有标签直接指向文件内容时才有，比如 --range=--all）按内容再查一遍，没有路径。
        `--range HEAD` 查 HEAD 的全部历史，`--range=--all` 查所有引用能到的提交。

每个文件（check_file，两个模式共用）查路径名本身和内容。内容看几种"视图"：原文；有 NUL 字节时去掉
NUL 后的文本（抓 UTF-16 之类）；能解析成 JSON 时所有键和字符串值（抓 \\u 转义）；以上各自再做 URL 解码、
HTML 实体解码、Unicode NFKC 规范化、去掉零宽字符之后的文本。二进制、非 UTF-8 文件也查：
  R1 邮箱域名：域名只能正好是 example.com / example.org / example.net（子域名也算违规）。
  R2 实例信息：不能出现白名单 .local/n8n_ids.json 里的任何 ID 和实例主机名（不分大小写），也不能出现
     任何 *.app.n8n.cloud 主机名。白名单缺失时报错（加 --allow-missing-ids 降为警告）。Git LFS 指针也报错。
  R4（和 R2 的字段检查）工作流：
     - 是不是工作流文件只看路径：workflows/ 下的 .json（扩展名不分大小写）必须是合法 JSON、顶层是工作流对象；
       这些文件里键名是 id 或以 Id 结尾的字段，值里出现像 n8n ID 的 16 位字母数字（同时含数字、大写、小写，
       不在白名单里）报 R2。这条启发式别处一律不用（CSV、Markdown、提示词、Code 里的字符串、别的字段）。
     - 任何能解析成 JSON 的文件里，凡是带 nodes 列表的对象都按工作流规则查：形状按允许名单
       （和 sanitize_export.py 的 validate_export 是同一个函数）；节点类型只认 ALLOWED_NODE_TYPES；
       发送类操作报错；Code 节点去掉字符串字面量和注释之后，代码里有对外请求的常见写法报错（按关键字）。

提交记录（check_commit）：作者、提交者等头部行（不含开头的 tree 行和紧跟着它的 parent 行）和提交说明，查 R1、R2。
  头部结构正常时（tree、parent 之后第一行是 author、第二行是 committer，后面再没有以这两个词开头的行），
  这两行尖括号里的地址正好是托管平台给账号的隐私邮箱（数字 ID、加号、用户名，域名
  users.noreply.github.com）的，这一个地址不算 R1（DECISIONS D-031）；它照常查 R2，名字和这一行其余的字
  R1、R2 都照常查。结构不正常时这个提交一个地址也不放行：多出来的、重复的、顺序反了的身份行；两行里
  任何一行不是 git 写的整行的样子（缺时间、时区等）、名字或地址不是合法的 UTF-8、里面有 Unicode 类别以 C
  开头的字符（控制字符、格式字符等）。
  同样的地址写在文件内容、提交说明或别的头部行里不放行，不带数字 ID 的旧写法也不放行。
  提交说明最后一段是署名段（每行都是"键: 值"）时，其中整行写成 "Co-Authored-By: 名字 <Anthropic 的 noreply 地址>"
  的行，尖括号里的那个地址放行（DECISIONS D-009），这一行其余的字照常查；同样的字写在正文里或别的段里不放行。
  HISTORY_BASELINE 和它的祖先是"历史提交"：R1 只汇总成一行警告（推送前必须处理），不影响退出码；
  加 --strict-history（推送前用）后和新提交一样报违规。R2 对所有提交都报违规。

只用 Python 标准库，兼容 Python 3.9。
退出码：0 全部通过；1 有违规；3 运行出错（不是 git 仓库、范围写错等）。
输出：每条违规一行  FAIL <规则> <位置>:<行号> <说明>。不打印命中的 ID 和邮箱本身（位置里的路径也遮掉）。
位置的写法：<路径>（磁盘）、index:<路径>（暂存区）、<提交>:<路径>（范围模式）、commit:<提交>（提交记录）。
路径名里的命中在位置后面标"（路径名）"。
"""
import argparse
import html
import json
import os
import re
import subprocess
import sys
import unicodedata
from urllib.parse import unquote

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import sanitize_export as rules  # noqa: E402  两个脚本共用一套形状规则

ALLOWED_EMAIL_DOMAINS = ("example.com", "example.org", "example.net")
# 域名部分允许非 ASCII 字母（国际化域名），顶级域只认字母，避免把 pkg@1.2.34 这类版本号当成邮箱
# 本地部分认 RFC 5322 里不加引号时能用的全部符号（撇号等），再加双引号（加引号的写法以双引号结尾）。
# 推送前补的（reviews/S0_r4.md 第 2 条）。
EMAIL_LOCAL = r"""[\w.!#$%&'*+/=?^`{|}~"-]+"""
EMAIL_DOMAIN = r"[\w-]+(?:\.[\w-]+)*\.[^\W\d_]{2,}"
EMAIL_RE = re.compile(r"(?:%s)?@%s" % (EMAIL_LOCAL, EMAIL_DOMAIN))   # 只用来遮掉打印位置里的邮箱（没有本地部分的也遮）
EMAIL_LOCAL_CHAR_RE = re.compile(EMAIL_LOCAL[:-1])                    # 本地部分的一个字符
EMAIL_DOMAIN_RE = re.compile(EMAIL_DOMAIN)


def email_domains(line):
    """一行里每个 @ 各查一次：前面紧挨着本地部分的字符、后面紧跟着域名，就算一个邮箱，给出它的域名（小写）。
    不用 EMAIL_RE.finditer：它找到一个就从那个的末尾接着找，两个地址共用一段字符时（前一个的域名
    正好是后一个的本地部分）会漏掉后一个（reviews/prepub_r1.md 第 2 条）。"""
    out = []
    pos = line.find("@")
    while pos != -1:
        dom = EMAIL_DOMAIN_RE.match(line, pos + 1)
        if dom and pos > 0 and EMAIL_LOCAL_CHAR_RE.match(line, pos - 1):
            out.append(dom.group(0).lower())
        pos = line.find("@", pos + 1)
    return out
N8N_CLOUD_HOST_RE = re.compile(r"[a-z0-9-]+\.app\.n8n\.cloud", re.IGNORECASE)
LFS_POINTER = b"version https://git-lfs.github.com/spec/"

# 最后一个用旧身份的提交（DECISIONS D-009）。它和它的祖先算"历史提交"，其余算"新提交"。
# 空字符串 "" 就是没有历史提交，全部按新提交查。2026-12-15 改过历史（DECISIONS D-030），全部提交的
# 作者和提交者都换成了代号和占位邮箱，所以这里置空；--strict-history 开不开结果都一样。
HISTORY_BASELINE = ""
# 提交说明的署名行里唯一放行的地址：Anthropic 的 noreply 邮箱。拆成两段拼，免得本文件自己触发 R1。
TRAILER_PREFIX = "Co-Authored-By:"
TRAILER_EMAIL = "@".join(("noreply", "anthropic.com"))
# 放行的署名行必须整行是这个写法（名字里不能有 @ 和尖括号），而且在提交说明的最后一段里，
# 那一段的每一行都得是"键: 值"的样子。推送前补的（reviews/S0_r4.md 第 1 条）。
# 放行的只是末尾尖括号里的那一个地址：名字和这一行其余的字照常查 R1、R2（reviews/prepub_r1.md 第 1 条）。
TRAILER_LINE_RE = re.compile(r"^(%s [^<>@]+ <)%s>$" % (re.escape(TRAILER_PREFIX), re.escape(TRAILER_EMAIL)))
TRAILER_SHAPE_RE = re.compile(r"^[A-Za-z0-9-]+: \S.*$")
# 作者、提交者两行里唯一放行的非示例地址：托管平台给账号的隐私邮箱（DECISIONS D-031）。
# 写法是 数字 ID + 加号 + 用户名，域名固定、全小写；用户名只认字母、数字和中间的连字符。
# 只认头部里正式的那两行，而且两行都得是 git 写的整行的样子（见 identity_line、blank_allowed_identity）：
# 有一行不对，这个提交就一个地址也不放行。放行的只是尖括号里的那一个地址的 R1：这个地址照常查 R2，
# 名字照常查 R1、R2（reviews/prepub_r3.md 第 1、2 条，reviews/prepub_r4.md 第 1 条）。
# 域名拆成两段拼，免得本文件自己触发 R1。
IDENTITY_EMAIL = rb"[0-9]{1,20}\+[A-Za-z0-9](?:[A-Za-z0-9-]{0,37}[A-Za-z0-9])?" + b"@" + rb"users\.noreply\.github\.com"
IDENTITY_EMAIL_RE = re.compile(IDENTITY_EMAIL)
# 名字不能是空的（git commit 自己不肯写空名字；reviews/prepub_r6.md 的 P3）。
IDENTITY_LINE_RE = re.compile(rb"(author|committer) ([^<>]+) <([^<>]*)> [0-9]+ [+-][0-9]{4}")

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
    t = text.lstrip("﻿ \t\r\n")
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


def check_views(loc, views, ids, host, fails):
    """原文里的命中逐行报；其他视图里只报原文里没有的命中（说明是被编码藏起来的）。"""
    seen = set()
    host_l = host.lower() if host else None
    ids_l = [(i, i.lower()) for i in sorted(ids)]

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
            for dom in email_domains(line):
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


def code_only(src, python=False):
    """Code 节点的代码去掉字符串字面量和注释（各换成一个空格），只留代码再按关键字查。
    JS 模板字符串里 ${...} 的部分是代码，留着；Python 的 f 字符串整段当字符串去掉。"""
    out, i, n = [], 0, len(src)
    tmpl, depth, text = [], 0, False   # tmpl：每层未结束的 ${ 开始时的大括号层数；text：在模板字符串的文字部分里
    while i < n:
        c = src[i]
        if text or (c == "`" and not python):
            j = i if text else i + 1
            while j < n and src[j] != "`" and not src.startswith("${", j):
                j += 2 if src[j] == "\\" else 1
            out.append(" ")
            text = False
            if src.startswith("${", j):
                tmpl.append(depth)
                j += 1
            i = j + 1
        elif src.startswith("#" if python else "//", i) or (not python and src.startswith("/*", i)):
            end = "*/" if src.startswith("/*", i) else "\n"
            j = src.find(end, i + 2 if end == "*/" else i)
            i = n if j < 0 else j + (2 if end == "*/" else 0)
            out.append(" ")
        elif c in "'\"":
            q = src[i:i + 3] if python and src[i:i + 3] in ("'''", '"""') else c
            j = i + len(q)
            while j < n and not src.startswith(q, j) and (len(q) == 3 or src[j] != "\n"):
                j += 2 if src[j] == "\\" else 1
            i = j + len(q) if src.startswith(q, j) else j
            out.append(" ")
        else:
            if c == "}" and tmpl and depth == tmpl[-1]:
                tmpl.pop()
                text = True
            else:
                depth += (c == "{") - (c == "}")
                out.append(c)
            i += 1
    return "".join(out)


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
            python = str(params.get("language", "")).startswith("python")
            for s in json_strings(params, []):
                m = OUTBOUND_CODE_RE.search(code_only(s, python))
                if m:
                    fails.append(("R4", loc, ln, "Code 节点 %s 的代码里有对外请求的写法：%s" % (rules.show(name), rules.show(m.group(0).strip()))))
                    break


def is_workflow_path(path):
    # 不用正则：正则里的点不认换行，文件名带换行的会漏（reviews/S0_r4.md 第 3 条）。
    # 判断前先去掉路径里的空白和控制字符（Unicode 类别以 Z 或 C 开头的：各种空格、换行、控制字符、
    # 零宽之类的格式字符），带这些字符的文件名一样按工作流查。
    low = "".join(ch for ch in path.lower() if unicodedata.category(ch)[0] not in "ZC")
    return low.startswith("workflows/") and low.endswith(".json")


# ---------- 一个文件（两个模式共用）----------

def check_file(loc, path, data, ids, host, fails):
    """查一个文件的路径名和内容（data 为 None 时只查路径名，比如子模块）。返回内容里有没有工作流。"""
    d = decoded_variant(path)
    check_views(loc + "（路径名）", [("", path, True)] + ([("解码和 Unicode 规范化后", d, True)] if d != path else []),
                ids, host, fails)
    if data is None:
        return False
    wf_path = is_workflow_path(path)
    # 能不能解析成 JSON：先按 UTF-8；有 UTF-16 的字节序标记就按 UTF-16；有 NUL 字节再去掉 NUL 试一次
    candidates = [data.decode("utf-8", "replace")]
    if data[:2] in (b"\xff\xfe", b"\xfe\xff"):
        candidates.append(data.decode("utf-16", "replace"))
    if b"\0" in data:
        candidates.append(data.replace(b"\0", b"").decode("utf-8", "replace").lstrip("�"))
    text, parsed = candidates[0], _NOT_JSON
    for c in candidates:
        parsed = parse_json(c)
        if parsed is not _NOT_JSON:
            text = c
            break
    check_views(loc, make_views(data, parsed), ids, host, fails)
    if data.startswith(LFS_POINTER):
        fails.append(("R2", loc, 1, "是 Git LFS 指针：真实内容不在仓库对象里，查不到"))
    if parsed is _NOT_JSON:
        if wf_path:
            fails.append(("R4", loc, 1, "workflows/ 下的 .json 不是合法 JSON"))
        return False
    if isinstance(parsed, dict) and isinstance(parsed.get("workflow"), dict):
        fails.append(("R2", loc, 1, "是连接器原始返回（外面包着 workflow），不是脱敏后的导出"))
    if wf_path:
        if not (isinstance(parsed, dict) and isinstance(parsed.get("nodes"), list)):
            fails.append(("R4", loc, 1, "workflows/ 下的 .json 顶层不是工作流对象（要有 nodes 列表）"))
        ids_lower = {i.lower() for i in ids}
        for tkn in sorted(set(rules.id_field_tokens(parsed))):
            if tkn.lower() not in ids_lower:
                fails.append(("R2", loc, line_of(text, tkn), "键名是 id 或以 Id 结尾的字段，值像 n8n ID"
                              "（16 位字母数字，同时含数字、大写、小写；不在白名单里也拦）"))
    found = find_workflows(parsed, [])
    for wf in found:
        check_workflow(loc, text, wf, fails)
    return bool(found)


# ---------- 提交记录（两个模式共用）----------

def blank_allowed_trailers(msg):
    """把提交说明末尾署名段里放行的署名行尖括号里的那个地址拿掉（留下 "前缀 名字 <>"，行号不变），其余原样返回。
    放行的条件：在最后一段（最后一个空行之后）里；那一段每一行都是"键: 值"的样子；这一行整行符合 TRAILER_LINE_RE。
    正文里、别的段里以 TRAILER_PREFIX 开头的行不放行，照常查。"""
    lines = msg.split(b"\n")
    end = len(lines)
    while end and not lines[end - 1].strip():
        end -= 1
    start = end
    while start and lines[start - 1].strip():
        start -= 1
    if start == 0:  # 没有空行隔开：整段是标题，不算署名段
        return msg
    block = [l.decode("utf-8", "replace") for l in lines[start:end]]
    if not block or not all(TRAILER_SHAPE_RE.match(l) for l in block):
        return msg
    for i, l in enumerate(block):
        m = TRAILER_LINE_RE.match(l)
        if m:
            lines[start + i] = (m.group(1) + ">").encode("utf-8")
    return b"\n".join(lines)


def header_rest(lines):
    """提交头部去掉开头的 tree 行和紧跟着它的 parent 行（只有哈希，不查）以后剩下的行。
    别的位置上以 tree、parent 开头的行不去掉，照常查。"""
    i = 0
    if lines and lines[0].startswith(b"tree "):
        i = 1
        while i < len(lines) and lines[i].startswith(b"parent "):
            i += 1
    return lines[i:]


def identity_line(line, word):
    """line 是不是 git 写的一整行身份（word 是 b"author" 或 b"committer"）：词、名字、<地址>、时间、时区，
    名字和地址各自是合法的 UTF-8（分开解码：拼起来再解码的话，名字末尾和地址开头各半个字符会凑成一个，
    reviews/prepub_r5.md 第 1 条），里面没有 Unicode 类别以 C 开头的字符（控制字符、格式字符比如零宽字符、
    代理码位、私人使用区、没有分配的码位）。是就给出匹配结果，不是给 None。"""
    m = IDENTITY_LINE_RE.fullmatch(line)
    if not m or m.group(1) != word:
        return None
    try:
        text = m.group(2).decode("utf-8") + m.group(3).decode("utf-8")
    except UnicodeDecodeError:
        return None
    if any(unicodedata.category(ch)[0] == "C" for ch in text):
        return None
    return m


def blank_allowed_identity(rest):
    """rest 是 header_rest 给的行。头部结构正常时，把正式的 author、committer 两行里放行的那个地址拿掉
    （留下 "author 名字 <> 时间 时区"），其余原样返回；拿掉以后的文本只用来查 R1。
    结构正常：第一行是一整行 author 身份、第二行是一整行 committer 身份（identity_line），后面再没有以这两个词
    开头的行。有一处不正常（多出来的、重复的、顺序反了的、畸形的身份行）就整个原样返回，一个地址也不放行。"""
    if len(rest) < 2 or any(l.startswith((b"author ", b"committer ")) for l in rest[2:]):
        return rest
    ms = [identity_line(rest[0], b"author"), identity_line(rest[1], b"committer")]
    if ms[0] is None or ms[1] is None:
        return rest
    out = list(rest)
    for i, m in enumerate(ms):
        if IDENTITY_EMAIL_RE.fullmatch(m.group(3)):
            out[i] = rest[i][:m.start(3)] + rest[i][m.end(3):]
    return out


def check_commit(root, sha, historical, strict, ids, host, fails):
    """作者、提交者等头部行（不含开头的 tree、parent 行）和说明。
    历史提交不开 strict 时，R1 不进 fails，只返回 True 给警告计数。"""
    raw = git_bytes(root, "cat-file", "commit", sha)
    head, _, msg = raw.partition(b"\n\n")
    keep = header_rest(head.split(b"\n"))
    loc = "commit:%s（作者、提交者行）" % sha[:7]
    sub = []
    check_views(loc, make_views(b"\n".join(keep)), ids, host, sub)   # 原样查：R2 看得到放行的地址里面
    blanked = blank_allowed_identity(keep)
    if blanked != keep:   # 有放行的地址：R1 换成拿掉那个地址以后查出来的，R2 仍用原样查出来的
        r1 = []
        check_views(loc, make_views(b"\n".join(blanked)), ids, host, r1)
        sub = [f for f in sub if f[0] != "R1"] + [f for f in r1 if f[0] == "R1"]
    check_views("commit:%s（说明）" % sha[:7], make_views(blank_allowed_trailers(msg)), ids, host, sub)
    soft = historical and not strict
    fails.extend(f for f in sub if not (soft and f[0] == "R1"))
    return soft and any(f[0] == "R1" for f in sub)


def check_commits(root, commits, strict, ids, host, fails, warns):
    history = set()
    if HISTORY_BASELINE:
        try:
            history = set(git(root, "rev-list", HISTORY_BASELINE).split())
        except GitError:
            pass  # 基线不在这个仓库里：没有历史提交，全部按新提交查
    n_old = sum(check_commit(root, c, c in history, strict, ids, host, fails) for c in commits)
    if n_old:
        warns.append("%d 个历史提交（%s 及之前）的提交记录里有非示例邮箱：推送前必须处理（DECISIONS D-009）；"
                     "加 --strict-history 会把它们算作违规" % (n_old, HISTORY_BASELINE[:7]))


# ---------- 两个模式 ----------

def read_disk(root, path):
    full = os.path.join(root, path)
    if os.path.islink(full):
        return os.fsencode(os.readlink(full))
    if os.path.isfile(full):
        with open(full, "rb") as f:
            return f.read()
    return None


def run_precommit(root, ids, host, fails):
    n_files = n_wf = 0
    for entry in git(root, "ls-files", "-s", "-z").split("\0"):
        if not entry:
            continue
        meta, path = entry.split("\t", 1)
        mode, sha, stage = meta.split()
        loc = "index:" + path + ("（冲突阶段 %s）" % stage if stage != "0" else "")
        data = None if mode == "160000" else git_bytes(root, "cat-file", "blob", sha)  # 子模块只是一个提交哈希
        n_files += 1
        n_wf += check_file(loc, path, data, ids, host, fails)
    for path in git(root, "diff", "--name-only", "-z").split("\0"):
        data = read_disk(root, path) if path else None
        if data is not None:  # 磁盘上删掉了的不查
            n_files += 1
            n_wf += check_file(path, path, data, ids, host, fails)
    for path in git(root, "ls-files", "-o", "--exclude-standard", "-z").split("\0"):
        if path:
            n_files += 1
            n_wf += check_file(path, path, read_disk(root, path), ids, host, fails)
    try:
        commits = git(root, "rev-list", "HEAD").split()
    except GitError:
        commits = []  # 还没有任何提交
    return commits, "默认（暂存区 + 未暂存改动 + 未跟踪新文件 + HEAD 全部提交的提交记录）", n_files, n_wf


def run_range(root, rng, ids, host, fails):
    commits = git(root, "rev-list", "--reverse", rng).split()
    done = set()  # (内容哈希, 路径)：同一路径同一内容只查一次
    n_entries = n_wf = 0
    for c in commits:
        for entry in git_bytes(root, "ls-tree", "-r", "-z", "--full-tree", c).split(b"\0"):
            if not entry:
                continue
            meta, path = entry.split(b"\t", 1)
            mode, typ, sha = meta.decode().split()
            path = path.decode("utf-8", "replace")
            n_entries += 1
            if (sha, path) not in done:
                done.add((sha, path))
                data = git_bytes(root, "cat-file", "blob", sha) if typ == "blob" else None  # 子模块只查路径名
                n_wf += check_file("%s:%s" % (c[:7], path), path, data, ids, host, fails)
    # 旧做法（扫描范围里的全部新对象）只留这一段：范围里有直接指向文件内容的标签时（比如 --range=--all），
    # 那份内容不在任何提交的树里，上面查不到。它没有路径，只按内容查（selftest.md 第 7 节 T 样本）。
    seen = {sha for sha, _ in done} | set(commits)
    rest = [o for o in git(root, "rev-list", "--objects", "--no-object-names", rng).split() if o not in seen]
    loose = [l.split()[0] for l in git(root, "cat-file", "--batch-check", stdin="\n".join(rest).encode()).splitlines()
             if l.split()[1:2] == ["blob"]] if rest else []
    for sha in loose:
        n_wf += check_file("blob:%s" % sha[:7], "", git_bytes(root, "cat-file", "blob", sha), ids, host, fails)
    mode = "提交范围 %s（%d 个提交，整棵树共 %d 个文件条目，同一路径同一内容只查一次；不在任何提交里的文件内容 %d 份）" % (
        rng, len(commits), n_entries, len(loose))
    return commits, mode, len(done) + len(loose), n_wf


# ---------- 主程序 ----------

def mask(s, ids, host):
    """打印位置（路径）时，把里面的白名单 ID、主机名、*.app.n8n.cloud、像 ID 的片段、邮箱遮掉。"""
    for i in sorted(ids, key=len, reverse=True):
        s = re.sub(re.escape(i), "<白名单ID>", s, flags=re.IGNORECASE)
    if host:
        s = re.sub(re.escape(host), "<实例主机名>", s, flags=re.IGNORECASE)
    s = N8N_CLOUD_HOST_RE.sub("<*.app.n8n.cloud>", s)
    for t in set(rules.id_like_tokens(s)):
        s = s.replace(t, "<像ID>")
    return EMAIL_RE.sub("<邮箱>", s)


def run(root, ids_path, allow_missing_ids, rng=None, strict=False, out=sys.stdout):
    fails, warns = [], []
    ids, host = set(), None
    if os.path.exists(ids_path):
        ids, _, host = rules.load_ids(ids_path)
    elif allow_missing_ids:
        warns.append("没有白名单 %s，R2 只查通用主机名和 JSON 字段" % ids_path)
    else:
        fails.append(("R2", ids_path, 1, "白名单文件不存在，无法检查 ID（加 --allow-missing-ids 可降为警告）"))

    git(root, "rev-parse", "--git-dir")  # 不是 git 仓库就报运行出错
    if rng:
        commits, mode, n_files, n_wf = run_range(root, rng, ids, host, fails)
        if not commits:
            warns.append("范围 %s 里没有提交（方向写反了？）" % rng)
    else:
        commits, mode, n_files, n_wf = run_precommit(root, ids, host, fails)
    check_commits(root, commits, strict, ids, host, fails, warns)

    for w in warns:
        print("WARN %s" % w, file=out)
    for rule, loc, ln, msg in fails:
        print("FAIL %s %s:%d %s" % (rule, mask(loc, ids, host), ln, msg), file=out)
    print("模式：%s%s" % (mode, "，--strict-history" if strict else ""), file=out)
    print("检查了 %d 份文件（其中含工作流的 %d 份）、%d 个提交的提交记录，白名单 ID %d 个，违规 %d 条"
          % (n_files, n_wf, len(commits), len(ids), len(fails)), file=out)
    print("结论：%s" % ("通过" if not fails else "不通过"), file=out)
    return 0 if not fails else 1


def main(argv=None):
    ap = argparse.ArgumentParser(description="红线自检（plan.md 4.3 第 1、2、4 条）")
    ap.add_argument("root", nargs="?", default=".")
    ap.add_argument("--ids", default=None, help="白名单路径，默认 <root>/.local/n8n_ids.json")
    ap.add_argument("--range", dest="rng", default=None, help="阶段复核：提交范围，如 main..HEAD")
    ap.add_argument("--strict-history", action="store_true", help="推送前用：历史提交的非示例邮箱也算违规")
    ap.add_argument("--allow-missing-ids", action="store_true")
    a = ap.parse_args(argv)
    root = os.path.abspath(a.root)
    ids_path = a.ids or os.path.join(root, ".local", "n8n_ids.json")
    try:
        return run(root, ids_path, a.allow_missing_ids, a.rng, a.strict_history)
    except GitError as e:
        print("运行出错（%s 是 git 仓库吗？范围写对了吗？）：%s" % (root, e), file=sys.stderr)
        return 3


if __name__ == "__main__":
    sys.exit(main())
