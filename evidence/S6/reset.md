# S6 的重置

由 `evidence/S6/make_reset.py` 从 `.local/raw/s6/` 里存的读表结果和执行记录生成（原始文件不进仓库）。数都取自文件：只给 `count` 的读取用连接器返回的 `count`，读全表的按行数。重置 = 执行 `02 Test Scorer`，钉住 `reset_demo_data` = `true`（编号见 `runs.md`）。

## 重置（#1）

| 时候 | 表 | 数的是哪些行 | 行数 |
|---|---|---|---|
| 重置前 | `demo_inbox` | `status` = `pending`（读全表，20 行） | 0 |
| 重置前 | `demo_inbox` | `status` ≠ `pending`（同一次读取） | 20 |
| 重置前 | `demo_drafts` | 全部行（S6 开头读的全表，去掉系统列存在 `rows_start.json`；从那次读到重置之间没有任何执行） | 20 |
| 重置前 | `demo_run_log` | 全部行（同上） | 24 |
| 重置前 | `demo_test_results` | 全部行（只取 `count`；是 S6 开始前表里留下的行） | 40 |
| 重置后 | `demo_inbox` | `status` = `pending` 并且 `run_id` 为空（读全表） | 20 |
| 重置后 | `demo_inbox` | `status` ≠ `pending` 或者 `run_id` 不为空（同一次读取） | 0 |
| 重置后 | `demo_drafts` | 全部行 | 0 |
| 重置后 | `demo_run_log` | 全部行 | 0 |
| 重置后 | `demo_test_results` | 全部行 | 0 |

重置那次执行里运行了的节点：`Run Scorer`、`Scorer Settings`、`Reset Demo Data?`、`Reset Inbox`、`Delete All Drafts`、`Delete All Run Log Rows`、`Delete All Test Results`。
`Reset Demo Data?` 往重置节点（true）送了 1 条，往评分那一路（false）送了 0 条。

结果：`demo_inbox` 20 行都是 `pending`、`run_id` 为空；`demo_drafts`、`demo_run_log`、`demo_test_results` 0 行。

## 两次评分里重置节点没有运行

两次评分都钉住 `reset_demo_data` = `false`。执行记录（`get_workflow_execution`，带节点数据，每个节点只取第 1 条）里：

| 执行 | 用途 | `Reset Demo Data?` 送往 true / false | 运行了的重置节点 | 运行了的评分节点 |
|---|---|---|---|---|
| #3 | 第一次评分 | 0 / 1 | 无 | `Check Run Id`、`Read Expected`、`Read Drafts`、`Read Run Log`、`Score Batch`、`Write Results`、`Summary` |
| #4 | 第二次评分 | 0 / 1 | 无 | `Check Run Id`、`Read Expected`、`Read Drafts`、`Read Run Log`、`Score Batch`、`Write Results`、`Summary` |

问题：无。
