#!/usr/bin/env python3
"""Write evidence/S4/reset.md from the table reads saved around each reset and from the saved scoring executions.

usage: python3 evidence/S4/make_reset.py   (Python 3.9, standard library only)

The raw files are in .local/raw/s4/ (git-ignored; they hold instance data). Each is the
untouched result of one connector call: get_data_table_rows (its `count` is the number of
rows matching the call's filter, whatever the limit) or get_workflow_execution.
The list of resets and scoring executions below is the only thing typed by hand: which
file is which read. Every count is taken from the files.
"""
import json
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
RAW = os.path.join(ROOT, ".local", "raw", "s4")
OUT = os.path.join(ROOT, "evidence", "S4", "reset.md")
RESET_NODES = ["Reset Inbox", "Delete All Drafts", "Delete All Run Log Rows", "Delete All Test Results"]

# One entry per reset: the execution number in runs.md, the reset execution's raw file,
# and the reads before and after. Each read: (label, raw file, filter in words).
RESETS = [
    {
        "n": 1, "run": "#6", "exec": "02.exec6.reset1.json",
        "before": [
            ("demo_inbox", "pre_reset1.demo_inbox.pending.json", "`status` = `pending`"),
            ("demo_inbox", "pre_reset1.demo_inbox.not_pending.json", "`status` ≠ `pending`"),
            ("demo_drafts", "pre_reset1.demo_drafts.json", "all rows (saved in full before the reset)"),
            ("demo_run_log", "pre_reset1.demo_run_log.json", "all rows (saved in full before the reset)"),
            ("demo_test_results", "pre_reset1.demo_test_results.count.json",
             "all rows (count only; they were the rows of the trial scorings #1, #2, #3, #5, "
             "whose content is in those executions' saved records)"),
        ],
        "after": [
            ("demo_inbox", "post_reset1.demo_inbox.good.json", "`status` = `pending` and `run_id` = empty"),
            ("demo_inbox", "post_reset1.demo_inbox.bad.json",
             "`status` ≠ `pending` or `run_id` ≠ empty (≠ also matches null)"),
            ("demo_drafts", "post_reset1.demo_drafts.json", "all rows"),
            ("demo_run_log", "post_reset1.demo_run_log.json", "all rows"),
            ("demo_test_results", "post_reset1.demo_test_results.json", "all rows"),
        ],
    },
    {
        "n": 2, "run": "#10", "exec": "02.exec10.reset2.json",
        "before": [
            ("demo_inbox", "pre_reset2.demo_inbox.pending.json", "`status` = `pending`"),
            ("demo_inbox", "pre_reset2.demo_inbox.not_pending.json", "`status` ≠ `pending`"),
            ("demo_drafts", "pre_reset2.demo_drafts.count.json",
             "all rows (count only; round 1's rows were saved in full before, `rounds/round1_rows.json`)"),
            ("demo_run_log", "pre_reset2.demo_run_log.count.json", "all rows (count only; same)"),
            ("demo_test_results", "pre_reset2.demo_test_results.count.json",
             "all rows (count only; saved in full before, `rounds/round1_results.json`)"),
        ],
        "after": [
            ("demo_inbox", "post_reset2.demo_inbox.good.json", "`status` = `pending` and `run_id` = empty"),
            ("demo_inbox", "post_reset2.demo_inbox.bad.json",
             "`status` ≠ `pending` or `run_id` ≠ empty (≠ also matches null)"),
            ("demo_drafts", "post_reset2.demo_drafts.json", "all rows"),
            ("demo_run_log", "post_reset2.demo_run_log.json", "all rows"),
            ("demo_test_results", "post_reset2.demo_test_results.json", "all rows"),
        ],
    },
    {
        "n": 3, "run": "#12", "exec": "02.exec12.reset3.json",
        "before": [
            ("demo_inbox", "tune1.demo_inbox.json", "`status` = `pending` (full read after rerun 1)",
             ("status", "pending")),
            ("demo_inbox", "tune1.demo_inbox.json", "`status` ≠ `pending` (same read)", ("status", "!pending")),
            ("demo_drafts", "tune1.demo_drafts.json", "all rows (full read after rerun 1, `tuning/tune1_rows.json`)"),
            ("demo_run_log", "tune1.demo_run_log.json", "all rows (same)"),
            ("demo_test_results", "pre_reset3.demo_test_results.count.json",
             "all rows (read in the same batch of calls as the reset; nothing had scored since reset 2)"),
        ],
        "after": [
            ("demo_inbox", "post_reset3.demo_inbox.good.json", "`status` = `pending` and `run_id` = empty"),
            ("demo_inbox", "post_reset3.demo_inbox.bad.json",
             "`status` ≠ `pending` or `run_id` ≠ empty (≠ also matches null)"),
            ("demo_drafts", "post_reset3.demo_drafts.json", "all rows"),
            ("demo_run_log", "post_reset3.demo_run_log.json", "all rows"),
            ("demo_test_results", "post_reset3.demo_test_results.json", "all rows"),
        ],
    },
    {
        "n": 4, "run": "#14", "exec": "02.exec14.reset4.json",
        "before": [
            ("demo_inbox", "tune2.demo_inbox.json", "`status` = `pending` (full read after rerun 2)",
             ("status", "pending")),
            ("demo_inbox", "tune2.demo_inbox.json", "`status` ≠ `pending` (same read)", ("status", "!pending")),
            ("demo_drafts", "tune2.demo_drafts.json", "all rows (full read after rerun 2, `tuning/tune2_rows.json`)"),
            ("demo_run_log", "tune2.demo_run_log.json", "all rows (same)"),
            ("demo_test_results", "pre_reset4.demo_test_results.count.json",
             "all rows (read before the reset, in its own turn)"),
        ],
        "after": [
            ("demo_inbox", "post_reset4.demo_inbox.good.json", "`status` = `pending` and `run_id` = empty"),
            ("demo_inbox", "post_reset4.demo_inbox.bad.json",
             "`status` ≠ `pending` or `run_id` ≠ empty (≠ also matches null)"),
            ("demo_drafts", "post_reset4.demo_drafts.json", "all rows"),
            ("demo_run_log", "post_reset4.demo_run_log.json", "all rows"),
            ("demo_test_results", "post_reset4.demo_test_results.json", "all rows"),
        ],
    },
    {
        "n": 5, "run": "#18", "exec": "02.exec18.reset5.json",
        "before": [
            ("demo_inbox", "pre_reset5.demo_inbox.pending.json", "`status` = `pending`"),
            ("demo_inbox", "pre_reset5.demo_inbox.not_pending.json", "`status` ≠ `pending`"),
            ("demo_drafts", "pre_reset5.demo_drafts.count.json",
             "all rows (count only; round 2's rows were saved in full before, `rounds/round2_rows.json`)"),
            ("demo_run_log", "pre_reset5.demo_run_log.count.json", "all rows (count only; same)"),
            ("demo_test_results", "pre_reset5.demo_test_results.count.json",
             "all rows (count only; saved in full before, `rounds/round2_results.json`)"),
        ],
        "after": [
            ("demo_inbox", "post_reset5.demo_inbox.good.json", "`status` = `pending` and `run_id` = empty"),
            ("demo_inbox", "post_reset5.demo_inbox.bad.json",
             "`status` ≠ `pending` or `run_id` ≠ empty (≠ also matches null)"),
            ("demo_drafts", "post_reset5.demo_drafts.json", "all rows"),
            ("demo_run_log", "post_reset5.demo_run_log.json", "all rows"),
            ("demo_test_results", "post_reset5.demo_test_results.json", "all rows"),
        ],
    },
]

# Scoring executions of 02 Test Scorer after the reset entry was built (W8).
# Each: (run number, purpose, raw file with the If node, raw file from a fetch that asked for
# the four reset nodes by name, or the same file when the fetch asked for all nodes).
SCORINGS = [
    ("#4", "export defaults, no run id", "02.exec4.default_state.json", "02.exec4.default_state.json"),
    ("#5", "trial scoring, S3 run D", "02.exec5.summary.json", "02.exec5.score_D.nodes.json"),
    ("#8", "round 1, first scoring", "02.exec8.round1_score1.json", "02.exec8.round1_score1.json"),
    ("#9", "round 1, second scoring", "02.exec9.round1_score2.json", "02.exec9.round1_score2.json"),
    ("#16", "round 2, first scoring", "02.exec16.round2_score1.json", "02.exec16.round2_score1.json"),
    ("#17", "round 2, second scoring", "02.exec17.round2_score2.json", "02.exec17.round2_score2.json"),
    ("#20", "round 3, first scoring", "02.exec20.round3_score1.json", "02.exec20.round3_score1.json"),
    ("#21", "round 3, second scoring", "02.exec21.round3_score2.json", "02.exec21.round3_score2.json"),
]


def load(name):
    with open(os.path.join(RAW, name), encoding="utf-8") as f:
        return json.load(f)


def count(read):
    """The connector's count for the read, or, with a (column, value) filter as 4th element, the number of
    rows of a complete read whose column equals the value ("!value": does not equal it)."""
    d = load(read[1])
    if len(read) < 4:
        return d["count"]
    if d["count"] != len(d["rows"]):
        raise SystemExit("%s is not a complete read" % read[1])
    col, val = read[3]
    if val.startswith("!"):
        return sum(1 for row in d["rows"] if row.get(col) != val[1:])
    return sum(1 for row in d["rows"] if row.get(col) == val)


def run_data(name):
    return load(name)["data"]["resultData"]["runData"]


def main():
    problems = []
    L = ["# S4 resets", "",
         "Generated by `evidence/S4/make_reset.py` from the table reads and execution records saved in "
         "`.local/raw/s4/` (not in the repo). Each count is the `count` the connector returned for that read. "
         "Reset = executing `02 Test Scorer` with `reset_demo_data` = `true` (numbered in `runs.md`).", ""]
    for r in RESETS:
        L.append("## Reset %d (%s)" % (r["n"], r["run"]))
        L.append("")
        L.append("| When | Table | Rows counted | Count |")
        L.append("|---|---|---|---|")
        for when in ("before", "after"):
            for read in r[when]:
                L.append("| %s | `%s` | %s | %d |" % (when, read[0], read[2], count(read)))
        L.append("")
        rd = run_data(r["exec"])
        ran = list(rd.keys())
        L.append("Nodes that ran in the reset execution: %s." % ", ".join("`%s`" % k for k in ran))
        iff = rd.get("Reset Demo Data?")
        outs = [len(o or []) for o in iff[0]["data"]["main"]] if iff else None
        L.append("`Reset Demo Data?` sent %s item(s) to the reset nodes (true) and %s to the scoring path (false)."
                 % (outs[0], outs[1]) if outs else "`Reset Demo Data?` not in the record.")
        if "Check Run Id" in ran or "Score Batch" in ran:
            problems.append("reset %d: a scoring node ran" % r["n"])
        if not all(n in ran for n in RESET_NODES):
            problems.append("reset %d: not every reset node ran" % r["n"])
        ok = (count(r["after"][0]) == 20 and count(r["after"][1]) == 0
              and all(count(read) == 0 for read in r["after"][2:]))
        L.append("")
        L.append("Result: %s." % ("`demo_inbox` 20 rows `pending` with an empty `run_id`; `demo_drafts`, "
                                 "`demo_run_log`, `demo_test_results` 0 rows" if ok else "NOT as expected"))
        if not ok:
            problems.append("reset %d: tables after the reset are not as expected" % r["n"])
        L.append("")
    L.append("## The reset nodes did not run in the scoring executions")
    L.append("")
    L.append("For every execution of `02 Test Scorer` after the reset entry was built (W8 in `n8n_writes.md`) "
             "that was not a reset: what `Reset Demo Data?` sent to its true output (the reset nodes), and whether "
             "any of the four reset nodes is in a record fetched with those nodes asked for by name (or with all "
             "nodes). The trial scorings #1 to #3 ran before the reset nodes existed.")
    L.append("")
    L.append("| # | Purpose | Items to the reset nodes | Reset nodes in the record |")
    L.append("|---|---|---|---|")
    for num, purpose, f_if, f_nodes in SCORINGS:
        iff = run_data(f_if).get("Reset Demo Data?")
        to_reset = len(iff[0]["data"]["main"][0] or []) if iff else None
        present = [n for n in RESET_NODES if n in run_data(f_nodes)]
        L.append("| %s | %s | %s | %s |" % (num, purpose, to_reset, ", ".join(present) if present else "none"))
        if to_reset != 0 or present:
            problems.append("%s: reset path used" % num)
    with open(OUT, "w", encoding="utf-8") as f:
        f.write("\n".join(L) + "\n")
    print("wrote", OUT)
    for p in problems:
        print("PROBLEM:", p)
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
