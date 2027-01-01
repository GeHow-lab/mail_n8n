#!/usr/bin/env python3
"""Write evidence/pairing_fix/runs.md from the saved run files (brief.md section 9, runs.md).

usage: python3 evidence/pairing_fix/make_runs_md.py [--check]   (from the repo root; Python 3.9, standard library)

Reads every results/*/run.json and results/debug/*/run.json (written by pf_n8n.py run) and
results/debug/*/attempt.json (an attempt that started no execution), sorts them by start time, numbers them #1,
#2, ... and writes 1 row each: time, version, emails, purpose, execution status, the judging result (the last line
of compare_output.txt where there is one) and the number of runs of each node. A second section lists the
executions of the rehearsal of RERUN.md (results/rehearsal/*/run.json, with results/rehearsal/attempts.md for
attempts that started no execution), which are not counted for PF-1 to PF-4. With --check it writes nothing and
exits 1 if runs.md differs.
"""
import glob
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
COUNTED = {"R1": "PF-1", "R2": "PF-2", "R3": "PF-3 (B)", "R4": "PF-3 (C)", "R5": "PF-3 (D)", "R6": "PF-4", "R7": "PF-4"}
EMAILS = {"A.json": "scenario A", "B.json": "scenario B", "C.json": "scenario C", "D.json": "scenario D",
          "inbox_20.json": "the 20 emails", "smoke.json": "Z-3 alone"}


def verdict(d):
    p = os.path.join(d, "compare_output.txt")
    if not os.path.exists(p):
        return ""
    lines = [l for l in open(p, encoding="utf-8").read().split("\n") if l.strip()]
    res = [l for l in lines if l.startswith("problems:")]
    return "%s; %s" % (res[-1] if res else "", lines[-1])


def main():
    rows = []
    for f in glob.glob(os.path.join(HERE, "results", "*", "run.json")) + glob.glob(
            os.path.join(HERE, "results", "debug", "*", "run.json")) + glob.glob(
            os.path.join(HERE, "results", "debug", "*", "attempt.json")):
        m = json.load(open(f, encoding="utf-8"))
        d = os.path.dirname(f)
        purpose_file = os.path.join(d, "purpose.txt")
        label = m["label"]
        if label in COUNTED:
            purpose = "counted: %s" % COUNTED[label]
        else:
            purpose = "debug, not counted: " + open(purpose_file, encoding="utf-8").read().strip()
        runs = m.get("node_runs")
        rows.append((m["started_utc"], label, m["workflow"], EMAILS.get(os.path.basename(m["emails_file"]), m["emails_file"]),
                     purpose, m.get("execution_status") or "no execution", verdict(d),
                     ", ".join("%s %d" % kv for kv in sorted(runs.items())) if runs else "-",
                     os.path.relpath(d, HERE)))
    rows.sort()
    out = ["# Executions in the temporary n8n (pairing_fix)", "",
           "Made by `make_runs_md.py` from the files in `results/`; every execution and attempt is listed, in time "
           "order. The 7 counted executions are R1 to R7 (brief.md section 5.4); each is the first execution of its "
           "version and emails that ran to the end. Execution ids of the instance are not written here; "
           "`.local/pairing_fix/supervisor_read.md` (not in the repository) maps the labels to them.", "",
           "Versions: before = test copy of `01` at `3f8fbcb`; after = test copy of the fixed `01` "
           "(`test_copy_check.md`).", "",
           "| # | started (UTC) | label | version | emails | purpose | execution | judging (`compare.py`) | runs per node | files |",
           "|---|---|---|---|---|---|---|---|---|---|"]
    for i, r in enumerate(rows, 1):
        out.append("| #%d | %s | %s | %s | %s | %s | %s | %s | %s | `%s` |" % ((i,) + r))
    out += ["", "Executions started: %d (%d counted). Attempts that started no execution: %d."
            % (sum(1 for r in rows if r[5] != "no execution"), sum(1 for r in rows if r[1] in COUNTED),
               sum(1 for r in rows if r[5] == "no execution")),
            "PF-4 judging of R6 against R7: `results/PF4/compare_output.txt`.",
            "",
            "After the review of round 1 (`brief_rework1.md` section 2.1), `start_run_id` and `rounds` were added to "
            "the `run.json` of R1 to R7 with `pf_n8n.py backfill-run-facts`, from the raw execution records kept in "
            "`.local/pairing_fix/executions/`, with the same code (`run_facts`) that `pf_n8n.py run` now uses; no "
            "other key changed and nothing was run again. debug1's `run.json` was not changed; its "
            "`compare_output.txt` is from the earlier `compare.py`; the executor did not run the current one on it. The "
            "`compare_output.txt` of R1 to R5 and `results/PF4/` were written again with the current `compare.py` "
            "(`make_compare_outputs.py`).",
            "",
            "Not in the table because they reached neither n8n nor docker: at about 12:52 UTC, before #4, a shell loop "
            "passed an empty scenario name to `pf_n8n.py run` 4 times (for R2 to R5); each time the script stopped "
            "when it could not open `scenarios/.json`, before its first request to n8n, so no table was touched and "
            "no execution was started (the local operations log has no entry for them; when the instance's executions "
            "were listed at about 12:53 UTC, after #8, there were 7: #1 to #7). R2 to R5 were then started with the "
            "right names."]
    reh = []
    for f in glob.glob(os.path.join(HERE, "results", "rehearsal", "*", "run.json")):
        m = json.load(open(f, encoding="utf-8"))
        d = os.path.dirname(f)
        runs = m.get("node_runs")
        reh.append((m["started_utc"], m["label"], m["workflow"],
                    EMAILS.get(os.path.basename(m["emails_file"]), m["emails_file"]),
                    m.get("execution_status") or "no execution", verdict(d),
                    ", ".join("%s %d" % kv for kv in sorted(runs.items())) if runs else "-", os.path.relpath(d, HERE)))
    if reh:
        reh.sort()
        out += ["", "## Rehearsal of RERUN.md (not counted for PF-1 to PF-4)", "",
                "Executions in the rebuilt temporary n8n, started by the blocks of `RERUN.md` (`brief_rework1.md` "
                "section 3.2); what was deleted and created is in `writes.md`, the blocks and their exit codes in "
                "`results/rehearsal/blocks.md`. Execution ids are in `.local/pairing_fix/supervisor_read.md` only.", "",
                "| # | started (UTC) | label | version | emails | execution | judging (`compare.py`) | runs per node | files |",
                "|---|---|---|---|---|---|---|---|---|"]
        for i, r in enumerate(reh, 1):
            out.append("| H%d | %s | %s | %s | %s | %s | %s | %s | `%s` |" % ((i,) + r))
        att = os.path.join(HERE, "results", "rehearsal", "attempts.md")
        out += ["", "Rehearsal executions started: %d." % len(reh)]
        pf4r = os.path.join(HERE, "results", "rehearsal", "PF4", "compare_output.txt")
        if os.path.exists(pf4r):
            out += ["pf4 judging of before20 against after20: `results/rehearsal/PF4/compare_output.txt` (%s)."
                    % verdict(os.path.dirname(pf4r))]
        if os.path.exists(att):
            out += ["Attempts that started no execution: see `results/rehearsal/attempts.md`."]
    text = "\n".join(out) + "\n"
    path = os.path.join(HERE, "runs.md")
    if "--check" in sys.argv[1:]:
        same = os.path.exists(path) and open(path, encoding="utf-8").read() == text
        print("runs.md: %s" % ("same" if same else "DIFFERS"))
        return 0 if same else 1
    open(path, "w", encoding="utf-8").write(text)
    print(text)
    return 0


if __name__ == "__main__":
    sys.exit(main())
