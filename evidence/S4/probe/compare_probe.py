#!/usr/bin/env python3
"""Compare the Unicode probe execution of 02 Test Scorer with the fixed data and the local result.

usage: python3 evidence/S4/probe/compare_probe.py <saved execution record>
The execution record is the connector's get_workflow_execution result with node data for Scorer Settings,
Read Drafts, Read Run Log and Score Batch, saved as it came under .local/raw/ (not in git: it carries
instance details). Standard library only.

Checks:
  1. what the three pinned nodes actually put out equals read_drafts.json, read_run_log.json and
     scorer_settings.json in this folder, item by item and field by field;
  2. for the four probe emails, n8n's include_pass and exclude_pass equal the fixture's expect.include and
     expect.exclude;
  3. n8n's include_missing and exclude_hits (and every other result column) equal node scripts/scoring.js on
     the same rows (local_results.json).
The other 16 rows have no draft row; they are only counted.
Exit 0 when all checks pass, 1 otherwise.
"""
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
PINS = [("Scorer Settings", "scorer_settings.json"), ("Read Drafts", "read_drafts.json"),
        ("Read Run Log", "read_run_log.json")]


def node_output(run_data, node):
    return [it["json"] for it in run_data[node][0]["data"]["main"][0]]


def main():
    if len(sys.argv) != 2:
        print(__doc__)
        return 1
    run_data = json.load(open(sys.argv[1], encoding="utf-8"))["data"]["resultData"]["runData"]
    problems = 0
    print("1. pinned input actually used vs the files in evidence/S4/probe/")
    for node, name in PINS:
        used = node_output(run_data, node)
        want = [it["json"] for it in json.load(open(os.path.join(HERE, name), encoding="utf-8"))]
        same = used == want
        print("   %-16s %d item(s) used, %d in %s: %s" % (node, len(used), len(want), name,
                                                        "identical" if same else "DIFFERENT"))
        if not same:
            problems += 1
            for i, (u, w) in enumerate(zip(used, want)):
                for k in sorted(set(u) | set(w)):
                    if u.get(k) != w.get(k):
                        print("     item %d field %s differs" % (i + 1, k))
    scored = {r["email_id"]: r for r in node_output(run_data, "Score Batch")}
    local = json.load(open(os.path.join(HERE, "local_results.json"), encoding="utf-8"))
    print("2. and 3. the four probe emails")
    for x in local:
        n = scored.get(x["result"]["email_id"])
        if n is None:
            print("   %s: no row from Score Batch" % x["fixture"])
            problems += 1
            continue
        ok_expect = n["include_pass"] == x["expect"]["include"] and n["exclude_pass"] == x["expect"]["exclude"]
        cols = [k for k in x["result"] if n.get(k) != x["result"][k]]
        print("   %-26s n8n include_pass=%s exclude_pass=%s, fixture expects %s/%s: %s; include_missing=%r exclude_hits=%r;"
              " all %d result columns equal to local scoring.js: %s"
              % (x["fixture"], n["include_pass"], n["exclude_pass"], x["expect"]["include"], x["expect"]["exclude"],
                 "same" if ok_expect else "DIFFERENT", n["include_missing"], n["exclude_hits"], len(x["result"]),
                 "yes" if not cols else "NO (%s)" % ", ".join(cols)))
        if not ok_expect or cols:
            problems += 1
    probe_ids = {x["result"]["email_id"] for x in local}
    others = [r for e, r in scored.items() if e not in probe_ids]
    print("   other rows: %d, all with '(no draft row)': %s; run_id of every row R-PROBE: %s"
          % (len(others), all(r["include_missing"] == "(no draft row)" for r in others),
             all(r["run_id"] == "R-PROBE" for r in scored.values())))
    print("result:", "OK" if problems == 0 else "FAILED: %d problem(s)" % problems)
    return 0 if problems == 0 else 1


if __name__ == "__main__":
    sys.exit(main())
