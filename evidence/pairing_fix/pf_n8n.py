#!/usr/bin/env python3
"""Drive the temporary n8n of the pairing_fix test (evidence/pairing_fix/brief.md sections 4 and 5).

usage (from the repo root; Python 3.9, standard library; docker CLI for the fake-model and run steps):
  python3 evidence/pairing_fix/pf_n8n.py setup-tables
  python3 evidence/pairing_fix/pf_n8n.py credential
  python3 evidence/pairing_fix/pf_n8n.py fake-model-start
  python3 evidence/pairing_fix/pf_n8n.py import --label before|after --copy <test copy json> --report <md file>
  python3 evidence/pairing_fix/pf_n8n.py readback --label before|after --copy <test copy json> --report <md file>
  python3 evidence/pairing_fix/pf_n8n.py run --label R1 --workflow before|after --emails <scenario json> --out <dir>
  python3 evidence/pairing_fix/pf_n8n.py table-counts
  python3 evidence/pairing_fix/pf_n8n.py backfill-run-facts --record R1 --run-json <run.json>

Settings come from the environment, never from this file:
  N8N_URL               base address of the temporary n8n, for example http://127.0.0.1:<port>
  N8N_API_KEY           API key of the temporary n8n (public API: tables, credentials, workflow and execution reads)
  N8N_OWNER_EMAIL       owner login of the temporary n8n (the internal REST API: workflow create and manual run)
  N8N_OWNER_PASSWORD
  N8N_CONTAINER         name of the temporary container (default n8n-pairing-test); only used with docker exec/cp
  FAKE_MODEL_PORT       port the fake model listens on inside the container (credential and fake-model-start)
  FAKE_API_KEY          an obviously fake key, put into the credential (credential only)
  PF_STATE              local file for workflow ids and execution ids (default .local/pairing_fix/state.json);
                        it holds instance ids and must stay out of the repository.

What each command writes:
  setup-tables      creates the 7 demo tables of docs/contract.md sections 4 and 6 and loads demo_orders,
                    demo_faq and demo_expected from data/*.csv. Stops if a table of that name already exists.
  credential        creates 1 Anthropic credential "Fake Anthropic (pairing test)": fake key, Base URL = the fake
                    model inside the container.
  fake-model-start  copies fake_model.js and the 2 answer tables into the container and starts the fake model there
                    (docker exec -d), listening on 127.0.0.1 inside the container only.
  import            creates 1 workflow from a test copy (internal REST API, as the editor's save does) and runs the
                    readback check.
  readback          reads the workflow back (public API) and compares node names, types, versions, parameters,
                    positions and all connections with the test copy; writes the result to --report.
  run               empties demo_drafts and demo_run_log, empties demo_inbox and adds the scenario's rows, checks
                    demo_orders (30 rows) and demo_faq (12 rows), saves the 3 written tables, starts 1 manual
                    execution (from the trigger Run Triage), waits for it, saves the 3 tables again, the fake
                    model's request lines of this execution and the number of runs of each node. The raw execution
                    record goes to executions/ next to the PF_STATE file (not the repository). run.json also gets
                    start_run_id and rounds (see run_facts).
  backfill-run-facts  reads 1 raw execution record saved by run (executions/<record>.json next to PF_STATE) and adds
                    start_run_id and rounds to an existing run.json, right after execution_error; no other key
                    changes. Reads only local files; does not connect to n8n.
"""
import argparse
import csv
import datetime
import http.cookiejar
import json
import os
import subprocess
import sys
import time
import urllib.error
import urllib.parse
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
CONTAINER = os.environ.get("N8N_CONTAINER", "n8n-pairing-test")
STATE = os.environ.get("PF_STATE", os.path.join(ROOT, ".local", "pairing_fix", "state.json"))
LOCAL_DIR = os.path.dirname(STATE)
CRED_NAME = "Fake Anthropic (pairing test)"
IN_CONTAINER = "/home/node/pairing"
SYSTEM_COLS = ("id", "createdAt", "updatedAt")

S = "string"
TABLES = [
    ("demo_inbox", [("email_id", S), ("from_email", S), ("from_name", S), ("subject", S), ("body", S),
                    ("received_at", S), ("status", S), ("run_id", S)]),
    ("demo_expected", [("email_id", S), ("category", S), ("order_id", S), ("order_fact_columns", S),
                       ("expected_route", S), ("required_tools", S), ("must_include", S), ("must_not_include", S),
                       ("rationale", S)]),
    ("demo_orders", [("order_id", S), ("customer_name", S), ("customer_email", S), ("order_date", S), ("status", S),
                     ("items", S), ("total_usd", "number"), ("tracking_number", S), ("shipped_on", S),
                     ("estimated_delivery", S), ("delivered_on", S)]),
    ("demo_faq", [("faq_id", S), ("topic", S), ("question", S), ("answer", S)]),
    ("demo_drafts", [("draft_id", S), ("run_id", S), ("email_id", S), ("route", S), ("status", S),
                     ("draft_subject", S), ("draft_body", S), ("reason", S), ("created_at", S), ("reviewed_at", S),
                     ("review_note", S)]),
    ("demo_run_log", [("run_id", S), ("logged_at", S), ("event", S), ("email_id", S), ("draft_id", S), ("route", S),
                      ("tools_used", S), ("reason", S), ("model", S), ("duration_ms", "number"), ("status", S),
                      ("error_message", S), ("decision", S), ("note", S), ("tool_calls", S)]),
    ("demo_test_results", [("run_id", S), ("scored_at", S), ("email_id", S), ("category", S), ("expected_route", S),
                           ("actual_route", S), ("route_pass", "boolean"), ("required_tools", S),
                           ("actual_tools", S), ("tools_pass", "boolean"), ("include_pass", "boolean"),
                           ("include_missing", S), ("exclude_pass", "boolean"), ("exclude_hits", S),
                           ("overall_pass", "boolean")]),
]
FILLED_FROM_CSV = ("demo_orders", "demo_faq", "demo_expected")
WRITTEN = ("demo_drafts", "demo_run_log", "demo_inbox")


def now():
    return datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def env(name):
    v = os.environ.get(name)
    if not v:
        sys.exit("environment variable %s is not set" % name)
    return v


class N8n:
    def __init__(self):
        self.url = env("N8N_URL").rstrip("/")
        self.key = env("N8N_API_KEY")
        # 1 login session kept in a local file: n8n limits how often /rest/login may be called
        self.jar = http.cookiejar.LWPCookieJar(os.path.join(LOCAL_DIR, "rest_session.txt"))
        if os.path.exists(self.jar.filename):
            self.jar.load(ignore_discard=True)
        self.opener = urllib.request.build_opener(urllib.request.HTTPCookieProcessor(self.jar))

    def _call(self, method, path, body=None, headers=None, allow_401=False):
        data = None if body is None else json.dumps(body).encode("utf-8")
        req = urllib.request.Request(self.url + path, data=data, method=method)
        req.add_header("Accept", "application/json")
        if data is not None:
            req.add_header("Content-Type", "application/json")
        for k, v in (headers or {}).items():
            req.add_header(k, v)
        try:
            with self.opener.open(req, timeout=120) as r:
                raw = r.read().decode("utf-8")
        except urllib.error.HTTPError as e:
            if allow_401 and e.code == 401:
                return "401"
            raise SystemExit("%s %s -> HTTP %d: %s" % (method, path.split("?")[0], e.code, e.read().decode("utf-8")[:500]))
        return json.loads(raw) if raw else None

    def api(self, method, path, body=None):
        return self._call(method, "/api/v1" + path, body, {"X-N8N-API-KEY": self.key})

    def rest(self, method, path, body=None):
        r = self._call(method, "/rest" + path, body, allow_401=True)
        if r != "401":
            return r
        self._call("POST", "/rest/login", {"emailOrLdapLoginId": env("N8N_OWNER_EMAIL"),
                                           "password": env("N8N_OWNER_PASSWORD")})
        os.makedirs(LOCAL_DIR, exist_ok=True)
        self.jar.save(ignore_discard=True)
        os.chmod(self.jar.filename, 0o600)
        return self._call(method, "/rest" + path, body)

    def tables(self):
        out = {}
        cursor = None
        while True:
            q = "?limit=100" + ("&cursor=" + urllib.parse.quote(cursor) if cursor else "")
            r = self.api("GET", "/data-tables" + q)
            for t in r["data"]:
                out[t["name"]] = t
            cursor = r.get("nextCursor")
            if not cursor:
                return out

    def rows(self, table_id):
        out = []
        cursor = None
        while True:
            q = "?limit=250&sortBy=" + urllib.parse.quote("id:asc") + (
                "&cursor=" + urllib.parse.quote(cursor) if cursor else "")
            r = self.api("GET", "/data-tables/%s/rows%s" % (table_id, q))
            out.extend(r["data"])
            cursor = r.get("nextCursor")
            if not cursor:
                return out


def load_state():
    return json.load(open(STATE, encoding="utf-8")) if os.path.exists(STATE) else {}


def save_state(st):
    os.makedirs(LOCAL_DIR, exist_ok=True)
    tmp = STATE + ".tmp"
    with open(tmp, "w", encoding="utf-8") as f:
        json.dump(st, f, indent=2)
    os.replace(tmp, STATE)


def ops(line):
    """Append 1 line to the local operations log (times and names only)."""
    os.makedirs(LOCAL_DIR, exist_ok=True)
    with open(os.path.join(LOCAL_DIR, "ops_log.md"), "a", encoding="utf-8") as f:
        f.write("- %s %s\n" % (now(), line))


def csv_rows(name, cols):
    rows = list(csv.DictReader(open(os.path.join(ROOT, "data", name + ".csv"), encoding="utf-8", newline="")))
    header = list(rows[0].keys())
    if header != [c for c, _ in cols]:
        sys.exit("data/%s.csv header %s differs from the contract columns %s" % (name, header, [c for c, _ in cols]))
    types = dict(cols)
    out = []
    for r in rows:
        out.append({c: (float(v) if types[c] == "number" else v) for c, v in r.items()})
    return out


def cmd_setup_tables(a):
    n = N8n()
    existing = n.tables()
    clash = [t for t, _ in TABLES if t in existing]
    if clash:
        sys.exit("tables already exist: %s" % clash)
    for name, cols in TABLES:
        t = n.api("POST", "/data-tables", {"name": name, "columns": [{"name": c, "type": ty} for c, ty in cols]})
        ops("public API POST /data-tables name=%s (%d columns)" % (name, len(cols)))
        got = [(c["name"], c["type"]) for c in sorted(t["columns"], key=lambda c: c["index"])]
        if got != list(cols):
            sys.exit("table %s was created with columns %s" % (name, got))
        if name in FILLED_FROM_CSV:
            rows = csv_rows(name, cols)
            r = n.api("POST", "/data-tables/%s/rows" % t["id"], {"data": rows, "returnType": "count"})
            ops("public API POST /data-tables/<%s>/rows (%d rows from data/%s.csv)" % (name, len(rows), name))
            print("%s: created, %d rows added (%s)" % (name, len(rows), json.dumps(r)))
        else:
            print("%s: created, empty" % name)


def cmd_table_counts(a):
    n = N8n()
    for name, t in sorted(n.tables().items()):
        print("%s: %d rows; columns %s" % (name, len(n.rows(t["id"])),
                                          [(c["name"], c["type"]) for c in sorted(t["columns"], key=lambda c: c["index"])]))


def cmd_credential(a):
    n = N8n()
    r = n.api("POST", "/credentials", {"name": CRED_NAME, "type": "anthropicApi",
                                       "data": {"apiKey": env("FAKE_API_KEY"),
                                                "url": "http://127.0.0.1:%s" % env("FAKE_MODEL_PORT"),
                                                "header": False}})
    st = load_state()
    st["credential_id"] = r["id"]
    save_state(st)
    ops("public API POST /credentials name=%r type=anthropicApi (fake key, Base URL = fake model in the container)"
        % CRED_NAME)
    print("credential %r created" % CRED_NAME)


def docker(*args, check=True):
    return subprocess.run(["docker"] + list(args), capture_output=True, text=True, check=check)


def cmd_fake_model_start(a):
    docker("exec", CONTAINER, "mkdir", "-p", IN_CONTAINER)
    for f in ("fake_model.js", "answers_4.json", "answers_20.json"):
        docker("cp", os.path.join(HERE, f), "%s:%s/%s" % (CONTAINER, IN_CONTAINER, f))
    port = env("FAKE_MODEL_PORT")
    docker("exec", "-d", CONTAINER, "node", IN_CONTAINER + "/fake_model.js", "--host", "127.0.0.1", "--port", port,
           "--answers", IN_CONTAINER + "/answers_4.json," + IN_CONTAINER + "/answers_20.json",
           "--log", IN_CONTAINER + "/requests.jsonl")
    ops("docker exec -d %s node fake_model.js (port %s inside the container, 127.0.0.1 only)" % (CONTAINER, port))
    time.sleep(1.5)
    print(docker("exec", CONTAINER, "tail", "-n", "1", IN_CONTAINER + "/requests.jsonl").stdout.strip())


def fake_log_lines():
    r = docker("exec", CONTAINER, "cat", IN_CONTAINER + "/requests.jsonl", check=False)
    return [l for l in r.stdout.split("\n") if l.strip()]


def node_view(w):
    nodes = {}
    for nd in w["nodes"]:
        nodes[nd["name"]] = {"type": nd["type"], "typeVersion": nd.get("typeVersion"), "parameters": nd.get("parameters"),
                             "position": nd.get("position")}
    return nodes


def readback_report(copy, got, label):
    want_nodes, got_nodes = node_view(copy), node_view(got)
    problems = []
    if set(want_nodes) != set(got_nodes):
        problems.append("node names differ: only in copy %s, only in n8n %s"
                        % (sorted(set(want_nodes) - set(got_nodes)), sorted(set(got_nodes) - set(want_nodes))))
    for name in sorted(set(want_nodes) & set(got_nodes)):
        for k in ("type", "typeVersion", "parameters", "position"):
            if want_nodes[name][k] != got_nodes[name][k]:
                problems.append("node %s: %s differs" % (name, k))
    if copy["connections"] != got["connections"]:
        problems.append("connections differ")
    cred = [nd.get("credentials") for nd in got["nodes"] if nd["name"] == "Claude Model"]
    cred_name = cred[0]["anthropicApi"]["name"] if cred and cred[0] and "anthropicApi" in cred[0] else None
    cred_id = cred[0]["anthropicApi"].get("id") if cred_name is not None else None
    if cred_id is None or cred_id != load_state().get("credential_id"):
        problems.append("Claude Model credential did not resolve to the credential made by the credential command")
    lines = ["### Read back from n8n: %s" % label, "",
             "- nodes in the test copy: %d; nodes read back: %d" % (len(want_nodes), len(got_nodes)),
             "- compared for every node: name, type, typeVersion, parameters, position; and the whole connections object",
             "- `Claude Model` credential read back: type `anthropicApi`, name %r; it resolved to the credential made by "
             "the `credential` command: %s (ids compared, not written here)"
             % (cred_name, "yes" if cred_id is not None and cred_id == load_state().get("credential_id") else "no"),
             "- problems: %d" % len(problems)]
    lines += ["  - " + p for p in problems]
    return "\n".join(lines) + "\n", problems


def cmd_import(a):
    n = N8n()
    copy = json.load(open(a.copy, encoding="utf-8"))
    st = load_state()
    if a.label in st.get("workflows", {}):
        sys.exit("a workflow with label %s was already imported" % a.label)
    r = n.rest("POST", "/workflows", copy)
    data = r.get("data", r)
    st.setdefault("workflows", {})[a.label] = data["id"]
    save_state(st)
    ops("REST POST /rest/workflows name=%r from %s (not published, active false)" % (copy["name"], os.path.basename(a.copy)))
    print("imported %r as label %s" % (copy["name"], a.label))
    return cmd_readback(a)


def cmd_readback(a):
    n = N8n()
    copy = json.load(open(a.copy, encoding="utf-8"))
    wid = load_state()["workflows"][a.label]
    got = n.api("GET", "/workflows/%s" % wid)
    text, problems = readback_report(copy, got, a.label)
    text += "- read at %s; active: %s\n" % (now(), got.get("active"))
    with open(a.report, "a", encoding="utf-8") as f:
        f.write(text + "\n")
    print(text)
    return 1 if problems else 0


def strip(rows):
    return [{k: v for k, v in r.items() if k not in SYSTEM_COLS} for r in rows]


def snapshot(n, tables):
    return {name: strip(n.rows(tables[name]["id"])) for name in WRITTEN}


def run_facts(full):
    """2 facts from 1 raw execution record, used by run and by backfill-run-facts (the same code):
    start_run_id: the run id in the 1 item that the 1 run of Start Run put out (None if that is not so);
    rounds: for each run of Pre-check, in run order, the email_id of the item it received, read through the run's
    source (the node, run and output it came from); a list of ids if a run received more or fewer than 1 item."""
    rd = ((full.get("data") or {}).get("resultData") or {}).get("runData") or {}

    def out_items(node, run_index, output):
        runs = rd.get(node) or []
        if run_index is None or run_index >= len(runs):
            return []
        main = ((runs[run_index].get("data") or {}).get("main") or [])
        return (main[output] if output is not None and output < len(main) else None) or []

    start = out_items("Start Run", 0, 0) if len(rd.get("Start Run") or []) == 1 else []
    start_run_id = start[0]["json"].get("run_id") if len(start) == 1 else None
    rounds = []
    for run in rd.get("Pre-check") or []:
        src = (run.get("source") or [None])[0] or {}
        items = out_items(src.get("previousNode"), src.get("previousNodeRun"), src.get("previousNodeOutput"))
        ids = [i["json"].get("email_id") for i in items]
        rounds.append(ids[0] if len(ids) == 1 else ids)
    return {"start_run_id": start_run_id, "rounds": rounds}


def with_facts(meta, facts):
    """meta with start_run_id and rounds put right after execution_error, other keys in their order"""
    out = {}
    for k, v in meta.items():
        if k in facts:
            continue
        out[k] = v
        if k == "execution_error":
            out.update(facts)
    return out


def cmd_backfill_run_facts(a):
    path = os.path.join(LOCAL_DIR, "executions", a.record + ".json")
    full = json.load(open(path, encoding="utf-8"))
    meta = json.load(open(a.run_json, encoding="utf-8"))
    if "execution_error" not in meta:
        sys.exit("%s has no execution_error key to put the facts after" % a.run_json)
    if meta.get("record_key") != a.record:
        sys.exit("%s is the run.json of %s, not of %s" % (a.run_json, meta.get("record_key"), a.record))
    meta = with_facts(meta, run_facts(full))
    json.dump(meta, open(a.run_json, "w", encoding="utf-8"), indent=2)
    print("%s: start_run_id %s, rounds %s" % (a.record, "set" if meta["start_run_id"] else "MISSING", meta["rounds"]))


def cmd_run(a):
    n = N8n()
    st = load_state()
    wid = st["workflows"][a.workflow]
    emails = json.load(open(a.emails, encoding="utf-8"))["rows"]
    tables = n.tables()
    for name, want in (("demo_orders", 30), ("demo_faq", 12), ("demo_expected", 20)):
        got = len(n.rows(tables[name]["id"]))
        if got != want:
            sys.exit("%s has %d rows, expected %d" % (name, got, want))
    os.makedirs(a.out, exist_ok=True)
    for name in WRITTEN:
        r = n.api("DELETE", "/data-tables/%s/rows/clear" % tables[name]["id"])
        ops("%s: public API DELETE rows/clear %s (%s rows deleted)" % (a.label, name, r.get("deletedCount")))
    n.api("POST", "/data-tables/%s/rows" % tables["demo_inbox"]["id"], {"data": emails, "returnType": "count"})
    ops("%s: public API POST rows demo_inbox (%d rows from %s)" % (a.label, len(emails), os.path.basename(a.emails)))
    before = snapshot(n, tables)
    if before["demo_drafts"] or before["demo_run_log"] or len(before["demo_inbox"]) != len(emails):
        sys.exit("state before the run is not as required")
    json.dump(before, open(os.path.join(a.out, "before.json"), "w", encoding="utf-8"), indent=2, ensure_ascii=False)
    log_before = len(fake_log_lines())
    started = now()
    r = n.rest("POST", "/workflows/%s/run" % wid, {"triggerToStartFrom": {"name": "Run Triage"}})
    exec_id = (r.get("data") or r)["executionId"]
    ops("%s: REST POST /rest/workflows/<%s>/run (manual execution from Run Triage)" % (a.label, a.workflow))
    st.setdefault("executions", {})
    key = a.label
    k = 2
    while key in st["executions"]:
        key = "%s#%d" % (a.label, k)
        k += 1
    st["executions"][key] = {"execution_id": exec_id, "workflow": a.workflow, "started": started}
    save_state(st)
    ex = None
    for _ in range(300):
        ex = n.api("GET", "/executions/%s" % exec_id)
        if ex.get("finished") or ex.get("status") in ("success", "error", "crashed", "canceled"):
            if ex.get("stoppedAt"):
                break
        time.sleep(1)
    full = n.api("GET", "/executions/%s?includeData=true" % exec_id)
    os.makedirs(os.path.join(LOCAL_DIR, "executions"), exist_ok=True)
    json.dump(full, open(os.path.join(LOCAL_DIR, "executions", key.replace("#", "_") + ".json"), "w", encoding="utf-8"),
              indent=1)
    after = snapshot(n, tables)
    json.dump(after, open(os.path.join(a.out, "after.json"), "w", encoding="utf-8"), indent=2, ensure_ascii=False)
    lines = fake_log_lines()[log_before:]
    with open(os.path.join(a.out, "requests.jsonl"), "w", encoding="utf-8") as f:
        for l in lines:
            f.write(l + "\n")
    run_data = ((full.get("data") or {}).get("resultData") or {}).get("runData") or {}
    err = ((full.get("data") or {}).get("resultData") or {}).get("error")
    meta = {
        "label": a.label,
        "record_key": key,
        "workflow": a.workflow,
        "emails_file": os.path.relpath(a.emails, ROOT),
        "email_order": [e["email_id"] for e in emails],
        "started_utc": started,
        "execution_status": full.get("status"),
        "execution_mode": full.get("mode"),
        "execution_started_at": full.get("startedAt"),
        "execution_stopped_at": full.get("stoppedAt"),
        "execution_error": (err or {}).get("message") if err else None,
        **run_facts(full),
        "node_runs": {k2: len(v) for k2, v in sorted(run_data.items())},
        "rows_after": {k2: len(v) for k2, v in after.items()},
        "fake_model_requests": len(lines),
    }
    json.dump(meta, open(os.path.join(a.out, "run.json"), "w", encoding="utf-8"), indent=2)
    ops("%s: execution finished with status %s" % (a.label, full.get("status")))
    print(json.dumps(meta, indent=2))


def main():
    p = argparse.ArgumentParser()
    sub = p.add_subparsers(dest="cmd", required=True)
    sub.add_parser("setup-tables")
    sub.add_parser("table-counts")
    sub.add_parser("credential")
    sub.add_parser("fake-model-start")
    for c in ("import", "readback"):
        q = sub.add_parser(c)
        q.add_argument("--label", required=True, choices=["before", "after"])
        q.add_argument("--copy", required=True)
        q.add_argument("--report", required=True)
    q = sub.add_parser("run")
    q.add_argument("--label", required=True)
    q.add_argument("--workflow", required=True, choices=["before", "after"])
    q.add_argument("--emails", required=True)
    q.add_argument("--out", required=True)
    q = sub.add_parser("backfill-run-facts")
    q.add_argument("--record", required=True)
    q.add_argument("--run-json", required=True)
    a = p.parse_args()
    return {"setup-tables": cmd_setup_tables, "table-counts": cmd_table_counts, "credential": cmd_credential,
            "fake-model-start": cmd_fake_model_start, "import": cmd_import, "readback": cmd_readback,
            "run": cmd_run, "backfill-run-facts": cmd_backfill_run_facts}[a.cmd](a) or 0


if __name__ == "__main__":
    sys.exit(main())
