#!/usr/bin/env python3
"""Check the exported review workflow (S5-4).

usage: python3 scripts/check_review.py [workflow.json]      default: workflows/03_draft_review.json

Checks, on the export only:
  1. Exactly one trigger node, and it is a form trigger (n8n-nodes-base.formTrigger).
  2. No node type from the @n8n/n8n-nodes-langchain package (no model node).
  3. Every data table node names its table literally (mode "name", value not an expression), and only these
     (table, operation) pairs occur: demo_drafts get, demo_drafts update, demo_run_log insert.
  4. Every node that updates demo_drafts must match all conditions, its filter has draft_id "eq" and
     status "eq" the literal pending_approval, and it writes only status, reviewed_at and review_note.
  5. Every form ending node (n8n-nodes-base.form, operation completion) has no outgoing connection.
  6. pinData is empty and active is false.
It prints one row per data table node. Exit 0: all checks hold; 1: a check fails; 2: the file cannot be read.
Standard library only (Python 3.9). Specified only for the export and the three bad samples in
evidence/S5/review_check.md.
"""
import json
import sys

ALLOWED = {("demo_drafts", "get"), ("demo_drafts", "update"), ("demo_run_log", "insert")}
TABLE_TYPES = ("n8n-nodes-base.dataTable", "n8n-nodes-base.dataTableTool")
UPDATE_COLUMNS = {"status", "reviewed_at", "review_note"}


def main(argv):
    path = argv[0] if argv else "workflows/03_draft_review.json"
    try:
        wf = json.load(open(path, encoding="utf-8"))
    except (OSError, ValueError) as e:
        print("cannot read %s: %s" % (path, e))
        return 2
    nodes, conns = wf.get("nodes", []), wf.get("connections", {})
    fails = []

    triggers = [n for n in nodes if "trigger" in n.get("type", "").lower()]
    print("triggers: %s" % ", ".join("%s (%s)" % (n["name"], n["type"]) for n in triggers))
    if len(triggers) != 1 or triggers[0]["type"] != "n8n-nodes-base.formTrigger":
        fails.append("there must be exactly one trigger and it must be n8n-nodes-base.formTrigger")

    models = [n["name"] for n in nodes if n.get("type", "").startswith("@n8n/n8n-nodes-langchain.")]
    print("model nodes: %s" % (", ".join(models) or "none"))
    if models:
        fails.append("model nodes found: %s" % ", ".join(models))

    print("| node | table | operation |")
    print("|---|---|---|")
    for n in nodes:
        if n.get("type") not in TABLE_TYPES:
            continue
        p = n.get("parameters", {})
        ref = p.get("dataTableId") or {}
        table = ref.get("value") if isinstance(ref, dict) else None
        op = p.get("operation", "")
        print("| %s | %s | %s |" % (n["name"], table, op))
        if not (isinstance(ref, dict) and ref.get("mode") == "name" and isinstance(table, str)
                and table and not table.startswith("=")):
            fails.append("%s: the table is not named literally (mode name, no expression)" % n["name"])
            continue
        if (table, op) not in ALLOWED:
            fails.append("%s: %s %s is not allowed" % (n["name"], table, op))
        if (table, op) == ("demo_drafts", "update"):
            conds = p.get("filters", {}).get("conditions", [])
            ids = [c for c in conds if c.get("keyName") == "draft_id" and c.get("condition", "eq") == "eq"]
            sts = [c for c in conds if c.get("keyName") == "status" and c.get("condition", "eq") == "eq"
                   and c.get("keyValue") == "pending_approval"]
            if p.get("matchType") != "allConditions":
                fails.append("%s: matchType must be allConditions" % n["name"])
            if not ids or not sts:
                fails.append("%s: the filter needs draft_id eq and status eq pending_approval (literal)" % n["name"])
            cols = set((p.get("columns", {}).get("value") or {}).keys())
            print("  %s filter: %s; writes: %s" % (n["name"], "; ".join(
                "%s %s %s" % (c.get("keyName"), c.get("condition", "eq"), c.get("keyValue")) for c in conds),
                ", ".join(sorted(cols))))
            if cols != UPDATE_COLUMNS:
                fails.append("%s: must write exactly status, reviewed_at, review_note" % n["name"])

    for n in nodes:
        if n.get("type") == "n8n-nodes-base.form" and n.get("parameters", {}).get("operation") == "completion":
            outs = [c for branch in conns.get(n["name"], {}).get("main", []) for c in (branch or [])]
            print("form ending %s: %d outgoing connection(s)" % (n["name"], len(outs)))
            if outs:
                fails.append("%s: a form ending node must have no outgoing connection" % n["name"])

    print("pinData: %s; active: %s" % (json.dumps(wf.get("pinData")), json.dumps(wf.get("active"))))
    if wf.get("pinData") != {}:
        fails.append("pinData is not empty")
    if wf.get("active") is not False:
        fails.append("active is not false")

    for f in fails:
        print("FAIL " + f)
    print("OK" if not fails else "FAILED: %d problem(s)" % len(fails))
    return 0 if not fails else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
