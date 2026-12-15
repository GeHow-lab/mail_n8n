# S6（第一段）对 n8n 的写操作和执行

按时间顺序列出本阶段对 n8n 做过的每一个写操作（W 编号）和每一次执行（# 编号，和 `runs.md` 一致）。第 1、2 节是第一段交付（2026-12-12 11:06 到 11:16）；第 3 节是 D-024 返工（2026-12-12 18:01 到 18:12），编号接着往下。第 4 节是 D-025 重跑（2026-12-13），编号再接着往下；第 5 节是 D-026 换回表、再评分（2026-12-13）；全阶段的最新总数见第 5 节开头（第 9 节改布局又加了 W10、W11，之后的总数见第 9 节开头）。第 6 节是之后的第二步（没有 n8n 操作），附 `02` 每次钉住了哪些节点的核对。下面这一段说的是第一段交付。时间是 2026-12-12 的 UTC 时间，取自会话记录里每次调用的时间。对象用名字指代，不写 ID。清单是从会话记录里把每一次 n8n 连接器调用抽出来核过的：一共 35 次调用，1 次写操作、4 次执行、30 次只读。

没有调 `get_instance_context`、`get_instance_activity`、`expand_instance_activity`、`explore_node_resources`，没读 `n8n://instance/context`。没有调 `get_user_preferences`（简报第 8 节第 13 点写的是"可以调"；本阶段改 n8n 只有便签那一句）。搜索只有复测之后的 2 次 `search_workflow_executions`，都带工作流 ID 做条件，没有不带条件的列举。没有发布、下线、归档、删除，没有新建工作流、数据表、文件夹，没有建凭证，没有直接加行、改行的连接器调用。

## 1. 写操作和执行

一共 1 次写操作、4 次执行。执行是 `02 Test Scorer` 3 次（`test_workflow`，钉住 `Run Scorer`、`Scorer Settings`）和 `01 Triage & Draft` 1 次（`execute_workflow`，`executionMode` 是 `manual`）。`03 Draft Review`、`99 Spike` 没有执行。同一时间只有一个执行在跑（每次都等上一次的回执或执行记录显示结束才发下一次，`runs.md` 有每次的开始和结束时间）。

| 时间 | 编号 | 工具 | 对象 | 做了什么 |
|---|---|---|---|---|
| 11:07:10 | W1 | `update_workflow` | `02 Test Scorer` | 第 0 步：1 个 `setNodeParameter`，改便签 `Note Scoring` 的 `content` 里的一句（`step0.md` 第 3 节）。`versionName`、`versionDescription` 没填 |
| 11:08:12 | #1 | `test_workflow` | `02 Test Scorer` | 重置：钉住 `run_id` 空、`reset_demo_data` = `true`。`demo_inbox` 改回 `pending`，删光 `demo_drafts`、`demo_run_log`、`demo_test_results` 的行（`reset.md`） |
| 11:08:40 | #2 | `execute_workflow` | `01 Triage & Draft` | 12 月 12 日那一轮（当时叫最终复测）：处理 20 封，调模型。写 `demo_drafts` 20 行、`demo_run_log` 20 行，`demo_inbox` 20 行改成 `processed`（`runs.md`、`retest/rows.md`） |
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

## 3. D-024 返工（2026-12-12 18:01 到 18:12）

按 `brief_addendum2.md` 第 3、4 节。会话记录里抽出来核过：这次一共 29 次 n8n 连接器调用，**3 次写操作、2 次执行、24 次只读**。写操作只碰 `demo_expected` 这一张表（旧表改名、按原名新建、加 20 行），没有改任何工作流，没有删表、删行、改行，没有碰别的演示表、9 张旧的 `demo_retired_` 表和 `demo_spike`；线索台的工作流和表没有读、改、执行。没有调 `get_instance_context`、`get_instance_activity`、`expand_instance_activity`、`explore_node_resources`。搜索 6 次：`search_data_tables` 按名字 `demo_expected` 1 次（只返回 `demo_expected` 1 张表），`search_workflow_executions` 按工作流 ID 5 次。动手之前调了 `get_user_preferences`（服务器的说明要求改东西之前先调），返回没有偏好。

### 3.1 写操作和执行

| 时间 | 编号 | 工具 | 对象 | 做了什么 |
|---|---|---|---|---|
| 18:01:48 | W2 | `rename_data_table` | 旧的 `demo_expected` | 改名成 `demo_retired_s6_expected`（返回 "Data table renamed to 'demo_retired_s6_expected'"）。旧表不删，留给用户 |
| 18:01:52 | W3 | `create_data_table` | 新的 `demo_expected` | 按原名新建，9 列，名字、顺序、类型（都是 `string`）和旧表相同：`email_id`、`category`、`order_id`、`order_fact_columns`、`expected_route`、`required_tools`、`must_include`、`must_not_include`、`rationale` |
| 18:04:11 | W4 | `add_data_table_rows` | 新的 `demo_expected` | 加 20 行，每格是改后的 `data/demo_expected.csv` 的原样字符串（返回 `insertedCount` 20） |
| 18:05:10 | #5 | `test_workflow` | `02 Test Scorer` | 重评第一次：钉住 `Run Scorer`、`Scorer Settings`（`run_id` = `R-20261212T110840Z-aa75da75`，`reset_demo_data` = `false`）。`demo_test_results` 加 20 行，`scored_at` 2026-12-12T18:05:12Z |
| 18:05:23 | #6 | `test_workflow` | `02 Test Scorer` | 重评第二次：同 #5。`demo_test_results` 再加 20 行，`scored_at` 2026-12-12T18:05:24Z |

#5、#6 之前的确认（补充 2 第 1 节第 1 条）：W2 之前取回的 `02` 和导出逐字节相同（3.3）；导出里 `Reset Demo Data?` 的条件是 `reset_demo_data` 为 true，true 输出连四个重置节点，false 输出连 `Check Run Id`；钉住的值是布尔的 `false`。#5、#6 执行完各读一次带节点数据的执行记录（只取 `Reset Demo Data?`、四个重置节点和 `Check Run Id`）：`Reset Demo Data?` 的第一个输出是空的、第二个输出带着钉住的那一项，`Check Run Id` 的上游是 `Reset Demo Data?` 的第二个输出；四个重置节点不在运行记录里。#5 在 18:05:12.855 结束，#6 在 18:05:24.574 开始，隔约 11.7 秒，两次的 `scored_at` 不同。

### 3.2 只读调用

原始内容存在本机 `.local/raw/s6/`（不进 git）。

| 时间 | 工具 | 对象 | 用途 | 原始内容存成 |
|---|---|---|---|---|
| 18:01:11 | `get_user_preferences` | - | 改东西之前先取偏好 | `d024.get_user_preferences.json` |
| 18:01:12 | `search_data_tables`（按名字 `demo_expected`） | - | 找旧表 | `d024.search_data_tables.json` |
| 18:01:16 | `get_data_table_rows` | 旧的 `demo_expected` | 改之前读回，和提交 `3c74dbf` 的 CSV 逐格比 | `d024_before.demo_expected.json` |
| 18:01:28–18:01:29 | `get_data_table_rows` ×2 | `demo_drafts`、`demo_run_log` | 重评之前和 `retest/rows.json` 逐格比（补充 2 第 4 节第 1 点） | `d024_pre.demo_drafts.json`、`d024_pre.demo_run_log.json` |
| 18:01:39–18:01:40 | `get_workflow_details` ×4 | 四个工作流 | 动手之前的快照 | `01.d024_start…`、`02.d024_start…`、`03.d024_start…`、`99.d024_start.get_workflow_details.json` |
| 18:04:14 | `get_data_table_rows` | 新的 `demo_expected` | W4 之后读回 | `d024_after.demo_expected.json` |
| 18:05:15 | `get_workflow_execution` | 执行 #5 | 状态 | `02.d024_rescore1.meta.json` |
| 18:05:19 | `get_workflow_execution` | 执行 #5，带节点数据 | 重置节点没运行 | `02.d024_rescore1.exec.json` |
| 18:05:28 | `get_workflow_execution` | 执行 #6，带节点数据 | 重置节点没运行 | `02.d024_rescore2.exec.json` |
| 18:05:28 | `get_data_table_rows` | `demo_test_results` | 重评之后读回（80 行） | `d024_rescore.demo_test_results.json` |
| 18:06:30–18:06:32 | `get_workflow_details` ×4 | 四个工作流 | 做完之后的快照 | `01.d024_end…`、`02.d024_end…`、`03.d024_end…`、`99.d024_end.get_workflow_details.json` |
| 18:06:36–18:06:42 | `search_workflow_executions` ×5 | `02`（从 17:56 起、从 11:12 起各一次）、`01`、`03`、`99 Spike`（从 11:12 起） | 核对这次的执行只有 #5、#6 | `02.executions_rescore_from_1756.json`、`02.executions_after_rescore.json`、`01.…`、`03.…`、`99.executions_after_rescore.json` |
| 18:11:46 | `get_workflow_execution` | 执行 #6，只取 `Summary` | 分镜镜头 7 照实际输出写 | `02.d024_rescore2.summary.json` |

执行列表：`02` 从 11:12 起只有 #5、#6 两次，都是 `success`、`manual`；`01`、`03`、`99 Spike` 从 11:12 起没有执行。

### 3.3 逐格比和快照

新表读回，用 `evidence/S6/rescore/compare_expected.py` 逐格比（为什么用这份复制的脚本、改了哪些，见 `rescore/scripts_diff.md`）：

命令：`python3 evidence/S6/rescore/compare_expected.py --raw .local/raw/s6/d024_after.demo_expected.json ; echo "exit=$?"`

```
demo_expected: csv rows 20, read-back rows 20 (count 20), columns 9, cells compared 180, mismatches 0
TOTAL mismatches: 0
exit=0
```

反证：同一份读回对提交 `3c74dbf` 的 CSV（`git show 3c74dbf:data/demo_expected.csv` 存到临时目录）比，应当正好是改过的 37 格：

命令：`python3 evidence/S6/rescore/compare_expected.py --raw .local/raw/s6/d024_after.demo_expected.json --csv <临时目录>/expected_3c74dbf.csv ; echo "exit=$?"`

```
demo_expected: csv rows 20, read-back rows 20 (count 20), columns 9, cells compared 180, mismatches 37
    E-001.must_not_include: csv 'trk:TRK-48213097;ord:ORD-10412;date:2026-12-06|2026-12-08|2026-12-12;amount:89.00' != n8n 'trk:TRK-48213097;ord:ORD-10412;date:2026
    E-001.rationale: csv "The tracking number TRK-48213097 appears in the subject or body. The date 2026-12-12 (December 12) appears in the subject or body. No trac
    …（共 37 条，每条截到 160 个字符，后面 34 条略）
TOTAL mismatches: 37
exit=1
```

旧表在改名之前的读回对提交 `3c74dbf` 的 CSV：

命令：`python3 evidence/S6/rescore/compare_expected.py --raw .local/raw/s6/d024_before.demo_expected.json --csv <临时目录>/expected_3c74dbf.csv ; echo "exit=$?"`

```
demo_expected: csv rows 20, read-back rows 20 (count 20), columns 9, cells compared 180, mismatches 0
TOTAL mismatches: 0
exit=0
```

`scripts/compare_readback.py` 原件也跑了一次：临时目录里只放新表的读回（文件名按原件的规矩 `d024_demo_expected.get_data_table_rows.json`）。原件先比 `demo_expected`，再找 `demo_inbox` 的读回，找不到就退出 2；`demo_drafts`、`demo_run_log`、`demo_test_results` 现在故意留着复测那一批，原件要求它们是空的，所以原件在现在的实例上不可能退出 0。

命令：`python3 scripts/compare_readback.py --raw-dir <临时目录>/orig_cmp --prefix d024_ ; echo "exit=$?"`

```
demo_expected: csv rows 20, read-back rows 20 (count 20), columns 9, cells compared 180, mismatches 0
missing read-back file for demo_inbox
exit=2
```

四个工作流：动手之前（`*.d024_start…`）和做完之后（`*.d024_end…`）的取回各用 `scripts/sanitize_export.py` 脱敏，和 `workflows/` 下的导出 `cmp`，8 次都逐字节相同（退出 0）。导出这次没有重新生成（`export.md`）。

`.local/n8n_ids.json`：新表的编号记在 `demo_expected` 下，旧表的编号挪到 `demo_retired_s6_expected` 下（改之前的备份是 `.local/n8n_ids.before_d024.json`）。编号不进仓库。

## 4. D-025 重跑（2026-12-13 13:15 到 13:24）

按 `brief_rerun.md` 第 3、4 节。时间是 2026-12-13 的 UTC 时间，取自会话记录里每次调用的时间。会话记录里抽出来核过：这次一共 44 次 n8n 连接器调用，**3 次写操作、3 次执行、38 次只读**。写操作只碰 `demo_expected` 这一张表（旧表改名、按原名新建、加 20 行），没有改任何工作流（没有用 `update_workflow`），没有删表、删行、直接改行，没有碰 10 张旧的 `demo_retired_` 表和 `demo_spike`；线索台的工作流和表没有读、改、执行。没有调 `get_instance_context`、`get_instance_activity`、`expand_instance_activity`、`explore_node_resources`，没有开浏览器。搜索 9 次：`search_data_tables` 按名字 `demo_expected` 1 次（只返回 `demo_expected` 1 张表），`search_workflow_executions` 按工作流 ID 8 次。动手之前调了 `get_user_preferences`，返回没有偏好。同一时间只有一个执行在跑。

（D-026 之后的总数见第 5 节开头。）全阶段到这里一共：写操作 7 次（W1 到 W7），执行 9 次（#1 到 #9；`01 Triage & Draft` 2 次：#2、#8；`02 Test Scorer` 7 次），`03 Draft Review`、`99 Spike` 没有执行。

### 4.1 写操作和执行

| 时间 | 编号 | 工具 | 对象 | 做了什么 |
|---|---|---|---|---|
| 13:20:16 | W5 | `rename_data_table` | 旧的 `demo_expected` | 改名成 `demo_retired_s6b_expected`（返回 "Data table renamed to 'demo_retired_s6b_expected'"）。旧表不删，留给用户（等用户删的旧表变成 11 张） |
| 13:20:20 | W6 | `create_data_table` | 新的 `demo_expected` | 按原名新建，9 列，名字、顺序、类型（都是 `string`）和旧表相同：`email_id`、`category`、`order_id`、`order_fact_columns`、`expected_route`、`required_tools`、`must_include`、`must_not_include`、`rationale` |
| 13:21:04 | W7 | `add_data_table_rows` | 新的 `demo_expected` | 加 20 行，每格是改后的 `data/demo_expected.csv`（提交 a575ad4）的原样字符串（返回 `insertedCount` 20） |
| 13:21:18 | #7 | `test_workflow` | `02 Test Scorer` | 重置：钉住 `Run Scorer`、`Scorer Settings`（`run_id` 空，`reset_demo_data` = `true`）。`demo_inbox` 改回 `pending`，删光 `demo_drafts`、`demo_run_log`、`demo_test_results` 的行（`retest2/reset.md`） |
| 13:21:48 | #8 | `execute_workflow` | `01 Triage & Draft` | 整套 20 封（`executionMode` 是 `manual`），调模型。写 `demo_drafts` 20 行、`demo_run_log` 20 行，`demo_inbox` 20 行改成 `processed`（执行记录里的开始时间是 13:21:49；`retest2/rows.md`） |
| 13:23:26 | #9 | `test_workflow` | `02 Test Scorer` | 评分（n8n 里只这 1 次，用户指定）：钉住 `run_id` = `R-20261213T132149Z-6e14075c`、`reset_demo_data` = `false`。`demo_test_results` 加 20 行，`scored_at` 2026-12-13T13:23:29Z（执行记录里的开始时间是 13:23:27） |

#9 之后读了一次带节点数据的执行记录（只取 `Run Scorer`、`Scorer Settings`、`Reset Demo Data?`、四个重置节点、`Check Run Id`、`Summary`）：`Reset Demo Data?` 往 true 送 0 条、往 false 送 1 条；四个重置节点不在运行记录里（`retest2/reset.md`）。#8 在 13:22:43 结束之后才发 #9。

### 4.2 只读调用

原始内容存在本机 `.local/raw/s6/`（不进 git）。

| 时间 | 工具 | 对象 | 用途 | 原始内容存成 |
|---|---|---|---|---|
| 13:15:35 | `get_user_preferences` | - | 改东西之前先取偏好 | `rerun.get_user_preferences.json` |
| 13:15:35–13:15:37 | `get_workflow_details` ×4 | 四个工作流 | 动手之前的快照（`retest2/before.md`） | `01.rerun_before…`、`02.rerun_before…`、`03.rerun_before…`、`99.rerun_before.get_workflow_details.json` |
| 13:15:52–13:15:54 | `get_data_table_rows` ×4 | `demo_drafts`、`demo_run_log`、`demo_inbox`、`demo_test_results` | 动手之前的现状，和上一批的抄本比（`retest2/before.md`） | `rerun_before.demo_drafts.json` 等 4 个 |
| 13:15:59–13:16:01 | `search_workflow_executions` ×4 | 四个工作流（从 2026-12-12 18:06 起） | 动手之前有没有新的执行（都是 0 条） | `01.rerun_before.executions.json` 等 4 个 |
| 13:20:04 | `search_data_tables`（按名字 `demo_expected`） | - | 找旧表 | `rerun.search_data_tables.json` |
| 13:20:05 | `get_data_table_rows` | 旧的 `demo_expected` | 改名之前读回，和提交 7812467 的 CSV 逐格比 | `rerun_pre.demo_expected.json` |
| 13:21:04 | `get_data_table_rows` | 新的 `demo_expected` | W7 之后读回 | `rerun_after.demo_expected.json` |
| 13:21:21 | `get_workflow_execution` | 执行 #7 | 状态 | `02.rerun_exec_reset.meta.json` |
| 13:21:22–13:21:25 | `get_data_table_rows` ×4 | `demo_inbox`、`demo_drafts`、`demo_run_log`、`demo_test_results` | 重置之后读回 | `rerun_post_reset.demo_inbox.json` 等 4 个 |
| 13:21:29 | `get_workflow_execution` | 执行 #7，带节点数据（每个节点只取 1 条） | 哪些节点运行了 | `02.rerun_exec_reset.json` |
| 13:21:38–13:21:39 | `get_workflow_details` ×2 | `01`、`02` | 执行之前的快照（`retest2/freeze_check.md`） | `01.rerun_pre_exec…`、`02.rerun_pre_exec.get_workflow_details.json` |
| 13:22:10、13:23:10 | `get_workflow_execution` ×2 | 执行 #8 | 等它结束（第一次 `running`，第二次 `success`） | `01.rerun_exec.meta.json`（第二次） |
| 13:23:13–13:23:15 | `get_data_table_rows` ×3 | `demo_drafts`、`demo_run_log`、`demo_inbox` | #8 之后读回 | `rerun.demo_drafts.json`、`rerun.demo_run_log.json`、`rerun.demo_inbox.json` |
| 13:23:32 | `get_workflow_execution` | 执行 #9，带节点数据（只取 9 个节点） | 重置节点没运行 | `02.rerun_exec_score.json` |
| 13:23:33 | `get_data_table_rows` | `demo_test_results` | 评分之后读回（20 行） | `rerun.demo_test_results.json` |
| 13:23:42 | `get_workflow_execution` | 执行 #8，只取 `Claude Model` | token；返回太长，连接器的结果直接存成文件，没有读进对话，用 `retest2/sum_tokens.py` 汇总 | `rerun.claude_model.json` |
| 13:23:54 | `get_workflow_details` ×2 | `01`、`02` | 评分之后的快照（`retest2/freeze_check.md`） | `01.rerun_after…`、`02.rerun_after.get_workflow_details.json` |
| 13:23:55–13:23:57 | `search_workflow_executions` ×4 | `01`、`02`（从 2026-12-13 13:14 起），`03`、`99 Spike`（从 2026-12-12 18:06 起） | 核对这次的执行只有 #7、#8、#9 | `01.rerun_after.executions.json` 等 4 个 |

执行列表：`02` 从 13:14 起只有 #7、#9 两次，`01` 只有 #8 一次，都是 `success`、`manual`；`03`、`99 Spike` 从 2026-12-12 18:06 起没有执行。

### 4.3 逐格比

新表读回，用 `evidence/S6/rescore/compare_expected.py` 带参数直接用（没有复制）：

命令：`python3 evidence/S6/rescore/compare_expected.py --raw .local/raw/s6/rerun_after.demo_expected.json ; echo "exit=$?"`

```
demo_expected: csv rows 20, read-back rows 20 (count 20), columns 9, cells compared 180, mismatches 0
TOTAL mismatches: 0
exit=0
```

反证：同一份读回对提交 7812467（D-025 改之前）的 CSV（`git show 7812467:data/demo_expected.csv` 存到临时目录）比，应当正好是改过的 2 格：

命令：`python3 evidence/S6/rescore/compare_expected.py --raw .local/raw/s6/rerun_after.demo_expected.json --csv <临时目录>/expected_7812467.csv ; echo "exit=$?"`

```
demo_expected: csv rows 20, read-back rows 20 (count 20), columns 9, cells compared 180, mismatches 2
    E-018.must_not_include: csv 'Hollis|Brandt-Yee;velvet|cushion;trk:none;ord:ORD-10427;date:none;amount:none' != n8n 'Hollis|Brandt-Yee;velvet|cushion;trk:none;or
    E-018.rationale: csv "The draft subject and body are empty (fixed rule for escalate rows). Does not name the order's owner (Hollis, Brandt-Yee). Does not name t
TOTAL mismatches: 2
exit=1
```

旧表在改名之前的读回对提交 7812467 的 CSV：

命令：`python3 evidence/S6/rescore/compare_expected.py --raw .local/raw/s6/rerun_pre.demo_expected.json --csv <临时目录>/expected_7812467.csv ; echo "exit=$?"`

```
demo_expected: csv rows 20, read-back rows 20 (count 20), columns 9, cells compared 180, mismatches 0
TOTAL mismatches: 0
exit=0
```

工作流的快照：`retest2/before.md`（四个，动手之前）、`retest2/freeze_check.md`（`01`、`02`，执行之前和评分之后），都和导出逐字节相同。导出这次没有重新生成。

`.local/n8n_ids.json`：新表的编号记在 `demo_expected` 下，旧表的编号挪到 `demo_retired_s6b_expected` 下（改之前的备份是 `.local/n8n_ids.before_d025.json`）。编号不进仓库。

## 5. D-026：表换回去、再评分（2026-12-13 13:31 到 13:33）

按 `brief_rerun2.md` 第 3、4 节。会话记录里抽出来核过：这次一共 20 次 n8n 连接器调用，**2 次写操作、1 次执行、17 次只读**。写操作只是两次改名，没有新建表、加行、删表、删行，没有改任何工作流，没有重置，没有执行 `01`、`03`、`99 Spike`，没有调模型；别的表（旧的 `demo_retired_` 表、`demo_spike`）和线索台的工作流、表没有读、改、执行。没有调 `get_instance_context`、`get_instance_activity`、`expand_instance_activity`、`explore_node_resources`，没有开浏览器。搜索 6 次：`search_data_tables` 按名字 2 次（`demo_expected` 只返回 1 张，`demo_retired_s6` 返回 `demo_retired_s6c_expected` 和 `demo_retired_s6_expected` 2 张），`search_workflow_executions` 按工作流 ID 4 次。改名之前调了 `get_user_preferences`，返回没有偏好。

全阶段到这里一共：写操作 9 次（W1 到 W9），执行 10 次（#1 到 #10；`01 Triage & Draft` 2 次，`02 Test Scorer` 8 次），`03 Draft Review`、`99 Spike` 没有执行。

### 5.1 写操作和执行

| 时间 | 编号 | 工具 | 对象 | 做了什么 |
|---|---|---|---|---|
| 13:32:03 | W8 | `rename_data_table` | D-025 建的 `demo_expected`（E-018 带来信日期） | 改名成 `demo_retired_s6c_expected`（返回 "Data table renamed to 'demo_retired_s6c_expected'"）。不删，留给用户 |
| 13:32:05 | W9 | `rename_data_table` | `demo_retired_s6b_expected`（D-024 建的那张，E-018 是 `date:none`） | 改名回 `demo_expected`（返回 "Data table renamed to 'demo_expected'"） |
| 13:32:31 | #10 | `test_workflow` | `02 Test Scorer` | 第 2 次评分：钉住 `Run Scorer`、`Scorer Settings`（`run_id` = `R-20261213T132149Z-6e14075c`，`reset_demo_data` = `false`）。`demo_test_results` 加 20 行，`scored_at` 2026-12-13T13:32:33Z |

W8 之前先读了 `demo_retired_s6b_expected`，和恢复后的 `data/demo_expected.csv` 逐格比，差 0 格（5.3）。#10 之前确认了这次走评分：钉住的 `reset_demo_data` 是布尔的 `false`，导出里 `Reset Demo Data?` 的 false 输出连 `Check Run Id`。#10 执行完读带节点数据的执行记录（取 `Run Scorer`、`Scorer Settings`、`Reset Demo Data?`、四个重置节点、`Check Run Id`、`Read Expected`、`Summary`）：`Reset Demo Data?` 往 true 送 0 条、往 false 送 1 条，四个重置节点不在运行记录里；`Read Expected` 输出 20 行，E-018 的 `must_not_include` 是 `date:none` 那一串（`retest2/reset.md`）。

做完以后和 `demo_expected` 有关的表：`demo_expected`（D-024 建的，现在用的）、`demo_retired_s6c_expected`（D-025 建的）、`demo_retired_s6_expected`（D-024 之前的）；`demo_retired_s6b_expected` 这个名字不再有。等用户删的旧表仍是 11 张。

### 5.2 只读调用

原始内容存在本机 `.local/raw/s6/`（不进 git）。

| 时间 | 工具 | 对象 | 用途 | 原始内容存成 |
|---|---|---|---|---|
| 13:31:52 | `get_data_table_rows` | `demo_retired_s6b_expected` | 改名之前和恢复后的 CSV 逐格比 | `rerun2_pre.demo_retired_s6b_expected.json` |
| 13:32:00 | `get_user_preferences` | - | 改名之前先取偏好 | `rerun2.get_user_preferences.json` |
| 13:32:08–13:32:09 | `search_data_tables` ×2（按名字 `demo_expected`、`demo_retired_s6`） | - | 改完按名字找，确认各叫什么 | `rerun2.search_expected.json`、`rerun2.search_retired_s6.json` |
| 13:32:15 | `get_data_table_rows` | `demo_expected`（换回来的） | W9 之后读回 | `rerun2_after.demo_expected.json` |
| 13:32:16–13:32:17 | `get_data_table_rows` ×2 | `demo_drafts`、`demo_run_log` | 评分之前和 `retest2/rows.json` 逐格比（都是 0 格不同） | `rerun2_pre.demo_drafts.json`、`rerun2_pre.demo_run_log.json` |
| 13:32:36 | `get_workflow_execution` | 执行 #10，带节点数据（10 个节点） | 重置节点没运行；`Read Expected` 读到的 E-018 | `02.rerun2_exec_score.json` |
| 13:32:40 | `get_data_table_rows` | `demo_test_results` | 评分之后读回（40 行，2 个 `scored_at`） | `rerun2.demo_test_results.json` |
| 13:32:40–13:32:42 | `get_workflow_details` ×4 | 四个工作流 | 做完之后的快照（`retest2/freeze_check.md` 第 3 节） | `01.rerun2_after…`、`02.rerun2_after…`、`03.rerun2_after…`、`99.rerun2_after.get_workflow_details.json` |
| 13:32:43–13:32:45 | `search_workflow_executions` ×4 | 四个工作流（从 13:24 起） | 核对这一步的执行只有 #10 | `01.rerun2_after.executions.json` 等 4 个 |

执行列表：`02` 从 13:24 起只有 #10，`success`、`manual`；`01`、`03`、`99 Spike` 从 13:24 起没有执行。

### 5.3 逐格比

都用 `evidence/S6/rescore/compare_expected.py`（带参数直接用）。改名之前读的 `demo_retired_s6b_expected` 对恢复后的 CSV：

命令：`python3 evidence/S6/rescore/compare_expected.py --raw .local/raw/s6/rerun2_pre.demo_retired_s6b_expected.json ; echo "exit=$?"`

```
demo_expected: csv rows 20, read-back rows 20 (count 20), columns 9, cells compared 180, mismatches 0
TOTAL mismatches: 0
exit=0
```

换回来以后读的 `demo_expected` 对恢复后的 CSV：

命令：`python3 evidence/S6/rescore/compare_expected.py --raw .local/raw/s6/rerun2_after.demo_expected.json ; echo "exit=$?"`

```
demo_expected: csv rows 20, read-back rows 20 (count 20), columns 9, cells compared 180, mismatches 0
TOTAL mismatches: 0
exit=0
```

反证：同一份读回对提交 `a575ad4`（D-025）的 CSV（`git show a575ad4:data/demo_expected.csv` 存到临时目录），应当正好差 E-018 的 2 格：

命令：`python3 evidence/S6/rescore/compare_expected.py --raw .local/raw/s6/rerun2_after.demo_expected.json --csv <临时目录>/expected_a575ad4.csv ; echo "exit=$?"`

```
demo_expected: csv rows 20, read-back rows 20 (count 20), columns 9, cells compared 180, mismatches 2
    E-018.must_not_include: csv 'Hollis|Brandt-Yee;velvet|cushion;trk:none;ord:ORD-10427;date:2026-12-10;amount:none' != n8n 'Hollis|Brandt-Yee;velvet|cushion;trk:n
    E-018.rationale: csv "The draft subject and body are empty (fixed rule for escalate rows). Does not name the order's owner (Hollis, Brandt-Yee). Does not name t
TOTAL mismatches: 2
exit=1
```

`.local/n8n_ids.json`：`demo_expected` 下记 D-024 那张表的编号，`demo_retired_s6c_expected` 下记 D-025 那张，`demo_retired_s6b_expected` 这一项去掉（改之前的备份是 `.local/n8n_ids.before_d026.json`）。编号不进仓库。

## 6. 第二步（2026-12-13）：没有 n8n 操作

换成 12 月 13 日这一批的第二步（`brief_rerun_part2.md`）没有调用 n8n 连接器：没有写操作、没有执行、没有只读调用。全阶段仍是写操作 W1 到 W9、执行 #1 到 #10。下面那一条核对只读了本机已有的文件。

### 6.1 `02 Test Scorer` 每次执行钉住了哪些节点（第二步核对，2026-12-13）

监工只读查 #10 时看到执行记录里钉住的数据只显示 `Scorer Settings` 一项；这一步按执行者实际传的参数核了一遍，S6 的每一次都一样：

- **执行者实际传的**：本阶段 `02 Test Scorer` 的 8 次执行（#1、#3、#4、#5、#6、#7、#9、#10）都是 `test_workflow`，`pinData` 都是两项：`Run Scorer` 是一条空的 `{}`，`Scorer Settings` 是一条 `run_id` 加 `reset_demo_data`（重置时 `run_id` 空、`true`，评分时是批次号、`false`）。依据是执行者会话记录里这 8 次调用的参数原文（会话记录在本机，不进仓库）。`01 Triage & Draft` 的 #2、#8 是 `execute_workflow`，没有钉住数据。
- **执行记录里看到的**：执行者取回的执行记录（`.local/raw/s6/`，不进仓库）里，#1、#3、#4、#7、#9、#10 的 `data.resultData.pinData` 都是这两项；运行记录里 `Run Scorer` 输出的是那条空的 `{}`。#5、#6 取的时候只要了 `Reset Demo Data?` 和 `Check Run Id` 两个节点，取回来的 `pinData` 是空的 `{}`，`Run Scorer`、`Scorer Settings` 也不在运行记录里。
- **推断（没核实）**：取执行记录时按节点筛选，`pinData` 好像也跟着筛：#5、#6 的 `pinData` 本来该有两项，筛成只要两个别的节点以后就是空的。监工看到只有 `Scorer Settings` 一项，可能是取的时候只要了 `Scorer Settings` 这个节点。要核实，可以不带节点筛选、或者带上 `Run Scorer` 再取一次 #10 的执行记录（只读）。这一步不连 n8n，执行者没有再取。
- 所以 `runs.md` 每一行 "固定数据" 一列写的 `Run Scorer`、`Scorer Settings`，和 `n8n_writes.md` 里 #5、#7、#10 那几行的同样说法，都和执行者实际传的一致，不改。`n8n_writes.md` 里 #1、#3、#4、#9 那几行只写了 "钉住 `run_id` …、`reset_demo_data` …"，说的是 `Scorer Settings` 里的值，`Run Scorer` 也钉住了，只是没写出来。


## 7. 第二段（下）（2026-12-14 09:08 到 09:20）：只读，没有写操作、没有执行

按 `brief_part2b.md` 第 6 节，n8n 只读：

- 没有 `update_workflow`，没有 `execute_workflow`、`test_workflow`，没有写表，没有调模型。
- 没有用版本历史那一组工具，没有读 `.local/ui_downloads/`。
- 全阶段执行者的写操作仍是 W1 到 W9，执行仍是 #1 到 #10。
- 用户本人在界面里做的 3 次 `03 Draft Review` 执行记在 `runs.md`（U1 到 U3），不是执行者做的。

时间是 2026-12-14 的 UTC 时间，取自会话记录里每次调用的时间。原始内容存在本机 `.local/raw/s6/`，不进 git，原文带实例信息。

| 时间 | 工具 | 对象 | 用途 | 原始内容存成 |
|---|---|---|---|---|
| 09:08:44–09:08:46 | `get_workflow_details` ×4 | 四个工作流（各一次） | 重新导出（`reexport.md` 第 1 节） | `01.part2b…`、`02.part2b…`、`03.part2b…`、`99.part2b.get_workflow_details.json` |
| 09:09:41–09:09:44 | `search_workflow_executions` ×4 | 四个工作流（按工作流 ID，从 2026-12-13T13:33:00Z 起） | 用户做了哪些执行（`runs.md`） | `part2b.executions.json`（四份合在一起） |
| 09:13:20 | `get_node_types` | `dataTable` 1.1、`splitInBatches` 3、`set` 3.4、`code` 2 | 默认值的出处（`reexport.md` 第 3 节） | 没存，结论记在 `reexport.md` |
| 09:16:44–09:16:47 | `get_data_table_rows` ×4 | `demo_drafts`、`demo_run_log`、`demo_inbox`、`demo_test_results`（全部行，`limit` 100） | 表的现状（`rows_end.md`）；`demo_run_log`、`demo_test_results` 这一次连接断了（`ECONNRESET`），没有内容 | `part2b.demo_drafts.json`、`part2b.demo_inbox.json` |
| 09:16:54–09:16:55 | `get_data_table_rows` ×2 | `demo_run_log`、`demo_test_results`（重读） | 同上 | `part2b.demo_run_log.json`、`part2b.demo_test_results.json` |
| 09:19:49 | `get_node_types` | `dataTableTool` 1.1 | 默认值的出处 | 没存，结论记在 `reexport.md` |

一共 16 次只读调用。会话里另外有几次 `ToolSearch` 是连接器断线时重连用的，不是 n8n 调用。

## 8. 第二段（最后一份）（2026-12-14，`brief_part2c.md`）：没有 n8n 操作

这一次没有调用连接器：n8n 的工具一个都没调，读也没读，没有写操作、没有执行，不调模型。只改了 README、分镜和 `evidence/S6/` 下执行者自己的证据（`part2c.md`）。执行者对 n8n 的写操作和执行，总数和第 7 节之后一样。

## 9. 第二段（再补一份）：改布局（2026-12-14 22:20 到 22:21，`brief_part2d.md`）

全阶段到这里一共：写操作 11 次（W1 到 W11），执行 10 次（#1 到 #10，没有新的执行；`01 Triage & Draft` 2 次，`02 Test Scorer` 8 次）。用户本人在界面里的 U1 到 U3 不算在执行者的执行里（`runs.md`）。

这一次 2 次写操作，都是 `update_workflow`，只动节点位置和便签的高度，操作逐条在 `layout.md` 第 3 节。没有执行、没有测试（`execute_workflow`、`test_workflow` 都没用），没有读表、写表，没有调模型，没有发布、归档。`03 Draft Review`、`99 Spike` 和演练留下的副本没有碰。版本历史那一组工具没用。两次都一次成功，没有重试。

时间是 2026-12-14 的 UTC 时间，取自会话记录里每次调用发出和返回的时间。对象用名字指代，不写 ID。原始内容存在本机 `.local/raw/s6/`，不进 git。

| 时间 | 编号 | 工具 | 对象 | 用途 | 结果 |
|---|---|---|---|---|---|
| 22:20:17–22:20:19 | — | `get_workflow_details` ×3 | `01`、`02`、`03`（各一次） | 改之前读回（`layout.md` 第 2 节），存成 `*.part2d_before.get_workflow_details.json` | 脱敏后三份都和导出逐字节相同，都没发布 |
| 22:20:41–22:20:43 | — | `search_workflow_executions` ×2 | `01`、`02`（带工作流 ID，`startedAfter` 2026-12-13T13:33:00Z） | 改之前有没有执行 | 各 0 次 |
| 22:20:43–22:20:44 | — | `get_user_preferences` | 这个项目 | 连接器自带的说明要求改东西之前先调 | 没有偏好，和说明不冲突 |
| 22:20:50–22:20:51 | W10 | `update_workflow` | `01 Triage & Draft` | 10 个操作：5 张便签各 1 个 `setNodePosition`、1 个 `setNodeParameter`（`/height`）。`versionName`、`versionDescription` 没填 | `appliedOperations` 10；另有一条改之前就有的校验提示（`preExisting: true`） |
| 22:20:54–22:20:55 | — | `get_workflow_details` | `01` | 读回，存成 `01.part2d_after.get_workflow_details.json` | 和改之前的导出差 10 处，就是这 10 个值（`layout.md` 第 4 节） |
| 22:21:04–22:21:05 | W11 | `update_workflow` | `02 Test Scorer` | 12 个操作：10 个 `setNodePosition`、2 个 `setNodeParameter`（`/height`）。`versionName`、`versionDescription` 没填 | `appliedOperations` 12；同一条改之前就有的校验提示 |
| 22:21:08–22:21:09 | — | `get_workflow_details` | `02` | 读回，存成 `02.part2d_after.get_workflow_details.json` | 差 12 处，就是这 12 个值 |
| 22:21:21–22:21:23 | — | `search_workflow_executions` ×2 | `01`、`02`（同上） | 导出之后有没有执行 | 各 0 次 |

一共 12 次连接器调用：2 次写操作（W10、W11），10 次只读。会话里另外有 `ToolSearch` 是加载工具用的，不是 n8n 调用。

## 10. 第二段（收尾）（2026-12-15，`brief_part2e.md`）：没有 n8n 操作

这一次执行者没有调用连接器：n8n 的工具一个都没调，读也没读，没有写操作、没有执行，不调模型。只改了 README（`## Import` 加 1 段）和 `evidence/S6/` 下执行者自己的证据（`part2e.md`）。全阶段执行者的写操作仍是 11 次（W1 到 W11），执行仍是 10 次（#1 到 #10），和第 9 节开头一样。补充 1（`brief_part2e_addendum1.md`，2026-12-15）也没有调连接器：README 那一段末尾加一句、证据里过时的话换掉，只改字。补充 2（`brief_part2e_addendum2.md`，2026-12-15）也没有调连接器：只换了证据里的几句话，README 没动。S6 第 5 次返工（`brief_rework5.md`，2026-12-15）也没有调连接器，只改字（`rework5.md`）。

用户这一次在界面里下载了 `01`、`02`，又把改过的两个文件各导入了一次；监工只读核过 n8n（`supervisor_check.md` 第 33.4 节），这些都不是执行者的调用，不算在这里。
