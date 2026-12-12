#!/usr/bin/env python3
"""Make the three bad samples for scripts/check_review.py (brief S5-4) from the export, in a folder outside the repo.

usage: python3 evidence/S5/review_bad_samples.py <output folder>   (Python 3.9, standard library only)
Each sample is workflows/03_draft_review.json with exactly one change:
  bad1_update_table.json   the table of the update node Update Draft renamed from demo_drafts to demo_inbox
  bad2_no_status.json      the status condition removed from the filter of Update Draft (only draft_id is left)
  bad3_model_node.json     a model node (@n8n/n8n-nodes-langchain.lmChatAnthropic) added, not connected
"""
import copy
import json
import os
import sys

SRC = os.path.join("workflows", "03_draft_review.json")


def main():
    if len(sys.argv) != 2:
        print(__doc__)
        return 1
    out = sys.argv[1]
    os.makedirs(out, exist_ok=True)
    wf = json.load(open(SRC, encoding="utf-8"))

    bad1 = copy.deepcopy(wf)
    node = next(n for n in bad1["nodes"] if n["name"] == "Update Draft")
    node["parameters"]["dataTableId"]["value"] = "demo_inbox"

    bad2 = copy.deepcopy(wf)
    node = next(n for n in bad2["nodes"] if n["name"] == "Update Draft")
    conds = node["parameters"]["filters"]["conditions"]
    node["parameters"]["filters"]["conditions"] = [c for c in conds if c.get("keyName") != "status"]
    assert len(node["parameters"]["filters"]["conditions"]) == len(conds) - 1

    bad3 = copy.deepcopy(wf)
    bad3["nodes"].append({"parameters": {}, "id": "00000000-0000-4000-8000-000000000001", "name": "Claude Model",
                          "type": "@n8n/n8n-nodes-langchain.lmChatAnthropic", "typeVersion": 1.3,
                          "position": [1540, 1200]})

    for name, data in (("bad1_update_table.json", bad1), ("bad2_no_status.json", bad2), ("bad3_model_node.json", bad3)):
        path = os.path.join(out, name)
        with open(path, "w", encoding="utf-8") as f:
            json.dump(data, f, ensure_ascii=False, indent=2)
        print("wrote", path)
    return 0


if __name__ == "__main__":
    sys.exit(main())
