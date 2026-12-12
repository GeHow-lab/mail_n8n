#!/usr/bin/env python3
"""Compare the read-back table snapshots of S5 (brief section 10, rows/compare.md) and check S5-1 on T0 -> T1.

usage: python3 evidence/S5/compare_rows.py > evidence/S5/rows/compare.md   (Python 3.9, standard library only)
Reads evidence/S4/rounds/round3_rows.json and evidence/S5/rows/{start,t0,t1,t2}.json (made by make_rows.py,
system columns id, createdAt, updatedAt already dropped). demo_drafts rows are matched by draft_id;
demo_run_log rows by position (rows are only ever added, in table order), so the older snapshot must be a prefix.
Four comparisons:
  1. start vs round3   expected: identical
  2. start vs T0       expected: only the debug drafts E-009, E-010 changed (3 review columns) and 2 review rows added
  3. T0 vs T1          S5-1: only V1 (E-001) and V2 (E-002) changed, 3 review columns; exactly 2 review rows added,
                       each column as in docs/contract.md section 4 (Review row)
  4. T1 vs T2          expected: identical (V3 to V8 refused, nothing written)
Exit 0 when every expectation holds, 1 otherwise.
"""
import json
import os
import re
import sys

BATCH = "R-20261211T222748Z-ea66d5b1"
REVIEW_COLS = {"status", "reviewed_at", "review_note"}
TS_RE = re.compile(r"^\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}Z$")
RUN_RE = re.compile(r"^R-\d{8}T\d{6}Z-[0-9a-f]{8}$")
EMPTY_REVIEW = ("route", "tools_used", "reason", "model", "error_message", "tool_calls")
problems = []


def load(path):
    return json.load(open(path, encoding="utf-8"))


def draft_changes(a, b):
    """Return (added ids, removed ids, {draft_id: {col: (old, new)}})."""
    da = {r["draft_id"]: r for r in a["demo_drafts_rows"]}
    db = {r["draft_id"]: r for r in b["demo_drafts_rows"]}
    if len(da) != len(a["demo_drafts_rows"]) or len(db) != len(b["demo_drafts_rows"]):
        problems.append("duplicate draft_id in a snapshot")
    changed = {}
    for k in sorted(set(da) & set(db)):
        cols = sorted(set(da[k]) | set(db[k]))
        diff = {c: (da[k].get(c), db[k].get(c)) for c in cols if da[k].get(c) != db[k].get(c)}
        if diff:
            changed[k] = diff
    return sorted(set(db) - set(da)), sorted(set(da) - set(db)), changed


def log_added(a, b, label):
    la, lb = a["demo_run_log_rows"], b["demo_run_log_rows"]
    same_prefix = lb[:len(la)] == la
    if not same_prefix:
        problems.append("%s: the older demo_run_log rows are not unchanged at the start of the newer snapshot" % label)
    return same_prefix, lb[len(la):]


def short(v):
    s = json.dumps(v, ensure_ascii=False)
    return s if len(s) <= 60 else s[:57] + "..."


def section(title, a, b, la, lb):
    print("## %s" % title)
    print()
    print("| | %s | %s |" % (la, lb))
    print("|---|---|---|")
    print("| demo_drafts rows | %d | %d |" % (len(a["demo_drafts_rows"]), len(b["demo_drafts_rows"])))
    print("| demo_run_log rows | %d | %d |" % (len(a["demo_run_log_rows"]), len(b["demo_run_log_rows"])))
    print()
    added, removed, changed = draft_changes(a, b)
    same_prefix, new_log = log_added(a, b, title)
    print("demo_drafts: rows added %d, rows removed %d, rows changed %d" % (len(added), len(removed), len(changed)))
    for k, diff in changed.items():
        print("- `%s`" % k)
        for c, (o, n) in diff.items():
            print("  - `%s`: %s -> %s" % (c, short(o), short(n)))
    print()
    print("demo_run_log: older rows unchanged and in the same order: %s; rows added %d" % ("yes" if same_prefix else "NO", len(new_log)))
    for r in new_log:
        print("- " + ", ".join("`%s`=%s" % (c, short(v)) for c, v in r.items()))
    print()
    return added, removed, changed, new_log


def expect(cond, msg):
    print("- %s: %s" % ("OK" if cond else "FAIL", msg))
    if not cond:
        problems.append(msg)


def check_review_rows(changed, new_log, ids_notes, label, a, b):
    """ids_notes: {email_id: (status, note)}; checks the drafts and the review rows of one comparison."""
    before = {r["draft_id"]: r for r in a["demo_drafts_rows"]}
    after = {r["draft_id"]: r for r in b["demo_drafts_rows"]}
    want_ids = sorted("%s-%s" % (BATCH, e) for e in ids_notes)
    expect(sorted(changed) == want_ids, "%s: changed drafts are exactly %s" % (label, ", ".join(sorted(ids_notes))))
    expect(len(new_log) == len(ids_notes), "%s: exactly %d demo_run_log rows added" % (label, len(ids_notes)))
    for e, (status, note) in sorted(ids_notes.items()):
        did = "%s-%s" % (BATCH, e)
        diff = changed.get(did, {})
        # review_note stays "" -> "" when the submitted note is empty, so it may be missing from the changed columns
        expect(set(diff) <= REVIEW_COLS and {"status", "reviewed_at"} <= set(diff),
               "%s %s: only status, reviewed_at, review_note changed (review_note unchanged only if the note is empty)" % (label, e))
        old = dict(before[did])
        new = dict(after[did])
        expect(old.get("status") == "pending_approval" and new.get("status") == status,
               "%s %s: status pending_approval -> %s" % (label, e, status))
        expect(old.get("reviewed_at") == "" and TS_RE.match(new.get("reviewed_at") or "") is not None,
               "%s %s: reviewed_at was empty and is a UTC time YYYY-MM-DDTHH:MM:SSZ" % (label, e))
        expect(old.get("review_note") == "" and new.get("review_note") == note,
               "%s %s: review_note was empty and equals the submitted note %s" % (label, e, short(note)))
        rows = [r for r in new_log if r.get("draft_id") == did]
        expect(len(rows) == 1, "%s %s: exactly one added demo_run_log row has this draft_id" % (label, e))
        if len(rows) != 1:
            continue
        r = rows[0]
        expect(r.get("event") == "review", "%s %s log row: event = review" % (label, e))
        expect(r.get("email_id") == e, "%s %s log row: email_id = %s" % (label, e, e))
        expect(r.get("decision") == status, "%s %s log row: decision = %s" % (label, e, status))
        expect(r.get("note") == note, "%s %s log row: note equals the submitted note" % (label, e))
        expect(r.get("logged_at") == new.get("reviewed_at"), "%s %s log row: logged_at equals the draft's reviewed_at" % (label, e))
        expect(RUN_RE.match(r.get("run_id") or "") is not None, "%s %s log row: run_id has the form R-YYYYMMDDTHHMMSSZ-xxxxxxxx" % (label, e))
        expect(r.get("status") == "ok", "%s %s log row: status = ok" % (label, e))
        expect(r.get("duration_ms") == 0 and isinstance(r.get("duration_ms"), int), "%s %s log row: duration_ms is the number 0" % (label, e))
        expect(all(r.get(c) == "" for c in EMPTY_REVIEW), "%s %s log row: %s are empty" % (label, e, ", ".join(EMPTY_REVIEW)))
    if len({r.get("run_id") for r in new_log}) != len(new_log):
        expect(False, "%s: the added rows have different run_id values" % label)


def main():
    base = os.path.join("evidence", "S5", "rows")
    r3 = load(os.path.join("evidence", "S4", "rounds", "round3_rows.json"))
    start, t0, t1, t2 = (load(os.path.join(base, n + ".json")) for n in ("start", "t0", "t1", "t2"))
    print("# S5 读表快照比对（脚本生成：`python3 evidence/S5/compare_rows.py > evidence/S5/rows/compare.md`）")
    print()
    print("草稿按 `draft_id` 对应；日志行按位置对应（只会追加），旧快照必须是新快照的开头。行里没有系统列 `id`、`createdAt`、`updatedAt`。")
    print()

    a, rm, ch, nl = section("1. 开工时（start）和 S4 第 3 轮（round3_rows.json）", r3, start, "round3", "start")
    print("判定：")
    expect(not a and not rm and not ch and not nl and len(r3["demo_run_log_rows"]) == len(start["demo_run_log_rows"]),
           "start is identical to round3 in both tables")
    print()

    a, rm, ch, nl = section("2. 开工时（start）和 T0（调试之后、V1 之前）", start, t0, "start", "T0")
    print("判定：")
    expect(not a and not rm, "start -> T0: no draft added or removed")
    check_review_rows(ch, nl, {"E-009": ("approved", "Debug: approve E-009"), "E-010": ("rejected", "")}, "start -> T0", start, t0)
    print()

    a, rm, ch, nl = section("3. T0 和 T1（V1、V2 之后）：S5-1", t0, t1, "T0", "T1")
    print("判定：")
    expect(not a and not rm, "T0 -> T1: no draft added or removed")
    check_review_rows(ch, nl, {"E-001": ("approved", "S5 acceptance V1: approve"),
                               "E-002": ("rejected", "S5 acceptance V2: reject")}, "T0 -> T1", t0, t1)
    print()

    a, rm, ch, nl = section("4. T1 和 T2（V3 到 V8 之后）：S5-2、S5-3 和拒绝不写表", t1, t2, "T1", "T2")
    print("判定：")
    expect(not a and not rm and not ch and not nl and len(t1["demo_run_log_rows"]) == len(t2["demo_run_log_rows"]),
           "T1 -> T2: both tables identical")
    e003 = [r for r in t2["demo_drafts_rows"] if r["draft_id"] == BATCH + "-E-003"]
    expect(len(e003) == 1 and e003[0]["status"] == "pending_approval", "T2: E-003 (V8) is still pending_approval")
    print()
    print("结果：%s" % ("通过" if not problems else "不通过（%d 处）" % len(problems)))
    return 0 if not problems else 1


if __name__ == "__main__":
    sys.exit(main())
