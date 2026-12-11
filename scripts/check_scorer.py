#!/usr/bin/env python3
"""Check the exported scoring workflow (S4-1 and S4-7).

usage: python3 scripts/check_scorer.py [workflow.json] [scoring.js]
       defaults: workflows/02_test_scorer.json and scripts/scoring.js

Checks, on the export only:
  1. No model node: no node type from the @n8n/n8n-nodes-langchain package and none whose type
     mentions anthropic or openai.
  2. The Code node "Score Batch" contains the PURE FUNCTIONS part of scoring.js (from the line with
     "PURE FUNCTIONS (start)" to the line with "PURE FUNCTIONS (end)") exactly once, character for character.
     If not, it prints the first line that differs.
  3. Every data table node refers to its table by a literal name (mode "name", not an expression), and the
     name is one of demo_inbox, demo_expected, demo_drafts, demo_run_log, demo_test_results.
  4. The data table nodes reachable from the reset entry (output 0, "true", of the If node
     "Reset Demo Data?") all use tables whose names start with demo_, and their (table, operation) pairs
     are exactly: demo_inbox update, demo_drafts deleteRows, demo_run_log deleteRows,
     demo_test_results deleteRows. The data table nodes reachable from the scoring side (output 1) only
     get or insert rows.
  5. In "Scorer Settings" the export's defaults are run_id empty and reset_demo_data false.
It prints one row per data table node. Exit 0: all checks hold; 1: a check fails; 2: a file cannot be read.
Standard library only (Python 3.9). Specified only for the export and the three bad samples in
evidence/S4/scorer_check.md.
"""
import json
import sys

SCORE_NODE = "Score Batch"
RESET_IF = "Reset Demo Data?"
SETTINGS = "Scorer Settings"
TABLE_TYPES = ("n8n-nodes-base.dataTable", "n8n-nodes-base.dataTableTool")
ALLOWED = {"demo_inbox", "demo_expected", "demo_drafts", "demo_run_log", "demo_test_results"}
RESET_EXPECTED = {("demo_inbox", "update"), ("demo_drafts", "deleteRows"),
                  ("demo_run_log", "deleteRows"), ("demo_test_results", "deleteRows")}


def pure_block(path):
    lines = open(path, encoding="utf-8").read().split("\n")
    start = next(i for i, ln in enumerate(lines) if "PURE FUNCTIONS (start)" in ln)
    end = next(i for i, ln in enumerate(lines) if "PURE FUNCTIONS (end)" in ln)
    return "\n".join(lines[start:end + 1])


def reachable(conns, node, output):
    outs = conns.get(node, {}).get("main", [])
    todo = [c["node"] for c in (outs[output] if output < len(outs) and outs[output] else [])]
    seen = []
    while todo:
        n = todo.pop(0)
        if n in seen:
            continue
        seen.append(n)
        for branch in conns.get(n, {}).get("main", []):
            todo += [c["node"] for c in (branch or [])]
    return seen


def main(argv):
    wf_path = argv[0] if argv else "workflows/02_test_scorer.json"
    js_path = argv[1] if len(argv) > 1 else "scripts/scoring.js"
    try:
        wf = json.load(open(wf_path, encoding="utf-8"))
        block = pure_block(js_path)
    except (OSError, ValueError, StopIteration) as e:
        print("cannot read: %s" % e)
        return 2
    nodes = {n["name"]: n for n in wf["nodes"]}
    conns = wf.get("connections", {})
    problems = []

    models = [n for n, x in nodes.items() if x["type"].startswith("@n8n/n8n-nodes-langchain.")
              or "anthropic" in x["type"].lower() or "openai" in x["type"].lower()]
    print("model nodes: %s" % (", ".join(models) or "none"))
    problems += ["model node: %s" % n for n in models]

    code = nodes.get(SCORE_NODE, {}).get("parameters", {}).get("jsCode", "")
    count = code.count(block)
    print("scoring code: PURE FUNCTIONS part of %s (%d characters) found %d time(s) in %s"
          % (js_path, len(block), count, SCORE_NODE))
    if count != 1:
        problems.append("scoring code in %s differs from %s" % (SCORE_NODE, js_path))
        at = code.find(block.split("\n", 1)[0])
        got = code[at:].split("\n") if at >= 0 else []
        for i, want in enumerate(block.split("\n")):
            if i >= len(got) or got[i] != want:
                print("  first difference at line %d of the block:" % (i + 1))
                print("    scoring.js: %r" % want)
                print("    workflow:   %r" % (got[i] if i < len(got) else "<missing>"))
                break

    reset_side = reachable(conns, RESET_IF, 0)
    score_side = reachable(conns, RESET_IF, 1)
    print("| node | table | operation | reached from reset |")
    print("|---|---|---|---|")
    reset_pairs = set()
    for name, n in nodes.items():
        if n["type"] not in TABLE_TYPES:
            continue
        p = n.get("parameters", {})
        ref = p.get("dataTableId")
        table = ref.get("value") if isinstance(ref, dict) and ref.get("mode") == "name" else None
        op = p.get("operation", "")
        print("| %s | %s | %s | %s |" % (name, table, op, "yes" if name in reset_side else "no"))
        if not isinstance(table, str) or table.startswith("=") or "{{" in table:
            problems.append("%s: table is not a literal name" % name)
        elif table not in ALLOWED:
            problems.append("%s: table %s is not one of the five allowed tables" % (name, table))
        if name in reset_side:
            reset_pairs.add((table, op))
            if not str(table).startswith("demo_"):
                problems.append("%s: reset touches %s, which does not start with demo_" % (name, table))
        if name in score_side and op not in ("get", "insert"):
            problems.append("%s: the scoring side does %s" % (name, op))
    if reset_pairs != RESET_EXPECTED:
        problems.append("reset entry does %s, expected %s" % (sorted(reset_pairs), sorted(RESET_EXPECTED)))

    values = {a.get("name"): a.get("value") for a in nodes.get(SETTINGS, {}).get("parameters", {})
              .get("assignments", {}).get("assignments", [])}
    print("defaults in %s: run_id=%r reset_demo_data=%r" % (SETTINGS, values.get("run_id"), values.get("reset_demo_data")))
    if values.get("run_id") != "" or values.get("reset_demo_data") not in (False, "false"):
        problems.append("%s: defaults must be run_id empty and reset_demo_data false" % SETTINGS)

    for p in problems:
        print("FAIL " + p)
    print("OK" if not problems else "FAILED: %d problem(s)" % len(problems))
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
