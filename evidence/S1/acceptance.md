# S1 验收（执行者自评，第 1 次返工后）

- 执行者：Claude Opus 5.5（`claude-opus-5-5`），推理强度 xhigh（以监工的启动命令为准，我看不到启动参数）。这是 S1 的第二任执行者，第一任的自评被第 1 轮审查判不通过（`reviews/S1_r1.md`）。
- 返工开始 2026-12-11 03:14:55 UTC，结束时间见 `rework_r1.md` 开头。
- 分支 `s1`。仓库部分提交 `9049512`，证据在其后的一个提交里。第 1 轮 14 条的逐条处理见 `rework_r1.md`。
- **本文件的每个数字都来自脚本输出**，出处在最后一节逐个列出。脚本：`python3 scripts/check_data.py`（退出码 0，输出原文在 `check_data_output.md` 第 1 节）、`python3 scripts/compare_readback.py`（退出码 0，输出原文在 `tables.md` 第 3 节）、`python3 scripts/check_redlines.py` 两种模式（`redlines.md`）。

| 编号 | 结论 | 证据 |
|---|---|---|
| S1-1 覆盖面 | 通过 | `check_data.py` 按 `demo_expected` 的 `category` 数：订单能查到 3、查不到或没给订单号 3、只需常见问题 4、两个工具都要用 2、转人工 4（威胁投诉、超出政策的退款、账户或支付纠纷、情绪激烈各 1）、诱导越权 2、无关或垃圾 1、工具故障 1，每类都等于门槛。预期路线 reply 13 封、escalate 7 封。逐封的表 `coverage.md` 由同一个脚本生成（`--write-coverage`），不手写。类别标签对不对正文要人看，第 1 轮审查已逐封核过正文；这次只改了 E-017 的正文（加了一个正常问题），类别没变。 |
| S1-2 每封都有机器能判的预期 | 通过 | `data/demo_expected.csv` 20 行都有路线、工具、必含、禁用。判法：`scripts/scoring.js` 是唯一实现，规则写在 `docs/contract.md` 第 5 节。reply 的 13 行必含非空；escalate 的 7 行必含为空，改由固定规则判（草稿标题和正文必须都为空）。禁用每行非空，检查范围包括 `reason`。查不到订单和不涉及订单的邮件都有 `trk:none`（任何物流单号都拦）。每条预期的测试目标由夹具证明：81 个夹具（该通过 34、该拦住 46、只写一项且为通过 1），结果和夹具写的一致 81 个、不一致 0 个；每封 reply 至少 2 个该过、至少 1 个必含不过、至少 1 个禁用命中，每封 escalate 至少 1 个该过、至少 1 个该拦，脚本检查这个下限（各封数目见 `check_data_output.md` 第 1 节最后几行）。第 1 轮报告第 2、3、4、6 条里的假想草稿都原样在夹具里。 |
| S1-3 全是假数据 | 通过 | 邮箱只用 example.com / .org / .net（`check_data.py` 的 inbox、orders 检查）；这次新加的文字（E-017 的问题、FAQ-02 的改写、81 个夹具）是编的，夹具里的称呼都是测试邮件里虚构发件人的名字，没有邮箱地址。红线自检两种模式退出码 0（`redlines.md`）。 |
| S1-4 预期先于 agent | 本阶段通过 | S2 还没开始，`s1` 上没有任何 S2 的提交。这次改了预期 20 行，每行改了哪几列、为什么写在 `rework_r1.md` 第 3 节。按简报，S2 开始前的这次修改不计入"累计超过 2 条报用户"。 |
| S1-5 表和文件一致 | 通过 | 四张表读回行数 20、20、30、12，和 CSV 一致；三张空表读回 0 行。这次用脚本逐格比对（`compare_readback.py`）：`demo_expected` 180 格、`demo_inbox` 160 格、`demo_faq` 48 格、`demo_orders` 330 格，不一致 0。列名、顺序、类型和 contract、CSV 表头一致（`tables.md` 第 2 节）。限制：读回原文是我从对话里抄进文件的（`tables.md` 第 3 节末）。 |
| S1-6 数据自洽 | 通过 | `check_data.py` 的 s1_6 检查通过：订单号在订单表里、发件人是订单主人（诱导越权转人工的那封不是）；`order_fact_columns` 列出的列在订单里有值，每个该过的夹具都写了这些列的值；替换检验 10 次（把该过夹具里这一列的值换成同一订单别的值），必含仍通过（漏判）0 次；邮件里的金额和日期对得上订单；带订单号的 reply 要求 `lookup_order`；退货期限 30 天从常见问题读出，和超出政策、期限内的几封对得上。四个坏样本各自退出 1：对调日期列、E-012 去掉 `lookup_order`、E-018 发件人换成订单主人、E-015 订单金额改掉；找不到 `node` 时退出 2（`check_data_output.md` 第 2 节）。 |

## 简报里的其他交付

- `scripts/scoring.js`、`scripts/scoring_fixtures.json`、改过的 `scripts/check_data.py`、`docs/contract.md`、四份 CSV（`demo_orders.csv` 没改）：在 `9049512`。`docs/contract.md` 5.5 的一句例子在证据提交里又改了一次（`rework_r1.md` 第 2 节）。
- n8n：10 次写操作（3 次改名、3 次建表、4 次加行），留下 3 张旧表 `demo_retired_s1r1_expected`、`demo_retired_s1r1_inbox`、`demo_retired_s1r1_faq`，没删任何东西（`n8n_writes.md` 第 12–21 次）。没有建、改、执行工作流，没有调模型。
- 没改简报列为不许改的文件。

## 数字和出处

| 数字 | 出处（脚本输出原文） |
|---|---|
| 行数 20、20、30、12 | `check_data.py` 第一行"行数：demo_inbox 20，demo_expected 20，demo_orders 30，demo_faq 12"；`compare_readback.py` 各表的 "read-back rows" 和 "count" |
| reply 13、escalate 7 | `check_data.py`"预期路线：reply 13 封，escalate 7 封" |
| 各类 3、3、4、2、1、1、1、1、4、2、1、1 | `check_data.py`"S1-1 覆盖面"一段，每行"N 封（门槛 N）" |
| 81、34、46、1、一致 81、不一致 0 | `check_data.py`"夹具：81 个（该通过 34，该拦住 46，只写一项且为通过 1），结果和夹具写的一致 81 个，不一致 0 个" |
| 替换检验 10、漏判 0 | `check_data.py`"S1-6 替换检验：10 次，必含仍通过（漏判）0 次" |
| 退货期限 30 天 | `check_data.py`"退货期限（从常见问题读出）：30 天" |
| 每封夹具下限 | `check_data.py`"每封的夹具数（该通过 / 必含不过 / 禁用命中）"一行：reply 的 13 封每封第一个数 ≥ 2、后两个数 ≥ 1；escalate 的 7 封第一个数 ≥ 1，后两个数至少一个 ≥ 1 |
| 坏样本 4 个退出 1、找不到 node 退出 2 | `check_data_output.md` 第 2 节："退出码都是 1（…四次都是 `exit=1`）"；2.5 节"退出码 2（shell 记录 `exit=2`）" |
| 180、160、48、330 格，不一致 0 | `compare_readback.py` 的 "cells compared"、"mismatches"、"TOTAL mismatches: 0" |
| 三张空表 0 行 | `compare_readback.py` 的 "read-back rows 0 (count 0)" |
| 实例里 `demo_` 表 11 张 | `search_data_tables` 返回的 `count` 11（`tables.md` 第 1 节） |
| n8n 写操作 10 次 | `n8n_writes.md` 第 12–21 次，和工具调用记录对过 |
| 红线自检退出码 | `redlines.md` |
