#!/usr/bin/env python3
"""Write evidence/S6/retest2/before.md: what n8n looked like before the D-025 rerun touched anything
(brief_rerun.md section 3). New for this round.

usage: python3 evidence/S6/retest2/make_before.py   (run from the repo root; Python 3.9, standard library only)

Reads (raw connector results, kept on this machine in .local/raw/s6/, not in git):
  <NN>.rerun_before.get_workflow_details.json   the four workflows (compared with workflows/*.json through
                                                 evidence/S4/freeze_compare.py, which sanitizes first)
  rerun_before.demo_drafts.json, rerun_before.demo_run_log.json, rerun_before.demo_inbox.json,
  rerun_before.demo_test_results.json           full table reads
  d024_rescore.demo_test_results.json           the demo_test_results read at the end of the D-024 rescore
  <NN>.rerun_before.executions.json             execution lists from 2026-12-12T18:06:00Z, by workflow id
Compares the drafts and log rows cell by cell with evidence/S6/retest/rows.json (system columns id, createdAt,
updatedAt left out), the inbox rows with retest/rows.json and data/demo_inbox.csv, and demo_test_results with
the D-024 read. Exit 0 when nothing differs from the end of D-024, 1 otherwise (before.md is written either way).
"""
import csv
import json
import os
import subprocess
import sys

RAW = os.path.join(".local", "raw", "s6")
OUT = os.path.join("evidence", "S6", "retest2", "before.md")
WORKFLOWS = [("01", "01 Triage & Draft", "01_triage_and_draft.json"), ("02", "02 Test Scorer", "02_test_scorer.json"),
             ("03", "03 Draft Review", "03_draft_review.json"), ("99", "99 Spike", "99_spike.json")]
SYSTEM = {"id", "createdAt", "updatedAt"}


def load(name):
    with open(os.path.join(RAW, name), encoding="utf-8") as f:
        return json.load(f)


def complete(name):
    d = load(name)
    if d["count"] != len(d["rows"]):
        raise SystemExit("%s is not a complete read" % name)
    return [{k: v for k, v in r.items() if k not in SYSTEM} for r in d["rows"]]


def cell_diffs(now, then, key, cols):
    a = {r[key]: r for r in now}
    b = {r[key]: r for r in then}
    out = []
    for k in sorted(set(a) | set(b)):
        if k not in a or k not in b:
            out.append("%s: only in %s" % (k, "the read now" if k in a else "retest/rows.json"))
            continue
        for c in cols:
            if a[k].get(c) != b[k].get(c):
                out.append("%s.%s" % (k, c))
    return out


def main():
    problems = []
    L = ["# D-025 重跑：动手之前 n8n 的样子", "",
         "由 `evidence/S6/retest2/make_before.py` 从 `.local/raw/s6/` 里存的只读结果生成（原始文件不进仓库）。"
         "这些读取都在改名、建表、重置之前做的（brief_rerun.md 第 3 节）。", "",
         "## 四个工作流", "",
         "每个各取一份（`get_workflow_details`），用 `evidence/S4/freeze_compare.py` 脱敏后和 `workflows/` 下的导出逐字节比。", "",
         "| 工作流 | `active` | 发布状态 | 已归档 | 脱敏后和导出逐字节相同 | versionId 前 8 位 | updatedAt |",
         "|---|---|---|---|---|---|---|"]
    for num, name, export in WORKFLOWS:
        snap = os.path.join(RAW, "%s.rerun_before.get_workflow_details.json" % num)
        r = subprocess.run([sys.executable, os.path.join("evidence", "S4", "freeze_compare.py"),
                            os.path.join("workflows", export), snap], capture_output=True, text=True)
        same = r.returncode == 0
        w = load(os.path.basename(snap))["workflow"]
        L.append("| `%s` | %s | %s | %s | %s | %s | %s |" % (
            name, str(w["active"]).lower(), w["publicationStatus"]["status"], str(w["isArchived"]).lower(),
            "是" if same else "否", w["versionId"][:8], w["updatedAt"]))
        if not same or w["active"] or w["isArchived"]:
            problems.append("workflow %s differs from its export or is active/archived" % name)
    L.append("")
    L.append("`pinData` 都是空的（不空时 `freeze_compare.py` 判不同）。")

    retest = json.load(open(os.path.join("evidence", "S6", "retest", "rows.json"), encoding="utf-8"))
    drafts = complete("rerun_before.demo_drafts.json")
    log = complete("rerun_before.demo_run_log.json")
    inbox = complete("rerun_before.demo_inbox.json")
    tr = complete("rerun_before.demo_test_results.json")
    tr_d024 = complete("d024_rescore.demo_test_results.json")
    dcols = list(retest["demo_drafts_rows"][0].keys())
    lcols = list(retest["demo_run_log_rows"][0].keys())
    dd = cell_diffs(drafts, retest["demo_drafts_rows"], "email_id", dcols)
    ld = cell_diffs([r for r in log], retest["demo_run_log_rows"], "email_id", lcols)
    events = sorted(set(r.get("event") for r in log))
    ib = cell_diffs(inbox, retest["demo_inbox_rows"], "email_id", ["status", "run_id"])
    with open(os.path.join("data", "demo_inbox.csv"), encoding="utf-8", newline="") as f:
        csv_rows = list(csv.DictReader(f))
    content_cols = ["from_email", "from_name", "subject", "body", "received_at"]
    ic = cell_diffs(inbox, csv_rows, "email_id", content_cols)
    key = lambda r: json.dumps(r, sort_keys=True)
    tr_same = sorted(map(key, tr)) == sorted(map(key, tr_d024))
    scored = sorted(set(r.get("scored_at") for r in tr))
    L += ["", "## 演示表", "",
          "| 表 | 行数 | 和什么比 | 不同的格 |", "|---|---|---|---|",
          "| `demo_drafts` | %d | `evidence/S6/retest/rows.json`（%d 列，逐格） | %s |" % (
              len(drafts), len(dcols), "、".join(dd) if dd else "0"),
          "| `demo_run_log` | %d（`event` 只有 %s） | 同上（%d 列，逐格） | %s |" % (
              len(log), "、".join("`%s`" % e for e in events), len(lcols), "、".join(ld) if ld else "0"),
          "| `demo_inbox` | %d（`status` 都是 %s） | `retest/rows.json` 的 `status`、`run_id` | %s |" % (
              len(inbox), "、".join("`%s`" % s for s in sorted(set(r["status"] for r in inbox))),
              "、".join(ib) if ib else "0"),
          "| `demo_inbox` | 同上 | `data/demo_inbox.csv` 的 %s | %s |" % (
              "、".join("`%s`" % c for c in content_cols), "、".join(ic) if ic else "0"),
          "| `demo_test_results` | %d（`scored_at` 有 %d 个：%s） | D-024 重评分结束时读的全表 | %s |" % (
              len(tr), len(scored), "、".join(scored), "0（逐行相同）" if tr_same else "有不同")]
    if dd or ld or ib or ic or not tr_same or events != ["triage"]:
        problems.append("a demo table differs from the end of D-024")

    L += ["", "## 执行列表", "",
          "按工作流 ID 查，从 2026-12-12T18:06:00Z 起（D-024 最后一次执行之后）。", "",
          "| 工作流 | 执行数 |", "|---|---|"]
    for num, name, _ in WORKFLOWS:
        e = load("%s.rerun_before.executions.json" % num)
        L.append("| `%s` | %d |" % (name, e["count"]))
        if e["count"]:
            problems.append("%s has executions after D-024" % name)

    L += ["", "## 结论", "",
          ("和上次交付（D-024 重评分结束）相比没有不同：工作流和导出逐字节相同、都没启用；三张表和上一批的抄本逐格相同，"
           "`demo_run_log` 没有 `review` 行，草稿没有被批准或驳回；四个工作流都没有新的执行。"
           "用户没有在界面里做过改动，所以重置前不用另存什么（原文照样存在 `.local/raw/s6/rerun_before.*`）。")
          if not problems else "有不同：%s。" % "；".join(problems)]
    with open(OUT, "w", encoding="utf-8") as f:
        f.write("\n".join(L) + "\n")
    print("wrote %s; problems: %s" % (OUT, problems or "none"))
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
