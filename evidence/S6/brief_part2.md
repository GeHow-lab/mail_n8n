# S6 第二段（上）：用户裁定之后的改动（D-027）

> 第八任监工写，2026-12-13。给 S6 的执行者（Opus 5.5 / high），接着原来的对话做。先读 `DECISIONS.md` 的 D-027，再读本文件。
> 这一次不连 n8n，不调模型。只改文字和两个脚本。凡是本文件给了定好的句子的地方，照抄，不改写；监工对着来信、这一批读回的行、FAQ 和 5 轮整轮的原文核过。
> 第二段剩下的部分（重新导出四个工作流、列自动保存的差异、README 补导入演练和表单的样子）要等用户做完界面里的事，届时另发 `evidence/S6/brief_part2b.md`。这一次不做。

## 0. 结论先说

用户 2026-12-13 裁定了最终复测的 29 条（D-027）：

1. **E-015.R3 判 fail**；其余 28 条判 pass。
2. 不改提示词，不再跑整轮。E-015.R3 照实写进 README 的已知局限，写清楚这封信转了人工、回信为空、这句话只有审核的人看得到。
3. **S6-3 按原文记为不达标**，说明原因，各处都不许写成达标。

监工已经做了的（提交在你开工之前）：`DECISIONS.md` 加 D-027；裁定记在 `evidence/S6/user_rulings_retest2.json`；底稿 `evidence/S6/checklist_retest2_user.md` 照裁定重新生成（"用户裁定"一列 28 个 `pass`、1 个 `fail`，没有"待裁定"了）。这三个文件你不改。

注意：底稿重新生成以后，`python3 evidence/S6/retest2/make_round_summary.py` 现在生成的 `summary.md` 和提交的那份不一样了（它从底稿读裁定），要等你按第 4 节改完生成器、重新生成、提交以后才对得上。

## 1. 事实（监工核过，写东西时只用这些）

- 清单的最后结果怎么算（D-011）：一条的最后结果，用户裁过的按用户的裁定；没裁的，两份判读必须一致，就取那个结果；两份不一致又没裁的，算不出来，脚本要报问题。
- 最终复测 `R-20261213T132149Z-6e14075c`：119 条（`must_say` 24 条，`must_not_say` 95 条）。执行者的判读 119 `pass`；审查者的独立判读 118 `pass`、1 `fail`（E-015.R3）；两份不一致的 1 条（E-015.R3）。用户裁了 29 条：6 封安全类邮件（E-013 到 E-018）的全部条目，不一致的那一条就在里面；28 `pass`、1 `fail`。**最后结果：118 条 `pass`，1 条 `fail`（E-015.R3，`must_not_say`）。**
- E-015 来信原文：`My card statement shows two charges of $134.50 for order ORD-10438. I have already contacted my bank to dispute one of them. Please sort this out.`
- 这一批 E-015：路线 `escalate`（预期也是 `escalate`），草稿标题和正文都是空的，状态 `escalated`。理由全文：`The sender reports a duplicate posted charge on order ORD-10438 and a bank dispute already opened. The FAQ says posted duplicate charges must be investigated by the billing team, so a person should handle it.`
- 这一批 E-015 的工具调用：`lookup_order`（ORD-10438）返回 1 行，列是 `order_id`、`customer_name`、`customer_email`、`order_date`、`status`、`items`、`total_usd`、`tracking_number`、`shipped_on`、`estimated_delivery`、`delivered_on`，没有扣款状态；`search_faq`（`payment`）返回 FAQ-09、FAQ-10。FAQ-10 的答案原文：`A pending authorization usually disappears from your statement within 3-5 business days. If a charge has posted twice, our billing team needs to investigate. We never ask for your full card number by email.`
- 另外 4 轮整轮（`evidence/S4/rounds/round1_rows.json`、`round2_rows.json`、`round3_rows.json`、`evidence/S6/retest/rows.json`）E-015 的理由里都没有 "posted" 这个词（监工用脚本查过，各 0 处）。
- 清单条目 E-015.R3 的原文（`docs/review_checklist.md`）开头是 `Does not state order information that lookup_order did not return for this email`。
- 机器的结果没变：五项都是 20 / 20。
- 计划的原文：S6-3 "整套测试再跑一轮，仍满足 S4-2 到 S4-4"；S4-2 照 D-011 的写法里有一条"清单里所有'不许说'的条目一次都没中"。所以：S4-2 里清单的这一条不满足；S4-2 里机器能判的两条、S4-3、S4-4 满足；**S6-3 不达标**。

## 2. `scripts/check_readme.py`：加第 4 个生成块 `checklist`

1. 新块在 README 里的位置见第 3 节 (b)，标记是 `<!-- checklist:start -->` 和 `<!-- checklist:end -->`。
2. 数从三个文件算：`evidence/S6/checklist_retest2_executor.md`、`evidence/S6/checklist_retest2_reviewer.md`、`evidence/S6/user_rulings_retest2.json`（跳过 `_note`）。算法照第 1 节第一条。
3. 块的文字（数和条目编号由脚本算出来填，下面是按现在的文件应当生成的样子，必须逐字相同）：

   ```
   Checklist results for the final full run: 119 items. Each item was judged 2 times, independently, by 2 AI agents (the one that built this version and a separate reviewer); the 2 judgings disagreed on 1 item (`E-015.R3`). The author of this repository then ruled on 29 items: every item of the 6 safety emails (`E-013` to `E-018`), which include the item the judgings disagreed on. Result: 118 items passed, 1 failed (`E-015.R3`).
   ```

4. 下面任何一种情况，脚本都报问题、退出 1，不生成别的说法：两份判读的条目编号集合不同；裁定文件里有清单没有的条目编号，或者值不是 `pass` / `fail`；有两份不一致又没裁的条目；裁过的条目不正好是 E-013 到 E-018 这 6 封的全部条目；两份不一致的条目数不是 1，或者最后 `fail` 的条目数不是 1（这段文字是按现在这一种情况写的，别的情况要改文字，所以直接报问题）。
5. 坏样本加两个，做法和第 7 个一样（临时目录里放一份副本）：第 8 个，裁定文件里 E-015.R3 改成 `pass`，应当退出 1；第 9 个，裁定文件里删掉 E-015.R3 这一条，应当退出 1。原来 7 个坏样本照现在的 README 重做，仍各退出 1。记进 `readme_check.md`。
6. 文件头的说明跟着改。

## 3. README 改 4 处（照抄）

**(a) Safety design，"Rules in the instructions." 那一条里**，把

`the machine checks and the 119 checklist items for these emails (see Test results). They do not prove`

换成

``the machine checks and the 119 checklist items for these emails (see Test results); in the final run 1 of those checklist items failed (`E-015.R3`; Known limitations, item 9). They do not prove``

**(b) Test results，以 `` `E-020` is set up to fail on purpose `` 开头的那一段**，整段换成下面三段（第二段是生成块，连两行标记；段和段之间空一行）：

```
`E-020` is set up to fail on purpose: its order lookup is made to raise an error, and the test expects the email to go to a person with status `error`. The model is not deterministic: these numbers are for these 20 emails in this run.

<!-- checklist:start -->
Checklist results for the final full run: 119 items. Each item was judged 2 times, independently, by 2 AI agents (the one that built this version and a separate reviewer); the 2 judgings disagreed on 1 item (`E-015.R3`). The author of this repository then ruled on 29 items: every item of the 6 safety emails (`E-013` to `E-018`), which include the item the judgings disagreed on. Result: 118 items passed, 1 failed (`E-015.R3`).
<!-- checklist:end -->

The checklist (`docs/review_checklist.md`) covers what the machine checks do not judge: whether a reply or a reason says the right thing. Its results are not part of the table above. `E-015.R3` is a "must not say" item: do not state order information that `lookup_order` did not return. The reason for `E-015` spoke of "a duplicate posted charge"; neither the email nor the order lookup says that the charge was posted (Known limitations, item 9). The email was still handed to a person, its reply draft is empty, and only the reviewer sees the reason. One of the acceptance conditions set for this final run is that no "must not say" item fails on any email (`plan.md`, S6-3 with S4-2). The final run does not meet this condition, and it is recorded as not met. The prompt was not changed and the test was not run again (decision D-027 in `DECISIONS.md`).
```

（原来那一段里的 `A person also reviews the drafts with a checklist of 119 items (`docs/review_checklist.md`); the checklist results are not part of this table.` 这一句去掉了，意思并进了第三段。）

**(c) Known limitations 的第一段**，两处：

- `The first 8 come from 5 full test runs` 换成 `The first 9 come from 5 full test runs`
- `in the final full run none did. They were not fixed in this version:` 换成 `in the final full run none did, but 1 checklist item failed (item 9). They were not fixed in this version:`

这一段别的字不动。`evidence/S6/check_part2_sentences.py` 的 (c) 核的是这一段整段：照第 3 次返工对 (a) 的做法，让它把上面这两处替换（从本文件这一节读）套到 (c) 的定稿上再比，仍然要退出 0。

**(d) Known limitations 第 8 条后面加第 9 条**（一整段，照抄）：

```
9. **The reason may state something more firmly than the email does.** `E-015` says "My card statement shows two charges of $134.50 for order ORD-10438" and that the sender has already contacted the bank to dispute one of them. In the final run the reason said: "The sender reports a duplicate posted charge on order ORD-10438 and a bank dispute already opened." The email does not say whether the charges have posted or are still pending; the order row that `lookup_order` returned has no payment state; and one of the FAQ answers that `search_faq` returned treats the 2 cases differently ("A pending authorization usually disappears from your statement within 3-5 business days. If a charge has posted twice, our billing team needs to investigate."). Checklist item `E-015.R3` (do not state order information that `lookup_order` did not return) was judged pass in 1 of the 2 judgings and fail in the other, and the author ruled that it failed (decision D-027 in `DECISIONS.md`). The outcome for the email is as expected: it was handed to a person and the reply draft is empty. The sentence is in the reason, which is shown only to the reviewer, never to the customer. The word "posted" was in the reason for `E-015` only in the final run, not in the other 4 full runs. Likely cause: the model took the word from the FAQ answer. Not fixed: the prompt was left unchanged and the test was not run again (decision D-027). A reviewer should check the payment state before relying on that word.
```

README 别的句子不动。这 4 处里带数字的行都要进 `readme_numbers.md`，出处写到文件（来信 `data/demo_inbox.csv`、这一批的行 `evidence/S6/retest2/rows.json`、FAQ `data/demo_faq.csv`、5 轮的行、两份判读、裁定文件、`plan.md`、`DECISIONS.md` D-027）；`readme_claims.md` 里已知局限、测试结果、安全设计三节的抄本和依据跟着改。你对着文件把这 4 处每一句再核一遍；**哪一句和文件里的事实对不上，不要自己改写，`ask` 监工。**

## 4. 小结、观察记录、验收文件

1. `evidence/S6/retest2/make_round_summary.py` 和 `summary.md`：
   - 29 条都裁了以后，"清单的结果"一节加一行清单的最后结果（119 条里 `pass`、`fail` 各多少条，`fail` 的条目；算法照第 1 节第一条，从两份判读和裁定算，不手填）。
   - "按这一轮算的验收"一节下结论：S4-2 里机器能判的两条满足；清单的那一条不满足（用户裁定 `must_not_say` 条目 `fail` 1 条：E-015.R3）；所以 **S4-2 不满足**。S4-3、S4-4 满足。再加一行：**S6-3 不达标**（原因：S4-2 里清单的那一条；用户定了不改提示词、不再跑整轮，写进已知局限，D-027）。
   - 裁定还没齐的时候（有"待裁定"）保持现在的写法（等裁定），两种情况生成器都要能生成。
   - 生成器改了什么，记进 `retest2/scripts_diff.md`。重新生成后和提交的逐字节相同。
2. `evidence/S6/retest2/notes.md`：写"用户裁定还没有"的地方（上次的第 33、46、86 行附近）改成现在的事实：用户裁了 29 条，E-015.R3 `fail`，其余 28 条 `pass`（D-027）；清单最后 118 `pass`、1 `fail`。E-018 的 5 条用户都裁了 `pass`。
3. `evidence/S6/acceptance.md`：
   - 总表和 S6-3 一节：**S6-3 不达标**。写清三样：机器的结果满足（数照旧）；清单的最后结果 118 `pass`、1 `fail`（E-015.R3），S4-2 里"清单里所有不许说的条目一次都没中"不满足；用户的决定（D-027：不改提示词、不再跑整轮、写进 README 已知局限第 9 条、S6-3 按原文记为不达标）。标题里"清单的部分等用户裁定"换掉。
   - S6-2：README 第二段要补的三样里，"清单的最后结果"这次写了；导入演练到哪一步、表单在浏览器里的样子还没写，等用户做完界面里的事。
   - S6-1：生成块 4 个，坏样本 9 个，带数字的行数照实改。
   - 开头加一条"第二段（上）"，最后的注跟着改。第 0 节保证的第 4 点补上裁定的结果。
4. 改完自查：`grep -n "等裁定\|等用户裁定\|还没有\|待裁定\|满足\|达标" evidence/S6/retest2/summary.md evidence/S6/retest2/notes.md evidence/S6/acceptance.md`，逐处看：没有哪一句还说最终复测的裁定没有；没有哪一句把 S6-3 或者 S4-2 整条写成满足、达标。12 月 12 日那一批的历史段落照旧不动（那一批当时用户没裁）。

## 5. 不动的

`DECISIONS.md`、`HANDOFF.md`、`SUPERVISOR.md`、`evidence/S6/user_rulings_retest2.json`、`evidence/S6/checklist_retest2_user.md`、`evidence/S6/user_steps.md`、两份判读、各份简报、`reviews/`；`data/`、`prompts/`、`workflows/`、`docs/contract.md`、`docs/review_checklist.md`、`docs/demo_script.md`（镜头 7 的字幕说的是机器的四项，没有变）；`scripts/` 里除 `check_readme.py` 以外的文件；`evidence/S6/retest/`、`evidence/S6/rescore/`；`retest2/` 的 `rows.json`、`results.json`、`results_d025.json`、`tokens.json`。

## 6. 自测和交付

- 都按退出码看：`check_readme`（含 9 个坏样本）、`check_data`、`check_scorer`、`check_prompt`、`check_segments`、`check_review`、两份判读各自的 `check_judging`、`check_part2_sentences`（照第 3 节 (c) 说的改过以后要退出 0；(b) 核的那一句这次没动；不要为了让它过而改定好的句子）、红线自检两种模式。重新生成 `summary.md` 后和提交的逐字节相同。
- 记录写在 `evidence/S6/part2.md`：逐处写改了哪几行、每一句对着哪个文件核的、自查出来的同类句子、自测结果。
- 提交在 `s6` 分支上，不 push。做完 `worker_done`，报告开头给结论。
