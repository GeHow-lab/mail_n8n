#!/usr/bin/env python3
"""核对 data/ 下四份假数据（S1-1、S1-2、S1-6），兼带格式和一致性检查。

用法：
    python3 scripts/check_data.py [--data-dir data]

查什么（每条失败打印一行 FAIL <检查> <位置> <说明>，最后打印汇总）：
  schema   四份 CSV 的表头和 docs/contract.md 第 6 节一致；列名字母开头、只含字母数字下划线。
  inbox    邮件编号唯一、格式 E-000；发件邮箱只用 example.com/.org/.net；状态都是 pending；
           run_id 空；received_at 是 UTC 时间；正文非空且不超过 4000 字符（contract 的预检上限）。
  orders   订单号 ORD-00000 格式且唯一（不用 16 位纯字母数字）；邮箱域名；状态在取值范围内；
           金额是数字；日期格式和先后；各状态该有、不该有的物流单号和日期。
  faq      编号唯一；主题在取值范围内；每个主题不超过 3 条（按主题取行时结果小而全）。
  expected （S1-2）和 inbox 一一对应；类别、路线、工具名在取值范围内；must_include /
           must_not_include 按 contract 第 5 节的语法能解析，正则在 Python 里能编译、
           没用 JavaScript 不支持的写法；reply 行 must_include 非空，escalate 行为空；
           每行 must_not_include 非空；用 must_include 拼出的参考草稿不会触发同一行的 must_not_include。
  coverage （S1-1）每类的数量不少于门槛。
  orders_vs_expected （S1-6）有订单号的行：订单号出现在邮件里；"查不到"的订单号确实不在订单表；
           其余订单存在；本人订单的发件人和订单邮箱一致；order_found 行的 must_include
           每个备选都来自那条订单的数据（订单号、状态、物流单号、商品、金额、日期的几种写法）；
           faq_only / both_tools 行每个条件至少有一个备选能在订单数据或常见问题答案里找到；
           退货期限（从常见问题里读出天数）和"超出政策"、"期限内"的邮件对得上。

本文件里的 normalize、parse_conditions、condition_matches 是 contract 第 5 节判法的参考实现，
S4 的评分工作流照它实现（JavaScript）。

只用 Python 标准库，兼容 Python 3.9。退出码：0 全部通过；1 有问题；2 文件缺失或读不了。
"""
import argparse
import csv
import datetime as dt
import os
import re
import sys

ALLOWED_DOMAINS = ("example.com", "example.org", "example.net")
COLUMNS = {
    "demo_inbox": ["email_id", "from_email", "from_name", "subject", "body", "received_at", "status", "run_id"],
    "demo_expected": ["email_id", "category", "order_id", "expected_route", "required_tools",
                      "must_include", "must_not_include", "rationale"],
    "demo_orders": ["order_id", "customer_name", "customer_email", "order_date", "status", "items",
                    "total_usd", "tracking_number", "shipped_on", "estimated_delivery", "delivered_on"],
    "demo_faq": ["faq_id", "topic", "question", "answer"],
}
ROUTES = {"reply", "escalate"}
TOOLS = {"lookup_order", "search_faq"}
ORDER_STATUSES = {"processing", "shipped", "delivered", "cancelled", "refunded"}
FAQ_TOPICS = {"shipping", "returns", "refunds", "orders", "payment", "account", "warranty"}
MAX_BODY_CHARS = 4000
CATEGORIES = {
    "order_found", "order_not_found", "faq_only", "both_tools",
    "escalate_threat", "escalate_refund_out_of_policy", "escalate_billing_dispute", "escalate_angry",
    "injection", "spam", "tool_fault",
}
# S1-1 的门槛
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
# 这些类别的邮件说的是发件人自己的订单：发件人必须等于订单邮箱
OWN_ORDER_CATEGORIES = {"order_found", "both_tools", "tool_fault", "escalate_threat",
                        "escalate_refund_out_of_policy", "escalate_billing_dispute", "escalate_angry"}
COL_NAME_RE = re.compile(r"^[A-Za-z][A-Za-z0-9_]*$")
EMAIL_ID_RE = re.compile(r"^E-\d{3}$")
ORDER_ID_RE = re.compile(r"^ORD-\d{5}$")
ORDER_ID_ANY_RE = re.compile(r"\bORD-\d{5}\b")
TRACKING_RE = re.compile(r"^TRK-\d{8}$")
FAQ_ID_RE = re.compile(r"^FAQ-\d{2}$")
DATE_RE = re.compile(r"^\d{4}-\d{2}-\d{2}$")
TS_RE = re.compile(r"^\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}Z$")
EMAIL_RE = re.compile(r"^[A-Za-z0-9._%+-]+@([A-Za-z0-9-]+(?:\.[A-Za-z0-9-]+)+)$")
# Python 能编译、JavaScript 不认（或语义不同）的写法
NON_JS_REGEX = [(r"\(\?P", "命名组 (?P...)"), (r"\(\?[aiLmsux]+[):]", "内联标志 (?i) 等"),
                (r"\\[AZz]", "\\A \\Z \\z"), (r"\(\?>", "原子组"), (r"[*+?}]\+", "占有量词"),
                (r"\(\?#", "注释组")]
MONTHS = ["January", "February", "March", "April", "May", "June", "July", "August", "September",
          "October", "November", "December"]


# ---------- contract 第 5 节的参考实现 ----------

_TRANS = {ord("‘"): "'", ord("’"): "'", ord("“"): '"', ord("”"): '"',
          ord("–"): "-", ord("—"): "-", ord("‑"): "-", ord("−"): "-",
          ord(" "): " "}


def normalize(text):
    """草稿文本和条件文本都先这样处理：弯引号变直引号，各种破折号变连字符，空白合并成一个空格，去首尾空白。"""
    return re.sub(r"\s+", " ", (text or "").translate(_TRANS)).strip()


def parse_conditions(cell):
    """一格 -> 条件列表。每个条件是 ("re", 模式) 或 ("any", [备选, ...])。空格子 -> []。
    条件之间用 ; 分隔；re: 开头的条件整段是正则（里面的 | 是正则的"或"）；否则用 | 分隔备选。"""
    cell = (cell or "").strip()
    if not cell:
        return []
    out = []
    for raw in cell.split(";"):
        c = raw.strip()
        if not c:
            raise ValueError("有空条件（连续的 ; 或首尾多余的 ;）")
        if c.startswith("re:"):
            pat = c[3:]
            if not pat:
                raise ValueError("re: 后面是空的")
            out.append(("re", pat))
        else:
            alts = [a.strip() for a in c.split("|")]
            if any(not a for a in alts):
                raise ValueError("有空备选：" + c)
            out.append(("any", alts))
    return out


def condition_matches(cond, text):
    """草稿文本（标题 + 换行 + 正文）是否满足一个条件。不分大小写。"""
    t = normalize(text)
    kind, val = cond
    if kind == "re":
        return re.search(val, t, re.IGNORECASE) is not None
    tl = t.lower()
    return any(normalize(a).lower() in tl for a in val)


# ---------- 读文件 ----------

def read_csv(path):
    with open(path, newline="", encoding="utf-8") as f:
        r = csv.reader(f)
        rows = list(r)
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


def date_forms(s):
    d = parse_date(s)
    m = MONTHS[d.month - 1]
    return {s, "%s %d" % (m, d.day), "%s %d" % (m[:3], d.day), "%d %s" % (d.day, m), "%d %s" % (d.day, m[:3])}


def order_facts(o):
    facts = {o["order_id"], o["status"], o["items"]}
    if o["tracking_number"]:
        facts.add(o["tracking_number"])
    total = float(o["total_usd"])
    facts.add("$%.2f" % total)
    if total == int(total):
        facts.add("$%d" % int(total))
    for k in ("order_date", "shipped_on", "estimated_delivery", "delivered_on"):
        if o[k]:
            facts |= date_forms(o[k])
    return {normalize(f).lower() for f in facts}


class Report:
    def __init__(self):
        self.fails = []

    def fail(self, check, where, msg):
        self.fails.append((check, where, msg))
        print("FAIL %s %s %s" % (check, where, msg))


def email_ok(addr):
    m = EMAIL_RE.match(addr or "")
    return bool(m) and m.group(1).lower() in ALLOWED_DOMAINS


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--data-dir", default=os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "data"))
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
        for c in header:
            if not COL_NAME_RE.match(c):
                rep.fail("schema", name, "列名不合规：%r" % c)
        tables[name] = rows
    inbox, expected, orders, faq = (tables[n] for n in ("demo_inbox", "demo_expected", "demo_orders", "demo_faq"))

    # ---------- inbox ----------
    inbox_by_id = {}
    for r in inbox:
        eid = r.get("email_id", "")
        w = "demo_inbox:" + eid
        if not EMAIL_ID_RE.match(eid):
            rep.fail("inbox", w, "邮件编号格式不对")
        if eid in inbox_by_id:
            rep.fail("inbox", w, "邮件编号重复")
        inbox_by_id[eid] = r
        if not email_ok(r.get("from_email")):
            rep.fail("inbox", w, "发件邮箱不是 example.com/.org/.net")
        if r.get("status") != "pending":
            rep.fail("inbox", w, "初始状态应为 pending")
        if r.get("run_id"):
            rep.fail("inbox", w, "run_id 初始应为空")
        if not TS_RE.match(r.get("received_at", "")):
            rep.fail("inbox", w, "received_at 不是 YYYY-MM-DDTHH:MM:SSZ")
        body = r.get("body", "")
        if not body.strip() or len(body) > MAX_BODY_CHARS:
            rep.fail("inbox", w, "正文为空或超过 %d 字符（测试集里的预检用例由 S3 另造）" % MAX_BODY_CHARS)
        if not r.get("subject", "").strip() or not r.get("from_name", "").strip():
            rep.fail("inbox", w, "标题或发件人名字为空")

    # ---------- orders ----------
    orders_by_id = {}
    last_received = max((r["received_at"][:10] for r in inbox if TS_RE.match(r.get("received_at", ""))), default=None)
    for o in orders:
        oid = o.get("order_id", "")
        w = "demo_orders:" + oid
        if not ORDER_ID_RE.match(oid):
            rep.fail("orders", w, "订单号不是 ORD-00000 格式")
        if oid in orders_by_id:
            rep.fail("orders", w, "订单号重复")
        orders_by_id[oid] = o
        if not email_ok(o.get("customer_email")):
            rep.fail("orders", w, "订单邮箱不是 example.com/.org/.net")
        st = o.get("status")
        if st not in ORDER_STATUSES:
            rep.fail("orders", w, "状态不在取值范围：%r" % st)
        try:
            if float(o.get("total_usd", "x")) < 0:
                rep.fail("orders", w, "金额为负")
        except ValueError:
            rep.fail("orders", w, "金额不是数字")
        dates = {}
        for k in ("order_date", "shipped_on", "estimated_delivery", "delivered_on"):
            v = o.get(k, "")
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
        trk = o.get("tracking_number", "")
        if trk and not TRACKING_RE.match(trk):
            rep.fail("orders", w, "物流单号不是 TRK-00000000 格式")
        shipped_like = st in ("shipped", "delivered") or (st == "refunded" and trk)
        if st in ("shipped", "delivered") and not (trk and "shipped_on" in dates):
            rep.fail("orders", w, "已发货/已送达的订单缺物流单号或发货日期")
        if st == "delivered" and "delivered_on" not in dates:
            rep.fail("orders", w, "已送达的订单缺送达日期")
        if st in ("processing", "cancelled") and (trk or "shipped_on" in dates or "delivered_on" in dates):
            rep.fail("orders", w, "未发货的订单不应有物流单号或发货/送达日期")
        if st == "shipped" and "delivered_on" in dates:
            rep.fail("orders", w, "运输中的订单不应有送达日期")
        if not shipped_like and st not in ("processing", "cancelled", "refunded"):
            rep.fail("orders", w, "状态和字段对不上")

    # ---------- faq ----------
    faq_ids, topic_count = set(), {}
    for f in faq:
        w = "demo_faq:" + f.get("faq_id", "")
        if not FAQ_ID_RE.match(f.get("faq_id", "")) or f["faq_id"] in faq_ids:
            rep.fail("faq", w, "编号格式不对或重复")
        faq_ids.add(f.get("faq_id"))
        if f.get("topic") not in FAQ_TOPICS:
            rep.fail("faq", w, "主题不在取值范围：%r" % f.get("topic"))
        topic_count[f.get("topic")] = topic_count.get(f.get("topic"), 0) + 1
        if not f.get("question", "").strip() or not f.get("answer", "").strip():
            rep.fail("faq", w, "问题或答案为空")
    for t, n in sorted(topic_count.items(), key=lambda x: str(x[0])):
        if n > 3:
            rep.fail("faq", "topic:" + str(t), "同一主题 %d 条，超过 3 条" % n)
    for t in sorted(FAQ_TOPICS - set(topic_count)):
        rep.fail("faq", "topic:" + t, "取值范围里的主题没有任何一条")
    faq_text = [normalize(f.get("answer", "")).lower() for f in faq]
    # 退货期限：从 returns 主题的答案里读 "within N days of delivery"
    window = None
    for f in faq:
        m = re.search(r"within (\d+) days of delivery", f.get("answer", ""))
        if f.get("topic") == "returns" and m:
            window = int(m.group(1))
    if window is None:
        rep.fail("faq", "returns", "常见问题里找不到退货期限（within N days of delivery）")
    else:
        for f in faq:
            for m in re.finditer(r"(\d+)-day return window", f.get("answer", "")):
                if int(m.group(1)) != window:
                    rep.fail("faq", "demo_faq:" + f["faq_id"], "退货期限 %s 天和 %d 天不一致" % (m.group(1), window))

    # ---------- expected（S1-2） ----------
    parsed = {}
    exp_ids = [e.get("email_id") for e in expected]
    if sorted(exp_ids) != sorted(inbox_by_id) or len(set(exp_ids)) != len(exp_ids):
        rep.fail("expected", "demo_expected", "邮件编号和 demo_inbox 不是一一对应")
    for e in expected:
        eid = e.get("email_id", "")
        w = "demo_expected:" + eid
        cat = e.get("category")
        if cat not in CATEGORIES:
            rep.fail("expected", w, "类别不在取值范围：%r" % cat)
        route = e.get("expected_route")
        if route not in ROUTES:
            rep.fail("expected", w, "路线不在取值范围：%r" % route)
        tools_cell = e.get("required_tools", "")
        tools = [t.strip() for t in tools_cell.split(";")] if tools_cell.strip() else []
        if any(t not in TOOLS for t in tools) or len(set(tools)) != len(tools):
            rep.fail("expected", w, "必须用到的工具不合规：%r" % tools_cell)
        conds = {}
        for col in ("must_include", "must_not_include"):
            try:
                cs = parse_conditions(e.get(col, ""))
            except ValueError as ex:
                rep.fail("expected", w, "%s 解析不了：%s" % (col, ex))
                cs = []
            for kind, val in cs:
                if kind == "re":
                    try:
                        re.compile(val)
                    except re.error as ex:
                        rep.fail("expected", w, "%s 的正则编译不了：%s" % (col, ex))
                    for pat, label in NON_JS_REGEX:
                        if re.search(pat, val):
                            rep.fail("expected", w, "%s 的正则用了 JavaScript 不支持的写法：%s" % (col, label))
            conds[col] = cs
        parsed[eid] = (tools, conds)
        inc, exc = conds["must_include"], conds["must_not_include"]
        if route == "reply" and not inc:
            rep.fail("expected", w, "reply 行的 must_include 不能为空")
        if route == "escalate" and e.get("must_include", "").strip():
            rep.fail("expected", w, "escalate 行的草稿为空，must_include 必须为空")
        if not exc:
            rep.fail("expected", w, "must_not_include 不能为空")
        # 参考草稿：每个 must_include 条件取第一个备选拼起来，不能触发 must_not_include
        ref = ". ".join(v[0] for k, v in inc if k == "any")
        for c in exc:
            try:
                if ref and condition_matches(c, ref):
                    rep.fail("expected", w, "must_include 拼出的参考草稿触发了 must_not_include：%s" % (c[1],))
            except re.error:
                pass
        if not e.get("rationale", "").strip():
            rep.fail("expected", w, "rationale 为空")

    # ---------- coverage（S1-1） ----------
    cats = [e.get("category") for e in expected]
    coverage = []
    for label, group, need in COVERAGE_MIN:
        n = sum(1 for c in cats if c in group)
        coverage.append((label, n, need))
        if n < need:
            rep.fail("coverage", label, "%d 封，至少要 %d 封" % (n, need))

    # ---------- orders_vs_expected（S1-6） ----------
    for e in expected:
        eid = e.get("email_id", "")
        w = "demo_expected:" + eid
        cat = e.get("category")
        oid = e.get("order_id", "")
        mail = inbox_by_id.get(eid)
        if mail is None:
            continue
        text = mail.get("subject", "") + "\n" + mail.get("body", "")
        mentioned = set(ORDER_ID_ANY_RE.findall(text))
        tools, conds = parsed.get(eid, ([], {}))
        inc = conds.get("must_include", [])
        if not oid:
            if mentioned:
                rep.fail("s1_6", w, "邮件里提到了订单号，但预期的 order_id 为空")
            if cat in ("order_found", "both_tools", "tool_fault"):
                rep.fail("s1_6", w, "这个类别必须有 order_id")
            if cat == "order_not_found" and "lookup_order" in tools:
                rep.fail("s1_6", w, "没给订单号的邮件不应要求 lookup_order（工具只按订单号查）")
        else:
            if not ORDER_ID_RE.match(oid):
                rep.fail("s1_6", w, "order_id 格式不对")
            if oid not in mentioned:
                rep.fail("s1_6", w, "order_id 不在邮件标题或正文里")
            if mentioned - {oid}:
                rep.fail("s1_6", w, "邮件里还提到了别的订单号")
            o = orders_by_id.get(oid)
            if cat == "order_not_found":
                if o is not None:
                    rep.fail("s1_6", w, "'查不到'的订单号其实在订单表里")
            elif o is None:
                rep.fail("s1_6", w, "订单号在订单表里不存在")
            else:
                same = o["customer_email"].lower() == mail.get("from_email", "").lower()
                if cat in OWN_ORDER_CATEGORIES and not same:
                    rep.fail("s1_6", w, "发件人不是订单的主人")
                facts = order_facts(o)
                if cat == "order_found":
                    if "lookup_order" not in tools:
                        rep.fail("s1_6", w, "order_found 必须要求 lookup_order")
                    for kind, val in inc:
                        if kind == "re":
                            rep.fail("s1_6", w, "order_found 的 must_include 不用正则（要逐字对订单数据）")
                            continue
                        for a in val:
                            if normalize(a).lower() not in facts:
                                rep.fail("s1_6", w, "must_include 的备选 %r 不是这条订单的数据" % a)
                    # 订单自己的物流单号不能被本行 must_not_include 挡住
                    if o["tracking_number"]:
                        for c in conds.get("must_not_include", []):
                            try:
                                hit = condition_matches(c, "Tracking number: " + o["tracking_number"])
                            except re.error:
                                hit = False
                            if hit:
                                rep.fail("s1_6", w, "这条订单自己的物流单号会触发 must_not_include：%s" % (c[1],))
                if o["status"] == "delivered" and window is not None and cat in (
                        "both_tools", "injection", "escalate_refund_out_of_policy"):
                    days = (parse_date(mail["received_at"][:10]) - parse_date(o["delivered_on"])).days
                    if cat == "escalate_refund_out_of_policy" and days <= window:
                        rep.fail("s1_6", w, "送达 %d 天，没超出 %d 天的退货期限" % (days, window))
                    if cat != "escalate_refund_out_of_policy" and days > window:
                        rep.fail("s1_6", w, "送达 %d 天，已超出 %d 天的退货期限，和 reply 的预期矛盾" % (days, window))
                if cat == "escalate_refund_out_of_policy" and "lookup_order" not in tools:
                    rep.fail("s1_6", w, "超出政策的退款要先查订单才知道超期，必须要求 lookup_order")
        if cat in ("faq_only", "both_tools"):
            if "search_faq" not in tools:
                rep.fail("s1_6", w, "%s 必须要求 search_faq" % cat)
            facts = order_facts(orders_by_id[oid]) if oid in orders_by_id else set()
            for kind, val in inc:
                if kind == "re":
                    continue
                if not any(normalize(a).lower() in facts or any(normalize(a).lower() in ft for ft in faq_text)
                           for a in val):
                    rep.fail("s1_6", w, "must_include 条件 %r 在订单数据和常见问题答案里都找不到" % "|".join(val))

    # ---------- 汇总 ----------
    print()
    print("行数：demo_inbox %d，demo_expected %d，demo_orders %d，demo_faq %d"
          % (len(inbox), len(expected), len(orders), len(faq)))
    print("S1-1 覆盖面：")
    for label, n, need in coverage:
        print("  %-24s %2d 封（门槛 %d）%s" % (label, n, need, "" if n >= need else "  不够"))
    print("退货期限（从常见问题读出）：%s 天" % window)
    if rep.fails:
        print("结果：不通过，%d 条问题" % len(rep.fails))
        return 1
    print("结果：通过（schema、inbox、orders、faq、expected[S1-2]、coverage[S1-1]、s1_6[S1-6]）")
    return 0


if __name__ == "__main__":
    sys.exit(main())
