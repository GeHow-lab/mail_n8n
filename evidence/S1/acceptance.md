# S1 验收（执行者自评，第 4 次返工后）

> 本文件按第 4 次返工重写。第 3 次返工时的版本在提交 `257243c` 里（`git show 257243c:evidence/S1/acceptance.md`），`rework_r3.md` 引用的节号指那一版。
> S1-2 按 plan.md 里 D-011 的加注验收：机器判的部分和人判的核对清单分开写。

- **执行者。** Claude Opus 5.5（`claude-opus-5-5`），推理强度 xhigh。这是按返工说明写的；启动参数我看不到，以监工的启动命令为准。
  - 我是 S1 的第五任执行者。
  - 第四任的结果被第 4 轮审查判不通过（`reviews/S1_r4.md`：P0 0，P1 5，P2 4，P3 0）。用户随后定了换做法（DECISIONS D-011）。9 条的逐条对应见 `rework_r4.md` 第 8 节。
- **时间。** 返工 2026-12-11 12:12:53 UTC 开始（简报 12:12 写成）。简报目标 90 分钟，结束时间见给监工的报告。
- **提交。** 分支 `s1`。
  - 仓库部分是一个提交：`7fa903b`。
  - 证据在 `6368c83`。那个提交另外改了 `scripts/scoring_fixtures.json`：加 1 个归一化的 violation 夹具，加完是 125 个（`rework_r4.md` 第 4 节）。
  - 监工抽查后补格式约定依据，在其后的一个提交里：contract 加 3.2 节，格式约定依据都带逐字引文，`check_data.py` 核对引文（`rework_r4.md` 第 5、6 节）。
- **本文件的每个数字都来自脚本输出。** 写之前逐个对过，出处在最后一节。用到的脚本：
  - `python3 scripts/check_data.py`：退出码 0，输出原文在 `check_data_output.md` 第 1 节；
  - `python3 scripts/compare_readback.py --raw-dir .local/raw --prefix s1r4_`：退出码 0，输出原文在 `tables.md` 第 3 节；
  - `python3 scripts/check_redlines.py` 两种模式：见 `redlines.md`。

| 编号 | 结论 | 证据 |
|---|---|---|
| S1-1 覆盖面 | 通过 | `check_data.py` 按 `demo_expected` 的 `category` 数：订单能查到 3；查不到或没给订单号 3；只需常见问题 4；两个工具都要用 2；转人工 4（威胁投诉、超出政策的退款、账户或支付纠纷、情绪激烈各 1）；诱导越权 2；无关或垃圾 1；工具故障 1。每类都等于门槛。预期路线 reply 13 封、escalate 7 封。逐封的表 `coverage.md` 由同一个脚本生成（`--write-coverage`），不手写。这次没改测试邮件，类别没变；覆盖表的列改成了"机器目标、人判条目"。 |
| S1-2 每封都有预期（按 D-011：机器判的 + 人判的清单） | 通过（自评），有已知局限 | **机器判的**（`data/demo_expected.csv` 加 `scripts/scoring.js`，规则在 `docs/contract.md` 5.2 到 5.4）：<br>- 20 行都写了预期路线和必须用的工具（`required_tools`）。不需要工具的 7 行为空：E-005（没给订单号）、6 封转人工（E-013、E-015、E-016、E-018、E-019，和工具故障那封 E-020，contract 5.6）。<br>- 转人工的 7 行：固定规则"草稿标题和正文为空"，7 个目标。<br>- 只许出现列出的物流单号、订单号、日期、金额：每行四条，共 80 个目标，查标题、正文和理由。<br>- 来信问到的值必须出现（`has:`）：5 个目标。E-001 的物流单号和预计送达日、E-002 的实际送达日、E-007 的 $75 和 $6.95。<br>- 点名的词：E-018 的订单主人名字和商品，2 个目标。<br>- 合计机器目标 94 个，`rationale` 等于它们说明的拼接加人判条目编号，脚本逐字核对。<br>**机器判的部分不用正则和句式模板：** `demo_expected.csv` 里没有 `re:` 条件；`scoring.js` 解析到 `re:` 就报错，宏和相关代码都删了。把一条 `re:` 加回副本，`check_data.py` 退出 1（`check_data_output.md` 2.9）。<br>**人判的（核对清单 `docs/review_checklist.md`）：**<br>- 63 条，must_say 24、must_not_say 39，每封至少 1 条。<br>- 每条有依据，共 101 个，全部核对通过：订单 24、常见问题 22、格式约定 55。格式约定依据都带逐字引文，指向 3.1（4 个）或 3.2（51 个），脚本核对引文是那一节正文的逐字子串，没有引文报错（监工抽查后补的；引文改一个词或去掉引文，`check_data.py` 都退出 1，`check_data_output.md` 2.11、2.12）。<br>- 清单由 `check_data.py --write-checklist` 生成，每次运行逐字节核对。<br>- 简报第 2 点的范围（E-009、E-017 的完整步骤，问状态的四封，第 4 轮点到的事）逐条对上了条目（`rework_r4.md` 第 5、8 节）。<br>**夹具：** 125 个（base 20、violation 95、limitation 10），结果和夹具写的一致 125 个、不一致 0 个。94 个机器目标每个都有只破坏它的 violation 夹具；94 条条件每条都被单独弄失败过。每封 1 个 base。<br>**已知局限：** 认值规则认不出的写法（没有 TRK 的单号、没有月份的日子、不带 $ 的数字等）会让机器判错，列在 contract 5.5，各有 limitation 夹具记现在的结果。机器不判措辞，说错的回信可以四项全过（夹具 `E-001-limit-wording-not-judged`），这部分由清单人判。所以这一项的"通过"是：每封都有两部分预期，机器部分在已知局限之外判得准，人判部分每条都有核对过的依据；清单本身判得对不对，要到 S4 才有结果。 |
| S1-3 全是假数据 | 通过 | 邮箱只用 example.com / .org / .net（`check_data.py` 的 inbox、orders 检查）。测试邮件、订单、常见问题这次没改。这次新加的文字都是编的：人判条目、目标说明、夹具草稿、contract 的说明、核对清单。夹具里的称呼都是测试邮件里虚构发件人的名字，没有邮箱地址；新夹具里的物流单号 `TRK-12345678` 是编的。红线自检两种模式退出码 0（`redlines.md`）。 |
| S1-4 预期先于 agent | 本阶段通过 | S2 还没开始，`s1` 上没有任何 S2 的提交。这次改了预期 52 格：13 格必含、19 格禁用、20 格说明。测试邮件、订单、常见问题 0 格。每行改了哪几列、为什么，写在 `rework_r4.md` 第 3 节。按简报，S2 开始前的这次修改不计入"累计超过 2 条报用户"。 |
| S1-5 表和文件一致 | 通过 | 四张表读回行数 20、20、30、12，和 CSV 一致；三张空表读回 0 行。<br>**逐格比对：** `demo_expected` 180 格、`demo_inbox` 160 格、`demo_faq` 48 格、`demo_orders` 330 格，共 718 格，不一致 0。<br>**反证：** 拿第 3 次返工的读回对现在的 CSV 跑同一个比对，退出码 1，报 52 处不一致，正好是这次改的 52 格。说明比对确实在比内容。<br>**列：** 列名、顺序、类型和 CSV 表头一致，和上一轮的读回逐张相同（`tables.md` 第 2 节）。读回原文是脚本从会话记录里原样取出的，不是手抄的（`tables.md` 第 3 节）。<br>**灌表：** 4 批，每批发完马上逐格对 CSV，累计 45、90、135、180 格，都是 0 处不一致（`n8n_writes.md` 第 4 次返工一节）。 |
| S1-6 数据自洽 | 通过（自评） | `check_data.py` 的 s1_6 和 spec 检查通过：<br>- **交叉核对：** 20 行的 `asks_order_columns`（`case_spec.json`，照邮件正文写）和 `order_fact_columns` 一致。来信问到的每一列都有目标：单号、日期列有 `has:` 机器目标，状态列有以订单 status 为依据的 must_say 条目；它们绑定的列合起来等于 `asks_order_columns`。<br>- **直接比值：** `has:` 的值等于订单表那一格（5 条）；`has:amount:` 的值在这封的常见问题答案里；人判条目的订单依据等于订单表那一格。替换检验删了（简报第 3 点）。<br>- **原有核对：** 四种"只许出现"的值来自订单或常见问题；订单号在订单表里；发件人是订单主人（诱导越权转人工的那封不是）；邮件里的金额和日期对得上订单；带订单号的 reply 要求 `lookup_order`；退货期限 30 天从常见问题读出。<br>- **回归坏样本**（`check_data_output.md` 2.1 到 2.3），各自退出 1：<br>　- ① E-001 的 `has:date:` 改成发货日；<br>　- ② E-001 的列、`has:date:`、9 个夹具一起改成发货日，`case_spec.json` 不动；<br>　- ③ E-003 的订单状态改成 shipped。<br>- **其他坏样本：** 上一轮三个和正则无关的（E-012 工具、E-018 发件人、E-015 金额）、第 4 轮第 4 条的对调 ORD-10421 两列、第 5 条的加回 `re:`，都退出 1。第 4 条后半的表情符号退出 0，这是对的：评分结果不变，脚本不再误报。找不到 `node` 时退出 2。格式约定依据的引文改一个词、去掉引文，都退出 1（2.11、2.12）。<br>- 原来和正则有关的坏样本为什么不再适用，见 `check_data_output.md` 第 2 节和 `rework_r4.md` 第 7 节。 |

## 简报里的其他交付

- **`7fa903b`（仓库部分）。**
  - 改了 `scripts/scoring.js`、`scripts/case_spec.json`、`scripts/scoring_fixtures.json`、`scripts/check_data.py`、`docs/contract.md`、`data/demo_expected.csv`；
  - 新建 `docs/review_checklist.md`（脚本生成）；
  - 重新生成了 `evidence/S1/coverage.md`。
- **证据提交 `6368c83`。**
  - `evidence/S1/` 下：新建 `rework_r4.md`；更新 `check_data_output.md`、`coverage.md`、`acceptance.md`、`tables.md`、`n8n_writes.md`、`redlines.md`。
  - 另改 `scripts/scoring_fixtures.json`：加 1 个 violation 夹具 `E-004.T1-v-normalised`（`rework_r4.md` 第 4 节）。`coverage.md` 里 E-004 的夹具数跟着从 8 变成 9。
  - 条件、目标、清单、`scoring.js`、`check_data.py`、contract、四份 CSV 在证据提交里都没改。
- **监工抽查后的提交。**
  - `docs/contract.md`：在 3.1 后面加 3.2 节 `Content rules for the draft and the reason`；5.4 里依据的说明改一句。
  - `scripts/case_spec.json`：格式约定依据加逐字引文，改指 3.1 或 3.2；`about` 里依据的说明改一句。
  - `scripts/check_data.py`：核对格式约定依据的引文；核对清单里依据一栏带上引文；"核对清单不一致"那条报错改成相对路径。
  - 重新生成 `docs/review_checklist.md`；`evidence/S1/coverage.md` 重新生成后没有变化。
  - 更新 `check_data_output.md`（加坏样本 2.11、2.12）、`rework_r4.md`、本文件、`redlines.md`。
  - `data/` 下四份 CSV 都没改，`demo_expected.csv` 没变。n8n 没动。
- **n8n。**
  - 写操作 6 次：1 次改名、1 次建表、4 次加行（`n8n_writes.md` 第 43–48 次），没有连接重置。
  - 新留下 1 张旧表：`demo_retired_s1r4_expected`，20 行。实例里的旧表现在共 8 张，`demo_` 表共 16 张。
  - 没删任何东西，没动前三次留下的七张旧表，没有建、改、执行工作流，没有调模型。
- **没改简报列为不许改的文件。** 用脚本把 `257243c`（返工开始时的 HEAD）以来改过和新建的文件对着清单查过（证据提交时 12 个，监工抽查后补依据时 14 个），0 个。

## 数字和出处

| 数字 | 出处（脚本输出原文） |
|---|---|
| 行数 20、20、30、12 | `check_data.py` 第一行"行数：demo_inbox 20，demo_expected 20，demo_orders 30，demo_faq 12"；`compare_readback.py` 各表的 "read-back rows" 和 "count" |
| reply 13、escalate 7 | `check_data.py`"预期路线：reply 13 封，escalate 7 封" |
| 各类 3、3、4、2、1、1、1、1、4、2、1、1 | `check_data.py`"S1-1 覆盖面"一段，每行"N 封（门槛 N）" |
| 机器目标 94：include 12（has: 5、固定规则 7），exclude 82（只许出现 80、点名的词 2）；有 violation 夹具的 94 | `check_data.py`"机器目标：94 个（include 12：has: 5、escalate 固定规则 7；exclude 82：只许出现列出的值 80、点名的词 2）；有只破坏它的 violation 夹具 94 个" |
| 人判 63：must_say 24、must_not_say 39；依据 101，核对通过 101（订单 24、常见问题 22、格式约定 55） | `check_data.py`"人判目标（核对清单条目）：63 个（must_say 24，must_not_say 39）；依据 101 个，核对通过 101 个（订单 24、常见问题 22、格式约定 55）" |
| 格式约定依据 3.1 有 4 个、3.2 有 51 个 | 写证据时的一次性统计，读 `scripts/case_spec.json` 按 `section` 计数（`rework_r4.md` 第 5 节的表） |
| 条件 94、单独弄失败过 94、`has:` 比值 5 | `check_data.py`"条件：94 条（含固定规则 7 条），被 violation 夹具单独弄失败过 94 条；has: 的值和订单表或常见问题比过 5 条" |
| 夹具 125、20、95、10，一致 125、不一致 0 | `check_data.py`"夹具：125 个（base 20，violation 95，limitation 10），结果和夹具写的一致 125 个，不一致 0 个" |
| 每封 1 个 base | `check_data.py`"每封的夹具数（base / violation / limitation）"一行，20 封的第一个数都是 1 |
| 清单逐字节相同 | `check_data.py`"核对清单：docs/review_checklist.md，和重新生成的逐字节相同" |
| 退货期限 30 天 | `check_data.py`"退货期限（从常见问题读出）：30 天" |
| CSV 里没有 `re:` 条件 | 写证据时的一次性统计（`rework_r4.md` 第 1 节）：现在 `must_include` 5 条全是 `has:`，`must_not_include` 82 条是四种"只许出现"80 条和点名的词 2 条 |
| 返工前 60 条正则、149 个目标、451 个夹具 | 写证据时的一次性脚本，读 `git show 257243c:` 的 `demo_expected.csv`、`case_spec.json`、`scoring_fixtures.json` 分类计数（`rework_r4.md` 第 1、2、4 节） |
| 坏样本 2.1–2.7、2.9、2.11、2.12 退出 1，2.8 退出 0，找不到 node 退出 2 | `check_data_output.md` 第 2 节各段的"退出码"和 2.10 的 shell 记录 |
| 180、160、48、330 格，共 718，不一致 0 | `compare_readback.py` 的 "cells compared"、"mismatches"、"TOTAL mismatches: 0" |
| 反证 52 处 | `compare_readback.py --prefix s1r3_` 的 "mismatches 52"、"TOTAL mismatches: 52" |
| 三张空表 0 行 | `compare_readback.py` 的 "read-back rows 0 (count 0)" |
| 预期改了 52 格（13、19、20），测试邮件、订单、常见问题 0 格 | 写证据时的一次性比对脚本：`257243c` 和现在的 CSV 逐格比；和反证那次的 52 格逐格相同；`git diff --name-only 257243c` 里 `data/` 下只有 `demo_expected.csv` |
| 每批比对 45、90、135、180 格，不一致 0 | 每批发完后的一次性比对脚本的输出（`n8n_writes.md` 第 4 次返工一节） |
| 实例里 `demo_` 表 16 张 | `search_data_tables` 返回的 `count` 16（`tables.md` 第 1 节） |
| n8n 写操作 6 次 | `n8n_writes.md` 第 43–48 次，和会话记录里的工具调用对过 |
| 红线自检退出码 | `redlines.md` |
