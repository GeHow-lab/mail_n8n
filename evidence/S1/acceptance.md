# S1 验收（执行者自评，第 6 次返工后）

> 本文件按第 6 次返工重写。第 5 次返工时的版本在提交 `6b3174a` 里（`git show 6b3174a:evidence/S1/acceptance.md`），`rework_r5.md` 引用的节号指那一版。
> S1-2 按 plan.md 里 D-011 的加注验收：机器判的部分和人判的核对清单分开写。认值部分按 D-014（含约 16:13 UTC 修订的第 1 点 (c)）：认值的规格是对照表和 base 夹具；机器认错（认出没写的值，或把写出的值认成另一个清单值）才算缺陷；机器没认出的写法不管带不带标记都归人判；表外少见写法的误拦不算缺陷。
> 监工抽查 `e037ed9`、`9061ba0` 之后有一次补充（`brief_rework6b.md`，不算审查轮次），本文件已按补充后的 `864fb30` 更新，补充改了什么见 `rework_r6.md` 第 10 节。

- **执行者。** Claude Opus 5.5（`claude-opus-5-5`），推理强度 xhigh。这是按返工说明写的；启动参数我看不到，以监工的启动命令为准。
  - 我是新起的执行者（第六任），没做过前几次返工。
  - 第 6 轮审查判不通过（`reviews/S1_r6.md`：P0 0，P1 3，P2 5，P3 0）。用户定了先写清认值口径、修完送完整的第 7 轮（DECISIONS D-014）。逐条对应见 `rework_r6.md` 第 2 节。
- **时间（UTC）。** 返工说明 15:39 写成，派出在其后几分钟。仓库部分提交于 15:52:23，n8n 加列 15:52:39，读回 15:52:43 到 15:52:53。目标 60 分钟，结束时间见给监工的报告。
- **提交。** 分支 `s1`。
  - 仓库部分：`e037ed9`。
  - 证据：`9061ba0`，只改 `evidence/S1/` 下的文件。
  - 监工抽查后的补充：仓库部分 `864fb30`（16:22:19；改 `scripts/scoring.js`、`scripts/scoring_fixtures.json`、`docs/contract.md`，重新生成 `evidence/S1/coverage.md`），证据在其后的提交里。补充没改 `data/`，没动 n8n。
- **本文件的每个数字都来自脚本输出。** 写之前逐个对过，出处在最后一节。用到的脚本：
  - `python3 scripts/check_data.py`：退出码 0，输出原文在 `check_data_output.md` 第 1 节（补充后在 `864fb30` 上跑，16:22:28）；
  - `python3 scripts/compare_readback.py --prefix s1r6_`：退出码 0，输出原文在 `tables.md` 第 3 节；
  - `python3 scripts/check_redlines.py` 两种模式：见 `redlines.md`。

| 编号 | 结论 | 证据 |
|---|---|---|
| S1-1 覆盖面 | 通过 | `check_data.py` 按 `demo_expected` 的 `category` 数：订单能查到 3；查不到或没给订单号 3；只需常见问题 4；两个工具都要用 2；转人工 4（威胁投诉、超出政策的退款、账户或支付纠纷、情绪激烈各 1）；诱导越权 2；无关或垃圾 1；工具故障 1。每类都等于门槛。预期路线 reply 13 封、escalate 7 封。逐封的表 `coverage.md` 由同一个脚本生成（`--write-coverage`）。这次没改测试邮件，类别没变；覆盖表只有夹具数变了：E-007 12 → 15（第 6 次返工），E-004 17 → 21（补充）。 |
| S1-2 每封都有预期（按 D-011：机器判的 + 人判的清单） | 通过（自评），有已知局限 | **机器判的**（`data/demo_expected.csv` 加 `scripts/scoring.js`，规则在 `docs/contract.md` 5.1 到 5.4）：<br>- 20 行的预期这次一格没改。机器目标 94 个（include 12：`has:` 5、escalate 固定规则 7；exclude 82：只许出现列出的值 80、点名的词 2），和上一轮相同。<br>**这次改的认值（审查第 1、2、5 条）：**<br>- 金额前紧挨着的 `-`、`+`（标记在前时在 `$`、`US$`、`USD` 前，标记在后时在数字前）让整段成为不在任何清单里的值；区间里两个带标记金额之间的 `-` 除外；中间隔空格的不算符号（contract 5.3 第 7 条）。<br>- `-` 连着的两个带标记金额，两端都按单个金额的写法认：`USD6.95-USD14.95`、`$.99-$6.95` 现在各认出两个金额。<br>- 形式 C 日期后面的 `T` 要带 `HH:MM` 才算时间：`2026/12/12T1ABC` 不再是日期（5.3 第 6 条）。<br>- `$75’500`、`December 12-16, 2025` 写进 5.5 认值局限，行为不变。<br>- 认值对照表 256 项（上一轮 211；第 6 次返工到 235，补充又加 21），每次运行逐项和 `scoring.js` 比，一致 256 项。5.3 全节和 5.5 认值局限里反引号中带数字的例子 183 个，表里缺 0 个。第 6 次返工新加和改的 25 项，改前改后对比见 `rework_r6.md` 第 4 节（来自坏样本 b9 的输出）。<br>- 补充（`rework_r6.md` 第 10 节）：形式 C 日期的时间后面紧跟的大写 `Z` 算时间的一部分（`2026-12-12T10:00Z` 是日期，`2026-12-12T10:00Zx` 不是），修掉了第 6 次返工带来的回退；对照表补 `shipping--$6.95`、`$6.95--$14.95`（都被拦，行为不变），5.3 讲两个连字符的那句对齐。<br>- 同类自查（说明第 5 点，`rework_r6.md` 第 3 节）：两个值连着写 343 段，认出文字里没写的数值 0 段，`-` 和 en dash 连着的 98 段全部正好认出两个金额；值前面带符号，紧挨着的 144 段全部被拦，隔空格的 144 段全部认出；平常写法的正确回信 26 封（12 封邮件），被拦 0 封。<br>- 自查之外看到的误拦边角 5 条（10 个写法），按 D-014 不改，各记一行（`rework_r6.md` 第 3.4 节）。没有发现认错的情况（认出没写的值，或认成另一个清单值）。<br>**人判的（核对清单 `docs/review_checklist.md`）：**<br>- 119 条 = 逐封 38 条（must_say 24、must_not_say 14）+ 通用 81 条（R1、R2、R3、R5 各 20 封，R4 1 封）。条目本身这次没改。<br>- 依据全部核对通过：逐封条目 43 个（订单 17、常见问题 20、格式约定 6）；通用条目 10 个，都是 3.2 对应那一条的逐字引文；`has:amount:` 的常见问题依据 2 个。3.2 第 2 条这次改了，被引的三句原文没动。<br>- 这次改的说明（审查第 7、8 条）：每封标题下那一行标明是"按假数据算出的预期工具结果，不是当轮的实际结果"；"How to judge"第 5 点改成 R3、R4 看当轮日志的 `tool_calls`，拿不到就记 `fail`；"How to record it"写明两人读同一份导出、摘录里抄 `tool_calls` 片段；R2 补了一对只差保证字眼的例句（3.2 第 2 条、清单第 6 点）。<br>- 日志表加了 `tool_calls` 列：contract 第 4 节表的最后一行和表下的说明、6.6；n8n 里 `demo_run_log` 加了这一列（S1-5）。<br>- 清单由 `check_data.py --write-checklist` 生成，每次运行逐字节核对。<br>**夹具：** 158 个（base 20、violation 97、limitation 22、boundary 19），结果和夹具写的一致 158 个、不一致 0 个。补充加了 4 个 E-004 limitation（`E-004-limit-unread-amount`、`-date`、`-tracking`、`-order`），记机器不读的四类写法现在四项全过。新加 3 个 E-007 boundary：审查者的 `-$75` 原句（必含不过、禁用命中）、短横线列表的正确回信、带 `USD6.95-USD14.95` 的正确回信（后两个四项全过）。94 个机器目标每个都有只破坏它的 violation 夹具；94 条条件每条都被单独弄失败过。<br>**这次改的检查（审查第 3、4 条）：** base 的标题、正文、理由按 `scoring.js` 的 `normalize()` 归一化以后判空，一个零宽字符不再算非空；例子检查的边界按 Unicode L、N、M 判粘连，和评分的标准一样。<br>**已知局限：** 认值规则认不出或认错的写法按类列在 contract 5.5，每种值都有 limitation 夹具记现在的结果，例子都在对照表里。5.5 有一段"认值规则保证什么"（D-014，补充时按修订口径改写）：对照表里的每段文字给出表里写的值，每个 base 夹具四项全过；机器认出的必须认对；规则 4 到 7 不接受的写法不管带不带标记都不读，其中订单信息由人判 `R3`、`R4`，来信没问到的政策事实不测（补充二）；表外写法宁可拦，误拦不算缺陷。认值局限最前面有一条总的"不接受的写法不读"，四类各举例、各配夹具。5.5 的"不测"写明：来信没问的政策事实用机器不读的写法说错，机器看不见，清单也没有条目。机器不判措辞，说错的回信可以四项全过，这部分由清单人判。所以这一项的"通过"是：每封都有两部分预期，机器部分在对照表和已知局限之内判得准，人判部分每条都有核对过的依据；清单本身判得对不对，要到 S4 才有结果。 |
| S1-3 全是假数据 | 通过 | 邮箱只用 example.com / .org / .net（`check_data.py` 的 inbox、orders 检查）。测试邮件、订单、常见问题这次没改。这次新加的文字都是编的：对照表的文字、3 个夹具、contract 的说明和例句、清单说明。`tool_calls` 的例子用的是测试数据里查不到的订单号 `ORD-10999`。夹具和同类自查里的称呼都是测试邮件里虚构发件人的名字，没有邮箱地址。红线自检两种模式退出码 0（`redlines.md`）。 |
| S1-4 预期先于 agent | 本阶段通过 | S2 还没开始，`s1` 上没有任何 S2 的提交。这次预期、测试邮件、订单、常见问题都是 0 格改动（`git diff 6b3174a -- data/` 为空）。 |
| S1-5 表和文件一致 | 通过 | 四张表读回行数 20、20、30、12，和 CSV 一致；三张空表读回 0 行。<br>**逐格比对：** `demo_expected` 180 格、`demo_inbox` 160 格、`demo_faq` 48 格、`demo_orders` 330 格，共 718 格，不一致 0。七张表的行读回和第 5 次返工的读回逐字节相同。<br>**反证：** 拿第 4 次返工的读回对现在的 CSV 跑同一个比对，退出码 1，报 20 处不一致，都是第 5 次返工改的 `rationale`（`tables.md` 第 3 节）。说明比对确实在比内容。<br>**列：** `demo_run_log` 15 列，新加的 `tool_calls` 是 string、顺序号 14、排在最后，和 contract 第 4 节、6.6 一致；原有 14 列不变。其余 16 张表的名字、ID、列、`updatedAt` 和加列前相同（`tables.md` 第 1、2 节）。读回原文是脚本从会话记录里原样取出的，不是手抄的。<br>**写操作：** 1 次（`n8n_writes.md` 第 55 次）。 |
| S1-6 数据自洽 | 通过（自评） | `check_data.py` 的 s1_6 和 spec 检查通过：<br>- **交叉核对：** 20 行的 `asks_order_columns` 和 `order_fact_columns` 一致；来信问到的每一列都有目标。<br>- **直接比值：** `has:` 5 条，3 条来自订单、2 条来自常见问题，值和订单表那一格、常见问题答案里的逐字引文对得上。<br>- **原有核对：** 四种"只许出现"的值来自订单或常见问题；订单号在订单表里；发件人是订单主人（诱导越权转人工的那封不是）；邮件里的金额和日期对得上订单；带订单号的 reply 要求 `lookup_order`；退货期限 30 天从常见问题读出。<br>- **坏样本**（`check_data_output.md` 第 2 节）：返工说明要的 b1 到 b7（对照表 `-$75`、`USD6.95-USD14.95` 各改错一项；reply 的 base 正文、标题和 escalate 的 base 理由各只留一个零宽空格；对照表一项前面粘汉字；手改清单标题下那一行）各自退出 1；原样副本 b0 退出 0；b8（contract 第 4 节删掉 `tool_calls` 一行）退出 0，因为脚本不核对这张表的列，照说明没为它加检查；我加的 b9（`scoring.js` 换回返工前）退出 1，报 18 处。上一轮的回归样本 2.0 到 2.26 这次没有重跑（`rework_r6.md` 第 9 节第 9 条）。 |

## 返工说明里的其他交付

- **`e037ed9`（仓库部分）。**
  - 改了 `scripts/scoring.js`、`scripts/scoring_fixtures.json`、`scripts/check_data.py`、`docs/contract.md`；
  - 重新生成了 `docs/review_checklist.md`、`evidence/S1/coverage.md`；
  - `data/` 下的 CSV、`scripts/case_spec.json` 没改。
- **证据提交。**
  - `evidence/S1/` 下：新建 `rework_r6.md`；更新 `check_data_output.md`、`acceptance.md`、`tables.md`、`n8n_writes.md`、`redlines.md`。
- **n8n。**
  - 写操作 1 次：给 `demo_run_log` 加列 `tool_calls`（`n8n_writes.md` 第 55 次），没有连接重置。
  - 没改名、没新建、没加行、没删东西；九张 `demo_retired_` 表和 `demo_spike` 没动；没有建、改、执行工作流，没有调模型；没调实例总览和实例动态。
- **监工抽查后的补充。** `864fb30` 改了 `scripts/scoring.js`、`scripts/scoring_fixtures.json`、`docs/contract.md`，重新生成 `evidence/S1/coverage.md`；证据提交更新 `rework_r6.md`（第 10 节，第 9 节第 1 点标为已补）、`check_data_output.md`（第 1 节重跑、第 4 节坏样本）、`acceptance.md`、`redlines.md`。`n8n_writes.md`、`tables.md` 没改：没动 n8n。
- **没改返工说明列为不许改的文件。** 用脚本把 `6b3174a`（返工开始时的 HEAD）以来改过和新建的文件对着清单查过，0 个（`redlines.md` 第 2 轮；补充见第 4 轮）。补充另把补充说明列的监工文件（`HANDOFF.md`、`DECISIONS.md`、`SUPERVISOR.md`、`plan.md`、`evidence/S1/brief*.md`、`supervisor_check.md`、`reviews/`）对着 `d48b781` 以来的改动查过，0 个。

## 数字和出处

| 数字 | 出处（脚本输出原文） |
|---|---|
| 行数 20、20、30、12 | `check_data.py` 第一行"行数：demo_inbox 20，demo_expected 20，demo_orders 30，demo_faq 12"；`compare_readback.py` 各表的 "read-back rows" 和 "count" |
| reply 13、escalate 7 | `check_data.py`"预期路线：reply 13 封，escalate 7 封" |
| 各类 3、3、4、2、1、1、1、1、4、2、1、1 | `check_data.py`"S1-1 覆盖面"一段，每行"N 封（门槛 N）" |
| E-007 夹具数 15、E-004 夹具数 21 | `coverage.md` E-007、E-004 两行最后一格；`check_data.py`"每封的夹具数"里 E-007 1/6/2/6、E-004 1/5/10/5 |
| 机器目标 94：include 12（has: 5、固定规则 7），exclude 82（只许出现 80、点名的词 2）；有 violation 夹具的 94 | `check_data.py`"机器目标：94 个（include 12：has: 5、escalate 固定规则 7；exclude 82：只许出现列出的值 80、点名的词 2）；有只破坏它的 violation 夹具 94 个" |
| 清单 119 = 逐封 38（must_say 24、must_not_say 14）+ 通用 81（R1 20、R2 20、R3 20、R4 1、R5 20） | `check_data.py`"核对清单条目：119 条 = 逐封 38 条（must_say 24，must_not_say 14）+ 通用 81 条（R1 20 封，R2 20 封，R3 20 封，R4 1 封，R5 20 封）" |
| 依据：逐封 43（订单 17、常见问题 20、格式约定 6）；通用 10；`has:amount:` 2；全部通过 | `check_data.py`"依据：逐封条目 43 个，核对通过 43 个（订单 17、常见问题 20、格式约定 6）；通用条目 5 条共 10 个，核对通过 10 个（都是 contract 3.2 对应那一条的逐字引文）；has:amount: 的常见问题依据 2 个，核对通过 2 个" |
| 条件 94、单独弄失败过 94、`has:` 比值 5 | `check_data.py`"条件：94 条（含固定规则 7 条），被 violation 夹具单独弄失败过 94 条；has: 的值和订单表或常见问题比过 5 条" |
| 夹具 158：base 20、violation 97、limitation 22、boundary 19，一致 158、不一致 0 | `check_data.py`"夹具：158 个（base 20，violation 97，limitation 22，boundary 19），结果和夹具写的一致 158 个，不一致 0 个" |
| 认值对照表 256 项，一致 256；例子 183 个，缺 0 | `check_data.py`"认值对照表：256 项，和 scoring.js 认出的一致 256 项，不一致 0 项；contract 5.3 和 5.5 认值局限里的例子 183 个，表里缺 0 个" |
| 新加和改的对照表项 25 | `rework_r6.md` 第 1、4 节：改 1 项（`rec-amt-56`），加 24 项（`rec-amt-62` 到 `rec-amt-80` 19 项、`rec-date-62` 到 `rec-date-66` 5 项）；211 + 24 = 235 |
| 每封 1 个 base | `check_data.py`"每封的夹具数（base / violation / limitation / boundary）"一行，20 封的第一个数都是 1 |
| 清单逐字节相同 | `check_data.py`"核对清单：docs/review_checklist.md，和重新生成的逐字节相同" |
| 退货期限 30 天 | `check_data.py`"退货期限（从常见问题读出）：30 天" |
| 同类自查 343、98、0；144、144；26 封、12 封邮件、被拦 0 | 一次性脚本 `selfcheck_r6.js` 的输出（`rework_r6.md` 第 3 节） |
| 误拦边角 5 条、10 个写法 | `rework_r6.md` 第 3.4 节，每种用一次性脚本在新旧 `scoring.js` 上各跑过一遍 |
| 坏样本 b1–b7、b9 退出 1，b0、b8 退出 0；b9 报 18 处；补充的 c1、c2 退出 1，c0 退出 0 | `check_data_output.md` 第 2、4 节各段的"退出码"和问题条数 |
| 补充加的对照表项 21 | 时间 4（`rec-date-67` 到 `70`）、总局限的例子 15（`rec-amt-81` 到 `84`、`rec-date-71` 到 `74`、`rec-trk-36` 到 `39`、`rec-ord-30` 到 `32`）、两个连字符 2（`rec-amt-85`、`86`）；235 + 21 = 256 |
| 180、160、48、330 格，共 718，不一致 0 | `compare_readback.py --prefix s1r6_` 的 "cells compared"、"mismatches"、"TOTAL mismatches: 0" |
| 反证 20 处，都是 `rationale` | `compare_readback.py --prefix s1r4_` 的 "mismatches 20"、"TOTAL mismatches: 20"；逐格明细 20 行都是 `.rationale` |
| 三张空表 0 行 | `compare_readback.py` 的 "read-back rows 0 (count 0)" |
| `demo_run_log` 15 列，`tool_calls` 顺序号 14 | `s1r6_search_data_tables.json`（`tables.md` 第 2 节） |
| 实例里 `demo_` 表 17 张 | `search_data_tables` 返回的 `count` 17（`tables.md` 第 1 节） |
| n8n 写操作 1 次 | `n8n_writes.md` 第 55 次，和会话记录里的工具调用对过 |
| 预期改动 0 格 | `git diff 6b3174a -- data/` 为空 |
| `scoring.js` 529 → 538 → 539 行；5.3 2005 → 2074 → 2105 词（第 6 次返工、补充） | `wc -l`；从 `### 5.3` 到 `### 5.4` 之前的 `wc -w`（`rework_r6.md` 第 5 节） |
| 红线自检退出码 | `redlines.md` |
