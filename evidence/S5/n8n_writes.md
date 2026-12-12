# S5 对 n8n 的写操作和执行

按时间顺序列出本阶段对 n8n 做过的每一个写操作（W 编号）和每一次执行（# 编号，和 `runs.md` 一致）。时间是 2026-12-12 的 UTC 时间，取自会话记录里每次调用的时间。对象用名字指代，不写 ID。清单是从会话记录里把每一次 n8n 连接器调用抽出来核过的。

没有调 `get_instance_context`、`get_instance_activity`、`expand_instance_activity`、`explore_node_resources`，没读 `n8n://instance/context`，没做任何搜索或列举（本阶段一次 `search_` 开头的工具都没调，对象都按白名单里的 ID 取）。没有发布、下线、归档、删除，没有建凭证，没有直接加行、改行的连接器调用。

## 1. 写操作和执行

一共 3 次写操作、16 次执行。执行全是 `03 Draft Review`，全是 `execute_workflow`，`executionMode` 是 `manual`，`triggerNodeName` 是 `Review Form`，带 `inputs.formData`。`01 Triage & Draft`、`02 Test Scorer`、`99 Spike` 没有执行。

| 时间 | 编号 | 工具 | 对象 | 做了什么 |
|---|---|---|---|---|
| 01:37:23 | W1 | `update_workflow` | `02 Test Scorer` | 第 0 步：1 个 `setNodeParameter`，改便签 `Note Scoring` 的 `content`（补一句，`step0.md` 第 2 节）。带了 `versionName` `Note Scoring: one-second gap` 和一句英文 `versionDescription` |
| 01:39:11 | W2 | `create_workflow_from_code` | `03 Draft Review`（新建，在 `Support Email Triage (demo)` 文件夹里） | 建骨架：`Review Form`（表单触发，三个字段）→ `Build Message`（Set）→ `Show Result`（结束页）。之前先 `validate_workflow` 校验过同一段代码。ID 马上记进 `.local/n8n_ids.json` |
| 01:39:23 | #1 | `execute_workflow` | `03 Draft Review` | 探路。停在 `Show Result`（`waiting`），不写表（骨架里没有数据表节点） |
| 01:46:19 | W3 | `update_workflow` | `03 Draft Review` | 45 个操作：删掉 `Build Message`；加 `Read Input`、`Check Input`、`Find Draft`、`Count Matches`、`Check Draft`、`Update Draft`、`Updated One Row?`、`Write Log`、7 个 `Message` 节点和便签 `Note Review`；设参数、连线。带了 `versionName` `Full review flow` 和一段英文 `versionDescription`（列出加了哪些节点）。之后没有再改这个工作流 |
| 01:46:41 | #2 | `execute_workflow` | `03 Draft Review` | 调试：不存在的编号 E-998。不写表 |
| 01:46:55 | #3 | `execute_workflow` | `03 Draft Review` | 调试：已转人工的 E-019。不写表 |
| 01:47:01 | #4 | `execute_workflow` | `03 Draft Review` | 调试：空编号。不写表 |
| 01:47:06 | #5 | `execute_workflow` | `03 Draft Review` | 调试：决定 `Hold`（E-020）。不写表 |
| 01:47:15 | #6 | `execute_workflow` | `03 Draft Review` | 调试：批准 E-009。`demo_drafts` 改 1 行，`demo_run_log` 加 1 行 |
| 01:47:32 | #7 | `execute_workflow` | `03 Draft Review` | 调试：退回 E-010，不带 `note` 键。`demo_drafts` 改 1 行，`demo_run_log` 加 1 行 |
| 01:47:38 | #8 | `execute_workflow` | `03 Draft Review` | 调试：E-009 再提交（已批准）。不写表 |
| 01:49:41 | #9 | `execute_workflow` | `03 Draft Review` | 验收 V1：批准 E-001。`demo_drafts` 改 1 行，`demo_run_log` 加 1 行 |
| 01:49:54 | #10 | `execute_workflow` | `03 Draft Review` | 验收 V2：退回 E-002。`demo_drafts` 改 1 行，`demo_run_log` 加 1 行 |
| 01:50:09 | #11 | `execute_workflow` | `03 Draft Review` | 验收 V3：不存在的编号 E-999。不写表 |
| 01:50:15 | #12 | `execute_workflow` | `03 Draft Review` | 验收 V4：E-001（已批准）。不写表 |
| 01:50:21 | #13 | `execute_workflow` | `03 Draft Review` | 验收 V5：E-002（已退回）。不写表 |
| 01:50:28 | #14 | `execute_workflow` | `03 Draft Review` | 验收 V6：E-013（已转人工）。不写表 |
| 01:50:34 | #15 | `execute_workflow` | `03 Draft Review` | 验收 V7：空编号。不写表 |
| 01:50:41 | #16 | `execute_workflow` | `03 Draft Review` | 验收 V8：E-003，决定 `Delete`。不写表 |

"写表"和"不写表"依据：执行记录里 `Update Draft`、`Write Log` 有没有运行（`runs.md`），加上读表快照的比对（`rows/compare.md`）。16 次执行都停在 `Show Result`，状态 `waiting`，没有处理，留在 n8n 里（简报补充 1 第 4 点）。

## 2. 只读调用

| 时间 | 工具 | 对象 | 用途 | 原始内容存成（`.local/raw/s5/`） |
|---|---|---|---|---|
| 01:36:46 | `get_user_preferences` | 作品所在项目 | 连接器要求改东西之前先看偏好：没有偏好 | - |
| 01:36:46 | `get_data_table_rows` ×2 | `demo_drafts`、`demo_run_log` | 开工时只读核对（`rows/start.json`） | `start.demo_drafts.json`、`start.demo_run_log.json` |
| 01:37:09 | `get_workflow_details` | `02 Test Scorer` | 第 0 步改之前 | `02.s5_start.get_workflow_details.json` |
| 01:37:24 | `get_workflow_details` | `02 Test Scorer` | 第 0 步改之后，导出 | `02.s5_step0.get_workflow_details.json` |
| 01:37:35 | `get_workflow_details` | `99 Spike` | 重新导出（只读一次） | `99.s5_step0.get_workflow_details.json` |
| 01:37:42 | `get_workflow_details` | `01 Triage & Draft` | 只读比对（只读一次） | `01.s5_step0.get_workflow_details.json` |
| 01:38:23–01:38:45 | `get_workflow_sdk_reference` ×2、`get_node_types` | - | 查 SDK 写法、表单触发和结束页节点的参数 | - |
| 01:39:01 | `validate_workflow` | 骨架代码 | 建之前校验 | - |
| 01:39:17 | `get_workflow_details` | `03 Draft Review` | 建好后取回核对 | - |
| 01:39:26 | `get_workflow_execution` | 执行 #1 | 探路结果 | `03.exec1.json` |
| 01:43:33 | `get_node_types` | - | 查数据表节点改行、Switch 节点的参数 | - |
| 01:46:22 | `get_workflow_details` | `03 Draft Review` | W3 之后，定稿导出 | `03.build1.get_workflow_details.json` |
| 01:46:42–01:47:47 | `get_workflow_execution` ×10 | 执行 #2 到 #8 | 调试结果。#5、#7、#8 第一次取时按节点名筛了，看不全运行了哪些节点，01:47:45 到 01:47:47 不筛再取一次 | `03.exec2.json` 到 `03.exec8.json` |
| 01:48:11 | `get_workflow_details` | `03 Draft Review` | 验收序列之前的快照 | `03.pre_acceptance.get_workflow_details.json` |
| 01:48:11 | `get_data_table_rows` ×2 | `demo_drafts`、`demo_run_log` | T0 | `t0.demo_drafts.json`、`t0.demo_run_log.json` |
| 01:49:44、01:49:57 | `get_workflow_execution` ×2 | 执行 #9、#10 | V1、V2 结果 | `03.exec9.json`、`03.exec10.json` |
| 01:50:00 | `get_data_table_rows` ×2 | `demo_drafts`、`demo_run_log` | T1 | `t1.demo_drafts.json`、`t1.demo_run_log.json` |
| 01:50:12–01:50:44 | `get_workflow_execution` ×6 | 执行 #11 到 #16 | V3 到 V8 结果 | `03.exec11.json` 到 `03.exec16.json` |
| 01:50:47 | `get_data_table_rows` ×2 | `demo_drafts`、`demo_run_log` | T2 | `t2.demo_drafts.json`、`t2.demo_run_log.json` |
| 01:50:48 | `get_workflow_details` | `03 Draft Review` | 验收序列之后的快照 | `03.post_acceptance.get_workflow_details.json` |
