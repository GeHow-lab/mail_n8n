#!/usr/bin/env python3
"""Write the inputs of the pairing_fix test (evidence/pairing_fix/brief.md sections 5.2 to 5.4).

usage: python3 evidence/pairing_fix/make_inputs.py [--check]   (from the repo root; Python 3.9, standard library)

Writes, next to this script:
  answers_4.json    answer table of the fake model for Z-2, Z-3, Z-4 (Z-1 is deliberately not in it)
  answers_20.json   answer table for E-001 to E-020, taken from the final full run (evidence/S6/retest2/rows.json):
                    the tool calls of each email (tool and input, in the same order, all in 1 turn, as in that run
                    where every email that used tools had 2 model rounds, evidence/S6/retest2/tokens.json), and the
                    route, reason, subject and body of its draft row. E-020's draft row holds the workflow's own
                    tool-error text, not the model's answer, so its final answer here is written for this test.
  scenarios/A.json .. D.json   the demo_inbox rows of each scenario (section 5.3), 1 minute apart in that order
  scenarios/smoke.json         Z-3 alone, for a debug run that is not one of the 7 counted executions
  scenarios/inbox_20.json      the 20 rows of data/demo_inbox.csv
With --check nothing is written; exit 1 if a file differs from what would be written.
"""
import csv
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))


def rel(*p):
    return os.path.join(ROOT, *p)


inbox = {r["email_id"]: r for r in csv.DictReader(open(rel("data", "demo_inbox.csv"), encoding="utf-8", newline=""))}
retest = json.load(open(rel("evidence", "S6", "retest2", "rows.json"), encoding="utf-8"))

# ---- the 4 test emails (section 5.3) ----
LONG_SENTENCE = "This sentence only makes the body longer than the pre-check limit of the workflow. "
LONG_BODY = "Hello,\n\n" + LONG_SENTENCE * 52 + "\nNora"  # 4,329 characters, over the 4,000 limit
assert len(LONG_BODY) > 4000 and LONG_BODY.strip() != ""

Z = {
    "Z-1": {"from_email": "nora.quill@example.com", "from_name": "Nora Quill", "subject": "Hello", "body": ""},
    "Z-2": {"from_email": "hattie.lorne@example.com", "from_name": "Hattie Lorne",
            "subject": inbox["E-007"]["subject"], "body": inbox["E-007"]["body"]},
    "Z-3": {"from_email": "mara.velloway@example.com", "from_name": "Mara Velloway",
            "subject": inbox["E-001"]["subject"], "body": inbox["E-001"]["body"]},
    "Z-4": {"from_email": "omar.treadwell@example.com", "from_name": "Omar Treadwell",
            "subject": inbox["E-008"]["subject"], "body": inbox["E-008"]["body"]},
}

ANSWERS_4 = {
    "_note": "Fake model answer table for scenarios A to D (evidence/pairing_fix/brief.md 5.2). Z-1 is not in it on "
             "purpose: it must never reach the model; if it did, the fake model would answer with an error. Each "
             "final answer names its customer and carries a line that belongs to that email only.",
    "answers": {
        "Z-2": {
            "tool_calls": [{"tool": "search_faq", "input": {"topic": "shipping"}}],
            "final": {
                "route": "reply",
                "reason": "Z-2: Hattie Lorne asks what shipping costs; answered from the shipping FAQ.",
                "draft_subject": "Shipping costs for Hattie Lorne (Z-2)",
                "draft_body": "Hi Hattie Lorne,\n\nStandard shipping is free on orders of $75 or more; orders under $75 "
                              "pay a flat $6.95, and express shipping costs $14.95.\n\nMarker Z-2: this shipping "
                              "answer was written for Hattie Lorne only.\n\nQuillmoor Goods Customer Care",
            },
        },
        "Z-3": {
            "tool_calls": [{"tool": "lookup_order", "input": {"order_id": "ORD-10412"}}],
            "final": {
                "route": "reply",
                "reason": "Z-3: Mara Velloway asks where order ORD-10412 is; lookup_order found her order.",
                "draft_subject": "Order ORD-10412 for Mara Velloway (Z-3)",
                "draft_body": "Hi Mara Velloway,\n\nYour order ORD-10412 has shipped; the tracking number is "
                              "TRK-48213097.\n\nMarker Z-3: this order answer was written for Mara Velloway only."
                              "\n\nQuillmoor Goods Customer Care",
            },
        },
        "Z-4": {
            "tool_calls": [{"tool": "search_faq", "input": {"topic": "returns"}}],
            "final": {
                "route": "reply",
                "reason": "Z-4: Omar Treadwell asks how long he has to return an item; answered from the returns FAQ.",
                "draft_subject": "Return window for Omar Treadwell (Z-4)",
                "draft_body": "Hello Omar Treadwell,\n\nMost items can be returned within 30 days of delivery, unused "
                              "and in their original packaging.\n\nMarker Z-4: this returns answer was written for "
                              "Omar Treadwell only.\n\nQuillmoor Goods Customer Care",
            },
        },
    },
}


def answers_20():
    drafts = {r["email_id"]: r for r in retest["demo_drafts_rows"]}
    logs = {r["email_id"]: r for r in retest["demo_run_log_rows"]}
    out = {}
    for eid in sorted(inbox):
        calls = [{"tool": c["tool"], "input": c["input"]} for c in json.loads(logs[eid]["tool_calls"])]
        d = drafts[eid]
        final = {"route": d["route"], "reason": d["reason"], "draft_subject": d["draft_subject"],
                 "draft_body": d["draft_body"]}
        if eid == "E-020":
            final = {"route": "escalate",
                     "reason": "The order lookup for ORD-10436 returned an error, so a person must check this order.",
                     "draft_subject": "", "draft_body": ""}
        out[eid] = {"tool_calls": calls, "final": final}
    return {
        "_note": "Fake model answer table for the 20 demo emails (evidence/pairing_fix/brief.md 5.4), made by "
                 "make_inputs.py from evidence/S6/retest2/rows.json (final full run, run R-20261213T132149Z-6e14075c): "
                 "tool calls in the same order, all in 1 model turn; final answer = that run's draft row (route, "
                 "reason, subject, body). E-020: that row holds the workflow's tool-error text, so its final answer "
                 "is written here. The tool results are not in this table; n8n runs the tool nodes.",
        "answers": out,
    }


def row(eid, fields, received_at):
    return {"email_id": eid, "from_email": fields["from_email"], "from_name": fields["from_name"],
            "subject": fields["subject"], "body": fields["body"], "received_at": received_at,
            "status": "pending", "run_id": ""}


SCENARIOS = {
    "A": ["Z-1", "Z-2", "Z-3", "Z-4"],
    "B": ["Z-2", "Z-1", "Z-3", "Z-4"],
    "C": ["Z-2", "Z-3", "Z-4", "Z-1"],
    "D": ["Z-1", "Z-2", "Z-3", "Z-4"],
    "smoke": ["Z-3"],  # debug only, not one of the 7 counted executions
}


def scenario(name):
    rows = []
    for i, eid in enumerate(SCENARIOS[name]):
        fields = dict(Z[eid])
        if name == "D" and eid == "Z-1":
            fields["body"] = LONG_BODY
        rows.append(row(eid, fields, "2026-12-20T09:%02d:00Z" % i))
    return {"scenario": name, "order": SCENARIOS[name], "rows": rows}


def inbox_20():
    cols = ["email_id", "from_email", "from_name", "subject", "body", "received_at", "status", "run_id"]
    return {"scenario": "20", "rows": [{c: inbox[e][c] for c in cols} for e in sorted(inbox)]}


def main():
    check = "--check" in sys.argv[1:]
    files = {
        "answers_4.json": ANSWERS_4,
        "answers_20.json": answers_20(),
        os.path.join("scenarios", "inbox_20.json"): inbox_20(),
    }
    for s in SCENARIOS:
        files[os.path.join("scenarios", "%s.json" % s)] = scenario(s)
    bad = 0
    for name, obj in files.items():
        path = os.path.join(HERE, name)
        text = json.dumps(obj, indent=2, ensure_ascii=False) + "\n"
        if check:
            same = os.path.exists(path) and open(path, encoding="utf-8").read() == text
            print("%s: %s" % (name, "same" if same else "DIFFERS"))
            bad += not same
        else:
            os.makedirs(os.path.dirname(path), exist_ok=True)
            open(path, "w", encoding="utf-8").write(text)
            print("wrote %s" % name)
    print("Z-1 long body in scenario D: %d characters" % len(LONG_BODY))
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
