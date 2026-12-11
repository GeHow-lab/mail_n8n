#!/usr/bin/env python3
"""Rows, local scoring and checklist judging of one tuning rerun (brief section 5, tuning rule 4).

usage: python3 evidence/S4/tuning/make_tuning_run.py <label> <email ids> [judgments.tsv]
  label      tune1, tune2, ...: the name of the rerun
  email ids  the emails the rerun processed (Test Settings only_email_ids), comma-separated, e.g. E-018
  judgments  optional: one line per checklist item of those emails, "<item>\\t<pass|fail>\\t<quote>"

Reads (raw get_data_table_rows results in .local/raw/s4/, not in git):
  <label>.demo_drafts.json, <label>.demo_run_log.json, <label>.demo_inbox.json   full reads after the rerun
Checks: every read complete; one run_id; one draft row and one triage log row per listed email and no other;
the listed emails processed with this run_id, every other inbox row still pending with an empty run_id.
Scores the listed emails with `node scripts/scoring.js` and data/demo_expected.csv (no scoring in n8n,
tuning rule 4). With a judgments file: the items must be exactly the checklist items of those emails, in
checklist order; every passage between « and » is checked against the rerun's subject, body, reason and
tool_calls with the same rules as scripts/check_judging.py.
Writes evidence/S4/tuning/<label>_rows.json (same shape as rounds/round<N>_rows.json), <label>_rows.md and
<label>_results.json. Exit 0 when every check holds, 1 otherwise. Python 3.9, standard library only.
"""
import csv
import importlib.util
import json
import os
import subprocess
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
HERE = os.path.dirname(os.path.abspath(__file__))
RAW = os.path.join(ROOT, ".local", "raw", "s4")
COLS = {
    "demo_drafts": ["draft_id", "run_id", "email_id", "route", "status", "draft_subject", "draft_body", "reason",
                    "created_at", "reviewed_at", "review_note"],
    "demo_run_log": ["run_id", "logged_at", "event", "email_id", "draft_id", "route", "tools_used", "reason", "model",
                     "duration_ms", "status", "error_message", "decision", "note", "tool_calls"],
    "demo_inbox": ["email_id", "status", "run_id"],
}
CHECKS = ["route_pass", "tools_pass", "include_pass", "exclude_pass", "overall_pass"]


def load_check_judging():
    spec = importlib.util.spec_from_file_location("check_judging", os.path.join(ROOT, "scripts", "check_judging.py"))
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def load(label, table, problems):
    d = json.load(open(os.path.join(RAW, "%s.%s.json" % (label, table)), encoding="utf-8"))
    if d["count"] != len(d["rows"]):
        problems.append("%s: the read has %d of %d rows (cut off)" % (table, len(d["rows"]), d["count"]))
    rows = [{c: r.get(c) for c in COLS[table]} for r in d["rows"]]
    return sorted(rows, key=lambda r: (r["email_id"], r.get("logged_at") or ""))


def fence(text):
    return "```text\n%s\n```" % (text if text else "(empty)")


def main():
    if len(sys.argv) not in (3, 4):
        print(__doc__)
        return 1
    label, emails = sys.argv[1], [e.strip() for e in sys.argv[2].split(",") if e.strip()]
    problems = []
    drafts = load(label, "demo_drafts", problems)
    logs = load(label, "demo_run_log", problems)
    inbox = load(label, "demo_inbox", problems)

    run_ids = {r["run_id"] for r in drafts} | {r["run_id"] for r in logs}
    if len(run_ids) != 1:
        problems.append("expected one run_id in drafts and log rows, found %s" % sorted(run_ids))
    run_id = sorted(run_ids)[0] if run_ids else ""
    if sorted(r["email_id"] for r in drafts) != sorted(emails):
        problems.append("draft rows are for %s, expected %s" % ([r["email_id"] for r in drafts], emails))
    triage = [g for g in logs if g["event"] == "triage"]
    if sorted(g["email_id"] for g in triage) != sorted(emails) or len(logs) != len(triage):
        problems.append("log rows are for %s, expected one triage row each for %s"
                        % ([(g["email_id"], g["event"]) for g in logs], emails))
    if len(inbox) != 20:
        problems.append("demo_inbox has %d rows, expected 20" % len(inbox))
    for r in inbox:
        want = ("processed", run_id) if r["email_id"] in emails else ("pending", "")
        if (r["status"], r["run_id"]) != want:
            problems.append("inbox %s is %s / %r, expected %s / %r" % (r["email_id"], r["status"], r["run_id"],
                                                                     want[0], want[1]))

    rows = {"label": label, "run_id": run_id,
            "row_counts": {"demo_drafts": len(drafts), "demo_run_log": len(logs), "demo_inbox": len(inbox)},
            "demo_drafts_rows": drafts, "demo_run_log_rows": logs, "demo_inbox_rows": inbox}
    with open(os.path.join(HERE, "%s_rows.json" % label), "w", encoding="utf-8") as f:
        json.dump(rows, f, ensure_ascii=False, indent=2)
        f.write("\n")

    md = ["# Tuning rerun %s: rows read back after the run" % label, "",
          "Generated by `evidence/S4/tuning/make_tuning_run.py %s %s` from the table reads saved after the rerun. "
          "Same content as `%s_rows.json`." % (label, ",".join(emails), label), "",
          "- run_id: `%s`" % run_id,
          "- rows: demo_drafts %d, demo_run_log %d, demo_inbox %d" % (len(drafts), len(logs), len(inbox)),
          "- demo_inbox after the run: %s" % ", ".join("%s %d" % (s, sum(1 for r in inbox if r["status"] == s))
                                                       for s in sorted({r["status"] for r in inbox})), ""]
    for e in emails:
        d = next((r for r in drafts if r["email_id"] == e), None)
        g = next((r for r in triage if r["email_id"] == e), None)
        md += ["## %s" % e, ""]
        if d:
            md.append("- route: `%s`; draft status: `%s`" % (d["route"], d["status"]))
        if g:
            md.append("- log (triage): status `%s`; error_message: %s; model `%s`; duration_ms %s"
                      % (g["status"], "`%s`" % g["error_message"] if g["error_message"] else "(empty)", g["model"],
                         g["duration_ms"]))
            md.append("- tools_used: `%s`" % (g["tools_used"] or "(none)"))
        md.append("")
        if d:
            md += ["Subject:", "", fence(d["draft_subject"]), "", "Body:", "", fence(d["draft_body"]), "",
                   "Reason:", "", fence(d["reason"]), ""]
        if g:
            try:
                calls = json.dumps(json.loads(g["tool_calls"]), ensure_ascii=False, indent=1)
            except ValueError:
                calls = str(g["tool_calls"])
            md += ["tool_calls:", "", "```json", calls, "```", ""]
    with open(os.path.join(HERE, "%s_rows.md" % label), "w", encoding="utf-8") as f:
        f.write("\n".join(md))

    # local scoring of the listed emails
    expected = {e["email_id"]: e for e in csv.DictReader(open(os.path.join(ROOT, "data", "demo_expected.csv"),
                                                               encoding="utf-8", newline=""))}
    jobs = [{"id": e, "expected": expected[e],
             "draft": next((r for r in drafts if r["email_id"] == e), None),
             "log": next((r for r in triage if r["email_id"] == e), None)} for e in emails]
    out = subprocess.run(["node", os.path.join(ROOT, "scripts", "scoring.js")], input=json.dumps({"score": jobs}),
                         capture_output=True, text=True, check=True, cwd=ROOT).stdout
    local = []
    for s in json.loads(out)["score"]:
        if s["error"]:
            problems.append("scoring.js error on %s: %s" % (s["id"], s["error"]))
        else:
            local.append(s["result"])

    result = {"label": label, "run_id": run_id, "emails": emails,
              "local_scoring": {"how": "node scripts/scoring.js on %s_rows.json and data/demo_expected.csv" % label,
                                "rows": local}}
    for r in (local if isinstance(local, list) else []):
        if not all(r.get(c) is True for c in CHECKS):
            problems.append("%s: machine checks not all passed" % r.get("email_id", "?"))

    # checklist judging of the listed emails
    if len(sys.argv) == 4:
        cj = load_check_judging()
        ref = [cj.split_row(l) for l in cj.read_lines(cj.CHECKLIST) if cj.ITEM_RE.match(l)]
        ref = [r for r in ref if r[0].split(".")[0] in emails]
        judged = []
        for line in open(sys.argv[3], encoding="utf-8"):
            line = line.rstrip("\n")
            if line:
                item, res, quote = line.split("\t")
                judged.append((item, res, quote))
        if [j[0] for j in judged] != [r[0] for r in ref]:
            problems.append("judged items %s differ from the checklist items %s"
                            % ([j[0] for j in judged], [r[0] for r in ref]))
        src = cj.sources_by_email(rows)
        cat = {r[0]: r[1] for r in ref}
        items = []
        for item, res, quote in judged:
            if res not in ("pass", "fail"):
                problems.append("%s: Result is %r" % (item, res))
            passages = cj.QUOTE_RE.findall(quote)
            for p in passages:
                q = cj.norm(p.replace("\\|", "|"))
                if not q or not any(q in s for s in src.get(item.split(".")[0], [])):
                    problems.append("%s: passage not found: «%s»" % (item, p[:100]))
            if not passages and ((cat.get(item) == "must_say" and res == "pass")
                                 or (cat.get(item) == "must_not_say" and res == "fail")):
                problems.append("%s: needs at least one passage between « and »" % item)
            items.append({"item": item, "category": cat.get(item), "result": res, "quote": quote})
        result["checklist"] = {"judged_by": "executor claude-opus-5-5 xhigh", "items": items,
                               "pass": sum(1 for i in items if i["result"] == "pass"),
                               "fail": [i["item"] for i in items if i["result"] == "fail"]}
    result["problems"] = problems
    with open(os.path.join(HERE, "%s_results.json" % label), "w", encoding="utf-8") as f:
        json.dump(result, f, ensure_ascii=False, indent=2)
        f.write("\n")
    print("%s run_id %s: emails %s" % (label, run_id, emails))
    for r in (local if isinstance(local, list) else []):
        print("  machine %s: %s" % (r.get("email_id"), ", ".join("%s=%s" % (c, r.get(c)) for c in CHECKS)))
    if "checklist" in result:
        c = result["checklist"]
        print("  checklist: %d items, pass %d, fail %s" % (len(c["items"]), c["pass"], c["fail"] or "none"))
    for p in problems:
        print("PROBLEM:", p)
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
