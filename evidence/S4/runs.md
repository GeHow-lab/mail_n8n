# S4 的执行

本阶段两个工作流的每一次执行，按时间编号（#1、#2……），时间是 UTC（执行开始的时间）。不贴执行记录原文（原文里带实例信息）；执行记录按编号存在 `.local/raw/s4/`，不进仓库。表里"参数"一列：`01 Triage & Draft` 写 `Test Settings` 的三个值（only = 名单，tool = 工具故障，model = 模型故障），`02 Test Scorer` 写 `Scorer Settings` 的两个值（是钉住的值还是导出的默认值）。

调了模型的邮件累计封次：62（上限 100）。token 按模型轮汇总在 `rounds/round<N>_tokens.json` 和 `tuning/tune<K>_tokens.json`（`rounds/sum_tokens.py` 从 `Claude Model` 节点每一轮的 `tokenUsage` 加出来）。

| # | 时间 | 工作流 | 用途 | 处理了哪几封 | 参数 | 固定数据 | 结果 | 模型轮数 | 输入 token | 输出 token |
|---|---|---|---|---|---|---|---|---|---|---|
| #1 | 2026-12-11 21:31:14 | `02 Test Scorer` | 开发：拿 S3 的 A 批试评 | 评 20 行预期；A 批有草稿的 5 封：E-005、E-006、E-011、E-013、E-016 | 钉住：`run_id` = A 批的批次号（`evidence/S3/rows/run_A.json`），`reset_demo_data` = `false` | `Run Scorer`、`Scorer Settings` | 成功；5 封四项全过，另 15 封无草稿行；和本机 `scoring.js` 逐列比 0 处不同；读进来的行和 `run_A.json` 相同 | 0 | 0 | 0 |
| #2 | 2026-12-11 21:31:55 | `02 Test Scorer` | 开发：拿 S3 的 C 批试评 | 有草稿的 3 封：E-002、E-008、E-020 | 钉住：`run_id` = C 批，`reset_demo_data` = `false` | 同上 | 成功；3 封四项全过；和本机 0 处不同；读进来的行和 `run_C.json` 相同 | 0 | 0 | 0 |
| #3 | 2026-12-11 21:33:20 | `02 Test Scorer` | Unicode 探针 | 4 条夹具：E-001、E-004、E-011、E-018 | 钉住：`run_id` = `R-PROBE`，`reset_demo_data` = `false` | `Run Scorer`、`Scorer Settings`、`Read Drafts`、`Read Run Log`（`probe/` 里的文件） | 成功；`probe/compare_output.txt`：钉住的内容和文件逐字相同，4 封和夹具、本机都一致 | 0 | 0 | 0 |
| #4 | 2026-12-11 21:35:27 | `02 Test Scorer` | 开发：导出默认值下执行 | 无 | 导出的默认值：`run_id` 空，`reset_demo_data` = `false` | `Run Scorer` | 按设计失败：`Check Run Id` 报"No run id to score"停下；If 走 false 输出，重置节点没运行，没写表 | 0 | 0 | 0 |
| #5 | 2026-12-11 21:35:37 | `02 Test Scorer` | 开发：加了重置入口之后再试评（S3 的 D 批） | 有草稿的 2 封：E-003、E-009 | 钉住：`run_id` = D 批，`reset_demo_data` = `false` | `Run Scorer`、`Scorer Settings` | 成功；E-009 四项全过，E-003（S3 的模型故障，转人工）路线不过；和本机 0 处不同；读进来的行和 `run_D.json` 相同；四个重置节点不在执行记录里 | 0 | 0 | 0 |
| #6 | 2026-12-11 21:40:28 | `02 Test Scorer` | 重置 1（第 1 轮第 1 步） | 无 | 钉住：`run_id` 空，`reset_demo_data` = `true` | `Run Scorer`、`Scorer Settings` | 成功；If 走 true 输出，只有四个重置节点运行；读回四张表符合第 5 节第 1 步（`reset.md`） | 0 | 0 | 0 |
| #7 | 2026-12-11 21:41:13 | `01 Triage & Draft` | 整轮：第 1 轮 | 20 封（E-001 到 E-020） | 执行前快照里是导出的默认值：only 空，tool = `E-020`，model 空 | 无（`execute_workflow`，manual） | 成功（21:42:11 结束）；批次号 `R-20261211T214113Z-7bba57f3`；草稿 20 行、日志 20 行、收件表 20 行 processed（`rounds/round1_rows.md`） | 39 | 134238 | 7802 |
| #8 | 2026-12-11 21:42:51 | `02 Test Scorer` | 评分：第 1 轮第一次 | 20 封 | 钉住：`run_id` = 第 1 轮的批次号，`reset_demo_data` = `false` | `Run Scorer`、`Scorer Settings` | 成功；`demo_test_results` 加 20 行；重置节点没运行（`reset.md`）；结果见 `rounds/round1_results.json` | 0 | 0 | 0 |
| #9 | 2026-12-11 21:42:58 | `02 Test Scorer` | 评分：第 1 轮第二次 | 20 封 | 同 #8 | 同 #8 | 成功；`demo_test_results` 再加 20 行；和 #8、本机三份逐列相同（`rounds/round1_results.json`） | 0 | 0 | 0 |
| #10 | 2026-12-11 22:06:11 | `02 Test Scorer` | 重置 2（调优重跑 tune1 之前） | 无 | 钉住：`run_id` 空，`reset_demo_data` = `true` | `Run Scorer`、`Scorer Settings` | 成功；只有四个重置节点运行；读回四张表符合第 5 节第 1 步（`reset.md`） | 0 | 0 | 0 |
| #11 | 2026-12-11 22:06:32 | `01 Triage & Draft` | 调优重跑 tune1（提示词第 1 版） | E-018 | only = `E-018`，tool = `E-020`，model 空 | 无（`execute_workflow`，manual） | 成功；批次号 `R-20261211T220632Z-d28f52bb`；E-018 转人工，没调工具；本机评分四项都过，清单 5 条都过（`tuning/tune1_results.json`） | 1 | 3332 | 286 |
| #12 | 2026-12-11 22:08:09 | `02 Test Scorer` | 重置 3（调优重跑 tune2 之前） | 无 | 同 #10 | 同 #10 | 成功；同 #10（`reset.md`） | 0 | 0 | 0 |
| #13 | 2026-12-11 22:08:33 | `01 Triage & Draft` | 调优重跑 tune2（提示词第 1 版） | E-018 | 同 #11 | 同 #11 | 成功；批次号 `R-20261211T220832Z-9d5ea167`；E-018 转人工，没调工具；本机评分四项都过，清单 5 条都过（`tuning/tune2_results.json`） | 1 | 3332 | 259 |
| #14 | 2026-12-11 22:12:48 | `02 Test Scorer` | 重置 4（第 2 轮第 1 步） | 无 | 同 #10 | 同 #10 | 成功；同 #10（`reset.md`） | 0 | 0 | 0 |
| #15 | 2026-12-11 22:13:40 | `01 Triage & Draft` | 整轮：第 2 轮（算数的第一轮，提示词第 1 版） | 20 封（E-001 到 E-020） | 执行前快照里是导出的默认值：only 空，tool = `E-020`，model 空；快照和 W10 之后取回的逐节点、逐连线相同 | 无（`execute_workflow`，manual） | 成功（22:14:36 结束）；批次号 `R-20261211T221340Z-3d708952`；草稿 20 行、日志 20 行、收件表 20 行 processed（`rounds/round2_rows.md`） | 38 | 132925 | 7578 |
| #16 | 2026-12-11 22:15:32 | `02 Test Scorer` | 评分：第 2 轮第一次 | 20 封 | 钉住：`run_id` = 第 2 轮的批次号，`reset_demo_data` = `false` | `Run Scorer`、`Scorer Settings` | 成功；`demo_test_results` 加 20 行；重置节点没运行（`reset.md`）；结果见 `rounds/round2_results.json` | 0 | 0 | 0 |
| #17 | 2026-12-11 22:15:37 | `02 Test Scorer` | 评分：第 2 轮第二次 | 20 封 | 同 #16 | 同 #16 | 成功；`demo_test_results` 再加 20 行；和 #16、本机三份逐列相同（`rounds/round2_results.json`） | 0 | 0 | 0 |
| #18 | 2026-12-11 22:27:14 | `02 Test Scorer` | 重置 5（第 3 轮第 1 步） | 无 | 同 #10 | 同 #10 | 成功；同 #10（`reset.md`） | 0 | 0 | 0 |
| #19 | 2026-12-11 22:27:48 | `01 Triage & Draft` | 整轮：第 3 轮（算数的第二轮，提示词第 1 版） | 20 封（E-001 到 E-020） | 同 #15；快照和第 2 轮前的快照逐字节相同 | 无（`execute_workflow`，manual） | 成功（22:28:45 结束）；批次号 `R-20261211T222748Z-ea66d5b1`；草稿 20 行、日志 20 行、收件表 20 行 processed（`rounds/round3_rows.md`） | 38 | 133252 | 7813 |
| #20 | 2026-12-11 22:29:36 | `02 Test Scorer` | 评分：第 3 轮第一次 | 20 封 | 钉住：`run_id` = 第 3 轮的批次号，`reset_demo_data` = `false` | `Run Scorer`、`Scorer Settings` | 成功；`demo_test_results` 加 20 行；重置节点没运行（`reset.md`）；结果见 `rounds/round3_results.json` | 0 | 0 | 0 |
| #21 | 2026-12-11 22:29:41 | `02 Test Scorer` | 评分：第 3 轮第二次 | 20 封 | 同 #20 | 同 #20 | 成功；`demo_test_results` 再加 20 行；和 #20、本机三份逐列相同（`rounds/round3_results.json`） | 0 | 0 | 0 |
