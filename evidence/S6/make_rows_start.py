#!/usr/bin/env python3
"""S6 step 0, point 2: save the demo_drafts and demo_run_log rows read before the retest and compare them with S5's T2.

usage: python3 evidence/S6/make_rows_start.py      (run from the repo root; Python 3.9, standard library only)

Reads the raw get_data_table_rows results kept on this machine (not in git):
  .local/raw/s6/start.demo_drafts.json, .local/raw/s6/start.demo_run_log.json
Writes evidence/S6/rows_start.json in the shape of evidence/S5/rows/t2.json (label, row_counts, the rows in table
order, system columns id, createdAt, updatedAt dropped), then compares it with evidence/S5/rows/t2.json:
demo_drafts rows by draft_id, demo_run_log rows by position. Prints every difference, cell by cell.
Exit 0 when the reads are complete and identical to T2, 1 otherwise (the file is written either way).
"""
import json
import sys

SYSTEM = ("id", "createdAt", "updatedAt")


def load(table):
    d = json.load(open(".local/raw/s6/start.%s.json" % table, encoding="utf-8"))
    if d["count"] != len(d["rows"]):
        raise SystemExit("%s: the read has %d of %d rows (cut off)" % (table, len(d["rows"]), d["count"]))
    return [{k: v for k, v in r.items() if k not in SYSTEM} for r in d["rows"]]


def main():
    drafts, logs = load("demo_drafts"), load("demo_run_log")
    data = {"label": "S6 start", "row_counts": {"demo_drafts": len(drafts), "demo_run_log": len(logs)},
            "demo_drafts_rows": drafts, "demo_run_log_rows": logs}
    with open("evidence/S6/rows_start.json", "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)
        f.write("\n")
    t2 = json.load(open("evidence/S5/rows/t2.json", encoding="utf-8"))
    diffs = []
    for table, key in (("demo_drafts_rows", "draft_id"), ("demo_run_log_rows", None)):
        a, b = t2[table], data[table]
        if key:
            a_by, b_by = {r[key]: r for r in a}, {r[key]: r for r in b}
            pairs = [(k, a_by.get(k), b_by.get(k)) for k in sorted(set(a_by) | set(b_by))]
        else:
            pairs = [(i + 1, a[i] if i < len(a) else None, b[i] if i < len(b) else None)
                     for i in range(max(len(a), len(b)))]
        for k, ra, rb in pairs:
            if ra is None or rb is None:
                diffs.append("%s %s: row only in %s" % (table, k, "S6 start" if ra is None else "T2"))
                continue
            for c in sorted(set(ra) | set(rb)):
                if ra.get(c) != rb.get(c):
                    diffs.append("%s %s: %s T2=%r S6 start=%r" % (table, k, c, ra.get(c), rb.get(c)))
    print("rows: demo_drafts %d (T2 %d), demo_run_log %d (T2 %d)" % (
        len(drafts), len(t2["demo_drafts_rows"]), len(logs), len(t2["demo_run_log_rows"])))
    print("differences from evidence/S5/rows/t2.json: %d" % len(diffs))
    for d in diffs:
        print("-", d)
    return 1 if diffs else 0


if __name__ == "__main__":
    sys.exit(main())
