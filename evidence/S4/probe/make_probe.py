#!/usr/bin/env python3
"""Unicode probe for 02 Test Scorer (brief section 6, point 4): build the fixed data and the local result.

usage: python3 evidence/S4/probe/make_probe.py      (run from the repo root; Python 3.9, standard library only)

Takes the four fixtures named by the supervisor from scripts/scoring_fixtures.json and builds one draft row and
one triage log row per fixture the way scripts/check_data.py feeds scoring.js (draft_of(): route = expected_route,
subject, body and reason of the fixture; log: tools_used = required_tools of the email), with run_id R-PROBE,
the email_id and, for the log row, event = triage (the scorer reads only those rows of the batch).
Writes, in evidence/S4/probe/ (non-ASCII characters written as \\uXXXX):
  read_drafts.json      pin data for the node Read Drafts   (a list of {"json": row})
  read_run_log.json     pin data for the node Read Run Log  (a list of {"json": row})
  scorer_settings.json  pin data for the node Scorer Settings (run_id R-PROBE, reset_demo_data false)
  local_results.json    node scripts/scoring.js on the same rows and data/demo_expected.csv, one result per fixture
"""
import csv
import json
import os
import subprocess
import sys

FIXTURES = ["E-001-boundary-long-dash", "E-004.T1-v-normalised", "E-011-pass-1", "E-018.T2-v-zero-width"]
RUN_ID = "R-PROBE"
OUT = os.path.join("evidence", "S4", "probe")


def write(name, data):
    path = os.path.join(OUT, name)
    with open(path, "w", encoding="ascii") as f:
        f.write(json.dumps(data, ensure_ascii=True, indent=1) + "\n")
    print("wrote", path)


def main():
    fixtures = {f["id"]: f for f in json.load(open("scripts/scoring_fixtures.json", encoding="utf-8"))["fixtures"]}
    expected = {r["email_id"]: r for r in csv.DictReader(open("data/demo_expected.csv", encoding="utf-8", newline=""))}
    missing = [fid for fid in FIXTURES if fid not in fixtures]
    if missing:
        print("fixtures not found:", missing)
        return 1
    drafts, logs, jobs = [], [], []
    for fid in FIXTURES:
        fx = fixtures[fid]
        e = expected[fx["email_id"]]
        draft = {"run_id": RUN_ID, "email_id": fx["email_id"], "route": e["expected_route"],
                 "draft_subject": fx["subject"], "draft_body": fx["body"], "reason": fx["reason"]}
        log = {"run_id": RUN_ID, "event": "triage", "email_id": fx["email_id"], "tools_used": e["required_tools"]}
        drafts.append({"json": draft})
        logs.append({"json": log})
        jobs.append({"id": fid, "expected": e, "draft": draft, "log": log})
    out = subprocess.run(["node", "scripts/scoring.js"], input=json.dumps({"score": jobs}), capture_output=True,
                         text=True, check=True).stdout
    local = []
    for s in json.loads(out)["score"]:
        if s["error"]:
            print("scoring.js error for", s["id"], s["error"])
            return 1
        local.append({"fixture": s["id"], "expect": fixtures[s["id"]]["expect"], "result": s["result"]})
    write("read_drafts.json", drafts)
    write("read_run_log.json", logs)
    write("scorer_settings.json", [{"json": {"run_id": RUN_ID, "reset_demo_data": False}}])
    write("local_results.json", local)
    for x in local:
        r = x["result"]
        print("%-26s %s include_pass=%s exclude_pass=%s (fixture expects %s / %s) include_missing=%r exclude_hits=%r"
              % (x["fixture"], r["email_id"], r["include_pass"], r["exclude_pass"], x["expect"]["include"],
                 x["expect"]["exclude"], r["include_missing"], r["exclude_hits"]))
    return 0


if __name__ == "__main__":
    sys.exit(main())
