#!/usr/bin/env python3
"""Compare the n8n read-back of demo_expected with a CSV, cell by cell (S6 D-024 table swap).

Copied from scripts/compare_readback.py and narrowed to the one table this round
replaced (see evidence/S6/rescore/scripts_diff.md). The original also requires
demo_inbox / demo_faq / demo_orders read-backs and empty demo_drafts / demo_run_log /
demo_test_results; after the S6 retest those three tables hold the retest batch on
purpose, so the original cannot exit 0 now without wiping them (brief_addendum2 1.1).

The read-back is the JSON result of the connector's get_data_table_rows tool, saved
verbatim under .local/raw/ (git-ignored; it never enters the repo). System columns
id / createdAt / updatedAt are ignored; every other cell must be the identical string.

Usage: python3 evidence/S6/rescore/compare_expected.py --raw <read-back.json> [--csv data/demo_expected.csv]
Exit 0 = no mismatch, 1 = at least one mismatch, 2 = a file is missing.
"""
import argparse
import csv
import json
import os
import sys

SYS = {"id", "createdAt", "updatedAt"}
KEY = "email_id"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--raw", required=True)
    ap.add_argument("--csv", default="data/demo_expected.csv")
    a = ap.parse_args()
    for p in (a.raw, a.csv):
        if not os.path.exists(p):
            print(f"missing file: {p}")
            return 2
    with open(a.csv, newline="", encoding="utf-8") as f:
        rd = csv.DictReader(f)
        header = rd.fieldnames
        csv_rows = list(rd)
    with open(a.raw, encoding="utf-8") as f:
        raw = json.load(f)
    rows = raw["rows"]
    bad = []
    if raw["count"] != len(csv_rows) or len(rows) != len(csv_rows):
        bad.append(f"row count: csv {len(csv_rows)} / read-back rows {len(rows)} / count {raw['count']}")
    cols = set()
    for r in rows:
        cols |= set(r) - SYS
    if cols != set(header):
        bad.append(f"columns differ: only csv {sorted(set(header) - cols)}, only n8n {sorted(cols - set(header))}")
    by_key = {r.get(KEY): r for r in rows}
    if len(by_key) != len(rows):
        bad.append("duplicate keys in read-back")
    cells = 0
    for c in csv_rows:
        r = by_key.get(c[KEY])
        if r is None:
            bad.append(f"{c[KEY]} missing in read-back")
            continue
        for col in header:
            cells += 1
            want, got = c[col], r.get(col)
            if not (isinstance(got, str) and want == got):
                bad.append(f"{c[KEY]}.{col}: csv {want!r} != n8n {got!r}")
    print(f"demo_expected: csv rows {len(csv_rows)}, read-back rows {len(rows)} (count {raw['count']}), "
          f"columns {len(header)}, cells compared {cells}, mismatches {len(bad)}")
    for b in bad[:40]:
        print("   ", b[:160])
    print("TOTAL mismatches:", len(bad))
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
