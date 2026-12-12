#!/usr/bin/env python3
"""Turn two raw get_data_table_rows replies into one evidence snapshot.

usage: python3 evidence/S5/make_rows.py <label> <raw demo_drafts.json> <raw demo_run_log.json> <out.json>
The raw replies (kept under .local/raw/s5/, not in git) are the connector's answers, read with no filter.
Drops the system columns id, createdAt, updatedAt; keeps every other column and the order the table
returned (row id order). Writes {label, row_counts, demo_drafts_rows, demo_run_log_rows}.
Exit 1 if a reply's count does not equal its number of rows (a page was cut off).
Standard library only (Python 3.9).
"""
import json
import sys

SYSTEM = ("id", "createdAt", "updatedAt")


def load(path):
    d = json.load(open(path, encoding="utf-8"))
    rows = d["rows"]
    if d.get("count") != len(rows):
        sys.exit("%s: count %s but %d rows returned" % (path, d.get("count"), len(rows)))
    return [{k: v for k, v in r.items() if k not in SYSTEM} for r in rows]


def main(label, drafts, log, out):
    dr, lg = load(drafts), load(log)
    snap = {"label": label, "row_counts": {"demo_drafts": len(dr), "demo_run_log": len(lg)},
            "demo_drafts_rows": dr, "demo_run_log_rows": lg}
    with open(out, "w", encoding="utf-8") as f:
        json.dump(snap, f, ensure_ascii=False, indent=2)
        f.write("\n")
    print("%s: demo_drafts %d rows, demo_run_log %d rows -> %s" % (label, len(dr), len(lg), out))


if __name__ == "__main__":
    main(*sys.argv[1:5])
