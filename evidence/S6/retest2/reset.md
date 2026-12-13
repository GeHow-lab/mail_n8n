# D-025 重跑的重置

由 `evidence/S6/retest2/make_reset.py` 从 `.local/raw/s6/` 里存的读表结果和执行记录生成（原始文件不进仓库）。数都取自文件：只给 `count` 的读取用连接器返回的 `count`，读全表的按行数。重置 = 执行 `02 Test Scorer`，钉住 `reset_demo_data` = `true`（编号见 `evidence/S6/runs.md`）。

## 重置（#7）

| 时候 | 表 | 数的是哪些行 | 行数 |
|---|---|---|---|
| 重置前 | `demo_inbox` | `status` = `pending`（读全表，20 行） | 0 |
| 重置前 | `demo_inbox` | `status` ≠ `pending`（同一次读取） | 20 |
| 重置前 | `demo_drafts` | 全部行（动手之前读的全表，见 `before.md`；从那次读到重置之间没有任何执行） | 20 |
| 重置前 | `demo_run_log` | 全部行（同上） | 20 |
| 重置前 | `demo_test_results` | 全部行（同上；D-024 留下的 4 次评分） | 80 |
| 重置后 | `demo_inbox` | `status` = `pending` 并且 `run_id` 为空（读全表） | 20 |
| 重置后 | `demo_inbox` | `status` ≠ `pending` 或者 `run_id` 不为空（同一次读取） | 0 |
| 重置后 | `demo_drafts` | 全部行 | 0 |
| 重置后 | `demo_run_log` | 全部行 | 0 |
| 重置后 | `demo_test_results` | 全部行 | 0 |

重置那次执行里运行了的节点：`Run Scorer`、`Scorer Settings`、`Reset Demo Data?`、`Reset Inbox`、`Delete All Drafts`、`Delete All Run Log Rows`、`Delete All Test Results`。
`Reset Demo Data?` 往重置节点（true）送了 1 条，往评分那一路（false）送了 0 条。

结果：`demo_inbox` 20 行都是 `pending`、`run_id` 为空；`demo_drafts`、`demo_run_log`、`demo_test_results` 0 行。

## 评分里重置节点没有运行

两次评分都钉住 `reset_demo_data` = `false`。执行记录（`get_workflow_execution`，带节点数据）只取了几个节点：#9 取 `Run Scorer`、`Scorer Settings`、`Reset Demo Data?`、`Reset Inbox`、`Delete All Drafts`、`Delete All Run Log Rows`、`Delete All Test Results`、`Check Run Id`、`Summary`；#10 再加 `Read Expected`。表里：

| 执行 | 用途 | `Reset Demo Data?` 送往 true / false | 运行了的重置节点 | 运行了的评分节点 |
|---|---|---|---|---|
| #9 | 第 1 次评分（D-025 的预期） | 0 / 1 | 无 | `Check Run Id`、`Summary` |
| #10 | 第 2 次评分（D-026 改回以后，最终） | 0 / 1 | 无 | `Check Run Id`、`Read Expected`、`Summary` |

#10 的 `Read Expected` 输出 20 行，E-018 那一行的 `must_not_include` 是 `Hollis|Brandt-Yee;velvet|cushion;trk:none;ord:ORD-10427;date:none;amount:none`：带 `date:none`，评分读的是换回去的表。

没有取的节点（#9 的 `Read Expected`，两次的 `Read Drafts`、`Read Run Log`、`Score Batch`、`Write Results`）不在表里；`Summary` 都运行了。#9 之后读回 `demo_test_results` 是 20 行、1 个 `scored_at`（`results_d025.json`），#10 之后是 40 行、2 个 `scored_at`，前 20 行和 #9 之后读的逐格相同（`results.json`）。

问题：无。
