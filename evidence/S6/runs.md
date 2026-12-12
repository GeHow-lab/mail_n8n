# S6 的执行

本阶段（第一段）每一次执行，按时间编号（#1、#2……），时间是 UTC（执行开始的时间）。第一段交付时一共 4 次（#1 到 #4），和简报第 8 节第 10 点允许的一样：`02 Test Scorer` 重置 1 次、评分 2 次，`01 Triage & Draft` 1 次。没有执行 `03 Draft Review` 和 `99 Spike`。D-024 返工又加了 `02 Test Scorer` 的两次重评（#5、#6，不调模型），见文末"D-024 返工"一节；全阶段一共 6 次，`01 Triage & Draft` 仍只有 #2 一次。不贴执行记录原文（原文里带实例信息）；执行记录按编号存在 `.local/raw/s6/`，不进仓库。

复测之后按工作流查了一遍执行列表（`search_workflow_executions`，从 2026-12-12 11:00 起）：`02 Test Scorer` 3 次、`01 Triage & Draft` 1 次，都是 `success`、`manual`，和下表一一对应，没有别的执行。

表里"参数"一列：`01 Triage & Draft` 写 `Test Settings` 的三个值（only = 名单，tool = 工具故障，model = 模型故障），`02 Test Scorer` 写 `Scorer Settings` 的两个值。

| # | 时间 | 工作流 | 用途 | 处理了哪几封 | 参数 | 固定数据 | 结果 | 模型轮数 | 输入 token | 输出 token |
|---|---|---|---|---|---|---|---|---|---|---|
| #1 | 2026-12-12 11:08:12 | `02 Test Scorer` | 重置（复测第 1 步） | 无 | 钉住：`run_id` 空，`reset_demo_data` = `true` | `Run Scorer`、`Scorer Settings`（`test_workflow`） | 成功（11:08:13 结束）；If 走 true 输出，只有四个重置节点运行；读回四张表：收件表 20 行 `pending`、`run_id` 空，另三张 0 行（`reset.md`） | 0 | 0 | 0 |
| #2 | 2026-12-12 11:08:40 | `01 Triage & Draft` | 最终复测：整套 20 封（整套测试的最后一个名额） | 20 封（E-001 到 E-020） | 执行前快照里是导出的默认值：only 空，tool = `E-020`，model 空；快照和导出逐字节相同（`freeze_check.md`） | 无（`execute_workflow`，manual） | 成功（11:09:36 结束，约 56 秒）；批次号 `R-20261212T110840Z-aa75da75`；草稿 20 行、日志 20 行、收件表 20 行 `processed`（`retest/rows.md`） | 38 | 133727 | 7939 |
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

没有执行 `01 Triage & Draft`、`03 Draft Review`、`99 Spike`，没有重置。做完之后按工作流 ID 查执行列表：`02` 从 11:12 起只有 #5、#6；`01`、`03`、`99 Spike` 从 11:12 起没有执行（`n8n_writes.md` 第 3.2 节）。调了模型的邮件封次仍是 20（只有 #2）。#5 开始于 18:05:10.899，#6 开始于 18:05:24.574，隔约 13.7 秒，两次的 `scored_at` 不同。

