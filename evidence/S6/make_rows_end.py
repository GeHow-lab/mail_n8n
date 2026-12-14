#!/usr/bin/env python3
"""S6 part 2 (lower half), brief_part2b.md section 4: save the rows of the four demo tables as they are after the user's
work in the n8n editor, and compare them cell by cell with the copies made at the final run.

usage: python3 evidence/S6/make_rows_end.py      (run from the repo root; Python 3.9, standard library only)

Reads the raw get_data_table_rows results kept on this machine (not in git), one full read per table:
  .local/raw/s6/part2b.demo_drafts.json, part2b.demo_run_log.json, part2b.demo_inbox.json,
  part2b.demo_test_results.json
Writes evidence/S6/rows_end.json (label, row_counts, the rows in table order; system columns id, createdAt, updatedAt
dropped), then compares:
- demo_drafts (by draft_id), demo_run_log (by position) and demo_inbox (by email_id) with
  evidence/S6/retest2/rows.json, the copy made right after the final run. That copy holds only the email_id, status
  and run_id columns of demo_inbox, so the other demo_inbox columns (from_email, from_name, subject, body,
  received_at) are compared with data/demo_inbox.csv, the data the table was loaded from;
- demo_test_results (by scored_at and email_id) with the rows of the two n8n scorings in
  evidence/S6/retest2/results.json (scorings_in_n8n; each holds its 20 rows with all 15 columns).
Prints every difference, cell by cell, then checks that the differences are exactly the expected ones
(brief_part2b.md section 1): the E-007 and E-001 drafts each differ in status, reviewed_at and review_note only, with
the values below; demo_run_log has the 20 triage rows unchanged plus 2 review rows (E-007, then E-001) with the values
below; nothing else differs. Exit 0 when the reads are complete and the differences are exactly these, 1 otherwise
(the file is written either way).
"""
import csv
import json
import re
import sys

SYSTEM = ("id", "createdAt", "updatedAt")
TABLES = ("demo_drafts", "demo_run_log", "demo_inbox", "demo_test_results")
DRAFT_PREFIX = "R-20261213T132149Z-6e14075c-"

# brief_part2b.md section 1: the two approvals made with the form on 2026-12-14
EXPECTED_DRAFTS = {
    DRAFT_PREFIX + "E-007": {"status": ("pending_approval", "approved"),
                             "reviewed_at": ("", "2026-12-14T00:56:18Z"),
                             "review_note": ("", "UI trial")},
    DRAFT_PREFIX + "E-001": {"status": ("pending_approval", "approved"),
                             "reviewed_at": ("", "2026-12-14T08:45:43Z"),
                             "review_note": ("", "Checked the tracking number")},
}
EXPECTED_REVIEWS = [("E-007", "2026-12-14T00:56:18Z", "UI trial"),
                    ("E-001", "2026-12-14T08:45:43Z", "Checked the tracking number")]


def load(table):
    d = json.load(open(".local/raw/s6/part2b.%s.json" % table, encoding="utf-8"))
    if d["count"] != len(d["rows"]):
        raise SystemExit("%s: the read has %d of %d rows (cut off)" % (table, len(d["rows"]), d["count"]))
    return [{k: v for k, v in r.items() if k not in SYSTEM} for r in d["rows"]]


def review_row_problems(row, email_id, logged_at, note):
    """What is wrong with one added review row, compared with what 03 Draft Review's Write Log writes."""
    want = {"logged_at": logged_at, "event": "review", "email_id": email_id, "draft_id": DRAFT_PREFIX + email_id,
            "route": "", "tools_used": "", "reason": "", "model": "", "duration_ms": 0, "status": "ok",
            "error_message": "", "decision": "approved", "note": note, "tool_calls": ""}
    out = ["%s=%r (expected %r)" % (c, row.get(c), v) for c, v in want.items() if row.get(c) != v]
    stamp = logged_at.replace("-", "").replace(":", "")
    if not re.fullmatch(r"R-%s-[0-9a-f]{8}" % re.escape(stamp), str(row.get("run_id"))):
        out.append("run_id=%r (expected R-%s-<8 hex>)" % (row.get("run_id"), stamp))
    extra = sorted(set(row) - set(want) - {"run_id"})
    if extra:
        out.append("unexpected columns %s" % extra)
    return out


def main():
    rows = {t: load(t) for t in TABLES}
    data = {"label": "S6 part 2b end", "row_counts": {t: len(rows[t]) for t in TABLES}}
    for t in TABLES:
        data[t + "_rows"] = rows[t]
    with open("evidence/S6/rows_end.json", "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)
        f.write("\n")

    copy = json.load(open("evidence/S6/retest2/rows.json", encoding="utf-8"))
    res = json.load(open("evidence/S6/retest2/results.json", encoding="utf-8"))
    scored = [r for s in res["scorings_in_n8n"] for r in s["rows"]]
    inbox_cols = sorted({c for r in copy["demo_inbox_rows"] for c in r})
    inbox_now_copy_cols = [{c: r.get(c) for c in inbox_cols} for r in rows["demo_inbox"]]
    csv_rows = list(csv.DictReader(open("data/demo_inbox.csv", encoding="utf-8", newline="")))
    content_cols = [c for c in csv_rows[0] if c not in inbox_cols]
    inbox_now_content = [dict({"email_id": r.get("email_id")}, **{c: r.get(c) for c in content_cols})
                         for r in rows["demo_inbox"]]
    csv_content = [dict({"email_id": r["email_id"]}, **{c: r[c] for c in content_cols}) for r in csv_rows]
    left = sorted({c for r in rows["demo_inbox"] for c in r} - set(inbox_cols) - set(content_cols))
    print("rows read: " + ", ".join("%s %d" % (t, len(rows[t])) for t in TABLES))
    print("demo_inbox: columns %s compared with retest2/rows.json; columns %s compared with data/demo_inbox.csv; "
          "columns compared with neither: %s" % (inbox_cols, content_cols, left or "none"))
    print("copies: retest2/rows.json demo_drafts %d, demo_run_log %d, demo_inbox %d; retest2/results.json "
          "scorings_in_n8n %d x %s rows" % (len(copy["demo_drafts_rows"]), len(copy["demo_run_log_rows"]),
                                            len(copy["demo_inbox_rows"]), len(res["scorings_in_n8n"]),
                                            "/".join(str(len(s["rows"])) for s in res["scorings_in_n8n"])))

    cells = []      # (table, key, column, copy value, now value)
    only = []       # (table, key, where)
    for table, key, a, b in (("demo_drafts", "draft_id", copy["demo_drafts_rows"], rows["demo_drafts"]),
                             ("demo_run_log", None, copy["demo_run_log_rows"], rows["demo_run_log"]),
                             ("demo_inbox", "email_id", copy["demo_inbox_rows"], inbox_now_copy_cols),
                             ("demo_inbox (data/demo_inbox.csv)", "email_id", csv_content, inbox_now_content),
                             ("demo_test_results", ("scored_at", "email_id"), scored, rows["demo_test_results"])):
        if key is None:
            pairs = [(i + 1, a[i] if i < len(a) else None, b[i] if i < len(b) else None)
                     for i in range(max(len(a), len(b)))]
        else:
            k = (lambda r: tuple(r[c] for c in key)) if isinstance(key, tuple) else (lambda r: r[key])
            a_by, b_by = {k(r): r for r in a}, {k(r): r for r in b}
            if len(a_by) != len(a) or len(b_by) != len(b):
                print("%s: a key is not unique" % table)
                return 1
            pairs = [(x, a_by.get(x), b_by.get(x)) for x in sorted(set(a_by) | set(b_by))]
        for x, ra, rb in pairs:
            if ra is None or rb is None:
                only.append((table, x, "now only" if ra is None else "copy only", rb if ra is None else ra))
                continue
            for c in sorted(set(ra) | set(rb)):
                if ra.get(c) != rb.get(c):
                    cells.append((table, x, c, ra.get(c, "<missing>"), rb.get(c, "<missing>")))

    print("cell differences: %d" % len(cells))
    for t, x, c, va, vb in cells:
        print("- %s %s: %s copy=%r now=%r" % (t, x, c, va, vb))
    print("rows in only one side: %d" % len(only))
    for t, x, where, r in only:
        print("- %s %s: %s: %s" % (t, x, where, json.dumps(r, ensure_ascii=False, sort_keys=True)))

    problems = []
    if left:
        problems.append("demo_inbox columns compared with neither copy: %s" % left)
    want_cells = {("demo_drafts", d, c, v[0], v[1]) for d, cols in EXPECTED_DRAFTS.items() for c, v in cols.items()}
    got_cells = set(cells)
    for c in sorted(got_cells - want_cells, key=str):
        problems.append("unexpected cell difference: %s" % (c,))
    for c in sorted(want_cells - got_cells, key=str):
        problems.append("expected cell difference missing: %s" % (c,))
    n_copy_log = len(copy["demo_run_log_rows"])
    added = [(x, r) for t, x, where, r in only if t == "demo_run_log" and where == "now only" and x > n_copy_log]
    for t, x, where, r in only:
        if not (t == "demo_run_log" and where == "now only" and x > n_copy_log):
            problems.append("unexpected row in only one side: %s %s %s" % (t, x, where))
    if len(added) != len(EXPECTED_REVIEWS):
        problems.append("demo_run_log: %d rows added, expected %d" % (len(added), len(EXPECTED_REVIEWS)))
    for (x, r), (email_id, logged_at, note) in zip(added, EXPECTED_REVIEWS):
        for p in review_row_problems(r, email_id, logged_at, note):
            problems.append("demo_run_log row %d: %s" % (x, p))

    print("check against the expected differences (brief_part2b.md section 1): %s" %
          ("as expected" if not problems else "%d problem(s)" % len(problems)))
    for p in problems:
        print("-", p)
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
