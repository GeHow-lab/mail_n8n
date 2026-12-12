#!/usr/bin/env python3
"""Build retest/results.json: the two n8n scorings of the S6 retest and a local scoring, compared (copied from evidence/S4/rounds/make_round_results.py; only paths, file names and the round naming changed).

usage: python3 evidence/S6/retest/make_round_results.py       (run from the repo root; Python 3.9, standard library)

Reads:
  evidence/S6/retest/rows.json                      the retest's draft and log rows (make_round_rows.py)
  data/demo_expected.csv                            the expectations
  .local/raw/s6/retest.demo_test_results.json       full read of demo_test_results after scoring twice in n8n
                                                    (not in git)
Runs node scripts/scoring.js on the same draft and log rows (the triage log row per email, as contract 5.1 says),
then compares, column by column (the 13 result columns, plus run_id):
  1. the first n8n scoring with the second (the rows are told apart by scored_at);
  2. each n8n scoring with the local result.
Writes results.json with the three results, the comparison and the pass counts (total and by category).
Exit 0 when both scorings are complete (20 rows each, this run_id) and all three agree; 1 otherwise (the file
is written either way, with the differences).
"""
import csv
import json
import os
import subprocess
import sys

COLUMNS = ["email_id", "category", "expected_route", "actual_route", "route_pass", "required_tools", "actual_tools",
           "tools_pass", "include_pass", "include_missing", "exclude_pass", "exclude_hits", "overall_pass"]
CHECKS = ["route_pass", "tools_pass", "include_pass", "exclude_pass", "overall_pass"]


def counts(rows):
    out = {"emails": len(rows)}
    for c in CHECKS:
        out[c] = sum(1 for r in rows if r[c] is True)
    return out


def main():
    if len(sys.argv) != 1:
        print(__doc__)
        return 1
    n = "retest"
    rows = json.load(open("evidence/S6/retest/rows.json", encoding="utf-8"))
    run_id = rows["run_id"]
    expected = list(csv.DictReader(open("data/demo_expected.csv", encoding="utf-8", newline="")))
    raw = json.load(open(".local/raw/s6/retest.demo_test_results.json", encoding="utf-8"))
    problems = []
    if raw["count"] != len(raw["rows"]):
        problems.append("demo_test_results read cut off: %d of %d rows" % (len(raw["rows"]), raw["count"]))

    # local scoring
    jobs = []
    for e in expected:
        draft = next((d for d in rows["demo_drafts_rows"] if d["run_id"] == run_id and d["email_id"] == e["email_id"]),
                     None)
        log = next((g for g in rows["demo_run_log_rows"] if g["run_id"] == run_id and g["email_id"] == e["email_id"]
                    and g["event"] == "triage"), None)
        jobs.append({"id": e["email_id"], "expected": e, "draft": draft, "log": log})
    out = subprocess.run(["node", "scripts/scoring.js"], input=json.dumps({"score": jobs}), capture_output=True,
                         text=True, check=True).stdout
    local = []
    for s in json.loads(out)["score"]:
        if s["error"]:
            problems.append("scoring.js error on %s: %s" % (s["id"], s["error"]))
        else:
            local.append(s["result"])
    local.sort(key=lambda r: r["email_id"])

    # n8n scorings, told apart by scored_at
    scorings = {}
    for r in raw["rows"]:
        scorings.setdefault(r["scored_at"], []).append({k: r[k] for k in ["run_id", "scored_at"] + COLUMNS})
    order = sorted(scorings)
    for s in order:
        scorings[s].sort(key=lambda r: r["email_id"])
    if len(order) != 2:
        problems.append("expected 2 scorings in demo_test_results, found %d (scored_at %s)" % (len(order), order))
    for s in order:
        if len(scorings[s]) != 20 or any(r["run_id"] != run_id for r in scorings[s]):
            problems.append("scoring %s: %d rows, run_ids %s" % (s, len(scorings[s]),
                                                                 sorted({r["run_id"] for r in scorings[s]})))

    def diff(a_rows, b_rows, cols):
        d = []
        a_by = {r["email_id"]: r for r in a_rows}
        b_by = {r["email_id"]: r for r in b_rows}
        for e in sorted(set(a_by) | set(b_by)):
            if e not in a_by or e not in b_by:
                d.append({"email_id": e, "column": "(row)", "a": e in a_by, "b": e in b_by})
                continue
            for c in cols:
                if a_by[e].get(c) != b_by[e].get(c):
                    d.append({"email_id": e, "column": c, "a": a_by[e].get(c), "b": b_by[e].get(c)})
        return d

    comparison = {}
    if len(order) >= 2:
        d12 = diff(scorings[order[0]], scorings[order[1]], ["run_id"] + COLUMNS)
        comparison["n8n_scoring_1_vs_2"] = {"columns": ["run_id"] + COLUMNS, "differences": d12,
                                            "identical": not d12}
    for i, s in enumerate(order):
        dl = diff(scorings[s], local, COLUMNS)
        comparison["n8n_scoring_%d_vs_local" % (i + 1)] = {"columns": COLUMNS, "differences": dl, "identical": not dl}
    for v in comparison.values():
        if not v["identical"]:
            problems.append("differences found")
            break

    base = scorings[order[0]] if order else local
    by_cat = {}
    for r in base:
        by_cat.setdefault(r["category"], []).append(r)
    result = {
        "round": n,
        "run_id": run_id,
        "scorings_in_n8n": [{"scored_at": s, "rows": scorings[s]} for s in order],
        "local_scoring": {"how": "node scripts/scoring.js on rows.json and data/demo_expected.csv",
                          "rows": local},
        "comparison": comparison,
        "all_three_agree": not problems,
        "problems": problems,
        "pass_counts": {"total": counts(base),
                        "by_category": {c: counts(by_cat[c]) for c in sorted(by_cat)}},
        "not_passed_email_ids": [r["email_id"] for r in base if r["overall_pass"] is not True],
    }
    with open("evidence/S6/retest/results.json", "w", encoding="utf-8") as f:
        json.dump(result, f, ensure_ascii=False, indent=2)
        f.write("\n")
    print("%s, run_id %s: n8n scorings %d (%s); all three agree: %s" % (
        n, run_id, len(order), ", ".join(order), not problems))
    for p in problems:
        print("PROBLEM:", p)
    print("pass counts:", json.dumps(result["pass_counts"]["total"]))
    print("not passed:", result["not_passed_email_ids"])
    return 0 if not problems else 1


if __name__ == "__main__":
    sys.exit(main())
