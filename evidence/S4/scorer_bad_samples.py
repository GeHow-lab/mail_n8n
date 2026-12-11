#!/usr/bin/env python3
"""Make the three bad samples for scripts/check_scorer.py (brief S4-7) from the export, in a folder outside the repo.

usage: python3 evidence/S4/scorer_bad_samples.py <output folder>   (Python 3.9, standard library only)
Each sample is workflows/02_test_scorer.json with exactly one change:
  bad1_model_node.json    a model node (Anthropic chat model) added, not connected
  bad2_reset_table.json   the table of the reset node Delete All Drafts renamed from demo_drafts to drafts
  bad3_code_char.json     one character of the scoring code in Score Batch changed (the first 'u2212' becomes 'u2213')
"""
import copy
import json
import os
import sys

SRC = os.path.join("workflows", "02_test_scorer.json")


def main():
    if len(sys.argv) != 2:
        print(__doc__)
        return 1
    out = sys.argv[1]
    os.makedirs(out, exist_ok=True)
    wf = json.load(open(SRC, encoding="utf-8"))

    bad1 = copy.deepcopy(wf)
    bad1["nodes"].append({"parameters": {}, "id": "00000000-0000-4000-8000-000000000001", "name": "Claude Model",
                          "type": "@n8n/n8n-nodes-langchain.lmChatAnthropic", "typeVersion": 1.3,
                          "position": [1540, 600]})

    bad2 = copy.deepcopy(wf)
    node = next(n for n in bad2["nodes"] if n["name"] == "Delete All Drafts")
    node["parameters"]["dataTableId"]["value"] = "drafts"

    bad3 = copy.deepcopy(wf)
    node = next(n for n in bad3["nodes"] if n["name"] == "Score Batch")
    code = node["parameters"]["jsCode"]
    i = code.index("u2212")
    node["parameters"]["jsCode"] = code[:i] + "u2213" + code[i + 5:]

    for name, data in (("bad1_model_node.json", bad1), ("bad2_reset_table.json", bad2), ("bad3_code_char.json", bad3)):
        path = os.path.join(out, name)
        with open(path, "w", encoding="utf-8") as f:
            json.dump(data, f, ensure_ascii=False, indent=2)
        print("wrote", path)
    return 0


if __name__ == "__main__":
    sys.exit(main())
