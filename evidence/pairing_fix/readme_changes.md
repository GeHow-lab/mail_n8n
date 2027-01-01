# README 和合同改了哪些句子，每个说法的依据（pairing_fix）

简报第 7 节第 7 点和简报补充 1。README 的行号是改完以后的行号。"R1"到"R7"、"#1"到"#9"是 `runs.md` 里的执行序号。下面说的"原始记录"是 `pf_n8n.py` 从临时 n8n 读回的执行记录，存在 `.local/pairing_fix/executions/`，不进仓库。从原始记录里摘出来、进了仓库的部分在 `results/node_items.md`，由 `node_items.py` 生成，只有节点名、次数、项数和假邮件的编号。

返工 1（`brief_rework1.md`，2027-01-01，审查第 1 轮）改过的句子和依据标了〔返工 1〕。那些句子下面列三样：`main` 的原句（原来没有的就不列）、`d06257d` 的句子（上一轮交的）、现在的句子。

## 1. README，Adapting it to your setup（第 136、138 行）〔返工 1〕

**第 136 行（Output）。**

`main` 的原句：

```
It must keep the item link back to `Triage Result`, because `Write Log` and `Mark Processed` look up each email's result through it.
```

`d06257d` 的句子：

```
`Write Log` and `Mark Processed` read each email's result from the first item of the latest run of `Triage Result` (`$('Triage Result').first()`), not through the item link.
```

现在的两句（审查第 1 轮 P0-2：写准两个节点各读什么，补上"每封邮件往下交 1 项"这个条件）〔返工 2，审查第 2 轮 P0-1〕最后一句又改了一次：

```
`Write Log` reads each email's result, and `Mark Processed` the email's `email_id`, from the first item of the latest run of `Triage Result` (`$('Triage Result').first()`), not through the item link. The new step must still pass on 1 item for each email, as `Write Draft` does: that item triggers `Write Log`, and the item `Write Log` passes on triggers `Mark Processed`.
```

依据（行号指改完以后的 `workflows/01_triage_and_draft.json`）：

- "`Write Log` reads each email's result ... from ... `Triage Result`"：`Write Log` 的参数里 10 处 `$('Triage Result').first().json.<列>`（参数在第 459 到 625 行，节点名在第 626 行；`email_id` 在第 472 行）；另外 1 处读 `$('Start Run').first().json.run_id`（批次号）。它的参数里没有 `$json`、`$input`：它不读自己的输入（本节末尾"怎么查的"）。`d06257d` 的依据里写"也没有别的节点名"，不对，它还读 `Start Run`；这里改对了。
- "`Mark Processed` the email's `email_id`"：`Mark Processed` 的筛选条件是 `email_id` 等于 `$('Triage Result').first().json.email_id`，且 `status` 等于 `pending`（第 643 到 653 行，`email_id` 在第 647 行），另外从 `$('Start Run').first().json.run_id` 读批次号（第 660 行）。
- "the first item of the latest run"：n8n 3.6.5 的 `n8n-workflow/dist/cjs/workflow-data-proxy.js`，在上一轮的临时容器的镜像里只读查看：第 112 行 `defaultReturnRunIndex = -1`；第 423 到 425 行，runIndex 没给时取 `defaultReturnRunIndex`，是 -1 时取这个节点最后一次运行；第 1236 到 1250 行，`first` 取那次运行输出的第 `0` 项。
- "not through the item link"：改完以后文件里 `.item` 出现 0 次（`check_pf5.py`）。
- "The new step must still pass on 1 item for each email, as `Write Draft` does: that item triggers `Write Log`, and the item `Write Log` passes on triggers `Mark Processed`."〔返工 2，审查第 2 轮 P0-1〕：连线是 `Triage Result` → `Write Draft`（第 986 到 996 行）→ `Write Log`（第 997 到 1007 行）→ `Mark Processed`（第 1008 到 1018 行）→ `Next Email`（第 1019 到 1029 行）。`Write Log` 只从 `Write Draft` 收输入，`Mark Processed` 只从 `Write Log` 收输入。"as `Write Draft` does" 和 "the item `Write Log` passes on"：R1 到 R7 里 `Write Draft`、`Write Log` 每次运行各交出 1 项（`results/node_items.md` 第 1 节）。返工 1 写的是 "because `Write Log` and `Mark Processed` run on what it passes on"，按字面成了两步都直接用草稿步骤交出的项，和连线对不上；这次照连线一步一步写。两步各从哪里读值，前一句和上面几条已经写了，没有变。这是照文件和记录推的；换掉 `Write Draft` 这件事没有做过，也没有测过（同一行原有的 "This swap has not been built or tested."，留着）。

**第 138 行。**

`main` 的原句：

```
- With `Start Run` kept and the item link kept, the Core and Log segments stay as they are.
```

`d06257d` 的句子：

```
- With `Start Run` kept, the Core and Log segments stay as they are.
```

现在的句子（审查第 1 轮 P0-2：只留 `Start Run` 说宽了，并列写上另外两个条件）：

```
- With `Start Run` kept, the emails still coming through `Next Email` 1 per round, and the new draft step passing on 1 item for each email, the Core and Log segments stay as they are.
```

依据：

- 改完以后 `01` 里取别的节点数据的写法只有 `$('Start Run').first()`、`$('Test Settings').first()`、`$('Pre-check').first()`、`$('Triage Result').first()` 和 `$('Claude Model').params`，没有 `.item`（本节末尾"怎么查的"）。所以 Core 段和 Log 段不再靠 item link。
- "the emails still coming through `Next Email` 1 per round"：`Next Email` 的循环输出（第 2 个输出）接 `Pre-check`（第 888 到 905 行），Core 段从这里收邮件。`Next Email` 的参数只有 `{"options": {}}`（第 209 到 211 行），没有写批量大小；n8n 3.6.5 的 `SplitInBatchesV3.node.js` 里 `batchSize` 的 `default: 1`（上一轮在临时容器的镜像里只读查看，第 50 到 58 行）。R1 到 R7 里 `Next Email` 的循环输出每次 1 项（`results/node_items.md` 第 1 节）。第 135 行本来就要求新的输入"as 1 item per email ... pass them to `Next Email`"。
- "the new draft step passing on 1 item for each email"：同第 136 行最后一句的依据。
- `d06257d` 的依据里写"Core 段和 Log 段对输入段和输出段的依赖只剩 `Start Run`"，说宽了：Core 段还靠 `Next Email` 每轮送来 1 封，Log 段还靠草稿那一步交出的项才会跑。这里改对了。
- 这一句是照文件推的；换输入、换输出都没有做过，也没有测过（第 135、136 行原有的 "This swap has not been built or tested."）。

怎么查的：用 Python 读改完以后的 `workflows/01_triage_and_draft.json`，列出每个节点参数里所有 `$('<节点名>').<方法>`，看有没有 `$json`、`$input`。结果是 `Write Log`：`Start Run.first`、`Triage Result.first`，没有 `$json`、`$input`；`Mark Processed`：同样；`Agent Result`、`Agent Error Result`：`Claude Model.params`、`Pre-check.first`；`Write Draft`：`Start Run.first`，加上它自己的 `$json`。连线读 `connections` 里这几个节点的条目。

第 136、138 行现在有了反引号以外的数字（"1 item"、"1 per round"），两行都在 `evidence/S6/readme_numbers.md` 里加了一行（`check_readme.py` 的 (b) 项）。

## 2. README，Known limitations 里 "More limits" 原来的最后一条（第 195 行）

〔返工 1〕`evidence/S6/check_part2_sentences.py` 的 (B) 项现在读的是 `brief_rework1.md` 第 6 节的 10 个代码块，不读这里。这里的五对是给人看的；两边现在逐字相同（`rework1.md` 里有比对的办法和结果）。

**第 1 对：数量。**

```
2 kinds of change came after it.
```

```
3 kinds of change came after it.
```

**第 2 对：在第二件事后面加一句讲第三件事（旧的一句原样留着，新句接在它后面）。**

```
This change touched node positions and the height of sticky notes only; `evidence/S6/layout.md` lists every difference.
```

```
This change touched node positions and the height of sticky notes only; `evidence/S6/layout.md` lists every difference. Third, on January 1, 2027, the file of `01 Triage & Draft` was changed in 13 places directly, not in n8n (the fix in the next item).
```

**第 3 对：导出和第三件事的先后。**

```
The files of these 2 workflows in `workflows/` were exported after the layout change.
```

```
The files of these 2 workflows in `workflows/` were exported after the layout change; the third change was made after that export.
```

**第 4 对："tested by a run" 那一句限定在导出那时，后面加一句这次的假模型测试。**

```
At the time of that export, neither workflow had been executed since the final full run and its scorings, so neither the editor's save nor the layout change has been tested by a run.
```

```
At the time of that export, neither workflow had been executed since the final full run and its scorings, so neither the editor's save nor the layout change had been tested by a run then. On January 1, 2027, test copies made from the file of `01 Triage & Draft`, before and after the third change, were run with a fake model (next item); `02 Test Scorer` was not run.
```

**第 5 对：`sanitize_export.py` 写文件这件事在第三件事之前。**

```
`scripts/sanitize_export.py` writes the files in `workflows/` from what the connector returns; among other things it leaves out the workflow's ids, dates, version and publication status and the setting `availableInMCP`, and replaces each node id with one computed from the node name.
```

```
`scripts/sanitize_export.py` wrote the files in `workflows/` from what the connector returned, before the third change; among other things it leaves out the workflow's ids, dates, version and publication status and the setting `availableInMCP`, and replaces each node id with one computed from the node name.
```

## 3. 第 2 节各对的依据，和这一条里没改的句子

- 第 1 对 "3 kinds"：界面保存（`evidence/S6/reexport.md`）、改布局（`evidence/S6/layout.md`）、这次直接改文件的 13 处，共三件。
- 第 2 对 "January 1, 2027"：这 13 处是 2027-01-01 改的。改之前的提交 `afe07ac` 的时间是 2027-01-01（UTC），这 13 处在它之后才改，提交在这次的最后一个提交里（`acceptance.md` 开头有开始和结束时间）。"13 places"：`check_pf5.py` 数的 `$('Pre-check').item.json` 2 处、`$('Triage Result').item.json` 11 处（`diff_check.md`）。"directly, not in n8n"：是用 Python 对文件做字节替换改的，没有经过 n8n（`diff_check.md`；改完以后的文件只导入过临时 n8n，见 `test_copy_check.md`）。"the fix in the next item"：新条目就在它后面，第 196 行。
- 第 3 对：`workflows/` 里 `01`、`02` 两份是 2026-12-14 改布局以后导出的（`evidence/S6/layout.md` 第 5 节），这 13 处是 2027-01-01 才改的。
- 第 4 对："had been tested by a run then"：原句讲的是导出那时的情况（HANDOFF 第 19 行：这两处改动之后没有执行过）。新加的一句："test copies made from the file of `01 Triage & Draft`, before and after the third change"：测试副本 `test_copies/01_before_test_copy.json` 由 `3f8fbcb` 的 `01` 做，`test_copies/01_after_test_copy.json` 由改完以后的 `01` 做。和原文件比，两份都只差名字和 `Claude Model` 的凭证（`test_copy_check.md`）。"were run with a fake model"：R1、R6 跑修之前的副本，R2 到 R5、R7 跑修之后的副本（`runs.md`），模型节点连的是 `fake_model.js`（`env.md`）。"`02 Test Scorer` was not run"：临时 n8n 里只导入过 `01` 的两份测试副本（`writes.md`），`02` 没有导入，也没有执行。
- 第 5 对："wrote ... before the third change"：`01` 的文件是 2026-12-14 由 `sanitize_export.py` 写的（`evidence/S6/layout.md` 第 5 节），这次的 13 处是在那之后直接改的。
- 逐句看过、没改的句子：
  - 开头粗体的 "are not byte for byte the versions that were tested"：仍然成立，`01` 比以前离测过的版本更远了。
  - "The final full run ran on December 13, 2026."、讲第一件事和第二件事的句子：讲的是那时发生的事，不变。
  - "After that save it differed from the tested version in 3 ways only: ..."：讲的是界面保存刚做完时的差别，仍然成立；第三件事在后面的新句里单说了。
  - "Apart from the changes named in this item, the nodes, the connections, the prompt, the code, the text of the notes and every parameter value are the same as in the tested versions."：第三件事现在也是 "named in this item" 之一（第 2 对），它改的是 `Agent Result`、`Agent Error Result` 的代码和 `Write Log`、`Mark Processed` 的参数值，这些被 "Apart from" 排除在外；别的（节点、连线、提示词、便签的字）这次一个字没动（`check_pf5.py`：替换以后的字节和新文件一样）。所以不用改。
  - "`03 Draft Review` was not saved again: ..."：`03` 这次没动（`check_pf5.py`：`03` 和 `main` 一样）。
  - "So no file in `workflows/` is byte for byte what the connector returns."：仍然成立。

## 4. README，新加的一条（第 196 行，放在 "More limits" 最后）

原来没有这一条，下面逐句列新句和依据。〔返工 1〕改过的是第 5、9、13 句（第 5 句拆成了两句），第 8 句的依据补了一句；这几处先列 `d06257d` 的句子，再列现在的句子。

1. "**Fixed on January 1, 2027: a result could be saved under an earlier email of the same batch.**"：R1 的结果（第 3 句到第 6 句）；改的日期同第 3 节第 2 对。
2. "Inside the loop, 4 nodes found the current email through n8n's item link (`.item`): `Agent Result` and `Agent Error Result` looked up `Pre-check`, and `Write Log` and `Mark Processed` looked up `Triage Result`."：`3f8fbcb` 的 `01` 里 `.item` 出现在这 4 个节点：`Agent Result` 1 处、`Agent Error Result` 1 处（`$('Pre-check').item.json`），`Write Log` 10 处、`Mark Processed` 1 处（`$('Triage Result').item.json`）（`check_pf5.py`，`diff_check.md`）。
3. "This went wrong in run R1 (`evidence/pairing_fix/runs.md`), on January 1, 2027, on a self-hosted n8n 3.6.5 with a fake model and 4 fake emails: the 1st email of the batch failed the pre-check (its body was empty; a body over 4000 characters also fails it), and the agent called a tool for each of the 3 emails after it."：
   - R1 是 `runs.md` 表里的 #2（第 10 行），开始于 2027-01-01T12:48:16Z，跑的是修之前的副本。
   - n8n 3.6.5：`env.md` 第 41 到 43 行（启动日志、`n8n --version`、镜像标签）。自托管：本机 Docker 里的容器（`env.md` 开头的表）。
   - fake model：`fake_model.js`，`env.md` 第 47 行起。4 fake emails：`scenarios/A.json`，地址都在 `example.com`（`make_inputs.py`）。
   - "the 1st email ... failed the pre-check (its body was empty)"：`scenarios/A.json` 里 Z-1 的正文是空字符串；`results/node_items.md` 第 2 节第 1 轮：`Pre-check OK?` 走 false；`results/R1/after.json` 里 Z-1 的日志行 `status` 是 `preflight_escalated`。
   - "a body over 4000 characters also fails it"：`01` 里 `Pre-check` 的代码（`body.length > 4000`）；合同第 2 节 "longer than **4000 characters**"。R5 用的 Z-1 正文有 4,329 个字符，`Pre-check OK?` 也走了 false（`results/node_items.md` 第 1 节 R5 一列：`[0, 1]` 1 次）。
   - "the agent called a tool for each of the 3 emails after it"：`results/R1/compare_output.txt` 第 8 到 11 行：Z-2、Z-3、Z-4 第 1 轮都是 `tool_call`（`search_faq`、`lookup_order`、`search_faq`），Z-1 没有请求。
4. "In the rounds of the 3rd and the 4th email, `Agent Result` took the email id of the 2nd and of the 3rd email, so the result of the 3rd email was saved under the id of the 2nd, and the result of the 4th under the id of the 3rd."：`results/node_items.md` 第 2 节的表，第 3 轮：`Agent Result` 输出 email_id Z-2，reason 是 Z-3 的；第 4 轮：email_id Z-3，reason 是 Z-4 的。第 2 轮是 Z-2、Z-2 的，没取错。
5. 〔返工 1，审查第 1 轮 P0-1〕
   - `d06257d` 的句子："`Write Log` and `Mark Processed` got the result of their own round from `Triage Result` and carried that wrong id on."
   - 现在的两句：
     - 5a "`Write Log` read the current round's `Triage Result` in all 4 rounds (each time it wrote the reason of the current email, not the one of the round before); the id it wrote with it was right in the rounds of the 1st and the 2nd email, and wrong in the rounds of the 3rd and the 4th, where that result already carried the wrong id."（〔返工 1 补充〕`brief_rework1b.md` 第 1 节：`e556491` 里这一句是 "... (each time it wrote the reason of the current email, not the one of the round before) and wrote the wrong id with it."，单看读成四轮都写了错的编号，改成这一句自己说清楚错的编号只在第 3、4 封那两轮。）
     - 5b "In the rounds of the 1st, 2nd and 4th email, `Mark Processed` marked the id in the current round's `Triage Result` (the 1st, the 2nd and the 3rd email); in the round of the 3rd email that id was the 2nd email's, the same as in the round before, and that row was already `processed`, so no row changed and the record does not show which round's result it read."
   - 为什么改：原句把 `Mark Processed` 也写成"每一轮都取到本轮的"，可 R1 第 3 轮它要标的编号本轮和上一轮都是 Z-2，那一行第 2 轮已经是 `processed`，这一轮没有更新到行，从记录分不出它读的是哪一轮（审查报告 P0-1；`supervisor_check.md` 第 42 到 49 行早就标了这个边界）。
   - 5a 的依据：`results/node_items.md` 第 2 节的表。4 轮里 `Write Log` 那一行的 reason 都是本轮那封的（第 1 轮 pre-check 的字，第 2 轮 Z-2 的，第 3 轮 Z-3 的，第 4 轮 Z-4 的），和本轮 `Triage Result` 的一样；上一轮的 `Triage Result` 的 reason 是上一封的（第 2 轮起分别是 pre-check 的字、Z-2 的、Z-3 的），和它不一样。"the id it wrote with it was right in the rounds of the 1st and the 2nd email, and wrong in the rounds of the 3rd and the 4th, where that result already carried the wrong id"：同一张表 `Write Log` 那一列的 email_id，第 1 轮 Z-1、第 2 轮 Z-2（对），第 3 轮 Z-2、第 4 轮 Z-3（错）；第 3、4 轮本轮 `Triage Result` 的 email_id 也是 Z-2、Z-3，是 `Agent Result` 已经取错的编号（第 4 句）。
   - 5b 的依据：同一张表最后一列。第 1 轮更新了 Z-1，第 2 轮 Z-2，第 4 轮 Z-3，各自等于本轮 `Triage Result` 的 email_id；第 3 轮本轮 `Triage Result` 的 email_id 是 Z-2，第 2 轮的也是 Z-2，输出是空项，没有更新到行（"no row (empty item)"）。"that row was already `processed`"：第 2 轮已经把 Z-2 标成 `processed`；`Mark Processed` 的筛选条件是 `email_id` 等于那个值且 `status` 是 `pending`（导出第 643 到 653 行），所以第 3 轮找不到行。所以 Z-4 一直没有被标（第 6 句）。
6. "In the end the 2nd email had 2 drafts and 2 log rows (its own and the 3rd email's), the 3rd email had the 4th email's draft and log row, and the 4th email had no draft and no log row and was left `pending`; the 1st and 2nd emails' own results were saved under their own ids (`evidence/pairing_fix/results/R1/`, `evidence/pairing_fix/results/node_items.md`)."：`results/R1/compare_output.txt` 第 3 到 7 行的表（Z-1 自己的；Z-2 自己的加 Z-3 的；Z-3 是 Z-4 的；Z-4 没有，`pending`）和第 14 到 31 行的 17 处问题；行本身在 `results/R1/after.json`。
7. "`Agent Error Result` did not run in R1 or in any other run of these tests, before or after the fix."：`results/node_items.md` 第 1 节，`Agent Error Result` 一行在 debug1、R1 到 R7 八次执行里都是 "not run"。
8. "A batch in which the later emails use no tool was not tried, and neither was n8n 3.5.8, the version of the n8n Cloud project this demo was built in."：8 次执行的邮件都来自 `scenarios/` 和 `inbox_20.json`；4 封的几个场景里，Z-2、Z-3、Z-4 在 `answers_4.json` 里都先调工具（`make_inputs.py`）。3.5.8：README 第 145 行 "the n8n project this demo was built in (n8n Cloud, version 3.5.8)"；`evidence/S6/brief_part2c.md` 第 19 行（2026-12-14 用户在设置页上看到的）。简报写的是"跑最终复测的那个版本（3.5.8）"；我手里的记录只有 2026-12-14 看到的版本号，12 月 13 日那天的版本没有记录，所以照第 145 行的说法写，不写成"最终复测用的版本"。这次没有碰 3.5.8。 〔返工 1，审查第 1 轮 P0-5〕句子不改。监工在 `brief_rework1.md` 第 1.4 节更正了简报里那一句：3.5.8 是 2026-12-14 在设置页上看到的版本，最终复测那天的版本没有记录；和这里的写法一致。`acceptance.md` "没测到"里照抄简报的那一句旁边也标了这个更正。
9. 〔返工 1，审查第 1 轮 P0-5〕
   - `d06257d` 的句子："None of the 20 test emails fails the pre-check, so the earlier test runs did not meet this case."
   - 现在的句子："None of the 20 test emails fails the pre-check, so the 5 full test runs over these 20 emails (the start of Known limitations) did not meet this case."
   - 为什么改："the earlier test runs" 包括了没有记录的调试执行，说宽了。收窄成有记录的、跑这 20 封的整轮测试。
   - 依据：`data/demo_inbox.csv` 20 行，正文去掉空白后都不空，最长的按 JavaScript 的长度算是 362 个字符（用 Python 按 UTF-16 数的）；这个文件最后一次改是 2026-12-11 的 `b04f16e`（S1），在下面 5 次整轮之前。"5 full test runs over these 20 emails"：README 第 177 行 "The first 9 come from 5 full test runs over the same 20 demo emails: 3 during development, and 2 for this version"（它在 `evidence/S6/readme_numbers.md` 里有一行）。这 5 次的记录：`evidence/S4/runs.md` 的 #7、#15、#19（2026-12-11），`evidence/S6/runs.md` 的 #2（2026-12-12）、#8（2026-12-13）；5 次都是 20 封（E-001 到 E-020），`Test Settings` 是导出的默认值（only 空，tool = `E-020`，model 空）。`Test Settings` 的三个开关和 `Select Emails` 的代码只能挑邮件、给 `Select Emails` 加上注入工具故障和模型故障的两个标记，不改正文（`01` 里 `Select Emails` 的代码），所以不能让预检不过。这 5 次以外的执行（调优重跑等）这里不下结论。
10. "The fix changed 13 places in the file: `Agent Result` and `Agent Error Result` now read `$('Pre-check').first()`, and `Write Log` and `Mark Processed` read `$('Triage Result').first()`, that is, the first item of the latest run of that node."：`check_pf5.py`、`diff_check.md`；"the first item of the latest run" 的依据同第 1 节第 136 行。
11. "This relies on the loop handling 1 email per round (`Next Email` keeps its default batch size, 1)."：`01` 里 `Next Email`（Split in Batches，版本 3）的参数只有 `{"options": {}}`，没有写 `batchSize`；n8n 3.6.5 的 `SplitInBatchesV3.node.js` 里 `batchSize` 的 `default: 1`（临时容器里只读查看，第 50 到 58 行那一段）。执行记录：8 次执行里，`Next Email` 的 loop 输出每次都是 1 项；从 `Pre-check` 到 `Mark Processed` 的各节点，每次运行的每个输出都不超过 1 项（`results/node_items.md` 第 1 节）。
12. "The fix was tested with a fake model, a local script that answers the model node with fixed replies and fixed tool calls, on a temporary local n8n 3.6.5."：`fake_model.js`（按 email_id 从 `answers_4.json`、`answers_20.json` 取固定的工具调用和最后答复）；临时容器 `n8n-pairing-test`，只绑本机地址（`env.md`）。
13. 〔返工 1，审查第 1 轮 P0-6〕
   - `d06257d` 的句子："4 orders of the 4 fake emails (the order above, the empty email in the middle, the empty email last, and an email over 4000 characters first) each gave every email exactly 1 row in `demo_drafts` and 1 in `demo_run_log` with its own content, and its own `processed` mark."
   - 现在的句子："4 scenarios of the 4 fake emails (A: the order above; B: the empty email 2nd; C: the empty email last; D: the order of A, with the 1st email's body over 4000 characters instead of empty) each gave every email exactly 1 row in `demo_drafts` and 1 in `demo_run_log` with its own content, and its own `processed` mark."
   - 为什么改：A 和 D 的顺序一样（Z-1、Z-2、Z-3、Z-4），D 只是把 Z-1 的正文从空的换成超过 4000 个字符的，所以是四个场景，不是四种顺序。"in the middle" 也改准了：B 里空正文的那封排第 2。
   - 依据：`results/R2/run.json` 到 `results/R5/run.json` 的 `rounds`（这一轮从原始记录补上的，`runs.md`）：R2（A）Z-1 Z-2 Z-3 Z-4；R3（B）Z-2 Z-1 Z-3 Z-4；R4（C）Z-2 Z-3 Z-4 Z-1；R5（D）Z-1 Z-2 Z-3 Z-4。`scenarios/D.json` 里 Z-1 的正文有 4,329 个字符，`scenarios/A.json` 里是空字符串，另外 3 封两边一样（`make_inputs.py`）。"each gave ... its own `processed` mark"：`results/R2/` 到 `results/R5/` 的 `compare_output.txt` 最后两行是 "problems: 0; result: PASS"、"exit code: 0"（这一轮用改过的 `compare.py` 重新生成，`make_compare_outputs.py`，内容和上一轮一样）。`compare.py scenario` 判了些什么，见 `docs/contract.md` 第 11 节 "The test" 和 `compare.py` 开头的说明；故意做坏的样本都让它按预期退出（`results/bad_samples/outputs.txt`，现在 27 个情况，0 个不符合预期）。
14. "The 20 test emails, run with the fake model before and after the fix, wrote the same rows apart from ids, times and durations."：R6（修之前）、R7（修之后）；`results/PF4/compare_output.txt`：三张表各 20 行对 20 行，0 处不同，退出 0。比的时候去掉的列：草稿的 `run_id`、`created_at`，`draft_id` 换成占位（它里面带 run_id）；日志的 `run_id`、`logged_at`、`duration_ms`；收件表的 `run_id`（`compare.py` 的 `pf4`）。
15. "`evidence/pairing_fix/acceptance.md` lists each check and where its files are."：`acceptance.md`。
16. "The final full run with the real model (December 13, 2026) ran before this fix and was not run again; the test numbers in this README are from the version before the fix."：最终复测是 `evidence/S6/runs.md` 第 38 行的 #8（2026-12-13）。这次没有连真模型（`env.md`，`writes.md`）。README 的测试数字和四个生成块没有改（`git diff main -- README.md` 只有第 136、138、195 行和新加的第 196 行；`check_readme.py` 核对四个生成块，退出 0，见 `checks.md`）。
17. "The file of `01 Triage & Draft` in `workflows/` is now the December 14, 2026 export with these 13 places changed directly in the file: it is not an export from n8n, and it has not been run with the real model."：`check_pf5.py`：新文件就是 `main` 的文件做了这 13 处替换；`main` 的文件是 2026-12-14 改布局以后的导出（`evidence/S6/layout.md` 第 5 节）。"has not been run with the real model"：改完以后的文件今天才有，只在临时 n8n 里导入成测试副本，跑的是假模型（`test_copy_check.md`、`runs.md`）。
18. "The sticky notes `Note Core`, `Note Output` and `Note Log` still say that the result is found through the item link; they were not changed."：这三张便签的原文里有 "Write Log through the item link back to Triage Result"（`Note Core`）、"keeps the item link back to Triage Result, because Write Log and Mark Processed look up each email's result through it"（`Note Output`）、"each email's result from Triage Result through the item link"（`Note Log`）。便签没改：`check_pf5.py`，替换以后的字节和新文件一样，这 13 处都不在便签里。
19. "`docs/contract.md` section 11 requires this test to be run again, and passed, before any change to `01 Triage & Draft` is merged."：合同新加的第 11 节（本文件第 6 节）。

## 5. docs/contract.md 第 1 节（第 19 行）的三句

简报补充 1 第 2 节定的，选 (a)，最小改动，第 7 行不动。

**(i)**

旧：

```
Each email's Triage result reaches them from the core segment's node `Triage Result`: the draft node gets it as its input, and the log node reads it through n8n's item link (paired item) back to `Triage Result`.
```

新：

```
Each email's Triage result reaches them from the core segment's node `Triage Result`: the draft node gets it as its input, and the log node reads the first item of the latest run of `Triage Result` (`$('Triage Result').first()`), which is the current email's result because the loop carries 1 email per round.
```

依据："reads the first item of the latest run of `Triage Result` (`$('Triage Result').first()`)"：同第 1 节第 136 行。"the loop carries 1 email per round"：同第 4 节第 11 句（`Next Email` 没写 `batchSize`，默认是 1；8 次执行里 `Next Email` 的 loop 输出每次 1 项，`Pre-check` 到 `Mark Processed` 每次运行每个输出不超过 1 项，`results/node_items.md` 第 1 节）。合同第 12 行本来就写着输入段 "one email at a time"。

**(ii)**

旧（`main`）：

```
Swapping the output (for example to saving a draft in a mailbox) has to consume the Triage result and keep the item link back to `Triage Result`, because the log node (and the input segment's last step) look up each email's result through it.
```

`d06257d`：

```
Swapping the output (for example to saving a draft in a mailbox) has to consume the Triage result.
```

现在（〔返工 1，审查第 1 轮 P0-2〕；〔返工 2，审查第 2 轮 P0-1〕句尾又改了一次）：

```
Swapping the output (for example to saving a draft in a mailbox) has to consume the Triage result and pass on 1 item for each email, as the draft node does: that item triggers the log node, and the item the log node passes on triggers the input segment's last step.
```

依据：同第 1 节第 136 行最后一句（连线 `Triage Result` → `Write Draft` → `Write Log` → `Mark Processed`，导出第 986 到 1018 行；R1 到 R7 里 `Write Draft` 每次运行交出 1 项，`results/node_items.md` 第 1 节）。"the log node" 是 `Write Log`，"the input segment's last step" 是 `Mark Processed`（合同第 1 节前面几句：输入段是唯一读写 `demo_inbox` 的段）。`d06257d` 把 item link 的部分删了，没有补上"要往下交 1 项"这个条件，说宽了。这是照文件推的，换输出没有做过，也没有测过。返工 1 写的是 "because the log node and the input segment's last step run on what it passes on"，和 README 那一句同样的问题，这次同样改。

**(iii)**

旧（`main`）：

```
With `Start Run` kept and the item link kept, the core and log segments do not change.
```

`d06257d`：

```
With `Start Run` kept, the core and log segments do not change.
```

现在（〔返工 1，审查第 1 轮 P0-2〕）：

```
With `Start Run` kept, the emails still reaching the core through `Next Email` 1 per round, and the new output step passing on 1 item for each email, the core and log segments do not change.
```

依据：同第 1 节第 138 行（`Next Email` 的循环输出接 `Pre-check`，导出第 888 到 905 行；`Next Email` 没写批量大小，默认 1；新的输出步骤每封交 1 项，同 (ii)）。这是照文件推的，换输入、换输出都没有做过，也没有测过。

**合同里有没有别的同类句子。** 用 Python 把合同按句拆开，找带这些词的句子：`item link`、`paired`、`.item`、`.first(`、`$('`、"look up each"、"each email's result"、"current email"、"through it"、"reads it from"、"matches results"、"reaches them"，以及 `Agent Result`、`Agent Error Result`、`Mark Processed`、`Write Log`、"last step"、"log node"、"draft node"、`Next Email`、"one email at a time"、"per round"、"batch"。命中的句子里，讲 item link 或"怎样找到当前这封"的只有第 19 行这三句。别的命中：第 12 行（输入段 "one email at a time"，仍然成立）；第 19 行另外两句（输入段按 `email_id` 对回收件表；run id 直接从 `Start Run` 读，仍然成立）；第 133、155、453 行（评分，和这次无关）；第 436、438 行（`Agent Result`、`Agent Error Result` 怎样判断和写出错，这次的改动不碰这些逻辑）；第 492 行（`03 Draft Review` 里的 `Write Log`，是另一个工作流）。所以没有别的要改的句子。

`python3 scripts/check_data.py` 改完以后退出 0（`checks.md`）。〔返工 1〕(ii)、(iii) 再改以后也退出 0，退出码没变（`checks.md`）。

## 6. docs/contract.md 新加的第 11 节

原来没有这一节，逐句列依据。

1. 标题 "## 11. Pairing regression test (added January 1, 2027)"：日期同第 3 节第 2 对。
2. "Inside the loop of `01 Triage & Draft`, `Agent Result` and `Agent Error Result` read the current email from `$('Pre-check').first()`, and `Write Log` and `Mark Processed` read the current result from `$('Triage Result').first()`: the first item of the latest run of that node."：同第 4 节第 10 句。
3. "This is right only while the loop carries 1 email per round (section 1)."：`.first()` 取的是最近一次运行的第一项，一轮多于一封时，第二封以后取到的仍是第一项（第 1 节 `workflow-data-proxy.js` 第 1236 到 1250 行）；"section 1" 指 (i) 改过的那一句。一轮多封的情况没有测过。
4. "Until January 1, 2027 these 4 nodes used n8n's item link (`.item`) instead, and in a test batch whose 1st email failed the pre-check some results were saved under the wrong email (README, Known limitations)."：第 4 节第 2 到 6 句。
5. "**The test.** A test copy of the changed `01 Triage & Draft` runs on a temporary n8n that has the demo tables."：`RERUN.md`；这次的做法在 `env.md`。
6. "The copy differs from the workflow only in its name and in the credential of `Claude Model`, which points at a local fake model, `evidence/pairing_fix/fake_model.js`."：`make_test_copy.py`，`test_copy_check.md` 第 8、28 行（别的差别 0 处）。
7. "The fake model answers each email with the fixed tool calls and the fixed final answer that `evidence/pairing_fix/answers_4.json` gives for it."：`fake_model.js`、`answers_4.json`。
8. "Scenario A (`evidence/pairing_fix/scenarios/A.json`) puts 4 fake emails into `demo_inbox` in this order: `Z-1`, whose body is empty, so that it fails the pre-check, and then `Z-2`, `Z-3` and `Z-4`, for each of which the agent calls a tool."：`scenarios/A.json`；`answers_4.json`；`pf_n8n.py run` 把场景的邮件按顺序写进 `demo_inbox`（`results/R2/before.json`）。
9. 〔返工 1，审查第 1 轮 P2-1 和 P1-1〕
   - `d06257d` 的句子："The test passes when `evidence/pairing_fix/compare.py` exits 0 for the run."
   - 现在的句子："The test passes when `evidence/pairing_fix/compare.py scenario <run folder> --scenario evidence/pairing_fix/scenarios/A.json` exits 0."
   - 依据：`compare.py` 的 `scenario` 模式现在必须给 `--scenario`，不给就打出用法、退出 2（`compare.py` 的 `main`，第 423 行起）；不再从 `run.json` 里找场景文件。退出码：0 通过，1 有问题，2 用错。
10. 〔返工 1，审查第 1 轮 P0-3、P1-1〕
   - `d06257d` 的句子："It checks that each of the 4 emails has exactly 1 row in `demo_drafts` and 1 row in `demo_run_log`, each with that email's own content, that its `demo_inbox` row is `processed` with the run id of this run, that there are no other rows, and that the requests the fake model received match `answers_4.json`."
   - 现在的句子："It checks that the execution ended with status `success`; that before the run `demo_inbox` held exactly the rows of `A.json` and the other 2 tables were empty, and that the loop took the emails in their `received_at` order; that each of the 4 emails has exactly 1 row in `demo_drafts` and 1 row in `demo_run_log`, each with that email's own content; that these rows and the email's `demo_inbox` row carry the run id that `Start Run` put out in this execution, and that the `demo_inbox` row is `processed`, with the columns of its row in `A.json`; that there are no other rows; and that the requests the fake model received, and the runs of `Claude Model`, `lookup_order` and `search_faq`, match `answers_4.json`."
   - 依据，逐项对 `compare.py` 的 `scenario`（第 185 行起；开头的说明第 34 到 47 行列了带标记的几项；〔返工 1 补充〕行号是加了 `[row-columns]` 以后的）：
     - "ended with status `success`"：`[run-status]`，第 207 行。
     - "before the run `demo_inbox` held exactly the rows of `A.json`"：`[before-inbox]`，第 214 行，逐行逐列比；原有的一项（第 205 行）比 email_id、`pending`、`run_id` 空。"the other 2 tables were empty"：第 202 行。
     - "the loop took the emails in their `received_at` order"：`[rounds]`，第 210、212 行：`run.json` 的 `rounds`（每一轮 `Pre-check` 收到的 email_id，`pf_n8n.py` 从原始记录取）要等于场景的邮件按 `received_at`、再按 `email_id` 排的顺序。
     - "1 row in `demo_drafts` and 1 row in `demo_run_log`, each with that email's own content"：第 240 到 265 行。
     - "carry the run id that `Start Run` put out in this execution"：`[run-id]`，第 222、248、258 行：`run.json` 的 `start_run_id`（`Start Run` 那次运行输出的 run_id，`pf_n8n.py` 从原始记录取）不能缺、不能空，草稿行和日志行的 `run_id` 要等于它，`draft_id` 要以它开头；收件行的 `run_id` 也要等于它（第 272 行）。原有的"三张表只带 1 个 run_id"（第 219 行）留着。
     - "the `demo_inbox` row is `processed`, with the columns of its row in `A.json`"：第 272 行（`processed`）、`[inbox-columns]` 第 279 行（列的集合和场景那一行一样）；另外第 276 行查 `status`、`run_id` 以外的列没变。
     - "there are no other rows"：第 284 行。
     - "the requests the fake model received ... match `answers_4.json`"：第 289 到 318 行。"the runs of `Claude Model`, `lookup_order` and `search_faq`"：`[node-runs]`，第 330 到 336 行：从答案表推出应有的次数（每封过了预检的邮件，`Claude Model` 有工具调用时 2 次、没有时 1 次；每个工具调用，那个工具 1 次），和 `run.json` 的 `node_runs` 比；假模型收到的请求数也要等于 `Claude Model` 的次数。`run.json` 里缺了 `node_runs`、`rounds`、`start_run_id`、`execution_status` 任何一个都算不通过（第 207、210、222、330 行）。
     - 〔返工 1 补充〕`brief_rework1b.md` 第 3 节：另加 `[row-columns]`（第 252、262 行），草稿行、日志行的列要正好是这张表该有的列（合同第 6.5 节和第 4 节，`compare.py` 的 `DRAFT_COLUMNS`、`LOG_COLUMNS`，和 `pf_n8n.py` 建表用的列一样），多一列、少一列都报。照补充的说法，合同这一句没有为它加话，`compare.py` 开头的说明加了一行。
     - 每一项都有让它不通过的坏样本（有的样本同时报了别的项，哪份报了哪几项见 `outputs.txt`）（`make_bad_samples.py`，`results/bad_samples/outputs.txt`；`[row-columns]` 是 X1、X2 两份）。
11. "**The rule.** Every change to `01 Triage & Draft` must run scenario A again on the changed workflow, and the change is merged only after the test passes."：用户的任务书和简报第 6 节 PF-7、第 7 节第 4 点。
12. "**Where the steps are.** `evidence/pairing_fix/RERUN.md` gives the steps from a fresh start."：`RERUN.md`。
13. "The scripts, the scenario files and the answer tables are in `evidence/pairing_fix/`, and the runs of January 1, 2027 are listed in `evidence/pairing_fix/runs.md`."：目录本身；`runs.md`。

## 7. README 里别的讲文件来历、item link 的句子（简报第 7 节第 6 点）

用 Python 把 README 按句拆开，找带 `export`、`byte for byte`、`tested`、`item link` 的句子（不分大小写）。除了上面改过的，逐句看过：

- 第 66 行 "... `Test Settings`, empty in the export, ..."：`Test Settings` 这次没动，仍然成立。
- 第 67 行 "`scripts/check_prompt.py` checks that they are byte for byte the ones in `01 Triage & Draft`."：提示词没动，`check_prompt.py` 退出 0（`checks.md`）。
- 第 135、136、139 行 "This swap has not been built or tested."：仍然成立。
- 第 163 行 "`tool_fault_email_ids` is exported as `E-020`, ..."：`Test Settings` 没动，仍然成立。
- 第 192 行 "**Not tested.** ..."：讲的是测试集没覆盖的内容，和这次无关。
- 第 194 行 "... the text that the export and `docs/contract.md` section 10 give ..."：讲的是 `03`，没动。
- Import 一节（第 145 行起）：讲的是以前几个版本怎么导入、2026-12-14 试导入的经过，当作历史记录仍然成立，照简报不改。这次在临时 n8n 里建表和导入用的是 API，不是那一节写的界面步骤（`env.md`、`writes.md`）。

没有别的不成立的句子。
