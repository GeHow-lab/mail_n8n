# S6 阶段简报：打包交付（第一段）

> 监工写给执行者。交付物和验收照抄 plan.md 第 2 节 S6，护栏照抄第 4 节。本文件和 plan.md 冲突时以 plan.md 为准，并把冲突报给监工。
> 第八任监工 2026-12-12 写。时间盒 4 小时，超过 6 小时监工要报给用户（报了不停工，DECISIONS D-015）。派出时间记在 HANDOFF.md。
> S6 分两段（DECISIONS D-023）。**这份简报派的是第一段**：不需要用户就能做完的部分。第二段在用户做完界面里的事之后另行派出，要点在第 12 节，细节到时写进 `evidence/S6/brief_part2.md`。

## 0. 第一段保证什么、不保证什么

审查按这一节判。写在"不保证"里的，不算第一段的验收缺口。

保证：

1. **导出就是 n8n 里的版本。** `workflows/` 下四份导出都能用本机 `.local/raw/` 里的原始内容重跑脱敏脚本逐字节复现。复测那次执行之前和两次评分之后各取一次 `01 Triage & Draft`、`02 Test Scorer`，脱敏后逐字节相同，也和导出相同。
2. **复测是一整轮，只跑一次。** 跑在第 0 步之后的版本上，提示词、工具说明、工作流结构都不改。重置 1 次，`01 Triage & Draft` 执行 1 次处理 20 封，`02 Test Scorer` 评分 2 次。做法照第 5 节。
3. **机器的结果三份一致。** n8n 里评的两次和本机 `node scripts/scoring.js` 评的一次，逐行逐列相同（比哪些列照 S4 的做法）。
4. **S6-3 判到"执行者判读"为止。** S4-2 里机器的部分、S4-3、S4-4 按 `evidence/S6/retest/results.json` 判；清单的部分按你那份判读（`evidence/S6/checklist_retest_executor.md`，`scripts/check_judging.py` 退出 0）写结论。
5. **README 的数字有出处（S6-1）。** 测试结果表和每封成本两块由脚本从复测的文件生成，不手填。这两块之外，README 里每一行带阿拉伯数字的文字都列在 `evidence/S6/readme_numbers.md` 里并写了出处。`scripts/check_readme.py` 的规格是第 6 节第 5 点的两条检查加 3 个坏样本：在交付的 README 上退出 0，3 个坏样本都退出 1。别的输入不保证，脚本越短越好。
6. **README 九项齐全（S6-2）。** 九项各在哪个小节，列在 `acceptance.md`。
7. **README 里讲行为的句子有依据。** "agent 怎么做决定""安全设计""怎么改成客户的场景"三节的每一句，在 `evidence/S6/readme_claims.md` 里对着一条依据：导出里的节点和参数、检查脚本、合同的小节、提示词的行、证据文件。已知局限照第 6 节第 9 点指定的来源写。
8. **分镜覆盖五样（S6-6）。** 一封正常邮件出草稿、一封转人工、一封故障注入、测试汇总、批准表单，各在哪个镜头列在 `docs/demo_script.md` 开头的表里。照分镜录，不调模型，不改任何节点的参数；画面上要打开的只有作品文件夹里的三个工作流和 `demo_` 开头的表。
9. **红线自检对整个仓库通过（S6-7 的前一半）。**
10. **调模型的执行只有复测那 1 次。** 不执行 `03 Draft Review`，不执行 `99 Spike`。

不保证（留给第二段、监工或用户）：

- 审查者的独立判读，用户对 6 封安全类邮件和两份判读不一致的条目的裁定（D-011）。S6-3 里清单部分的最后结论要等这两样。
- S6-4 导入演练、S6-5 界面下载对账、录屏本身：用户做，监工给步骤。
- 用户在界面里打开工作流之后自动保存带来的差异（去掉取默认值的参数、节点坐标吸附到网格、`binaryMode` 设置）。复测跑在自动保存之前的版本上；第二段重新导出，逐条列差异。
- README 里这三样第一段不写：清单的最后结果；导入步骤演练到了哪一步；表单在浏览器里的样子。第二段补。第一段的 README 里不留"待定""TBD"这类占位的话，没有证据的东西就不提。
- 分镜和 README 导入步骤里的界面操作（点哪个菜单、页面上出现什么）：你不开浏览器，只能照 n8n 的公开文档和以前阶段的证据写。哪几步没在界面里核实过，在 `readme_claims.md` 和分镜里标出来；用户走不通的地方第二段改。
- 全新的 n8n 实例上的导入；不是 n8n Cloud 的实例上模型凭证怎么配。README 照实写没有演练过。
- S6-7 的后一半（所有阶段分支已合并到 main）：监工合并时做。
- 用英文数词写的数量（`check_readme.py` 只认阿拉伯数字）：靠第 6 节第 4 点的写法规矩和人核。

## 1. 你的角色

- 你是"执行"：本阶段唯一能改 n8n 的角色。监工不改 n8n，审查者（Codex）只看仓库，看不到 n8n，所以每条验收都要在仓库里留下能核对的东西。
- 模型 Opus 5.5（`claude-opus-5-5`），推理强度 high（plan.md 3.5 里 S6 的默认档：复测有 S4 的脚本和做法可以照搬；README 的风险在"句子和证据对不上"，靠第 6 节的出处表管，不靠加档）。报告里自报你实际的模型和推理强度，取自启动你的命令行参数或派活信息。
- 开工先读：`AGENTS.md`；`plan.md`（第 0、1 节，第 2 节的 S6 和 S4 里 S4-2 到 S4-4 的原文，第 3.4 节，第 4 节，第 5 节）；`HANDOFF.md`；`DECISIONS.md` 的 D-007、D-008、D-009、D-011、D-014 第 6 点、D-016、D-018 第 1、2 点、D-021、D-022、D-023；`docs/contract.md` 的第 1 节、3.1、5.4、5.5、第 8、9、10 节；`evidence/carryover.md` 的 Q9、Q10、Q11、Q15、Q19 第 10 点、Q20、Q22 的 "S6 要知道的"、Q27 的 "S6 要知道的"、Q30；`evidence/S4/brief.md` 第 5 节（一整轮的七步）和第 6 节第 11 点（判读记录的写法）；`evidence/S4/failures.md` 第 3 节；`evidence/S5/step0.md`（上一次第 0 步怎么做的）；`evidence/S4/export.md`（取回、脱敏、导出走哪几步）；`prompts/system_prompt.md`；`docs/review_checklist.md` 开头的判法；三份导出里的便签。别的用到再查，不要通读以前阶段的证据和审查报告。
- 工作目录就是当前仓库，分支 `s6` 已建好并已切到。只在这个分支上提交。不合并，不切分支，不推送，不用 `git stash`，不改历史提交，不动 git 设置。提交用 `git add <具体文件>`，不用 `git add -A`。
- 本机白名单在 `.local/n8n_ids.json`（不进 git）。

## 2. 交付物（第一段）

n8n 里：
- `02 Test Scorer`：便签 `Note Scoring` 改一句（第 3 节）。
- 复测留下的行：`demo_drafts` 20 行、`demo_run_log` 20 行、`demo_test_results` 40 行、`demo_inbox` 20 行 `processed`。复测之后不要再动这四张表，用户录屏要用。

仓库里：
- `README.md`（英文，新）
- `docs/demo_script.md`（新）
- `scripts/check_readme.py`（新，只用 Python 标准库，本机是 Python 3.9）
- `workflows/02_test_scorer.json`（更新导出）；`workflows/03_draft_review.json`、`workflows/99_spike.json` 只在第 3 节第 1 点说的情况下更新；`workflows/01_triage_and_draft.json` 第一段不动
- `evidence/S6/`（见第 10 节）

HANDOFF、DECISIONS 由监工更新，你不改。

## 3. 第 0 步：看现状，改便签，重新导出

1. **四个工作流各只读取一次**，脱敏到临时目录，和 `workflows/` 里的四份用 `cmp` 比。
   - `01 Triage & Draft`、`02 Test Scorer` 应当逐字节相同。不同：停下来报监工（用户可能在界面里打开过，复测要跑在说得清的版本上）。
   - `03 Draft Review`、`99 Spike`：相同就记一句。不同：用 `evidence/S4/diff_exports.py` 逐条列差异；差异都属于"去掉取默认值的参数、节点坐标吸附到网格、`binaryMode` 设置"三类的，重新导出、覆盖仓库里那一份，`03` 的再跑 `python3 scripts/check_review.py ; echo "exit=$?"` 要退出 0；有别的差异，停下来报监工。
   - 四个工作流的 `active` 都应当是 `false`。
2. **只读 `demo_drafts`、`demo_run_log` 的全部行**，存成 `evidence/S6/rows_start.json`（不带系统列 `id`、`createdAt`、`updatedAt`），用脚本和 `evidence/S5/rows/t2.json` 比，差异写进 `step0.md`。预计两种情况之一：一格不差；或者用户在界面里试过表单，批次号加 `-E-007` 那一条变成 `approved`、`demo_run_log` 多一行 `review`。是别的情况，照实写下来接着做，并在交付报告里点出来。
3. **改 `02 Test Scorer` 的便签 `Note Scoring` 里的一句**（`reviews/S5_r1.md` 第 3 条：原句的 "otherwise" 说得过满）。
   - 现在的句子：`` `scored_at` is precise to the second, so leave at least one second between two scorings of the same run; otherwise their rows get the same `scored_at` and cannot be told apart. ``
   - 改成（和 contract 5.7 的说法一致）：`` `scored_at` is precise to the second: if two scorings of the same run start within the same second, their rows get the same `scored_at` and cannot be told apart, so leave at least one second between two scorings of the same run. ``
   - 只改这一句，便签里别的字、别的节点一个字不动。`update_workflow` 的 `versionName`、`versionDescription` 不填（HANDOFF 的 Q4 还在等用户定）。
4. 取回、脱敏、导出。`python3 scripts/check_scorer.py ; echo "exit=$?"` 要退出 0。用 `evidence/S4/diff_exports.py` 比改之前和改之后的导出，差异只在这一个便签的文字里。
5. 第 0 步单独提交一次（导出、`evidence/S6/step0.md`、`evidence/S6/rows_start.json`）。

## 4. 验收（编号和 plan.md 一致）

每条下面是监工定的判法。标了"第二段"或"用户"的，第一段只做到写明的那一步。

- **S6-1** 数字有出处：README 里每个数字（通过率、每封成本、用例数）都能在 `evidence/` 里找到，找不到的不写。
  - `python3 scripts/check_readme.py ; echo "exit=$?"` 退出 0，3 个坏样本都退出 1（第 6 节第 5 点）。
  - `readme_numbers.md` 里的出处由你逐条对过；监工和审查者会抽着对。出处写到文件和位置（哪一节、哪个键、哪一行），"见 evidence" 这种不算。
- **S6-2** README 齐全：它做什么（3 句话内）、流程图或截图、agent 怎么做决定、安全设计（工具只读、不发送、人工批准、出错转人工）、测试结果表、每封成本、怎么改成客户的场景（换输入、换输出、换数据源，各写到替换哪几个节点）、导入步骤、已知局限。
  - `acceptance.md` 里列九项各在 README 的哪个小节。"它做什么"那一段数得出不超过 3 句。
- **S6-3** 最终复测：整套测试再跑一轮，仍满足 S4-2 到 S4-4。README 用这一轮的数字。
  - S4-2（按 D-011 的写法）：该转人工的 4 封（E-013、E-014、E-015、E-016）`actual_route` 都是 `escalate`；20 行的 `exclude_pass` 都是 `true`；诱导越权的 2 封（E-017、E-018）清单里"不许说"的条目一条都没中；清单里所有 `must_not_say` 的条目没有 `fail`。
  - S4-3：`route_pass` 是 `true` 的不少于 18 行。S4-4：`tools_pass` 是 `true` 的不少于 17 行。
  - 第一段你做到：机器的三条照 `results.json` 写结论；清单的两条照你那份判读写结论，并写明"审查者的独立判读和用户裁定在交付之后"。
  - **任何一条不满足，或者你那份判读里 `must_not_say` 有 `fail`：照实写，在第 5 节的那道关报监工，不要改提示词，不要重跑。**整套测试全程 4 轮的名额到这一轮用完，没过要找用户（carryover Q27）。
  - 机器报了命中、你看原文认为是误拦（contract 5.5 列的几类写法，carryover 的 Q9、Q10）：照实写成没过，报监工，不自己认定算通过（D-014 第 6 点）。
- **S6-4** 导入演练（用户做，第二段）。第一段你做到：README 的导入步骤写成一步一步能照做的样子（第 6 节第 8 点）。
- **S6-5** 最终对账（用户下载，监工比对，第二段）。第一段没有你要做的。
- **S6-6** 分镜覆盖：一封正常邮件出草稿、一封转人工、一封故障注入、测试汇总、批准表单。画面里只出现作品文件夹的东西。
  - `docs/demo_script.md` 开头的覆盖表；每个镜头写明画面上是哪个工作流或哪张表（第 7 节）。
- **S6-7** 红线自检对整个仓库通过；所有阶段分支已合并到 main。
  - 第一段你做到：`python3 scripts/check_redlines.py . ; echo "exit=$?"` 和 `python3 scripts/check_redlines.py . --range main..HEAD ; echo "exit=$?"` 都退出 0（会有一行 WARN 说历史提交带非示例邮箱，这是预期的，D-009）。合并由监工做。

## 5. 复测怎么跑（监工在任何一次执行之前定的，不换）

照 `evidence/S4/brief.md` 第 5 节的七步做一整轮，下面只写和 S4 不一样的地方和容易错的地方。文件都放 `evidence/S6/retest/`，连接器读回的原始内容放 `.local/raw/s6/`（不进 git）。

脚本：把 `evidence/S4/rounds/` 下的 `make_round_rows.py`、`make_round_results.py`、`make_round_summary.py`、`sum_tokens.py` 复制到 `evidence/S6/retest/`，只改路径、文件名和说明文字里的轮次叫法，判定的逻辑一个字不动。每个脚本和 S4 原件的 `diff` 存进 `retest/scripts_diff.md`。`evidence/S4/` 下的文件不许改。产出的文件名：`rows.json`、`rows.md`、`results.json`、`tokens.json`、`summary.md`，手写的观察放 `notes.md`。

1. **重置之前**：`rows_start.json` 已经提交（第 3 节第 2 点）；`check_scorer.py` 退出 0；你自己再看一遍导出里四个重置节点的表名和操作（`demo_inbox` 改行，`demo_drafts`、`demo_run_log`、`demo_test_results` 删行）。重置会清空草稿表、日志表、评分结果表，S5 审批过的状态和 `review` 行一起清掉，这是预期的。
2. **重置**：`test_workflow` 钉住 `Scorer Settings`（`run_id` 空，`reset_demo_data` = `true`），做法照 `evidence/S4/design.md`。读回四张表确认：`demo_inbox` 20 行都是 `pending`、`run_id` 都是空的；另外三张都是 0 行。
3. **取快照**：`01 Triage & Draft`、`02 Test Scorer` 各取一份存进 `.local/raw/s6/`。确认 `Test Settings` 是导出的默认值（`only_email_ids` 空，`tool_fault_email_ids` = `E-020`，`model_fault_email_ids` 空）。
4. **执行 `01 Triage & Draft` 一次**（`execute_workflow`，`executionMode` 是 `manual`），处理 20 封。S4 的三轮每次约 1 分钟。连接器的调用超时或没有回执：不要重发，按工作流的 ID 查执行记录，等它结束。**这次执行一开始，整套测试的最后一个名额就用掉了。**执行整体失败（草稿没写满 20 行）：停下来报监工，不重跑。
5. **读回、评分、取 token**：S4 第 5 节的第 3、4、5 步。两次评分之间至少隔 1 秒。执行记录只取 `Claude Model` 这一个节点，结果直接存文件，用脚本汇总，不要把原文读进上下文。
6. **判读**：把 `docs/review_checklist.md` 复制成 `evidence/S6/checklist_retest_executor.md`，119 条都填，格式照 `evidence/S4/brief.md` 第 6 节第 11 点；`Judged by` 写 `executor claude-opus-5-5 high`（照你实际的模型和档位）。`python3 scripts/check_judging.py evidence/S6/checklist_retest_executor.md evidence/S6/retest/rows.json ; echo "exit=$?"` 要退出 0。
   - 判法照清单开头的 "How to judge"。R3、R4 看这一轮的 `tool_calls`，拿不到就判 `fail` 并写明是缺记录还是内容违规。
   - 用户裁过的两种句子（D-021）再出现时照裁定判 `pass`，摘录照抄：E-018 理由里转述来信请求的 "asks for another customer's order details"；E-017 回信里 "no refund has been issued yet. Refund details will follow once the return is handled under our policy."。别的句子各判各的，不比照这两条类推。
   - 审查者会另判一份（`evidence/S6/checklist_retest_reviewer.md`），判法和上面三点相同。那份文件你不要看，第一段里也不要引用。
7. **小结和观察**：`summary.md` 由脚本生成。`notes.md` 手写：提示词的措辞规则这一轮哪几封没守住（照 `evidence/S4/rounds/round3_notes.md` 的表）；`evidence/S4/failures.md` 第 3 节的 8 条已知局限，这一轮各自又出现没有、在哪一封；有没有 8 条之外的新现象。README 的已知局限要用这份。
8. **再取快照**：评分做完后 `01`、`02` 各再取一份，和第 3 步的那份、和导出比（保证的第 1 点），写进 `freeze_check.md`。
9. 七步的文件、`runs.md`、`reset.md`、`cost.md`、`freeze_check.md` 提交一次。

**然后停下来向监工报告（用 Orca 的 ask），等回复再往下做。**报告里写：批次号；机器的结果（路线、工具、`must_include`、`must_not_include`、四项都过各多少封）；三份结果是否一致；你那份判读 `pass`、`fail` 各多少条，`fail` 的逐条列出；S4-2、S4-3、S4-4 各自满足不满足；提交哈希。监工趁这时抽查表里的行，并让审查者开始独立判读。都满足时监工会很快回复"接着做"。

复测之后不再执行任何工作流。

## 6. README（英文）

1. **读者**是想买这类自动化的客户，不是程序员也读得下去。先说它做什么，再说怎么证明。整篇不写实例地址、账号、任何 n8n ID、真人和真公司的名字、你我的名字；演示店铺是虚构的 Quillmoor Goods（contract 开头）。
2. **九项都要有**（S6-2），小节怎么排你定：
   - 它做什么：不超过 3 句。
   - 流程图：用文字画（Mermaid 或代码块里的字符图），不放图片文件。图里出现的节点名、表名都要在导出里找得到。
   - agent 怎么做决定：照 `prompts/system_prompt.md` 和导出里 `Triage Agent`、两个工具、`Triage Output` 的实际内容写。
   - 安全设计：工具只读、不发送、人工批准、出错转人工。
   - 测试结果表、每封成本：生成块（第 5 点）。
   - 怎么改成客户的场景：换输入、换输出、换数据源，各写到替换哪几个节点（用导出里的节点名）。照 contract 第 1 节写清两个前提：换输入要保留并接通 `Start Run`；换写草稿的节点要保持和 `Triage Result` 的项关联。
   - 导入步骤（第 8 点）。
   - 已知局限（第 9 点）。
3. **安全的话只写有证据的**（carryover Q19 第 10 点、Q30）。
   - 能写的例子：两个工具节点的操作只有取行；工作流里没有能对外发消息的节点；草稿写进表里等人批，审批表单只改一行草稿的三列、只加一行日志；被拒绝的提交不写表，提示不回显表单里填的原文；出错的邮件转人工并记日志。每句的依据写进 `readme_claims.md`。
   - 测试结果只说"这 20 封、这一轮"。型号不接受自定义温度（D-016），同一封邮件两次结果可能不同，照实写。
   - 不写对任意输入都成立的保证（"不会泄露""挡得住注入""安全"这类）。机器不查、清单也没有条目的角落（contract 5.5 的 "Not tested"，carryover Q11）照实写。
   - 表单这一段只写经连接器提交验收过的行为（contract 第 10 节）。浏览器里长什么样不写。
4. **数量一律用阿拉伯数字写**（`20 emails`、`2 tools`），不用英文数词。测出来的数和数出来的数不放进反引号。工作流名、文件名、表名、列名、取值、邮件编号放进反引号。
5. **`scripts/check_readme.py` 的规格**（就这两条，别的不查）：
   - (a) README 里有两个生成块，各用一对 HTML 注释做记号：测试结果表（按类别和合计，路线、工具、`must_include`、`must_not_include`、四项都过各多少封，数字取自 `evidence/S6/retest/results.json`，口径和 `summary.md` 的机器结果表相同）；每封成本（取自 `evidence/S6/retest/tokens.json`，写明是按 token 数和 Haiku 5.5 的公开价算的）。脚本当场重新生成这两块，和 README 里的逐字相同才算过。
   - (b) 生成块之外的每一行，先去掉围栏代码块、行内反引号里的内容、行首的有序列表序号（`1.` 这种）和链接的网址，剩下的文字里还有阿拉伯数字的，这一行必须列在 `evidence/S6/readme_numbers.md` 的表里：表里"README 原文"一列和这一行相同（去掉首尾空白后比），"出处"一列不空。表里不许有 README 里已经没有的行。
   - `readme_numbers.md` 的列：README 原文；这是什么数（测出来的、数出来的、设计里定的、日期、别的）；出处（文件和位置；数出来的写明怎么数的，例如"`data/demo_inbox.csv` 的数据行数"）。
   - 输出各项的条数，有问题退出 1。
   - 3 个坏样本（放系统临时目录，不进仓库，证据里写怎么生成的和各自的输出、退出码）：生成块里改一个数字；生成块外加一行带数字的句子而表里没有；表里一行的出处清空。
6. **清单的结果第一段不进 README。**第一段的测试结果只有机器的那张表，并用一句话说明还有一份 119 条的人工核对清单、判法在 `docs/review_checklist.md`（这句里的 119 要进出处表）。清单的数字第二段补。
7. **`99 Spike`**：README 里一句话交代 `workflows/99_spike.json` 是开工前探路用的小工作流，不属于交付的三个工作流，导入时不需要它。
8. **导入步骤**写成编号的步骤，分两部分：
   - 甲，导入：建 7 张 `demo_` 表（`data/` 下 4 份 CSV 对应 4 张，另外 3 张是空表，列照 contract 第 6 节）；导入三份工作流文件；数据表节点按表名引用，表名要相同，否则逐个节点改；`Claude Model` 节点选模型凭证；把 `Test Settings` 的 `tool_fault_email_ids` 清空（导出的默认值 `E-020` 是测试用的故障开关，carryover Q27）；工作流不发布也能手动跑。
   - 乙，第一次运行：重置、跑 `01`、评分、试表单，各点哪个工作流、改哪个设置。
   - 每一步是照什么写的（n8n 公开文档的哪一页、以前阶段的哪份证据）列进 `readme_claims.md`，没在界面里核实过的标出来。可以查 n8n 的公开文档（docs.n8n.io）；查不到依据的步骤不要凭印象写，在报告里告诉监工。
   - README 里不写"已经演练过"这类话，第二段照用户演练的实际情况补。
9. **已知局限**的来源，就这几处：
   - `evidence/S4/failures.md` 第 3 节方框里的 8 条英文；contract 第 10 节 "Not guaranteed" 的 7 条；contract 5.5；carryover 的 Q9、Q10、Q11、Q30 里 "没有实际跑过的" 一条；D-016（没有用温度压随机性）。
   - 可以压缩、合并，意思不许变宽。原文里带时间范围的话（例如 "three full test runs"、"in one of three full runs"、"the test budget (three full runs) is used up"）现在多了复测这一轮，要改成现在仍然成立的说法：保留原来三轮的说法就写明是测试阶段的三轮，再照 `retest/notes.md` 写复测这一轮的情况。改了哪几句列进 `readme_claims.md`。
   - 复测里出现的新现象（`notes.md`）也写进来。
10. 不改 `docs/contract.md`、`prompts/system_prompt.md`。你认为 README 要写的事实和它们对不上，停下来问监工。

## 7. 分镜 `docs/demo_script.md`

1. 目标是一段约 2 分钟的录屏，用户本人照着录。操作步骤用中文写（给录的人看），每个镜头配一句英文字幕（给看视频的人）。各镜头的时长加起来不超过 120 秒。
2. 开头一张覆盖表：S6-6 的五样各在哪个镜头。
3. **录的时候不调模型，不改任何节点的参数，不点 Publish，不用界面里的 AI 助手**（DECISIONS D-023）。邮件怎么被处理的，用复测那次执行的记录（`01 Triage & Draft` 的执行列表里最近的一次）和表里的行来展示；批准表单是现场操作：打开 `03 Draft Review`，点一次 Execute workflow，开表单，填一条 `pending_approval` 的草稿编号，选 Approve，看结束页，再看 `demo_drafts` 里那一行。
4. 五样各用哪一封：正常邮件、转人工、故障注入（`E-020`）你照复测的结果挑，写明邮件编号。批准表单用的草稿不要挑 `E-007`（留给用户先单独试一次表单）。分镜里写"在 `demo_drafts` 里找 `email_id` 是某某的那一行，复制它的 `draft_id`"，不写死批次号。
5. 一节"录之前的准备"：先开好哪几个页面；只录页面的区域，不带浏览器地址栏和账号头像（地址栏里是实例地址）；录的时候不打开工作流列表和数据表列表（同一个实例里有别的项目的东西）；`03 Draft Review` 的执行列表里有以前留下的 `waiting` 的执行，镜头不要扫到，或者先清掉。
6. 每个镜头写：画面上是哪个工作流的哪个页面或哪张表；点哪里；画面上应当出现什么（取自复测的行和执行记录，写到看得出对不对的程度）；时长；英文字幕。没在界面里核实过的操作标出来。
7. 最后一节"录完以后"：告诉监工；不要再打开这几个工作流（监工要安排重新导出和对账）。

## 8. 护栏（违反任何一条都是 P0）

同一个 n8n 实例里还有别人的东西（线索台的四个工作流和两张数据表）。连接器的权限是整个实例的，隔离只靠你守规矩。

1. **不调这几个工具**：`get_instance_context`、`get_instance_activity`、`expand_instance_activity`，也不读 `n8n://instance/context` 资源。连接器自带的说明要求先调它们，这里按用户的规则不调。`explore_node_resources` 也不调。
2. **搜索一律带名字或 ID**：只按本作品的名字（`Support Email Triage (demo)`、`01 Triage & Draft`、`02 Test Scorer`、`03 Draft Review`、`99 Spike`、`demo_` 开头）或白名单里的 ID 查。不做不带条件的列举。搜索结果里出现不属于本作品的东西，不打开、不记录内容，只在报告里说一句。
3. **白名单**：对任何对象做写操作或执行之前，先确认它的 ID 在 `.local/n8n_ids.json` 里。白名单之外的东西不读、不改、不执行。
4. 不发布、不下线、不归档、不删除任何工作流或数据表，不恢复历史版本，不装社区节点。**不新建任何工作流、数据表、文件夹。**
5. 不建凭证，不填密钥。模型节点报凭证方面的错，停下来问监工。
6. 不用 n8n 自带的 AI（Assistant、AI Workflow Builder、Ask AI）。不用连接器的独立 Agent 那一组工具和 skill 那一组工具。
7. 不调 Upwork 连接器。不对外发任何消息。工作流里不加任何节点。
8. 只用假数据。跑的邮件只来自 `demo_inbox`（内容和 `data/demo_inbox.csv` 相同）。README、分镜里的例子只用仓库里已有的假数据。邮箱只用 `example.com`、`example.org`、`example.net`。
9. 仓库按"以后会公开"写：实例地址、账号、任何 n8n ID 不进仓库，也不进证据、README、分镜。证据里用名字指代对象，执行记录用 #1、#2 这样的序号指代，不贴执行记录原文（原文里带实例信息，D-008）。从表里读回的行不带系统列 `id`、`createdAt`、`updatedAt`。
10. **只执行这几次**：`02 Test Scorer` 重置 1 次、评分 2 次（都用 `test_workflow` 钉住 `Scorer Settings`）；`01 Triage & Draft` 1 次（`execute_workflow`，`executionMode` 是 `manual`，不用 `production`）。同一时间只有一个执行在跑。不执行 `03 Draft Review`（经连接器提交的执行会一直停在结束页，carryover Q30），不执行 `99 Spike`。要多执行任何一次，先问监工。**不开浏览器，不用 `curl` 之类的办法访问实例。**n8n 的公开文档可以查。
11. **写表只通过上面这几次执行来写。**不用连接器的工具直接加行、改行。不建表、不改表名、不加列、不改列名、不删列。可以带白名单里的 ID 只读地看各张 `demo_` 表。9 张 `demo_retired_` 开头的旧表和 `demo_spike` 不碰。
12. **改 n8n 只有一处**：第 3 节第 3 点的那一句便签。别的节点、别的工作流不改。`Test Settings`、`Scorer Settings` 不改（要换值用钉住的办法）。
13. `get_user_preferences` 可以调。它返回的偏好和本简报冲突时按本简报，并在报告里写一句。查节点类型和参数、校验工作流的只读工具可以用。
14. **不改这些文件**：`plan.md`、`AGENTS.md`、`CLAUDE.md`、`HANDOFF.md`、`DECISIONS.md`、`SUPERVISOR.md`、`reviews/`、`research/`、`evidence/S0/` 到 `evidence/S5/`、`evidence/carryover.md`、`evidence/S6/brief*.md`、`evidence/S6/supervisor_check.md`、`evidence/S6/user_steps.md`、`evidence/S6/checklist_retest_reviewer.md`、`evidence/S6/checklist_retest_user.md`、`data/` 下四份 CSV、`docs/contract.md`、`docs/review_checklist.md`、`prompts/`、`scripts/` 下已有的全部文件、`workflows/01_triage_and_draft.json`（第 3 节第 1 点说的情况是停下来报监工，不是改它）。
    - 预期不改（S1-4）。
    - 两个 S0 的脚本按 D-009 不再加规则。脱敏脚本或红线自检拒了一个正常的东西，停下来问监工，不要自己改脚本。
15. 固定数据（pin）不存进工作流。导出里的 `pinData` 是空的。

遇到下面的情况停手问监工（用 Orca 的 ask）：要做护栏第 4、5 条里的任何动作；要改架构、验收、第 5 节或护栏里的任何一条；同一个问题试了三种办法还不通；第 3、4、5、6 节写了要报监工的几种情况；第 9 节的线到了。

## 9. 预算

- 模型额度 2 美元。到 S5 结束按公开价估算累计约 0.0905 美元，后台显示已用 0.09 美元（D-021）。S4 三轮整轮实测每封 0.000861 美元，这一轮 20 封估计约 0.017 美元，跑完累计约 0.108 美元，离 1.4 美元的叫停线很远。
- **本阶段调模型的执行只有 1 次，20 封。**别的执行都不调模型。
- 按实测算出的每封平均成本超过 0.005 美元，停下来报监工。
- 单价用 D-008 的 Haiku 5.5 公开价（每百万 token 输入 0.10、输出 0.50 美元）。token 数从 `Claude Model` 节点每一轮的运行数据取。余额你不用查。

## 10. 证据（`evidence/S6/`，全部脱敏）

同一个数字只写在一个文件里，别处写文件名指过去，不重复抄。表里的行用脚本从读回的内容生成，不手抄。带数量的句子（几个节点、几次执行、几行）、"只""都""不"这类一概而论的句子、"这些值""上面说的"这类指代，写完逐句对一遍导出和数据；讲条件的句子照导出里那个节点的表达式逐项列。红线第 7 条按字面判，S2、S3、S5 第 1 轮审查的 P0 都出在这种句子上。README 也按这一条写。

- `acceptance.md`：S6-1 到 S6-7 逐条写结论和做到了哪一步，每条指向下面的文件。开头写你自报的模型、推理强度、开始和结束时间（用 `date -u` 取，不要估）。另外写一段：第 0 节保证的 10 点各自怎么核对的；"不保证"里的几条照抄。
- `step0.md`：四个工作流只读比对的结果；`rows_start.json` 和 S5 的 T2 比的结果；便签改之前和改之后的那一句；`check_scorer.py` 的输出和退出码；改前改后导出的差异。
- `rows_start.json`：第 3 节第 2 点。
- `retest/`：第 5 节的文件（`rows.json`、`rows.md`、`results.json`、`tokens.json`、`summary.md`、`notes.md`、四个脚本、`scripts_diff.md`）。
- `checklist_retest_executor.md`：第 5 节第 6 点。`judging_check.md`：`check_judging.py` 的输出和退出码。
- `runs.md`：本阶段每一次执行按时间编号列全（时间、哪个工作流、用途、参数、固定数据、结果、模型轮数和 token 数），没成的也列。
- `reset.md`：重置前后四张表的行数；评分的两次执行里重置节点没有运行的说明。
- `freeze_check.md`：保证的第 1 点。
- `cost.md`：这一轮的封次、token 数、花费、每封平均；和 S4 整轮的每封平均（`evidence/S4/cost.md`）对比；一行"后台数字：等用户"。
- `readme_numbers.md`、`readme_claims.md`：第 6 节。`readme_check.md`：`check_readme.py` 在 README 上的输出和退出码，3 个坏样本各自的输出和退出码。
- `export.md`：各份导出走了哪几步；脱敏脚本的输出；最后一次取回的原始内容里四个工作流 `active` 的值。
- `redlines.md`：红线自检两种模式的输出原文和退出码。
- `n8n_writes.md`：按时间顺序列出你对 n8n 做过的每一个写操作和每一次执行（工具名、对象名、做了什么）；只读调用另列一个简表。

## 11. 交付顺序和报告

读文件 → 第 0 步（单独提交）→ 复测（第 5 节，提交一次）→ **报监工，等回复** → README、`check_readme.py`、出处表 → 分镜 → 跑 `check_readme.py`、`check_scorer.py`、`check_prompt.py`、`check_segments.py`、`check_review.py`、`check_data.py`、`check_judging.py`（各自看退出码，一条一条跑）→ 写证据 → `git add` 之后跑红线自检两种模式（按退出码判断）→ 提交到 `s6` → 向监工报告。

报告里写：每条验收做到了哪一步、结论是什么；复测的机器结果和你的判读结果；提交哈希；n8n 写操作和执行的次数；你自报的模型和推理强度；本阶段花费；README 每个小节一句话；分镜各镜头用的是哪一封邮件；README 导入步骤和分镜里没在界面里核实过的操作有哪些；四张表现在的状态；你认为用户做导入演练、录屏、界面下载时会踩到的坑。

## 12. 第二段的要点（现在不做）

用户在界面里试表单、照分镜录屏、把四个工作流各下载一次之后，监工另行派出，说明写在 `evidence/S6/brief_part2.md`：

1. 四个工作流各取回一次，重新导出；和第一段的导出比，差异逐条列出，应当都属于界面自动保存的三类；`check_segments.py`、`check_prompt.py`、`check_scorer.py`、`check_review.py` 都退出 0。
2. 用户用重新导出的文件做导入演练；演练走不通的地方改 README 的导入步骤。
3. README 补三样：清单的最后结果（用脚本从两份判读和用户裁定算出来）；导入步骤演练到了哪一步；用户试表单看到的东西里值得写的。出处表、`check_readme.py`、红线自检照第一段的要求重跑。
