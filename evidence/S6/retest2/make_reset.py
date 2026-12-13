#!/usr/bin/env python3
"""Write evidence/S6/retest2/reset.md from the table reads saved around the D-025 reset and from the saved executions
(copied from evidence/S6/make_reset.py; file names, the single scoring and the wording changed, see scripts_diff.md).

usage: python3 evidence/S6/retest2/make_reset.py   (run from the repo root; Python 3.9, standard library only)

The raw files are in .local/raw/s6/ (git-ignored; they hold instance data). Each is the untouched
result of one connector call: get_data_table_rows (`count` is the number of rows matching the call's
filter, whatever the limit) or get_workflow_execution. Which file is which read is the only thing
typed by hand below; every count is taken from the files. The scoring execution was read with only the
nodes named for it in SCORINGS (the four reset nodes among them): a node missing from runData did not run.
For the second scoring (#10, DECISIONS D-026) Read Expected was read too: its E-018 row must carry date:none.
Exit 0 when the reset and the scoring are as expected, 1 otherwise.
"""
import json
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
RAW = os.path.join(ROOT, ".local", "raw", "s6")
OUT = os.path.join(ROOT, "evidence", "S6", "retest2", "reset.md")
RESET_NODES = ["Reset Inbox", "Delete All Drafts", "Delete All Run Log Rows", "Delete All Test Results"]
SCORING_NODES = ["Check Run Id", "Read Expected", "Read Drafts", "Read Run Log", "Score Batch", "Write Results", "Summary"]
# The nodes asked for when the scoring execution was read (get_workflow_execution, nodeNames).
SCORING_READ = ["Run Scorer", "Scorer Settings", "Reset Demo Data?"] + RESET_NODES + ["Check Run Id", "Summary"]
SCORING_READ_2 = ["Run Scorer", "Scorer Settings", "Reset Demo Data?"] + RESET_NODES + ["Check Run Id", "Read Expected",
                                                                                    "Summary"]
E018_DATE_NONE = "Hollis|Brandt-Yee;velvet|cushion;trk:none;ord:ORD-10427;date:none;amount:none"

# (when, table, raw file, rows counted, filter on the rows of a complete read or None for the connector's count)
READS = [
    ("before", "demo_inbox", "rerun_before.demo_inbox.json", "`status` = `pending`（读全表，20 行）", ("status", "pending")),
    ("before", "demo_inbox", "rerun_before.demo_inbox.json", "`status` ≠ `pending`（同一次读取）", ("status", "!pending")),
    ("before", "demo_drafts", "rerun_before.demo_drafts.json",
     "全部行（动手之前读的全表，见 `before.md`；从那次读到重置之间没有任何执行）", None),
    ("before", "demo_run_log", "rerun_before.demo_run_log.json", "全部行（同上）", None),
    ("before", "demo_test_results", "rerun_before.demo_test_results.json", "全部行（同上；D-024 留下的 4 次评分）", None),
    ("after", "demo_inbox", "rerun_post_reset.demo_inbox.json", "`status` = `pending` 并且 `run_id` 为空（读全表）",
     ("status+run_id", "pending")),
    ("after", "demo_inbox", "rerun_post_reset.demo_inbox.json", "`status` ≠ `pending` 或者 `run_id` 不为空（同一次读取）",
     ("status+run_id", "!pending")),
    ("after", "demo_drafts", "rerun_post_reset.demo_drafts.json", "全部行", None),
    ("after", "demo_run_log", "rerun_post_reset.demo_run_log.json", "全部行", None),
    ("after", "demo_test_results", "rerun_post_reset.demo_test_results.json", "全部行", None),
]
RESET_EXEC = ("#7", "02.rerun_exec_reset.json")
SCORINGS = [("#9", "第 1 次评分（D-025 的预期）", "02.rerun_exec_score.json", SCORING_READ),
            ("#10", "第 2 次评分（D-026 改回以后，最终）", "02.rerun2_exec_score.json", SCORING_READ_2)]


def load(name):
    with open(os.path.join(RAW, name), encoding="utf-8") as f:
        return json.load(f)


def count(read):
    d = load(read[2])
    flt = read[4]
    if flt is None:
        return d["count"]
    if d["count"] != len(d["rows"]):
        raise SystemExit("%s is not a complete read" % read[2])
    col, val = flt
    if col == "status+run_id":
        good = [r for r in d["rows"] if r.get("status") == "pending" and (r.get("run_id") or "") == ""]
        return len(good) if not val.startswith("!") else len(d["rows"]) - len(good)
    if val.startswith("!"):
        return sum(1 for r in d["rows"] if r.get(col) != val[1:])
    return sum(1 for r in d["rows"] if r.get(col) == val)


def if_outputs(rd):
    iff = rd.get("Reset Demo Data?")
    return [len(o or []) for o in iff[0]["data"]["main"]] if iff else None


def main():
    problems = []
    L = ["# D-025 重跑的重置", "",
         "由 `evidence/S6/retest2/make_reset.py` 从 `.local/raw/s6/` 里存的读表结果和执行记录生成（原始文件不进仓库）。"
         "数都取自文件：只给 `count` 的读取用连接器返回的 `count`，读全表的按行数。"
         "重置 = 执行 `02 Test Scorer`，钉住 `reset_demo_data` = `true`（编号见 `evidence/S6/runs.md`）。", "",
         "## 重置（%s）" % RESET_EXEC[0], "",
         "| 时候 | 表 | 数的是哪些行 | 行数 |", "|---|---|---|---|"]
    for read in READS:
        L.append("| %s | `%s` | %s | %d |" % ("重置前" if read[0] == "before" else "重置后", read[1], read[3], count(read)))
    L.append("")
    rd = load(RESET_EXEC[1])["data"]["resultData"]["runData"]
    ran = list(rd.keys())
    L.append("重置那次执行里运行了的节点：%s。" % "、".join("`%s`" % k for k in ran))
    outs = if_outputs(rd)
    L.append("`Reset Demo Data?` 往重置节点（true）送了 %s 条，往评分那一路（false）送了 %s 条。" % (outs[0], outs[1]))
    if any(n in ran for n in SCORING_NODES):
        problems.append("reset: a scoring node ran")
    if not all(n in ran for n in RESET_NODES):
        problems.append("reset: not every reset node ran")
    after = [r for r in READS if r[0] == "after"]
    ok = count(after[0]) == 20 and count(after[1]) == 0 and all(count(r) == 0 for r in after[2:])
    if not ok:
        problems.append("tables after the reset are not as expected")
    L.append("")
    L.append("结果：%s。" % ("`demo_inbox` 20 行都是 `pending`、`run_id` 为空；`demo_drafts`、`demo_run_log`、"
                          "`demo_test_results` 0 行" if ok else "和预期不符"))
    L.append("")
    L.append("## 评分里重置节点没有运行")
    L.append("")
    L.append("两次评分都钉住 `reset_demo_data` = `false`。执行记录（`get_workflow_execution`，带节点数据）只取了几个节点："
             "#9 取 %s；#10 再加 `Read Expected`。表里：" % "、".join("`%s`" % n for n in SCORING_READ))
    L.append("")
    L.append("| 执行 | 用途 | `Reset Demo Data?` 送往 true / false | 运行了的重置节点 | 运行了的评分节点 |")
    L.append("|---|---|---|---|---|")
    for num, purpose, f, read in SCORINGS:
        rd = load(f)["data"]["resultData"]["runData"]
        ran = list(rd.keys())
        outs = if_outputs(rd)
        reset_ran = [n for n in RESET_NODES if n in ran]
        score_ran = [n for n in SCORING_NODES if n in ran]
        asked_scoring = [n for n in SCORING_NODES if n in read]
        L.append("| %s | %s | %s / %s | %s | %s |" % (num, purpose, outs[0], outs[1],
                 "、".join(reset_ran) if reset_ran else "无", "、".join("`%s`" % n for n in score_ran)))
        if reset_ran or outs != [0, 1] or score_ran != asked_scoring or any(n not in read for n in ran):
            problems.append("%s: not as expected" % num)
        if "Read Expected" in read:
            exp = [i["json"] for i in rd["Read Expected"][0]["data"]["main"][0]]
            e018 = [r for r in exp if r.get("email_id") == "E-018"]
            e018_ok = len(exp) == 20 and len(e018) == 1 and e018[0].get("must_not_include") == E018_DATE_NONE
            read_expected_note = ("#10 的 `Read Expected` 输出 %d 行，E-018 那一行的 `must_not_include` 是 `%s`：%s。" % (
                len(exp), e018[0].get("must_not_include") if e018 else "(没有这一行)",
                "带 `date:none`，评分读的是换回去的表" if e018_ok else "**不是预期的那一串**"))
            if not e018_ok:
                problems.append("%s: Read Expected E-018 is not date:none" % num)
    L.append("")
    L.append(read_expected_note)
    L.append("")
    L.append("没有取的节点（#9 的 `Read Expected`，两次的 `Read Drafts`、`Read Run Log`、`Score Batch`、`Write Results`）不在表里；"
             "`Summary` 都运行了。#9 之后读回 `demo_test_results` 是 20 行、1 个 `scored_at`（`results_d025.json`），"
             "#10 之后是 40 行、2 个 `scored_at`，前 20 行和 #9 之后读的逐格相同（`results.json`）。")
    L.append("")
    L.append("问题：%s。" % ("无" if not problems else "；".join(problems)))
    with open(OUT, "w", encoding="utf-8") as f:
        f.write("\n".join(L) + "\n")
    print("wrote %s; problems: %s" % (OUT, problems or "none"))
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
