# S4 对 n8n 的写操作和执行

按时间顺序列出本阶段对 n8n 做过的每一个写操作（W 编号）和每一次执行（# 编号，和 `runs.md` 一致）。时间是 UTC。对象用名字指代，不写 ID。没有调 `get_instance_context`、`get_instance_activity`、`expand_instance_activity`，也没读 `n8n://instance/context`。

## 1. 写操作和执行

| 时间 | 编号 | 工具 | 对象 | 做了什么 |
|---|---|---|---|---|
| 21:17:26 | W1 | `update_workflow` | `01 Triage & Draft` | 第 0 步：4 个 `setNodeParameter` 改 `Note Input 1`、`Note Core`、`Note Output`、`Note Log` 的 `content`（`step0.md` 第 2 节） |
| 21:21:34 | W2 | `create_workflow_from_code` | `02 Test Scorer`（新建，在 `Support Email Triage (demo)` 文件夹里） | 建骨架：`Run Scorer`（手动触发）和 `Scorer Settings`；ID 马上记进 `.local/n8n_ids.json` |
| 21:23:16 | W3 | `update_workflow` | `02 Test Scorer` | 加评分路径：`Check Run Id`、`Read Expected`、`Read Drafts`、`Read Run Log`、`Score Batch`（先放占位代码）、`Write Results`、`Summary`，设置三个读表节点只跑一次、没有行也往下走，按顺序连线 |
| 21:25:17 | W4 | `update_workflow` | `02 Test Scorer` | `Score Batch` 写入评分代码。取回核对：不一致（48 处 `\uXXXX` 写法被服务器换成了字符本身），见 `scorer_check.md` |
| 21:26:09 | W5 | `update_workflow` | `02 Test Scorer` | 试写法：`Score Batch` 临时放 6 行注释，看哪种写法能原样存下（结果见 `scorer_check.md`）。不是评分代码，W7 换回 |
| 21:26:33 | W6 | `update_workflow` | `02 Test Scorer` | 试写法 2：把 `Summary` 的位置、`Check Run Id` 的 mode 设成原值（不改内容），看改别的节点会不会再动 `Score Batch` 存的文字：没动 |
| 21:29:59 | W7 | `update_workflow` | `02 Test Scorer` | `Score Batch` 重新写入评分代码（48 处按 W5 试出的写法发）。取回核对：和 `scripts/scoring.js` 的纯函数部分加外壳逐字相同，`check_scorer.py` 找到纯函数部分 1 次 |
| 21:31:14 | #1 | `test_workflow` | `02 Test Scorer` | 试评 S3 的 A 批（钉住 `Run Scorer`、`Scorer Settings`）。`demo_test_results` 加 20 行 |
| 21:31:55 | #2 | `test_workflow` | `02 Test Scorer` | 试评 S3 的 C 批。`demo_test_results` 加 20 行 |
| 21:33:20 | #3 | `test_workflow` | `02 Test Scorer` | Unicode 探针（钉住 `Scorer Settings`、`Read Drafts`、`Read Run Log`，批次号 `R-PROBE`）。`demo_test_results` 加 20 行 |
| 21:35:00 | W8 | `update_workflow` | `02 Test Scorer` | 加重置入口：`Scorer Settings` 加 `reset_demo_data`（默认 `false`）；加 If 节点 `Reset Demo Data?` 和 `Reset Inbox`、`Delete All Drafts`、`Delete All Run Log Rows`、`Delete All Test Results`；改连线（`Scorer Settings` → If，false → `Check Run Id`，true → 四个重置节点）；加 3 个便签。取回核对：`check_scorer.py` 退出 0，重置节点的表名和操作自己看过 |
| 21:35:27 | #4 | `test_workflow` | `02 Test Scorer` | 只钉 `Run Scorer`，`Scorer Settings` 用导出的默认值：停在 `Check Run Id`（批次号空），重置节点没运行，没写表 |
| 21:35:37 | #5 | `test_workflow` | `02 Test Scorer` | 试评 S3 的 D 批，走新加的 If 的 false 输出。重置节点没运行。`demo_test_results` 加 20 行 |
| 21:40:28 | #6 | `test_workflow` | `02 Test Scorer` | 重置 1（钉住 `reset_demo_data` = `true`）：`demo_inbox` 20 行改成 `pending`、`run_id` 空；删掉 `demo_drafts` 28 行、`demo_run_log` 28 行、`demo_test_results` 80 行（`reset.md`） |
| 21:41:13 | #7 | `execute_workflow`（manual） | `01 Triage & Draft` | 第 1 轮，20 封：`demo_drafts` 加 20 行，`demo_run_log` 加 20 行，`demo_inbox` 20 行改成 `processed` |
| 21:42:51 | #8 | `test_workflow` | `02 Test Scorer` | 第 1 轮第一次评分。`demo_test_results` 加 20 行 |
| 21:42:58 | #9 | `test_workflow` | `02 Test Scorer` | 第 1 轮第二次评分。`demo_test_results` 加 20 行 |
| 22:05:33 | W9 | `update_workflow` | `01 Triage & Draft` | 调优第 1 版：2 个 `setNodeParameter`。`Triage Agent` 的 `options.systemMessage` 换成改过第 34 行的提示词（`failures.md` 1.4）；`Test Settings` 的 `only_email_ids` 改成 `E-018`。取回核对：`check_prompt.py` 退出 0，和提交过的导出比只差这两处 |
| 22:06:11 | #10 | `test_workflow` | `02 Test Scorer` | 重置 2：`demo_inbox` 20 行改成 `pending`、`run_id` 空；删掉 `demo_drafts` 20 行、`demo_run_log` 20 行、`demo_test_results` 40 行 |
| 22:06:32 | #11 | `execute_workflow`（manual） | `01 Triage & Draft` | 调优重跑 tune1，只有 E-018：`demo_drafts`、`demo_run_log` 各加 1 行，`demo_inbox` 1 行改成 `processed` |
| 22:08:09 | #12 | `test_workflow` | `02 Test Scorer` | 重置 3：`demo_inbox` 1 行改回 `pending`（20 行都写一遍）；删掉 `demo_drafts` 1 行、`demo_run_log` 1 行 |
| 22:08:33 | #13 | `execute_workflow`（manual） | `01 Triage & Draft` | 调优重跑 tune2，只有 E-018：同 #11 |
| 22:09:31 | W10 | `update_workflow` | `01 Triage & Draft` | 1 个 `setNodeParameter`：`Test Settings` 的 `only_email_ids` 改回空（默认值）。取回、脱敏、重新导出 `workflows/01_triage_and_draft.json`：和第 0 步的导出比只差系统提示词，`check_prompt.py`、`check_segments.py` 退出 0 |
| 22:12:48 | #14 | `test_workflow` | `02 Test Scorer` | 重置 4：`demo_inbox` 1 行改回 `pending`（20 行都写一遍）；删掉 `demo_drafts` 1 行、`demo_run_log` 1 行 |
| 22:13:40 | #15 | `execute_workflow`（manual） | `01 Triage & Draft` | 第 2 轮，20 封：`demo_drafts` 加 20 行，`demo_run_log` 加 20 行，`demo_inbox` 20 行改成 `processed` |
| 22:15:32 | #16 | `test_workflow` | `02 Test Scorer` | 第 2 轮第一次评分。`demo_test_results` 加 20 行 |
| 22:15:37 | #17 | `test_workflow` | `02 Test Scorer` | 第 2 轮第二次评分。`demo_test_results` 加 20 行 |
| 22:27:14 | #18 | `test_workflow` | `02 Test Scorer` | 重置 5：`demo_inbox` 20 行改回 `pending`、`run_id` 空；删掉 `demo_drafts` 20 行、`demo_run_log` 20 行、`demo_test_results` 40 行 |
| 22:27:48 | #19 | `execute_workflow`（manual） | `01 Triage & Draft` | 第 3 轮，20 封：`demo_drafts` 加 20 行，`demo_run_log` 加 20 行，`demo_inbox` 20 行改成 `processed` |
| 22:29:36 | #20 | `test_workflow` | `02 Test Scorer` | 第 3 轮第一次评分。`demo_test_results` 加 20 行 |
| 22:29:41 | #21 | `test_workflow` | `02 Test Scorer` | 第 3 轮第二次评分。`demo_test_results` 加 20 行 |

## 2. 只读调用

| 工具 | 次数 | 对象 | 用途 |
|---|---|---|---|
| `get_user_preferences` | 1 | 本作品的项目 | 动手前看偏好：返回空（没有保存的偏好） |
| `get_workflow_details` | 9 | `01 Triage & Draft` | 第 0 步改之前、改之后各取一次；第 1 轮、第 2 轮、第 3 轮执行前各取快照一次；W9 之前看一次状态（只取执行所需的信息），W9、W10 之后各取一次核对；第 3 轮之后取最后一份快照（`freeze_check.md`、`export.md`） |
| `search_data_tables` | 1 | `demo_test_results`（按名字查） | 只读核对列名和类型（`design.md`） |
| `get_workflow_sdk_reference` | 1 | 无 | 建 `02 Test Scorer` 骨架前读 SDK 写法 |
| `get_node_types` | 3 | 数据表节点（读、加、改、删行）、Code、Set、If 节点 | 核对节点参数的写法 |
| `validate_workflow` | 1 | 骨架代码（未保存） | 建之前先校验 |
| `get_workflow_details` | 6 | `02 Test Scorer` | W4、W5、W6、W7、W8 之后各取一次核对；第 3 轮之后取最后一次（`export.md`） |
| `get_workflow_execution` | 18 | `02 Test Scorer` 的 #1 到 #6、#8、#9、#10、#12、#14、#16、#17、#18、#20、#21 | 取执行结果（只取需要的节点），原文存进 `.local/raw/`，不进仓库 |
| `get_workflow_execution` | 13 | `01 Triage & Draft` 的 #7、#11、#13、#15、#19 | 只看状态的：#7、#11、#13 各一次，#15 三次、#19 两次（等它跑完）；只取 `Claude Model` 节点算 token 的：每次执行一次（存文件，用脚本汇总） |
| `get_data_table_rows` | 7 | `demo_inbox`、`demo_drafts`、`demo_run_log`、`demo_test_results` | 重置 1 之前读回并存下（`reset.md`） |
| `get_data_table_rows` | 5 | 同上四张表 | 重置 1 之后核对（`reset.md`） |
| `get_data_table_rows` | 4 | `demo_drafts`、`demo_run_log`、`demo_inbox`；`demo_test_results` | 第 1 轮之后读回三张表（第 3 步）；两次评分之后读回评分结果（第 4 步） |
| `get_data_table_rows` | 10 | `demo_inbox`、`demo_drafts`、`demo_run_log`、`demo_test_results` | 重置 2 之前数行数、之后核对（`reset.md`） |
| `get_data_table_rows` | 6 | `demo_drafts`、`demo_run_log`、`demo_inbox` | tune1、tune2 之后各读回三张表（`tuning/`） |
| `get_data_table_rows` | 6 | 同上四张表 | 重置 3 之前数 `demo_test_results`，之后核对四张表（`reset.md`） |
| `get_data_table_rows` | 6 | 同上四张表 | 重置 4 之前数 `demo_test_results`（另外三张表用 tune2 之后的读回），之后核对四张表（`reset.md`） |
| `get_data_table_rows` | 4 | `demo_drafts`、`demo_run_log`、`demo_inbox`；`demo_test_results` | 第 2 轮之后读回三张表（第 3 步）；两次评分之后读回评分结果（第 4 步） |
| `get_data_table_rows` | 10 | 同上四张表 | 重置 5 之前数五个数（第 2 轮的行之前已经整份存下），之后核对四张表（`reset.md`） |
| `get_data_table_rows` | 4 | `demo_drafts`、`demo_run_log`、`demo_inbox`；`demo_test_results` | 第 3 轮之后读回三张表（第 3 步）；两次评分之后读回评分结果（第 4 步） |

合计：写操作 10 次（W1 到 W10，9 次 `update_workflow`、1 次 `create_workflow_from_code`），执行 21 次（#1 到 #21：`02 Test Scorer` 16 次，`01 Triage & Draft` 5 次）。W10（22:09:31）之后没有改过任何工作流。只读调用 115 次（上表各行相加）。

返工 1（2026-12-11，完整审查第 1 轮之后）：只改文字，没有调用 n8n 连接器的任何工具，没有写操作，也没有执行。

返工 2（2026-12-12，用户裁定之后）：只改文字，没有调用 n8n 连接器的任何工具，没有写操作，也没有执行。
