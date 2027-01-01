#!/usr/bin/env python3
"""PF-5: the fixed 01 differs from 3f8fbcb only by the 13 replacements; 02, 03, 99 are unchanged.

usage: python3 evidence/pairing_fix/check_pf5.py [base]   (from the repo root; base defaults to 3f8fbcb;
       Python 3.9, standard library and the git CLI)

Checks (evidence/pairing_fix/brief.md sections 3 and 6, the supervisor's reading of PF-5):
  1. In `git show <base>:workflows/01_triage_and_draft.json`, "$('Pre-check').item.json" occurs 2 times and
     "$('Triage Result').item.json" 11 times.
  2. Replacing all of them in those bytes, the first with "$('Pre-check').first().json" and the second with
     "$('Triage Result').first().json", gives exactly the bytes of workflows/01_triage_and_draft.json.
  3. Per node (counted in the JSON text of each node's parameters in the base file): Agent Result 1,
     Agent Error Result 1, Write Log 10, Mark Processed 1, and no other node has any.
  4. ".item" occurs 0 times in the fixed file.
  5. workflows/02_test_scorer.json, workflows/03_draft_review.json and workflows/99_spike.json (every other file
     in workflows/ at the base and now) are byte for byte the same as at the base.
Prints the sha256 of the fixed file. Exit 0: all hold; 1: otherwise.
"""
import hashlib
import json
import os
import subprocess
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
F01 = "workflows/01_triage_and_draft.json"
OLD_A, NEW_A = "$('Pre-check').item.json", "$('Pre-check').first().json"
OLD_B, NEW_B = "$('Triage Result').item.json", "$('Triage Result').first().json"
WANT_NODES = {"Agent Result": 1, "Agent Error Result": 1, "Write Log": 10, "Mark Processed": 1}


def git_show(base, path):
    r = subprocess.run(["git", "show", "%s:%s" % (base, path)], cwd=ROOT, capture_output=True)
    return r.stdout if r.returncode == 0 else None


def main():
    base = sys.argv[1] if len(sys.argv) > 1 else "3f8fbcb"
    bad = 0
    old = git_show(base, F01)
    new = open(os.path.join(ROOT, F01), "rb").read()
    a, b = old.count(OLD_A.encode()), old.count(OLD_B.encode())
    print("1. in %s:%s: %r %d times (expected 2), %r %d times (expected 11)" % (base, F01, OLD_A, a, OLD_B, b))
    bad += (a, b) != (2, 11)
    replaced = old.replace(OLD_A.encode(), NEW_A.encode()).replace(OLD_B.encode(), NEW_B.encode())
    same = replaced == new
    print("2. base with the 2 replacements == the fixed file, byte for byte: %s (%d and %d bytes)"
          % ("yes" if same else "no", len(replaced), len(new)))
    bad += not same
    per = {}
    for nd in json.loads(old.decode("utf-8"))["nodes"]:
        text = json.dumps(nd.get("parameters", {}), ensure_ascii=False)
        n = text.count(OLD_A) + text.count(OLD_B)
        if n:
            per[nd["name"]] = n
    print("3. replacements per node: %s (expected %s)" % (json.dumps(per, sort_keys=True), json.dumps(WANT_NODES, sort_keys=True)))
    bad += per != WANT_NODES
    n_item = new.count(b".item")
    print("4. '.item' in the fixed file: %d times (expected 0)" % n_item)
    bad += n_item != 0
    listed = subprocess.run(["git", "ls-tree", "--name-only", base, "workflows/"], cwd=ROOT, capture_output=True,
                            text=True).stdout.split()
    now = sorted("workflows/" + f for f in os.listdir(os.path.join(ROOT, "workflows")))
    others = sorted((set(listed) | set(now)) - {F01})
    print("5. other files in workflows/ (at %s: %d, now: %d):" % (base, len(listed) - (F01 in listed), len(now) - (F01 in now)))
    for path in others:
        o = git_show(base, path)
        c = open(os.path.join(ROOT, path), "rb").read() if os.path.exists(os.path.join(ROOT, path)) else None
        ok = o is not None and c is not None and o == c
        print("   %s: %s" % (path, "same bytes" if ok else "DIFFERENT or missing"))
        bad += not ok
    bad += others != ["workflows/02_test_scorer.json", "workflows/03_draft_review.json", "workflows/99_spike.json"]
    print("sha256 of %s: %s" % (F01, hashlib.sha256(new).hexdigest()))
    print("result: %s" % ("PASS" if not bad else "FAIL"))
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
