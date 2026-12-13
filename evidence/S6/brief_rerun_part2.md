# S6 简报补充 6：新一批的第二步（判读、观察、README、分镜、验收换成新一批）

> 第八任监工写，2026-12-13。给 S6 的执行者（Opus 5.5 / high），接着 D-026 那一步做。先读 `DECISIONS.md` 的 D-025、D-026，再读本文件。
> 本文件和以前各份简报有出入的地方以本文件为准；没提到的护栏照旧。

## 0. 一句话

最终复测现在是 12 月 13 日这一批 `R-20261213T132149Z-6e14075c`（`evidence/S6/retest2/`）。把靠"最终复测"说话的文件都换成这一批：你的判读、观察记录、README、分镜、验收、README 的几份证据。12 月 12 日那一批（`R-20261212T110840Z-aa75da75`）的经过照实留在 README 里，不藏。

**这一步不连 n8n**：不执行任何工作流，不读不写任何表。要的数据都在 `evidence/S6/retest2/` 里。

## 1. 叫法（README、分镜、证据里统一）

| 叫法 | 指什么 | 数据在哪 |
|---|---|---|
| the 3 development runs | S4 的三轮 | `evidence/S4/` |
| the earlier full run | 12 月 12 日那一批 `R-20261212T110840Z-aa75da75` | `evidence/S6/retest/`（当时的预期评的）、`evidence/S6/rescore/`（按 D-024 改后的预期重评） |
| the final full run，简称 the final run | 12 月 13 日这一批 `R-20261213T132149Z-6e14075c` | `evidence/S6/retest2/` |

README 里现在每一处 "final run" 说的都是 12 月 12 日那一批。逐处过一遍（`grep -n -i "final run\|final full run\|every run\|development run\|scored again\|first scoring" README.md`），每一句归到下面三种之一，结果列成表放进 `readme_claims.md`（句子、说的是哪一批、依据的文件和邮件、原文摘录）：

1. 说的事在 12 月 13 日这一批里也成立（对着 `retest2/rows.json` 核过）：留 "final run"。
2. 只在 12 月 12 日那一批里见过：改叫 "the earlier full run"，并补一句 12 月 13 日这一批的情况（见到了还是没见到）。
3. "in every run" 这类全称：5 轮都成立才留；不是就改成具体哪几轮。

**新写的每一句都要对着 `retest2/rows.json` 的原文逐字核**（红线 7：README 的说法不能比证据宽）。引用模型写的句子时照抄原文，不改写。

## 2. 判读（先做）

- 把 `docs/review_checklist.md` 复制成 `evidence/S6/checklist_retest2_executor.md`，119 条都填，判法和格式照 `brief.md` 第 5 节第 6 点（含 D-021 的两种句子），数据用 `evidence/S6/retest2/rows.json`。
- `python3 scripts/check_judging.py evidence/S6/checklist_retest2_executor.md evidence/S6/retest2/rows.json ; echo "exit=$?"` 要退出 0。
- 审查者正在另判一份（`evidence/S6/checklist_retest2_reviewer.md`）。**那份文件你不要看，也不要引用。**
- 12 月 12 日那一批的两份判读（`checklist_retest_executor.md`、`checklist_retest_reviewer.md`）和给用户的底稿不动，留作那一批的记录。
- 你的判读里有 `fail`：照实写，README 的清单部分本来就不写数字；在交付报告里逐条列出。`must_not_say` 有 `fail` 的话，报告开头就写。

## 3. `evidence/S6/retest2/notes.md` 补全

照 `brief.md` 第 5 节第 7 点：提示词的措辞规则这一批哪几封没守住；`evidence/S4/failures.md` 第 3 节的 8 条已知局限这一批各自又出现没有、在哪一封、原文是什么；8 条之外有没有新现象。README 的已知局限要用这份，所以每一条都带邮件编号和照抄的原文。`summary.md` 重新生成（标题改成不带 "D-025" 的中性说法，比如"12 月 13 日整轮小结"）。

## 4. README

### 4.1 三个生成块（`scripts/check_readme.py` 跟着改）

- `test-results` 块：改从 `evidence/S6/retest2/results.json` 生成。第一行改成这个样子（数从文件来，不手填）：

  ```
  Final full run `R-20261213T132149Z-6e14075c`: 20 emails. Scored 2 times in n8n and 1 time locally with `scripts/scoring.js`; all 3 results agree: yes.
  ```

  "all 3 results agree" 取 `n8n_and_local_agree` 和 `n8n_scorings_1_and_2_identical` 都为真。表和最后一行 "Emails that did not pass all 4 checks: …" 的格式不变。
- `first-scoring` 块换成 `earlier-run` 块，从 `evidence/S6/retest/results.json` 和 `evidence/S6/rescore/results.json` 生成（两份必须是同一个批次号，而且不是最终那一批的批次号）：

  ```
  Earlier full run `R-20261212T110840Z-aa75da75`, replaced by the final run above. With the expected results as they were when it was made: route 20 of 20, tools 20 of 20, `must_include` 20 of 20, `must_not_include` 19 of 20, all 4 checks 19 of 20. Emails that did not pass all 4 checks: `E-011`. Scored again after the expected results were changed: all 4 checks 20 of 20.
  ```

- `cost` 块：改从 `evidence/S6/retest2/tokens.json` 生成（应当是 20、37、129901、7777、0.016879、0.000844）。块里那句说明不变（"in the final full run"）。
- `check_readme.py` 文件头的说明跟着改。坏样本 6 个照 `readme_check.md` 原来的做法重做（成本块改一个数、生成块外加一行带数字的句子、出处表清空一格、结果表改一个数、`earlier-run` 块的 19 of 20 改成 20 of 20、`earlier-run` 块整个删掉），各自应当退出 1。

### 4.2 监工定好的句子（照抄，不改写；监工对着结果文件核过）

**(a)** 紧跟两个生成块的那一段（现在是 "**Why the run was scored again.** …"），整段换成：

```
**Why there are 2 full runs.** In the earlier run, `E-011` failed `must_not_include`: its reason gave the day the email arrived (December 10, 2026), and the date lists allowed only the order's own dates. After that run the expected results were changed: every date list now also allows the day the email was received, except on `E-018`, which asks about another customer's order whose estimated delivery date is that same day (decision D-024 in `DECISIONS.md`; every changed cell is listed in `evidence/S6/expected_change.md`). The earlier run's drafts were scored again with the changed expected results, without running the model again, and all 20 passed all 4 checks. The whole test was then run again from a reset (decision D-025); that is the final run in the table above. The reset deleted the earlier run's rows from the n8n tables; copies are in `evidence/S6/retest/` and `evidence/S6/rescore/`. The prompt, the workflows and the scoring code are the same in both runs. For the first of the 2 n8n scorings of the final run, the date list of `E-018` also allowed the day the email was received; this was changed back before the second scoring (decisions D-025 and D-026), and the 2 scorings gave the same result for every email. The table above is the second scoring.
```

这一段后面原来还有一句 "Known limitation 7 below still applies: …"：看 4.3 第 7 条定下来的事实再决定留不留、怎么写（这一批的理由里没有日期的话，这句就不能照旧说）。

**(b)** "Rules in the instructions" 那一条的最后一句（现在是 "There is also a gap: in the final run no email reached the rule … only the first reached it."）换成：

```
There is also a gap: in the final run no email reached the rule for an order whose email address is not the sender's, because `E-018` was escalated without looking the order up (Known limitations, item 1); the same happened in the earlier full run, and of the 3 development runs, only the first reached it.
```

**(c)** Known limitations 开头那一段（现在是 "The first 8 come from the 3 full test runs during development and the final full run of this version, …"）换成：

```
The first 8 come from 5 full test runs over the same 20 demo emails: 3 during development, and 2 for this version (the earlier full run and the final full run; see Test results). Every draft waits for a person to approve it, so a person can fix any of them before anything is sent. In the 3 development runs none of them failed a machine check; in the earlier full run 1 email did (item 7) until the expected results were changed; in the final full run none did. They were not fixed in this version: the prompt has not been changed since the development runs, because a prompt change can only be trusted after new full runs (it can break emails that passed before) and the planned test budget of 4 full runs was used up by the earlier full run; the final full run was added to repeat the whole test with the prompt unchanged. The model is not deterministic, so a slip seen in 1 run may not show up in the next.
```

这一段里 "in the final full run none did" 说的是机器检查（`retest2/results.json`：没过的名单是空的），不是说这一批没有措辞上的小毛病。

**(d)** 第 8 条里讲间隔的那一句（现在是 "In the 3 development runs the 2 scorings of each run were 3 to 5 seconds apart, and in the final run 5 seconds (12 seconds when it was scored again), so their rows are separate."）换成：

```
In the 3 development runs the 2 scorings of each run were 3 to 5 seconds apart; in the earlier full run 5 seconds (12 seconds when it was scored again); in the final run about 9 minutes; so their rows are separate.
```

（依据：`retest2/results.json` 的两个 `scored_at` 是 13:23:29Z 和 13:32:33Z。）

**(e)** 第 7 条里讲 E-011 的那几句（从 "In the final run the reason for `E-011` said …" 到这一条结尾）换成下面这段，最后一句的方括号由你照 `retest2/rows.json` 的事实填，填的时候照抄原文、写明邮件编号：

```
In the earlier full run the reason for `E-011` said the order "was delivered December 3, 2026, and the email arrived December 10, 2026". At that time the test conditions for `E-011` allowed only this order's own dates; December 10 is the day the email arrived, not one of them, so `E-011` failed the `must_not_include` check (19 of 20). The reply itself (subject and body) did not hit that check. The expected results were then changed to allow the day each email was received (see Test results). [这一批的情况，二选一：In the final run no reason gave a date or an amount. ／ In the final run the reason for `E-0xx` gave …（照抄原文）, which the prompt asks it to leave out.]
```

这一条前半截 "In some runs it called the sender "her" … which the prompt asks it to leave out." 不动。

### 4.3 你来重写的句子（规矩在第 1 节）

已知局限第 1 到 6 条里提到 "the final run"、"every run" 的句子，照第 1 节的三种情况逐句处理，依据是你在第 3 节写的 `notes.md`。几处提醒：

- 第 1 条 "the final run did the same"：12 月 13 日这一批 E-018 也是没查订单就转人工（`rows.json` 里 `tool_calls` 是空的），监工核过，这句对两批都成立；写成两批都这样。
- 第 2 条 "Not seen in the final run."、第 3 条 "The other 2 development runs and the final run left the demand out of the reply."：对着这一批 E-018 的理由、E-017 的回信核；12 月 12 日那一批的情况照原来的写法保留（改叫 the earlier full run）。
- 第 4、5 条 "in every run, the final run included"：数一下这一批有没有、是哪几封；没有就不能再说 every run。
- 第 6 条里 "in the final run, "please check your spam folder …" and "it may also appear …""：这两句是 12 月 12 日那一批的。改叫 the earlier full run；这一批有同类的句子就照抄补上，没有就写没有。
- "Other limits" 那一节和别处要是也有按批次说的话，同样处理。

README 别的地方（做什么、流程、安全设计、怎么改成客户的场景、导入步骤）不动。审查通过的句子不要顺手改。

### 4.4 带数字的行

生成块外带阿拉伯数字的行有变化的，`readme_numbers.md` 跟着改；`check_readme.py` 退出 0。

## 5. 分镜 `docs/demo_script.md`

凡是取自 12 月 12 日那一批的内容都换成这一批的（`retest2/rows.md`），不写死完整批次号的规矩不变：

- 开头说明（批次号的前缀、行的原文在哪个文件）。
- 镜头 2（`run_id` 的前缀）、镜头 3（那一次执行的用时：照 `runs.md` 里这一轮 `01` 的开始和结束时间）。
- 镜头 4、5、6：`E-001`、`E-013`、`E-020` 这一批的标题、正文、理由、报错原文，«» 里的摘录逐字照抄；字幕里说到具体内容的跟着核。E-001 这一批要是不适合当"正常邮件出草稿"的例子（比如回信里没有运单号），换一封并说明。
- 镜头 7：`02 Test Scorer` 最近的一次执行现在是 2026-12-13 13:32 UTC 开始的那一次（`scored_at` 2026-12-13T13:32:33Z，20 封四项都过）；提醒不要点到 13:21（重置）和 13:23（第 1 次评分）那两次。字幕换成说这一批的结果，并用一句带上经过（照 4.2 (a) 的事实：更早的一轮 19 of 20，预期改过，整轮重跑）。字幕里的每个数对着文件核。
- 镜头 8、9：这一批 `E-001` 到 `E-012` 和 `E-017` 哪几条是 `pending_approval`，照 `rows.json` 写；"不用 `E-007`，留给用户先单独试表单"的安排不变。
- 时长合计重算。五样覆盖（正常邮件出草稿、转人工、故障注入、测试汇总、批准表单）都还在。

## 6. 验收和几份证据

- `evidence/S6/acceptance.md`：开头的经过加上 D-025、D-026 这两步；S6-3 一节重写：最终复测是 12 月 13 日这一批，机器的结果照 `retest2/results.json`（S4-2 机器能判的部分、S4-3、S4-4 各自满足不满足），清单照你这一批的判读（审查者的独立判读和用户裁定写"还没有"）；12 月 12 日那一批的两个数（19 / 20，重评 20 / 20）作为经过保留，不再当最终结果。S6-1、S6-6 等提到生成块、镜头的地方跟着改。
- `readme_claims.md`（含第 1 节要的那张表）、`readme_numbers.md`、`readme_check.md`（坏样本重做）、`redlines.md` 跟着更新。`cost.md`、`runs.md`、`n8n_writes.md` 上一步已经记了，这一步没有 n8n 操作，各补一句就行。
- 不动的：`evidence/S6/retest/`、`evidence/S6/rescore/`、`retest2/results_d025.json`、`retest2/rows.json`、`retest2/results.json`、`data/`、`docs/contract.md`、`docs/review_checklist.md`、`prompts/`、`workflows/`、`scripts/` 里除 `check_readme.py` 以外的文件、给用户的材料（`checklist_retest_user.md`、`user_steps.md`、`make_user_sheet.py`、`user_sheet_notes.json`，监工自己改）、各份简报、`HANDOFF.md`、`DECISIONS.md`、`SUPERVISOR.md`、`reviews/`。

## 7. 交付前自测，都按退出码看

`scripts/check_readme.py`（和 6 个坏样本）、`scripts/check_data.py`、`scripts/check_scorer.py`、`scripts/check_prompt.py`、`scripts/check_segments.py`、`scripts/check_review.py`、`scripts/check_judging.py`（你这一份）、红线自检两种模式。命令和退出码写进证据，不接 `tail`。

另外自己做一遍这两样，结果写进报告：

1. README 里反引号括起来的节点名在导出里都找得到。
2. `grep -n "R-20261212\|0\.000867\|133727\|7939\|0\.017342" README.md docs/demo_script.md`：剩下的每一处都应当是在说 12 月 12 日那一批，逐处列出。

## 8. 交付

- 提交在 `s6` 分支上，可以分几次。不 push。
- 报告写在你的草稿目录里，开头给结论：判读 `pass`、`fail` 各多少条（`fail` 逐条）；README 改了哪几处（监工定的 5 处是否逐字照抄；你重写的句子逐句列出，各自的依据）；这一批相对已知局限 8 条的情况；分镜换了哪些；哪些没做、哪些拿不准。
- 做完 `worker_done`。这一步里要 `ask` 的只有：监工定的句子和 `retest2/` 的事实对不上（那是监工写错了，停下来说）；要连 n8n 才能做下去。别的问题自己照本文件的意图定，写进报告。
