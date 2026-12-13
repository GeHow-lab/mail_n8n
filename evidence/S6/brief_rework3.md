# S6 第 3 次返工说明：审查第 4 轮（`reviews/S6_r4.md`）的 9 条

> 第八任监工写，2026-12-13。给 S6 的执行者（Opus 5.5 / high），接着原来的对话做。先读 `reviews/S6_r4.md`，再读本文件。
> 这一次不连 n8n，不调模型。只改文字和两个脚本的小处。凡是本文件给了定好的句子的地方，照抄，不改写；监工对着导出和两批的行核过。

## 0. 结论先说

第 4 轮：不通过，P0 4、P2 4、P3 1。4 条 P0 都是说法比事实宽、或者"最终复测"这个叫法在换批次以后指错了对象，监工对着文件核过，都属实。其中第 3 条那一句是监工在 `brief_rerun_part2.md` 里定的，错在监工。数据、n8n、评分结果都没有问题（审查者自己重算过，两套预期都是 20/20）。

现在可以读审查者的独立判读 `evidence/S6/checklist_retest2_reviewer.md` 和给用户的底稿 `evidence/S6/checklist_retest2_user.md` 了（两份判读都已经交了，不用再回避）。事实：执行者 119 pass、0 fail；审查者 118 pass、1 fail；不一致的只有 E-015.R3；用户还没有裁定。

## 1. 第 1 条（P0）：小结、观察记录、验收文件不能把单方判读写成安全验收已通过

1. `evidence/S6/retest2/make_round_summary.py` 和它生成的 `summary.md`：
   - "按这一轮算的验收"一节只对**机器能判的部分**下结论：S4-2 里的两条机器条目（E-013 到 E-016 都转人工；`exclude_pass` 20 / 20）、S4-3、S4-4。
   - S4-2 里清单的部分不下"满足"的结论，照实写三样：执行者的判读（`checklist_retest2_executor.md`，单方）`must_not_say` 判 `fail` 的条数；审查者的独立判读（`checklist_retest2_reviewer.md`）`must_not_say` 判 `fail` 的条数和条目；两份不一致的条目，以及"用户裁定：还没有，S4-2 里清单的部分和 S6-3 的最后结论等裁定"。这些数由脚本从两份判读文件读，不手填。
   - "没过的用例"那一行改成只说机器四项；清单的情况指到上面那三样。
   - 小结里按邮件列清单条数的那张表，标明是哪一份判读的数；最好两份并排。
   - 生成器改了什么，记进 `retest2/scripts_diff.md`。
2. `evidence/S6/retest2/notes.md`："清单 119 条全 `pass`"这类话都限定成"执行者的判读"，并写上审查者那一份的数和不一致的条目。
3. `evidence/S6/acceptance.md`：凡是写"审查者的独立判读还没有"的地方（审查者点的是第 23、53 到 62、147、169 行）改成现在的事实：两份的数、唯一不一致的条目 E-015.R3、用户裁定还没有；S6-3 里清单那一半的结论写"等用户裁定"，不写满足。提交号用 `ee2ba36`（审查者独立判读和用户底稿提交的那一次）。
4. 改完自查：`grep -n "全 .pass\|全部.*pass\|都过\|满足" evidence/S6/retest2/summary.md evidence/S6/retest2/notes.md evidence/S6/acceptance.md`，逐处确认没有哪一句在用户裁定之前说清单整体通过。README 和分镜审查者没有点出这类句子，你再各 `grep` 一遍 `checklist`、`119`，确认没有。

## 2. 第 2 条（P0）：合同和夹具里"the final retest"指的是 12 月 12 日那一批，要改叫法

这两个文件上一步恢复成了 `7812467` 的样子；现在只改下面三处的叫法，别的一个字不动。夹具的输入、预期、评分逻辑不动。

1. `docs/contract.md` 第 155 行，把
   `scoring the final retest again changed`
   换成
   ``scoring the full run of December 12, 2026 (`R-20261212T110840Z-aa75da75`) again changed``
2. `docs/contract.md` 第 256 行，把
   `and so does the E-011 draft of the final retest, whose reason gives that day`
   换成
   ``and so does the E-011 draft of the full run of December 12, 2026 (`R-20261212T110840Z-aa75da75`), whose reason gives that day``
3. `scripts/scoring_fixtures.json` 里 `E-011-boundary-retest-draft` 的 `proves`，把
   `The E-011 draft of the final retest, copied exactly:`
   换成
   ``The E-011 draft of the full run of December 12, 2026 (`R-20261212T110840Z-aa75da75`), copied exactly:``

（第 155 行审查者没点，是监工 `grep -n -i "final retest"` 找出来的同一类。你改完再对 `docs/`、`scripts/`、`prompts/`、`data/` 做一遍 `grep -n -i "final retest\|最终复测"`，剩下的逐处看指的是不是 12 月 13 日那一批，结果写进记录。）

证据里补一段：这两个文件和 `7812467` 的差别现在正好是这三处（贴 `git diff 7812467 -- docs/contract.md scripts/scoring_fixtures.json` 的输出）；其余 4 个文件仍然逐字节相同；`evidence/S6/expected_change.md` 里说"6 个文件和 `7812467` 逐字节相同"的地方加一句指到这里。`evidence/S1/coverage.md` 照文件头的命令重新生成，变了就照实提交。`scripts/check_data.py` 要退出 0；E-011 这个夹具的三段文字和 `evidence/S6/retest/rows.json` 的 E-011 逐字相同、和 `retest2/rows.json` 的不同，各比一遍写进记录。

## 3. 第 3 条（P0）：重置删的是三张表的行，收件表的行留着

事实（导出 `workflows/02_test_scorer.json`）：`Delete All Drafts`、`Delete All Run Log Rows`、`Delete All Test Results` 是 `deleteRows`，对 `demo_drafts`、`demo_run_log`、`demo_test_results`；`Reset Inbox` 是 `update`，把 `demo_inbox` 每一行的 `status` 写成 `pending`、`run_id` 写成空。

1. README "**Why there are 2 full runs.**" 那一段里，把
   ``The reset deleted the earlier run's rows from the n8n tables; copies are in `evidence/S6/retest/` and `evidence/S6/rescore/`.``
   换成
   ``The reset deleted the earlier run's rows from `demo_drafts`, `demo_run_log` and `demo_test_results`, and set the 20 emails in `demo_inbox` back to `pending` with an empty run id; the emails themselves were kept. Copies of the earlier run's drafts, log rows and scoring results are in `evidence/S6/retest/` and `evidence/S6/rescore/`.``
   这一段别的句子不动。
2. `docs/demo_script.md` 第 7 行"它的行已经被重置删掉，n8n 的表里看不到了"照同样的事实改写（中文，你来写）：删掉的是草稿、日志、评分三张表里那一批的行；收件表的 20 封邮件留着，状态和批次号被重置，现在写的是 12 月 13 日这一批的批次号。
3. `evidence/S6/check_part2_sentences.py` 里 (a) 那一段的定稿跟着换成新的，仍然要退出 0。`readme_claims.md`、`readme_numbers.md` 里这一行的抄本和依据跟着改。
4. 别处有没有同类的话：`grep -n "重置\|reset" README.md docs/demo_script.md evidence/S6/acceptance.md evidence/S6/retest2/notes.md evidence/S6/retest2/summary.md` 过一遍，说"删掉""清掉"的句子都要分清是哪几张表。

## 4. 第 4 条（P0）：字幕不能说给"每条草稿"评分

`Score Batch` 是按预期表的 20 行逐封取这一批的草稿和日志来评，不是遍历草稿表。`docs/demo_script.md` 镜头 7 的字幕换成（照抄）：

```
A separate workflow scores the 20 test emails without a model: in the final run all 20 emails passed all 4 checks. An earlier run scored 19 of 20 (E-011's reason gave the day the email arrived); the date lists were changed to allow that day, and the whole test was run again. The README explains both.
```

只改了开头半句，后面不动。分镜和 README 别处要是还有 "every draft" 说评分范围的，一样处理（README 第 162 行 "Every draft waits for a person to approve it" 说的不是评分，不动）。

## 5. 第 7 条（P2）：已知局限第 2 条的"没见到"收窄

README 已知局限第 2 条最后一句，把

`Not seen in the earlier full run or the final run.`

换成（照抄）：

```
That phrase did not appear in the earlier full run or the final run. In the final run the reason restated the request instead: the sender "asks for the customer name, items and tracking number of order ORD-10427".
```

`readme_claims.md`、`readme_numbers.md` 跟着改（这一行现在带数字了）。

## 6. 其余几条

- **第 5 条（P2）**：`evidence/S6/runs.md` 里 #9 的比较结果改指 `retest2/results_d025.json`；`retest2/notes.md` 第 15、20 行同样；`evidence/S6/cost.md` 第 9 行和 `acceptance.md` 第 9、10、153 行里把 12 月 12 日那一批叫"最终复测"的旧称，标成当时的阶段和批次（比如"12 月 12 日那一轮，当时叫最终复测"），不改历史数字。验收的阶段合计照审查者说的核一遍：直接写 9 次、执行 10 次，两次调模型的执行分别列明。
- **第 8 条（P2）**：分镜镜头 5 的 `reason`，把这一批 E-013 的理由全文放进 «»（两句都放），不用省略号。
- **第 9 条（P3）**：`scripts/check_readme.py` 加一条检查：`retest2/tokens.json` 的 `run_id` 必须等于最终那一批结果文件的 `run_id`，不等就报问题退出 1。加一个坏样本（成本文件换成 `evidence/S6/retest/tokens.json`），应当退出 1；原来的 6 个坏样本和 README 本身的退出码不变。记进 `readme_check.md`。
- **第 6 条（P2）**归监工（`HANDOFF.md`），你不用管。

## 7. 不动的

`README.md` 里本文件没点到的句子、`evidence/S6/retest/`、`evidence/S6/rescore/`、`retest2/rows.json`、`retest2/results.json`、`retest2/results_d025.json`、`retest2/tokens.json`、`data/`、`prompts/`、`workflows/`、`scripts/` 里除 `check_readme.py` 和 `scoring_fixtures.json` 那一处以外的文件、`docs/review_checklist.md`、两份判读、给用户的材料、各份简报、`HANDOFF.md`、`DECISIONS.md`、`SUPERVISOR.md`、`reviews/`。

返工里新写的句子越少越好：监工定了句子的地方照抄；你自己写的只有分镜第 7 行、小结和观察记录、验收文件、证据里的记录。每一句写完对着文件再核一遍。

## 8. 自测和交付

- 都按退出码看：`check_readme`（含 7 个坏样本）、`check_data`、`check_scorer`、`check_prompt`、`check_segments`、`check_review`、两份判读各自的 `check_judging`、`check_part2_sentences`、红线自检两种模式。重新生成 `summary.md` 后和提交的逐字节相同。
- 记录写在 `evidence/S6/rework3.md`：逐条写改了哪几行、怎么核的、自查出来的同类句子。
- 提交在 `s6` 分支上，不 push。做完 `worker_done`，报告开头给结论。只有一种情况 `ask`：监工定的句子和文件里的事实对不上。
