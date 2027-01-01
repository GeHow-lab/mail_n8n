#!/usr/bin/env python3
"""Judge the pairing_fix executions from saved files only (evidence/pairing_fix/brief.md section 5.5).

usage (from the repo root; Python 3.9, standard library; it never connects to n8n):
  python3 evidence/pairing_fix/compare.py scenario <run dir> --scenario <scenario json> [--answers <answers json>]
  python3 evidence/pairing_fix/compare.py pf4 <run dir of R6> <run dir of R7>

--scenario is required: it names the scenario the run is judged against (the merge rule of docs/contract.md
section 11 is scenario A: --scenario evidence/pairing_fix/scenarios/A.json). It is not taken from run.json.

A run dir holds what pf_n8n.py run saved: before.json and after.json (demo_drafts, demo_run_log, demo_inbox, rows
in the order they were written, system columns left out), requests.jsonl (the fake model's request lines of that
execution) and run.json (execution status, start_run_id = the run id that Start Run put out in that execution,
rounds = the email id each run of Pre-check received, in run order, and node_runs = the number of runs of each
node). A key missing from run.json counts as a failed check, not as an unreadable file.

scenario (PF-2, PF-3; run on R1 it must fail and show what happened, PF-1):
  The expected row of each email is worked out from the scenario file, the answer table and data/*.csv:
  - an email whose body is empty after trimming or longer than 4000 characters never reaches the model: draft
    route escalate, status escalated, empty subject and body, the pre-check reason; log status
    preflight_escalated, the pre-check error text, model empty, tools_used empty, tool_calls [].
  - any other email: its entry in the answer table: draft route, status (pending_approval for reply), subject,
    body and reason; log route, reason, model claude-haiku-5-5, status ok, empty error, tools_used = the tools of
    the entry joined with ";", and tool_calls = 1 item per tool call of the entry with the same tool and input, a
    result and no error, and the result is what the tool really returns for that input: the demo_orders row of
    that order id (its 11 columns), or the faq_ids of that topic in demo_faq.
  Checked: each email has exactly 1 draft row and 1 log row and they hold its own expected values (draft_id =
  run_id + "-" + email_id in both, the same run_id everywhere); demo_inbox has exactly the scenario's emails, each
  processed with this run_id and otherwise unchanged; no extra rows in the 3 tables; in the request log an email
  stopped by the pre-check never appears, and each other email has exactly its requests: round 1 with its tool
  calls (or its final answer when it has none), round 2 with the final answer and tool results that carry the
  right order id or faq ids; no request for an email outside the scenario and no error answer.
  Also checked (each problem line starts with its tag):
  [run-status]     run.json execution_status is "success";
  [rounds]         run.json rounds equals the scenario's emails sorted by received_at, then email_id;
  [before-inbox]   before.json demo_inbox equals the scenario file's rows, row by row and column by column (and
                   demo_drafts and demo_run_log were empty, checked above);
  [run-id]         run.json start_run_id is a non-empty string, and "this run_id" above is that value: every
                   draft and log row of the scenario's emails carries it, its draft_id starts with it, and every
                   demo_inbox row of the scenario's emails carries it;
  [inbox-columns]  each demo_inbox row after the run has exactly the columns of its row in the scenario file;
  [row-columns]    each demo_drafts and demo_run_log row of the scenario's emails has exactly the columns of its
                   table, no more and no fewer (docs/contract.md sections 6.5 and 4; DRAFT_COLUMNS, LOG_COLUMNS);
  [node-runs]      run.json node_runs of lookup_order, search_faq and Claude Model equal the counts the answer
                   table gives for this scenario (1 run per tool call; 2 model calls for an email with tool calls,
                   1 without, 0 for an email stopped by the pre-check), and requests.jsonl has as many lines as
                   Claude Model has runs.
  It prints, per email, whose expected content each of its rows carries, then the problems.
pf4 (PF-4): demo_drafts and demo_run_log of the 2 runs line by line in write order, demo_inbox by email_id. Not
  compared: system columns (already left out), run_id (in draft_id it is replaced by a placeholder and then
  compared), created_at, logged_at, duration_ms. Every other column is compared, and the 2 rows must have the same
  set of columns (a missing column and a column holding null are not the same). The tool calls in the request
  logs must also be the same for each email (round, answer kind, tools and inputs).
  Also: in both runs before.json demo_inbox equals scenarios/inbox_20.json row by row and column by column; after
  the run each of the 3 tables has 20 rows and each of the 20 email ids of inbox_20.json once; run.json
  execution_status is "success" in both.
Exit 0: pass; 1: fail; 2: a file cannot be read.
"""
import csv
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
WORKFLOW = os.path.join(ROOT, "workflows", "01_triage_and_draft.json")
PRECHECK_REASON = "The email did not pass the pre-check, so the model was not called and a person must handle it."
MODEL = "claude-haiku-5-5"
ORDER_COLUMNS = ["order_id", "customer_name", "customer_email", "order_date", "status", "items", "total_usd",
                 "tracking_number", "shipped_on", "estimated_delivery", "delivered_on"]
DRAFT_KEYS = ["route", "status", "draft_subject", "draft_body", "reason", "reviewed_at", "review_note"]
LOG_KEYS = ["event", "route", "tools_used", "reason", "model", "status", "error_message", "decision", "note"]
# the columns of the 2 tables (docs/contract.md section 6.5 and section 4; the same as pf_n8n.py TABLES)
DRAFT_COLUMNS = ["draft_id", "run_id", "email_id", "route", "status", "draft_subject", "draft_body", "reason",
                 "created_at", "reviewed_at", "review_note"]
LOG_COLUMNS = ["run_id", "logged_at", "event", "email_id", "draft_id", "route", "tools_used", "reason", "model",
               "duration_ms", "status", "error_message", "decision", "note", "tool_calls"]


def load(path):
    return json.load(open(path, encoding="utf-8"))


def requests(run_dir):
    out = []
    for line in open(os.path.join(run_dir, "requests.jsonl"), encoding="utf-8"):
        if line.strip():
            out.append(json.loads(line))
    return out


def orders():
    out = {}
    for r in csv.DictReader(open(os.path.join(ROOT, "data", "demo_orders.csv"), encoding="utf-8", newline="")):
        r = dict(r)
        r["total_usd"] = float(r["total_usd"])
        out[r["order_id"]] = r
    return out


def faq_ids_by_topic():
    out = {}
    for r in csv.DictReader(open(os.path.join(ROOT, "data", "demo_faq.csv"), encoding="utf-8", newline="")):
        out.setdefault(r["topic"], []).append(r["faq_id"])
    return out


def precheck_error(body):
    if body.strip() == "":
        return "Pre-check failed: the body is empty after trimming whitespace."
    if len(body) > 4000:  # Python len counts code points; the test bodies are ASCII, so it equals JS length here
        return "Pre-check failed: the body is %d characters long, over the 4000-character limit." % len(body)
    return ""


def expected_rows(scen_rows, answers):
    """{email_id: {"precheck": bool, "draft": {...}, "log": {...}, "calls": [...]}}"""
    exp = {}
    for r in scen_rows:
        eid = r["email_id"]
        err = precheck_error(r["body"])
        if err:
            exp[eid] = {"precheck": True, "calls": [],
                        "draft": {"route": "escalate", "status": "escalated", "draft_subject": "", "draft_body": "",
                                  "reason": PRECHECK_REASON, "reviewed_at": "", "review_note": ""},
                        "log": {"event": "triage", "route": "escalate", "tools_used": "", "reason": PRECHECK_REASON,
                                "model": "", "status": "preflight_escalated", "error_message": err, "decision": "",
                                "note": ""}}
            continue
        a = answers.get(eid)
        if a is None:
            raise SystemExit("email %s passes the pre-check but has no entry in the answer table" % eid)
        f = a["final"]
        reply = f["route"] == "reply"
        calls = a["tool_calls"]
        exp[eid] = {"precheck": False, "calls": calls,
                    "draft": {"route": f["route"], "status": "pending_approval" if reply else "escalated",
                              "draft_subject": f["draft_subject"] if reply else "",
                              "draft_body": f["draft_body"] if reply else "", "reason": f["reason"],
                              "reviewed_at": "", "review_note": ""},
                    "log": {"event": "triage", "route": f["route"], "tools_used": ";".join(c["tool"] for c in calls),
                            "reason": f["reason"], "model": MODEL, "status": "ok", "error_message": "",
                            "decision": "", "note": ""}}
    return exp


def tool_calls_problems(eid, text, calls, ords, faqs):
    out = []
    try:
        got = json.loads(text)
    except ValueError:
        return ["%s log: tool_calls is not JSON" % eid]
    if not isinstance(got, list) or len(got) != len(calls):
        return ["%s log: tool_calls has %s items, expected %d" % (eid, len(got) if isinstance(got, list) else "?",
                                                                   len(calls))]
    for i, (g, c) in enumerate(zip(got, calls)):
        where = "%s log: tool_calls[%d]" % (eid, i)
        if g.get("tool") != c["tool"] or g.get("input") != c["input"]:
            out.append("%s is %s %s, expected %s %s" % (where, g.get("tool"), json.dumps(g.get("input")), c["tool"],
                                                      json.dumps(c["input"])))
            continue
        if "error" in g or "result" not in g:
            out.append("%s has no result (error: %s)" % (where, g.get("error")))
            continue
        if c["tool"] == "lookup_order":
            oid = c["input"].get("order_id")
            want = [{k: ords[oid][k] for k in ORDER_COLUMNS}] if oid in ords else []
            if not want:
                out.append("%s: order %s is not in data/demo_orders.csv; this test expects rows" % (where, oid))
            elif g["result"] != want:
                out.append("%s: result is not the demo_orders row of %s" % (where, oid))
        elif c["tool"] == "search_faq":
            want = faqs.get(c["input"].get("topic"), [])
            if not want or g["result"] != want:
                out.append("%s: result %s, expected the faq_ids of topic %s: %s"
                           % (where, g["result"], c["input"].get("topic"), want))
    return out


def whose(row, exp, keys):
    """email ids whose expected values (keys) this row carries"""
    return [e for e, x in exp.items() if all(row.get(k) == x[keys[0]][k] for k in keys[1])]


def scenario(run_dir, scen_path, answers_path=None):
    run = load(os.path.join(run_dir, "run.json"))
    scen = load(scen_path)
    answers = load(answers_path or os.path.join(HERE, "answers_4.json"))["answers"]
    after = load(os.path.join(run_dir, "after.json"))
    before = load(os.path.join(run_dir, "before.json"))
    reqs = requests(run_dir)
    wf_text = open(WORKFLOW, encoding="utf-8").read()
    problems = []
    if PRECHECK_REASON not in wf_text or ('"value": "%s"' % MODEL) not in wf_text:
        problems.append("the pre-check reason or the model id of this script is not in workflows/01_triage_and_draft.json")
    ords, faqs = orders(), faq_ids_by_topic()
    exp = expected_rows(scen["rows"], answers)
    ids = [r["email_id"] for r in scen["rows"]]
    drafts, logs, inbox = after["demo_drafts"], after["demo_run_log"], after["demo_inbox"]
    # the state before
    if before["demo_drafts"] or before["demo_run_log"]:
        problems.append("before the run demo_drafts or demo_run_log was not empty")
    if sorted(r["email_id"] for r in before["demo_inbox"]) != sorted(ids) or any(
            r["status"] != "pending" or r["run_id"] != "" for r in before["demo_inbox"]):
        problems.append("before the run demo_inbox did not hold exactly the scenario's emails, pending, without run_id")
    if run.get("execution_status") != "success":
        problems.append("[run-status] run.json: execution_status is %r, expected 'success'" % run.get("execution_status"))
    want_rounds = [r["email_id"] for r in sorted(scen["rows"], key=lambda r: (r["received_at"], r["email_id"]))]
    if "rounds" not in run:
        problems.append("[rounds] run.json has no rounds")
    elif run["rounds"] != want_rounds:
        problems.append("[rounds] Pre-check received %s, expected %s" % (run["rounds"], want_rounds))
    if before["demo_inbox"] != scen["rows"]:
        problems.append("[before-inbox] demo_inbox before the run is not the scenario file's rows, row by row and "
                        "column by column")
    # one run id
    run_ids = sorted({r["run_id"] for r in drafts + logs} | {r["run_id"] for r in inbox if r["status"] == "processed"})
    if len(run_ids) != 1:
        problems.append("the rows carry %d different run_ids: %s" % (len(run_ids), run_ids))
    run_id = run.get("start_run_id")
    if not isinstance(run_id, str) or not run_id:
        problems.append("[run-id] run.json: start_run_id is missing or empty (%r)" % (run_id,))
        run_id = None
    # per email: what the rows hold
    draft_sig = ("draft", DRAFT_KEYS)
    log_sig = ("log", LOG_KEYS)
    print("run %s, scenario %s, order %s" % (run.get("label"), scen.get("scenario"), " ".join(ids)))
    print("| email | draft rows: whose content | log rows: whose content | demo_inbox |")
    print("|---|---|---|---|")
    for eid in ids:
        ds = [r for r in drafts if r["email_id"] == eid]
        ls = [r for r in logs if r["email_id"] == eid]
        ins = [r for r in inbox if r["email_id"] == eid]
        dcell = ", ".join("content of %s" % ("/".join(whose(r, exp, draft_sig)) or "no scenario email") for r in ds) or "none"
        lcell = ", ".join("content of %s" % ("/".join(whose(r, exp, log_sig)) or "no scenario email") for r in ls) or "none"
        icell = ", ".join("%s%s" % (r["status"], "" if r["run_id"] in ("", run_id) else " (other run_id)") for r in ins) or "missing"
        print("| %s | %s | %s | %s |" % (eid, dcell, lcell, icell))
        x = exp[eid]
        if len(ds) != 1:
            problems.append("%s: %d draft rows, expected 1" % (eid, len(ds)))
        if len(ls) != 1:
            problems.append("%s: %d log rows, expected 1" % (eid, len(ls)))
        for r in ds:
            for k in DRAFT_KEYS:
                if r.get(k) != x["draft"][k]:
                    problems.append("%s draft: %s is not its own (%r)" % (eid, k, str(r.get(k))[:60]))
            if r.get("run_id") != run_id or r.get("draft_id") != "%s-%s" % (run_id, eid):
                problems.append("[run-id] %s draft: run_id or draft_id does not carry start_run_id" % eid)
            if not r.get("created_at"):
                problems.append("%s draft: created_at is empty" % eid)
            if set(r) != set(DRAFT_COLUMNS):
                problems.append("[row-columns] %s draft: columns %s, expected %s" % (eid, sorted(r), sorted(DRAFT_COLUMNS)))
        for r in ls:
            for k in LOG_KEYS:
                if r.get(k) != x["log"][k]:
                    problems.append("%s log: %s is not its own (%r)" % (eid, k, str(r.get(k))[:60]))
            if r.get("run_id") != run_id or r.get("draft_id") != "%s-%s" % (run_id, eid):
                problems.append("[run-id] %s log: run_id or draft_id does not carry start_run_id" % eid)
            if not r.get("logged_at"):
                problems.append("%s log: logged_at is empty" % eid)
            if set(r) != set(LOG_COLUMNS):
                problems.append("[row-columns] %s log: columns %s, expected %s" % (eid, sorted(r), sorted(LOG_COLUMNS)))
            if x["precheck"]:
                if r.get("tool_calls") != "[]":
                    problems.append("%s log: tool_calls is %r, expected []" % (eid, r.get("tool_calls")[:60]))
            else:
                problems += tool_calls_problems(eid, r.get("tool_calls", ""), x["calls"], ords, faqs)
        if len(ins) != 1:
            problems.append("%s: %d demo_inbox rows, expected 1" % (eid, len(ins)))
        for r in ins:
            if r["status"] != "processed" or r["run_id"] != run_id:
                problems.append("%s inbox: status %s, run_id %s; expected processed with this run's run_id"
                                % (eid, r["status"], "this run's" if r["run_id"] == run_id else repr(r["run_id"])))
            b = [y for y in before["demo_inbox"] if y["email_id"] == eid]
            if b and any(r[k] != b[0].get(k) for k in r if k not in ("status", "run_id")):
                problems.append("%s inbox: a column other than status and run_id changed" % eid)
            srow = [y for y in scen["rows"] if y["email_id"] == eid]
            if srow and set(r) != set(srow[0]):
                problems.append("[inbox-columns] %s inbox: columns %s, expected %s"
                                % (eid, sorted(r), sorted(srow[0])))
    for name, rows in (("demo_drafts", drafts), ("demo_run_log", logs), ("demo_inbox", inbox)):
        extra = [r.get("email_id") for r in rows if r.get("email_id") not in ids]
        if extra:
            problems.append("%s has rows for emails outside the scenario: %s" % (name, extra))
    # request log
    print("fake model requests: %d" % len(reqs))
    for r in reqs:
        if r.get("answer") == "error":
            problems.append("request %s: the fake model answered with an error (%s)" % (r.get("seq"), r.get("error")))
        if r.get("email_id") not in ids:
            problems.append("request %s: email_id %s is not in the scenario" % (r.get("seq"), r.get("email_id")))
    for eid in ids:
        mine = [r for r in reqs if r.get("email_id") == eid]
        x = exp[eid]
        shape = [(r.get("round"), r.get("answer"), r.get("tool_calls")) for r in mine]
        print("  %s: %s" % (eid, "; ".join("round %s %s%s" % (a, b, (" " + json.dumps(c)) if c else "")
                                          for a, b, c in shape) or "no request"))
        if x["precheck"]:
            if mine:
                problems.append("%s reached the fake model %d time(s); it must never reach it" % (eid, len(mine)))
            continue
        calls = [{"tool": c["tool"], "input": c["input"]} for c in x["calls"]]
        want = ([(1, "tool_call", calls), (2, "final", None)] if calls else [(1, "final", None)])
        if shape != want:
            problems.append("%s: requests %s, expected %s" % (eid, shape, want))
            continue
        if calls:
            got = mine[1].get("tool_results_received") or []
            if len(got) != len(calls):
                problems.append("%s: round 2 carried %d tool results, expected %d" % (eid, len(got), len(calls)))
            for g, c in zip(got, calls):
                d = g.get("digest") or {}
                if g.get("tool") != c["tool"] or d.get("is_error") or d.get("errors"):
                    problems.append("%s: tool result for %s is missing or an error" % (eid, c["tool"]))
                elif c["tool"] == "lookup_order" and d.get("order_ids") != [c["input"]["order_id"]]:
                    problems.append("%s: lookup_order result carried %s" % (eid, d.get("order_ids")))
                elif c["tool"] == "search_faq" and d.get("faq_ids") != faqs.get(c["input"]["topic"]):
                    problems.append("%s: search_faq result carried %s" % (eid, d.get("faq_ids")))
    # node runs
    want_runs = {"lookup_order": 0, "search_faq": 0, "Claude Model": 0}
    for eid in ids:
        x = exp[eid]
        if x["precheck"]:
            continue
        want_runs["Claude Model"] += 2 if x["calls"] else 1
        for c in x["calls"]:
            want_runs[c["tool"]] = want_runs.get(c["tool"], 0) + 1
    nr = run.get("node_runs")
    if not isinstance(nr, dict):
        problems.append("[node-runs] run.json has no node_runs")
    else:
        for k in sorted(want_runs):
            if nr.get(k, 0) != want_runs[k]:
                problems.append("[node-runs] %s ran %s time(s), expected %d" % (k, nr.get(k, 0), want_runs[k]))
        if len(reqs) != nr.get("Claude Model", 0):
            problems.append("[node-runs] requests.jsonl has %d lines, Claude Model ran %s time(s)"
                            % (len(reqs), nr.get("Claude Model", 0)))
    print("rows: demo_drafts %d, demo_run_log %d, demo_inbox %d (scenario emails: %d)"
          % (len(drafts), len(logs), len(inbox), len(ids)))
    for p in problems:
        print("PROBLEM " + p)
    print("problems: %d; result: %s" % (len(problems), "PASS" if not problems else "FAIL"))
    return 1 if problems else 0


def norm(rows, run_id, drop):
    out = []
    for r in rows:
        r2 = {k: v for k, v in r.items() if k not in drop}
        if "draft_id" in r2 and run_id and r2["draft_id"].startswith(run_id + "-"):
            r2["draft_id"] = "<run_id>" + r2["draft_id"][len(run_id):]
        out.append(r2)
    return out


def pf4(dir6, dir7):
    problems = []
    a6, a7 = load(os.path.join(dir6, "after.json")), load(os.path.join(dir7, "after.json"))
    inbox20 = load(os.path.join(HERE, "scenarios", "inbox_20.json"))["rows"]
    ids20 = sorted(r["email_id"] for r in inbox20)
    for label, d, a in (("first", dir6, a6), ("second", dir7, a7)):
        run = load(os.path.join(d, "run.json"))
        if run.get("execution_status") != "success":
            problems.append("%s run: execution_status is %r, expected 'success'" % (label, run.get("execution_status")))
        if load(os.path.join(d, "before.json"))["demo_inbox"] != inbox20:
            problems.append("%s run: demo_inbox before the run is not scenarios/inbox_20.json, row by row and column "
                            "by column" % label)
        for name in ("demo_drafts", "demo_run_log", "demo_inbox"):
            got = sorted(r.get("email_id") for r in a[name])
            if len(a[name]) != 20 or got != ids20:
                problems.append("%s run: %s has %d rows; each of the 20 email ids once: %s"
                                % (label, name, len(a[name]), "yes" if got == ids20 else "no"))
    ids6 = {r["run_id"] for r in a6["demo_drafts"] + a6["demo_run_log"]}
    ids7 = {r["run_id"] for r in a7["demo_drafts"] + a7["demo_run_log"]}
    if len(ids6) != 1 or len(ids7) != 1:
        problems.append("each run must carry 1 run_id: %d and %d found" % (len(ids6), len(ids7)))
    r6, r7 = (sorted(ids6) or [None])[0], (sorted(ids7) or [None])[0]
    drop_d = {"run_id", "created_at"}
    drop_l = {"run_id", "logged_at", "duration_ms"}
    for name, drop in (("demo_drafts", drop_d), ("demo_run_log", drop_l)):
        x, y = norm(a6[name], r6, drop), norm(a7[name], r7, drop)
        print("%s: %d rows and %d rows" % (name, len(x), len(y)))
        if len(x) != len(y):
            problems.append("%s: %d rows and %d rows" % (name, len(x), len(y)))
        for i, (p, q) in enumerate(zip(x, y)):
            for k in sorted(set(p) | set(q)):
                if (k in p) != (k in q):
                    problems.append("%s row %d (%s / %s): column %s is only in the %s run" % (
                        name, i + 1, p.get("email_id"), q.get("email_id"), k, "first" if k in p else "second"))
                elif p[k] != q[k]:
                    problems.append("%s row %d (%s / %s): column %s differs" % (name, i + 1, p.get("email_id"),
                                                                              q.get("email_id"), k))
    i6 = {r["email_id"]: r for r in a6["demo_inbox"]}
    i7 = {r["email_id"]: r for r in a7["demo_inbox"]}
    print("demo_inbox: %d rows and %d rows" % (len(i6), len(i7)))
    if sorted(i6) != sorted(i7) or len(i6) != len(a6["demo_inbox"]) or len(i7) != len(a7["demo_inbox"]):
        problems.append("demo_inbox: the email_ids differ or repeat")
    for e in sorted(set(i6) & set(i7)):
        for k in sorted(set(i6[e]) | set(i7[e])):
            if (k in i6[e]) != (k in i7[e]):
                problems.append("demo_inbox %s: column %s is only in the %s run" % (e, k, "first" if k in i6[e] else "second"))
            elif k != "run_id" and i6[e][k] != i7[e][k]:
                problems.append("demo_inbox %s: column %s differs" % (e, k))

    def calls(run_dir):
        out = {}
        for r in requests(run_dir):
            out.setdefault(r.get("email_id"), []).append((r.get("round"), r.get("answer"), r.get("tool_calls")))
        return out

    c6, c7 = calls(dir6), calls(dir7)
    print("fake model requests: %d and %d, emails %d and %d" % (sum(map(len, c6.values())), sum(map(len, c7.values())),
                                                             len(c6), len(c7)))
    for e in sorted(set(c6) | set(c7), key=str):
        if c6.get(e) != c7.get(e):
            problems.append("requests of %s differ: %s / %s" % (e, c6.get(e), c7.get(e)))
    for p in problems:
        print("PROBLEM " + p)
    print("problems: %d; result: %s" % (len(problems), "PASS" if not problems else "FAIL"))
    return 1 if problems else 0


def main():
    args = sys.argv[1:]
    try:
        if args and args[0] == "scenario" and len(args) >= 2:
            opts = dict(zip(args[2::2], args[3::2]))
            if not opts.get("--scenario") or set(opts) - {"--scenario", "--answers"} or len(args) % 2:
                print("scenario mode needs --scenario <scenario json> (and optionally --answers <answers json>)")
                return 2
            return scenario(args[1], opts["--scenario"], opts.get("--answers"))
        if args and args[0] == "pf4" and len(args) == 3:
            return pf4(args[1], args[2])
    except (OSError, ValueError, KeyError) as e:
        print("cannot read: %s" % e)
        return 2
    print(__doc__)
    return 2


if __name__ == "__main__":
    sys.exit(main())
