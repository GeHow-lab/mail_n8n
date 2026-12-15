#!/usr/bin/env python3
"""推送前补红线自检三处缺口（reviews/S0_r4.md 第 1–3 条）的样本；后面加了作者、提交者行放行
托管平台隐私邮箱（DECISIONS D-031）的样本。

用法（仓库根目录）：python3 evidence/prepub/gate_samples.py [另一份 check_redlines.py 的路径]
每个样本在系统临时目录里新建一个 git 仓库，放进一份合成内容，跑 scripts/check_redlines.py，
把退出码和预期比。全部符合退出 0，有一个不符合退出 1。样本用完就删，不写进本仓库。
样本里的地址都是合成的，域名用保留的 .invalid；本文件里把 @ 拆开拼，免得自己触发 R1。
"""
import json
import os
import shutil
import subprocess
import sys
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
CHECK = os.path.join(HERE, "..", "..", "scripts", "check_redlines.py")
if len(sys.argv) > 1:   # 可以另给一份 check_redlines.py 的路径（比如补之前的版本），用来对照
    CHECK = sys.argv[1]
AT = "@"
OK_ADDR = "noreply" + AT + "anthropic.com"          # 署名行里唯一放行的地址
BAD_DOM = "corp.invalid"                             # 不在示例域名里
TRAILER = "Co-Authored-By: Claude Example <%s>" % OK_ADDR
PRIV_DOM = ".".join(("users", "noreply", "github", "com"))
PRIV_ADDR = "12345+sample-user" + AT + PRIV_DOM       # 托管平台隐私邮箱的写法（合成的）：数字 ID + 加号 + 用户名
ENV = dict(os.environ, GIT_AUTHOR_NAME="Sample", GIT_AUTHOR_EMAIL="sample" + AT + "example.com",
           GIT_COMMITTER_NAME="Sample", GIT_COMMITTER_EMAIL="sample" + AT + "example.com",
           GIT_CONFIG_GLOBAL=os.devnull, GIT_CONFIG_SYSTEM=os.devnull)


def git(repo, *args, env=None, data=None):
    p = subprocess.run(["git", "-C", repo] + list(args), input=data, capture_output=True, env=env or ENV)
    if p.returncode != 0:
        raise SystemExit("git %s 失败：%s" % (args, p.stderr.decode("utf-8", "replace")[:300]))
    return p.stdout


FAKE_ID = "Zx9" + "Qw7Er5Ty3Ui1Op"                    # 假的白名单 ID（拆开拼，本仓库的白名单里没有）
FAKE_HOST = ".".join(("sample-desk", "invalid"))        # 假的实例主机名
CLOUD_HOST = ".".join(("sample", "app", "n8n", "cloud"))  # 通用规则会拦的主机名写法


def check(repo, *args):
    """每个样本都带一份假白名单（放在样本仓库的 .git 目录里，不算仓库文件）。"""
    ids = os.path.join(repo, ".git", "fake_ids.json")
    if not os.path.exists(ids):
        with open(ids, "w") as f:
            json.dump({"instance_host": FAKE_HOST, "workflows": {"sample": FAKE_ID}}, f)
    p = subprocess.run([sys.executable, "-B", CHECK, repo, "--ids", ids] + list(args), capture_output=True)
    return p.returncode


def new_repo():
    repo = tempfile.mkdtemp(prefix="prepub_gate_")
    git(repo, "init", "-q", "-b", "main")
    with open(os.path.join(repo, "README.md"), "w") as f:
        f.write("sample\n")
    git(repo, "add", "README.md")
    git(repo, "commit", "-q", "-m", "base")
    return repo


def commit_msg(repo, msg, env=None):
    git(repo, "commit", "-q", "--allow-empty", "--cleanup=verbatim", "-F", "-", env=env, data=msg.encode("utf-8"))


def sample_message(msg):
    """提交说明样本：默认模式（查 HEAD 的全部提交记录）和范围模式各跑一次。"""
    repo = new_repo()
    try:
        commit_msg(repo, msg)
        return check(repo), check(repo, "--range", "HEAD")
    finally:
        shutil.rmtree(repo, ignore_errors=True)


def sample_file(path, content, commit_env=None):
    """文件样本：先只暂存跑默认模式，再提交跑范围模式。path 可以带换行。"""
    repo = new_repo()
    try:
        full = os.path.join(repo, path)
        os.makedirs(os.path.dirname(full), exist_ok=True)
        with open(full, "wb") as f:
            f.write(content.encode("utf-8"))
        git(repo, "add", "-A")
        a = check(repo)
        git(repo, "commit", "-q", "-m", "add sample", env=commit_env)
        return a, check(repo, "--range", "HEAD")
    finally:
        shutil.rmtree(repo, ignore_errors=True)


def sample_identity(email, committer_email=None, name="Sample"):
    """作者、提交者的邮箱样本。不另给提交者邮箱时两个一样。"""
    repo = new_repo()
    try:
        env = dict(ENV, GIT_AUTHOR_EMAIL=email, GIT_COMMITTER_EMAIL=committer_email or email,
                   GIT_AUTHOR_NAME=name, GIT_COMMITTER_NAME=name)
        commit_msg(repo, "identity sample\n", env=env)
        return check(repo), check(repo, "--range", "HEAD")
    finally:
        shutil.rmtree(repo, ignore_errors=True)


def sample_raw_commit(build):
    """手写提交对象的样本（git commit 写不出来的头部）。build(tree, parent, ident) 给出整个对象的字节，
    ident 是一行正常身份的后半截（"名字 <隐私邮箱> 时间 时区"）。用 hash-object --literally 写进去，
    把 main 指过去，再跑两种模式。"""
    repo = new_repo()
    try:
        parent = git(repo, "rev-parse", "HEAD").decode().strip()
        tree = git(repo, "rev-parse", "HEAD^{tree}").decode().strip()
        ident = "Sample <%s> 1700000000 +0000" % PRIV_ADDR
        raw = build(tree, parent, ident)
        sha = git(repo, "hash-object", "--literally", "-t", "commit", "-w", "--stdin", data=raw).decode().strip()
        git(repo, "update-ref", "refs/heads/main", sha)
        return check(repo), check(repo, "--range", "HEAD")
    finally:
        shutil.rmtree(repo, ignore_errors=True)


def raw_commit(extra=b"", author=None, committer=None, swap=False):
    """正常的头部（tree、parent、author、committer）后面接 extra 那几行。author、committer 可以整行另给。"""
    def build(tree, parent, ident):
        a = author if author is not None else ("author " + ident).encode("utf-8")
        c = committer if committer is not None else ("committer " + ident).encode("utf-8")
        ident_lines = [c, a] if swap else [a, c]
        head = [("tree " + tree).encode(), ("parent " + parent).encode()] + ident_lines
        if extra:
            head.append(extra if isinstance(extra, bytes) else extra(ident))
        return b"\n".join(head) + b"\n\nraw sample\n"
    return build


SAMPLES = []   # (编号, 说明, 预期退出码, 取结果的函数)


def add(code, note, expect, fn):
    SAMPLES.append((code, note, expect, fn))


# ---- 第 1 条：署名行 ----
add("T1", "正常：正文之后空一行，末尾一行署名", 0,
    lambda: sample_message("subject\n\nbody line\n\n%s\n" % TRAILER))
add("T2", "正常：末尾署名段两行，另一行是示例域名", 0,
    lambda: sample_message("subject\n\nbody\n\nReviewed-by: Dev <dev%sexample.com>\n%s\n" % (AT, TRAILER)))
add("T3", "同样的一行写在正文中间（后面还有一段）", 1,
    lambda: sample_message("subject\n\n%s\n\nmore body text\n" % TRAILER))
add("T4", "末尾一行以署名前缀开头，后面是一句话带那个地址", 1,
    lambda: sample_message("subject\n\nbody\n\nCo-Authored-By: write to %s for details\n" % OK_ADDR))
add("T5", "最后一段里有署名行，也有不是「键: 值」的句子", 1,
    lambda: sample_message("subject\n\nbody\n\n%s\nplease contact the address above\n" % TRAILER))
add("T6", "署名行的名字位置塞了别的非示例地址", 1,
    lambda: sample_message("subject\n\nbody\n\nCo-Authored-By: dev%s%s <%s>\n" % (AT, BAD_DOM, OK_ADDR)))
add("T7", "末尾署名段里另一行是非示例地址", 1,
    lambda: sample_message("subject\n\nbody\n\n%s\nReviewed-by: Dev <dev%s%s>\n" % (TRAILER, AT, BAD_DOM)))
add("T8", "整个说明只有署名这一行（没有空行隔开，算标题）", 1,
    lambda: sample_message("%s\n" % TRAILER))
add("T9", "小写前缀（原来就拦）", 1,
    lambda: sample_message("subject\n\nbody\n\n%s\n" % TRAILER.replace("Co-Authored-By", "co-authored-by")))
add("T10", "署名行尖括号后面多了字", 1,
    lambda: sample_message("subject\n\nbody\n\n%s and friends\n" % TRAILER))

add("T11", "署名行的名字位置写了假的实例主机名（reviews/prepub_r1.md 第 1 条）", 1,
    lambda: sample_message("subject\n\nbody\n\nCo-Authored-By: %s <%s>\n" % (FAKE_HOST, OK_ADDR)))
add("T12", "署名行的名字位置写了假的白名单 ID", 1,
    lambda: sample_message("subject\n\nbody\n\nCo-Authored-By: bot %s <%s>\n" % (FAKE_ID, OK_ADDR)))
add("T13", "署名行的名字位置写了 URL 编码的非示例地址", 1,
    lambda: sample_message("subject\n\nbody\n\nCo-Authored-By: dev%%40%s <%s>\n" % (BAD_DOM, OK_ADDR)))
add("T14", "署名行的名字位置写了 *.app.n8n.cloud 主机名", 1,
    lambda: sample_message("subject\n\nbody\n\nCo-Authored-By: %s <%s>\n" % (CLOUD_HOST, OK_ADDR)))
add("T15", "对照：正文里写了假的白名单 ID，末尾署名正常", 1,
    lambda: sample_message("subject\n\nsee %s\n\n%s\n" % (FAKE_ID, TRAILER)))

# ---- 第 2 条：邮箱本地部分的少见字符 ----
add("E1", "文件里：本地部分以撇号结尾，域名不在示例里", 1,
    lambda: sample_file("notes.txt", "contact: tester'%s%s\n" % (AT, BAD_DOM)))
add("E2", "文件里：带撇号的示例域名地址", 0,
    lambda: sample_file("notes.txt", "contact: o'brien%sexample.com\n" % AT))
add("E3", "提交说明里：本地部分以撇号结尾", 1,
    lambda: sample_message("subject\n\nask tester'%s%s\n" % (AT, BAD_DOM)))
add("E4", "作者和提交者邮箱：本地部分以撇号结尾", 1,
    lambda: sample_identity("tester'%s%s" % (AT, BAD_DOM)))
for _i, _ch in enumerate("!#$&*/=?^`{|}~"):
    add("E5.%d" % (_i + 1), "文件里：本地部分以 %s 结尾" % ("竖线" if _ch == "|" else _ch), 1,
        (lambda ch: lambda: sample_file("notes.txt", "contact: tester%s%s%s\n" % (ch, AT, BAD_DOM)))(_ch))
add("E7", "文件里：加引号的本地部分（引号里有空格）", 1,
    lambda: sample_file("notes.txt", 'contact: "test er"%s%s\n' % (AT, BAD_DOM)))
add("E8", "文件里：JSON 字符串以 @ 开头的节点类型名（不是邮箱）", 0,
    lambda: sample_file("notes.json", '{"type": "%sn8n/n8n-nodes-langchain.agent"}\n' % AT))
add("E9", "文件里：两个地址连写，前一个是示例域名，后一个不是（reviews/prepub_r1.md 第 2 条）", 1,
    lambda: sample_file("notes.txt", "x ?%sexample.com%s%s\n" % (AT, AT, BAD_DOM)))
add("E10", "文件里：同上，后一个域名带子域名", 1,
    lambda: sample_file("notes.txt", "x ?%sexample.com%ssub.%s\n" % (AT, AT, BAD_DOM)))
add("E11", "对照：两个地址连写，两个都是示例域名", 0,
    lambda: sample_file("notes.txt", "x a%sexample.com%sexample.org\n" % (AT, AT)))
add("E6", "文件里：版本号写法 pkg@1.2.34（不是邮箱）", 0,
    lambda: sample_file("notes.txt", "install pkg%s1.2.34 first\n" % AT))

# ---- 第 3 条：workflows/ 下文件名带换行 ----
add("W1", "workflows/ 下文件名中间带换行的 .json，内容是 {}", 1,
    lambda: sample_file("workflows/a\nb.json", "{}"))
add("W2", "workflows/ 下文件名末尾带换行的 .json，内容是 {}", 1,
    lambda: sample_file("workflows/a.json\n", "{}"))
add("W3", "workflows/ 下文件名带制表符的 .json，内容是 {}", 1,
    lambda: sample_file("workflows/a\tb.json", "{}"))
add("W6", "workflows/ 下扩展名中间插了不换行空格 U+00A0 的 .json，内容是 {}（reviews/prepub_r1.md 第 3 条）", 1,
    lambda: sample_file("workflows/a.js\u00a0on", "{}"))
add("W7", "workflows/ 下扩展名中间插了控制字符 U+0080 的 .json，内容是 {}", 1,
    lambda: sample_file("workflows/a.js\u0080on", "{}"))
add("W8", "workflows/ 下扩展名中间插了零宽空格 U+200B 的 .json，内容是 {}", 1,
    lambda: sample_file("workflows/a.js\u200bon", "{}"))
add("W4", "对照：docs/ 下文件名带换行的 .json，内容是 {}（不是工作流路径）", 0,
    lambda: sample_file("docs/a\nb.json", "{}"))
add("W5", "对照：workflows/ 下的说明文件", 0,
    lambda: sample_file("workflows/README.md", "exports live here\n"))

# ---- D-031：作者、提交者行放行托管平台的隐私邮箱 ----
add("H1", "作者和提交者的邮箱都是隐私邮箱的写法（数字 ID + 加号 + 用户名）", 0,
    lambda: sample_identity(PRIV_ADDR))
add("H2", "不带数字 ID 的旧写法（用户名@同一个域名）", 1,
    lambda: sample_identity("sample-user" + AT + PRIV_DOM))
add("H3", "文件内容里出现同样的地址", 1,
    lambda: sample_file("notes.txt", "contact: %s\n" % PRIV_ADDR))
add("H4", "提交说明正文里出现同样的地址", 1,
    lambda: sample_message("subject\n\nwrite to %s\n" % PRIV_ADDR))
add("H5", "末尾署名行用了这个地址（署名行只放行 Anthropic 的那一个）", 1,
    lambda: sample_message("subject\n\nbody\n\nCo-Authored-By: Someone <%s>\n" % PRIV_ADDR))
add("H6", "作者是隐私邮箱，提交者是非示例地址", 1,
    lambda: sample_identity(PRIV_ADDR, committer_email="dev" + AT + BAD_DOM))
add("H7", "邮箱是隐私邮箱，名字位置塞了非示例地址", 1,
    lambda: sample_identity(PRIV_ADDR, name="dev" + AT + BAD_DOM))
add("H8", "邮箱是隐私邮箱，名字位置写了假的白名单 ID", 1,
    lambda: sample_identity(PRIV_ADDR, name="bot " + FAKE_ID))
add("H9", "域名后面多了一截", 1,
    lambda: sample_identity(PRIV_ADDR + "." + BAD_DOM))
add("H10", "域名写成大写", 1,
    lambda: sample_identity("12345+sample-user" + AT + PRIV_DOM.upper()))
add("H11", "用户名位置带点（不是用户名的样子）", 1,
    lambda: sample_identity("12345+sample.user" + AT + PRIV_DOM))
add("H12", "尖括号里前面还有一个地址", 1,
    lambda: sample_identity("x" + AT + PRIV_ADDR))
add("H13", "加号前面不是数字", 1,
    lambda: sample_identity("abc+sample-user" + AT + PRIV_DOM))
add("H14", "对照：邮箱是隐私邮箱，名字位置写了示例域名的地址", 0,
    lambda: sample_identity(PRIV_ADDR, name="dev" + AT + "example.com"))

# ---- 审查第 3 轮（reviews/prepub_r3.md）以后加的：头部结构不正常时不放行；放行的地址照常查 R2 ----
add("H15", "正常的两行身份后面多了一行 author（也是隐私邮箱的写法）", 1,
    lambda: sample_raw_commit(raw_commit(extra=lambda ident: ("author " + ident).encode("utf-8"))))
add("H16", "正常的两行身份后面多了一行 committer（也是隐私邮箱的写法）", 1,
    lambda: sample_raw_commit(raw_commit(extra=lambda ident: ("committer " + ident).encode("utf-8"))))
add("H17", "连着两行 author，没有 committer", 1,
    lambda: sample_raw_commit(raw_commit(committer=("author Sample <%s> 1700000000 +0000" % PRIV_ADDR).encode("utf-8"))))
add("H18", "author 行的名字里有 NUL 字节", 1,
    lambda: sample_raw_commit(raw_commit(author=("author Sam\x00ple <%s> 1700000000 +0000" % PRIV_ADDR).encode("utf-8"))))
add("H19", "后面多了一行以空格开头的续行，写成身份行的样子", 1,
    lambda: sample_raw_commit(raw_commit(extra=lambda ident: (" author " + ident).encode("utf-8"))))
add("H20", "隐私邮箱的用户名位置是假的白名单 ID（应当报 R2）", 1,
    lambda: sample_identity("12345+" + FAKE_ID + AT + PRIV_DOM))
add("H21", "对照：正常的两行身份后面有一行别的头部（encoding），没有地址", 0,
    lambda: sample_raw_commit(raw_commit(extra=b"encoding UTF-8")))
add("H22", "committer 行在 author 行前面（顺序反了）", 1,
    lambda: sample_raw_commit(raw_commit(swap=True)))
add("H23", "后面多了一行以 parent 开头的行，里面是非示例地址（不在开头的 parent 行照常查）", 1,
    lambda: sample_raw_commit(raw_commit(extra=("parent dev" + AT + BAD_DOM).encode("utf-8"))))
add("H24", "对照：手写的正常头部，两行身份都是隐私邮箱", 0,
    lambda: sample_raw_commit(raw_commit()))
_EX = ("Sample <sample%sexample.com> 1700000000 +0000" % AT).encode("utf-8")
add("H25", "身份是示例域名的地址，后面多了一行以 parent 开头的行，里面是非示例地址（以前这种行整行跳过）", 1,
    lambda: sample_raw_commit(raw_commit(author=b"author " + _EX, committer=b"committer " + _EX,
                                         extra=("parent dev" + AT + BAD_DOM).encode("utf-8"))))

# ---- 审查第 4 轮（reviews/prepub_r4.md 第 1 条）以后加的：两行身份有一行畸形，另一行也不放行 ----
_PRIV_C = ("committer Sample <%s> 1700000000 +0000" % PRIV_ADDR).encode("utf-8")
_PRIV_A = ("author Sample <%s> 1700000000 +0000" % PRIV_ADDR).encode("utf-8")
add("H26", "author 行是示例域名的地址、名字里有 NUL 字节，committer 行是隐私邮箱", 1,
    lambda: sample_raw_commit(raw_commit(author=("author Sam\x00ple <sample%sexample.com> 1700000000 +0000" % AT).encode("utf-8"),
                                         committer=_PRIV_C)))
add("H27", "author 行是示例域名的地址、缺时间和时区，committer 行是隐私邮箱", 1,
    lambda: sample_raw_commit(raw_commit(author=("author Sample <sample%sexample.com>" % AT).encode("utf-8"), committer=_PRIV_C)))
add("H28", "committer 行是示例域名的地址、缺时区，author 行是隐私邮箱", 1,
    lambda: sample_raw_commit(raw_commit(author=_PRIV_A,
                                         committer=("committer Sample <sample%sexample.com> 1700000000" % AT).encode("utf-8"))))
add("H29", "两行都是隐私邮箱，author 的名字里有控制字符 U+0085", 1,
    lambda: sample_raw_commit(raw_commit(author=("author Sam\u0085ple <%s> 1700000000 +0000" % PRIV_ADDR).encode("utf-8"))))
add("H30", "两行都是隐私邮箱，author 的名字里有零宽空格 U+200B", 1,
    lambda: sample_raw_commit(raw_commit(author=("author Sam\u200bple <%s> 1700000000 +0000" % PRIV_ADDR).encode("utf-8"))))
add("H31", "两行都是隐私邮箱，author 的名字不是合法的 UTF-8", 1,
    lambda: sample_raw_commit(raw_commit(author=b"author Sam\xffple <" + PRIV_ADDR.encode("utf-8") + b"> 1700000000 +0000")))
add("H32", "两行都是隐私邮箱，时区后面多了字", 1,
    lambda: sample_raw_commit(raw_commit(author=_PRIV_A + b" extra")))
add("H33", "对照：两行都是隐私邮箱，名字里有非 ASCII 的字母", 0,
    lambda: sample_raw_commit(raw_commit(author=("author Zo\u00eb \u4f5c\u8005 <%s> 1700000000 +0000" % PRIV_ADDR).encode("utf-8"))))
add("H34", "对照：author 是示例域名的地址，committer 是隐私邮箱，两行都正常", 0,
    lambda: sample_raw_commit(raw_commit(author=("author Sample <sample%sexample.com> 1700000000 +0000" % AT).encode("utf-8"),
                                         committer=_PRIV_C)))

# ---- 审查第 5 轮（reviews/prepub_r5.md 第 1 条）以后加的：名字末尾和地址开头各半个字符 ----
add("H35", "author 行是示例域名的地址，名字末尾和地址开头各是一个两字节字符的一半；committer 行是隐私邮箱", 1,
    lambda: sample_raw_commit(raw_commit(author=b"author Sam\xc3 <\xa9sample" + AT.encode() + b"example.com> 1700000000 +0000",
                                         committer=_PRIV_C)))
add("H36", "同上，三字节字符拆成前两个字节和后一个字节", 1,
    lambda: sample_raw_commit(raw_commit(author=b"author Sam\xe4\xbd <\x9csample" + AT.encode() + b"example.com> 1700000000 +0000",
                                         committer=_PRIV_C)))
add("H37", "对照：author 行是示例域名的地址，名字里有完整的两字节、三字节字符；committer 行是隐私邮箱", 0,
    lambda: sample_raw_commit(raw_commit(author=b"author Sam\xc3\xa9 \xe4\xbd\x9c <sample" + AT.encode() + b"example.com> 1700000000 +0000",
                                         committer=_PRIV_C)))

# ---- 审查第 6 轮（reviews/prepub_r6.md 的 P3）以后加的：名字是空的 ----
add("H38", "两行都是隐私邮箱，author 的名字是空的", 1,
    lambda: sample_raw_commit(raw_commit(author=("author  <%s> 1700000000 +0000" % PRIV_ADDR).encode("utf-8"))))


def main():
    bad = 0
    print("| 编号 | 样本 | 预期 | 默认模式 | 范围模式 | 结果 |")
    print("|---|---|---|---|---|---|")
    for code, note, expect, fn in SAMPLES:
        a, b = fn()
        ok = a == expect and b == expect
        bad += not ok
        print("| %s | %s | %d | %d | %d | %s |" % (code, note, expect, a, b, "符合" if ok else "不符合"))
    print("\n样本 %d 个，不符合 %d 个" % (len(SAMPLES), bad))
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
