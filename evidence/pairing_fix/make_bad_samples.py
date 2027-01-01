#!/usr/bin/env python3
"""Self-test of compare.py: broken samples must fail, unbroken runs must pass (brief_rework1.md section 2.4).

usage: python3 evidence/pairing_fix/make_bad_samples.py   (from the repo root; Python 3.9, standard library)

Every sample is built in a temporary directory outside the repository, from a copy of a saved run in results/;
the saved runs are only read. compare.py runs on each sample, and every output with its exit code goes to
results/bad_samples/outputs.txt. The temporary directory is removed at the end.

Samples (expected exit code 1), from results/R2 unless named otherwise, judged against scenario A:
  draft_email_id_swapped   the draft row of Z-3 gets email_id Z-2
  log_row_deleted          the log row of Z-4 is removed
  inbox_left_pending       the demo_inbox row of Z-2 is left pending with an empty run_id
  extra_row                a second copy of Z-2's draft row is added
  S1_run_id_empty          run_id in the 3 tables set to "", and the run id in each draft_id with it
  S2_run_id_other          run_id in the 3 tables set to another non-empty id, and the run id in each draft_id with it
  S3_inbox_subject_gone    the subject column removed from the demo_inbox row of Z-2
  S4_R3_as_A, S4_R4_as_A   the whole saved R3 (scenario B) and R4 (scenario C), judged against scenario A
  S5_before_body_changed   before.json: 1 word of the body of Z-2 changed
  S6_no_execution_status, S6_no_rounds, S6_no_node_runs   run.json without that key (3 samples)
  S7_search_faq_zero       run.json: node_runs of search_faq set to 0
  X1_draft_extra_column    the draft row of Z-3 gets 1 more column, extra_col: "" (brief_rework1b.md section 3)
  X2_log_extra_column      the log row of Z-3 gets 1 more column, extra_col: "" (brief_rework1b.md section 3)
PF-4 mode, first run R6, second run R7 unless named otherwise:
  pf4_reason_changed       the reason of the 5th demo_run_log row of R7 gets 1 word changed
  P1_draft_note_null       1 draft row of R7 gets a column note: null
  P2_inbox_note_null       1 demo_inbox row of R7 gets a column note: null
  P3_both_lose_E-005       R6 and R7 both lose the draft, log and demo_inbox rows of E-005
Controls (expected exit code 0 unless named): R2 A, R3 B, R4 C, R5 D; R1 A (expected 1, and none of its problems
may carry the tags [run-status], [rounds], [before-inbox], [inbox-columns], [node-runs], [row-columns]); pf4 R6 R7;
pf4 R6 and a
copy of R7 in which only created_at, logged_at and duration_ms are changed.
Exit 0: every exit code (and the R1 tag rule) as expected; 1 otherwise.
"""
import json
import os
import shutil
import subprocess
import sys
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
REL = os.path.relpath(HERE, ROOT)
RES = os.path.join(HERE, "results")
OUT = os.path.join(RES, "bad_samples", "outputs.txt")
SCEN = os.path.join(REL, "scenarios")
FILES = ("before.json", "after.json", "requests.jsonl", "run.json")
R1_TAGS_NOT_ALLOWED = ("[run-status]", "[rounds]", "[before-inbox]", "[inbox-columns]", "[node-runs]", "[row-columns]")


def load(p):
    return json.load(open(p, encoding="utf-8"))


def save(p, obj):
    json.dump(obj, open(p, "w", encoding="utf-8"), indent=2, ensure_ascii=False)


def sample(tmp, name, src, change=None):
    """copy results/<src> to tmp/<name>; change(dir) edits the copy in place"""
    d = os.path.join(tmp, name)
    os.makedirs(d)
    for f in FILES:
        shutil.copyfile(os.path.join(RES, src, f), os.path.join(d, f))
    if change:
        change(d)
    return d


def edit(fname, fn):
    def change(d):
        p = os.path.join(d, fname)
        save(p, fn(load(p)))
    return change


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


def set_run_id(new):
    def fn(a):
        for name in ("demo_drafts", "demo_run_log", "demo_inbox"):
            for r in a[name]:
                old = r["run_id"]
                r["run_id"] = new
                if "draft_id" in r and old and r["draft_id"].startswith(old + "-"):
                    r["draft_id"] = new + r["draft_id"][len(old):]
        return a
    return fn


def no_subject(a):
    del next(r for r in a["demo_inbox"] if r["email_id"] == "Z-2")["subject"]
    return a


def extra_column(table):
    def fn(a):
        next(r for r in a[table] if r["email_id"] == "Z-3")["extra_col"] = ""
        return a
    return fn


def body_changed(b):
    r = next(r for r in b["demo_inbox"] if r["email_id"] == "Z-2")
    r["body"] = r["body"].replace("shipping", "delivery", 1)
    return b


def drop_key(k):
    def fn(run):
        del run[k]
        return run
    return fn


def faq_zero(run):
    run["node_runs"]["search_faq"] = 0
    return run


def reason(a):
    r = a["demo_run_log"][4]
    r["reason"] = r["reason"].replace("the", "a", 1)
    return a


def draft_note(a):
    a["demo_drafts"][3]["note"] = None
    return a


def inbox_note(a):
    a["demo_inbox"][3]["note"] = None
    return a


def lose_e005(a):
    for name in ("demo_drafts", "demo_run_log", "demo_inbox"):
        a[name] = [r for r in a[name] if r["email_id"] != "E-005"]
    return a


def times_only(a):
    for r in a["demo_drafts"]:
        r["created_at"] = "2027-01-01T00:00:00.000Z"
    for r in a["demo_run_log"]:
        r["logged_at"], r["duration_ms"] = "2027-01-01T00:00:00.000Z", 1
    return a


def compare(args):
    p = subprocess.run([sys.executable, os.path.join(REL, "compare.py")] + args, cwd=ROOT, capture_output=True,
                       text=True)
    return p.returncode, p.stdout + p.stderr


def main():
    tmp = tempfile.mkdtemp(prefix="pf_bad_samples_")
    try:
        a = "%s/A.json" % SCEN

        def r(x):
            return os.path.join(REL, "results", x)

        cases = []  # (name, args, expected exit code)
        for x, s in (("R2", "A"), ("R3", "B"), ("R4", "C"), ("R5", "D")):
            cases.append(("control %s %s" % (x, s), ["scenario", r(x), "--scenario", "%s/%s.json" % (SCEN, s)], 0))
        cases.append(("control R1 A", ["scenario", r("R1"), "--scenario", a], 1))
        for name, fname, fn in (("draft_email_id_swapped", "after.json", swap), ("log_row_deleted", "after.json", del_log),
                                ("inbox_left_pending", "after.json", pending), ("extra_row", "after.json", extra),
                                ("S1_run_id_empty", "after.json", set_run_id("")),
                                ("S2_run_id_other", "after.json", set_run_id("R-20270101T000000Z-00000000")),
                                ("S3_inbox_subject_gone", "after.json", no_subject),
                                ("S5_before_body_changed", "before.json", body_changed),
                                ("S6_no_execution_status", "run.json", drop_key("execution_status")),
                                ("S6_no_rounds", "run.json", drop_key("rounds")),
                                ("S6_no_node_runs", "run.json", drop_key("node_runs")),
                                ("S7_search_faq_zero", "run.json", faq_zero),
                                ("X1_draft_extra_column", "after.json", extra_column("demo_drafts")),
                                ("X2_log_extra_column", "after.json", extra_column("demo_run_log"))):
            d = sample(tmp, name, "R2", edit(fname, fn))
            cases.append((name, ["scenario", d, "--scenario", a], 1))
        for name, src in (("S4_R3_as_A", "R3"), ("S4_R4_as_A", "R4")):
            d = sample(tmp, name, src)
            cases.append((name, ["scenario", d, "--scenario", a], 1))
        cases.append(("control pf4 R6 R7", ["pf4", r("R6"), r("R7")], 0))
        d = sample(tmp, "control_R7_times_only", "R7", edit("after.json", times_only))
        cases.append(("control pf4 R6, R7 with only created_at, logged_at, duration_ms changed", ["pf4", r("R6"), d], 0))
        for name, fn in (("pf4_reason_changed", reason), ("P1_draft_note_null", draft_note),
                         ("P2_inbox_note_null", inbox_note)):
            d = sample(tmp, name, "R7", edit("after.json", fn))
            cases.append((name, ["pf4", r("R6"), d], 1))
        d6 = sample(tmp, "P3_R6", "R6", edit("after.json", lose_e005))
        d7 = sample(tmp, "P3_R7", "R7", edit("after.json", lose_e005))
        cases.append(("P3_both_lose_E-005", ["pf4", d6, d7], 1))
        bad = 0
        lines = ["Made by `evidence/pairing_fix/make_bad_samples.py`. Samples were built in a temporary directory "
                 "(shown below as <tmp>) and removed afterwards; the saved runs in results/ were only read. The 5 "
                 "folders under results/bad_samples/ were written by the earlier version of this script (commit "
                 "d06257d); this version neither reads nor writes them.", ""]
        for name, args, want in cases:
            code, text = compare(args)
            ok = code == want
            note = ""
            if name == "control R1 A":
                tagged = [l for l in text.splitlines() if l.startswith("PROBLEM ")
                          and l[len("PROBLEM "):].startswith(R1_TAGS_NOT_ALLOWED)]
                ok = ok and not tagged
                note = "; problem lines with one of the tags %s: %d" % (", ".join(R1_TAGS_NOT_ALLOWED), len(tagged))
            bad += not ok
            shown = " ".join(x.replace(tmp, "<tmp>") for x in args)
            lines.append("=== %s: python3 evidence/pairing_fix/compare.py %s" % (name, shown))
            lines.append(text.rstrip("\n").replace(tmp, "<tmp>"))
            lines.append("exit code: %d (expected %d)%s: %s" % (code, want, note, "as expected" if ok else "NOT as expected"))
            lines.append("")
        lines.append("cases: %d; not as expected: %d" % (len(cases), bad))
    finally:
        shutil.rmtree(tmp)
    open(OUT, "w", encoding="utf-8").write("\n".join(lines) + "\n")
    print("\n".join(l for l in lines if l.startswith("===") or l.startswith("exit code") or l.startswith("cases")))
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
