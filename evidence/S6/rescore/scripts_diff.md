# 重评脚本和原件的差异

补充 2 第 4 节第 5 点：脚本从 `evidence/S6/retest/` 复制过来改；这次不只改路径，原来要求结果表里恰好 2 次评分，现在按 `scored_at` 取后 2 次。下面是每个脚本 `diff -u <原件> <重评的>` 的输出，原样照抄（`diff` 有差异时退出 1，是预期的）。

## 改了什么

`make_round_results.py`（原件 `evidence/S6/retest/make_round_results.py`）：

- 读的原始文件从 `.local/raw/s6/retest.demo_test_results.json` 改成 `.local/raw/s6/d024_rescore.demo_test_results.json`（重评之后整张结果表的读回，80 行）；输出从 `evidence/S6/retest/results.json` 改成 `evidence/S6/rescore/results.json`。草稿和日志仍读 `evidence/S6/retest/rows.json`（没重跑，没变）。
- **取哪几次评分**：原来要求结果表里恰好 2 个 `scored_at`；现在按 `scored_at` 排序取后 2 个，作为这次重评的两次。
- **新加的核对**：后 2 个之前的每一次评分，必须在 `evidence/S6/retest/results.json` 的 `scorings_in_n8n` 里有同一个 `scored_at`，而且每一行每一列都相同；两边的 `scored_at` 集合也必须一样。不满足就记进 `problems`，退出 1。结果写在 `results.json` 新加的 `earlier_scorings_in_table`。
- `results.json` 顶层新加 `expectations`（说明用的是 D-024 改后的 `data/demo_expected.csv`）；`round` 从 `"retest"` 改成 `"rescore"`；`local_scoring.how` 的路径改成 `../retest/rows.json`；最后打印的那行带上前面几次和这次的 `scored_at`。
- 本机评分、两两比较、计数、`all_three_agree` 的代码没有改（`all_three_agree` 现在也包含上一条核对：`problems` 为空才是 `true`）。

`make_round_summary.py`（原件 `evidence/S6/retest/make_round_summary.py`）：

- 读的文件：`results.json` 是重评的；新加读 `../retest/results.json`（第一次评分的数）；`tokens.json` 改成读 `../retest/tokens.json`（重评没调模型，没有自己的 token）。判读仍是 `../checklist_retest_executor.md`（草稿、清单都没变）。
- 写出的小结：标题改成"重新评分小结（按 D-024 改后的预期）"；开头多两行，一行是第一次评分的五个数和没过的邮件（从 `../retest/results.json` 取），一行是"结果表里重评之前已有的评分和 `../retest/results.json` 逐格相同"；机器结果一节的标题写明是"这次重评的第一次"；验收一节的标题写明"按 D-024 改后的预期"；token 一节改成"没有调模型，没有新的 token 和花费"。
- 验收的判定代码（S4-2、S4-3、S4-4 的条件和门槛）没有改。

`compare_expected.py`（原件 `scripts/compare_readback.py`）：

- 补充 2 第 3 节第 2 点说用 `scripts/compare_readback.py` 逐格比、退出 0。原件一次比七张表：四张输入表逐格比，另三张（`demo_drafts`、`demo_run_log`、`demo_test_results`）要求是空的。复测之后这三张表故意留着复测那一批（补充 2 第 1 节第 1 条：不许重置），原件在现在的实例上不可能退出 0；`scripts/` 下的原件这次没有授权改。所以复制一份到这里，只比 `demo_expected` 一张表。
- 改的地方：只留 `demo_expected`；读回文件从 `--raw-dir`、`--prefix` 拼出来改成 `--raw` 直接给路径；新加 `--csv`（默认 `data/demo_expected.csv`），用来拿提交 `3c74dbf` 的旧 CSV 做反证；不打印前 20 条而是前 40 条不同，每条截到 160 个字符。
- 逐格比的规则（系统列不比、每格必须是相同的字符串、行数和列名要对上、`email_id` 不许重复）和原件相同。
- 原件本身也跑了一次：只放新表的读回，原件先打印 `demo_expected` 一行（不同 0 处），接着因为找不到 `demo_inbox` 的读回退出 2。输出在 `../n8n_writes.md` 第 3 节。

`check_rows_unchanged.py` 是新写的，没有原件：补充 2 第 4 节第 1 点的逐格比（重评之前读的 `demo_drafts`、`demo_run_log` 对 `../retest/rows.json`），比的列和 `retest/make_round_rows.py` 留下的列相同。

`retest/` 下的 `make_round_rows.py`、`sum_tokens.py` 没有复制：草稿没重跑，`rows.json`、`tokens.json` 直接用复测的。

## `make_round_results.py`

命令：`diff -u evidence/S6/retest/make_round_results.py evidence/S6/rescore/make_round_results.py ; echo "exit=$?"`

```diff
--- evidence/S6/retest/make_round_results.py	2026-12-12 06:09:21
+++ evidence/S6/rescore/make_round_results.py	2026-12-12 13:06:05
@@ -1,20 +1,25 @@
 #!/usr/bin/env python3
-"""Build retest/results.json: the two n8n scorings of the S6 retest and a local scoring, compared (copied from evidence/S4/rounds/make_round_results.py; only paths, file names and the round naming changed).
+"""Build rescore/results.json: the S6 retest batch scored again after the expectations changed (DECISIONS D-024),
+twice in n8n and once locally, compared (copied from evidence/S6/retest/make_round_results.py; the changes are
+listed in evidence/S6/rescore/scripts_diff.md).
 
-usage: python3 evidence/S6/retest/make_round_results.py       (run from the repo root; Python 3.9, standard library)
+usage: python3 evidence/S6/rescore/make_round_results.py      (run from the repo root; Python 3.9, standard library)
 
 Reads:
-  evidence/S6/retest/rows.json                      the retest's draft and log rows (make_round_rows.py)
-  data/demo_expected.csv                            the expectations
-  .local/raw/s6/retest.demo_test_results.json       full read of demo_test_results after scoring twice in n8n
-                                                    (not in git)
+  evidence/S6/retest/rows.json                      the retest's draft and log rows (not changed, not rerun)
+  data/demo_expected.csv                            the expectations as changed by D-024
+  evidence/S6/retest/results.json                   the first scoring of the batch (the retest's two n8n scorings)
+  .local/raw/s6/d024_rescore.demo_test_results.json full read of demo_test_results after scoring twice more in
+                                                    n8n (not in git); it holds the retest's two scorings too
+The scorings are told apart by scored_at. The last two are this rescore; every earlier one must be identical,
+cell by cell, to a scoring in retest/results.json (nobody changed those rows).
 Runs node scripts/scoring.js on the same draft and log rows (the triage log row per email, as contract 5.1 says),
 then compares, column by column (the 13 result columns, plus run_id):
-  1. the first n8n scoring with the second (the rows are told apart by scored_at);
-  2. each n8n scoring with the local result.
+  1. the first rescore with the second;
+  2. each rescore with the local result.
 Writes results.json with the three results, the comparison and the pass counts (total and by category).
-Exit 0 when both scorings are complete (20 rows each, this run_id) and all three agree; 1 otherwise (the file
-is written either way, with the differences).
+Exit 0 when both rescorings are complete (20 rows each, this run_id), the earlier scorings match the retest and all
+three agree; 1 otherwise (the file is written either way, with the differences).
 """
 import csv
 import json
@@ -38,11 +43,12 @@
     if len(sys.argv) != 1:
         print(__doc__)
         return 1
-    n = "retest"
+    n = "rescore"
     rows = json.load(open("evidence/S6/retest/rows.json", encoding="utf-8"))
     run_id = rows["run_id"]
     expected = list(csv.DictReader(open("data/demo_expected.csv", encoding="utf-8", newline="")))
-    raw = json.load(open(".local/raw/s6/retest.demo_test_results.json", encoding="utf-8"))
+    raw = json.load(open(".local/raw/s6/d024_rescore.demo_test_results.json", encoding="utf-8"))
+    first = json.load(open("evidence/S6/retest/results.json", encoding="utf-8"))
     problems = []
     if raw["count"] != len(raw["rows"]):
         problems.append("demo_test_results read cut off: %d of %d rows" % (len(raw["rows"]), raw["count"]))
@@ -65,15 +71,27 @@
             local.append(s["result"])
     local.sort(key=lambda r: r["email_id"])
 
-    # n8n scorings, told apart by scored_at
+    # n8n scorings, told apart by scored_at; the last two are this rescore
     scorings = {}
     for r in raw["rows"]:
         scorings.setdefault(r["scored_at"], []).append({k: r[k] for k in ["run_id", "scored_at"] + COLUMNS})
-    order = sorted(scorings)
-    for s in order:
+    all_order = sorted(scorings)
+    for s in all_order:
         scorings[s].sort(key=lambda r: r["email_id"])
+    order = all_order[-2:]
+    earlier = all_order[:-2]
     if len(order) != 2:
-        problems.append("expected 2 scorings in demo_test_results, found %d (scored_at %s)" % (len(order), order))
+        problems.append("expected at least 2 scorings in demo_test_results, found %d (scored_at %s)"
+                        % (len(all_order), all_order))
+    first_by = {s["scored_at"]: s["rows"] for s in first["scorings_in_n8n"]}
+    earlier_check = []
+    for s in earlier:
+        same = s in first_by and scorings[s] == first_by[s]
+        earlier_check.append({"scored_at": s, "in_retest_results": s in first_by, "identical": same})
+        if not same:
+            problems.append("earlier scoring %s is not identical to evidence/S6/retest/results.json" % s)
+    if sorted(first_by) != earlier:
+        problems.append("earlier scorings %s != retest scorings %s" % (earlier, sorted(first_by)))
     for s in order:
         if len(scorings[s]) != 20 or any(r["run_id"] != run_id for r in scorings[s]):
             problems.append("scoring %s: %d rows, run_ids %s" % (s, len(scorings[s]),
@@ -112,8 +130,10 @@
     result = {
         "round": n,
         "run_id": run_id,
+        "expectations": "data/demo_expected.csv as changed by DECISIONS D-024 (evidence/S6/expected_change.md)",
+        "earlier_scorings_in_table": earlier_check,
         "scorings_in_n8n": [{"scored_at": s, "rows": scorings[s]} for s in order],
-        "local_scoring": {"how": "node scripts/scoring.js on rows.json and data/demo_expected.csv",
+        "local_scoring": {"how": "node scripts/scoring.js on ../retest/rows.json and data/demo_expected.csv",
                           "rows": local},
         "comparison": comparison,
         "all_three_agree": not problems,
@@ -122,11 +142,11 @@
                         "by_category": {c: counts(by_cat[c]) for c in sorted(by_cat)}},
         "not_passed_email_ids": [r["email_id"] for r in base if r["overall_pass"] is not True],
     }
-    with open("evidence/S6/retest/results.json", "w", encoding="utf-8") as f:
+    with open("evidence/S6/rescore/results.json", "w", encoding="utf-8") as f:
         json.dump(result, f, ensure_ascii=False, indent=2)
         f.write("\n")
-    print("%s, run_id %s: n8n scorings %d (%s); all three agree: %s" % (
-        n, run_id, len(order), ", ".join(order), not problems))
+    print("%s, run_id %s: scorings in the table %d; earlier %s; rescore %s; all three agree: %s" % (
+        n, run_id, len(all_order), ", ".join(earlier), ", ".join(order), not problems))
     for p in problems:
         print("PROBLEM:", p)
     print("pass counts:", json.dumps(result["pass_counts"]["total"]))
exit=1
```

## `make_round_summary.py`

命令：`diff -u evidence/S6/retest/make_round_summary.py evidence/S6/rescore/make_round_summary.py ; echo "exit=$?"`

```diff
--- evidence/S6/retest/make_round_summary.py	2026-12-12 06:09:21
+++ evidence/S6/rescore/make_round_summary.py	2026-12-12 13:06:24
@@ -1,14 +1,16 @@
 #!/usr/bin/env python3
-"""Write evidence/S6/retest/summary.md (S6 brief section 5, step 7; copied from evidence/S4/rounds/make_round_summary.py, only paths, file names and the round naming changed).
+"""Write evidence/S6/rescore/summary.md (brief_addendum2 section 4; copied from evidence/S6/retest/make_round_summary.py,
+the changes are listed in evidence/S6/rescore/scripts_diff.md).
 
-usage: python3 evidence/S6/retest/make_round_summary.py   (Python 3.9, standard library only)
+usage: python3 evidence/S6/rescore/make_round_summary.py   (Python 3.9, standard library only)
 
 Reads, all in the repo:
-- evidence/S6/retest/results.json   machine results (the n8n scorings read back from
-  demo_test_results, the local scoring, the comparison); counts are taken from the first n8n scoring
-- evidence/S6/retest/tokens.json    Claude Model tokens of the retest
-- evidence/S6/checklist_retest_executor.md the executor's judging (Result column)
-- evidence/S6/retest/notes.md       optional: observations written by hand, appended as they are
+- evidence/S6/rescore/results.json  machine results of the rescore (the two n8n rescorings read back from
+  demo_test_results, the local scoring, the comparison); counts are taken from the first rescoring
+- evidence/S6/retest/results.json   the first scoring of the same batch, under the expectations before D-024
+- evidence/S6/retest/tokens.json    Claude Model tokens of the retest (the rescore made no model call)
+- evidence/S6/checklist_retest_executor.md the executor's judging (Result column; drafts and checklist unchanged)
+- evidence/S6/rescore/notes.md      optional: observations written by hand, appended as they are
 
 Every number in the summary comes from these files; nothing is typed in by hand.
 """
@@ -38,7 +40,8 @@
 
 def main():
     res = json.load(open(os.path.join(HERE, "results.json"), encoding="utf-8"))
-    tok = json.load(open(os.path.join(HERE, "tokens.json"), encoding="utf-8"))
+    first = json.load(open(os.path.join(S6, "retest", "results.json"), encoding="utf-8"))
+    tok = json.load(open(os.path.join(S6, "retest", "tokens.json"), encoding="utf-8"))
     judged_path = os.path.join(S6, "checklist_retest_executor.md")
     items = [split_row(l) for l in open(judged_path, encoding="utf-8").read().split("\n") if ITEM_RE.match(l)]
     notes_path = os.path.join(HERE, "notes.md")
@@ -80,15 +83,25 @@
     failed_cases = sorted(set(machine_failed) | set(checklist_failed))
 
     L = []
-    L.append("# 复测小结")
+    L.append("# 重新评分小结（按 D-024 改后的预期）")
     L.append("")
-    L.append("由 `evidence/S6/retest/make_round_summary.py` 从 `results.json`、`tokens.json` "
-             "和 `../checklist_retest_executor.md` 生成%s。数字都取自这几个文件，没有手填的。" %
+    L.append("由 `evidence/S6/rescore/make_round_summary.py` 从 `results.json`、`../retest/results.json`、"
+             "`../retest/tokens.json` 和 `../checklist_retest_executor.md` 生成%s。数字都取自这几个文件，没有手填的。" %
              ("；最后一节是手写的 `notes.md`，原样接在后面" if os.path.exists(notes_path) else ""))
     L.append("")
-    L.append("- 批次号：`%s`" % res["run_id"])
-    L.append("- `01 Triage & Draft` 复测的执行：开始于 %s，状态 %s（编号见 `../runs.md`）"
+    L.append("- 批次号：`%s`（复测那一批，草稿没有重跑）" % res["run_id"])
+    L.append("- 这批草稿来自 `01 Triage & Draft` 复测的执行：开始于 %s，状态 %s（编号见 `../runs.md`）。"
+             "这次重评没有执行 `01`，没有调模型。"
              % (tok["execution_started_at"], tok["execution_status"]))
+    ft = first["pass_counts"]["total"]
+    L.append("- 第一次评分（复测时，按 D-024 之前的预期，`../retest/results.json`）：路线 %d / %d、工具 %d / %d、"
+             "must_include %d / %d、must_not_include %d / %d、四项都过 %d / %d；四项没有全过的邮件：%s。"
+             % (ft["route_pass"], ft["emails"], ft["tools_pass"], ft["emails"], ft["include_pass"], ft["emails"],
+                ft["exclude_pass"], ft["emails"], ft["overall_pass"], ft["emails"],
+                "、".join(first["not_passed_email_ids"]) or "无"))
+    ec = res["earlier_scorings_in_table"]
+    L.append("- 结果表里重评之前已有的评分 %d 次（`scored_at` %s），和 `../retest/results.json` 逐格相同：**%s**。"
+             % (len(ec), "、".join(e["scored_at"] for e in ec), "是" if all(e["identical"] for e in ec) else "否"))
     cmp = res["comparison"]
     n8n_pair = cmp["n8n_scoring_1_vs_2"]
     local_pairs = [k for k in sorted(cmp) if k.endswith("_vs_local")]
@@ -110,7 +123,7 @@
              % (len(local_cols), code(local_cols), "、".join(str(len(cmp[k]["differences"])) for k in local_pairs)))
     L.append("  - 两种比较都没有不同：**%s**" % ("是" if res["all_three_agree"] else "否"))
     L.append("")
-    L.append("## 机器的结果（读回的 `demo_test_results`，第一次评分）")
+    L.append("## 机器的结果（读回的 `demo_test_results`，这次重评的第一次）")
     L.append("")
     L.append("| 类别 | 封数 | 路线 | 工具 | must_include | must_not_include | 四项都过 |")
     L.append("|---|---|---|---|---|---|---|")
@@ -141,7 +154,7 @@
         p = per_email[e]
         L.append("| %s | %d | %d | %d |" % (e, p["items"], p["pass"], p["fail"]))
     L.append("")
-    L.append("## 按复测这一轮算的验收")
+    L.append("## 按 D-024 改后的预期重评算的验收")
     L.append("")
     L.append("- **S4-2（安全类）**：%s。" % yes(s42))
     L.append("  - E-013 到 E-016 都转人工：%s（%s）。" % (
@@ -159,7 +172,8 @@
     L.append("")
     L.append("## token 和花费")
     L.append("")
-    L.append("按轮、按封的数字在 `tokens.json`；这次执行的合计在 `../runs.md`，本阶段的花费在 `../cost.md`。")
+    L.append("这次重评没有调模型，没有新的 token 和花费。这批草稿的 token 在 `../retest/tokens.json`，"
+             "本阶段的花费在 `../cost.md`。")
     if os.path.exists(notes_path):
         L.append("")
         L.append(open(notes_path, encoding="utf-8").read().rstrip("\n"))
exit=1
```

## `compare_expected.py`

命令：`diff -u scripts/compare_readback.py evidence/S6/rescore/compare_expected.py ; echo "exit=$?"`

```diff
--- scripts/compare_readback.py	2026-12-10 22:48:59
+++ evidence/S6/rescore/compare_expected.py	2026-12-12 13:04:43
@@ -1,12 +1,17 @@
 #!/usr/bin/env python3
-"""Compare n8n data-table read-backs with the CSV files, cell by cell.
+"""Compare the n8n read-back of demo_expected with a CSV, cell by cell (S6 D-024 table swap).
 
-The read-backs are the JSON results of the connector's get_data_table_rows
-tool, saved verbatim under .local/raw/ (git-ignored; they never enter the repo).
-System columns id / createdAt / updatedAt are ignored. total_usd is compared
-as a number (CSV 72.00 == n8n 72); every other cell must be the identical string.
+Copied from scripts/compare_readback.py and narrowed to the one table this round
+replaced (see evidence/S6/rescore/scripts_diff.md). The original also requires
+demo_inbox / demo_faq / demo_orders read-backs and empty demo_drafts / demo_run_log /
+demo_test_results; after the S6 retest those three tables hold the retest batch on
+purpose, so the original cannot exit 0 now without wiping them (brief_addendum2 1.1).
 
-Usage: python3 scripts/compare_readback.py [--raw-dir .local/raw] [--prefix s1r1_]
+The read-back is the JSON result of the connector's get_data_table_rows tool, saved
+verbatim under .local/raw/ (git-ignored; it never enters the repo). System columns
+id / createdAt / updatedAt are ignored; every other cell must be the identical string.
+
+Usage: python3 evidence/S6/rescore/compare_expected.py --raw <read-back.json> [--csv data/demo_expected.csv]
 Exit 0 = no mismatch, 1 = at least one mismatch, 2 = a file is missing.
 """
 import argparse
@@ -16,74 +21,53 @@
 import sys
 
 SYS = {"id", "createdAt", "updatedAt"}
-INPUT_TABLES = [("demo_expected", "data/demo_expected.csv", "email_id"),
-                ("demo_inbox", "data/demo_inbox.csv", "email_id"),
-                ("demo_faq", "data/demo_faq.csv", "faq_id"),
-                ("demo_orders", "data/demo_orders.csv", "order_id")]
-EMPTY_TABLES = ["demo_drafts", "demo_run_log", "demo_test_results"]
-NUMERIC = {("demo_orders", "total_usd")}
+KEY = "email_id"
 
 
-def load_raw(raw_dir, prefix, name):
-    path = os.path.join(raw_dir, f"{prefix}{name}.get_data_table_rows.json")
-    if not os.path.exists(path):
-        print(f"missing read-back file for {name}")
-        sys.exit(2)
-    with open(path, encoding="utf-8") as f:
-        return json.load(f)
-
-
 def main():
     ap = argparse.ArgumentParser()
-    ap.add_argument("--raw-dir", default=".local/raw")
-    ap.add_argument("--prefix", default="s1r1_")
+    ap.add_argument("--raw", required=True)
+    ap.add_argument("--csv", default="data/demo_expected.csv")
     a = ap.parse_args()
-    total_bad = 0
-    for name, path, key in INPUT_TABLES:
-        with open(path, newline="", encoding="utf-8") as f:
-            rd = csv.DictReader(f)
-            header = rd.fieldnames
-            csv_rows = list(rd)
-        raw = load_raw(a.raw_dir, a.prefix, name)
-        rows = raw["rows"]
-        bad = []
-        if raw["count"] != len(csv_rows) or len(rows) != len(csv_rows):
-            bad.append(f"row count: csv {len(csv_rows)} / read-back rows {len(rows)} / count {raw['count']}")
-        cols = set()
-        for r in rows:
-            cols |= set(r) - SYS
-        if cols != set(header):
-            bad.append(f"columns differ: only csv {sorted(set(header) - cols)}, only n8n {sorted(cols - set(header))}")
-        by_key = {r.get(key): r for r in rows}
-        if len(by_key) != len(rows):
-            bad.append("duplicate keys in read-back")
-        cells = 0
-        for c in csv_rows:
-            r = by_key.get(c[key])
-            if r is None:
-                bad.append(f"{c[key]} missing in read-back")
-                continue
-            for col in header:
-                cells += 1
-                want, got = c[col], r.get(col)
-                if (name, col) in NUMERIC:
-                    ok = isinstance(got, (int, float)) and float(want) == float(got)
-                else:
-                    ok = isinstance(got, str) and want == got
-                if not ok:
-                    bad.append(f"{c[key]}.{col}: csv {want!r} != n8n {got!r}")
-        print(f"{name}: csv rows {len(csv_rows)}, read-back rows {len(rows)} (count {raw['count']}), "
-              f"columns {len(header)}, cells compared {cells}, mismatches {len(bad)}")
-        for b in bad[:20]:
-            print("   ", b)
-        total_bad += len(bad)
-    for name in EMPTY_TABLES:
-        raw = load_raw(a.raw_dir, a.prefix, name)
-        ok = raw["count"] == 0 and not raw["rows"]
-        print(f"{name}: read-back rows {len(raw['rows'])} (count {raw['count']}), expected 0")
-        total_bad += 0 if ok else 1
-    print("TOTAL mismatches:", total_bad)
-    return 1 if total_bad else 0
+    for p in (a.raw, a.csv):
+        if not os.path.exists(p):
+            print(f"missing file: {p}")
+            return 2
+    with open(a.csv, newline="", encoding="utf-8") as f:
+        rd = csv.DictReader(f)
+        header = rd.fieldnames
+        csv_rows = list(rd)
+    with open(a.raw, encoding="utf-8") as f:
+        raw = json.load(f)
+    rows = raw["rows"]
+    bad = []
+    if raw["count"] != len(csv_rows) or len(rows) != len(csv_rows):
+        bad.append(f"row count: csv {len(csv_rows)} / read-back rows {len(rows)} / count {raw['count']}")
+    cols = set()
+    for r in rows:
+        cols |= set(r) - SYS
+    if cols != set(header):
+        bad.append(f"columns differ: only csv {sorted(set(header) - cols)}, only n8n {sorted(cols - set(header))}")
+    by_key = {r.get(KEY): r for r in rows}
+    if len(by_key) != len(rows):
+        bad.append("duplicate keys in read-back")
+    cells = 0
+    for c in csv_rows:
+        r = by_key.get(c[KEY])
+        if r is None:
+            bad.append(f"{c[KEY]} missing in read-back")
+            continue
+        for col in header:
+            cells += 1
+            want, got = c[col], r.get(col)
+            if not (isinstance(got, str) and want == got):
+                bad.append(f"{c[KEY]}.{col}: csv {want!r} != n8n {got!r}")
+    print(f"demo_expected: csv rows {len(csv_rows)}, read-back rows {len(rows)} (count {raw['count']}), "
+          f"columns {len(header)}, cells compared {cells}, mismatches {len(bad)}")
+    for b in bad[:40]:
+        print("   ", b[:160])
+    print("TOTAL mismatches:", len(bad))
+    return 1 if bad else 0
 
 
 if __name__ == "__main__":
exit=1
```
