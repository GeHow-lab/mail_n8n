#!/usr/bin/env python3
"""Build retest2/results.json: the final n8n scoring of the D-025 rerun batch and a local scoring, compared
(copied from evidence/S6/retest/make_round_results.py, changes listed in scripts_diff.md).

usage: python3 evidence/S6/retest2/make_round_results.py       (run from the repo root; Python 3.9, standard library)

The batch was scored twice in n8n: first (DECISIONS D-025) with the demo_expected of commit a575ad4, where E-018
also allowed the day the email was received; then (DECISIONS D-026) with E-018 back to date:none, the same
expectations as data/demo_expected.csv now (identical to commit 7812467). The second is the final one.

Reads:
  evidence/S6/retest2/rows.json                     the batch's draft and log rows (make_round_rows.py)
  data/demo_expected.csv                            the expectations (after DECISIONS D-026)
  evidence/S6/retest2/results_d025.json             the result of the first scoring, kept as written then
  .local/raw/s6/rerun2.demo_test_results.json       full read of demo_test_results after the second n8n scoring
                                                    (not in git)
Runs node scripts/scoring.js on the same draft and log rows (the triage log row per email, as contract 5.1 says),
then compares, column by column:
  1. the final (second) n8n scoring with the local result (the 13 result columns);
  2. the first n8n scoring with the final one (run_id and the 13 result columns; scored_at left out). A
     difference here is reported, not counted as a problem: the expectations changed in between.
Also checks that the first scoring's rows read back now equal those in results_d025.json.
Writes results.json with the results, the comparisons and the pass counts (total and by category) of the final
scoring. Exit 0 when the read-back holds exactly 2 complete scorings (20 rows each, this run_id), the first is
unchanged and the final one agrees with the local result; 1 otherwise (the file is written either way).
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
    n = "rerun"
    rows = json.load(open("evidence/S6/retest2/rows.json", encoding="utf-8"))
    run_id = rows["run_id"]
    expected = list(csv.DictReader(open("data/demo_expected.csv", encoding="utf-8", newline="")))
    raw = json.load(open(".local/raw/s6/rerun2.demo_test_results.json", encoding="utf-8"))
    first_then = json.load(open("evidence/S6/retest2/results_d025.json", encoding="utf-8"))["scorings_in_n8n"]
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

    final = order[-1] if order else None
    first_unchanged = (len(order) == 2 and len(first_then) == 1 and first_then[0]["scored_at"] == order[0]
                       and first_then[0]["rows"] == scorings[order[0]])
    if not first_unchanged:
        problems.append("the first scoring read back now differs from results_d025.json")
    comparison = {}
    if final:
        dl = diff(scorings[final], local, COLUMNS)
        comparison["n8n_scoring_2_vs_local"] = {"columns": COLUMNS, "differences": dl, "identical": not dl}
        if dl:
            problems.append("the final n8n scoring and the local scoring differ")
    if len(order) == 2:
        d12 = diff(scorings[order[0]], scorings[order[1]], ["run_id"] + COLUMNS)
        comparison["n8n_scoring_1_vs_2"] = {"columns": ["run_id"] + COLUMNS, "differences": d12, "identical": not d12}

    base = scorings[final] if final else local
    by_cat = {}
    for r in base:
        by_cat.setdefault(r["category"], []).append(r)
    result = {
        "round": n,
        "run_id": run_id,
        "scorings_in_n8n": [{"scored_at": s,
                             "expectations": ("demo_expected of commit a575ad4 (DECISIONS D-025; results_d025.json)"
                                              if i == 0 and len(order) == 2 else
                                              "data/demo_expected.csv after DECISIONS D-026 (= commit 7812467)"),
                             "final": s == final, "rows": scorings[s]} for i, s in enumerate(order)],
        "final_scored_at": final,
        "first_scoring_unchanged_since_results_d025": first_unchanged,
        "local_scoring": {"how": "node scripts/scoring.js on rows.json and data/demo_expected.csv (after DECISIONS D-026)",
                          "rows": local},
        "comparison": comparison,
        "n8n_and_local_agree": "n8n_scoring_2_vs_local" in comparison and comparison["n8n_scoring_2_vs_local"]["identical"],
        "n8n_scorings_1_and_2_identical": "n8n_scoring_1_vs_2" in comparison and comparison["n8n_scoring_1_vs_2"]["identical"],
        "problems": problems,
        "pass_counts": {"total": counts(base),
                        "by_category": {c: counts(by_cat[c]) for c in sorted(by_cat)}},
        "not_passed_email_ids": [r["email_id"] for r in base if r["overall_pass"] is not True],
    }
    with open("evidence/S6/retest2/results.json", "w", encoding="utf-8") as f:
        json.dump(result, f, ensure_ascii=False, indent=2)
        f.write("\n")
    print("%s, run_id %s: n8n scorings %d (%s); final %s; final n8n and local agree: %s; n8n 1 and 2 identical: %s; "
          "first unchanged: %s" % (n, run_id, len(order), ", ".join(order), final, result["n8n_and_local_agree"],
                                   result["n8n_scorings_1_and_2_identical"], first_unchanged))
    for p in problems:
        print("PROBLEM:", p)
    print("pass counts:", json.dumps(result["pass_counts"]["total"]))
    print("not passed:", result["not_passed_email_ids"])
    return 0 if not problems else 1


if __name__ == "__main__":
    sys.exit(main())
