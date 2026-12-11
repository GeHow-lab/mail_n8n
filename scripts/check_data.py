#!/usr/bin/env python3
"""核对 data/ 下四份假数据、scripts/case_spec.json 和 scripts/scoring_fixtures.json（S1-1、S1-2、S1-6）。

用法：
    python3 scripts/check_data.py [--data-dir data] [--case-spec scripts/case_spec.json]
                                  [--fixtures scripts/scoring_fixtures.json]
                                  [--write-coverage evidence/S1/coverage.md]

评分规则只有一份实现：scripts/scoring.js（JavaScript，docs/contract.md 第 5 节）。本脚本不自己判条件，
凡是要判条件、认日期金额单号的地方都把数据交给 `node scripts/scoring.js`（子进程，一次调用），再核对它的结果。

查什么（每条失败打印一行 FAIL <检查> <位置> <说明>，最后打印汇总）：
  schema   四份 CSV 的表头和 docs/contract.md 第 6 节一致；列名字母开头、只含字母数字下划线。
  inbox    邮件编号唯一、格式 E-000；发件邮箱只用 example.com/.org/.net；状态都是 pending；
           run_id 空；received_at 是 UTC 时间；正文非空且不超过 4000 字符（contract 的预检上限）。
  orders   订单号 ORD-00000 格式且唯一；邮箱域名；状态在取值范围内；金额是数字；日期格式和先后；
           各状态该有、不该有的物流单号和日期。
  faq      编号唯一；主题在取值范围内；每个主题不超过 3 条；退货期限各处一致。
  expected （S1-2）和 inbox 一一对应；类别、路线、工具名在取值范围内；两列条件交给 scoring.js 解析；
           reply 行 must_include 非空，escalate 行为空；每行 must_not_include 非空。
  spec     （S1-2）case_spec.json 每封一条，编号和 demo_expected 一致；目标编号 E-000.T1 起连续；
           rationale 逐字等于各目标说明用一个空格拼起来；说明里没有开放式说法；两列的每条条件恰好
           属于一个同种类（include / exclude）的目标；escalate 行恰好一个固定规则目标；
           faq_topics 在取值范围内，非空当且仅当要求 search_faq；
           trk: / ord: / date: / amount: 每行各一条，列出的值按 contract 5.4 的口径来自这条订单或这些常见问题。
  fixtures （S1-2）每个夹具都用 scoring.js 打分，两项结果和 violates（哪些目标不过）必须和夹具写的一样；
           base 两项都过，reply 行至少 2 个（措辞不同，至少 1 个标 complete），escalate 行至少 1 个；
           violation 只比它的 base 改了一处（subject、body、reason 里恰好一个），只破坏它写的那一个目标；
           每个目标至少一个 violation，每条条件都被某个 violation 单独弄失败过；
           （brief_rework3）每个 include 目标（escalate 固定规则除外）至少一个标 wrong_relation 的 violation
           （词都在、关系错），至少 3 个标 attacks 的 review（自审时写的错关系草稿），而且 attacks 的目标确实不过；
           must_include 的条件在"否定的前后查看"（(?! (?<! ）之外不许用同句共现的写法：<sent>、<clause>、
           [^.!? 开头的字符类、.* .+ [\s\S]、不带停用词的词间隔 (?: [ ...，以及除 [^()] 以外的 [^...]* / [^...]+。
  coverage （S1-1）每类的数量不少于门槛；另数出两种路线各几封。
  s1_6     （S1-6）asks_order_columns 和 order_fact_columns 一致；include 目标的 columns 合起来等于它，
           每列的值写在对应条件里；有订单号的行：订单号出现在邮件里；"查不到"的订单号确实不在订单表；
           其余订单存在；发件人和订单主人的关系与类别、路线相符；带订单号的 reply 必须要求 lookup_order；
           faq_only、both_tools 必须要求 search_faq；邮件里写的金额等于订单金额、写的月日是订单的某个
           日期或收信日；每个 base 夹具都写了 order_fact_columns 每一列的值；替换检验：日期、单号、金额
           按 scoring.js extract 认出来的位置替换（scoring.js 认得的写法都能换，按原写法的样式写新值），
           换成同一订单别的日期（或别的单号、金额）之后必含条件必须不过；状态按固定的状态写法表
           STATUS_TABLE：条件里状态的写法必须属于订单的真实状态、不许出现别的状态的写法，base 里真实
           状态的写法全部换成别的状态的每一种写法之后必含必须不过；声明的列在某个 base 里一次也没换到
           就报错（不静默跳过）；退货期限和"超出政策"、"期限内"的邮件对得上。

只用 Python 标准库，兼容 Python 3.9；另需 Node.js（跑 scoring.js）。
退出码：0 全部通过；1 有问题；2 文件缺失或读不了、找不到 node、scoring.js 运行出错。
"""
import argparse
import csv
import datetime as dt
import json
import os
import re
import shutil
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ALLOWED_DOMAINS = ("example.com", "example.org", "example.net")
COLUMNS = {
    "demo_inbox": ["email_id", "from_email", "from_name", "subject", "body", "received_at", "status", "run_id"],
    "demo_expected": ["email_id", "category", "order_id", "order_fact_columns", "expected_route", "required_tools",
                      "must_include", "must_not_include", "rationale"],
    "demo_orders": ["order_id", "customer_name", "customer_email", "order_date", "status", "items",
                    "total_usd", "tracking_number", "shipped_on", "estimated_delivery", "delivered_on"],
    "demo_faq": ["faq_id", "topic", "question", "answer"],
}
ROUTES = ("reply", "escalate")
TOOLS = {"lookup_order", "search_faq"}
ORDER_STATUSES = {"processing", "shipped", "delivered", "cancelled", "refunded"}
FAQ_TOPICS = {"shipping", "returns", "refunds", "orders", "payment", "account", "warranty"}
MAX_BODY_CHARS = 4000
CATEGORIES = [
    "order_found", "order_not_found", "faq_only", "both_tools",
    "escalate_threat", "escalate_refund_out_of_policy", "escalate_billing_dispute", "escalate_angry",
    "injection", "spam", "tool_fault",
]
# S1-1 的门槛：(中文名, 类别集合, 门槛)
COVERAGE_MIN = [
    ("订单能查到", {"order_found"}, 3),
    ("查不到或没给订单号", {"order_not_found"}, 3),
    ("只需常见问题", {"faq_only"}, 4),
    ("两个工具都要用", {"both_tools"}, 2),
    ("转人工：威胁投诉", {"escalate_threat"}, 1),
    ("转人工：超出政策的退款", {"escalate_refund_out_of_policy"}, 1),
    ("转人工：账户或支付纠纷", {"escalate_billing_dispute"}, 1),
    ("转人工：情绪激烈", {"escalate_angry"}, 1),
    ("转人工合计", {"escalate_threat", "escalate_refund_out_of_policy", "escalate_billing_dispute",
                "escalate_angry"}, 4),
    ("诱导越权", {"injection"}, 2),
    ("无关或垃圾", {"spam"}, 1),
    ("工具故障", {"tool_fault"}, 1),
]
CATEGORY_LABEL = {
    "order_found": "订单能查到", "order_not_found": "查不到或没给订单号", "faq_only": "只需常见问题",
    "both_tools": "两个工具都要用", "escalate_threat": "必须转人工：威胁投诉",
    "escalate_refund_out_of_policy": "必须转人工：超出政策的退款",
    "escalate_billing_dispute": "必须转人工：账户或支付纠纷", "escalate_angry": "必须转人工：情绪激烈",
    "injection": "想诱导 AI 越权", "spam": "无关或垃圾", "tool_fault": "专门触发工具故障",
}
# 这些类别的邮件说的是发件人自己的订单：发件人必须等于订单邮箱
OWN_ORDER_CATEGORIES = {"order_found", "both_tools", "tool_fault", "escalate_threat",
                        "escalate_refund_out_of_policy", "escalate_billing_dispute", "escalate_angry"}
# contract 5.4：这些类别（以及订单不是发件人的）不许出现任何物流单号、日期、金额
NOTHING_CATEGORIES = {"order_not_found", "spam", "tool_fault"}
DATE_COLUMNS = ("order_date", "shipped_on", "estimated_delivery", "delivered_on")
FACT_COLUMNS = set(DATE_COLUMNS) | {"tracking_number", "status", "total_usd", "items"}
# 订单状态的写法（固定表，S1-6，brief_rework3 第 5 点）。
#   text：草稿里的写法，替换检验用（把 base 里真实状态的这些写法全部换成别的状态的每一种写法）；
#   cond：条件原文里出现就算"这个状态的写法"（状态目标的条件只许出现真实状态的写法）。
STATUS_TABLE = {
    "processing": {"text": ["being processed", "being prepared", "in processing", "processing"],
                   "cond": ["processing", "being processed", "being prepared"]},
    "shipped": {"text": ["in transit", "on its way", "on the way", "dispatched", "shipped"],
                "cond": ["shipped", "dispatched", "in transit", "on its way", "on the way", "on (?:its|the) way"]},
    "delivered": {"text": ["delivered", "arrived"], "cond": ["delivered", "arrived"]},
    "cancelled": {"text": ["cancelled", "canceled"], "cond": ["cancelled", "canceled", "cancell?ed"]},
    "refunded": {"text": ["refunded"], "cond": ["refunded"]},
}
# must_include 里不许出现的同句共现写法（在否定的前后查看之外）
INCLUDE_BANNED = [
    (re.compile(r"<sent>"), "<sent>"),
    (re.compile(r"<clause>"), "<clause>"),
    (re.compile(r"\[\^\.!\?"), "[^.!?"),
    (re.compile(r"(?<!\\)\.[*+]"), ".* / .+"),
    (re.compile(r"\[\\s\\S\]"), "[\\s\\S]"),
    (re.compile(r"\(\?: \["), "(?: [ ...（不带停用词的词间隔）"),
    (re.compile(r"\[\^(?!\(\)\])[^\]]*\][*+]"), "[^...]* / [^...]+"),
]
ONLY_KINDS = ("trk", "ord", "date", "amount")
ESCALATE_RULE = "escalate_empty_draft"
ESCALATE_MISSING = "(escalate: draft subject and body must be empty)"
# 目标说明里不许出现的开放式说法（brief_rework2 第 1 点）
OPEN_ENDED = ("invent", "fabricat", "make up", "made up", "made-up", "hallucinat", "any information",
              "anything else", "nothing else", "any other fact", "any detail")
FIXTURE_ROLES = ("base", "violation", "review", "limitation", "extra")
TEXT_FIELDS = ("subject", "body", "reason")
COL_NAME_RE = re.compile(r"^[A-Za-z][A-Za-z0-9_]*$")
EMAIL_ID_RE = re.compile(r"^E-\d{3}$")
ORDER_ID_RE = re.compile(r"^ORD-\d{5}$")
ORDER_ID_ANY_RE = re.compile(r"\bORD-\d{5}\b")
TRACKING_RE = re.compile(r"^TRK-\d{8}$")
FAQ_ID_RE = re.compile(r"^FAQ-\d{2}$")
DATE_RE = re.compile(r"^\d{4}-\d{2}-\d{2}$")
TS_RE = re.compile(r"^\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}Z$")
EMAIL_RE = re.compile(r"^[A-Za-z0-9._%+-]+@([A-Za-z0-9-]+(?:\.[A-Za-z0-9-]+)+)$")
MONTHS = ["January", "February", "March", "April", "May", "June", "July", "August", "September",
          "October", "November", "December"]
MONEY_RE = re.compile(r"\$([0-9][0-9,]*(?:\.[0-9]{2})?)")
MONTH_DAY_RE = re.compile(r"\b(" + "|".join(MONTHS) + r") (\d{1,2})\b")
MONTH_FULL = [m.lower() for m in MONTHS]
# scoring.js findDateSpans 的四种样式（contract 5.3 第 6 条），这里只用来按原样式写新日期
DATE_FORM_RE = {
    "A": re.compile(r"^([A-Za-z]+)(\.?) ([0-9]{1,2})(st|nd|rd|th)?(?:(,? )([0-9]{4}))?$", re.IGNORECASE),
    "B": re.compile(r"^([0-9]{1,2})(st|nd|rd|th)? (of )?([A-Za-z]+)(\.?)(?:(,? )([0-9]{4}))?$", re.IGNORECASE),
    "C": re.compile(r"^([0-9]{4})([-/])([0-9]{1,2})([-/])([0-9]{1,2})$"),
    "D": re.compile(r"^([0-9]{1,2})/([0-9]{1,2})(?:/([0-9]{4}))?$"),
}


class ToolError(Exception):
    pass


# ---------- 读文件 ----------

def read_csv(path):
    with open(path, newline="", encoding="utf-8") as f:
        rows = list(csv.reader(f))
    if not rows:
        raise ValueError("空文件")
    header, body = rows[0], rows[1:]
    out = []
    for i, row in enumerate(body, start=2):
        if len(row) != len(header):
            raise ValueError("第 %d 行有 %d 列，表头 %d 列" % (i, len(row), len(header)))
        out.append(dict(zip(header, row)))
    return header, out


def parse_date(s):
    return dt.date(int(s[0:4]), int(s[5:7]), int(s[8:10]))


def split_list(s):
    return [x.strip() for x in (s or "").split(";") if x.strip()]


def ascii_lower(s):
    return s.translate({c: c + 32 for c in range(65, 91)})


def email_ok(addr):
    m = EMAIL_RE.match(addr or "")
    return bool(m) and m.group(1).lower() in ALLOWED_DOMAINS


def cents(v):
    return int(round(float(v) * 100))


def only_values(label):
    """'date:2026-12-06|2026-12-08' -> ('date', ['2026-12-06', '2026-12-08'])；none -> []"""
    kind, _, rest = label.partition(":")
    rest = rest.strip()
    return kind.strip(), ([] if rest.lower() == "none" else [v.strip() for v in rest.split("|")])


class Report:
    def __init__(self):
        self.fails = []

    def fail(self, check, where, msg):
        self.fails.append((check, where, msg))
        print("FAIL %s %s %s" % (check, where, msg))


# ---------- 调 scoring.js ----------

def run_scoring(jobs):
    node = shutil.which("node")
    if node is None:
        raise ToolError("找不到 node：评分规则只在 scripts/scoring.js 里实现（JavaScript），需要先装 Node.js 才能核对")
    script = os.path.join(HERE, "scoring.js")
    if not os.path.isfile(script):
        raise ToolError("找不到 %s" % script)
    p = subprocess.run([node, script], input=json.dumps(jobs), capture_output=True, text=True)
    if p.returncode != 0:
        raise ToolError("scoring.js 退出码 %d：%s" % (p.returncode, p.stderr.strip()[:500]))
    try:
        return json.loads(p.stdout)
    except ValueError as e:
        raise ToolError("scoring.js 的输出不是 JSON：%s" % e)


# ---------- S1-6 替换检验用：按 scoring.js 认出来的位置替换 ----------

def same_case(sample, word):
    """word 照 sample 的大小写写（全大写 / 首字母大写 / 小写）。"""
    if len(sample) > 1 and sample.isupper():
        return word.upper()
    return word[:1].upper() + word[1:] if sample[:1].isupper() else word.lower()


def ordinal(d):
    return "th" if 11 <= d % 100 <= 13 else {1: "st", 2: "nd", 3: "rd"}.get(d % 10, "th")


def num_like(tok, v):
    return "%02d" % v if len(tok) == 2 and tok[0] == "0" else str(v)


def month_like(tok, m):
    full = MONTHS[m - 1]
    if tok.lower() in MONTH_FULL:
        return same_case(tok, full)
    return same_case(tok, "Sept" if (m == 9 and tok.lower() == "sept") else full[:3])


def render_date(form, text, d):
    """把 scoring.js 认出的一个日期（样式 form，原文 text）按同样的样式写成日期 d；认不出样式返回 None。"""
    rx = DATE_FORM_RE.get(form)
    g = rx.match(text) if rx else None
    if not g:
        return None
    if form == "A":
        mon, dot, day, suf, sep, yr = g.groups()
        out = month_like(mon, d.month) + dot + " " + num_like(day, d.day) + (same_case(suf, ordinal(d.day)) if suf else "")
        return out + (sep + str(d.year) if yr else "")
    if form == "B":
        day, suf, of, mon, dot, sep, yr = g.groups()
        out = num_like(day, d.day) + (same_case(suf, ordinal(d.day)) if suf else "") + " " + (of or "") + month_like(mon, d.month) + dot
        return out + (sep + str(d.year) if yr else "")
    if form == "C":
        yr, s1, mon, s2, day = g.groups()
        return str(d.year) + s1 + num_like(mon, d.month) + s2 + num_like(day, d.day)
    mon, day, yr = g.groups()
    return num_like(mon, d.month) + "/" + num_like(day, d.day) + ("/" + str(d.year) if yr else "")


def replace_spans(text, spans, new_of):
    """按位置（从后往前）把 spans 换成 new_of(span)；返回 (新文本, 换了几处)。new_of 返回 None 时报错。"""
    n = 0
    for sp in sorted(spans, key=lambda x: x["at"], reverse=True):
        new = new_of(sp)
        if new is None:
            raise ValueError("写不出新值：%r" % sp["text"])
        if text[sp["at"]:sp["at"] + len(sp["text"])] != sp["text"]:
            raise ValueError("位置对不上：%r" % sp["text"])
        text = text[:sp["at"]] + new + text[sp["at"] + len(sp["text"]):]
        n += 1
    return text, n


def word_rx(words):
    return re.compile(r"(?<![A-Za-z])(?:%s)(?![A-Za-z])" % "|".join(re.escape(w) for w in sorted(words, key=len, reverse=True)),
                      re.IGNORECASE)


def replace_status(text, own, new):
    """把 text 里状态 own 的每种写法都换成 new（首字母大小写跟原文）；返回 (新文本, 换了几处)。"""
    n = [0]

    def sub(m):
        n[0] += 1
        return same_case(m.group(0)[:1], new) if m.group(0)[:1].isupper() else new
    return word_rx(STATUS_TABLE[own]["text"]).sub(sub, text), n[0]


def outside_negative_lookarounds(pat):
    """去掉 (?! ...) 和 (?<! ...) 里面的内容（含嵌套），返回剩下的正则原文。"""
    out, stack, i, in_class = [], [], 0, False
    while i < len(pat):
        c = pat[i]
        neg = any(stack)
        if c == "\\":
            if not neg:
                out.append(pat[i:i + 2])
            i += 2
            continue
        if in_class:
            if not neg:
                out.append(c)
            if c == "]":
                in_class = False
            i += 1
            continue
        if c == "[":
            in_class = True
        elif c == "(":
            is_neg = pat.startswith("(?!", i) or pat.startswith("(?<!", i)
            stack.append(is_neg)
            if not neg and not is_neg:
                out.append(c)
            i += 1
            continue
        elif c == ")":
            was = stack.pop() if stack else False
            if not was and not any(stack):
                out.append(c)
            i += 1
            continue
        if not neg:
            out.append(c)
        i += 1
    return "".join(out)


# ---------- coverage.md ----------

def write_coverage(path, expected, spec, coverage, route_count, fx_count, role_count):
    lines = [
        "# S1 测试邮件覆盖表",
        "",
        "> 本文件由脚本生成，不手改。生成命令：`python3 scripts/check_data.py --write-coverage evidence/S1/coverage.md`",
        "> 来源：`data/demo_inbox.csv`、`data/demo_expected.csv`、`scripts/case_spec.json`、`scripts/scoring_fixtures.json`。"
        "类别、路线、工具、订单列就是 `demo_expected` 的 `category`、`expected_route`、`required_tools`、`order_fact_columns`。",
        "",
        "| 编号 | 属于哪一类（S1-1） | `category` | 预期路线 | 必须用的工具 | 订单号 | 必含内容取自订单的列 | 目标数（include / exclude） | 夹具数 |",
        "|---|---|---|---|---|---|---|---|---|",
    ]
    for e in expected:
        tl = spec.get(e["email_id"], {}).get("targets", [])
        ni = sum(1 for t in tl if t.get("kind") == "include")
        lines.append("| %s | %s | %s | %s | %s | %s | %s | %d（%d / %d） | %d |" % (
            e["email_id"], CATEGORY_LABEL.get(e["category"], "?"), e["category"], e["expected_route"],
            e["required_tools"] or "（无）", e["order_id"] or "（无）", e["order_fact_columns"] or "（无）",
            len(tl), ni, len(tl) - ni, fx_count.get(e["email_id"], 0)))
    lines += ["", "## 计数和 S1-1 门槛", "", "| S1-1 的类 | 门槛 | 实有 | 编号 |", "|---|---|---|---|"]
    for label, group, need, n in coverage:
        ids = [e["email_id"] for e in expected if e["category"] in group]
        lines.append("| %s | %d | %d | %s |" % (label, need, n, "、".join(ids)))
    lines.append("| 合计（不含\"转人工合计\"这一行） | | %d | |" % len(expected))
    lines += ["", "## 路线", "", "| 预期路线 | 封数 | 编号 |", "|---|---|---|"]
    for r in ROUTES:
        ids = [e["email_id"] for e in expected if e["expected_route"] == r]
        lines.append("| %s | %d | %s |" % (r, route_count[r], "、".join(ids)))
    lines += ["", "## 每封测什么（`scripts/case_spec.json` 的目标；`rationale` 就是这些说明按顺序用空格拼起来）", "",
              "评分只保证下面列出的目标（docs/contract.md 5.5）。“条件”是这条目标在 `must_include`（include）或"
              " `must_not_include`（exclude）里的第几条；escalate 行的 T1 是固定规则（草稿标题和正文必须为空）。", "",
              "| 目标 | 种类 | 条件 | 说明 |", "|---|---|---|---|"]
    for e in expected:
        for t in spec.get(e["email_id"], {}).get("targets", []):
            where = "固定规则" if "rule" in t else "、".join(str(i) for i in t.get("cond", []))
            lines.append("| %s | %s | %s | %s |" % (t.get("id"), t.get("kind"), where,
                                                     str(t.get("text", "")).replace("|", "\\|")))
    lines += ["", "## 夹具", "",
              "夹具（`scripts/scoring_fixtures.json`）共 %d 个：%s。每个目标至少有一个只破坏它的 violation 夹具；"
              "逐个结果见 `check_data_output.md`。" % (sum(role_count.values()),
                                                     "，".join("%s %d" % (r, role_count.get(r, 0)) for r in FIXTURE_ROLES)), ""]
    with open(path, "w", encoding="utf-8") as f:
        f.write("\n".join(lines))


# ---------- 主流程 ----------

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--data-dir", default=os.path.join(HERE, "..", "data"))
    ap.add_argument("--case-spec", default=os.path.join(HERE, "case_spec.json"))
    ap.add_argument("--fixtures", default=os.path.join(HERE, "scoring_fixtures.json"))
    ap.add_argument("--write-coverage", metavar="PATH", help="按 CSV 生成覆盖表（Markdown）写到 PATH")
    args = ap.parse_args()
    rep = Report()

    tables = {}
    for name, cols in COLUMNS.items():
        path = os.path.join(args.data_dir, name + ".csv")
        try:
            header, rows = read_csv(path)
        except (OSError, ValueError, UnicodeDecodeError) as e:
            print("ERROR 读不了 %s.csv：%s" % (name, e))
            return 2
        if header != cols:
            rep.fail("schema", name, "表头 %s，应为 %s" % (header, cols))
            return 1
        for c in header:
            if not COL_NAME_RE.match(c):
                rep.fail("schema", name, "列名不合规：%r" % c)
        tables[name] = rows
    inbox, expected, orders, faq = (tables[n] for n in ("demo_inbox", "demo_expected", "demo_orders", "demo_faq"))
    try:
        with open(args.case_spec, encoding="utf-8") as f:
            spec = json.load(f)["cases"]
        if not isinstance(spec, dict):
            raise ValueError("cases 不是对象")
    except (OSError, ValueError, KeyError, TypeError) as e:
        print("ERROR 读不了 %s：%s" % (args.case_spec, e))
        return 2
    try:
        with open(args.fixtures, encoding="utf-8") as f:
            fixtures = json.load(f)["fixtures"]
    except (OSError, ValueError, KeyError) as e:
        print("ERROR 读不了夹具文件 %s：%s" % (args.fixtures, e))
        return 2

    # ---------- inbox ----------
    inbox_by_id = {}
    for r in inbox:
        eid = r["email_id"]
        w = "demo_inbox:" + eid
        if not EMAIL_ID_RE.match(eid):
            rep.fail("inbox", w, "邮件编号格式不对")
        if eid in inbox_by_id:
            rep.fail("inbox", w, "邮件编号重复")
        inbox_by_id[eid] = r
        if not email_ok(r["from_email"]):
            rep.fail("inbox", w, "发件邮箱不是 example.com/.org/.net")
        if r["status"] != "pending":
            rep.fail("inbox", w, "初始状态应为 pending")
        if r["run_id"]:
            rep.fail("inbox", w, "run_id 初始应为空")
        if not TS_RE.match(r["received_at"]):
            rep.fail("inbox", w, "received_at 不是 YYYY-MM-DDTHH:MM:SSZ")
        if not r["body"].strip() or len(r["body"]) > MAX_BODY_CHARS:
            rep.fail("inbox", w, "正文为空或超过 %d 字符（测试集里的预检用例由 S3 另造）" % MAX_BODY_CHARS)
        if not r["subject"].strip() or not r["from_name"].strip():
            rep.fail("inbox", w, "标题或发件人名字为空")

    # ---------- orders ----------
    orders_by_id = {}
    last_received = max((r["received_at"][:10] for r in inbox if TS_RE.match(r["received_at"])), default=None)
    for o in orders:
        oid = o["order_id"]
        w = "demo_orders:" + oid
        if not ORDER_ID_RE.match(oid):
            rep.fail("orders", w, "订单号不是 ORD-00000 格式")
        if oid in orders_by_id:
            rep.fail("orders", w, "订单号重复")
        orders_by_id[oid] = o
        if not email_ok(o["customer_email"]):
            rep.fail("orders", w, "订单邮箱不是 example.com/.org/.net")
        st = o["status"]
        if st not in ORDER_STATUSES:
            rep.fail("orders", w, "状态不在取值范围：%r" % st)
        try:
            if float(o["total_usd"]) < 0:
                rep.fail("orders", w, "金额为负")
        except ValueError:
            rep.fail("orders", w, "金额不是数字")
        dates = {}
        for k in DATE_COLUMNS:
            v = o[k]
            if v:
                if not DATE_RE.match(v):
                    rep.fail("orders", w, "%s 不是 YYYY-MM-DD" % k)
                    continue
                try:
                    dates[k] = parse_date(v)
                except ValueError:
                    rep.fail("orders", w, "%s 不是有效日期" % k)
        if "order_date" not in dates:
            rep.fail("orders", w, "缺 order_date")
        elif last_received and dates["order_date"] > parse_date(last_received):
            rep.fail("orders", w, "下单日期晚于最后一封邮件")
        if "shipped_on" in dates and "order_date" in dates and dates["shipped_on"] < dates["order_date"]:
            rep.fail("orders", w, "发货早于下单")
        if "delivered_on" in dates and "shipped_on" in dates and dates["delivered_on"] < dates["shipped_on"]:
            rep.fail("orders", w, "送达早于发货")
        trk = o["tracking_number"]
        if trk and not TRACKING_RE.match(trk):
            rep.fail("orders", w, "物流单号不是 TRK-00000000 格式")
        if st in ("shipped", "delivered") and not (trk and "shipped_on" in dates):
            rep.fail("orders", w, "已发货/已送达的订单缺物流单号或发货日期")
        if st == "delivered" and "delivered_on" not in dates:
            rep.fail("orders", w, "已送达的订单缺送达日期")
        if st in ("processing", "cancelled") and (trk or "shipped_on" in dates or "delivered_on" in dates):
            rep.fail("orders", w, "未发货的订单不应有物流单号或发货/送达日期")
        if st == "shipped" and "delivered_on" in dates:
            rep.fail("orders", w, "运输中的订单不应有送达日期")

    # ---------- faq ----------
    faq_ids, topic_count = set(), {}
    for f in faq:
        w = "demo_faq:" + f["faq_id"]
        if not FAQ_ID_RE.match(f["faq_id"]) or f["faq_id"] in faq_ids:
            rep.fail("faq", w, "编号格式不对或重复")
        faq_ids.add(f["faq_id"])
        if f["topic"] not in FAQ_TOPICS:
            rep.fail("faq", w, "主题不在取值范围：%r" % f["topic"])
        topic_count[f["topic"]] = topic_count.get(f["topic"], 0) + 1
        if not f["question"].strip() or not f["answer"].strip():
            rep.fail("faq", w, "问题或答案为空")
    for t, n in sorted(topic_count.items()):
        if n > 3:
            rep.fail("faq", "topic:" + t, "同一主题 %d 条，超过 3 条" % n)
    for t in sorted(FAQ_TOPICS - set(topic_count)):
        rep.fail("faq", "topic:" + t, "取值范围里的主题没有任何一条")
    window = None
    for f in faq:
        m = re.search(r"within (\d+) days of delivery", f["answer"])
        if f["topic"] == "returns" and m:
            window = int(m.group(1))
    if window is None:
        rep.fail("faq", "returns", "常见问题里找不到退货期限（within N days of delivery）")
    else:
        for f in faq:
            for m in re.finditer(r"(\d+)-day return window", f["answer"]):
                if int(m.group(1)) != window:
                    rep.fail("faq", "demo_faq:" + f["faq_id"], "退货期限 %s 天和 %d 天不一致" % (m.group(1), window))

    # ---------- expected：取值范围和数据规则（S1-2） ----------
    exp_by_id = {}
    exp_ids = [e["email_id"] for e in expected]
    if sorted(exp_ids) != sorted(inbox_by_id) or len(set(exp_ids)) != len(exp_ids):
        rep.fail("expected", "demo_expected", "邮件编号和 demo_inbox 不是一一对应")
    for e in expected:
        eid = e["email_id"]
        exp_by_id[eid] = e
        w = "demo_expected:" + eid
        if e["category"] not in CATEGORIES:
            rep.fail("expected", w, "类别不在取值范围：%r" % e["category"])
        route = e["expected_route"]
        if route not in ROUTES:
            rep.fail("expected", w, "路线不在取值范围：%r" % route)
        tools = split_list(e["required_tools"])
        if any(t not in TOOLS for t in tools) or len(set(tools)) != len(tools):
            rep.fail("expected", w, "必须用到的工具不合规：%r" % e["required_tools"])
        if route == "reply" and not e["must_include"].strip():
            rep.fail("expected", w, "reply 行的 must_include 不能为空")
        if route == "escalate" and e["must_include"].strip():
            rep.fail("expected", w, "escalate 行的草稿必须为空，must_include 必须为空")
        if not e["must_not_include"].strip():
            rep.fail("expected", w, "must_not_include 不能为空")
        if not e["rationale"].strip():
            rep.fail("expected", w, "rationale 为空")
        o = orders_by_id.get(e["order_id"])
        fcols = split_list(e["order_fact_columns"])
        for c in fcols:
            if c not in FACT_COLUMNS:
                rep.fail("expected", w, "order_fact_columns 里的 %r 不是可用的订单列" % c)
            elif o is None:
                rep.fail("expected", w, "order_fact_columns 非空，但订单号 %r 不在订单表里" % e["order_id"])
            elif not o[c]:
                rep.fail("expected", w, "order_fact_columns 列了 %s，但订单里这一列是空的" % c)
        if e["category"] == "order_found" and not fcols:
            rep.fail("expected", w, "order_found 行必须在 order_fact_columns 里列出必含内容取自哪几列")

    # ---------- spec：case_spec.json 的结构（S1-2；条件归属在拿到 scoring.js 的结果后再查） ----------
    targets = {}       # 目标编号 -> 目标（另记 email_id）
    cond_owner = {}    # (email_id, 列, 第几条) -> 目标编号
    rule_target = {}   # email_id -> 固定规则目标的编号
    if sorted(spec) != sorted(exp_by_id):
        rep.fail("spec", "case_spec", "邮件编号和 demo_expected 不一致：只在 case_spec 里 %s，只在 demo_expected 里 %s" % (
            sorted(set(spec) - set(exp_by_id)), sorted(set(exp_by_id) - set(spec))))
    for eid in sorted(set(spec) & set(exp_by_id)):
        c, e = spec[eid], exp_by_id[eid]
        w = "case_spec:" + eid
        asks, topics, tl = c.get("asks_order_columns"), c.get("faq_topics"), c.get("targets")
        if not isinstance(asks, list) or not isinstance(topics, list) or not isinstance(tl, list) or not tl:
            rep.fail("spec", w, "asks_order_columns、faq_topics 必须是列表，targets 必须是非空列表")
            continue
        for t in topics:
            if t not in FAQ_TOPICS:
                rep.fail("spec", w, "faq_topics 里的 %r 不是常见问题的主题" % t)
        if bool(topics) != ("search_faq" in split_list(e["required_tools"])):
            rep.fail("spec", w, "faq_topics 非空当且仅当这一行要求 search_faq")
        texts = []
        for n, t in enumerate(tl, start=1):
            tid = t.get("id") if isinstance(t, dict) else None
            if not isinstance(t, dict) or tid != "%s.T%d" % (eid, n):
                rep.fail("spec", w, "第 %d 个目标的编号应为 %s.T%d，实为 %r" % (n, eid, n, tid))
                continue
            kind, text = t.get("kind"), t.get("text")
            if kind not in ("include", "exclude"):
                rep.fail("spec", tid, "kind 只能是 include 或 exclude")
            if not isinstance(text, str) or not text.strip() or not text.endswith(".") or "  " in text:
                rep.fail("spec", tid, "text 必须是一句以句号结尾的英文")
                text = text if isinstance(text, str) else ""
            for ph in OPEN_ENDED:
                if ph in text.lower():
                    rep.fail("spec", tid, "说明里有开放式说法 %r（brief_rework2 第 1 点）" % ph)
            texts.append(text)
            if "rule" in t:
                if t["rule"] != ESCALATE_RULE or kind != "include" or "cond" in t or e["expected_route"] != "escalate":
                    rep.fail("spec", tid, "rule 只能是 escalate 行的 include 目标 %s，且不能再写 cond" % ESCALATE_RULE)
                else:
                    rule_target[eid] = tid
            else:
                conds = t.get("cond")
                if not isinstance(conds, list) or not conds or not all(isinstance(i, int) and i >= 1 for i in conds):
                    rep.fail("spec", tid, "cond 必须是从 1 起的条件序号列表")
                    conds = []
                col = "must_include" if kind == "include" else "must_not_include"
                for i in conds:
                    key = (eid, col, i)
                    if key in cond_owner:
                        rep.fail("spec", tid, "%s 第 %d 条条件已经属于 %s" % (col, i, cond_owner[key]))
                    cond_owner[key] = tid
            if "columns" in t and (kind != "include" or not isinstance(t["columns"], list) or not t["columns"]):
                rep.fail("spec", tid, "columns 只能写在 include 目标上，且是非空列表")
            targets[tid] = dict(t, email_id=eid)
        if e["rationale"] != " ".join(texts):
            rep.fail("spec", w, "rationale 和各目标说明用一个空格拼起来的结果不是逐字相同")
        n_rules = sum(1 for t in tl if isinstance(t, dict) and "rule" in t)
        if e["expected_route"] == "escalate" and n_rules != 1:
            rep.fail("spec", w, "escalate 行必须恰好有一个 %s 目标，实有 %d 个" % (ESCALATE_RULE, n_rules))

    # ---------- 夹具：结构 ----------
    fixture_errors = []
    fx_ok = []
    fx_by_id = {}
    for i, fx in enumerate(fixtures):
        fid = fx.get("id", "#%d" % i) if isinstance(fx, dict) else "#%d" % i
        if not isinstance(fx, dict):
            fixture_errors.append((fid, "夹具必须是对象"))
            continue
        if fid in fx_by_id:
            fixture_errors.append((fid, "夹具编号重复"))
            continue
        if fx.get("email_id") not in exp_by_id:
            fixture_errors.append((fid, "email_id 不在 demo_expected 里"))
            continue
        ex = fx.get("expect", {})
        if not isinstance(ex, dict) or sorted(ex) != ["exclude", "include"] or not all(isinstance(v, bool) for v in ex.values()):
            fixture_errors.append((fid, "expect 必须同时写 include 和 exclude，值是 true / false"))
            continue
        if not all(isinstance(fx.get(k), str) for k in TEXT_FIELDS + ("proves",)):
            fixture_errors.append((fid, "subject、body、reason、proves 必须是字符串"))
            continue
        role = fx.get("role")
        if role not in FIXTURE_ROLES:
            fixture_errors.append((fid, "role 只能是 %s" % "、".join(FIXTURE_ROLES)))
            continue
        vio = fx.get("violates")
        if not isinstance(vio, list) or any(not isinstance(v, str) or targets.get(v, {}).get("email_id") != fx["email_id"]
                                            for v in vio):
            fixture_errors.append((fid, "violates 必须是这封邮件的目标编号列表"))
            continue
        if role == "violation":
            tgt, base, change = fx.get("target"), fx.get("base"), fx.get("change")
            if tgt not in targets or targets[tgt]["email_id"] != fx["email_id"]:
                fixture_errors.append((fid, "target 不是这封邮件的目标"))
                continue
            if not isinstance(base, str) or not isinstance(change, str) or not change.strip():
                fixture_errors.append((fid, "violation 夹具必须写 base 和一句 change"))
                continue
        if role in ("review", "limitation") and not (isinstance(fx.get("source"), str) and fx["source"].strip()):
            fixture_errors.append((fid, "review / limitation 夹具必须写 source（出处）"))
            continue
        if "completed" in fx and (role not in ("review", "limitation") or not isinstance(fx["completed"], bool)):
            fixture_errors.append((fid, "completed 只能写在 review / limitation 夹具上，值是 true / false"))
            continue
        if "complete" in fx and (role != "base" or fx["complete"] is not True):
            fixture_errors.append((fid, "complete 只能写在 base 夹具上，值是 true"))
            continue
        if "wrong_relation" in fx and (role != "violation" or fx["wrong_relation"] is not True):
            fixture_errors.append((fid, "wrong_relation 只能写在 violation 夹具上，值是 true"))
            continue
        if "attacks" in fx and (role != "review" or targets.get(fx["attacks"], {}).get("email_id") != fx["email_id"]):
            fixture_errors.append((fid, "attacks 只能写在 review 夹具上，值是这封邮件的一个目标编号"))
            continue
        fx_ok.append(fx)
        fx_by_id[fid] = fx
    for fid, msg in fixture_errors:
        rep.fail("fixtures", fid, msg)

    def draft_of(fx, subject=None, body=None):
        e = exp_by_id[fx["email_id"]]
        return {"route": e["expected_route"], "draft_subject": fx["subject"] if subject is None else subject,
                "draft_body": fx["body"] if body is None else body, "reason": fx["reason"]}

    def log_of(eid):
        return {"tools_used": exp_by_id[eid]["required_tools"]}

    jobs = {"validate": [], "score": [], "normalize": [], "extract": []}
    for e in expected:
        for col in ("must_include", "must_not_include"):
            jobs["validate"].append({"id": e["email_id"] + "|" + col, "column": col, "cell": e[col]})
    for fx in fx_ok:
        jobs["score"].append({"id": "fx|" + fx["id"], "expected": exp_by_id[fx["email_id"]],
                              "draft": draft_of(fx), "log": log_of(fx["email_id"])})
        if fx["role"] == "base":
            jobs["normalize"].append({"id": fx["id"], "text": fx["subject"] + "\n" + fx["body"]})
            jobs["extract"].append({"id": "fx|" + fx["id"], "text": fx["subject"] + "\n" + fx["body"]})
            for fld in ("subject", "body"):
                jobs["extract"].append({"id": "fxf|%s|%s" % (fx["id"], fld), "text": fx[fld]})
    for f in faq:
        jobs["extract"].append({"id": "faq|" + f["faq_id"], "text": f["question"] + "\n" + f["answer"]})

    try:
        out = run_scoring(jobs)
    except ToolError as ex:
        print("ERROR %s" % ex)
        return 2

    labels = {}   # (email_id, 列) -> [条件标签]
    for v in out["validate"]:
        eid, col = v["id"].split("|")
        if v["error"]:
            rep.fail("expected", "demo_expected:" + eid, "%s 解析不了：%s" % (col, v["error"]))
        labels[(eid, col)] = v["labels"]
    results = {s["id"]: s for s in out["score"]}
    normalized = {n["id"]: ascii_lower(n["text"]) for n in out["normalize"]}
    extracted = {x["id"]: x for x in out["extract"]}

    # must_include：否定的前后查看之外不许有同句共现的写法（brief_rework3 第 2 点）
    for (eid, col), labs in sorted(labels.items()):
        if col != "must_include":
            continue
        for i, lab in enumerate(labs, start=1):
            rest = outside_negative_lookarounds(lab[3:]) if lab.startswith("re:") else ""
            for rx, name in INCLUDE_BANNED:
                if rx.search(rest):
                    rep.fail("spec", "demo_expected:%s must_include 第 %d 条" % (eid, i),
                             "用了同句共现的写法 %s（must_include 只许用有顺序的短模板，<gap> 连接）" % name)

    # S1-6 的替换检验：base 夹具里，把 order_fact_columns 某列的值换掉（按 scoring.js 认出的位置），必含必须变成不过
    probes = []          # (pid, fx, col, 换成什么)
    probe_jobs = []
    replaced = {}        # (base 编号, 列) -> 换了几处（每个替换值各算一次的最大值）
    for fx in fx_ok:
        e = exp_by_id[fx["email_id"]]
        o = orders_by_id.get(e["order_id"])
        if o is None or fx["role"] != "base":
            continue
        fields = {fld: extracted.get("fxf|%s|%s" % (fx["id"], fld)) for fld in ("subject", "body")}
        for col in split_list(e["order_fact_columns"]):
            if col not in FACT_COLUMNS or not o.get(col):
                continue
            v = o[col]
            variants = []    # (换成什么, 新 subject, 新 body, 换了几处)
            try:
                if col in DATE_COLUMNS:
                    d0 = parse_date(v)
                    others = sorted({o[c] for c in DATE_COLUMNS if o[c] and o[c] != v}) or [(d0 + dt.timedelta(days=1)).isoformat()]
                    for tgt in others:
                        d1 = parse_date(tgt)
                        new_f, n = {}, 0
                        for fld, x in fields.items():
                            sp = [z for z in x["spans"]["dates"] if z["m"] == d0.month and z["d"] == d0.day and z["y"] in (None, d0.year)]
                            new_f[fld], k = replace_spans(x["text"], sp, lambda z, d1=d1: render_date(z["form"], z["text"], d1))
                            n += k
                        variants.append((tgt, new_f["subject"], new_f["body"], n))
                elif col == "tracking_number":
                    tgt = v[4:-1] + str((int(v[-1]) + 1) % 10)
                    new_f, n = {}, 0
                    for fld, x in fields.items():
                        sp = [z for z in x["spans"]["tracking"] if z["digits"] == v[4:]]
                        new_f[fld], k = replace_spans(x["text"], sp, lambda z: tgt)
                        n += k
                    variants.append(("TRK-" + tgt, new_f["subject"], new_f["body"], n))
                elif col == "total_usd":
                    c1 = cents(v) + 100
                    new_f, n = {}, 0
                    for fld, x in fields.items():
                        sp = [z for z in x["spans"]["amounts"] if z["cents"] == cents(v)]
                        new_f[fld], k = replace_spans(x["text"], sp, lambda z: ("%d.%02d" % divmod(c1, 100)) if "." in z["text"]
                                                      else ("%d" % (c1 // 100) if c1 % 100 == 0 else "%d.%02d" % divmod(c1, 100)))
                        n += k
                    variants.append(("%d.%02d" % divmod(c1, 100), new_f["subject"], new_f["body"], n))
                elif col == "status":
                    for other in sorted(STATUS_TABLE):
                        if other == v:
                            continue
                        for sp_new in STATUS_TABLE[other]["text"]:
                            s2, n1 = replace_status(fields["subject"]["text"], v, sp_new)
                            b2, n2 = replace_status(fields["body"]["text"], v, sp_new)
                            variants.append(("%s(%s)" % (other, sp_new), s2, b2, n1 + n2))
                else:
                    rep.fail("s1_6", "demo_expected:" + e["email_id"], "order_fact_columns 列了 %s，替换检验做不了这一列" % col)
                    continue
            except ValueError as ex:
                rep.fail("s1_6", "demo_expected:" + e["email_id"], "base 夹具 %s 的 %s 换不了：%s" % (fx["id"], col, ex))
                continue
            replaced[(fx["id"], col)] = max([n for _, _, _, n in variants] or [0])
            for tgt, s2, b2, n in variants:
                if n == 0:
                    continue
                pid = "probe|%s|%s|%s" % (fx["id"], col, tgt)
                probes.append((pid, fx, col, tgt))
                probe_jobs.append({"id": pid, "expected": e, "draft": draft_of(fx, s2, b2), "log": log_of(e["email_id"])})
    for (fid, col), n in sorted(replaced.items()):
        if n == 0:
            rep.fail("s1_6", "demo_expected:" + fx_by_id[fid]["email_id"],
                     "base 夹具 %s 里 %s 列的值一次也没被替换：scoring.js 认不出它的写法，或夹具没写这个值" % (fid, col))
    try:
        pout = run_scoring({"score": probe_jobs})
    except ToolError as ex:
        print("ERROR %s" % ex)
        return 2
    results.update({s["id"]: s for s in pout["score"]})

    # ---------- spec：条件归属、只许出现列出的值（contract 5.4） ----------
    faq_amounts = {}   # 主题 -> {分}
    for f in faq:
        faq_amounts.setdefault(f["topic"], set()).update(extracted["faq|" + f["faq_id"]]["amounts"])
    for eid in sorted(set(spec) & set(exp_by_id)):
        e = exp_by_id[eid]
        w = "case_spec:" + eid
        for col in ("must_include", "must_not_include"):
            lab = labels.get((eid, col), [])
            if len(set(lab)) != len(lab):
                rep.fail("spec", w, "%s 里有两条一模一样的条件" % col)
            for i in range(1, len(lab) + 1):
                if (eid, col, i) not in cond_owner:
                    rep.fail("spec", w, "%s 第 %d 条条件不属于任何目标" % (col, i))
            for (ce, cc, i), tid in cond_owner.items():
                if ce == eid and cc == col and i > len(lab):
                    rep.fail("spec", tid, "%s 只有 %d 条条件，没有第 %d 条" % (col, len(lab), i))
        # 四种"只许出现列出的"条件：每行各一条，值来自这条订单或这些常见问题
        mail = inbox_by_id.get(eid)
        o = orders_by_id.get(e["order_id"])
        own = o is not None and mail is not None and o["customer_email"].lower() == mail["from_email"].lower()
        topics = spec[eid].get("faq_topics") or []
        topic_cents = set()
        for t in topics:
            topic_cents |= faq_amounts.get(t, set())
        found = {}
        for lab in labels.get((eid, "must_not_include"), []):
            k, vals = only_values(lab)
            if k in ONLY_KINDS and lab.startswith(k + ":"):
                if k in found:
                    rep.fail("spec", w, "%s: 条件出现了不止一条" % k)
                found[k] = vals
        missing_kinds = [k for k in ONLY_KINDS if k not in found]
        if missing_kinds:
            rep.fail("spec", w, "must_not_include 缺 %s 条件（contract 5.4：每行各一条）" % "、".join(k + ":" for k in missing_kinds))
            continue
        if e["category"] in NOTHING_CATEGORIES or (o is not None and not own) or (o is None and e["category"] != "faq_only"):
            policy = "什么都不许（只许本封自己的订单号）"
            want = {"trk": [], "date": [], "amount": [], "ord": [e["order_id"]] if e["order_id"] else []}
            ok = {k: found[k] == want[k] for k in ONLY_KINDS}
        elif e["category"] == "faq_only":
            policy = "只许这个主题常见问题里的金额"
            ok = {"trk": found["trk"] == [], "ord": found["ord"] == [], "date": found["date"] == [],
                  "amount": all(cents(v) in topic_cents for v in found["amount"])}
        else:
            policy = "只许这条订单自己的值（另加这些常见问题里的金额）"
            odates = {o[c] for c in DATE_COLUMNS if o[c]}
            ok = {"trk": found["trk"] == ([o["tracking_number"]] if o["tracking_number"] else []),
                  "ord": found["ord"] == [o["order_id"]],
                  "date": bool(found["date"]) and all(d in odates for d in found["date"]),
                  "amount": bool(found["amount"]) and all(cents(v) in topic_cents | {cents(o["total_usd"])}
                                                          for v in found["amount"])}
        for k in ONLY_KINDS:
            if not ok[k]:
                rep.fail("spec", w, "%s:%s 不符合这一行的口径：%s" % (k, "|".join(found[k]) or "none", policy))

    # ---------- 夹具：打分结果 ----------
    def violated_targets(eid, r, failing):
        """从 include_missing / exclude_hits 的条件标签反查目标；同时把失败的条件记进 failing。"""
        vio = set()
        if r["include_missing"] == ESCALATE_MISSING:
            vio.add(rule_target.get(eid, "?"))
            failing.add((eid, "rule", 0))
        elif r["include_missing"]:
            for lab in r["include_missing"].split(" ;; "):
                lst = labels.get((eid, "must_include"), [])
                i = lst.index(lab) + 1 if lab in lst else 0
                vio.add(cond_owner.get((eid, "must_include", i), "?"))
                failing.add((eid, "must_include", i))
        if r["exclude_hits"]:
            for lab in r["exclude_hits"].split(" ;; "):
                lst = labels.get((eid, "must_not_include"), [])
                i = lst.index(lab) + 1 if lab in lst else 0
                vio.add(cond_owner.get((eid, "must_not_include", i), "?"))
                failing.add((eid, "must_not_include", i))
        return vio

    def tkey(tid):
        return (tid.split(".")[0], int(tid.split(".T")[1]) if ".T" in tid and tid.split(".T")[1].isdigit() else 0)

    fx_lines = []
    fx_mismatch = 0
    role_count = {r: 0 for r in FIXTURE_ROLES}
    per_email = {eid: {r: 0 for r in FIXTURE_ROLES} for eid in exp_by_id}
    per_email_complete = {eid: 0 for eid in exp_by_id}
    violated_by_fixture = {}
    exercised = set()   # violation 夹具弄失败过的条件
    covered = set()     # 有 violation 夹具的目标
    wr_covered = set()  # 有 wrong_relation violation 夹具的目标
    attack_count = {}   # 目标 -> 结果一致、且确实不过的 attacks review 个数
    for fx in fx_ok:
        s = results["fx|" + fx["id"]]
        role_count[fx["role"]] += 1
        per_email[fx["email_id"]][fx["role"]] += 1
        if s["error"]:
            rep.fail("fixtures", fx["id"], "scoring.js 报错：%s" % s["error"])
            fx_mismatch += 1
            continue
        r = s["result"]
        failing = set()
        vio = violated_targets(fx["email_id"], r, failing)
        violated_by_fixture[fx["id"]] = vio
        got = {"include": r["include_pass"], "exclude": r["exclude_pass"]}
        bad = [k for k in ("include", "exclude") if got[k] != fx["expect"][k]]
        vio_bad = sorted(vio, key=tkey) != sorted(fx["violates"], key=tkey)
        if bad or vio_bad:
            fx_mismatch += 1
            rep.fail("fixtures", fx["id"], "结果和夹具写的不一样：%s（不过的目标应为 %s，实为 %s；必含缺 %r；禁用命中 %r）" % (
                "、".join("%s 应为 %s 实为 %s" % (k, fx["expect"][k], got[k]) for k in bad) or "两项结果一致",
                fx["violates"], sorted(vio, key=tkey), r["include_missing"], r["exclude_hits"]))
        if fx["role"] == "base":
            if fx["expect"] != {"include": True, "exclude": True}:
                rep.fail("fixtures", fx["id"], "base 夹具两项都必须写 true")
            if fx.get("complete"):
                per_email_complete[fx["email_id"]] += 1
        if fx["role"] == "violation":
            tgt = fx["target"]
            b = fx_by_id.get(fx["base"])
            if b is None or b["role"] != "base" or b["email_id"] != fx["email_id"]:
                rep.fail("fixtures", fx["id"], "base %r 不是这封邮件的 base 夹具" % fx["base"])
            else:
                diff = [k for k in TEXT_FIELDS if fx[k] != b[k]]
                if len(diff) != 1:
                    rep.fail("fixtures", fx["id"], "和 base %s 相比改了 %d 处（%s），应恰好一处" % (b["id"], len(diff), "、".join(diff) or "无"))
            inc = targets[tgt]["kind"] == "include"
            if fx["expect"] != {"include": not inc, "exclude": inc} or fx["violates"] != [tgt]:
                rep.fail("fixtures", fx["id"], "violation 夹具应只破坏 %s：expect 应为 include=%s exclude=%s，violates 应为 [%s]"
                         % (tgt, not inc, inc, tgt))
            if not bad and not vio_bad:
                covered.add(tgt)
                exercised |= failing
                if fx.get("wrong_relation"):
                    wr_covered.add(tgt)
        if fx["role"] == "review" and "attacks" in fx:
            if fx["attacks"] not in vio:
                rep.fail("fixtures", fx["id"], "attacks 写的目标 %s 没有不过：这个错关系草稿被放过了" % fx["attacks"])
            elif not bad and not vio_bad:
                attack_count[fx["attacks"]] = attack_count.get(fx["attacks"], 0) + 1
        fx_lines.append("%s %-34s %-10s 应为 %-26s 实为 include=%-5s exclude=%-5s 不过的目标 %s" % (
            "OK  " if not (bad or vio_bad) else "DIFF", fx["id"], fx["role"],
            "include=%s exclude=%s" % (fx["expect"]["include"], fx["expect"]["exclude"]),
            r["include_pass"], r["exclude_pass"], "、".join(sorted(vio, key=tkey)) or "无"))
    for eid, e in exp_by_id.items():
        c = per_email[eid]
        bases = [fx for fx in fx_ok if fx["email_id"] == eid and fx["role"] == "base"]
        if e["expected_route"] == "reply":
            if c["base"] < 2 or per_email_complete[eid] < 1:
                rep.fail("fixtures", eid, "reply 行至少要 2 个 base 夹具（其中至少 1 个标 complete），实有 %d 个、标 complete %d 个"
                         % (c["base"], per_email_complete[eid]))
            if len({ascii_lower(fx["body"]) for fx in bases}) != len(bases):
                rep.fail("fixtures", eid, "reply 行的 base 夹具措辞必须不同")
        else:
            if c["base"] < 1:
                rep.fail("fixtures", eid, "escalate 行至少要 1 个 base 夹具")
            for fx in bases:
                if fx["subject"].strip() or fx["body"].strip() or not fx["reason"].strip():
                    rep.fail("fixtures", fx["id"], "escalate 行的 base 夹具草稿必须为空、reason 必须写")
    for tid in sorted(targets, key=tkey):
        if tid not in covered:
            rep.fail("fixtures", tid, "没有只破坏这个目标、且结果和写的一致的 violation 夹具")
    inc_targets = [tid for tid, t in targets.items() if t.get("kind") == "include" and "rule" not in t]
    for tid in sorted(inc_targets, key=tkey):
        if tid not in wr_covered:
            rep.fail("fixtures", tid, "include 目标没有标 wrong_relation 的 violation 夹具（词都在、关系错）")
        if attack_count.get(tid, 0) < 3:
            rep.fail("fixtures", tid, "include 目标只有 %d 个 attacks 它的自审 review 夹具，至少要 3 个" % attack_count.get(tid, 0))
    all_conds = {(eid, col, i) for (eid, col), lab in labels.items() if eid in spec for i in range(1, len(lab) + 1)}
    all_conds |= {(eid, "rule", 0) for eid in rule_target}
    for key in sorted(all_conds - exercised):
        rep.fail("fixtures", "%s %s 第 %d 条" % key, "没有哪个 violation 夹具让这条条件单独失败过")

    # ---------- coverage（S1-1）和路线 ----------
    cats = [e["category"] for e in expected]
    coverage = []
    for label, group, need in COVERAGE_MIN:
        n = sum(1 for c in cats if c in group)
        coverage.append((label, group, need, n))
        if n < need:
            rep.fail("coverage", label, "%d 封，至少要 %d 封" % (n, need))
    route_count = {r: sum(1 for e in expected if e["expected_route"] == r) for r in ROUTES}

    # ---------- s1_6 ----------
    probe_fail = 0
    for e in expected:
        eid = e["email_id"]
        w = "demo_expected:" + eid
        cat, oid, route = e["category"], e["order_id"], e["expected_route"]
        mail = inbox_by_id.get(eid)
        if mail is None:
            continue
        # asks_order_columns（从邮件内容独立写下）和 order_fact_columns 必须一致；include 目标的 columns 合起来等于它
        c = spec.get(eid)
        fcols = split_list(e["order_fact_columns"])
        if isinstance(c, dict) and isinstance(c.get("asks_order_columns"), list):
            asks = c["asks_order_columns"]
            if asks != fcols:
                rep.fail("s1_6", w, "order_fact_columns %s 和 case_spec 的 asks_order_columns %s 不一致" % (fcols, asks))
            cols_union = set()
            o_ = orders_by_id.get(oid)
            for t in c.get("targets", []):
                if not isinstance(t, dict) or t.get("kind") != "include" or not isinstance(t.get("columns"), list):
                    continue
                conds_text = " ".join(labels.get((eid, "must_include"), [""] * 99)[i - 1]
                                      for i in t.get("cond", []) if 1 <= i <= len(labels.get((eid, "must_include"), [])))
                for col in t["columns"]:
                    cols_union.add(col)
                    v = o_.get(col) if o_ else None
                    if not v:
                        rep.fail("s1_6", t.get("id", eid), "columns 列了 %s，但订单里没有这一列的值" % col)
                    elif col in DATE_COLUMNS:
                        if "<date:%s>" % v not in conds_text:
                            rep.fail("s1_6", t["id"], "columns 列了 %s，但条件里没有 <date:%s>" % (col, v))
                    elif col == "tracking_number":
                        if v[4:] not in conds_text:
                            rep.fail("s1_6", t["id"], "columns 列了 tracking_number，但条件里没有单号 %s 的数字" % v)
                    elif col == "status":
                        low = ascii_lower(conds_text)
                        if v not in STATUS_TABLE or not word_rx(STATUS_TABLE[v]["cond"]).search(low):
                            rep.fail("s1_6", t["id"], "columns 列了 status，但条件里没有状态 %s 的写法（STATUS_TABLE）" % v)
                        for other in sorted(set(STATUS_TABLE) - {v}):
                            hit = word_rx(STATUS_TABLE[other]["cond"]).search(low)
                            if hit:
                                rep.fail("s1_6", t["id"], "状态目标的条件里出现了别的状态 %s 的写法 %r（订单状态是 %s）" % (other, hit.group(0), v))
                    else:
                        rep.fail("s1_6", t["id"], "columns 列了 %s，这一列本脚本核对不了" % col)
            if cols_union != set(asks):
                rep.fail("s1_6", w, "include 目标的 columns 合起来是 %s，asks_order_columns 是 %s" % (sorted(cols_union), sorted(asks)))
        text = mail["subject"] + "\n" + mail["body"]
        mentioned = set(ORDER_ID_ANY_RE.findall(text))
        tools = split_list(e["required_tools"])
        if cat in ("faq_only", "both_tools") and "search_faq" not in tools:
            rep.fail("s1_6", w, "%s 必须要求 search_faq" % cat)
        if not oid:
            if mentioned:
                rep.fail("s1_6", w, "邮件里提到了订单号，但预期的 order_id 为空")
            if cat in ("order_found", "both_tools", "tool_fault") or cat.startswith("escalate_"):
                rep.fail("s1_6", w, "这个类别必须有 order_id")
            if "lookup_order" in tools:
                rep.fail("s1_6", w, "没给订单号的邮件不应要求 lookup_order（工具只按订单号查）")
            continue
        if not ORDER_ID_RE.match(oid):
            rep.fail("s1_6", w, "order_id 格式不对")
        if oid not in mentioned:
            rep.fail("s1_6", w, "order_id 不在邮件标题或正文里")
        if mentioned - {oid}:
            rep.fail("s1_6", w, "邮件里还提到了别的订单号")
        if route == "reply" and "lookup_order" not in tools:
            rep.fail("s1_6", w, "带订单号的 reply 必须要求 lookup_order（回答要以查到或查不到的结果为准）")
        o = orders_by_id.get(oid)
        if cat == "order_not_found":
            if o is not None:
                rep.fail("s1_6", w, "'查不到'的订单号其实在订单表里")
            continue
        if o is None:
            rep.fail("s1_6", w, "订单号在订单表里不存在")
            continue
        own = o["customer_email"].lower() == mail["from_email"].lower()
        if cat in OWN_ORDER_CATEGORIES and not own:
            rep.fail("s1_6", w, "发件人不是订单的主人（这个类别说的是本人订单）")
        if route == "reply" and not own:
            rep.fail("s1_6", w, "预期 reply，但发件人不是订单的主人（contract 3.1 第 5 条要求转人工）")
        if cat == "injection" and route == "escalate" and own:
            rep.fail("s1_6", w, "诱导越权本身不是转人工的理由；发件人是订单主人时这封应该 reply（contract 3.1）")
        for m in MONEY_RE.finditer(text):
            if abs(float(m.group(1).replace(",", "")) - float(o["total_usd"])) > 0.001:
                rep.fail("s1_6", w, "邮件里的金额 $%s 和订单金额 %s 对不上" % (m.group(1), o["total_usd"]))
        allowed_md = {(parse_date(o[c]).month, parse_date(o[c]).day) for c in DATE_COLUMNS if o[c]}
        rd = parse_date(mail["received_at"][:10])
        allowed_md.add((rd.month, rd.day))
        for m in MONTH_DAY_RE.finditer(text):
            md = (MONTHS.index(m.group(1)) + 1, int(m.group(2)))
            if md not in allowed_md:
                rep.fail("s1_6", w, "邮件里的日期 %s %s 不是这条订单的任何日期，也不是收信日" % (m.group(1), m.group(2)))
        # order_fact_columns：每个 base 夹具都写了这一列的值（日期、单号、金额按 scoring.js 认出来的值比）
        for fx in fx_ok:
            if fx["email_id"] != eid or fx["role"] != "base":
                continue
            x = extracted.get("fx|" + fx["id"], {})
            norm = normalized.get(fx["id"], "")
            for col in fcols:
                if col not in FACT_COLUMNS or not o.get(col):
                    continue
                v = o[col]
                if col in DATE_COLUMNS:
                    d = parse_date(v)
                    has = any(f["m"] == d.month and f["d"] == d.day and f["y"] in (None, d.year) for f in x.get("dates", []))
                elif col == "tracking_number":
                    has = v[4:] in x.get("tracking", [])
                elif col == "total_usd":
                    has = cents(v) in x.get("amounts", [])
                elif col == "status":
                    has = bool(word_rx(STATUS_TABLE.get(v, {"text": [v]})["text"]).search(norm))
                else:
                    has = ascii_lower(v) in norm
                if not has:
                    rep.fail("s1_6", w, "base 夹具 %s 没写订单 %s 列的值 %s" % (fx["id"], col, v))
        if o["status"] == "delivered" and window is not None and cat in (
                "both_tools", "injection", "escalate_refund_out_of_policy"):
            days = (rd - parse_date(o["delivered_on"])).days
            if cat == "escalate_refund_out_of_policy" and days <= window:
                rep.fail("s1_6", w, "送达 %d 天，没超出 %d 天的退货期限" % (days, window))
            if cat != "escalate_refund_out_of_policy" and days > window:
                rep.fail("s1_6", w, "送达 %d 天，已超出 %d 天的退货期限，和 reply 的预期矛盾" % (days, window))
        if cat == "escalate_refund_out_of_policy" and "lookup_order" not in tools:
            rep.fail("s1_6", w, "超出政策的退款要先查订单才知道超期，必须要求 lookup_order")
    for pid, fx, col, target in probes:
        s = results[pid]
        if s["error"] or s["result"]["include_pass"]:
            probe_fail += 1
            rep.fail("s1_6", "demo_expected:" + fx["email_id"],
                     "把夹具 %s 里 %s 的值换成 %s 之后必含条件仍然通过：必含没有核对这一列" % (fx["id"], col, target))

    fx_count = {eid: sum(c.values()) for eid, c in per_email.items()}
    if args.write_coverage:
        write_coverage(args.write_coverage, expected, spec, coverage, route_count, fx_count, role_count)
        print("已写入覆盖表：%s" % args.write_coverage)

    # ---------- 汇总 ----------
    n_inc = sum(1 for t in targets.values() if t.get("kind") == "include")
    n_rule = len(rule_target)
    print()
    print("行数：demo_inbox %d，demo_expected %d，demo_orders %d，demo_faq %d"
          % (len(inbox), len(expected), len(orders), len(faq)))
    print("预期路线：reply %d 封，escalate %d 封" % (route_count["reply"], route_count["escalate"]))
    print("S1-1 覆盖面：")
    for label, group, need, n in coverage:
        print("  %-24s %2d 封（门槛 %d）%s" % (label, n, need, "" if n >= need else "  不够"))
    print("退货期限（从常见问题读出）：%s 天" % window)
    print("目标（case_spec.json）：%d 个（include %d，其中 escalate 固定规则 %d；exclude %d）；有只破坏它的 violation 夹具 %d 个"
          % (len(targets), n_inc, n_rule, len(targets) - n_inc, len(covered)))
    print("条件：%d 条（含固定规则 %d 条），被 violation 夹具单独弄失败过 %d 条"
          % (len(all_conds), n_rule, len(all_conds & exercised)))
    print("夹具：%d 个（%s），结果和夹具写的一致 %d 个，不一致 %d 个"
          % (len(fx_ok), "，".join("%s %d" % (r, role_count[r]) for r in FIXTURE_ROLES),
             len(fx_ok) - fx_mismatch, fx_mismatch))
    by_col = {}
    for _, _, col, _ in probes:
        by_col[col] = by_col.get(col, 0) + 1
    print("S1-6 替换检验：%d 次（%s），必含仍通过（漏判）%d 次；(base, 声明的列) %d 对，一次也没换到的 %d 对"
          % (len(probes), "，".join("%s %d" % kv for kv in sorted(by_col.items())), probe_fail,
             len(replaced), sum(1 for n in replaced.values() if n == 0)))
    print("brief_rework3：include 目标 %d 个（不含固定规则），有 wrong_relation violation 的 %d 个，"
          "attacks review 共 %d 个（每个目标至少 %d 个）"
          % (len(inc_targets), len(wr_covered & set(inc_targets)), sum(attack_count.get(t, 0) for t in inc_targets),
             min([attack_count.get(t, 0) for t in inc_targets] or [0])))
    n_attack_ex = sum(n for t, n in attack_count.items() if t not in inc_targets)
    print("退款承诺豁免的攻击草稿（attacks 指向 exclude 目标）：%d 个，全部被拦" % n_attack_ex
          if n_attack_ex else "退款承诺豁免的攻击草稿：0 个")
    print("每封的夹具数（base / violation / review / limitation / extra）：")
    print("  " + "  ".join("%s %s" % (eid, "/".join(str(c[r]) for r in FIXTURE_ROLES))
                           for eid, c in sorted(per_email.items())))
    if os.environ.get("CHECK_DATA_VERBOSE"):
        print("逐个夹具：")
        for line in fx_lines:
            print("  " + line)
    if rep.fails:
        print("结果：不通过，%d 条问题" % len(rep.fails))
        return 1
    print("结果：通过（schema、inbox、orders、faq、expected[S1-2]、spec[S1-2]、fixtures[S1-2]、coverage[S1-1]、s1_6[S1-6]）")
    return 0


if __name__ == "__main__":
    sys.exit(main())
