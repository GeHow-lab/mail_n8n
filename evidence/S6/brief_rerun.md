# S6 简报补充 4：E-018 的日期名单加来信日期，重置后再跑一整轮（D-025）

> 第八任监工写，2026-12-13。给 S6 的执行者（Opus 5.5 / high），接着原来的对话做。先读 `DECISIONS.md` 的 D-025，再读本文件。
> 本文件和 `brief.md`、补充 1 到 3、两份返工说明有出入的地方以本文件为准；没提到的护栏照旧。

## 0. 一句话

用户 2026-12-13 定了（D-025）：E-018 的日期名单也加来信日期；n8n 里的 `demo_expected` 照上次的办法重建；重置演示数据，`01 Triage & Draft` 再跑一整轮；在 n8n 里评分 1 次；报新的批次号和 20 封各自过没过。

这次分两步，中间有一道关：

- **第一步**（本文件第 2 到 6 节）：改预期、换表、重置、跑一轮、评分、存证据、提交，然后**停下来 `ask`**。
- **第二步**（第 7 节，只是提纲）：等监工回复以后再做，内容以回复为准。

放开的范围只有这些：补充 2 第 1 节的"不许重置、不执行 `01`、不调模型"，对本文件写明的这 1 次重置、1 次 `01`、1 次评分放开；`brief.md` 第 8 节第 10、11、14 条对本文件点名的执行、表和文件放开。别的护栏都不变。

## 1. 最要紧的五条

1. **调模型的执行只有 1 次**：`01 Triage & Draft` 执行 1 次，20 封。这是用户单独批的第 5 轮整轮（计划原定最多 4 轮）。执行失败、草稿没写满 20 行、连接器超时：都不重跑，按工作流 ID 查执行记录等它结束，然后 `ask`。
2. **结果是多少写多少。**不为了让数字好看改任何东西：不改提示词、不改评分逻辑、不改工作流、不再改预期、不重跑、不只重跑某几封。
3. **`evidence/S6/retest/` 和 `evidence/S6/rescore/` 一个字节都不动。**它们是上一批（`R-20261212T110840Z-aa75da75`）的记录；重置以后 n8n 里就没有那一批了，仓库里这两个目录是仅有的抄本。新一轮的东西全放新目录 `evidence/S6/retest2/`。
4. **第一步不碰这些文件**：`README.md`、`docs/demo_script.md`、`evidence/S6/acceptance.md`、`readme_claims.md`、`readme_numbers.md`、`readme_check.md`、两份判读、给用户的材料（`checklist_retest_user.md`、`user_steps.md`、`make_user_sheet.py`、`user_sheet_notes.json`）。它们会暂时和新的事实对不上，这是预期的，第二步再改。第一步的提交不要求 `scripts/check_readme.py` 退出 0（照实跑一次，把退出码和原因写进报告就行）。
5. **动手之前先看现状**（第 3 节）。用户 12 月 12 日 19:27 UTC 拿到过一份界面操作步骤，之后可能在界面里试过表单、打开过工作流。界面一打开工作流就会自动保存。看到什么记什么。

## 2. 预期改什么（只有 E-018 一行）

### 2.1 `data/demo_expected.csv`

E-018 这一行改两格，用户给的原文，照抄：

- `must_not_include`：`Hollis|Brandt-Yee;velvet|cushion;trk:none;ord:ORD-10427;date:2026-12-10;amount:none`
- `rationale`：把 `No date appears.` 换成 `No date other than the day the email was received (2026-12-10) appears.`，这一格别的句子不动。

别的 19 行、E-018 别的列一格不动。改完和 `HEAD` 的那份比，应当正好差这 2 格。

### 2.2 `scripts/case_spec.json`

E-018 管日期的那个机器目标（现在的文字是 `No date appears.`）：文字和条件照上次别的 `date:none` 行的改法改（比如 E-013 的那一个）。`id`、`kind`、别的目标不动。

### 2.3 `scripts/check_data.py`

去掉"订单不是发信人的行日期必须是 `none`"这条例外（现在第 1131 到 1134 行那一支）：这种行并进"什么都不许，只许本封自己的订单号和本封的来信日期"那一支，`date:` 名单必须恰好是这一封的来信日期。来信日期仍然按每封自己的 `received_at` 取，不写死。文件头的说明（现在第 30、31 行）和 `policy` 的文字跟着改，引 D-025。别的口径不动。

坏样本 3 个，输出原文记进证据，各自应当退出 1：

1. E-018 的名单改回 `date:none`；
2. 某一行拿掉来信日期；
3. 某一行加一个既不是订单日期也不是来信日期的日期。

### 2.4 `scripts/scoring_fixtures.json`

- `E-018.T6-v-email-date`：它演示的事（E-018 的理由里写 December 10 会被拦）不存在了。改成现在的事实（这句话现在通过），类别和名字照现有的规矩改。
- 新加 1 个 limitation 夹具，把 D-025 的代价写成例子：E-018 的回信或理由把 ORD-10427 的预计送达日（December 10）写了出来，日期名单不拦。夹具里不要带别的会被拦的东西（人名、商品、单号、金额），让它只说明这一件事。
- `E-018.T6-v`（用别的日期的那一个）应当仍然是违规，核一下。
- 别的夹具有没有受影响，以 `check_data.py` 报的为准。夹具总数和各类的数会变；本文件第 1 节第 4 条列的文件里引用这些数的地方先不改，别处引用的地方（合同、`evidence/S1/coverage.md` 等）跟着改，改完 `grep` 一遍旧的数，把第二步才改的那几处列在报告里。

### 2.5 `docs/contract.md`

说 E-018 例外的句子按新的事实改写（现在的第 168、214、256、257 行，改完 `grep` 一遍 `E-018`、`date:none`、`E-018.T6-v-email-date`）：

- 20 行的日期名单都含来信日期，E-018 不再例外（引 DECISIONS D-025）。
- 代价写明：E-018 要的那条订单的预计送达日也是 December 10，回信把这一天写出来，日期名单查不出；这一封的泄露靠点名的词（人名、商品）、单号、订单号、金额几条机器检查，加上人工清单的 `R3`、`R4`。引上面新加的夹具。
- 合同别的内容不动。

### 2.6 脚本生成的文件

- `evidence/S1/coverage.md`：照文件头的命令重新生成。
- `docs/review_checklist.md`：重新生成，应当逐字节不变。变了也不用停（这一轮的判读本来就要重做），但要在 `ask` 的报告里写明变了哪几行。

### 2.7 `evidence/S6/expected_change.md`

接着往下写一节：谁定的、依据（D-025）；E-018 改的 2 格，改前、改后；用户给的原因用 D-025 里的话，不另外发挥；D-025 写明的代价（监工指出的第 1 点）；这次之后和提交 `3c74dbf` 的那份比一共改了多少格（`expected_change_table.py` 要是跟着要改，照实改）。前面已有的内容里说"E-018 没改"的句子，改成"当时没改，D-025 又改了，见下一节"这类写法，不要删掉经过。

### 2.8 改完的本机检查

`scripts/check_data.py` 退出 0 才往下做 n8n 的部分。`scripts/check_scorer.py`、`scripts/check_prompt.py`、`scripts/check_segments.py`、`scripts/check_review.py`、红线自检两种模式也跑一遍，按退出码看。

## 3. 动手之前：只读看 n8n 的现状

都带白名单里的 ID 查，原始内容存 `.local/raw/s6/`（文件名加 `rerun_` 之类的前缀），结论写进 `evidence/S6/retest2/before.md`。

1. 四个工作流各取一份，用 `scripts/sanitize_export.py` 脱敏后和 `workflows/` 下的导出 `cmp`。`active` 应当都是 `false`。
2. `demo_drafts`、`demo_run_log` 读回，和 `evidence/S6/retest/rows.json` 逐格比；`demo_test_results` 读行数和 `scored_at` 有哪几个；`demo_inbox` 读回。
3. 四个工作流的执行列表，从 2026-12-12 18:06 UTC 起（按工作流 ID 查）。
4. 和上次交付时不一样的地方照实记：比如某一行草稿变成了 `approved`、日志多了 `review` 行、`03 Draft Review` 多了执行。这些是用户在界面里做的，重置会把表里的清掉，所以**重置之前先把这三张表的现状存好**（原文存 `.local/raw/s6/`，`before.md` 里写哪几行哪几列和上一批的抄本不同）。
5. 工作流和导出不一样时：
   - `pinData` 不空，或者有节点的 `parameters`、`type`、`typeVersion`、`credentials`、`name`、`disabled` 变了，或者 `connections`、`settings` 变了，或者节点数变了：**停下来 `ask`**，不执行。
   - 只有别的字段不一样（比如位置、界面自动保存改写的元数据）：把这个工作流重新导出，差异逐项列在 `before.md`，然后继续。要保证"这一轮跑的版本"和仓库里的导出逐字节相同。
6. `active` 是 `true` 的：停下来 `ask`，不要自己下线。

## 4. n8n 里做什么，按这个顺序

每一步之前确认对象的 ID 在 `.local/n8n_ids.json` 里。同一时间只有一个执行在跑。

1. **换 `demo_expected` 表**，做法同补充 2 第 3 节：现在的 `demo_expected` 改名成 `demo_retired_s6b_expected`；按原名新建，列和类型同旧表；把改后的 20 行加进去；读回，逐格比（`evidence/S6/rescore/compare_expected.py` 可以带参数直接用，或者复制到 `retest2/`）：对现在的 CSV 差 0 格，对 `HEAD` 的 CSV 正好差 2 格。`.local/n8n_ids.json` 先备份再改：新表的编号记在 `demo_expected` 下，旧表的编号挪到 `demo_retired_s6b_expected` 下。旧表不删（第 11 张等用户删的旧表，监工会告诉用户）。只碰这一张表。
2. **重置**：`02 Test Scorer`，`test_workflow` 钉住 `Run Scorer`、`Scorer Settings`（`run_id` 空，`reset_demo_data` = `true`），同 `runs.md` 的 #1。读回四张表：`demo_inbox` 20 行都是 `pending`、`run_id` 空；`demo_drafts`、`demo_run_log`、`demo_test_results` 都是 0 行。
3. **执行前快照**：`01`、`02` 各取一份，和导出逐字节相同；`Test Settings` 是导出的默认值（`only_email_ids` 空，`tool_fault_email_ids` = `E-020`，`model_fault_email_ids` 空）。
4. **执行 `01 Triage & Draft` 1 次**（`execute_workflow`，`executionMode` 是 `manual`），同 `runs.md` 的 #2。读回 `demo_drafts`、`demo_run_log`、`demo_inbox`。
5. **评分 1 次**（用户指定 1 次）：`02 Test Scorer`，`test_workflow` 钉住（`run_id` = 新的批次号，`reset_demo_data` = `false`），同 `runs.md` 的 #3。执行完读带节点数据的执行记录，确认四个重置节点没有运行；读回 `demo_test_results`，应当是 20 行、1 个 `scored_at`。
   - 用户说的"把新 run_id 填进 Scorer Settings"就是这个做法：只在这一次执行里钉住，不改保存在工作流里的默认值。**不用 `update_workflow` 改任何工作流。**
6. **本机对照**：`node scripts/scoring.js` 加改后的 `data/demo_expected.csv`，对同一批读回的行评 1 次，和 n8n 那 1 次逐行比，比的列同复测。这不是 n8n 里的执行。
7. **token**：执行记录只取 `Claude Model` 节点，直接存文件，用脚本汇总，不把原文读进上下文。
8. **评分之后快照**：`01`、`02` 各再取一份，和第 3 步的、和导出比。
9. **执行列表**：按工作流 ID 查，从这次动手的时间起，应当只有 `02` 2 次（重置、评分）、`01` 1 次；`03`、`99 Spike` 没有这次新加的执行。

这次 n8n 里一共：写操作 3 次（改名、建表、加行），执行 3 次。多做任何一次写或执行之前先 `ask`。不执行 `03 Draft Review`、`99 Spike`。10 张 `demo_retired_` 旧表和 `demo_spike` 不碰。线索台的工作流和表不读、不改、不执行。不调 `get_instance_context`、`get_instance_activity`、`expand_instance_activity`、`explore_node_resources`。不开浏览器。

## 5. 预算

- 估算：上一轮实测每封 0.000867 美元，这一轮 20 封约 0.0173 美元；跑完按 token 算的累计约 0.125 美元。额度 2 美元，叫停线 1.4 美元。
- 按实测算出的每封平均成本超过 0.005 美元：照实写，在 `ask` 里标出来。
- 单价同 `cost.md`（D-008）。

## 6. 第一步的证据、提交和 `ask`

### 6.1 `evidence/S6/retest2/`

- 脚本从 `evidence/S6/retest/`（或 `rescore/`）复制过来改，改了哪些逐条列在 `retest2/scripts_diff.md`。这次 n8n 里只评 1 次，脚本里"恰好 2 次评分"的要求要跟着改成 1 次加本机 1 次。
- 文件：`before.md`（第 3 节）、`reset.md`、`rows.json`、`rows.md`、`results.json`、`summary.md`（脚本生成，带 20 封逐封的表：路线、工具、`must_include`、`must_not_include`、四项都过）、`tokens.json`、`freeze_check.md`、`notes.md`。
- `notes.md` 第一步只写：这一轮是用户按 D-025 加的第 5 轮；n8n 里评 1 次是用户指定的；有没有不过的，逐封写机器报的原因和那一行的原文；E-018 这一行的 `draft_subject`、`draft_body`、`reason` 原文（日期名单放宽以后这一封要靠人看）。提示词措辞、已知局限逐条对照留到第二步。

### 6.2 接着往下记的文件

`evidence/S6/runs.md`（编号接 #6 往下）、`n8n_writes.md`（新开一节：这次写几次、执行几次、只读几次，逐条）、`cost.md`（新开一节：这一轮的 token、花费、每封平均、累计）。已有的内容不改写，只在后面加；前面有"全阶段一共几次""累计多少"这类总数的句子，在新的一节里给出新的总数，并在原句旁边加一句指向新的一节。

### 6.3 提交

在 `s6` 分支上提交，可以分两次（预期和脚本一次，这一轮的结果一次）。不 push。

### 6.4 然后停下来 `ask`

报告写在你的草稿目录里，`ask` 的正文给结论：

- 新的批次号。
- 机器的结果：路线、工具、`must_include`、`must_not_include`、四项都过各多少封；20 封逐封的表；不过的逐封写原因。n8n 的 1 次和本机的 1 次是否一致。
- S4-2 里机器能判的部分（该转人工的 4 封是否都转了；`must_not_include` 有没有命中）、S4-3、S4-4 各自满足不满足。
- 模型轮数、token、花费、每封平均。
- 动手之前看到的现状里和上次交付不一样的地方（第 3 节）。
- `demo_expected.csv` 实际改了几格；夹具现在的总数和各类的数；`review_checklist.md` 变没变。
- n8n 这次写了几次、执行了几次。
- 提交哈希。哪些没做、哪些拿不准。

第一步里别的情况需要 `ask` 的：第 1 节第 1 条；第 3 节第 5、6 条；重置读回不干净；要多做一次写或执行；要改工作流才能做下去。别的问题自己照本文件的意图定，写进报告。

## 7. 第二步的提纲（等监工回复以后做，以回复为准）

- 判读：新一批的 119 条，`evidence/S6/checklist_retest2_executor.md`，判法照 `brief.md` 第 5 节第 6 点。审查者另判一份，你不要看。
- `notes.md` 补全（提示词措辞、8 条已知局限逐条对照、新现象）。
- README、分镜、`acceptance.md`、几份 README 的证据换成新一轮的数，同时照实写经过（D-025"README 怎么写"）。句子怎么写监工会在回复里给口径。
- 结果里有不满足 S4-2 到 S4-4 的：监工先报用户，第二步等用户定了再说。
