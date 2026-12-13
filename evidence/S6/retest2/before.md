# D-025 重跑：动手之前 n8n 的样子

由 `evidence/S6/retest2/make_before.py` 从 `.local/raw/s6/` 里存的只读结果生成（原始文件不进仓库）。这些读取都在改名、建表、重置之前做的（brief_rerun.md 第 3 节）。

## 四个工作流

每个各取一份（`get_workflow_details`），用 `evidence/S4/freeze_compare.py` 脱敏后和 `workflows/` 下的导出逐字节比。

| 工作流 | `active` | 发布状态 | 已归档 | 脱敏后和导出逐字节相同 | versionId 前 8 位 | updatedAt |
|---|---|---|---|---|---|---|
| `01 Triage & Draft` | false | not_published | false | 是 | e877f78e | 2026-12-11T22:09:31.483Z |
| `02 Test Scorer` | false | not_published | false | 是 | a6a7622b | 2026-12-12T11:07:11.306Z |
| `03 Draft Review` | false | not_published | false | 是 | 538018f9 | 2026-12-12T01:46:20.004Z |
| `99 Spike` | false | not_published | false | 是 | f22156bf | 2026-12-12T01:11:50.830Z |

`pinData` 都是空的（不空时 `freeze_compare.py` 判不同）。

## 演示表

| 表 | 行数 | 和什么比 | 不同的格 |
|---|---|---|---|
| `demo_drafts` | 20 | `evidence/S6/retest/rows.json`（11 列，逐格） | 0 |
| `demo_run_log` | 20（`event` 只有 `triage`） | 同上（15 列，逐格） | 0 |
| `demo_inbox` | 20（`status` 都是 `processed`） | `retest/rows.json` 的 `status`、`run_id` | 0 |
| `demo_inbox` | 同上 | `data/demo_inbox.csv` 的 `from_email`、`from_name`、`subject`、`body`、`received_at` | 0 |
| `demo_test_results` | 80（`scored_at` 有 4 个：2026-12-12T11:10:55Z、2026-12-12T11:11:00Z、2026-12-12T18:05:12Z、2026-12-12T18:05:24Z） | D-024 重评分结束时读的全表 | 0（逐行相同） |

## 执行列表

按工作流 ID 查，从 2026-12-12T18:06:00Z 起（D-024 最后一次执行之后）。

| 工作流 | 执行数 |
|---|---|
| `01 Triage & Draft` | 0 |
| `02 Test Scorer` | 0 |
| `03 Draft Review` | 0 |
| `99 Spike` | 0 |

## 结论

和上次交付（D-024 重评分结束）相比没有不同：工作流和导出逐字节相同、都没启用；三张表和上一批的抄本逐格相同，`demo_run_log` 没有 `review` 行，草稿没有被批准或驳回；四个工作流都没有新的执行。用户没有在界面里做过改动，所以重置前不用另存什么（原文照样存在 `.local/raw/s6/rerun_before.*`）。
