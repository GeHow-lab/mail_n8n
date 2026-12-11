#!/usr/bin/env python3
"""S3-8: check every demo_run_log row written by runs A to F (from evidence/S3/rows/run_*.json).

usage: python3 evidence/S3/rows/check_log_rows.py
Per row: all 15 columns of docs/contract.md section 4 present; event = triage; draft_id = run_id-email_id;
tools_used = the tool of each tool_calls item joined with ';'; model = claude-haiku-5-5 when the email reached
the agent step, empty when the pre-check stopped it; duration_ms a number >= 0, and > 0 in runs A to D for
rows that reached the agent; error_message empty exactly when status is ok; logged_at YYYY-MM-DDTHH:MM:SSZ.
Exit 0 when every row passes. Standard library only.
"""
import json
import re
import sys

COLS = ["run_id", "logged_at", "event", "email_id", "draft_id", "route", "tools_used", "reason", "model",
        "duration_ms", "status", "error_message", "decision", "note", "tool_calls"]
RUNS = ["A", "B", "C", "D", "E1", "E2", "F", "F_void"]
TS = re.compile(r"\d{4}-\d\d-\d\dT\d\d:\d\d:\d\dZ")


def check(run, r):
    bad = []
    if list(r) != COLS or any(r[c] is None for c in COLS):
        bad.append("columns")
    if r["event"] != "triage":
        bad.append("event")
    if r["draft_id"] != r["run_id"] + "-" + r["email_id"]:
        bad.append("draft_id")
    try:
        calls = json.loads(r["tool_calls"])
        if r["tools_used"] != ";".join(c["tool"] for c in calls):
            bad.append("tools_used")
    except (ValueError, TypeError, KeyError):
        bad.append("tool_calls not JSON")
    reached_agent = r["status"] != "preflight_escalated"
    if r["model"] != ("claude-haiku-5-5" if reached_agent else ""):
        bad.append("model")
    d = r["duration_ms"]
    if isinstance(d, bool) or not isinstance(d, (int, float)) or d < 0:
        bad.append("duration_ms")
    elif run in ("A", "C", "D") and reached_agent and d <= 0:
        bad.append("duration_ms not > 0")
    if (r["status"] == "ok") != (r["error_message"] == ""):
        bad.append("status/error_message")
    if r["status"] not in ("ok", "error", "preflight_escalated"):
        bad.append("status value")
    if not TS.fullmatch(r["logged_at"]):
        bad.append("logged_at")
    return bad


def main():
    total = failed = 0
    print("| run | email_id | status | model | duration_ms | tools_used | tool_calls items | result |")
    print("|---|---|---|---|---|---|---|---|")
    for run in RUNS:
        rows = json.load(open("evidence/S3/rows/run_%s.json" % run, encoding="utf-8"))["demo_run_log_rows_of_this_run"]
        for r in rows:
            total += 1
            bad = check(run, r)
            failed += bool(bad)
            print("| %s | %s | %s | %s | %s | %s | %d | %s |" % (
                run, r["email_id"], r["status"], r["model"] or "(empty)", r["duration_ms"],
                r["tools_used"] or "(empty)", len(json.loads(r["tool_calls"])), "pass" if not bad else "FAIL " + ", ".join(bad)))
    print()
    print("rows checked: %d, failed: %d" % (total, failed))
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
