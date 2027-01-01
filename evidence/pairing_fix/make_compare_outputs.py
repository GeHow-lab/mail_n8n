#!/usr/bin/env python3
"""Write results/<run>/compare_output.txt for R1 to R5 and results/PF4/compare_output.txt with compare.py.

Each file holds what compare.py printed and a last line "exit code: N". The scenario each run is judged against:
R1 A (before the fix; it must fail), R2 A, R3 B, R4 C, R5 D; PF4 is `compare.py pf4` of R6 and R7.
debug1 is not rewritten: its compare_output.txt was made by the earlier compare.py (see runs.md).

Usage (from the repo root): python3 evidence/pairing_fix/make_compare_outputs.py [--check]
  --check  compare with the files on disk instead of writing them (exit 1 if any differs)
Exit 0 also requires the expected exit codes: R1 1, the others 0.
"""
import os
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
REL = os.path.relpath(HERE, ROOT)
RUNS = [("R1", "A", 1), ("R2", "A", 0), ("R3", "B", 0), ("R4", "C", 0), ("R5", "D", 0)]


def run(args):
    p = subprocess.run([sys.executable, os.path.join(REL, "compare.py")] + args, cwd=ROOT, capture_output=True,
                       text=True)
    return p.returncode, p.stdout + p.stderr + "exit code: %d\n" % p.returncode


def main():
    check = "--check" in sys.argv[1:]
    jobs = [(r, ["scenario", "%s/results/%s" % (REL, r), "--scenario", "%s/scenarios/%s.json" % (REL, s)], want)
            for r, s, want in RUNS]
    jobs.append(("PF4", ["pf4", "%s/results/R6" % REL, "%s/results/R7" % REL], 0))
    bad = 0
    for name, args, want in jobs:
        code, text = run(args)
        path = os.path.join(HERE, "results", name, "compare_output.txt")
        if check:
            same = open(path, encoding="utf-8").read() == text
            print("%s: exit %d (expected %d); file %s" % (name, code, want, "same" if same else "DIFFERS"))
            bad += (not same) + (code != want)
        else:
            open(path, "w", encoding="utf-8").write(text)
            print("%s: exit %d (expected %d); wrote %s" % (name, code, want, os.path.relpath(path, ROOT)))
            bad += code != want
    sys.exit(1 if bad else 0)


if __name__ == "__main__":
    main()
