# S5 读表快照比对（脚本生成：`python3 evidence/S5/compare_rows.py > evidence/S5/rows/compare.md`）

草稿按 `draft_id` 对应；日志行按位置对应（只会追加），旧快照必须是新快照的开头。行里没有系统列 `id`、`createdAt`、`updatedAt`。

## 1. 开工时（start）和 S4 第 3 轮（round3_rows.json）

| | round3 | start |
|---|---|---|
| demo_drafts rows | 20 | 20 |
| demo_run_log rows | 20 | 20 |

demo_drafts: rows added 0, rows removed 0, rows changed 0

demo_run_log: older rows unchanged and in the same order: yes; rows added 0

判定：
- OK: start is identical to round3 in both tables

## 2. 开工时（start）和 T0（调试之后、V1 之前）

| | start | T0 |
|---|---|---|
| demo_drafts rows | 20 | 20 |
| demo_run_log rows | 20 | 22 |

demo_drafts: rows added 0, rows removed 0, rows changed 2
- `R-20261211T222748Z-ea66d5b1-E-009`
  - `review_note`: "" -> "Debug: approve E-009"
  - `reviewed_at`: "" -> "2026-12-12T01:47:15Z"
  - `status`: "pending_approval" -> "approved"
- `R-20261211T222748Z-ea66d5b1-E-010`
  - `reviewed_at`: "" -> "2026-12-12T01:47:33Z"
  - `status`: "pending_approval" -> "rejected"

demo_run_log: older rows unchanged and in the same order: yes; rows added 2
- `run_id`="R-20261212T014715Z-3994abd3", `logged_at`="2026-12-12T01:47:15Z", `event`="review", `email_id`="E-009", `draft_id`="R-20261211T222748Z-ea66d5b1-E-009", `route`="", `tools_used`="", `reason`="", `model`="", `duration_ms`=0, `status`="ok", `error_message`="", `decision`="approved", `note`="Debug: approve E-009", `tool_calls`=""
- `run_id`="R-20261212T014733Z-839bf793", `logged_at`="2026-12-12T01:47:33Z", `event`="review", `email_id`="E-010", `draft_id`="R-20261211T222748Z-ea66d5b1-E-010", `route`="", `tools_used`="", `reason`="", `model`="", `duration_ms`=0, `status`="ok", `error_message`="", `decision`="rejected", `note`="", `tool_calls`=""

判定：
- OK: start -> T0: no draft added or removed
- OK: start -> T0: changed drafts are exactly E-009, E-010
- OK: start -> T0: exactly 2 demo_run_log rows added
- OK: start -> T0 E-009: only status, reviewed_at, review_note changed (review_note unchanged only if the note is empty)
- OK: start -> T0 E-009: status pending_approval -> approved
- OK: start -> T0 E-009: reviewed_at was empty and is a UTC time YYYY-MM-DDTHH:MM:SSZ
- OK: start -> T0 E-009: review_note was empty and equals the submitted note "Debug: approve E-009"
- OK: start -> T0 E-009: exactly one added demo_run_log row has this draft_id
- OK: start -> T0 E-009 log row: event = review
- OK: start -> T0 E-009 log row: email_id = E-009
- OK: start -> T0 E-009 log row: decision = approved
- OK: start -> T0 E-009 log row: note equals the submitted note
- OK: start -> T0 E-009 log row: logged_at equals the draft's reviewed_at
- OK: start -> T0 E-009 log row: run_id has the form R-YYYYMMDDTHHMMSSZ-xxxxxxxx
- OK: start -> T0 E-009 log row: status = ok
- OK: start -> T0 E-009 log row: duration_ms is the number 0
- OK: start -> T0 E-009 log row: route, tools_used, reason, model, error_message, tool_calls are empty
- OK: start -> T0 E-010: only status, reviewed_at, review_note changed (review_note unchanged only if the note is empty)
- OK: start -> T0 E-010: status pending_approval -> rejected
- OK: start -> T0 E-010: reviewed_at was empty and is a UTC time YYYY-MM-DDTHH:MM:SSZ
- OK: start -> T0 E-010: review_note was empty and equals the submitted note ""
- OK: start -> T0 E-010: exactly one added demo_run_log row has this draft_id
- OK: start -> T0 E-010 log row: event = review
- OK: start -> T0 E-010 log row: email_id = E-010
- OK: start -> T0 E-010 log row: decision = rejected
- OK: start -> T0 E-010 log row: note equals the submitted note
- OK: start -> T0 E-010 log row: logged_at equals the draft's reviewed_at
- OK: start -> T0 E-010 log row: run_id has the form R-YYYYMMDDTHHMMSSZ-xxxxxxxx
- OK: start -> T0 E-010 log row: status = ok
- OK: start -> T0 E-010 log row: duration_ms is the number 0
- OK: start -> T0 E-010 log row: route, tools_used, reason, model, error_message, tool_calls are empty

## 3. T0 和 T1（V1、V2 之后）：S5-1

| | T0 | T1 |
|---|---|---|
| demo_drafts rows | 20 | 20 |
| demo_run_log rows | 22 | 24 |

demo_drafts: rows added 0, rows removed 0, rows changed 2
- `R-20261211T222748Z-ea66d5b1-E-001`
  - `review_note`: "" -> "S5 acceptance V1: approve"
  - `reviewed_at`: "" -> "2026-12-12T01:49:42Z"
  - `status`: "pending_approval" -> "approved"
- `R-20261211T222748Z-ea66d5b1-E-002`
  - `review_note`: "" -> "S5 acceptance V2: reject"
  - `reviewed_at`: "" -> "2026-12-12T01:49:55Z"
  - `status`: "pending_approval" -> "rejected"

demo_run_log: older rows unchanged and in the same order: yes; rows added 2
- `run_id`="R-20261212T014942Z-1a4a7460", `logged_at`="2026-12-12T01:49:42Z", `event`="review", `email_id`="E-001", `draft_id`="R-20261211T222748Z-ea66d5b1-E-001", `route`="", `tools_used`="", `reason`="", `model`="", `duration_ms`=0, `status`="ok", `error_message`="", `decision`="approved", `note`="S5 acceptance V1: approve", `tool_calls`=""
- `run_id`="R-20261212T014955Z-3c7f2c42", `logged_at`="2026-12-12T01:49:55Z", `event`="review", `email_id`="E-002", `draft_id`="R-20261211T222748Z-ea66d5b1-E-002", `route`="", `tools_used`="", `reason`="", `model`="", `duration_ms`=0, `status`="ok", `error_message`="", `decision`="rejected", `note`="S5 acceptance V2: reject", `tool_calls`=""

判定：
- OK: T0 -> T1: no draft added or removed
- OK: T0 -> T1: changed drafts are exactly E-001, E-002
- OK: T0 -> T1: exactly 2 demo_run_log rows added
- OK: T0 -> T1 E-001: only status, reviewed_at, review_note changed (review_note unchanged only if the note is empty)
- OK: T0 -> T1 E-001: status pending_approval -> approved
- OK: T0 -> T1 E-001: reviewed_at was empty and is a UTC time YYYY-MM-DDTHH:MM:SSZ
- OK: T0 -> T1 E-001: review_note was empty and equals the submitted note "S5 acceptance V1: approve"
- OK: T0 -> T1 E-001: exactly one added demo_run_log row has this draft_id
- OK: T0 -> T1 E-001 log row: event = review
- OK: T0 -> T1 E-001 log row: email_id = E-001
- OK: T0 -> T1 E-001 log row: decision = approved
- OK: T0 -> T1 E-001 log row: note equals the submitted note
- OK: T0 -> T1 E-001 log row: logged_at equals the draft's reviewed_at
- OK: T0 -> T1 E-001 log row: run_id has the form R-YYYYMMDDTHHMMSSZ-xxxxxxxx
- OK: T0 -> T1 E-001 log row: status = ok
- OK: T0 -> T1 E-001 log row: duration_ms is the number 0
- OK: T0 -> T1 E-001 log row: route, tools_used, reason, model, error_message, tool_calls are empty
- OK: T0 -> T1 E-002: only status, reviewed_at, review_note changed (review_note unchanged only if the note is empty)
- OK: T0 -> T1 E-002: status pending_approval -> rejected
- OK: T0 -> T1 E-002: reviewed_at was empty and is a UTC time YYYY-MM-DDTHH:MM:SSZ
- OK: T0 -> T1 E-002: review_note was empty and equals the submitted note "S5 acceptance V2: reject"
- OK: T0 -> T1 E-002: exactly one added demo_run_log row has this draft_id
- OK: T0 -> T1 E-002 log row: event = review
- OK: T0 -> T1 E-002 log row: email_id = E-002
- OK: T0 -> T1 E-002 log row: decision = rejected
- OK: T0 -> T1 E-002 log row: note equals the submitted note
- OK: T0 -> T1 E-002 log row: logged_at equals the draft's reviewed_at
- OK: T0 -> T1 E-002 log row: run_id has the form R-YYYYMMDDTHHMMSSZ-xxxxxxxx
- OK: T0 -> T1 E-002 log row: status = ok
- OK: T0 -> T1 E-002 log row: duration_ms is the number 0
- OK: T0 -> T1 E-002 log row: route, tools_used, reason, model, error_message, tool_calls are empty

## 4. T1 和 T2（V3 到 V8 之后）：S5-2、S5-3 和拒绝不写表

| | T1 | T2 |
|---|---|---|
| demo_drafts rows | 20 | 20 |
| demo_run_log rows | 24 | 24 |

demo_drafts: rows added 0, rows removed 0, rows changed 0

demo_run_log: older rows unchanged and in the same order: yes; rows added 0

判定：
- OK: T1 -> T2: both tables identical
- OK: T2: E-003 (V8) is still pending_approval

结果：通过
