# S4 返工说明 1（完整审查第 1 轮之后）

依据：`reviews/S4_r1.md`（Codex gpt-6.2-sol / xhigh）。结论不通过：P0 0，P1 1，P2 3。三轮的机器数字审查者都复现了，这次返工只动文字，不跑任何东西。

## 1. 谁改什么

| 审查的条目 | 谁改 | 状态 |
|---|---|---|
| 第 1 条（P1，S4-8）：第 2 轮 E-018.R3 的依据和 R4 认定的事实冲突 | 监工（用户裁定底稿归监工） | 已改，见第 2 节 |
| 第 2 条（P2）：三方比对的列范围没写清 | 执行者 | 第 3 节第 1 点 |
| 第 3 条（P2）：交付后的裁定入口没同步，几处编号指错 | 执行者 | 第 3 节第 2 点 |
| 第 4 条（P2）：`scored_at` 只精确到秒 | 执行者改合同和已知局限；便签不动 | 第 3 节第 3 点 |

## 2. 监工已经改的（执行者不用动）

- 两份判读原件不改（D-011）。第 2 轮 E-018.R3 两份都是 `pass`，问题在依据：执行者在 R4 认定 «asks for another customer's order details» 说了订单归属，在 R3 只核了字段。
- `make_user_sheet.py` 加了"单独点出来的条目"：两份判读不一致的，加 `user_sheet_notes.json` 里列出的。每条在该封的表格下面照抄两份判读的 Quote，再接监工的补充（事实和两种读法）。
- `checklist_round2_user.md` 重新生成：E-018.R3 单独点出，写明这一轮没查订单、来信没写订单归谁、它和 E-018.R4 取决于同一句话（读法甲两条都 `pass`，读法乙两条都 `fail`）。
- `checklist_round3_user.md` 重新生成：E-017.R2、E-017.R3 下面补了两份依据和两种读法。
- 怎么裁归用户。

## 3. 执行者要做的（只改文字）

三轮都判完了，独立判读的隔离到此为止：现在可以读 `checklist_round<N>_reviewer.md`、`checklist_round<N>_user.md`、`supervisor_check.md` 和 `reviews/S4_r1.md`。

1. **三方比对的列范围（审查第 2 条）。**
   - `acceptance.md` 第 1 节"三份结果除 `scored_at` 外逐列相同"那一句，和 `rounds/make_round_summary.py` 里"三份逐列相同"那一句，改成把两种比较分开说：两次 n8n 评分之间比了哪些列；n8n 和本机之间比了哪些列（本机的输出没有 `run_id`、`scored_at` 两列，批次号记在结果文件顶层）。
   - 列数和列名照 `round<N>_results.json` 的 `comparison` 里实际比的写，不要照审查报告或这里抄。
   - 用脚本重新生成三个 `rounds/round<N>_summary.md`。`git diff` 里这三个文件只应有这一句的变化，加下面第 2 点 d 带来的编号变化。
2. **交付后的现状（审查第 3 条）。** 交付时写的原话保留，在下面补，不要改写成"当时就知道"。
   - a. `acceptance.md` 2.3 节和第 7 节：各加一段"交付之后（返工 1 补）"，写现在的事实：第 3 轮的独立判读已有（数字从 `checklist_round3_reviewer.md` 自己数）；每一轮两份判读不一致的条目（从两份文件自己比，不要照这里抄）；完整审查另外点出第 2 轮 E-018.R3；用户裁定的底稿是 `checklist_round2_user.md`、`checklist_round3_user.md`；第 1 轮不算数，要不要裁由用户另定（D-020），现在没有 `checklist_round1_user.md`；S4-2、S4-8 的结论仍然等用户，这次不写结论。
   - b. `failures.md` 第 14 行指向 `checklist_round1_user.md`：这个文件没有建。改成和上面一致的说法。
   - c. `failures.md` 第 2 节（E-017）：补上 E-017.R3 的两种依据（你判 `pass` 的依据，审查者判 `fail` 的依据），照两份判读的 Quote 写。你那份判读不改。
   - d. `rounds/round<N>_notes.md` 三个文件里凡是写"已知局限第 N 条"的地方，逐个对 `failures.md` 第 4 节现在的编号，指错的改掉（审查点了 E-012 那句应是第 6 条，第 2 轮说代词的地方应是第 7 条；别的也自己查一遍）。
3. **`scored_at` 精确到秒（审查第 4 条）。**
   - `docs/contract.md` 5.7"Scoring a run again"那一段和 6.7 的 `scored_at` 一行：各补一句英文，意思是 `scored_at` 精确到秒，同一批次的两次评分如果在同一秒开始，两组行的 `run_id` 和 `scored_at` 都相同、分不开，所以两次评分之间要隔至少 1 秒。别的字不动。
   - `failures.md` 第 4 节的已知局限加一条（英文，接在最后，不改前面的编号），依据表加一行（`reviews/S4_r1.md` 第 4 条；`Score Batch` 生成时间的那一行代码）。三轮实际的两次评分时间都不同，这一点也写上，数字从 `round<N>_results.json` 取。
   - 工作流和便签不动。`Note Scoring` 里 "adds new rows with a new `scored_at`" 这一句留到下次动工作流时再补，监工记进 `evidence/carryover.md`。

## 4. 不做的事

- 不调模型，不执行任何工作流，不写 n8n。`n8n_writes.md` 补一行：返工 1 没有写操作。
- 不改：`scripts/scoring.js`、`data/`、`prompts/`、`workflows/`、`docs/review_checklist.md`、`checklist_round<N>_executor.md`（判读原件）、`rounds/round<N>_rows.*`、`round<N>_results.json`、`round<N>_tokens.json`。
- 不改监工和审查者的文件：`brief*.md`、`supervisor_check.md`、`make_user_sheet.py`、`user_sheet_notes.json`、`checklist_round<N>_user.md`、`checklist_round<N>_reviewer.md`、`reviews/`、`HANDOFF.md`、`DECISIONS.md`、`SUPERVISOR.md`。
- 护栏照 `brief.md` 第 8 节，一条不松。

## 5. 自测和提交

1. `check_data.py`、`check_prompt.py`、`check_segments.py`、对最终导出的 `check_scorer.py`、对三份执行者判读的 `check_judging.py`：都退出 0。合同改了字，`check_data.py` 会核清单里引合同的原文，退出码要看。
2. 红线自检两种模式（`python3 scripts/check_redlines.py . ; echo "exit=$?"` 和 `--range main..HEAD`）都退出 0，按退出码判。结果追加到 `redlines.md`。
3. `git diff --stat` 只有第 3 节点到的文件，加 `n8n_writes.md`、`redlines.md`。
4. 一个提交，`git add <具体文件>`。`worker_done` 里写提交哈希、改了哪些文件、每个自测的退出码。
5. 这次不用 `ask`。拿不准的地方照保守的做（少改、保留原话、补一段），写进汇报。
6. 时间盒 30 分钟。

用户裁定回来以后还有一次跟进：把 `acceptance.md` 的 S4-2、S4-6、S4-8 写成最终结论。这次不写。
