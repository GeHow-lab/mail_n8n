#!/usr/bin/env python3
"""Check S3-3: which segment each node sits in, and which nodes mention demo_inbox / demo_drafts.

usage: python3 scripts/check_segments.py [workflow.json]   (default: workflows/01_triage_and_draft.json)
A node belongs to the sticky note whose box contains its position. The first line of a sticky note
starts with Input, Core, Output or Log. Every node except sticky notes must sit in exactly one sticky
note. A node whose JSON text mentions demo_inbox must be in Input; demo_drafts, in Output.
Prints one row per node. Exit 0: all rules hold; 1: a rule is broken; 2: the file cannot be read.
Standard library only (Python 3.9).
"""
import json
import re
import sys

STICKY = "n8n-nodes-base.stickyNote"
SEGMENTS = ("Input", "Core", "Output", "Log")
MUST_BE_IN = {"demo_inbox": "Input", "demo_drafts": "Output"}


def main(path):
    try:
        nodes = json.load(open(path, encoding="utf-8"))["nodes"]
    except (OSError, ValueError, KeyError, TypeError) as e:
        print("cannot read %s: %s" % (path, e))
        return 2
    boxes, problems = [], []
    for n in nodes:
        if n.get("type") == STICKY:
            p = n.get("parameters", {})
            first = str(p.get("content", "")).lstrip().split("\n", 1)[0]
            seg = next((s for s in SEGMENTS if first.startswith(s)), None)
            if seg is None:
                problems.append("sticky note %r: first line does not start with %s" % (n["name"], "/".join(SEGMENTS)))
            x, y = n["position"]
            boxes.append((seg, x, y, x + p.get("width", 240), y + p.get("height", 160)))
    print("| node | type | segment | demo_ tables |")
    print("|---|---|---|---|")
    for n in nodes:
        if n.get("type") == STICKY:
            continue
        x, y = n["position"]
        segs = [b[0] for b in boxes if b[1] <= x <= b[3] and b[2] <= y <= b[4]]
        seg = segs[0] if len(segs) == 1 else None
        tables = sorted(set(re.findall(r"demo_[A-Za-z0-9_]+", json.dumps(n, ensure_ascii=False))))
        print("| %s | %s | %s | %s |" % (n["name"], n["type"], seg or "-", ", ".join(tables) or "-"))
        if len(segs) != 1:
            problems.append("node %r is in %d sticky notes, not exactly 1" % (n["name"], len(segs)))
        for table, want in MUST_BE_IN.items():
            if table in tables and seg != want:
                problems.append("node %r mentions %s but is in %s, not %s" % (n["name"], table, seg or "no segment", want))
    for p in problems:
        print("FAIL " + p)
    print("OK" if not problems else "FAILED: %d problem(s)" % len(problems))
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1] if len(sys.argv) > 1 else "workflows/01_triage_and_draft.json"))
