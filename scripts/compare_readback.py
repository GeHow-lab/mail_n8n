#!/usr/bin/env python3
"""Compare n8n data-table read-backs with the CSV files, cell by cell.

The read-backs are the JSON results of the connector's get_data_table_rows
tool, saved verbatim under .local/raw/ (git-ignored; they never enter the repo).
System columns id / createdAt / updatedAt are ignored. total_usd is compared
as a number (CSV 72.00 == n8n 72); every other cell must be the identical string.

Usage: python3 scripts/compare_readback.py [--raw-dir .local/raw] [--prefix s1r1_]
Exit 0 = no mismatch, 1 = at least one mismatch, 2 = a file is missing.
"""
import argparse
import csv
import json
import os
import sys

SYS = {"id", "createdAt", "updatedAt"}
INPUT_TABLES = [("demo_expected", "data/demo_expected.csv", "email_id"),
                ("demo_inbox", "data/demo_inbox.csv", "email_id"),
                ("demo_faq", "data/demo_faq.csv", "faq_id"),
                ("demo_orders", "data/demo_orders.csv", "order_id")]
EMPTY_TABLES = ["demo_drafts", "demo_run_log", "demo_test_results"]
NUMERIC = {("demo_orders", "total_usd")}


def load_raw(raw_dir, prefix, name):
    path = os.path.join(raw_dir, f"{prefix}{name}.get_data_table_rows.json")
    if not os.path.exists(path):
        print(f"missing read-back file for {name}")
        sys.exit(2)
    with open(path, encoding="utf-8") as f:
        return json.load(f)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--raw-dir", default=".local/raw")
    ap.add_argument("--prefix", default="s1r1_")
    a = ap.parse_args()
    total_bad = 0
    for name, path, key in INPUT_TABLES:
        with open(path, newline="", encoding="utf-8") as f:
            rd = csv.DictReader(f)
            header = rd.fieldnames
            csv_rows = list(rd)
        raw = load_raw(a.raw_dir, a.prefix, name)
        rows = raw["rows"]
        bad = []
        if raw["count"] != len(csv_rows) or len(rows) != len(csv_rows):
            bad.append(f"row count: csv {len(csv_rows)} / read-back rows {len(rows)} / count {raw['count']}")
        cols = set()
        for r in rows:
            cols |= set(r) - SYS
        if cols != set(header):
            bad.append(f"columns differ: only csv {sorted(set(header) - cols)}, only n8n {sorted(cols - set(header))}")
        by_key = {r.get(key): r for r in rows}
        if len(by_key) != len(rows):
            bad.append("duplicate keys in read-back")
        cells = 0
        for c in csv_rows:
            r = by_key.get(c[key])
            if r is None:
                bad.append(f"{c[key]} missing in read-back")
                continue
            for col in header:
                cells += 1
                want, got = c[col], r.get(col)
                if (name, col) in NUMERIC:
                    ok = isinstance(got, (int, float)) and float(want) == float(got)
                else:
                    ok = isinstance(got, str) and want == got
                if not ok:
                    bad.append(f"{c[key]}.{col}: csv {want!r} != n8n {got!r}")
        print(f"{name}: csv rows {len(csv_rows)}, read-back rows {len(rows)} (count {raw['count']}), "
              f"columns {len(header)}, cells compared {cells}, mismatches {len(bad)}")
        for b in bad[:20]:
            print("   ", b)
        total_bad += len(bad)
    for name in EMPTY_TABLES:
        raw = load_raw(a.raw_dir, a.prefix, name)
        ok = raw["count"] == 0 and not raw["rows"]
        print(f"{name}: read-back rows {len(raw['rows'])} (count {raw['count']}), expected 0")
        total_bad += 0 if ok else 1
    print("TOTAL mismatches:", total_bad)
    return 1 if total_bad else 0


if __name__ == "__main__":
    sys.exit(main())
