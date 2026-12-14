# S6 的执行

本阶段（第一段）每一次执行，按时间编号（#1、#2……），时间是 UTC（执行开始的时间）。第一段交付时一共 4 次（#1 到 #4），和简报第 8 节第 10 点允许的一样：`02 Test Scorer` 重置 1 次、评分 2 次，`01 Triage & Draft` 1 次。没有执行 `03 Draft Review` 和 `99 Spike`。D-024 返工又加了 `02 Test Scorer` 的两次重评（#5、#6，不调模型），见文末"D-024 返工"一节；全阶段一共 6 次，`01 Triage & Draft` 仍只有 #2 一次。D-025 重跑又加了 #7 到 #9（重置、`01` 一整轮、评分），新的总数见文末"D-025 重跑"一节。D-026 又加了 #10（再评分），总数见文末"D-026"一节；之后的第二步没有执行，`02` 每次钉住了哪些节点的核对也在文末。不贴执行记录原文（原文里带实例信息）；执行记录按编号存在 `.local/raw/s6/`，不进仓库。

复测之后按工作流查了一遍执行列表（`search_workflow_executions`，从 2026-12-12 11:00 起）：`02 Test Scorer` 3 次、`01 Triage & Draft` 1 次，都是 `success`、`manual`，和下表一一对应，没有别的执行。

表里"参数"一列：`01 Triage & Draft` 写 `Test Settings` 的三个值（only = 名单，tool = 工具故障，model = 模型故障），`02 Test Scorer` 写 `Scorer Settings` 的两个值。

| # | 时间 | 工作流 | 用途 | 处理了哪几封 | 参数 | 固定数据 | 结果 | 模型轮数 | 输入 token | 输出 token |
|---|---|---|---|---|---|---|---|---|---|---|
| #1 | 2026-12-12 11:08:12 | `02 Test Scorer` | 重置（复测第 1 步） | 无 | 钉住：`run_id` 空，`reset_demo_data` = `true` | `Run Scorer`、`Scorer Settings`（`test_workflow`） | 成功（11:08:13 结束）；If 走 true 输出，只有四个重置节点运行；读回四张表：收件表 20 行 `pending`、`run_id` 空，另三张 0 行（`reset.md`） | 0 | 0 | 0 |
| #2 | 2026-12-12 11:08:40 | `01 Triage & Draft` | 12 月 12 日那一轮（当时叫最终复测）：整套 20 封（当时是整套测试的最后一个名额） | 20 封（E-001 到 E-020） | 执行前快照里是导出的默认值：only 空，tool = `E-020`，model 空；快照和导出逐字节相同（`freeze_check.md`） | 无（`execute_workflow`，manual） | 成功（11:09:36 结束，约 56 秒）；批次号 `R-20261212T110840Z-aa75da75`；草稿 20 行、日志 20 行、收件表 20 行 `processed`（`retest/rows.md`） | 38 | 133727 | 7939 |
| #3 | 2026-12-12 11:10:53 | `02 Test Scorer` | 评分：复测第一次 | 20 封 | 钉住：`run_id` = 复测的批次号，`reset_demo_data` = `false` | `Run Scorer`、`Scorer Settings`（`test_workflow`） | 成功（11:10:55 结束）；`demo_test_results` 加 20 行，`scored_at` 2026-12-12T11:10:55Z；重置节点没运行（`reset.md`）；结果见 `retest/results.json` | 0 | 0 | 0 |
| #4 | 2026-12-12 11:11:00 | `02 Test Scorer` | 评分：复测第二次 | 20 封 | 同 #3 | 同 #3 | 成功（11:11:00 结束）；`demo_test_results` 再加 20 行，`scored_at` 2026-12-12T11:11:00Z；和 #3、本机三份逐列相同（`retest/results.json`） | 0 | 0 | 0 |

调了模型的邮件封次：20（本阶段只有 #2 一次调模型，简报第 9 节）。token 按模型轮汇总在 `retest/tokens.json`（`retest/sum_tokens.py` 从 `Claude Model` 节点每一轮的 `tokenUsage` 加出来）。

两次评分之间：#3 开始于 11:10:53.708，#4 开始于 11:11:00.371，隔约 6.7 秒；两次的 `scored_at` 隔 5 秒，不同（已知局限第 8 条没出现）。

## D-024 返工（2026-12-12）

用户定了 D-024 以后，按 `brief_addendum2.md` 对复测那一批重新评分。编号接着往下：

| # | 时间 | 工作流 | 用途 | 处理了哪几封 | 参数 | 固定数据 | 结果 | 模型轮数 | 输入 token | 输出 token |
|---|---|---|---|---|---|---|---|---|---|---|
| #5 | 2026-12-12 18:05:10 | `02 Test Scorer` | 重评第一次（按 D-024 改后的预期） | 20 封 | 钉住：`run_id` = 复测的批次号，`reset_demo_data` = `false`（同 #3） | `Run Scorer`、`Scorer Settings`（`test_workflow`） | 成功（18:05:12 结束）；`demo_test_results` 加 20 行，`scored_at` 2026-12-12T18:05:12Z；重置节点没运行（`n8n_writes.md` 第 3.1 节）；结果见 `rescore/results.json` | 0 | 0 | 0 |
| #6 | 2026-12-12 18:05:24 | `02 Test Scorer` | 重评第二次 | 20 封 | 同 #5 | 同 #5 | 成功（18:05:24 结束）；`demo_test_results` 再加 20 行，`scored_at` 2026-12-12T18:05:24Z；和 #5、本机三份逐列相同（`rescore/results.json`） | 0 | 0 | 0 |

没有执行 `01 Triage & Draft`、`03 Draft Review`、`99 Spike`，没有重置。做完之后按工作流 ID 查执行列表：`02` 从 11:12 起只有 #5、#6；`01`、`03`、`99 Spike` 从 11:12 起没有执行（`n8n_writes.md` 第 3.2 节）。调了模型的邮件封次仍是 20（只有 #2）。（D-025 重跑之后是 40，见下一节。）#5 开始于 18:05:10.899，#6 开始于 18:05:24.574，隔约 13.7 秒，两次的 `scored_at` 不同。

## D-025 重跑（2026-12-13）

用户定了 D-025 以后，按 `brief_rerun.md` 第 4 节：换 `demo_expected` 表之后重置，`01 Triage & Draft` 跑一整轮（整套测试的第 5 轮整轮，用户本人加的），n8n 里评分 1 次（用户指定）。编号接着往下：

| # | 时间 | 工作流 | 用途 | 处理了哪几封 | 参数 | 固定数据 | 结果 | 模型轮数 | 输入 token | 输出 token |
|---|---|---|---|---|---|---|---|---|---|---|
| #7 | 2026-12-13 13:21:18 | `02 Test Scorer` | 重置 | 无 | 钉住：`run_id` 空，`reset_demo_data` = `true`（同 #1） | `Run Scorer`、`Scorer Settings`（`test_workflow`） | 成功（13:21:19 结束）；If 走 true 输出，只有四个重置节点运行；读回四张表：收件表 20 行 `pending`、`run_id` 空，另三张 0 行（`retest2/reset.md`） | 0 | 0 | 0 |
| #8 | 2026-12-13 13:21:49 | `01 Triage & Draft` | D-025 重跑：整套 20 封（第 5 轮整轮） | 20 封（E-001 到 E-020） | 执行前快照里是导出的默认值：only 空，tool = `E-020`，model 空；快照和导出逐字节相同（`retest2/freeze_check.md`） | 无（`execute_workflow`，manual） | 成功（13:22:43 结束，约 55 秒）；批次号 `R-20261213T132149Z-6e14075c`；草稿 20 行、日志 20 行、收件表 20 行 `processed`（`retest2/rows.md`） | 37 | 129901 | 7777 |
| #9 | 2026-12-13 13:23:27 | `02 Test Scorer` | 评分（n8n 里只这 1 次） | 20 封 | 钉住：`run_id` = `R-20261213T132149Z-6e14075c`，`reset_demo_data` = `false` | `Run Scorer`、`Scorer Settings`（`test_workflow`） | 成功（13:23:29 结束）；`demo_test_results` 加 20 行，`scored_at` 2026-12-13T13:23:29Z；重置节点没运行（`retest2/reset.md`）；五项 20 / 20，和本机那 1 次逐列相同（`retest2/results_d025.json`） | 0 | 0 | 0 |

没有执行 `03 Draft Review`、`99 Spike`。做完之后按工作流 ID 查执行列表：`02` 从 2026-12-13 13:14 起只有 #7、#9；`01` 只有 #8；`03`、`99 Spike` 从 2026-12-12 18:06 起没有执行（`n8n_writes.md` 第 4 节）。token 按模型轮汇总在 `retest2/tokens.json`（`retest2/sum_tokens.py`）。

（D-026 之后的总数见下一节。）全阶段到这里一共 9 次执行：`02 Test Scorer` 7 次（重置 #1、#7，评分 #3、#4、#5、#6、#9），`01 Triage & Draft` 2 次（#2、#8）。调了模型的邮件封次：40（#2、#8 各 20）。

## D-026：表换回去以后再评分（2026-12-13）

用户定了 D-026（E-018 改回 `date:none`，新跑的一批留作最终复测）以后，按 `brief_rerun2.md`：n8n 里两次改名把 D-024 那张 `demo_expected` 换回来，对同一批再评分 1 次。不重置，不执行 `01`，不调模型。

| # | 时间 | 工作流 | 用途 | 处理了哪几封 | 参数 | 固定数据 | 结果 | 模型轮数 | 输入 token | 输出 token |
|---|---|---|---|---|---|---|---|---|---|---|
| #10 | 2026-12-13 13:32:31 | `02 Test Scorer` | 第 2 次评分（按 D-026 改回的预期，最终） | 20 封 | 钉住：`run_id` = `R-20261213T132149Z-6e14075c`，`reset_demo_data` = `false`（同 #9） | `Run Scorer`、`Scorer Settings`（`test_workflow`） | 成功（13:32:33 结束）；`demo_test_results` 再加 20 行，`scored_at` 2026-12-13T13:32:33Z；重置节点没运行，`Read Expected` 读到的 E-018 是 `date:none`（`retest2/reset.md`）；五项 20 / 20，和 #9、本机逐列相同（`retest2/results.json`） | 0 | 0 | 0 |

没有执行 `01 Triage & Draft`、`03 Draft Review`、`99 Spike`，没有重置。做完之后按工作流 ID 查执行列表（从 13:24 起）：`02` 只有 #10，`01`、`03`、`99 Spike` 没有（`n8n_writes.md` 第 5 节）。#9 和 #10 隔约 9 分钟，`scored_at` 不同。

全阶段到这里一共 10 次执行：`02 Test Scorer` 8 次（重置 #1、#7，评分 #3、#4、#5、#6、#9、#10），`01 Triage & Draft` 2 次（#2、#8）。调了模型的邮件封次仍是 40。

## 第二步（2026-12-13）：没有执行

换成 12 月 13 日这一批的第二步（`brief_rerun_part2.md`）不连 n8n，没有执行任何工作流。全阶段仍是 10 次执行（#1 到 #10），调了模型的邮件封次仍是 40。

### `02 Test Scorer` 每次执行钉住了哪些节点（第二步核对，2026-12-13）

监工只读查 #10 时看到执行记录里钉住的数据只显示 `Scorer Settings` 一项；这一步按执行者实际传的参数核了一遍，S6 的每一次都一样：

- **执行者实际传的**：本阶段 `02 Test Scorer` 的 8 次执行（#1、#3、#4、#5、#6、#7、#9、#10）都是 `test_workflow`，`pinData` 都是两项：`Run Scorer` 是一条空的 `{}`，`Scorer Settings` 是一条 `run_id` 加 `reset_demo_data`（重置时 `run_id` 空、`true`，评分时是批次号、`false`）。依据是执行者会话记录里这 8 次调用的参数原文（会话记录在本机，不进仓库）。`01 Triage & Draft` 的 #2、#8 是 `execute_workflow`，没有钉住数据。
- **执行记录里看到的**：执行者取回的执行记录（`.local/raw/s6/`，不进仓库）里，#1、#3、#4、#7、#9、#10 的 `data.resultData.pinData` 都是这两项；运行记录里 `Run Scorer` 输出的是那条空的 `{}`。#5、#6 取的时候只要了 `Reset Demo Data?` 和 `Check Run Id` 两个节点，取回来的 `pinData` 是空的 `{}`，`Run Scorer`、`Scorer Settings` 也不在运行记录里。
- **推断（没核实）**：取执行记录时按节点筛选，`pinData` 好像也跟着筛：#5、#6 的 `pinData` 本来该有两项，筛成只要两个别的节点以后就是空的。监工看到只有 `Scorer Settings` 一项，可能是取的时候只要了 `Scorer Settings` 这个节点。要核实，可以不带节点筛选、或者带上 `Run Scorer` 再取一次 #10 的执行记录（只读）。这一步不连 n8n，执行者没有再取。
- 所以 `runs.md` 每一行 "固定数据" 一列写的 `Run Scorer`、`Scorer Settings`，和 `n8n_writes.md` 里 #5、#7、#10 那几行的同样说法，都和执行者实际传的一致，不改。`n8n_writes.md` 里 #1、#3、#4、#9 那几行只写了 "钉住 `run_id` …、`reset_demo_data` …"，说的是 `Scorer Settings` 里的值，`Run Scorer` 也钉住了，只是没写出来。


## 第二段（下）（2026-12-14）：用户在界面里做的 3 次执行，执行者没有执行

执行者这一次对 n8n 只读，没有执行任何工作流（`brief_part2b.md` 第 6 节），全阶段执行者做的执行仍是 #1 到 #10。

2026-12-14 09:09:41 到 09:09:44 UTC 查过执行列表：四个工作流各查一次，带工作流 ID 和 `startedAfter` 2026-12-13T13:33:00Z，原始内容在本机 `.local/raw/s6/part2b.executions.json`。结果是 `01 Triage & Draft`、`02 Test Scorer`、`99 Spike` 各 0 次，`03 Draft Review` 3 次。这 3 次都是用户本人在编辑器里点 Execute workflow 开始、在浏览器里提交表单的，用 U1、U2、U3 指代，不写执行编号：

| 编号 | 工作流 | 开始（UTC） | 结束（UTC） | `mode` | 状态 | 做了什么（`rows_end.md`；页面上的字见 `supervisor_check.md` 第 23 节） |
|---|---|---|---|---|---|---|
| U1 | `03 Draft Review` | 2026-12-14 00:54:48 | 00:54:55 | `manual` | `success` | 不存在的编号，结束页 "Draft not found"，没写表 |
| U2 | `03 Draft Review` | 2026-12-14 00:56:18 | 00:56:25 | `manual` | `success` | 批准 `E-007`（备注 `UI trial`）：草稿 3 列，加 1 行 `review` 日志 |
| U3 | `03 Draft Review` | 2026-12-14 08:45:43 | 08:45:58 | `manual` | `success` | 录屏镜头 8，批准 `E-001`（备注 `Checked the tracking number`）：草稿 3 列，加 1 行 `review` 日志 |

"没写表"和"3 列、1 行"的依据是四张表读全部行，和抄本逐格比（`rows_end.md`）：差异只有 `E-007`、`E-001` 两行各 3 列，加 2 行 `review` 日志。U1 没有留下任何行。

这 3 次不调模型。调了模型的邮件封次仍是 40。`01 Triage & Draft` 在 2026-12-14T01:38:17Z 被界面保存过（`reexport.md`），保存之后没有执行过。

## 第二段（再补一份）（2026-12-14）：改布局，没有执行

按 `brief_part2d.md`，执行者经连接器改了 `01 Triage & Draft`、`02 Test Scorer` 的布局（W10、W11，`n8n_writes.md` 第 9 节、`layout.md`），没有执行、没有测试任何工作流，不调模型。全阶段执行者做的执行仍是 #1 到 #10，调了模型的邮件封次仍是 40。

查了两次执行列表，都是 `search_workflow_executions` 带工作流 ID 和 `startedAfter` 2026-12-13T13:33:00Z，只查了 `01`、`02`：

| 什么时候查的（UTC） | `01 Triage & Draft` | `02 Test Scorer` |
|---|---|---|
| 2026-12-14 22:20:41–22:20:43（改布局之前） | 0 次 | 0 次 |
| 2026-12-14 22:21:21–22:21:23（重新导出之后） | 0 次 | 0 次 |

所以 `01` 在 2026-12-14T01:38:17Z 被界面保存之后、两个工作流在 22:20 到 22:21 改布局之后，都没有被执行过。`03`、`99` 这一次没有查。
