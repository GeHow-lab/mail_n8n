# S6（第一段）对 n8n 的写操作和执行

按时间顺序列出本阶段对 n8n 做过的每一个写操作（W 编号）和每一次执行（# 编号，和 `runs.md` 一致）。时间是 2026-12-12 的 UTC 时间，取自会话记录里每次调用的时间。对象用名字指代，不写 ID。清单是从会话记录里把每一次 n8n 连接器调用抽出来核过的：一共 35 次调用，1 次写操作、4 次执行、30 次只读。

没有调 `get_instance_context`、`get_instance_activity`、`expand_instance_activity`、`explore_node_resources`，没读 `n8n://instance/context`。没有调 `get_user_preferences`（简报第 8 节第 13 点写的是"可以调"；本阶段改 n8n 只有便签那一句）。搜索只有复测之后的 2 次 `search_workflow_executions`，都带工作流 ID 做条件，没有不带条件的列举。没有发布、下线、归档、删除，没有新建工作流、数据表、文件夹，没有建凭证，没有直接加行、改行的连接器调用。

## 1. 写操作和执行

一共 1 次写操作、4 次执行。执行是 `02 Test Scorer` 3 次（`test_workflow`，钉住 `Run Scorer`、`Scorer Settings`）和 `01 Triage & Draft` 1 次（`execute_workflow`，`executionMode` 是 `manual`）。`03 Draft Review`、`99 Spike` 没有执行。同一时间只有一个执行在跑（每次都等上一次的回执或执行记录显示结束才发下一次，`runs.md` 有每次的开始和结束时间）。

| 时间 | 编号 | 工具 | 对象 | 做了什么 |
|---|---|---|---|---|
| 11:07:10 | W1 | `update_workflow` | `02 Test Scorer` | 第 0 步：1 个 `setNodeParameter`，改便签 `Note Scoring` 的 `content` 里的一句（`step0.md` 第 3 节）。`versionName`、`versionDescription` 没填 |
| 11:08:12 | #1 | `test_workflow` | `02 Test Scorer` | 重置：钉住 `run_id` 空、`reset_demo_data` = `true`。`demo_inbox` 改回 `pending`，删光 `demo_drafts`、`demo_run_log`、`demo_test_results` 的行（`reset.md`） |
| 11:08:40 | #2 | `execute_workflow` | `01 Triage & Draft` | 最终复测：处理 20 封，调模型。写 `demo_drafts` 20 行、`demo_run_log` 20 行，`demo_inbox` 20 行改成 `processed`（`runs.md`、`retest/rows.md`） |
| 11:10:53 | #3 | `test_workflow` | `02 Test Scorer` | 评分第一次：钉住 `run_id` = 复测的批次号、`reset_demo_data` = `false`。`demo_test_results` 加 20 行 |
| 11:10:59 | #4 | `test_workflow` | `02 Test Scorer` | 评分第二次：同 #3。`demo_test_results` 再加 20 行（执行记录里的开始时间是 11:11:00） |

"写了哪几张表、几行"的依据：执行记录里哪些节点运行了（`reset.md`、`runs.md`），加上执行之后读回的表（`reset.md`、`retest/rows.md`）。#4 之后再没有对 n8n 做过写操作或执行，四张表停在 `runs.md` 写的状态。

## 2. 只读调用

原始内容存在本机 `.local/raw/s6/`（不进 git，原文带实例信息）。

| 时间 | 工具 | 对象 | 用途 | 原始内容存成 |
|---|---|---|---|---|
| 11:06:27–11:06:29 | `get_workflow_details` ×4 | 四个工作流 | 第 0 步只读比对（各一次） | `01.s6_start…`、`02.s6_start…`、`03.s6_start…`、`99.s6_start.get_workflow_details.json` |
| 11:06:43 | `get_data_table_rows` ×2 | `demo_drafts`、`demo_run_log` | 第 0 步和 S5 的 T2 比（`rows_start.json`） | `start.demo_drafts.json`、`start.demo_run_log.json`（重置前的这两张表也用这两份，复制成 `pre_reset.` 开头的同名文件） |
| 11:07:15 | `get_workflow_details` | `02 Test Scorer` | W1 之后取回、导出 | `02.s6_step0.get_workflow_details.json` |
| 11:08:02 | `get_data_table_rows` | `demo_inbox` | 重置前 | `pre_reset.demo_inbox.json` |
| 11:08:03 | `get_data_table_rows` | `demo_test_results` | 重置前，只取 `count` | `pre_reset.demo_test_results.count.json` |
| 11:08:15 | `get_workflow_execution` | 执行 #1 | 重置时哪些节点运行了 | `02.exec1.reset.json` |
| 11:08:20–11:08:23 | `get_data_table_rows` ×4 | `demo_inbox`、`demo_drafts`、`demo_run_log`、`demo_test_results` | 重置后读回 | `post_reset.` 开头的 4 份 |
| 11:08:31–11:08:32 | `get_workflow_details` ×2 | `01 Triage & Draft`、`02 Test Scorer` | 执行前快照 | `01.retest_before…`、`02.retest_before.get_workflow_details.json` |
| 11:10:32 | `get_workflow_execution` | 执行 #2 | 是否结束、状态 | `01.exec2.metadata.json` |
| 11:10:39–11:10:41 | `get_data_table_rows` ×3 | `demo_drafts`、`demo_run_log`、`demo_inbox` | 复测读回 | `retest.demo_drafts.json`、`retest.demo_run_log.json`、`retest.demo_inbox.json` |
| 11:11:00 | `get_workflow_execution` | 执行 #3 | 状态补查（`test_workflow` 的回执到了才发 #4；这次读取在发 #4 之后，#3 已在 11:10:55 结束） | `02.exec3.metadata.json` |
| 11:11:05 | `get_workflow_execution` | 执行 #4 | 是否结束、状态 | `02.exec4.metadata.json` |
| 11:11:07 | `get_data_table_rows` | `demo_test_results` | 两次评分读回 | `retest.demo_test_results.json` |
| 11:11:43 | `get_workflow_execution` | 执行 #2，只取 `Claude Model` 节点 | token 数 | `retest.claude_model.json` |
| 11:11:52–11:11:53 | `get_workflow_details` ×2 | `01 Triage & Draft`、`02 Test Scorer` | 评分之后快照（`freeze_check.md`） | `01.retest_after…`、`02.retest_after.get_workflow_details.json` |
| 11:14:01–11:14:04 | `get_workflow_execution` ×2 | 执行 #3、#4，带节点数据（每个节点只取第 1 条） | 评分时重置节点没运行（`reset.md`） | `02.exec3.score1.json`、`02.exec4.score2.json` |
| 11:16:09–11:16:10 | `search_workflow_executions` ×2 | `02 Test Scorer`、`01 Triage & Draft`（按工作流 ID，从 11:00 起） | 核对本阶段的执行只有 #1 到 #4 | `02.executions_after_retest.json`、`01.executions_after_retest.json` |
