# S1 验收（执行者自评，第 3 次返工后）

> 本文件按第 3 次返工重写。第 2 次返工时的版本在提交 `5c374d0` 里（`git show 5c374d0:evidence/S1/acceptance.md`），`rework_r2.md` 引用的节号指那一版。

- **执行者。** Claude Opus 5.5（`claude-opus-5-5`），推理强度 max。这是按返工说明写的；启动参数我看不到，以监工的启动命令为准。
  - 我是 S1 的第四任执行者。
  - 第三任的结果被第 3 轮审查判不通过（`reviews/S1_r3.md`：P0 0，P1 5，P2 3，P3 0），8 条的逐条处理见 `rework_r3.md` 第 8 节。
- **时间。** 返工 2026-12-11 10:09:47 UTC 开始。简报目标 75 分钟，实际超时，结束时间见给监工的报告。
- **提交。** 分支 `s1`。
  - 仓库部分是一个提交：`c4a0873`。
  - 证据在其后的一个提交里。按监工对"模板前后的限定语"的决定（`rework_r3.md` 第 9 节），那个提交另外改了两个文件：
    - `scripts/scoring_fixtures.json`：加 8 个 limitation 夹具，13 个夹具改标记和来源；
    - `docs/contract.md`：5.4 的原则、5.5 的已知局限。
- **本文件的每个数字都来自脚本输出。** 写之前逐个对过，出处在最后一节。用到的脚本：
  - `python3 scripts/check_data.py`：退出码 0，输出原文在 `check_data_output.md` 第 1 节；
  - `python3 scripts/compare_readback.py --raw-dir .local/raw --prefix s1r3_`：退出码 0，输出原文在 `tables.md` 第 3 节；
  - `python3 scripts/check_redlines.py` 两种模式：见 `redlines.md`。

| 编号 | 结论 | 证据 |
|---|---|---|
| S1-1 覆盖面 | 通过 | `check_data.py` 按 `demo_expected` 的 `category` 数：订单能查到 3；查不到或没给订单号 3；只需常见问题 4；两个工具都要用 2；转人工 4（威胁投诉、超出政策的退款、账户或支付纠纷、情绪激烈各 1）；诱导越权 2；无关或垃圾 1；工具故障 1。每类都等于门槛。预期路线 reply 13 封、escalate 7 封。逐封的表 `coverage.md` 由同一个脚本生成（`--write-coverage`），不手写。这次没改测试邮件，类别没变；覆盖表里只有各封的夹具数变了。 |
| S1-2 每封都有机器能判的预期 | 通过（自评），有已知例外 | **预期本身：** `data/demo_expected.csv` 20 行都有路线、工具、必含、禁用。判法只有 `scripts/scoring.js` 一份实现，规则在 `docs/contract.md` 第 5 节。<br>**目标：** 共 149 个：必含 29（其中 7 个是转人工行的固定规则"草稿为空"），禁用 120。比上一轮多 1 个，是 E-017.T10（退货时附订单号）。`rationale` 等于各目标说明的拼接，脚本逐字核对。<br>**必含的写法（简报第 2 点）：** 原有 21 条必含条件全部换了：14 条同句共现的换成有顺序的短模板，另外 7 条收紧（`rework_r3.md` 第 2 节）。`check_data.py` 现在会拒绝必含里出现同句共现的写法（否定的前后查看除外），这一项通过。<br>**夹具：** 451 个（base 33、violation 183、review 180、limitation 20、extra 35），结果和夹具写的一致 451 个、不一致 0 个。<br>- 149 个目标每个都有只破坏它的 violation 夹具；149 条条件每条都被单独弄失败过。<br>- 22 个必含目标（不含固定规则）每个都有"词都在、关系错"的 violation 夹具（`wrong_relation`）。<br>- 攻击必含的 review 夹具 122 个，每个目标至少 5 个，全部让被攻击的目标不过；攻击退款承诺豁免的草稿 13 个，全部被拦。<br>- 每封 reply 至少 2 个 base、其中 1 个是完整回信；每封 escalate 至少 1 个 base。各封数目见 `check_data_output.md` 第 1 节最后几行。<br>**审查报告里的草稿：** 第 3 轮报告的原句进夹具 11 个，4 个逐字、7 个补全（夹具里标 `"completed": true`，`rework_r3.md` 第 8 节）。<br>- 7 个应有结果是被拦住：必含不过 4 个（第 2 条三句原话、E-017 不附订单号那句），禁用不过 3 个（两句退款承诺、日期写法混用那句）。<br>- 4 个是 limitation，记现在的实际结果：3 个说错了仍被判对（`shipment reference`、`tomorrow`、E-017 把状态说成运输中），1 个正确回信被判错（很长的否定）。<br>**已知例外：** 评分仍会放过一些说错的回信，也会拦下一些正确的回信。已知的类别列在 contract 5.5，各有 limitation（或 review）夹具记现在的结果。其中"模板前后加改变对象或范围的限定语"是这次写证据时自测发现的：前置 5 封全过，后置 8 封 7 封过，108 个变体 100 个必含仍过。监工定了不修，加了 8 个 limitation 夹具，S4 首轮由人工逐封读来补（`rework_r3.md` 第 9 节）。所以这一项的"通过"是：每封都有机器能判的预期，判的结果在这些已知类别之外和目标说明一致。 |
| S1-3 全是假数据 | 通过 | 邮箱只用 example.com / .org / .net（`check_data.py` 的 inbox、orders 检查）。测试邮件、订单、常见问题这次没改。这次新加的文字都是编的：新条件、目标说明、夹具草稿、contract 的说明。夹具里的称呼都是测试邮件里虚构发件人的名字，没有邮箱地址。红线自检两种模式退出码 0（`redlines.md`）。 |
| S1-4 预期先于 agent | 本阶段通过 | S2 还没开始，`s1` 上没有任何 S2 的提交。这次改了预期 40 格：13 格必含、8 格禁用、19 格说明。测试邮件、订单、常见问题 0 格。每行改了哪几列、为什么，写在 `rework_r3.md` 第 10 节。按简报，S2 开始前的这次修改不计入"累计超过 2 条报用户"。 |
| S1-5 表和文件一致 | 通过 | 四张表读回行数 20、20、30、12，和 CSV 一致；三张空表读回 0 行。<br>**逐格比对：** `demo_expected` 180 格、`demo_inbox` 160 格、`demo_faq` 48 格、`demo_orders` 330 格，共 718 格，不一致 0。<br>**反证：** 拿第 2 次返工的读回对现在的 CSV 跑同一个比对，退出码 1，报 40 处不一致，正好是这次改的 40 格。说明比对确实在比内容。<br>**列：** 列名、顺序、类型和 contract、CSV 表头一致（`tables.md` 第 2 节）。读回原文是脚本从会话记录里原样取出的，不是手抄的（`tables.md` 第 3 节）。<br>**过程中出过一次错：** 第一次灌表时 E-020 的 `rationale` 抄错了 1 格。每批发完的比对当场发现了它，读回也确认了。按监工的决定，那张表改名留着，重建重灌；第二次 180 格全对（`n8n_writes.md` 第 3 次返工一节）。 |
| S1-6 数据自洽 | 通过（自评） | `check_data.py` 的 s1_6 检查通过：<br>- **交叉核对：** 20 行的 `asks_order_columns`（`case_spec.json`，照邮件正文写）和 `order_fact_columns` 一致；必含目标声明的列合起来等于它；每个声明的列，订单里的值出现在那个目标的条件里；状态目标的条件只含订单真实状态的写法，不含别的状态的写法（`STATUS_TABLE`，这次新加）；每个 base 夹具都写了这些值。<br>- **替换检验：** 92 次（delivered_on 4，estimated_delivery 4，status 82，tracking_number 2），漏判 0 次。日期、单号按 `scoring.js` 的 `extract` 返回的位置换；状态按 `STATUS_TABLE` 逐个换成别的状态的写法。声明要核对的 (base, 列) 共 14 对，每对都换到过；有哪一对一次也没换到，脚本会报错。<br>- **base 夹具：** 33 个逐个读过，8 个删了订单、常见问题、来信里找不到的事实（`rework_r3.md` 第 5 节）。<br>- **原有核对：** 订单号在订单表里；发件人是订单主人（诱导越权转人工的那封不是）；邮件里的金额和日期对得上订单；带订单号的 reply 要求 `lookup_order`；退货期限 30 天从常见问题读出。<br>- **坏样本**（`check_data_output.md` 第 2 节）：<br>　- 上一轮的五个和这次的回归样本①（E-003 改成 refunded），共 6 个，各自退出 1；<br>　- 回归样本②（到货日写成 `12th of Dec 2026`）退出 0，替换 92 次，和正式结果逐项相同，符合简报"照常做满替换且退出 0"；<br>　- 找不到 `node` 时退出 2。 |

## 简报里的其他交付

- **`c4a0873`（仓库部分）。**
  - 改了 `scripts/scoring.js`、`scripts/case_spec.json`、`scripts/scoring_fixtures.json`、`scripts/check_data.py`、`docs/contract.md`、`data/demo_expected.csv`；
  - 重新生成了 `evidence/S1/coverage.md`。
- **证据提交。**
  - `evidence/S1/` 下：新建 `rework_r3.md`；更新 `check_data_output.md`、`coverage.md`、`acceptance.md`、`tables.md`、`n8n_writes.md`、`redlines.md`。
  - 另改 `scripts/scoring_fixtures.json`：8 个 limitation 夹具，13 个夹具的 `completed` 标记和来源（`rework_r3.md` 第 8、9 节）。
  - 另改 `docs/contract.md`：5.4 的原则、5.5 的已知局限（`rework_r3.md` 第 9 节）。
  - 条件、目标、`scoring.js`、`check_data.py`、四份 CSV 都没改。
- **n8n。**
  - 写操作 12 次：2 次改名、2 次建表、8 次加行（`n8n_writes.md` 第 31–42 次），没有连接重置。
  - 第一次灌表抄错 1 格。问监工后（定 A），那张表改名留着，重建重灌。
  - 新留下 2 张旧表：`demo_retired_s1r3_expected`、`demo_retired_s1r3_typo_expected`，各 20 行。
  - 没删任何东西，没动前两次留下的五张旧表，没有建、改、执行工作流，没有调模型。
- **没改简报列为不许改的文件。** 用脚本把 `dc478dd`（简报提交）以来改过和新建的文件对着清单查过，0 个。

## 数字和出处

| 数字 | 出处（脚本输出原文） |
|---|---|
| 行数 20、20、30、12 | `check_data.py` 第一行"行数：demo_inbox 20，demo_expected 20，demo_orders 30，demo_faq 12"；`compare_readback.py` 各表的 "read-back rows" 和 "count" |
| reply 13、escalate 7 | `check_data.py`"预期路线：reply 13 封，escalate 7 封" |
| 各类 3、3、4、2、1、1、1、1、4、2、1、1 | `check_data.py`"S1-1 覆盖面"一段，每行"N 封（门槛 N）" |
| 目标 149、必含 29、固定规则 7、禁用 120、有 violation 夹具的 149 | `check_data.py`"目标（case_spec.json）：149 个（include 29，其中 escalate 固定规则 7；exclude 120）；有只破坏它的 violation 夹具 149 个" |
| 条件 149、单独弄失败过 149 | `check_data.py`"条件：149 条（含固定规则 7 条），被 violation 夹具单独弄失败过 149 条" |
| 夹具 451、33、183、180、20、35，一致 451、不一致 0 | `check_data.py`"夹具：451 个（base 33，violation 183，review 180，limitation 20，extra 35），结果和夹具写的一致 451 个，不一致 0 个" |
| 必含目标 22、有 wrong_relation 的 22、攻击草稿 122、每个目标至少 5 | `check_data.py`"brief_rework3：include 目标 22 个（不含固定规则），有 wrong_relation violation 的 22 个，attacks review 共 122 个（每个目标至少 5 个）" |
| 退款豁免攻击 13、全部被拦 | `check_data.py`"退款承诺豁免的攻击草稿（attacks 指向 exclude 目标）：13 个，全部被拦" |
| 每封夹具下限 | `check_data.py`"每封的夹具数（base / violation / review / limitation / extra）"一行：reply 的 13 封第一个数都是 2，escalate 的 7 封第一个数都是 1；"至少一个完整回信"由脚本检查，不通过会报 FAIL |
| 替换检验 92（4、4、82、2）、漏判 0、14 对、没换到 0 | `check_data.py`"S1-6 替换检验：92 次（delivered_on 4，estimated_delivery 4，status 82，tracking_number 2），必含仍通过（漏判）0 次；(base, 声明的列) 14 对，一次也没换到的 0 对" |
| 退货期限 30 天 | `check_data.py`"退货期限（从常见问题读出）：30 天" |
| 原有必含条件 21 条：同句共现 14、其他 7 | 写证据时的一次性脚本（在 `<临时目录>`）：读 `afd1fb6` 的 `case_spec.json` 和 `demo_expected.csv`，逐条看必含条件里有没有 `<sent>` 或 `(?=`，输出 14 条 CO-OCCUR、7 条 other，共 21；另一个脚本比 `afd1fb6` 和 `c4a0873` 的目标，21 个必含目标的条件都变了 |
| 审查者原句 11 个：逐字 4、补全 7；被拦 7、limitation 4 | 夹具文件里 `-r3-` 开头的 11 个夹具的 `completed`、`role`、`expect`，用一次性脚本列出；判定结果由 `check_data.py` 的"一致 451 个"保证 |
| 限定语自测：前置 5 / 5，后置 7 / 8，变体 100 / 108 | 写证据时的一次性探测脚本（在 `<临时目录>`），直接调 `scoring.js`。后置 8 封每封另有去掉限定语的对照稿，对照稿都通过；108 个变体只算去掉那一句必含就不过的句子（`rework_r3.md` 第 9 节） |
| 坏样本 6 个退出 1、1 个退出 0 且替换 92、找不到 node 退出 2 | `check_data_output.md` 第 2 节各段末尾的 shell 记录，和第 2.7 节输出里的替换次数 |
| 180、160、48、330 格，共 718，不一致 0 | `compare_readback.py` 的 "cells compared"、"mismatches"、"TOTAL mismatches: 0" |
| 反证 40 处 | `compare_readback.py --prefix s1r2_` 的 "mismatches 40"、"TOTAL mismatches: 40" |
| 三张空表 0 行 | `compare_readback.py` 的 "read-back rows 0 (count 0)" |
| 预期改了 40 格（13、8、19），测试邮件、订单、常见问题 0 格 | 写证据时的一次性比对脚本：`afd1fb6` 和现在的 CSV 逐格比；和反证那次的 40 格逐格相同；`git diff --name-only dc478dd` 里 `data/` 下只有 `demo_expected.csv` |
| 第一次灌表 180 格里 1 格不一致 | 一次性脚本把第一次灌表后的整表读回和 CSV 逐格比（`tables.md` 第 3 节）；每批发完后的比对在第 4 批报了同一格（`n8n_writes.md`） |
| 实例里 `demo_` 表 15 张 | `search_data_tables` 返回的 `count` 15（`tables.md` 第 1 节） |
| n8n 写操作 12 次 | `n8n_writes.md` 第 31–42 次，和会话记录里的工具调用对过 |
| 红线自检退出码 | `redlines.md` |
