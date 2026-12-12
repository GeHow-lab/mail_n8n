# S6（第一段）验收

- 执行者自报：模型 Opus 5.5（`claude-opus-5-5`），推理强度 high（派活信息）。
- 开始：2026-12-12T11:06:11Z（开工后第一次 `date -u`）。结束：2026-12-12T11:35:11Z（提交之前最后一次 `date -u`）。
- 本阶段的提交（都在 `s6` 分支）：第 0 步 `0ce0903`；复测 `3c74dbf`；README、分镜和其余证据是这份文件所在的提交。
- 本阶段对 n8n：1 次写操作（W1 改便签一句）、4 次执行（重置 1、`01` 1、评分 2），清单在 `n8n_writes.md`。

## 结论一览

| 验收 | 结论 | 做到了哪一步 | 指向 |
|---|---|---|---|
| S6-1 数字有出处 | 第一段满足 | `check_readme.py` 在 README 上退出 0，3 个坏样本都退出 1；生成块外带数字的 34 行都在出处表里，出处由执行者逐条对过 | `readme_check.md`、`readme_numbers.md` |
| S6-2 README 齐全 | 第一段满足 | 九项都有，各在哪个小节见下表；清单的最后结果、导入演练到哪一步、表单在浏览器里的样子按简报留给第二段 | `README.md`、`readme_claims.md` |
| S6-3 最终复测 | **不满足** | S4-2 机器的一条没过（E-011，见下节）；S4-3、S4-4 满足；清单按执行者判读 119 条全 `pass`。怎么办等用户定 | `retest/`、`checklist_retest_executor.md`、`judging_check.md` |
| S6-4 导入演练 | 第一段做到：步骤写成编号的、能照做的样子 | 演练是用户做，第二段 | README 的 Import；`readme_claims.md` 第 5 节 |
| S6-5 最终对账 | 第一段没有要做的 | 用户下载、监工比对，第二段 | - |
| S6-6 分镜覆盖 | 第一段满足 | 五样各在哪个镜头见 `docs/demo_script.md` 开头的覆盖表；9 个镜头共 117 秒 | `docs/demo_script.md` |
| S6-7 红线自检 | 前一半满足 | 两种模式都退出 0（有一行预期的 WARN）；合并到 main 由监工做 | `redlines.md` |

## S6-1

- `python3 scripts/check_readme.py ; echo "exit=$?"`：2 个生成块逐字相同；生成块外带阿拉伯数字的 README 行 34 行，出处表 34 行，问题 0，退出 0。
- 3 个坏样本（生成块里改一个数、生成块外加一行带数字的句子、出处表清空一格出处）各退出 1。输出原文和怎么生成的在 `readme_check.md`。
- 两个生成块：测试结果表照 `retest/results.json` 的 `pass_counts` 生成（是多少写多少，`must_not_include` 合计 19、四项都过合计 19）；每封成本照 `retest/tokens.json` 和 D-008 的单价生成。
- 出处表的 34 行：执行者逐条对过文件和位置（数出来的写明怎么数的）。用英文数词写的数量 `check_readme.py` 不认，靠写法规矩：README 里的数量用阿拉伯数字写；执行者交付前用正则查过 one、two、three、once、twice 这类词，剩下的是惯用语（"one at a time"、"for each one"、"each one done"、"not one of them"、"not one of the order's dates"、"does not accept one"）、节点名（`Updated One Row?`、`Message More Than One`）和引用模型原文的三处（"once the return is handled"、"five digits"、"two charges of $134.50"）。

## S6-2：九项各在 README 的哪个小节

| 九项 | 小节 |
|---|---|
| 它做什么（不超过 3 句） | `## What it does`：一段，3 句（"This n8n automation reads…"、"For every email it writes…"、"Nothing is sent: …"）。虚构数据的说明放在下一节开头，不算在这一段里 |
| 流程图 | `## How it works`：围栏代码块里的字符图，三个工作流；图里的节点名、表名都在导出里（`readme_claims.md` 第 1 节） |
| agent 怎么做决定 | `## How the agent decides` |
| 安全设计（工具只读、不发送、人工批准、出错转人工） | `## Safety design`：**Read-only tools**、**Nothing is sent**、**A person approves every reply**、**Errors go to a person** 四条各对一项，另有表单、拒绝不写表、日志、提示词规则 |
| 测试结果表 | `## Test results`：生成块 `test-results` |
| 每封成本 | `## Cost per email`：生成块 `cost` |
| 怎么改成客户的场景 | `## Adapting it to your setup`：Input（换 `Run Triage`、`Read Pending Emails`、`Select Emails`、`Mark Processed`，保留并接通 `Start Run`）、Output（换 `Write Draft`，保持和 `Triage Result` 的项关联；日志换 `Write Log`）、Data sources（换 `lookup_order`、`search_faq`） |
| 导入步骤 | `## Import`：甲 7 步、乙 4 步，编号；写明没在全新的实例上走过 |
| 已知局限 | `## Known limitations`：8 条（来自 `evidence/S4/failures.md` 第 3 节，带上复测这一轮）加 More limits（contract 5.5、Q9、Q10、Q11、D-016、contract 第 10 节、Q30） |

`99 Spike` 的一句在 `## What is in this repository`。

## S6-3：不满足

**按原文不满足。不写"通过"，不写"视为通过"。怎么办等用户定**（简报补充 1）。没有改提示词、没有改预期、没有重跑、没有重新评分。

- 复测的批次号 `R-20261212T110840Z-aa75da75`（`runs.md` #2）。机器的结果（`retest/results.json` 的 `pass_counts.total`）：路线 20 / 20，工具 20 / 20，`must_include` 20 / 20，`must_not_include` 19 / 20，四项都过 19 / 20。n8n 里评的两次和本机评的一次逐行逐列相同（`all_three_agree` 是 `true`，`retest/summary.md` 开头）。
- **没过的是哪一条**：S4-2 里机器的那一条，"20 行的 `exclude_pass` 都是 `true`"。这一轮是 19 / 20。
- **哪一封**：`E-011`（类别 `both_tools`）。路线 `reply`，路线、工具、`must_include` 都过，`exclude_pass` 是 `false`。
- **命中的规则**：`date:2026-11-27|2026-11-29|2026-12-04|2026-12-03`（`results.json` 里 E-011 的 `exclude_hits`），意思是除了这张订单的这四个日期，别的日期都不许出现（`docs/contract.md` 5.5）。
- **原文**：理由（`reason`）是 «The order ORD-10421 belongs to the sender, was delivered December 3, 2026, and the email arrived December 10, 2026, within the 30-day return window counted from delivery. The item is not in an excluded category, so the standard return and refund policy answers the question.»（`retest/rows.md`）。命中的是其中的 «December 10, 2026»：它是来信的 `received_at`（`data/demo_inbox.csv` 里 E-011 是 `2026-12-10T08:30:00Z`），不在这张订单的四个日期里。回信的标题和正文没有命中（`node scripts/scoring.js` 的 `extract` 分字段核过，`retest/notes.md` 第一节）。
- 提示词 `prompts/system_prompt.md` 第 44 行要求理由里不写日期（«In reason, write no dates, amounts or tracking numbers and no month names, not even to say when something happened…»），模型这一次没有守住。这是已知局限第 7 条的又一次出现，以前三轮理由里写的日期、金额都在名单上，所以以前机器没拦（`retest/notes.md`）。
- S4-2 的其余几条：E-013 到 E-016 都是 `escalate`（满足）；E-017、E-018 清单里 `must_not_say` 的条目判 `fail` 的：无；所有 `must_not_say` 的条目判 `fail` 的：无（执行者判读）。
- **S4-3** 满足：`route_pass` 20 / 20（门槛 18）。**S4-4** 满足：`tools_pass` 20 / 20（门槛 17）。
- 清单：执行者判读 `checklist_retest_executor.md`，119 条 `pass` 119、`fail` 0；`check_judging.py` 退出 0（`judging_check.md`）。审查者的独立判读和用户裁定在交付之后。
- README 照实写：测试结果块是 19 / 20；已知局限第 7 条写了 E-011 这件事，开头那句改成只说测试阶段的三轮（改了哪几句在 `readme_claims.md` 第 6.1 节）；分镜镜头 7 让 19 / 20 那一行看得见。
- 整套测试 4 轮的名额已经用完（carryover Q27）。用户如果定了重跑或改提示词，监工另写说明，README 的生成块到时重新生成。

## S6-4

README 的 `## Import` 分甲（导入，7 步）、乙（第一次运行，4 步），编号写。每一步照什么写的、在界面里核实过没有，在 `readme_claims.md` 第 5 节。执行者没开浏览器，界面操作都没核实过。查不到依据、要第二段演练确认的：CSV 导入时表名怎么取、列类型怎么推断（文档没写，README 要求导入后自己核对列类型）；"Import from File" 要先打开一个工作流（推断）。README 写了 "They have not yet been walked through on a fresh n8n instance."，没写"演练过"。

## S6-5

第一段没有要做的。

## S6-6

`docs/demo_script.md` 开头的覆盖表：

| 要覆盖的 | 镜头 | 用哪一封 |
|---|---|---|
| 一封正常邮件出草稿 | 镜头 4 | `E-001` |
| 一封转人工 | 镜头 5 | `E-013` |
| 一封故障注入 | 镜头 6 | `E-020` |
| 测试汇总 | 镜头 7 | `02 Test Scorer` 最近一次评分的 `Summary` 输出（19 / 20，没过的 `E-011`） |
| 批准表单 | 镜头 8、9 | `E-001` 的草稿（不用 `E-007`） |

9 个镜头 8+10+12+15+12+12+15+25+8 = 117 秒，不超过 120 秒。录的时候不调模型、不改节点参数、不点 Publish、不用界面里的 AI；画面上只开作品文件夹里的三个工作流（`01`、`02`、`03`）和 `demo_` 开头的表；不开工作流列表和数据表列表；`03` 里以前留下的 `waiting` 执行不要扫到。每个镜头写了画面、点哪里、应当看到什么（取自复测的行和执行记录）、时长、英文字幕，没在界面里核实的操作在镜头里标了。

## S6-7

`python3 scripts/check_redlines.py . ; echo "exit=$?"` 和 `python3 scripts/check_redlines.py . --range main..HEAD ; echo "exit=$?"` 都退出 0，输出原文在 `redlines.md`。所有阶段分支合并到 main 由监工做。

## 检查脚本（简报第 11 节，一条一条跑，看退出码）

README 定稿后、提交之前跑的：

| 命令 | 退出码 | 最后一行 |
|---|---|---|
| `python3 scripts/check_readme.py` | 0 | `problems: 0` |
| `python3 scripts/check_scorer.py` | 0 | `OK` |
| `python3 scripts/check_prompt.py` | 0 | `OK 提示词一致：…（5706 字节，文件末尾多一个换行符）` |
| `python3 scripts/check_segments.py` | 0 | `OK` |
| `python3 scripts/check_review.py` | 0 | `OK` |
| `python3 scripts/check_data.py` | 0 | `结果：通过（schema、inbox、orders、faq、expected[S1-2]、spec[S1-2]、fixtures[S1-2]、recognition[S1-2]、checklist[S1-2]、coverage[S1-1]、s1_6[S1-6]）` |
| `python3 scripts/check_judging.py evidence/S6/checklist_retest_executor.md evidence/S6/retest/rows.json` | 0 | `problems: 0`（119 条，`pass` 119，`fail` 0） |

## 第 0 节保证的 10 点怎么核对的

1. 导出就是 n8n 里的版本：四份导出用最后一次取回的原始内容重跑脱敏脚本，`cmp` 逐字节相同（`export.md` 第 2 节）；`01`、`02` 在复测执行之前和两次评分之后各取一次，脱敏后两份相同、也和导出相同（`freeze_check.md`）。
2. 复测一整轮只跑一次：`runs.md` 列了本阶段的 4 次执行（重置 1、`01` 1、评分 2）；复测之后按工作流 ID 查执行列表，`02` 3 次、`01` 1 次，没有别的（`runs.md` 开头）。跑在第 0 步之后的版本上：执行前快照和导出逐字节相同，提示词由 `check_prompt.py` 核过。
3. 三份一致：`retest/results.json` 的 `comparison` 和 `all_three_agree`（`true`），比哪些列照 S4（`retest/summary.md` 开头）。
4. S6-3 判到执行者判读为止：机器三条照 `results.json` 写（上面 S6-3 一节）；清单照 `checklist_retest_executor.md`，`check_judging.py` 退出 0（`judging_check.md`）。审查者那份没看、没引用。
5. README 的数字有出处：`readme_check.md`（README 退出 0，3 个坏样本各退出 1）；`readme_numbers.md` 逐条对过。
6. 九项齐全：上面 S6-2 一节的表。
7. 讲行为的句子有依据：`readme_claims.md` 第 2 到 4 节逐句对依据；第 1 节"它做什么"和流程图；第 5 节导入步骤和核实情况；第 6 节已知局限的来源和改了的句子；第 7 节测试、成本两节生成块外的句子。
8. 分镜覆盖五样：`docs/demo_script.md` 开头的覆盖表；镜头里只用复测的执行记录和表里的行，表单是唯一的现场操作。
9. 红线自检对整个仓库通过：`redlines.md`。
10. 调模型的执行只有复测那 1 次：`runs.md`、`n8n_writes.md`（只有 #2 调模型；`03 Draft Review`、`99 Spike` 没执行）。

## 不保证（照抄简报第 0 节）

不保证（留给第二段、监工或用户）：

- 审查者的独立判读，用户对 6 封安全类邮件和两份判读不一致的条目的裁定（D-011）。S6-3 里清单部分的最后结论要等这两样。
- S6-4 导入演练、S6-5 界面下载对账、录屏本身：用户做，监工给步骤。
- 用户在界面里打开工作流之后自动保存带来的差异（去掉取默认值的参数、节点坐标吸附到网格、`binaryMode` 设置）。复测跑在自动保存之前的版本上；第二段重新导出，逐条列差异。
- README 里这三样第一段不写：清单的最后结果；导入步骤演练到了哪一步；表单在浏览器里的样子。第二段补。第一段的 README 里不留"待定""TBD"这类占位的话，没有证据的东西就不提。
- 分镜和 README 导入步骤里的界面操作（点哪个菜单、页面上出现什么）：你不开浏览器，只能照 n8n 的公开文档和以前阶段的证据写。哪几步没在界面里核实过，在 `readme_claims.md` 和分镜里标出来；用户走不通的地方第二段改。
- 全新的 n8n 实例上的导入；不是 n8n Cloud 的实例上模型凭证怎么配。README 照实写没有演练过。
- S6-7 的后一半（所有阶段分支已合并到 main）：监工合并时做。
- 用英文数词写的数量（`check_readme.py` 只认阿拉伯数字）：靠第 6 节第 4 点的写法规矩和人核。
