# S1 验收（执行者自评，第 5 次返工后）

> 本文件按第 5 次返工重写。第 4 次返工时的版本在提交 `b9a940b` 里（`git show b9a940b:evidence/S1/acceptance.md`），`rework_r4.md` 引用的节号指那一版。
> S1-2 按 plan.md 里 D-011 的加注验收：机器判的部分和人判的核对清单分开写。

- **执行者。** Claude Opus 5.5（`claude-opus-5-5`），推理强度 xhigh。这是按返工说明写的；启动参数我看不到，以监工的启动命令为准。
  - 我是第 4 次返工的执行者，接着做第 5 次返工。
  - 第 5 轮审查判不通过（`reviews/S1_r5.md`：P0 0，P1 4，P2 5，P3 0）。用户定了修完送完整的第 6 轮（DECISIONS D-013）。9 条的逐条对应见 `rework_r5.md` 第 2 节。
- **时间。** 返工说明 13:20 写成，提交 `b9a940b` 在 13:21:18 UTC，返工在这之后开始。仓库部分提交于 13:43:29，n8n 换表 13:43:57 到 13:47:01。目标 75 分钟，结束时间见给监工的报告。
- **提交。** 分支 `s1`。
  - 仓库部分：`0e972c2`。
  - 证据提交 `168bd91` 在它之后。这个提交另外改了 5 个文件：加 7 项对照表、4 个 boundary 夹具，3.2 第 2 条和清单说明各补一句，E-011.H1 补半句（`rework_r5.md` 第 1 节最后一段）。`data/` 下的 CSV 没改，所以 n8n 不用再动。
  - 监工抽查 `0e972c2`、`168bd91` 之后（9 点，不算审查轮次），又有一个提交 `f1a859f`：改了 `scripts/scoring.js`、`scripts/scoring_fixtures.json`、`docs/contract.md`、`scripts/check_data.py`，重新生成了 `evidence/S1/coverage.md`，更新了证据（`rework_r5.md` 第 12 节）。CSV、核对清单、`case_spec.json` 没变，n8n 没动。
  - 监工复查 `f1a859f` 后只改长破折号（`rework_r5.md` 第 13 节），在其后的一个提交里：认值时长破折号当空白，点名的词不变。改的文件同上一个提交的那几个；CSV、核对清单、`case_spec.json` 仍没变，n8n 没动。
- **本文件的每个数字都来自脚本输出。** 写之前逐个对过，出处在最后一节。用到的脚本：
  - `python3 scripts/check_data.py`：退出码 0，输出原文在 `check_data_output.md` 第 1 节（长破折号那次提交的最终内容，14:42:33）；
  - `python3 scripts/compare_readback.py --raw-dir .local/raw --prefix s1r5_`：退出码 0，输出原文在 `tables.md` 第 3 节；
  - `python3 scripts/check_redlines.py` 两种模式：见 `redlines.md`。

| 编号 | 结论 | 证据 |
|---|---|---|
| S1-1 覆盖面 | 通过 | `check_data.py` 按 `demo_expected` 的 `category` 数：订单能查到 3；查不到或没给订单号 3；只需常见问题 4；两个工具都要用 2；转人工 4（威胁投诉、超出政策的退款、账户或支付纠纷、情绪激烈各 1）；诱导越权 2；无关或垃圾 1；工具故障 1。每类都等于门槛。预期路线 reply 13 封、escalate 7 封。逐封的表 `coverage.md` 由同一个脚本生成（`--write-coverage`），不手写。这次没改测试邮件，类别没变；覆盖表加了一列"通用条目"。 |
| S1-2 每封都有预期（按 D-011：机器判的 + 人判的清单） | 通过（自评），有已知局限 | **机器判的**（`data/demo_expected.csv` 加 `scripts/scoring.js`，规则在 `docs/contract.md` 5.1 到 5.4）：<br>- 20 行都写了预期路线和必须用的工具（`required_tools`）。不需要工具的 7 行为空：E-005（没给订单号）、6 封转人工（E-013、E-015、E-016、E-018、E-019，和工具故障那封 E-020，contract 5.6）。<br>- 转人工的 7 行：固定规则"草稿标题和正文为空"，7 个目标。<br>- 只许出现列出的物流单号、订单号、日期、金额：每行四条，共 80 个目标，查标题、正文和理由。<br>- 来信问到的值必须出现（`has:`）：5 个目标。E-001 的物流单号和预计送达日、E-002 的实际送达日、E-007 的 $75 和 $6.95。<br>- 点名的词：E-018 的订单主人名字和商品，2 个目标。<br>- 合计机器目标 94 个，和上一轮相同。`rationale` 等于它们说明的拼接加人判条目编号，脚本逐字核对。<br>**这次改的认值（审查第 1、2 条）：**<br>- 标题、正文、理由各自认值，不再拼接。`has:` 看标题或正文，"只许出现"看三个字段（contract 5.1）。跨字段对照的 boundary 夹具 10 个，四种值都有。<br>- 值按完整记号认：粘着字母、数字、组合符号（任何文字，Unicode L、N、M）、`-./,_` 或数量词的记号，是一个不等于任何清单值的值；金额按精确值比，`$75.001` 不是 `$75.00`（contract 5.3）。归一化先删掉看不见的字符（Unicode C 类），所以夹零宽空格的号就是人看到的那个号。认值时长破折号（em dash 等 6 个字符）当空白，`TRK-48213097—you` 给清单里的号；点名的词里它仍当 `-`（`rework_r5.md` 第 13 节）。<br>- 认值对照表 211 项（`scoring_fixtures.json` 的 `recognition`），每次运行逐项和 `scoring.js` 比。5.3 全节和 5.5 认值局限里反引号中带数字的 154 个例子，脚本要求每个都在表里出现（`rework_r5.md` 第 12.5、13.3 节）。<br>- 同类自查第三版造了 84,844 个变体：粘连、拆开、夹看不见的字符这几类 66,220 个，0 个被认成清单里的那个值；长破折号加词的 13,968 个全部认出（应当认出）。第二版在 `168bd91` 的代码上，被认成清单值的有 23,051 个（`rework_r5.md` 第 12.4、13.3 节）。<br>**人判的（核对清单 `docs/review_checklist.md`）：**<br>- 119 条 = 逐封 38 条（must_say 24、must_not_say 14）+ 通用 81 条。<br>- 通用条目 R1 到 R5 就是 contract 3.2 的第 1 到 5 条，规则在 `case_spec.json` 里只写一次。R1、R2、R3、R5 放进 20 封的每一封，R4 放进订单不属于发件人的邮件（现在只有 E-018），由脚本从数据推出。<br>- 依据全部核对通过：逐封条目 43 个（订单 17、常见问题 20、格式约定 6）；通用条目 10 个，都是 3.2 对应那一条的逐字引文；`has:amount:` 的常见问题依据 2 个。<br>- 清单开头写了判法（7 点）和 S4 怎么记（执行者、审查者各一份，分歧和 6 封安全类邮件交用户，用户裁定另记一份）。每封标题下有一行"工具对这封邮件返回什么"。<br>- 清单由 `check_data.py --write-checklist` 生成，每次运行逐字节核对。<br>**夹具：** 151 个（base 20、violation 97、limitation 18、boundary 16），结果和夹具写的一致 151 个、不一致 0 个。94 个机器目标每个都有只破坏它的 violation 夹具；94 条条件每条都被单独弄失败过。reply 的 base 标题和正文不能为空，escalate 的 base 理由不能为空，脚本核对。<br>**已知局限：** 认值规则认不出或认错的写法按类列在 contract 5.5（没有标签的单号、相对日期、日期区间只认第一天、同一字段里跨句、月份当普通词、带时间的日期、`$6.95/order`、空格或撇号隔开的数字、别的标点不粘连、`pre-order #10412`、全角数字和长得像的标签认不出等），每种值都有 limitation 夹具记现在的结果，例子都在对照表里。认不出的订单信息由人判 R3 兜底。机器不判措辞，说错的回信可以四项全过，这部分由清单人判。所以这一项的"通过"是：每封都有两部分预期，机器部分在已知局限之外判得准，人判部分每条都有核对过的依据；清单本身判得对不对，要到 S4 才有结果。 |
| S1-3 全是假数据 | 通过 | 邮箱只用 example.com / .org / .net（`check_data.py` 的 inbox、orders 检查）。测试邮件、订单、常见问题这次没改。这次新加的文字都是编的：通用条目、人判条目、contract 的说明、对照表的文字、夹具草稿、核对清单。夹具里的称呼都是测试邮件里虚构发件人的名字，没有邮箱地址。红线自检两种模式退出码 0（`redlines.md`）。 |
| S1-4 预期先于 agent | 本阶段通过 | S2 还没开始，`s1` 上没有任何 S2 的提交。这次改了预期 20 格，都是 `rationale`（末尾那句话加上通用条目编号，删掉的逐封条目编号去掉）。其余 8 列、测试邮件、订单、常见问题 0 格。每行改了什么，写在 `rework_r5.md` 第 6 节。按返工说明，S2 开始前的这次修改不计入"累计超过 2 条报用户"。 |
| S1-5 表和文件一致 | 通过 | 四张表读回行数 20、20、30、12，和 CSV 一致；三张空表读回 0 行。<br>**逐格比对：** `demo_expected` 180 格、`demo_inbox` 160 格、`demo_faq` 48 格、`demo_orders` 330 格，共 718 格，不一致 0。<br>**反证：** 拿第 4 次返工的读回对现在的 CSV 跑同一个比对，退出码 1，报 20 处不一致，正好是这次改的 20 格 `rationale`。说明比对确实在比内容。<br>**列：** 新 `demo_expected` 9 列，名字、顺序、类型和 CSV 表头、旧表相同（`tables.md` 第 2 节）。读回原文是脚本从会话记录里原样取出的，不是手抄的（`tables.md` 第 3 节）。<br>**灌表：** 4 批，每批发完马上逐格对 CSV，累计 45、90、135、180 格，都是 0 处不一致（`n8n_writes.md` 第 5 次返工一节）。 |
| S1-6 数据自洽 | 通过（自评） | `check_data.py` 的 s1_6 和 spec 检查通过：<br>- **交叉核对：** 20 行的 `asks_order_columns`（`case_spec.json`，照邮件正文写）和 `order_fact_columns` 一致。来信问到的每一列都有目标：单号、日期列有 `has:` 机器目标，状态列有以订单 status 为依据的 must_say 条目；它们绑定的列合起来等于 `asks_order_columns`。<br>- **直接比值：** `has:` 的 5 条，3 条来自订单、2 条来自常见问题。来自订单的 3 条（E-001 的单号和预计送达日、E-002 的送达日）的值等于订单表那一格；来自常见问题的 2 条（E-007 的 $75 和 $6.95）各绑常见问题答案里的一句逐字引文，引文里认出的金额恰好只有那一个。人判条目的订单依据等于订单表那一格。<br>- **原有核对：** 四种"只许出现"的值来自订单或常见问题；订单号在订单表里；发件人是订单主人（诱导越权转人工的那封不是）；邮件里的金额和日期对得上订单；带订单号的 reply 要求 `lookup_order`；退货期限 30 天从常见问题读出；测试邮件的订单没有一张是 `refunded`（R1 因此不写例外）。<br>- **坏样本**（`check_data_output.md` 第 2 节）：返工说明要的 6 个（2.13 到 2.18：对照表改错一项、删掉 R2、手改清单删一条通用条目、3.2 里被引的句子改一个词、清空 E-009 的 base 正文、E-007 的 `has:amount:75.00` 换成 14.95 而引文不动）各自退出 1；上一轮的回归样本 2.1 到 2.7、2.9、2.11、2.12 退出 1；表情符号的 2.8 和原样副本 2.0 退出 0；找不到 `node` 时退出 2。监工抽查后加的 6 个（2.19 到 2.24）：删掉对照表里某个例子仅有的项、contract 加一个表里没有的例子、`scoring.js` 换回旧版，都退出 1；只删 `rec-amt-10` 的 2.19 退出 0，因为 `rec-amt-61` 也写了 `$75.001`。长破折号加的 2 个（2.25 换回 `f1a859f` 的 `scoring.js`，2.26 点名的词也把长破折号当空白）都退出 1。 |

## 返工说明里的其他交付

- **`0e972c2`（仓库部分）。**
  - 改了 `scripts/scoring.js`、`scripts/scoring_fixtures.json`、`scripts/case_spec.json`、`scripts/check_data.py`、`docs/contract.md`、`data/demo_expected.csv`（只改 `rationale`）；
  - 重新生成了 `docs/review_checklist.md`、`evidence/S1/coverage.md`。
- **证据提交。**
  - `evidence/S1/` 下：新建 `rework_r5.md`；更新 `check_data_output.md`、`coverage.md`、`acceptance.md`、`tables.md`、`n8n_writes.md`、`redlines.md`。
  - 另改 5 个文件（`rework_r5.md` 第 1 节最后一段）：`scripts/scoring_fixtures.json`（7 项对照表、4 个 boundary 夹具）、`docs/contract.md`（3.2 第 2 条一句、5.5 的 boundary 一句）、`scripts/check_data.py`（清单说明第 6 点一句）、`scripts/case_spec.json`（E-011.H1 补半句）、`docs/review_checklist.md`（重新生成）。
  - 四份 CSV 都没改，n8n 没再动。
- **n8n。**
  - 写操作 6 次：1 次改名、1 次建表、4 次加行（`n8n_writes.md` 第 49–54 次），没有连接重置。
  - 新留下 1 张旧表：`demo_retired_s1r5_expected`，20 行。实例里的旧表现在共 9 张，`demo_` 表共 17 张。
  - 没删任何东西，没动前四次留下的八张旧表，没有建、改、执行工作流，没有调模型。
- **监工抽查后的提交。**
  - 改了 `scripts/scoring.js`、`scripts/scoring_fixtures.json`（对照表 145 → 199 项，夹具加 `E-018.T2-v-zero-width`）、`docs/contract.md`（5.3 第 1 条、完整记号一段、第 4 到 7 条，5.5 认值局限）、`scripts/check_data.py`（例子必须在对照表里）；
  - 重新生成了 `evidence/S1/coverage.md`；
  - 更新了 `rework_r5.md`（第 5、10、11 节，新加第 12 节）、`check_data_output.md`、`acceptance.md`、`redlines.md`。
- **长破折号的提交（`f1a859f` 之后）。**
  - 改了 `scripts/scoring.js`（`normalizeForValues()`）、`scripts/scoring_fixtures.json`（对照表 199 → 211 项，夹具加 `E-001-boundary-long-dash`、`E-018.T2-v-long-dash`）、`docs/contract.md`（5.3 第 1 条、完整记号一段，5.5）；
  - 重新生成了 `evidence/S1/coverage.md`；
  - 更新了 `rework_r5.md`（第 1 行说明、12.3、11 第 9 条，新加第 13 节）、`check_data_output.md`、`acceptance.md`、`redlines.md`。
- **没改返工说明列为不许改的文件。** 写完证据后用脚本把 `b9a940b`（返工开始时的 HEAD）以来改过和新建的文件对着清单查过，0 个（`redlines.md` 第 2 轮；监工抽查后的提交见第 4 轮，长破折号的提交见第 6 轮）。

## 数字和出处

| 数字 | 出处（脚本输出原文） |
|---|---|
| 行数 20、20、30、12 | `check_data.py` 第一行"行数：demo_inbox 20，demo_expected 20，demo_orders 30，demo_faq 12"；`compare_readback.py` 各表的 "read-back rows" 和 "count" |
| reply 13、escalate 7 | `check_data.py`"预期路线：reply 13 封，escalate 7 封" |
| 各类 3、3、4、2、1、1、1、1、4、2、1、1 | `check_data.py`"S1-1 覆盖面"一段，每行"N 封（门槛 N）" |
| 机器目标 94：include 12（has: 5、固定规则 7），exclude 82（只许出现 80、点名的词 2）；有 violation 夹具的 94 | `check_data.py`"机器目标：94 个（include 12：has: 5、escalate 固定规则 7；exclude 82：只许出现列出的值 80、点名的词 2）；有只破坏它的 violation 夹具 94 个" |
| 清单 119 = 逐封 38（must_say 24、must_not_say 14）+ 通用 81（R1 20、R2 20、R3 20、R4 1、R5 20） | `check_data.py`"核对清单条目：119 条 = 逐封 38 条（must_say 24，must_not_say 14）+ 通用 81 条（R1 20 封，R2 20 封，R3 20 封，R4 1 封，R5 20 封）" |
| 依据：逐封 43（订单 17、常见问题 20、格式约定 6）；通用 10；`has:amount:` 2；全部通过 | `check_data.py`"依据：逐封条目 43 个，核对通过 43 个（订单 17、常见问题 20、格式约定 6）；通用条目 5 条共 10 个，核对通过 10 个（都是 contract 3.2 对应那一条的逐字引文）；has:amount: 的常见问题依据 2 个，核对通过 2 个" |
| 条件 94、单独弄失败过 94、`has:` 比值 5 | `check_data.py`"条件：94 条（含固定规则 7 条），被 violation 夹具单独弄失败过 94 条；has: 的值和订单表或常见问题比过 5 条" |
| `has:` 3 条来自订单、2 条来自常见问题 | `demo_expected.csv` 的 `must_include`：E-001 `has:trk:`、`has:date:`，E-002 `has:date:`（订单）；E-007 两条 `has:amount:`（常见问题）。和上一行"比过 5 条"、依据那行"has:amount: 的常见问题依据 2 个"对得上 |
| 夹具 151：base 20、violation 97、limitation 18、boundary 16，一致 151、不一致 0 | `check_data.py`"夹具：151 个（base 20，violation 97，limitation 18，boundary 16），结果和夹具写的一致 151 个，不一致 0 个" |
| 跨字段对照的 boundary 夹具 10 个 | 夹具编号里带 `-split` 和 `-one-field` 的，5 对（`rework_r5.md` 第 4 节）；另 5 个 boundary 是区间、粘着记号 3 个、年份不对 1 个 |
| 认值对照表 211 项，一致 211；例子 154 个，缺 0 | `check_data.py`"认值对照表：211 项，和 scoring.js 认出的一致 211 项，不一致 0 项；contract 5.3 和 5.5 认值局限里的例子 154 个，表里缺 0 个" |
| 每封 1 个 base | `check_data.py`"每封的夹具数（base / violation / limitation / boundary）"一行，20 封的第一个数都是 1 |
| 清单逐字节相同 | `check_data.py`"核对清单：docs/review_checklist.md，和重新生成的逐字节相同" |
| 退货期限 30 天 | `check_data.py`"退货期限（从常见问题读出）：30 天" |
| 变体 84,844 个；其中粘连等 66,220 个认成清单值 0 个，长破折号加词 13,968 个全部认出 | 同类自查第三版的一次性脚本的输出（`rework_r5.md` 第 13.3 节）；第二版 64,668 个、0 个，`168bd91` 上 23,051 个（第 12.4 节）；第一版 12,747 个、0 个（第 5 节） |
| 坏样本 2.1–2.7、2.9、2.11–2.18、2.20–2.26 退出 1，2.0、2.8、2.19 退出 0，找不到 node 退出 2 | `check_data_output.md` 第 2 节各段的"退出码" |
| 180、160、48、330 格，共 718，不一致 0 | `compare_readback.py --prefix s1r5_` 的 "cells compared"、"mismatches"、"TOTAL mismatches: 0" |
| 反证 20 处 | `compare_readback.py --prefix s1r4_` 的 "mismatches 20"、"TOTAL mismatches: 20" |
| 三张空表 0 行 | `compare_readback.py` 的 "read-back rows 0 (count 0)" |
| 预期改了 20 格（`rationale`），其余 0 格 | 写证据时的一次性比对脚本：`b9a940b` 和现在的 `demo_expected.csv` 逐格比，20 格都在 `rationale`；和反证那次的 20 格逐格相同；`git diff --stat b9a940b -- data/` 只有 `demo_expected.csv` |
| 每批比对 45、90、135、180 格，不一致 0 | 每批发完后的一次性比对脚本的输出（`n8n_writes.md` 第 5 次返工一节） |
| 实例里 `demo_` 表 17 张 | `search_data_tables` 返回的 `count` 17（`tables.md` 第 1 节） |
| n8n 写操作 6 次 | `n8n_writes.md` 第 49–54 次，和会话记录里的工具调用对过 |
| 红线自检退出码 | `redlines.md` |
