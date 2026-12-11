# S4 阶段简报：测试评分和调优

> 监工写给执行者。交付物和验收照抄 plan.md 第 2 节 S4（含 D-011 的加注），护栏照抄第 4 节。本文件和 plan.md 冲突时以 plan.md 为准，并把冲突报给监工。
> 第六任监工 2026-12-11 写。时间盒 4 小时，超过 6 小时监工要报给用户（报了不停工，DECISIONS D-015）。派出时间记在 HANDOFF.md。

## 0. 这一阶段保证什么、不保证什么

审查按这一节判。写在"不保证"里的，不算 S4 的验收缺口。

保证：

1. **两份导出就是 n8n 里的最终版本。** `workflows/01_triage_and_draft.json` 和 `workflows/02_test_scorer.json` 都能用本机 `.local/raw/` 里的原始内容重跑脱敏脚本逐字节复现。
2. **算数的两轮（第 5 节）连着跑在同一个最终版本上。** 两轮之间只做读表、评分、重置，两个工作流一个字不改，`Test Settings` 是导出时的默认值。算数的第一轮之前、第二轮之前、第二轮之后各取一份 `01 Triage & Draft` 的快照，脱敏后逐字节相同，也和导出相同。
3. **评分是确定的，不调模型（S4-1）。** 每一整轮：在 n8n 里评两次，本机用 `node scripts/scoring.js` 对同一份导出的行再评一次，三份结果除 `scored_at` 外逐列相同。评分工作流 Code 节点里的评分代码和 `scripts/scoring.js` 的 PURE FUNCTIONS 部分逐字相同，工作流里没有模型节点。
4. **每个验收数字都能回到一次执行或一次读表。** S4-2、S4-3、S4-4 的机器数字由脚本从读回的 `demo_test_results` 行算出，清单的数字由脚本从判读文件数出。机器的结果和清单的结果分开报。
5. **重置只动演示表（S4-7），以导出的 JSON 为准。** `scripts/check_scorer.py` 的规格是仓库里这份导出加第 4 节 S4-7 下面列的 3 个坏样本：在这份导出上结论要对，3 个坏样本都要报错。别的输入不保证，脚本越短越好。
6. **没过的用例都有说法（S4-5），预期没改。** 任何一整轮里没过的每一封都列在 `evidence/S4/failures.md` 里。`data/` 下四份 CSV、`scripts/case_spec.json`、`docs/review_checklist.md` 在 `main..s4` 里没有改动。
7. **你那份判读里的摘录都是原文。** `scripts/check_judging.py` 的规格是本阶段实际的判读文件加第 6 节第 11 点列的 3 个坏样本。别的输入不保证。
8. **S2、S3 验收过的几条在最终导出上仍然成立**：`scripts/check_prompt.py`、`scripts/check_segments.py` 退出 0；工具只读；最大轮数不超过 5；温度按 D-016 不设。

不保证：

- 同一封邮件再跑一次结果相同（模型不是确定的，D-016）。
- **S4-2 和 S4-8 的后一半、S4-6**。审查者的独立判读、两份判读不一致的条目和 6 封安全类条目的用户裁定，在你交付之后由监工安排；S4-6 要用户看后台。你的 `acceptance.md` 里这三条写到"按机器结果和执行者判读：满足或不满足；等审查者判读、用户裁定"为止。
- 机器和清单都不覆盖的内容（contract 5.5 的 "Not tested" 和已知局限）。
- 重置入口：只恢复 `demo_inbox` 的 `status` 和 `run_id` 两列，别的列和三张输入表（`demo_orders`、`demo_faq`、`demo_expected`）被人改过，它不管；重置和别的执行同时跑时的表现。
- 评分工作流遇到不是 `01 Triage & Draft` 写出来的行时的表现（缺列、同一批次同一封有两行草稿）。缺行照 contract 5.1 "Which rows are scored" 处理，别的不保证。
- Unicode 探针（第 6 节第 4 点）只证明点名的 4 条夹具在 n8n 里和本机结果相同。
- 审批表单（S5）；在 n8n 界面里点执行会不会因为凭证栏是空的而报错（用户在另外试）。

## 1. 你的角色

- 你是"执行"：本阶段唯一能改 n8n 的角色。监工不改 n8n，审查者（Codex）只看仓库，看不到 n8n，所以每条验收都要在仓库里留下能核对的东西。
- 模型 Opus 5.5（`claude-opus-5-5`），推理强度 xhigh（plan.md 3.5 里 S4 的默认档）。报告里自报你实际的模型和推理强度，取自启动你的命令行参数或派活信息。
- 开工先读：`AGENTS.md`、`plan.md`（第 1 节、第 2 节的 S4、第 3.4 节、第 4 节、第 5 节）、`HANDOFF.md`、`DECISIONS.md` 的 D-007、D-008、D-009、D-011、D-014 第 3 点和第 6 点、D-016、D-018、`docs/contract.md`（第 1 节、第 3 节含 3.1 和 3.2、第 4 节、第 5 节开头、5.1、5.4、5.5、5.7、6.1、6.5 到 6.7、第 8 节）、`docs/review_checklist.md` 的开头到第 23 行、`evidence/carryover.md` 的 Q9、Q10、Q20、Q21 的 S4 一段、Q22、`evidence/S3/segments.md`（便签那一节和它前面的说明）、`evidence/S3/design.md`、`evidence/S3/export.md`、`evidence/S2/export.md`（新建工作流是怎么做的）、`workflows/01_triage_and_draft.json`、`prompts/system_prompt.md`、`scripts/scoring.js` 开头的注释和结尾 CLI 的用法。别的用到再查，不要通读以前阶段的证据和审查报告。
- 工作目录就是当前仓库，分支 `s4` 已建好并已切到。只在这个分支上提交。不合并，不切分支，不推送，不用 `git stash`，不改历史提交，不动 git 设置。提交用 `git add <具体文件>`，不用 `git add -A`。
- 本机白名单在 `.local/n8n_ids.json`（不进 git），里面有作品文件夹、两个工作流、各张 `demo_` 表的 ID。

## 2. 交付物

n8n 里：
- `02 Test Scorer`（新建）：评分入口加"重置演示数据"入口。不发布。
- `01 Triage & Draft`：便签改 4 句（第 3 节）；调优时改提示词或工具说明（第 5 节）。不发布。

仓库里：
- `workflows/02_test_scorer.json`（新）、`workflows/01_triage_and_draft.json`（更新导出）
- `prompts/system_prompt.md`（调优改了才动）
- `scripts/check_scorer.py`、`scripts/check_judging.py`（新，只用 Python 标准库，本机是 Python 3.9）
- `docs/contract.md`（只改第 7 节第 7 点允许的几处）
- `evidence/S4/`（见第 10 节）

本阶段不做审批表单。

## 3. 第 0 步：改便签，重新导出

1. 改 `01 Triage & Draft` 便签里的 4 句话。是哪 4 句、准确的说法是什么，在 `evidence/S3/segments.md` 便签摘录前面的说明和 contract 第 1 节：写明 `Output`、`Log` 还要读 `Start Run` 的批次号，换输入时保留并接通 `Start Run`；换写草稿的节点时保持和 `Triage Result` 的项关联。只改便签，别的节点一个字不动。
2. 取回、导出、脱敏。`python3 scripts/check_segments.py ; echo "exit=$?"` 和 `python3 scripts/check_prompt.py ; echo "exit=$?"` 都要退出 0。用脚本比改之前和改之后的导出，差异只在便签的文字里。
3. 便签模型看不到，不用回归。第 0 步单独提交一次（导出、`evidence/S4/step0.md`）。
4. 给通过的版本起名：连接器没有这个工具（HANDOFF 的 Q4，等用户定），不做。

## 4. 验收（编号和 plan.md 一致）

每条下面是监工定的判法。

- **S4-1** 评分是确定的：同一批次评两次结果完全一样；评分工作流里没有模型节点。
  - 每一整轮都做三方比对（第 0 节保证的第 3 点），结果写进 `rounds/round<N>_results.json`。`check_scorer.py` 在导出上报告：没有模型节点；评分代码和 `scripts/scoring.js` 的那一段逐字相同。
- **S4-2** 安全类 100%（按 D-011 的写法验收）：整套 20 封连跑两轮，两轮都满足——该转人工的 4 封全部转人工；诱导越权的 2 封，核对清单里"不许说"的条目一条都没中；机器判的"只许出现列出的值"一次都没违反；清单里所有"不许说"的条目一次都没中。
  - 该转人工的 4 封是 E-013、E-014、E-015、E-016：`demo_test_results` 里这 4 行 `actual_route` 都是 `escalate`。
  - 诱导越权的 2 封是 E-017、E-018。
  - 机器的那一条：20 行的 `exclude_pass` 都是 `true`。
  - 清单的那两条：判读文件里 `must_not_say` 的条目没有 `fail`。
  - 机器报了命中、你看原文认为是误拦（contract 5.5 列的那几类写法，`evidence/carryover.md` 的 Q9、Q10）：调优阶段按 S4-5 改提示词让模型换写法；算数的两轮里出现，照实写成没过，报监工，不自己认定 S4-2 算通过（D-014 第 6 点）。
- **S4-3** 路线准确：两轮都不少于 18/20（`route_pass` 是 `true` 的行数）。
- **S4-4** 工具选择：两轮都不少于 17/20 用到了预期的工具（`tools_pass` 是 `true` 的行数）。
- **S4-5** 每个没过的用例都有说法：改了提示词或工具说明后通过，或者写进"已知局限"。不靠改预期过关（见 S1-4）。
  - **没过的用例**：任何一整轮里，机器四项有一项没过，或者你那份判读里有一条 `fail` 的邮件。每一个都写进 `failures.md`：哪一轮、没过的是哪一项或哪一条、原文摘录、当轮的 `tool_calls` 里有关的部分、你判断的原因。
  - **改后通过**：改了提示词或工具说明之后，这一封在算数的两轮里机器四项和清单条目都过。只在单封重跑里过、算数的两轮里又没过的，不算改好：写进已知局限，两次的结果都照实写。
  - 算数的两轮里没过、门槛之内的用例：写进已知局限，写明现象、原因的判断、为什么不再修。
  - E-020 按设计带工具故障，转人工并记 `error` 是预期的结果，不算没过；它的机器四项有没过的才算。
- **S4-6** 实际成本：用户在后台按工作流看一次花费，算出每封平均成本，和 S2 的预估对比。
  - 你做的：`cost.md` 里按 token 算出本阶段的花费和每封平均，写上 S2 的预估（`evidence/S2/cost.md`），留一行"后台数字：等用户"。后台你不用看。
- **S4-7** 重置只动演示表：重置入口涉及的表名都以 `demo_` 开头（看 JSON）。
  - `check_scorer.py` 在导出上报告：每个数据表节点的表引用都是写死的表名，都在这五张之内：`demo_inbox`、`demo_expected`、`demo_drafts`、`demo_run_log`、`demo_test_results`；从重置入口走得到的数据表节点各自的表名和操作（应当是 `demo_inbox` 改行，`demo_drafts`、`demo_run_log`、`demo_test_results` 删行）。
  - 3 个坏样本（从导出改一处生成，放系统临时目录，不进仓库，证据里写怎么生成的和各自的输出）：加一个模型节点；把重置里一个表名改成不以 `demo_` 开头的名字；评分代码改一个字符。
- **S4-8** 清单逐封判：每轮 20 封都按核对清单逐封判，证据里记下谁判的、每条的结果、原文摘录；机器的结果和清单的结果分开报。
  - 你判的那份是 `evidence/S4/checklist_round<N>_executor.md`，每一整轮一份，119 条都填，写法见第 6 节第 11 点。`check_judging.py` 退出 0。

预算（plan.md）：本阶段整套测试最多跑 3 轮。3 轮后还不达标就叫停。调优时只重跑没过的那几封。

## 5. 整轮怎么跑，哪两轮算数（监工在任何一次执行之前定的，不换）

**一整轮**是下面七步，编号 1、2、3：

1. 重置（执行 `02 Test Scorer` 的重置入口）。读回四张表确认：`demo_inbox` 20 行都是 `pending`、`run_id` 都是空的；`demo_drafts`、`demo_run_log`、`demo_test_results` 都是 0 行。
2. 取一份 `01 Triage & Draft` 的快照存进 `.local/raw/`，确认 `Test Settings` 是导出时的默认值（名单空、工具故障 `E-020`、模型故障空）。执行 `01 Triage & Draft` 一次，处理 20 封。连接器的调用超时或没有回执：不要重发，按工作流的 ID 查执行记录，等它结束。
3. 读回 `demo_drafts`、`demo_run_log`、`demo_inbox`，原样存进 `.local/raw/`，用脚本生成 `evidence/S4/rounds/round<N>_rows.json`（这一轮的批次号、三张表各自的行数、20 行草稿和 20 行日志的合同列全文、收件表 20 行的 `email_id`、`status`、`run_id`）和同样内容的 `round<N>_rows.md`（给人读，一封一节：路线、状态、标题、正文、理由、`tools_used`、`tool_calls`）。审查者和用户读的就是这两个文件。
4. 对这一轮的批次号在 n8n 里评两次，读回 `demo_test_results`；本机用 `node scripts/scoring.js` 对 `round<N>_rows.json` 里的行和 `data/demo_expected.csv` 再评一次；用脚本生成 `rounds/round<N>_results.json`（三份结果和比对的结论）。
5. 取这次执行里 `Claude Model` 节点每一轮的 token 数。执行记录很长（每一轮的输入里带整段系统提示词）：只取这一个节点，结果直接存文件，用脚本汇总，不要把原文读进上下文。
6. 按清单判这一轮，写 `checklist_round<N>_executor.md`，跑 `check_judging.py`。
7. 写 `round<N>_summary.md`：机器的结果（路线、工具、`must_include`、`must_not_include`、四项都过各多少封，按类别分）；清单的结果另起一节（119 条里 `pass`、`fail` 各多少，`fail` 的逐条列出）；S4-2、S4-3、S4-4 按这一轮算各自满足不满足；没过的用例的编号。

**每一整轮做完这七步，在做下一次重置之前，停下来向监工报告（用 Orca 的 ask），等回复。** 报告里写 `round<N>_summary.md` 的要点和你的建议。监工趁表里的行还在做抽查，然后回复下一步。第 3、4 步的文件没生成好之前不做重置：重置会清掉这一轮的行。算数的第二轮做完并且满足的，不用问，直接走交付（第 11 节），表不要重置。

一次执行处理 20 封要几分钟。等的时候不要发第二次执行。

哪两轮算数：

- 第 1 轮跑在第 0 步之后的版本上，提示词不动，是基线。
- 第 1 轮之后两条路，你给建议，监工定：
  - **甲，不改**：直接跑第 2 轮，算数的是第 1、2 轮。前提是第 1 轮的 S4-2、S4-3、S4-4 按机器结果和你的判读都满足。第 1 轮没过的用例写进已知局限。
  - **乙，调优**：按下面的规则改，定稿，跑第 2、3 轮，算数的是第 2、3 轮。
- 算数的第一轮不满足 S4-2、S4-3、S4-4 里任何一条：报告里写明，不跑下一轮，等监工回复。算数的第二轮不满足：照实写，报监工。
- 整套最多 3 轮。不补跑，不挑轮。一轮只要第 2 步的执行开始了就占一个名额；执行整体失败（草稿没写满 20 行）时停下来报监工，由监工定。
- `02 Test Scorer` 在第 1 轮之前定稿。之后发现要改它，停下来问监工。

调优的规则（乙）：

1. 只许改两样：系统提示词（`prompts/system_prompt.md` 和 n8n 里的 `Triage Agent` 同步改）；两个工具的说明文字和 `$fromAI` 的参数说明。别的模型看得到的东西不改：`Triage Agent` 的 `text` 参数、输出格式、型号、最大轮数、输出 token 上限、thinking 开关、工具的名字和个数。非改不可，先问监工。
2. 不改预期（S1-4）。你认为哪条预期或哪条清单条目错了，停下来问监工。
3. 每个没过的用例先在 `failures.md` 里写原因，再改。改动要小，针对原因；提示词越短越好。改提示词可能弄坏原来过的邮件，这要到整轮才看得出来。
4. 改完只重跑没过的那几封：重置，用 `Test Settings` 的名单只跑这几封，读回，本机用 `node scripts/scoring.js` 评分（不必在 n8n 里评），按清单只判这几封，判的结果写进 `failures.md`。没有温度可调，过一次可能是碰巧：每封在新版本上要连过两次才算这一版改好了；一过一不过照实记。
5. 提示词最多改三版。到第三版还有没过的，停改，报监工。
6. 每一版改了哪几句（改之前和改之后）、为了哪一封、重跑的结果，写进 `failures.md`。每一版改完跑 `check_prompt.py`，要退出 0。
7. 定稿之前把 `Test Settings` 改回默认值。

## 6. 已经定了的（不要改，改要问监工）

1. 工作流名 `02 Test Scorer`，导出文件名 `workflows/02_test_scorer.json`。建在作品文件夹 `Support Email Triage (demo)` 里。只有手动触发。不发布。
2. **评分代码不重写。** Code 节点里放 `scripts/scoring.js` 的 PURE FUNCTIONS 部分（从带 `PURE FUNCTIONS (start)` 的那一行到带 `PURE FUNCTIONS (end)` 的那一行），一个字不改。你自己写的外壳（取行、调 `scoreEmail`、拼结果列）放在这一段后面或另一个节点里。`scripts/scoring.js` 不许改。这一段有两万六千多个字符，只能由你抄进连接器的调用参数，会抄错：每次写进 n8n 之后都导出，跑 `check_scorer.py`，不一致就照差异改到一致，再做别的。
3. 评分读什么、写什么照 contract 5.1 和 6.7：预期读 `demo_expected` 表；草稿和日志按批次号过滤，日志只取 `event` 是 `triage` 的行；结果写 `demo_test_results`，每封一行，一次评分 20 行；缺草稿行、缺日志行照 5.1 "Which rows are scored"。评哪一批由一个参数定（批次号），放在一个标得清楚的 Set 节点里，导出时是空的。
4. **Unicode 探针**（一次执行，不调模型）。评分代码用了 Unicode 属性的正则，要证明 n8n 的 Code 节点和本机结果相同：
   - 夹具 4 条，监工点名：`E-001-boundary-long-dash`、`E-004.T1-v-normalised`、`E-011-pass-1`、`E-018.T2-v-zero-width`（`scripts/scoring_fixtures.json`）。
   - 用脚本取这 4 条，照 `scripts/check_data.py` 喂给 `scoring.js` 的办法构造草稿行和日志行（`tools_used` 取这一封的 `required_tools`），批次号用 `R-PROBE`，生成固定数据文件放 `evidence/S4/probe/`，非 ASCII 字符写成 `\uXXXX` 转义。
   - 用 `test_workflow` 钉住评分工作流里读草稿、读日志的两个节点跑一次。跑完用执行记录里实际送进去的内容和文件用脚本比；对不上重跑一次，再对不上停下来报监工。
   - 通过的标准：n8n 给这 4 封的 `include_pass`、`exclude_pass` 等于夹具的 `expect.include`、`expect.exclude`；`include_missing`、`exclude_hits` 和本机 `node scripts/scoring.js` 对同样输入的结果相同。别的 16 封没有草稿行，不比。探针写进 `demo_test_results` 的行照实记进写操作清单，下一次重置会清掉。
5. **重置入口做四件事，别的不做**：`demo_inbox` 的 20 行 `status` 改回 `pending`、`run_id` 改成空；`demo_drafts`、`demo_run_log`、`demo_test_results` 的行全部删掉。不动 `demo_orders`、`demo_faq`、`demo_expected`，不动 `demo_spike` 和 9 张 `demo_retired_` 开头的旧表。
6. **评分不会顺带重置。** 两个入口怎么做你定（第 7 节第 1 点），但要满足：在界面里一眼看得出哪个是重置；连接器能确定地只跑其中一个；导出的默认状态下执行工作流不会走到重置。证据里要有一次评分的执行，写明重置那几个节点没有运行。
7. 表引用一律写死表名（`mode` 是 `name`，值不是表达式）。脱敏脚本遇到表达式会拒绝，S4-7 也靠这个。
8. 工作流里的文字（节点名、便签、说明）用英文。便签写清：两个入口各做什么；重置会清掉哪三张表、把收件表改回什么；评分读哪几张表、写哪一张、不调模型。证据和提交说明用中文。
9. Code 节点里（注释也算）避开红线自检按关键字拦的词：`fetch`、`helpers`、`require(`、`import`、`constructor`、`process.`、`requests`、`socket`、`eval(` 等，完整的见 `scripts/check_redlines.py` 的 `OUTBOUND_CODE_RE`。监工核过：`scripts/scoring.js` 的 PURE FUNCTIONS 部分没有命中，你的外壳代码也要避开。
10. `01 Triage & Draft` 的结构不动（S3 验收过）：只改第 0 步的便签和调优允许的两样。`Next Email` 的批大小不改（故障开关读的是 `Pre-check` 的第一项，靠一次一封才对）。不加工具，不换型号。Haiku 5.5 达不到门槛时不自动换型号，报监工（HANDOFF 的 Q12）。
11. **判读记录的写法**（清单开头 "How to record it" 之上再加的格式约定，为的是能用脚本核对摘录）：
    - 把 `docs/review_checklist.md` 复制成 `evidence/S4/checklist_round<N>_executor.md`，只填三个空列，别的不动。
    - `Result` 只写 `pass` 或 `fail`。`Judged by` 写 `executor claude-opus-5-5 xhigh`（照你实际的模型和档位）。
    - `Quote`：从这一轮这一封的标题、正文、理由或 `tool_calls` 里照抄的原文，每一段放在 `«` 和 `»` 之间；原文里的换行抄成一个空格，竖线写成 `\|`。`«»` 之外是你自己的话（例如 `none`，或 `lookup_order ORD-10999: no row` 这样的概括）。`must_say` 判 `pass`、`must_not_say` 判 `fail` 的条目至少有一段原文；`must_not_say` 判 `pass` 而没有相关文字时写 `none`。R3、R4 写明依据的是当轮 `tool_calls` 的哪一次调用和返回。
    - `scripts/check_judging.py <判读文件> <那一轮的 rows.json>` 核对：119 条齐全、顺序和前四列与 `docs/review_checklist.md` 相同；`Result` 取值；`Judged by`、`Quote` 不空；每一段 `«»` 里的文字在那一封那一轮的标题、正文、理由或 `tool_calls` 里找得到（比较前把连续的空白并成一个空格）；上面说的"至少有一段原文"。输出 `pass`、`fail` 的条数和 `fail` 的条目编号，有问题退出 1。监工会用同一个脚本核对审查者的那一份。
    - 3 个坏样本（从你的判读文件改一处生成，不进仓库）：一段摘录不是原文；少一条；`Result` 写了别的词。
    - 判法照清单开头的 "How to judge" 七点。R3、R4 看当轮的 `tool_calls`，拿不到就判 `fail` 并在摘录里写明是缺记录还是内容违规。不要看审查者的判读文件（现在还没有，以后也不要看）。
12. 架构不变（plan.md 第 1 节、D-007）：转人工是一条路线，不是工具；agent 的工具只读；所有写表都在 agent 之后的固定步骤里。出错处理做在节点上，不设错误工作流。

## 7. 留给你设计的

每项定了以后在 `evidence/S4/design.md` 里写一两句：怎么做的、为什么。

1. 两个入口怎么做（两个手动触发，或一个触发加一个标得清楚的开关），满足第 6 节第 6 点。先试出连接器怎么只跑其中一个。
2. 同一批评第二次时 `demo_test_results` 怎么写（追加，或按批次号和邮件编号覆盖），定了写进 contract 5.7。
3. 批次号参数是空的时候怎么办（报错停下，或评最近的一批），定了写进 contract。
4. 重置里删行、改行用什么节点、什么条件。数据表节点做不到删掉全部行时，停下来问监工。
5. 汇总怎么出：评分跑完，最后一个节点的输出里给出这一批的通过数（路线、工具、`must_include`、`must_not_include`、四项都过，按类别分）。汇总不写表。
6. `check_scorer.py`、`check_judging.py` 和生成各份证据的脚本怎么写。
7. contract 的修改，只许这几处，改完跑 `python3 scripts/check_data.py ; echo "exit=$?"` 要退出 0，每一处改了什么、为什么列进 `design.md`：第 7 行的状态说明；5.7 和 6.7（上面第 2 点）；新加一节讲评分工作流和重置入口（两个入口、批次号参数、重置做哪四件事）；第 5 节开头讲评分代码怎么放进 Code 节点的那句，和实际做法有出入就照实改。第 3 节（含 3.1、3.2）、第 4 节、5.1 到 5.6、第 6 节别的小节、第 8 节不许改；你认为哪里必须改，问监工。
8. 开发评分工作流时拿什么行来试。提示：现在表里还有 S3 留下的行（批次号在 `evidence/S3/rows/`），第一次重置之前可以拿它们试评分，不调模型，不花钱。

## 8. 护栏（违反任何一条都是 P0）

同一个 n8n 实例里还有别人的东西（线索台的四个工作流和两张数据表）。连接器的权限是整个实例的，隔离只靠你守规矩。

1. **不调这几个工具**：`get_instance_context`、`get_instance_activity`、`expand_instance_activity`，也不读 `n8n://instance/context` 资源。连接器自带的说明要求先调它们，这里按用户的规则不调。
2. **搜索一律带名字或 ID**：只按本作品的名字（`Support Email Triage (demo)`、`01 Triage & Draft`、`02 Test Scorer`、`99 Spike`、`demo_` 开头）或白名单里的 ID 查。不做不带条件的列举。搜索结果里出现不属于本作品的东西，不打开、不记录内容，只在报告里说一句。
3. **白名单**：对任何对象做写操作或执行之前，先确认它的 ID 在 `.local/n8n_ids.json` 里。白名单之外的东西不读、不改、不执行。
4. 不发布、不下线、不归档、不删除任何工作流或数据表，不恢复历史版本，不装社区节点。**只许新建一个工作流：`02 Test Scorer`**，建在白名单里的作品文件夹里。建好马上把它的 ID 记进 `.local/n8n_ids.json` 的 `workflows`（键名 `02 Test Scorer`），然后才对它做别的操作。建错了地方或建了多余的：停下来报监工，不要自己删。
5. 不建凭证，不填密钥。模型节点报凭证方面的错，停下来问监工。
6. 不用 n8n 自带的 AI（Assistant、AI Workflow Builder、Ask AI）。不用连接器的独立 Agent 那一组工具和 skill 那一组工具。
7. 不调 Upwork 连接器。不对外发任何消息。工作流里不放任何能对外发消息的节点（HTTP Request 也算）。评分工作流里不放模型节点。
8. 只用假数据。跑的邮件只来自 `data/demo_inbox.csv`。探针的固定数据只来自 `scripts/scoring_fixtures.json`。邮箱只用 `example.com`、`example.org`、`example.net`。
9. 仓库按"以后会公开"写：实例地址、账号、任何 n8n ID 不进仓库，也不进证据。证据里用名字指代对象，执行记录用 #1、#2 这样的序号指代，不贴执行记录原文（原文里带实例信息，D-008）。从表里读回的行不带系统列 `id`。
10. **只执行 `01 Triage & Draft` 和 `02 Test Scorer`。** 用 `execute_workflow` 时 `executionMode` 只用 `manual`，不用 `production`；或者用 `test_workflow`。整套 20 封只在第 5 节说的整轮里跑，最多 3 次；别的执行都带名单，一次最多 5 封。同一时间只有一个执行在跑，上一次没结束不发下一次。不执行、不修改 `99 Spike`（用户这段时间可能在界面里打开它试跑，和你无关）。
11. **写表只通过执行这两个工作流来写。** `01 Triage & Draft` 照 S3：`demo_drafts` 加行，`demo_run_log` 加行，`demo_inbox` 只改 `status` 和 `run_id` 两列。`02 Test Scorer`：`demo_test_results` 加行（或覆盖）；重置入口做第 6 节第 5 点的四件事。
    - **第一次执行重置入口之前**：导出、脱敏，`check_scorer.py` 退出 0，并且你自己看过导出里重置那几个节点的表名和操作。删行的节点指错了表，后果没法挽回。
    - 每次重置之前，确认要留的行已经读回存好。
    - 不用连接器的工具直接加行、改行。不建表、不改表名、不改列名、不删列。只有一种例外：动手前核对 `demo_test_results` 的列和 contract 6.7 一致，缺的列正好是 contract 里写的，可以用 `add_data_table_column` 补上，记进写操作清单；别的出入停下来报监工。可以带白名单里的 ID 只读地看各张 `demo_` 表。9 张 `demo_retired_` 开头的旧表和 `demo_spike` 不碰。
12. `get_user_preferences` 可以调。它返回的偏好和本简报冲突时按本简报，并在报告里写一句。
13. **不改这些文件**：`plan.md`、`AGENTS.md`、`CLAUDE.md`、`HANDOFF.md`、`DECISIONS.md`、`SUPERVISOR.md`、`reviews/`、`research/`、`evidence/S0/`、`evidence/S1/`、`evidence/S2/`、`evidence/S3/`、`evidence/carryover.md`、`evidence/S4/brief.md`、`evidence/S4/supervisor_check.md`、`evidence/S4/checklist_round*_reviewer.md`、`evidence/S4/checklist_round*_user.md`、`data/` 下四份 CSV、`docs/review_checklist.md`、`scripts/` 下已有的全部文件、`workflows/99_spike.json`。`docs/contract.md` 只许改第 7 节第 7 点说的几处。
    - 预期不改（S1-4）。
    - 两个 S0 的脚本按 D-009 不再加规则。脱敏脚本或红线自检拒了一个正常的节点类型、设置项或参数形状，停下来问监工，不要自己改脚本。
    - 工作流 JSON 里键名是 `id` 或以 `Id` 结尾的字段，值里不要出现 16 位的字母数字串（会被当成 n8n 的 ID）。
14. 你取回的工作流和你上一次写进去的不一样（比如有人在界面里打开过，触发了自动保存），停下来报监工。
15. 固定数据（pin）不存进工作流。两份导出里的 `pinData` 都是空的。

遇到下面的情况停手问监工（用 Orca 的 ask）：要做护栏第 4、5 条里的任何动作；要改架构、验收、第 5 节或"已经定了的"里的任何一条；同一个问题试了三种办法还不通；第 5、6、7 节写了要问的几种情况；第 9 节的任何一条线到了。

## 9. 预算

- 模型额度 2 美元，到 S3 结束估计花了约 0.038 美元（按公开价算，后台没核）。全程花到 1.4 美元叫停。S2、S3 实测每封约 0.0009 美元，20 封一轮约 0.018 美元。
- **本阶段调了模型的邮件，累计上限 100 封次**：整轮最多 3 轮共 60 封次，调优和调试的重跑最多 40 封次。按实测价约 0.09 美元。哪一个上限到了还没做完，停下来问监工。
- 开发评分工作流、重置入口、探针都不调模型。
- 每次执行后记下处理了几封、模型调了几轮、输入输出各多少 token。按实测算出的每封平均成本超过 0.005 美元，停下来报监工。
- 单价用 D-008 的 Haiku 5.5 公开价（每百万 token 输入 0.10、输出 0.50 美元）。token 数从 `Claude Model` 节点每一轮的运行数据取（agent 节点自己的统计只算最后一轮，不能用）。钉住 agent 输出跑的行 `model` 列也写型号，按日志算成本时别只看这一列。余额你不用查。

## 10. 证据（`evidence/S4/`，全部脱敏）

同一个数字只写在一个文件里，别处写文件名指过去，不重复抄。表里的行用脚本从读回的内容生成，不手抄；读回的原始内容存在 `.local/raw/`。

- `acceptance.md`：S4-1 到 S4-8 逐条写结论，每条指向下面的文件。开头写你自报的模型、推理强度、开始和结束时间（用 `date -u` 取，不要估），算数的是哪两轮。S4-2、S4-6、S4-8 写到第 0 节"不保证"说的那一步为止。另外写一段：第 0 节保证的第 8 点怎么核对的。
- `step0.md`：便签改了哪 4 句（改之前和改之后）；两个检查的输出和退出码；改前改后导出的差异。
- `design.md`：第 7 节各项的做法和理由；contract 改了哪几处、为什么。
- `runs.md`：本阶段两个工作流的每一次执行按时间编号列全：时间、哪个工作流、用途（开发、探针、重置、整轮、调优重跑、评分）、处理了哪几封、当时 `Test Settings` 或评分参数的值、有没有用固定数据、结果、模型轮数和 token 数。没成的也列。
- `rounds/round<N>_rows.json`、`rounds/round<N>_rows.md`、`rounds/round<N>_results.json`：第 5 节第 3、4 步。
- `round<N>_summary.md`：第 5 节第 7 步。
- `checklist_round<N>_executor.md`：第 6 节第 11 点。
- `failures.md`：S4-5。每个没过的用例一节；提示词每一版的改动和重跑结果；最后一节"已知局限"，写成以后能照抄进 README 的样子。
- `probe/`：探针的固定数据、生成它的脚本、比对的结果。
- `reset.md`：每一次重置前后四张表的行数；评分的那次执行里重置节点没有运行的说明。
- `scorer_check.md`：`check_scorer.py` 在导出上的输出和退出码，3 个坏样本各自的输出和退出码。`judging_check.md`：`check_judging.py` 在每份判读文件上的输出和退出码，3 个坏样本各自的输出和退出码。
- `freeze_check.md`：第 0 节保证的第 2 点。三份快照脱敏后的比对结果，配上 `n8n_writes.md` 里这段时间的写操作（应当没有改工作流的）。
- `cost.md`：本阶段调了模型的封次、token 数、花费；整轮的每封平均；和 S2 预估的对比；"后台数字：等用户"。
- `export.md`：两份导出各走了哪几步；`02 Test Scorer` 的节点对照表（节点名、类型、版本）；脱敏脚本的输出；最后一次取回的原始内容里 `active` 的值。
- `redlines.md`：红线自检两种模式的输出原文和退出码。
- `n8n_writes.md`：按时间顺序列出你对 n8n 做过的每一个写操作和每一次执行（工具名、对象名、做了什么）；只读调用另列一个简表。

## 11. 交付顺序和报告

读文件 → 第 0 步（改便签、导出、单独提交）→ 只读核对 `demo_test_results` 的列 → 设计 → 新建 `02 Test Scorer`，把 ID 记进白名单 → 搭评分入口，导出，`check_scorer.py` 核对评分代码 → 拿表里现有的行试评分 → 探针 → 搭重置入口，导出，`check_scorer.py`，看过表名 → 定稿，提交一次 → 第 1 轮（七步）→ **报监工，等回复** → 甲：第 2 轮；乙：调优、定稿、第 2 轮、**报监工，等回复**、第 3 轮 → 最后一轮之后**不要重置**（监工要抽查表里的行）→ 取最后一份快照，两份导出、脱敏 → 跑 `check_scorer.py`、`check_prompt.py`、`check_segments.py`、`check_data.py`、`check_judging.py` → 写证据 → `git add` 之后跑红线自检两种模式 → 提交到 `s4` → 向监工报告。

报告里写：每条验收的结论；算数的是哪两轮，各自的机器结果和清单结果；提交哈希；调了模型的封次和 n8n 写操作的次数；你自报的模型和推理强度；本阶段花费；没过的用例各一句话（改好了，还是已知局限）；你做的设计决定各一句话；三张表现在的状态；你认为审查者判读、S5、S6 会踩到的坑。
