#!/usr/bin/env python3
"""Compare the pin data each E/F run actually used (from the saved execution records in .local/raw/,
not in git) with the pin files in this folder. Standard library only.

usage: python3 evidence/S3/pins/compare_pins.py
For each run: the node whose output was pinned, item by item and field by field; for a body that differs,
its length and how many times the filler sentence appears.
"""
import json

FILLER = "This is filler text for the length check. "
RUNS = [
    ("E1", ".local/raw/s3_x26.exec.json", "Triage Agent", "evidence/S3/pins/E1_triage_agent.json"),
    ("E2", ".local/raw/s3_x27.exec.json", "Triage Agent", "evidence/S3/pins/E2_triage_agent.json"),
    ("F (void)", ".local/raw/s3_x28.read.exec.json", "Read Pending Emails", "evidence/S3/pins/F_read_pending_emails.json"),
    ("F2", ".local/raw/s3_x29.exec.json", "Read Pending Emails", "evidence/S3/pins/F_read_pending_emails.json"),
]


def main():
    for run, raw, node, pin in RUNS:
        used = [it["json"] for it in json.load(open(raw))["data"]["resultData"]["runData"][node][0]["data"]["main"][0]]
        want = [it["json"] for it in json.load(open(pin))]
        print("%s: node %s, %d item(s) used, %d in %s" % (run, node, len(used), len(want), pin.split("/")[-1]))
        if len(used) != len(want):
            print("  item count differs")
        for i, (u, w) in enumerate(zip(used, want)):
            keys = sorted(set(u) | set(w))
            diff = [k for k in keys if u.get(k) != w.get(k)]
            if not diff:
                print("  item %d: identical (%d fields)" % (i + 1, len(keys)))
            for k in diff:
                if k == "body":
                    print("  item %d: body differs: used %d characters (%d filler sentences), file %d characters (%d)"
                          % (i + 1, len(u.get(k, "")), u.get(k, "").count(FILLER), len(w.get(k, "")), w.get(k, "").count(FILLER)))
                else:
                    print("  item %d: field %s differs" % (i + 1, k))


if __name__ == "__main__":
    main()
