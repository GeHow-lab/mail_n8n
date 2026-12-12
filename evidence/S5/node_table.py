#!/usr/bin/env python3
"""Print the node table of an export (name, type, version, outgoing connections) as Markdown.

usage: python3 evidence/S5/node_table.py [workflows/03_draft_review.json]   (Python 3.9, standard library only)
"""
import json
import sys

path = sys.argv[1] if len(sys.argv) > 1 else "workflows/03_draft_review.json"
wf = json.load(open(path, encoding="utf-8"))
conns = wf.get("connections", {})
print("| node | type | version | goes to |")
print("|---|---|---|---|")
for n in wf["nodes"]:
    outs = conns.get(n["name"], {}).get("main", [])
    to = "; ".join("%d: %s" % (i, ", ".join(c["node"] for c in o)) for i, o in enumerate(outs) if o)
    print("| %s | `%s` | %s | %s |" % (n["name"], n["type"], n["typeVersion"], to or "-"))
print()
print("%d nodes (%d sticky notes); pinData %s; active %s" % (
    len(wf["nodes"]), sum(n["type"] == "n8n-nodes-base.stickyNote" for n in wf["nodes"]),
    json.dumps(wf.get("pinData")), json.dumps(wf.get("active"))))
