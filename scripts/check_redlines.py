#!/usr/bin/env python3
"""红线自检：机器检查 plan.md 第 4.3 节的第 1、2、4 条。

用法：
    python3 scripts/check_redlines.py [仓库根目录] [--ids .local/n8n_ids.json]

检查内容：
  R1 邮箱域名：仓库文件里出现的邮箱地址，域名只能是 example.com / example.org / example.net
     （含它们的子域名）。
  R2 实例信息：仓库文件和提交说明里不能出现白名单 .local/n8n_ids.json 里的任何 ID 和实例主机名；
     也不能出现任何 *.app.n8n.cloud 主机名。白名单缺失时报错（加 --allow-missing-ids 可降为警告）。
  R4 工作流：workflows/*.json 里不能有能对外发消息的节点（按节点类型名单和发送类操作判断），
     不能有"已发布"的标记（active 为 true、activeVersionId 非空、publicationStatus 为已发布）。

"仓库文件"指 git 跟踪的文件加上未被 .gitignore 忽略的新文件；.local/ 已被忽略，不在范围内。
只用 Python 标准库，兼容 Python 3.9。

退出码：0 全部通过；1 有违规；3 运行出错（不是 git 仓库等）。
输出：每条违规一行  FAIL <规则> <文件>:<行号> <说明>。不打印命中的 ID 本身。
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

TEXT_SUFFIX_SKIP = {".png", ".jpg", ".jpeg", ".gif", ".pdf", ".zip", ".mp4", ".mov", ".ico"}


def git(root, *args):
    return subprocess.run(["git", "-C", root] + list(args), check=True,
                          stdout=subprocess.PIPE, stderr=subprocess.PIPE).stdout.decode("utf-8", "replace")


def repo_files(root):
    out = git(root, "ls-files", "-co", "--exclude-standard", "-z")
    files = [p for p in out.split("\0") if p]
    return sorted(p for p in files if os.path.isfile(os.path.join(root, p)))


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


def read_text(path):
    if os.path.splitext(path)[1].lower() in TEXT_SUFFIX_SKIP:
        return None
    try:
        with open(path, encoding="utf-8") as f:
            return f.read()
    except (UnicodeDecodeError, OSError):
        return None


def line_of(text, needle):
    i = text.find(needle)
    return text.count("\n", 0, i) + 1 if i >= 0 else 1


def domain_ok(domain):
    d = domain.lower()
    return any(d == a or d.endswith("." + a) for a in ALLOWED_EMAIL_DOMAINS)


def check_emails(rel, text, fails):
    for ln, line in enumerate(text.splitlines(), 1):
        for m in EMAIL_RE.finditer(line):
            if not domain_ok(m.group(2)):
                fails.append(("R1", rel, ln, "邮箱域名不在 example.com/.org/.net：%s" % m.group(2)))


def check_instance(rel, text, ids, host, fails):
    for ln, line in enumerate(text.splitlines(), 1):
        if host and host in line:
            fails.append(("R2", rel, ln, "出现实例主机名"))
        elif N8N_CLOUD_HOST_RE.search(line):
            fails.append(("R2", rel, ln, "出现 *.app.n8n.cloud 主机名"))
        for i in ids:
            if i in line:
                fails.append(("R2", rel, ln, "出现白名单里的 n8n ID（长度 %d）" % len(i)))


def check_commit_messages(root, ids, host, fails):
    try:
        log = git(root, "log", "--format=%h%x00%B%x01")
    except subprocess.CalledProcessError:
        return
    for entry in log.split("\x01"):
        if "\x00" not in entry:
            continue
        h, body = entry.strip("\n").split("\x00", 1)
        bad = (host and host in body) or N8N_CLOUD_HOST_RE.search(body) or any(i in body for i in ids)
        if bad:
            fails.append(("R2", "commit:" + h, 1, "提交说明里出现实例主机名或 n8n ID"))


def node_base(t):
    base = t.split(".")[-1].lower()
    for suf in ("trigger", "tool"):
        if base.endswith(suf) and base != suf:
            base = base[: -len(suf)]
    return base


def check_workflow(rel, text, fails):
    try:
        wf = json.loads(text)
    except ValueError as e:
        fails.append(("R4", rel, 1, "不是合法 JSON：%s" % e))
        return
    if isinstance(wf, dict) and "workflow" in wf and isinstance(wf["workflow"], dict):
        wf = wf["workflow"]
    if not isinstance(wf, dict):
        fails.append(("R4", rel, 1, "顶层不是对象"))
        return
    if wf.get("active") is True:
        fails.append(("R4", rel, line_of(text, '"active"'), "active 为 true（已发布）"))
    if wf.get("activeVersionId"):
        fails.append(("R4", rel, line_of(text, '"activeVersionId"'), "activeVersionId 非空（已发布）"))
    ps = wf.get("publicationStatus")
    if isinstance(ps, dict) and ps.get("status") not in (None, "not_published"):
        fails.append(("R4", rel, line_of(text, '"publicationStatus"'), "publicationStatus 不是 not_published"))
    for n in wf.get("nodes") or []:
        t = str(n.get("type", ""))
        name = str(n.get("name", ""))
        ln = line_of(text, '"name": "%s"' % name) if name else 1
        if node_base(t) in MESSAGING_NODE_BASES:
            fails.append(("R4", rel, ln, "能对外发消息的节点：%s（%s）" % (name, t)))
            continue
        op = str((n.get("parameters") or {}).get("operation", "")).lower()
        if op in SEND_OPERATIONS:
            fails.append(("R4", rel, ln, "节点 %s 的操作是 %s（发送类）" % (name, op)))


def run(root, ids_path, allow_missing_ids, out=sys.stdout):
    fails, warns = [], []
    ids, host = set(), None
    if os.path.exists(ids_path):
        ids, host = load_ids(ids_path)
    elif allow_missing_ids:
        warns.append("没有白名单 %s，R2 只查通用主机名" % ids_path)
    else:
        fails.append(("R2", ids_path, 1, "白名单文件不存在，无法检查 ID（加 --allow-missing-ids 可降为警告）"))

    files = repo_files(root)
    for rel in files:
        text = read_text(os.path.join(root, rel))
        if text is None:
            continue
        check_emails(rel, text, fails)
        check_instance(rel, text, ids, host, fails)
        if rel.startswith("workflows/") and rel.endswith(".json"):
            check_workflow(rel, text, fails)
    check_commit_messages(root, ids, host, fails)

    for w in warns:
        print("WARN %s" % w, file=out)
    for rule, f, ln, msg in fails:
        print("FAIL %s %s:%d %s" % (rule, f, ln, msg), file=out)
    wf_count = len([f for f in files if f.startswith("workflows/") and f.endswith(".json")])
    print("检查了 %d 个文件（其中工作流 %d 个），白名单 ID %d 个，违规 %d 条"
          % (len(files), wf_count, len(ids), len(fails)), file=out)
    print("结论：%s" % ("通过" if not fails else "不通过"), file=out)
    return 0 if not fails else 1


def main(argv=None):
    ap = argparse.ArgumentParser(description="红线自检（plan.md 4.3 第 1、2、4 条）")
    ap.add_argument("root", nargs="?", default=".")
    ap.add_argument("--ids", default=None, help="白名单路径，默认 <root>/.local/n8n_ids.json")
    ap.add_argument("--allow-missing-ids", action="store_true")
    a = ap.parse_args(argv)
    root = os.path.abspath(a.root)
    ids_path = a.ids or os.path.join(root, ".local", "n8n_ids.json")
    try:
        return run(root, ids_path, a.allow_missing_ids)
    except subprocess.CalledProcessError as e:
        print("运行出错（%s 是 git 仓库吗？）：%s" % (root, e.stderr.decode("utf-8", "replace").strip()),
              file=sys.stderr)
        return 3


if __name__ == "__main__":
    sys.exit(main())
