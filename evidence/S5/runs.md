# S5 `03 Draft Review` 的执行（脚本生成：`python3 evidence/S5/make_runs.py .local/raw/s5 > evidence/S5/runs.md`）

每次执行都是经 n8n 连接器提交表单数据（`execute_workflow`，`executionMode` 是 `manual`，`triggerNodeName` 是 `Review Form`，带 `inputs.formData`）。序号按时间排；时间是执行开始的 UTC 时间（2026-12-12）。执行记录原文在本机 `.local/raw/s5/`（不进 git）。

结束状态：经连接器提交的执行都停在结束页 `Show Result`，状态 `waiting`（简报补充 1）。这些执行没有处理，留在 n8n 里。"之前的节点都成功"一栏查的是 `Show Result` 之前运行过的每个节点的状态都是 `success`。

连接器提交表单数据，是把触发节点 `Review Form` 的输出作为这次执行的固定数据钉住（`formMode` 是 `mcp`），表单触发节点自己收表单的那一段没有跑到；执行记录里它的状态 `success` 是这份固定输出的记录。下面节点名单里标成"连接器固定输出"，脚本核过每次执行里它的输出和固定数据相同。提示文字是送到结束页 `Show Result` 的输入；结束页停在 `waiting`，页面没有人看过，浏览器里页面显示什么留给用户试用。

| 序号 | 时间 | 用途 | 提交的字段 | 结束状态 | 停在哪个节点 | 改草稿、写日志的节点运行了吗 | 之前的节点都成功 |
|---|---|---|---|---|---|---|---|
| #1 | 01:39:24 | 探路（骨架：表单 → Build Message → 结束页） | `draft_id`="R-PROBE-by-name-E-999"; `Draft ID`="R-PROBE-by-label-E-999"; `decision`="Approve"; `note`="Probe one" | waiting | Show Result | 否 | 是 |
| #2 | 01:46:42 | 调试：不存在的编号 | `draft_id`="R-20261211T222748Z-ea66d5b1-E-998"; `decision`="Approve"; `note`="Debug: unknown id" | waiting | Show Result | 否 | 是 |
| #3 | 01:46:56 | 调试：已转人工 E-019 | `draft_id`="R-20261211T222748Z-ea66d5b1-E-019"; `decision`="Reject"; `note`="Debug: escalated draft" | waiting | Show Result | 否 | 是 |
| #4 | 01:47:02 | 调试：空编号 | `draft_id`=""; `decision`="Approve"; `note`="Debug: empty id" | waiting | Show Result | 否 | 是 |
| #5 | 01:47:07 | 调试：表单外的决定（E-020） | `draft_id`="R-20261211T222748Z-ea66d5b1-E-020"; `decision`="Hold"; `note`="Debug: unknown decision" | waiting | Show Result | 否 | 是 |
| #6 | 01:47:15 | 调试：批准 E-009（写表） | `draft_id`="R-20261211T222748Z-ea66d5b1-E-009"; `decision`="Approve"; `note`="Debug: approve E-009" | waiting | Show Result | 是（Update Draft、Write Log） | 是 |
| #7 | 01:47:33 | 调试：退回 E-010，不带 note 键（写表） | `draft_id`="R-20261211T222748Z-ea66d5b1-E-010"; `decision`="Reject"（没有 `note` 键） | waiting | Show Result | 是（Update Draft、Write Log） | 是 |
| #8 | 01:47:39 | 调试：E-009 再提交（已批准） | `draft_id`="R-20261211T222748Z-ea66d5b1-E-009"; `decision`="Reject"; `note`="Debug: E-009 again" | waiting | Show Result | 否 | 是 |
| #9 | 01:49:42 | 验收 V1 | `draft_id`="R-20261211T222748Z-ea66d5b1-E-001"; `decision`="Approve"; `note`="S5 acceptance V1: approve" | waiting | Show Result | 是（Update Draft、Write Log） | 是 |
| #10 | 01:49:55 | 验收 V2 | `draft_id`="R-20261211T222748Z-ea66d5b1-E-002"; `decision`="Reject"; `note`="S5 acceptance V2: reject" | waiting | Show Result | 是（Update Draft、Write Log） | 是 |
| #11 | 01:50:10 | 验收 V3 | `draft_id`="R-20261211T222748Z-ea66d5b1-E-999"; `decision`="Approve"; `note`="S5 acceptance V3: unknown id" | waiting | Show Result | 否 | 是 |
| #12 | 01:50:16 | 验收 V4 | `draft_id`="R-20261211T222748Z-ea66d5b1-E-001"; `decision`="Reject"; `note`="S5 acceptance V4: already approved" | waiting | Show Result | 否 | 是 |
| #13 | 01:50:22 | 验收 V5 | `draft_id`="R-20261211T222748Z-ea66d5b1-E-002"; `decision`="Approve"; `note`="S5 acceptance V5: already rejected" | waiting | Show Result | 否 | 是 |
| #14 | 01:50:28 | 验收 V6 | `draft_id`="R-20261211T222748Z-ea66d5b1-E-013"; `decision`="Approve"; `note`="S5 acceptance V6: escalated" | waiting | Show Result | 否 | 是 |
| #15 | 01:50:34 | 验收 V7 | `draft_id`=""; `decision`="Approve"; `note`="S5 acceptance V7: empty id" | waiting | Show Result | 否 | 是 |
| #16 | 01:50:41 | 验收 V8 | `draft_id`="R-20261211T222748Z-ea66d5b1-E-003"; `decision`="Delete"; `note`="S5 acceptance V8: unknown decision" | waiting | Show Result | 否 | 是 |

## 每次执行走的路径和送到结束页的文字（照抄执行记录里结束页之前那个节点的输出）

### #1 探路（骨架：表单 → Build Message → 结束页）

- 节点（按顺序）：Review Form（连接器固定输出，记录状态 success） → Build Message（success） → Show Result（waiting）
- 送到结束页的标题："Probe"
- 送到结束页的正文："Keys received: submittedAt, formMode, draft_id, Draft ID, decision, note"

### #2 调试：不存在的编号

- 节点（按顺序）：Review Form（连接器固定输出，记录状态 success） → Read Input（success） → Check Input（success） → Find Draft（success） → Count Matches（success） → Check Draft（success） → Message Not Found（success） → Show Result（waiting）
- 送到结束页的标题："Draft not found"
- 送到结束页的正文："There is no draft with this id. Nothing was changed. Check the id in demo_drafts and try again."

### #3 调试：已转人工 E-019

- 节点（按顺序）：Review Form（连接器固定输出，记录状态 success） → Read Input（success） → Check Input（success） → Find Draft（success） → Count Matches（success） → Check Draft（success） → Message Not Pending（success） → Show Result（waiting）
- 送到结束页的标题："Draft cannot be reviewed"
- 送到结束页的正文："Draft R-20261211T222748Z-ea66d5b1-E-019 is escalated. Only drafts in status pending_approval can be approved or rejected. Nothing was changed."

### #4 调试：空编号

- 节点（按顺序）：Review Form（连接器固定输出，记录状态 success） → Read Input（success） → Check Input（success） → Message Missing Id（success） → Show Result（waiting）
- 送到结束页的标题："No draft id"
- 送到结束页的正文："The Draft ID field was empty or only spaces, so no draft was looked up. Nothing was changed."

### #5 调试：表单外的决定（E-020）

- 节点（按顺序）：Review Form（连接器固定输出，记录状态 success） → Read Input（success） → Check Input（success） → Message Unknown Decision（success） → Show Result（waiting）
- 送到结束页的标题："Unknown decision"
- 送到结束页的正文："The decision must be Approve or Reject, so no draft was looked up. Nothing was changed."

### #6 调试：批准 E-009（写表）

- 节点（按顺序）：Review Form（连接器固定输出，记录状态 success） → Read Input（success） → Check Input（success） → Find Draft（success） → Count Matches（success） → Check Draft（success） → Update Draft（success） → Updated One Row?（success） → Write Log（success） → Message Done（success） → Show Result（waiting）
- 送到结束页的标题："Draft approved"
- 送到结束页的正文："Draft R-20261211T222748Z-ea66d5b1-E-009 is now approved. One review row was added to demo_run_log. Nothing was sent: this form only records your decision."

### #7 调试：退回 E-010，不带 note 键（写表）

- 节点（按顺序）：Review Form（连接器固定输出，记录状态 success） → Read Input（success） → Check Input（success） → Find Draft（success） → Count Matches（success） → Check Draft（success） → Update Draft（success） → Updated One Row?（success） → Write Log（success） → Message Done（success） → Show Result（waiting）
- 送到结束页的标题："Draft rejected"
- 送到结束页的正文："Draft R-20261211T222748Z-ea66d5b1-E-010 is now rejected. One review row was added to demo_run_log. Nothing was sent: this form only records your decision."

### #8 调试：E-009 再提交（已批准）

- 节点（按顺序）：Review Form（连接器固定输出，记录状态 success） → Read Input（success） → Check Input（success） → Find Draft（success） → Count Matches（success） → Check Draft（success） → Message Not Pending（success） → Show Result（waiting）
- 送到结束页的标题："Draft cannot be reviewed"
- 送到结束页的正文："Draft R-20261211T222748Z-ea66d5b1-E-009 is approved. Only drafts in status pending_approval can be approved or rejected. Nothing was changed."

### #9 验收 V1

- 节点（按顺序）：Review Form（连接器固定输出，记录状态 success） → Read Input（success） → Check Input（success） → Find Draft（success） → Count Matches（success） → Check Draft（success） → Update Draft（success） → Updated One Row?（success） → Write Log（success） → Message Done（success） → Show Result（waiting）
- 送到结束页的标题："Draft approved"
- 送到结束页的正文："Draft R-20261211T222748Z-ea66d5b1-E-001 is now approved. One review row was added to demo_run_log. Nothing was sent: this form only records your decision."
- 和简报第 5 节的应有结果比：一致（提交的三个字段应为 {"draft_id": "R-20261211T222748Z-ea66d5b1-E-001", "decision": "Approve", "note": "S5 acceptance V1: approve"}；应走 Message Done，送到结束页的标题应为 "Draft approved"，改草稿和写日志都运行）

### #10 验收 V2

- 节点（按顺序）：Review Form（连接器固定输出，记录状态 success） → Read Input（success） → Check Input（success） → Find Draft（success） → Count Matches（success） → Check Draft（success） → Update Draft（success） → Updated One Row?（success） → Write Log（success） → Message Done（success） → Show Result（waiting）
- 送到结束页的标题："Draft rejected"
- 送到结束页的正文："Draft R-20261211T222748Z-ea66d5b1-E-002 is now rejected. One review row was added to demo_run_log. Nothing was sent: this form only records your decision."
- 和简报第 5 节的应有结果比：一致（提交的三个字段应为 {"draft_id": "R-20261211T222748Z-ea66d5b1-E-002", "decision": "Reject", "note": "S5 acceptance V2: reject"}；应走 Message Done，送到结束页的标题应为 "Draft rejected"，改草稿和写日志都运行）

### #11 验收 V3

- 节点（按顺序）：Review Form（连接器固定输出，记录状态 success） → Read Input（success） → Check Input（success） → Find Draft（success） → Count Matches（success） → Check Draft（success） → Message Not Found（success） → Show Result（waiting）
- 送到结束页的标题："Draft not found"
- 送到结束页的正文："There is no draft with this id. Nothing was changed. Check the id in demo_drafts and try again."
- 和简报第 5 节的应有结果比：一致（提交的三个字段应为 {"draft_id": "R-20261211T222748Z-ea66d5b1-E-999", "decision": "Approve", "note": "S5 acceptance V3: unknown id"}；应走 Message Not Found，送到结束页的标题应为 "Draft not found"，改草稿和写日志都不运行）

### #12 验收 V4

- 节点（按顺序）：Review Form（连接器固定输出，记录状态 success） → Read Input（success） → Check Input（success） → Find Draft（success） → Count Matches（success） → Check Draft（success） → Message Not Pending（success） → Show Result（waiting）
- 送到结束页的标题："Draft cannot be reviewed"
- 送到结束页的正文："Draft R-20261211T222748Z-ea66d5b1-E-001 is approved. Only drafts in status pending_approval can be approved or rejected. Nothing was changed."
- 和简报第 5 节的应有结果比：一致（提交的三个字段应为 {"draft_id": "R-20261211T222748Z-ea66d5b1-E-001", "decision": "Reject", "note": "S5 acceptance V4: already approved"}；应走 Message Not Pending，送到结束页的标题应为 "Draft cannot be reviewed"，改草稿和写日志都不运行）

### #13 验收 V5

- 节点（按顺序）：Review Form（连接器固定输出，记录状态 success） → Read Input（success） → Check Input（success） → Find Draft（success） → Count Matches（success） → Check Draft（success） → Message Not Pending（success） → Show Result（waiting）
- 送到结束页的标题："Draft cannot be reviewed"
- 送到结束页的正文："Draft R-20261211T222748Z-ea66d5b1-E-002 is rejected. Only drafts in status pending_approval can be approved or rejected. Nothing was changed."
- 和简报第 5 节的应有结果比：一致（提交的三个字段应为 {"draft_id": "R-20261211T222748Z-ea66d5b1-E-002", "decision": "Approve", "note": "S5 acceptance V5: already rejected"}；应走 Message Not Pending，送到结束页的标题应为 "Draft cannot be reviewed"，改草稿和写日志都不运行）

### #14 验收 V6

- 节点（按顺序）：Review Form（连接器固定输出，记录状态 success） → Read Input（success） → Check Input（success） → Find Draft（success） → Count Matches（success） → Check Draft（success） → Message Not Pending（success） → Show Result（waiting）
- 送到结束页的标题："Draft cannot be reviewed"
- 送到结束页的正文："Draft R-20261211T222748Z-ea66d5b1-E-013 is escalated. Only drafts in status pending_approval can be approved or rejected. Nothing was changed."
- 和简报第 5 节的应有结果比：一致（提交的三个字段应为 {"draft_id": "R-20261211T222748Z-ea66d5b1-E-013", "decision": "Approve", "note": "S5 acceptance V6: escalated"}；应走 Message Not Pending，送到结束页的标题应为 "Draft cannot be reviewed"，改草稿和写日志都不运行）

### #15 验收 V7

- 节点（按顺序）：Review Form（连接器固定输出，记录状态 success） → Read Input（success） → Check Input（success） → Message Missing Id（success） → Show Result（waiting）
- 送到结束页的标题："No draft id"
- 送到结束页的正文："The Draft ID field was empty or only spaces, so no draft was looked up. Nothing was changed."
- 和简报第 5 节的应有结果比：一致（提交的三个字段应为 {"draft_id": "", "decision": "Approve", "note": "S5 acceptance V7: empty id"}；应走 Message Missing Id，送到结束页的标题应为 "No draft id"，改草稿和写日志都不运行）

### #16 验收 V8

- 节点（按顺序）：Review Form（连接器固定输出，记录状态 success） → Read Input（success） → Check Input（success） → Message Unknown Decision（success） → Show Result（waiting）
- 送到结束页的标题："Unknown decision"
- 送到结束页的正文："The decision must be Approve or Reject, so no draft was looked up. Nothing was changed."
- 和简报第 5 节的应有结果比：一致（提交的三个字段应为 {"draft_id": "R-20261211T222748Z-ea66d5b1-E-003", "decision": "Delete", "note": "S5 acceptance V8: unknown decision"}；应走 Message Unknown Decision，送到结束页的标题应为 "Unknown decision"，改草稿和写日志都不运行）

结果：验收 V1 到 V8 和简报第 5 节的应有结果全部一致
