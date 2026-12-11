#!/usr/bin/env python3
"""Build evidence/S3/rows/run_<X>.json from table reads saved before and after one execution.

usage: python3 evidence/S3/rows/make_rows.py <X> <before-label> <after-label> <run_id> [--compare]
The reads are the raw get_data_table_rows results kept on this machine in .local/raw/ (not in git):
s3_<label>_demo_inbox.json is always a full read. For demo_drafts and demo_run_log a label has either a
full read (s3_<label>_<table>.json) or two smaller reads: <table>.count.json (limit 1; its "count" is the
row count of the whole table) and <table>.run.json (filtered on run_id = this run).
Writes: run_id; row counts of the three tables before and after; the demo_drafts and demo_run_log rows
whose run_id is this run (contract columns only, no system columns); email_id, status and run_id of all
demo_inbox rows after the run. --compare (run B) adds a column-by-column comparison of demo_drafts and
demo_inbox before and after. Standard library only.
"""
import json
import sys

COLS = {
    "demo_inbox": ["email_id", "from_email", "from_name", "subject", "body", "received_at", "status", "run_id"],
    "demo_drafts": ["draft_id", "run_id", "email_id", "route", "status", "draft_subject", "draft_body", "reason",
                    "created_at", "reviewed_at", "review_note"],
    "demo_run_log": ["run_id", "logged_at", "event", "email_id", "draft_id", "route", "tools_used", "reason", "model",
                     "duration_ms", "status", "error_message", "decision", "note", "tool_calls"],
}


def read(label, table, part=""):
    try:
        d = json.load(open(".local/raw/s3_%s_%s%s.json" % (label, table, part), encoding="utf-8"))
    except FileNotFoundError:
        return None
    return d


def load(label, table):
    d = read(label, table)
    if d is None:
        return None
    assert d["count"] == len(d["rows"]), "read was cut off"
    return [{c: r.get(c) for c in COLS[table]} for r in d["rows"]]


def count(label, table):
    full = load(label, table)
    return len(full) if full is not None else read(label, table, ".count")["count"]


def run_rows(label, table, run_id):
    d = read(label, table, ".run")
    if d is None:
        return [r for r in load(label, table) if r["run_id"] == run_id]
    assert d["count"] == len(d["rows"]) and all(r["run_id"] == run_id for r in d["rows"])
    return [{c: r.get(c) for c in COLS[table]} for r in d["rows"]]


def main():
    x, before, after, run_id = sys.argv[1:5]
    out = {
        "run": x,
        "run_id": run_id,
        "row_counts": {t: {"before": count(before, t), "after": count(after, t)} for t in COLS},
        "demo_drafts_rows_of_this_run": run_rows(after, "demo_drafts", run_id),
        "demo_run_log_rows_of_this_run": run_rows(after, "demo_run_log", run_id),
        "demo_inbox_after": [{k: r[k] for k in ("email_id", "status", "run_id")}
                             for r in sorted(load(after, "demo_inbox"), key=lambda r: r["email_id"])],
    }
    b = {t: load(before, t) for t in COLS}
    a = {t: load(after, t) for t in COLS}
    if "--compare" in sys.argv:
        out["compare_before_after"] = {
            t: {"same_row_count": len(b[t]) == len(a[t]),
                "identical_rows_in_order_all_contract_columns": b[t] == a[t]}
            for t in ("demo_drafts", "demo_inbox")}
    json.dump(out, sys.stdout, ensure_ascii=False, indent=2)
    print()


if __name__ == "__main__":
    main()
