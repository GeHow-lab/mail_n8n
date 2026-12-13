#!/usr/bin/env python3
"""Print the per-cell change table of evidence/S6/expected_change.md (DECISIONS D-024, D-025).

usage: python3 evidence/S6/expected_change_table.py [<commit>]   (run from the repo root; needs git; Python 3.9, standard library)

Compares data/demo_expected.csv at commit 3c74dbf (the expectations the retest was first scored with) with the
current data/demo_expected.csv, or with the one at <commit> when a commit is given (7812467: the version before
DECISIONS D-025, which gives the D-024 table). For must_not_include it prints the date: condition before and after and asserts that
every other condition of the cell is unchanged; for rationale it prints the one sentence about dates before and after
and asserts that the rest of the cell is unchanged. Prints the counts on stderr, and how many cells of other columns
changed (should be 0)."""
import csv, io, subprocess, sys
old = list(csv.DictReader(io.StringIO(subprocess.run(["git", "show", "3c74dbf:data/demo_expected.csv"],
                                                     capture_output=True, text=True, check=True).stdout)))
if len(sys.argv) > 1:
    new = list(csv.DictReader(io.StringIO(subprocess.run(["git", "show", sys.argv[1] + ":data/demo_expected.csv"],
                                                         capture_output=True, text=True, check=True).stdout)))
else:
    new = list(csv.DictReader(open("data/demo_expected.csv", encoding="utf-8", newline="")))
assert [r["email_id"] for r in old] == [r["email_id"] for r in new]
def esc(s):
    return s.replace("|", "\\|")
n = {"must_not_include": 0, "rationale": 0}
other = 0
L = []
for o, w in zip(old, new):
    for c in o:
        if o[c] == w[c]:
            continue
        if c not in n:
            other += 1
            continue
        n[c] += 1
        if c == "must_not_include":
            b = [p for p in o[c].split(";") if p.startswith("date:")][0]
            a = [p for p in w[c].split(";") if p.startswith("date:")][0]
            rest_same = [p for p in o[c].split(";") if not p.startswith("date:")] == [p for p in w[c].split(";") if not p.startswith("date:")]
            assert rest_same
        else:
            ob = [s for s in o[c].split(". ") if s.startswith("No date")]
            nb = [s for s in w[c].split(". ") if s.startswith("No date")]
            assert len(ob) == len(nb) == 1
            assert o[c].replace(ob[0], nb[0]) == w[c]
            b, a = ob[0] + ".", nb[0] + "."
        L.append("| %s | `%s` | %s | %s |" % (o["email_id"], c,
                 "`%s`" % esc(b) if c == "must_not_include" else esc(b), "`%s`" % esc(a) if c == "must_not_include" else esc(a)))
print("\n".join(L))
print("COUNTS", n, "other columns changed:", other, file=sys.stderr)
sys.exit(1 if other else 0)
