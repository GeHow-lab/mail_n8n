#!/usr/bin/env python3
"""Before the rescore: are demo_drafts and demo_run_log still the retest batch, cell by cell? (brief_addendum2 4.1)

usage: python3 evidence/S6/rescore/check_rows_unchanged.py      (run from the repo root; Python 3.9, standard library)

Reads the full reads of demo_drafts and demo_run_log taken right before the rescore
(.local/raw/s6/d024_pre.demo_drafts.json, .local/raw/s6/d024_pre.demo_run_log.json; raw get_data_table_rows
results, not in git) and compares them with evidence/S6/retest/rows.json, on the contract columns that rows.json
keeps (the same columns as evidence/S6/retest/make_round_rows.py; system columns id, createdAt, updatedAt are not
compared). Rows are matched by run_id + email_id (log rows also by event).
Exit 0 when both reads are complete and every cell is the same, 1 otherwise.
"""
import json
import sys

COLS = {
    "demo_drafts": ["draft_id", "run_id", "email_id", "route", "status", "draft_subject", "draft_body", "reason",
                    "created_at", "reviewed_at", "review_note"],
    "demo_run_log": ["run_id", "logged_at", "event", "email_id", "draft_id", "route", "tools_used", "reason", "model",
                     "duration_ms", "status", "error_message", "decision", "note", "tool_calls"],
}


def main():
    ref = json.load(open("evidence/S6/retest/rows.json", encoding="utf-8"))
    problems = 0
    for table, key in (("demo_drafts", "demo_drafts_rows"), ("demo_run_log", "demo_run_log_rows")):
        raw = json.load(open(".local/raw/s6/d024_pre.%s.json" % table, encoding="utf-8"))
        rows = raw["rows"]
        bad = []
        if raw["count"] != len(rows):
            bad.append("read cut off: %d of %d rows" % (len(rows), raw["count"]))
        k = lambda r: (r.get("run_id"), r.get("email_id"), r.get("event"))
        now = {k(r): r for r in rows}
        was = {k(r): r for r in ref[key]}
        if set(now) != set(was):
            bad.append("rows differ: only now %s, only in rows.json %s" % (sorted(set(now) - set(was)),
                                                                          sorted(set(was) - set(now))))
        cells = 0
        for kk in sorted(set(now) & set(was)):
            for c in COLS[table]:
                cells += 1
                if now[kk].get(c) != was[kk].get(c):
                    bad.append("%s %s: now %r, rows.json %r" % (kk[1], c, now[kk].get(c), was[kk].get(c)))
        print("%s: read %d rows (count %d), rows.json %d rows, cells compared %d, differences %d"
              % (table, len(rows), raw["count"], len(ref[key]), cells, len(bad)))
        for b in bad[:20]:
            print("   ", b[:200])
        problems += len(bad)
    print("TOTAL differences:", problems)
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
