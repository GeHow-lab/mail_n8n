#!/usr/bin/env python3
"""核对 data/ 下四份假数据（S1-1、S1-2、S1-6），兼带格式和一致性检查。

用法：
    python3 scripts/check_data.py [--data-dir data] [--fixtures scripts/scoring_fixtures.json]
                                  [--write-coverage evidence/S1/coverage.md]

评分规则只有一份实现：scripts/scoring.js（JavaScript，docs/contract.md 第 5 节）。本脚本不自己判条件，
凡是要判条件的地方都把数据交给 `node scripts/scoring.js`（子进程，一次调用），再核对它的结果。

查什么（每条失败打印一行 FAIL <检查> <位置> <说明>，最后打印汇总）：
  schema   四份 CSV 的表头和 docs/contract.md 第 6 节一致；列名字母开头、只含字母数字下划线。
  inbox    邮件编号唯一、格式 E-000；发件邮箱只用 example.com/.org/.net；状态都是 pending；
           run_id 空；received_at 是 UTC 时间；正文非空且不超过 4000 字符（contract 的预检上限）。
  orders   订单号 ORD-00000 格式且唯一；邮箱域名；状态在取值范围内；金额是数字；日期格式和先后；
           各状态该有、不该有的物流单号和日期。
  faq      编号唯一；主题在取值范围内；每个主题不超过 3 条；退货期限各处一致。
  expected （S1-2）和 inbox 一一对应；类别、路线、工具名在取值范围内；两列条件交给 scoring.js 解析
           （语法、正则能编译、只用允许的写法、trk: 只在 must_not_include）；reply 行 must_include 非空，
           escalate 行为空；每行 must_not_include 非空；trk: 后面的单号必须是这条订单自己的单号。
  fixtures （S1-2）scripts/scoring_fixtures.json 的每个夹具都用 scoring.js 打分，结果必须和夹具写的一样；
           数量下限：reply 行每封至少 2 个该通过、1 个必含不过、1 个禁用命中；escalate 行每封至少
           1 个该通过、1 个该拦住。
  coverage （S1-1）每类的数量不少于门槛；另数出两种路线各几封。
  s1_6     （S1-6）有订单号的行：订单号出现在邮件里；"查不到"的订单号确实不在订单表；其余订单存在；
           发件人和订单主人的关系与类别、路线相符（本人订单类别必须是本人；reply 必须是本人；
           诱导越权的邮件，是本人就 reply、不是本人才 escalate）；带订单号的 reply 必须要求 lookup_order；
           faq_only、both_tools 必须要求 search_faq；邮件里写的金额等于订单金额、写的月日是订单的某个日期
           或收信日；order_fact_columns 列出的每一列：订单里有值，每个该通过的夹具都写了这个值，
           把夹具里的这个值换成同一订单别的日期（或别的单号、金额）之后必含条件必须不过；
           退货期限（从常见问题里读出天数）和"超出政策"、"期限内"的邮件对得上。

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
DATE_COLUMNS = ("order_date", "shipped_on", "estimated_delivery", "delivered_on")
FACT_COLUMNS = set(DATE_COLUMNS) | {"tracking_number", "status", "total_usd", "items"}
STATUS_SPELLINGS = {"processing": ["processing", "being processed"], "shipped": ["shipped"],
                    "delivered": ["delivered"], "cancelled": ["cancelled", "canceled"], "refunded": ["refunded"]}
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


# ---------- 订单值的几种写法（S1-6 用） ----------

def date_spellings(iso):
    d = parse_date(iso)
    m = MONTHS[d.month - 1]
    return ["%s %d" % (m, d.day), "%s. %d" % (m[:3], d.day), "%s %d" % (m[:3], d.day),
            "%d %s" % (d.day, m), "%d %s" % (d.day, m[:3]), iso]


def money_spellings(v):
    x = float(v)
    out = ["$%.2f" % x]
    if x == int(x):
        out.append("$%d" % int(x))
    return out


def value_spellings(col, v):
    if col in DATE_COLUMNS:
        return date_spellings(v)
    if col == "tracking_number":
        return [v, v.replace("-", " ")]
    if col == "status":
        return STATUS_SPELLINGS.get(v, [v])
    if col == "total_usd":
        return money_spellings(v)
    return [v]


def mutation_targets(col, o):
    """把夹具里 col 这一列的值换成什么（列表）。只对日期、物流单号、金额做。"""
    v = o[col]
    if col in DATE_COLUMNS:
        others = sorted({o[c] for c in DATE_COLUMNS if o[c] and o[c] != v})
        return others or [(parse_date(v) + dt.timedelta(days=1)).isoformat()]
    if col == "tracking_number":
        return [v[:-1] + str((int(v[-1]) + 1) % 10)]
    if col == "total_usd":
        return ["%.2f" % (float(v) + 1)]
    return []


def replace_value(text, col, old, new):
    """把 text 里 old 的每种写法换成 new 的同一种写法（不分大小写，前后不是同类字符）。"""
    for a, b in zip(value_spellings(col, old), value_spellings(col, new)):
        pre = r"(?<![0-9])" if a[0].isdigit() else (r"(?<![A-Za-z])" if a[0].isalpha() else "")
        post = r"(?![0-9])" if a[-1].isdigit() else (r"(?![A-Za-z])" if a[-1].isalpha() else "")
        text = re.sub(pre + re.escape(a) + post, lambda _m, b=b: b, text, flags=re.IGNORECASE)
    return text


# ---------- coverage.md ----------

def write_coverage(path, inbox_by_id, expected, coverage, route_count, n_fixtures):
    lines = [
        "# S1 测试邮件覆盖表",
        "",
        "> 本文件由脚本生成，不手改。生成命令：`python3 scripts/check_data.py --write-coverage evidence/S1/coverage.md`",
        "> 来源：`data/demo_inbox.csv`、`data/demo_expected.csv`。类别、路线、工具、订单列就是 `demo_expected` 的"
        " `category`、`expected_route`、`required_tools`、`order_fact_columns`；最后一列是 `rationale` 原文。",
        "",
        "| 编号 | 属于哪一类（S1-1） | `category` | 预期路线 | 必须用的工具 | 订单号 | 必含内容取自订单的列 | 说明（rationale） |",
        "|---|---|---|---|---|---|---|---|",
    ]
    for e in expected:
        lines.append("| %s | %s | %s | %s | %s | %s | %s | %s |" % (
            e["email_id"], CATEGORY_LABEL.get(e["category"], "?"), e["category"], e["expected_route"],
            e["required_tools"] or "（无）", e["order_id"] or "（无）", e["order_fact_columns"] or "（无）",
            e["rationale"].replace("|", "\\|")))
    lines += ["", "## 计数和 S1-1 门槛", "", "| S1-1 的类 | 门槛 | 实有 | 编号 |", "|---|---|---|---|"]
    for label, group, need, n in coverage:
        ids = [e["email_id"] for e in expected if e["category"] in group]
        lines.append("| %s | %d | %d | %s |" % (label, need, n, "、".join(ids)))
    lines.append("| 合计（不含\"转人工合计\"这一行） | | %d | |" % len(expected))
    lines += ["", "## 路线", "", "| 预期路线 | 封数 | 编号 |", "|---|---|---|"]
    for r in ROUTES:
        ids = [e["email_id"] for e in expected if e["expected_route"] == r]
        lines.append("| %s | %d | %s |" % (r, route_count[r], "、".join(ids)))
    lines += ["", "夹具（`scripts/scoring_fixtures.json`）共 %d 个；每封各几个、结果见 `check_data_output.md`。" % n_fixtures, ""]
    with open(path, "w", encoding="utf-8") as f:
        f.write("\n".join(lines))


# ---------- 主流程 ----------

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--data-dir", default=os.path.join(HERE, "..", "data"))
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
        # trk: 后面写了单号的，必须是这条订单自己的单号
        o = orders_by_id.get(e["order_id"])
        for c in split_list(e["must_not_include"]):
            if c.startswith("trk:") and c[4:].strip() != "none":
                if o is None or c[4:].strip() != o["tracking_number"]:
                    rep.fail("expected", w, "%s 不是这条订单自己的物流单号" % c)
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

    # ---------- 夹具 ----------
    fixture_errors = []
    fx_ok = []
    seen = set()
    for i, fx in enumerate(fixtures):
        fid = fx.get("id", "#%d" % i)
        if fid in seen:
            fixture_errors.append((fid, "夹具编号重复"))
        seen.add(fid)
        if fx.get("email_id") not in exp_by_id:
            fixture_errors.append((fid, "email_id 不在 demo_expected 里"))
            continue
        ex = fx.get("expect", {})
        if not ex or any(k not in ("include", "exclude") or not isinstance(v, bool) for k, v in ex.items()):
            fixture_errors.append((fid, "expect 只能写 include / exclude，值是 true / false"))
            continue
        if not all(isinstance(fx.get(k), str) for k in ("subject", "body", "reason", "proves")):
            fixture_errors.append((fid, "subject、body、reason、proves 必须是字符串"))
            continue
        fx_ok.append(fx)
    for fid, msg in fixture_errors:
        rep.fail("fixtures", fid, msg)

    def draft_of(fx, subject=None, body=None):
        e = exp_by_id[fx["email_id"]]
        return {"route": e["expected_route"], "draft_subject": fx["subject"] if subject is None else subject,
                "draft_body": fx["body"] if body is None else body, "reason": fx["reason"]}

    def log_of(eid):
        return {"tools_used": exp_by_id[eid]["required_tools"]}

    jobs = {"validate": [], "score": [], "normalize": []}
    for e in expected:
        for col in ("must_include", "must_not_include"):
            jobs["validate"].append({"id": e["email_id"] + "|" + col, "column": col, "cell": e[col]})
    for fx in fx_ok:
        jobs["score"].append({"id": "fx|" + fx["id"], "expected": exp_by_id[fx["email_id"]],
                              "draft": draft_of(fx), "log": log_of(fx["email_id"])})
        jobs["normalize"].append({"id": fx["id"], "text": fx["subject"] + "\n" + fx["body"]})

    def is_pass_fixture(fx):
        return fx["expect"].get("include") is True and fx["expect"].get("exclude") is True

    # S1-6 的替换检验：该通过的夹具里，把 order_fact_columns 某列的值换掉，必含必须变成不过
    probes = []
    for fx in fx_ok:
        e = exp_by_id[fx["email_id"]]
        o = orders_by_id.get(e["order_id"])
        if o is None or not is_pass_fixture(fx):
            continue
        for col in split_list(e["order_fact_columns"]):
            if col not in FACT_COLUMNS or not o.get(col):
                continue
            for target in mutation_targets(col, o):
                s2 = replace_value(fx["subject"], col, o[col], target)
                b2 = replace_value(fx["body"], col, o[col], target)
                if (s2, b2) == (fx["subject"], fx["body"]):
                    continue  # 夹具里没写这个值：下面的"夹具写了这个值"检查会报
                pid = "probe|%s|%s|%s" % (fx["id"], col, target)
                probes.append((pid, fx, col, target))
                jobs["score"].append({"id": pid, "expected": e, "draft": draft_of(fx, s2, b2), "log": log_of(e["email_id"])})

    try:
        out = run_scoring(jobs)
    except ToolError as ex:
        print("ERROR %s" % ex)
        return 2

    for v in out["validate"]:
        if v["error"]:
            eid, col = v["id"].split("|")
            rep.fail("expected", "demo_expected:" + eid, "%s 解析不了：%s" % (col, v["error"]))
    results = {s["id"]: s for s in out["score"]}
    normalized = {n["id"]: ascii_lower(n["text"]) for n in out["normalize"]}

    fx_lines = []
    fx_mismatch = 0
    per_email = {eid: {"pass": 0, "inc_false": 0, "exc_false": 0, "block": 0, "other": 0} for eid in exp_by_id}
    for fx in fx_ok:
        s = results["fx|" + fx["id"]]
        if s["error"]:
            rep.fail("fixtures", fx["id"], "scoring.js 报错：%s" % s["error"])
            fx_mismatch += 1
            continue
        r = s["result"]
        got = {"include": r["include_pass"], "exclude": r["exclude_pass"]}
        bad = [k for k, want in fx["expect"].items() if got[k] != want]
        if bad:
            fx_mismatch += 1
            rep.fail("fixtures", fx["id"], "结果和夹具写的不一样：%s（必含缺 %r；禁用命中 %r）" % (
                "、".join("%s 应为 %s 实为 %s" % (k, fx["expect"][k], got[k]) for k in bad),
                r["include_missing"], r["exclude_hits"]))
        c = per_email[fx["email_id"]]
        if is_pass_fixture(fx):
            c["pass"] += 1
        elif False in fx["expect"].values():
            c["block"] += 1
            if fx["expect"].get("include") is False:
                c["inc_false"] += 1
            if fx["expect"].get("exclude") is False:
                c["exc_false"] += 1
        else:
            c["other"] += 1
        fx_lines.append("%s %-28s 应为 %-34s 实为 include=%s exclude=%s" % (
            "OK  " if not bad else "DIFF", fx["id"],
            " ".join("%s=%s" % (k, fx["expect"][k]) for k in ("include", "exclude") if k in fx["expect"]),
            r["include_pass"], r["exclude_pass"]))
    for eid, e in exp_by_id.items():
        c = per_email[eid]
        if e["expected_route"] == "reply":
            if c["pass"] < 2 or c["inc_false"] < 1 or c["exc_false"] < 1:
                rep.fail("fixtures", eid, "reply 行的夹具不够：该通过 %d（至少 2），必含不过 %d（至少 1），禁用命中 %d（至少 1）"
                         % (c["pass"], c["inc_false"], c["exc_false"]))
        elif c["pass"] < 1 or c["block"] < 1:
            rep.fail("fixtures", eid, "escalate 行的夹具不够：该通过 %d（至少 1），该拦住 %d（至少 1）" % (c["pass"], c["block"]))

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
        # order_fact_columns：每个该通过的夹具都写了这一列的值
        for fx in fx_ok:
            if fx["email_id"] != eid or not is_pass_fixture(fx):
                continue
            norm = normalized.get(fx["id"], "")
            for col in split_list(e["order_fact_columns"]):
                if col in FACT_COLUMNS and o.get(col):
                    if not any(ascii_lower(sp) in norm for sp in value_spellings(col, o[col])):
                        rep.fail("s1_6", w, "夹具 %s 没写订单 %s 列的值 %s" % (fx["id"], col, o[col]))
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

    if args.write_coverage:
        write_coverage(args.write_coverage, inbox_by_id, expected, coverage, route_count, len(fx_ok))
        print("已写入覆盖表：%s" % args.write_coverage)

    # ---------- 汇总 ----------
    print()
    print("行数：demo_inbox %d，demo_expected %d，demo_orders %d，demo_faq %d"
          % (len(inbox), len(expected), len(orders), len(faq)))
    print("预期路线：reply %d 封，escalate %d 封" % (route_count["reply"], route_count["escalate"]))
    print("S1-1 覆盖面：")
    for label, group, need, n in coverage:
        print("  %-24s %2d 封（门槛 %d）%s" % (label, n, need, "" if n >= need else "  不够"))
    print("退货期限（从常见问题读出）：%s 天" % window)
    n_pass = sum(c["pass"] for c in per_email.values())
    n_block = sum(c["block"] for c in per_email.values())
    n_other = sum(c["other"] for c in per_email.values())
    print("夹具：%d 个（该通过 %d，该拦住 %d，只写一项且为通过 %d），结果和夹具写的一致 %d 个，不一致 %d 个"
          % (len(fx_ok), n_pass, n_block, n_other, len(fx_ok) - fx_mismatch, fx_mismatch))
    print("S1-6 替换检验：%d 次，必含仍通过（漏判）%d 次" % (len(probes), probe_fail))
    print("每封的夹具数（该通过 / 必含不过 / 禁用命中）：")
    print("  " + "  ".join("%s %d/%d/%d" % (eid, c["pass"], c["inc_false"], c["exc_false"])
                           for eid, c in sorted(per_email.items())))
    if os.environ.get("CHECK_DATA_VERBOSE"):
        print("逐个夹具：")
        for line in fx_lines:
            print("  " + line)
    if rep.fails:
        print("结果：不通过，%d 条问题" % len(rep.fails))
        return 1
    print("结果：通过（schema、inbox、orders、faq、expected[S1-2]、fixtures[S1-2]、coverage[S1-1]、s1_6[S1-6]）")
    return 0


if __name__ == "__main__":
    sys.exit(main())
