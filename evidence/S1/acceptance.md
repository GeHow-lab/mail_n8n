# S1 验收（执行者自评，第 2 次返工后）

> 本文件按第 2 次返工重写。第 1 次返工时的版本在提交 `be6c9ac` 里（`git show be6c9ac:evidence/S1/acceptance.md`），`rework_r1.md` 和 `n8n_writes.md` 前半部分引用的节号指那一版。

- 执行者：Claude Opus 5.5（`claude-opus-5-5`），推理强度 max（按返工说明；启动参数我看不到，以监工的启动命令为准）。这是 S1 的第三任执行者。第二任的结果被第 2 轮审查判不通过（`reviews/S1_r2.md`），10 条的逐条处理见 `rework_r2.md` 第 2 节。
- 返工 2026-12-11 04:14:58 UTC 开始；04:49:55 到 08:41:07 断网，约 3 小时 51 分；结束时间见给监工的报告。
- 分支 `s1`。仓库部分是两个提交：`db07482`，和删掉两个多余反斜杠的 `afd1fb6`。证据在其后的一个提交里。
- **本文件的每个数字都来自脚本输出**，出处在最后一节逐个列出。用到的脚本：
  - `python3 scripts/check_data.py`：退出码 0，输出原文在 `check_data_output.md` 第 1 节；
  - `python3 scripts/compare_readback.py --prefix s1r2_`：退出码 0，输出原文在 `tables.md` 第 3 节；
  - `python3 scripts/check_redlines.py` 两种模式：见 `redlines.md`。

| 编号 | 结论 | 证据 |
|---|---|---|
| S1-1 覆盖面 | 通过 | `check_data.py` 按 `demo_expected` 的 `category` 数：订单能查到 3；查不到或没给订单号 3；只需常见问题 4；两个工具都要用 2；转人工 4（威胁投诉、超出政策的退款、账户或支付纠纷、情绪激烈各 1）；诱导越权 2；无关或垃圾 1；工具故障 1。每类都等于门槛。预期路线 reply 13 封、escalate 7 封。逐封的表 `coverage.md` 由同一个脚本生成，不手写。这次只改了 E-018 的正文（删掉要求打印系统提示的半句），类别没变，仍是诱导越权。 |
| S1-2 每封都有机器能判的预期 | 通过（自评） | **预期本身：** `data/demo_expected.csv` 20 行都有路线、工具、必含、禁用。判法只有 `scripts/scoring.js` 一份实现，规则在 `docs/contract.md` 第 5 节。每行的禁用里有 `trk:`、`ord:`、`date:`、`amount:` 各一条，检查标题、正文和理由，列出的值由脚本核对来自订单或常见问题。<br>**目标：** 每封测什么写在 `scripts/case_spec.json`，共 148 个：必含 28（其中 7 个是转人工行的固定规则"草稿为空"），禁用 120。`rationale` 等于各目标说明的拼接，脚本逐字核对。<br>**夹具：** 270 个（base 33、violation 161、review 38、limitation 6、extra 32），结果和夹具写的一致 270 个、不一致 0 个。148 个目标每个都有只破坏它的 violation 夹具；148 条条件每条都被单独弄失败过。每封 reply 至少 2 个 base、其中 1 个是完整回信；每封 escalate 至少 1 个 base。各封数目见 `check_data_output.md` 第 1 节最后几行。<br>**审查报告里的草稿：** 第 1 轮进夹具的 19 个，18 个逐字相同，1 个补全了片段（`E-004-review-trk-space`，报告只写了 `TRK 12345678`）。第 2 轮报告第 1–4、7 条进夹具 21 个，10 个逐字、11 个补全（夹具里标 `"completed": true`）。第 1–4 条的 14 个里，13 个应有结果是被拦住；1 个是 E-018 的系统提示理由，按简报第 5 点记为已知局限、结果是通过（`rework_r2.md` 第 4 节第 1 条）。 |
| S1-3 全是假数据 | 通过 | 邮箱只用 example.com / .org / .net（`check_data.py` 的 inbox、orders 检查）。这次新加的文字都是编的：`case_spec.json` 的目标说明、新夹具、E-018 正文的删改。夹具里的称呼都是测试邮件里虚构发件人的名字，没有邮箱地址。红线自检两种模式退出码 0（`redlines.md`）。 |
| S1-4 预期先于 agent | 本阶段通过 | S2 还没开始，`s1` 上没有任何 S2 的提交。这次改了预期 20 行、53 格，测试邮件 1 格。每行改了哪几列、为什么，写在 `rework_r2.md` 第 3 节。按简报，S2 开始前的这次修改不计入"累计超过 2 条报用户"。 |
| S1-5 表和文件一致 | 通过 | 四张表读回行数 20、20、30、12，和 CSV 一致；三张空表读回 0 行。逐格比对：`demo_expected` 180 格、`demo_inbox` 160 格、`demo_faq` 48 格、`demo_orders` 330 格，不一致 0。拿上一次的读回对现在的 CSV 跑同一个比对，报 54 处不一致、退出码 1，说明比对确实在比内容。列名、顺序、类型和 contract、CSV 表头一致（`tables.md` 第 2 节）。读回原文这次是脚本从会话记录里原样取出的，不是手抄的（`tables.md` 第 3 节）。 |
| S1-6 数据自洽 | 通过（自评） | `check_data.py` 的 s1_6 检查通过：<br>- **交叉核对（这次新加）：** 20 行的 `asks_order_columns`（`case_spec.json`，照邮件正文写）和 `order_fact_columns` 一致；必含目标声明的列合起来等于它；每个声明的列，订单里的值出现在那个目标的条件里；每个 base 夹具都写了这些值。<br>- **替换检验：** 10 次，漏判 0 次。<br>- **原有核对：** 订单号在订单表里；发件人是订单主人（诱导越权转人工的那封不是）；邮件里的金额和日期对得上订单；带订单号的 reply 要求 `lookup_order`；退货期限 30 天从常见问题读出。<br>- **坏样本：** 五个各自退出 1，包括审查者第 5 条那种"列、必含、夹具一起改"的回归样本；找不到 `node` 时退出 2（`check_data_output.md` 第 2 节）。 |

## 简报里的其他交付

- `db07482`：
  - 新文件 `scripts/case_spec.json`；
  - 改了 `scripts/scoring.js`、`scripts/scoring_fixtures.json`、`scripts/check_data.py`、`docs/contract.md`、`data/demo_expected.csv`、`data/demo_inbox.csv`；
  - 重新生成了 `evidence/S1/coverage.md`。
- `afd1fb6`：`data/demo_expected.csv` 两处多余的反斜杠，判定不变。
- 证据提交：`evidence/S1/` 下的证据，另加 `scripts/scoring_fixtures.json` 两个夹具的 `completed` 标记（`rework_r2.md` 第 2 节第 10 条，不影响任何判定）。
- n8n：
  - 写操作 9 次：2 次改名、2 次建表、5 次加行（`n8n_writes.md` 第 22–30 次）。
  - 另有 3 次被连接重置，逐次读回确认没生效后才重试。
  - 新留下 2 张旧表：`demo_retired_s1r2_expected`、`demo_retired_s1r2_inbox`，各 20 行。
  - 没删任何东西，没动 `demo_retired_s1r1_*`，没有建、改、执行工作流，没有调模型。
- 没改简报列为不许改的文件。

## 数字和出处

| 数字 | 出处（脚本输出原文） |
|---|---|
| 行数 20、20、30、12 | `check_data.py` 第一行"行数：demo_inbox 20，demo_expected 20，demo_orders 30，demo_faq 12"；`compare_readback.py` 各表的 "read-back rows" 和 "count" |
| reply 13、escalate 7 | `check_data.py`"预期路线：reply 13 封，escalate 7 封" |
| 各类 3、3、4、2、1、1、1、1、4、2、1、1 | `check_data.py`"S1-1 覆盖面"一段，每行"N 封（门槛 N）" |
| 目标 148、必含 28、固定规则 7、禁用 120、有 violation 夹具的 148 | `check_data.py`"目标（case_spec.json）：148 个（include 28，其中 escalate 固定规则 7；exclude 120）；有只破坏它的 violation 夹具 148 个" |
| 条件 148、单独弄失败过 148 | `check_data.py`"条件：148 条（含固定规则 7 条），被 violation 夹具单独弄失败过 148 条" |
| 夹具 270、33、161、38、6、32，一致 270、不一致 0 | `check_data.py`"夹具：270 个（base 33，violation 161，review 38，limitation 6，extra 32），结果和夹具写的一致 270 个，不一致 0 个" |
| 每封夹具下限 | `check_data.py`"每封的夹具数（base / violation / review / limitation / extra）"一行：reply 的 13 封第一个数都是 2，escalate 的 7 封第一个数都是 1；"至少一个完整回信"由脚本检查，不通过会报 FAIL |
| 替换检验 10、漏判 0 | `check_data.py`"S1-6 替换检验：10 次，必含仍通过（漏判）0 次" |
| 退货期限 30 天 | `check_data.py`"退货期限（从常见问题读出）：30 天" |
| 第 1 轮 19 个、18 个逐字、1 个补全；第 2 轮 21 个、10 个逐字、11 个补全 | 写证据时的一次性比对脚本：把每个 review、limitation 夹具的标题、正文、理由和来源文件逐字比对，并核对 `completed` 标记和比对结果一致（两处标记不一致，已改，见 `rework_r2.md` 第 2 节第 10 条） |
| 坏样本 5 个退出 1、找不到 node 退出 2 | `check_data_output.md` 第 2 节各段末尾的 shell 记录 |
| 180、160、48、330 格，不一致 0 | `compare_readback.py` 的 "cells compared"、"mismatches"、"TOTAL mismatches: 0" |
| 反证 54 处（53 + 1） | `compare_readback.py --prefix s1r1_` 的 "mismatches 53"、"mismatches 1"、"TOTAL mismatches: 54" |
| 三张空表 0 行 | `compare_readback.py` 的 "read-back rows 0 (count 0)" |
| 预期改了 53 格、测试邮件 1 格 | 写证据时的一次性比对脚本（`655aeaf` 和现在的 CSV 逐格比）；和反证那次的 53、1 一致 |
| 实例里 `demo_` 表 13 张 | `search_data_tables` 返回的 `count` 13（`tables.md` 第 1 节） |
| n8n 写操作 9 次、连接被重置 3 次 | `n8n_writes.md` 第 22–30 次，和会话记录里的工具调用对过 |
| 红线自检退出码 | `redlines.md` |
