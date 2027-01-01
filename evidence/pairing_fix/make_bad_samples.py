#!/usr/bin/env python3
"""Self-test of compare.py (evidence/pairing_fix/brief.md section 5.5, last point).

usage: python3 evidence/pairing_fix/make_bad_samples.py   (from the repo root; Python 3.9, standard library)

Copies the saved result of R2 (results/R2) into results/bad_samples/<name>/ with exactly 1 thing broken, runs
`compare.py scenario` on each, and writes every output with its exit code to results/bad_samples/outputs.txt:
  draft_email_id_swapped   the draft row of Z-3 gets email_id Z-2
  log_row_deleted          the log row of Z-4 is removed
  inbox_left_pending       demo_inbox row of Z-2 is left pending with an empty run_id
  extra_row                a second copy of Z-2's draft row is added
and one more for the PF-4 mode, from results/R7:
  pf4_reason_changed       the reason of the 5th demo_run_log row of R7 gets 1 word changed
The unbroken R2 is run first and must exit 0. Exit 0: R2 exits 0 and every bad sample exits 1; 1 otherwise.
"""
import copy
import json
import os
import shutil
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
RES = os.path.join(HERE, "results")
OUT = os.path.join(RES, "bad_samples")


def load(p):
    return json.load(open(p, encoding="utf-8"))


def write_sample(name, src, change):
    d = os.path.join(OUT, name)
    os.makedirs(d, exist_ok=True)
    for f in ("before.json", "requests.jsonl", "run.json"):
        shutil.copyfile(os.path.join(src, f), os.path.join(d, f))
    after = change(copy.deepcopy(load(os.path.join(src, "after.json"))))
    json.dump(after, open(os.path.join(d, "after.json"), "w", encoding="utf-8"), indent=2, ensure_ascii=False)
    return d


def swap(a):
    next(r for r in a["demo_drafts"] if r["email_id"] == "Z-3")["email_id"] = "Z-2"
    return a


def del_log(a):
    a["demo_run_log"] = [r for r in a["demo_run_log"] if r["email_id"] != "Z-4"]
    return a


def pending(a):
    r = next(r for r in a["demo_inbox"] if r["email_id"] == "Z-2")
    r["status"], r["run_id"] = "pending", ""
    return a


def extra(a):
    a["demo_drafts"].append(dict(next(r for r in a["demo_drafts"] if r["email_id"] == "Z-2")))
    return a


def reason(a):
    r = a["demo_run_log"][4]
    r["reason"] = r["reason"].replace("the", "a", 1)
    return a


def run(args):
    r = subprocess.run([sys.executable, os.path.join(HERE, "compare.py")] + args, cwd=ROOT, capture_output=True, text=True)
    return r.returncode, r.stdout + r.stderr


def main():
    os.makedirs(OUT, exist_ok=True)
    r2 = os.path.join(RES, "R2")
    cases = [("(unbroken) R2", ["scenario", os.path.relpath(r2, ROOT)], 0)]
    for name, fn in (("draft_email_id_swapped", swap), ("log_row_deleted", del_log),
                     ("inbox_left_pending", pending), ("extra_row", extra)):
        d = write_sample(name, r2, fn)
        cases.append((name, ["scenario", os.path.relpath(d, ROOT)], 1))
    d = write_sample("pf4_reason_changed", os.path.join(RES, "R7"), reason)
    cases.append(("pf4_reason_changed", ["pf4", os.path.relpath(os.path.join(RES, "R6"), ROOT), os.path.relpath(d, ROOT)], 1))
    bad = 0
    lines = []
    for name, args, want in cases:
        code, text = run(args)
        ok = code == want
        bad += not ok
        lines.append("=== %s: python3 evidence/pairing_fix/compare.py %s" % (name, " ".join(args)))
        lines.append(text.rstrip("\n"))
        lines.append("exit code: %d (expected %d): %s" % (code, want, "as expected" if ok else "NOT as expected"))
        lines.append("")
    lines.append("samples: %d; not as expected: %d" % (len(cases), bad))
    open(os.path.join(OUT, "outputs.txt"), "w", encoding="utf-8").write("\n".join(lines) + "\n")
    print("\n".join(l for l in lines if l.startswith("===") or l.startswith("exit code") or l.startswith("samples")))
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
