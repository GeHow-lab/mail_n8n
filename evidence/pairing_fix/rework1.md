# pairing_fix 返工 1（审查第 1 轮）

〔返工 2 加的一行〕这是返工 1 交付时的记录：正文讲的"现在"、行号和 `checks.md` 都是那时候的。正文只更正了两处当时就写错的（第 92、218 行，标了〔返工 2 更正〕），别的没有再改。之后改了的句子和脚本见 `rework2.md`。

- 执行者：模型 Opus 5.5（`claude-opus-5-5`），推理强度 xhigh（取自派活信息：model=claude-opus-5-5，effort=xhigh）。
- 开始：2027-01-01T13:52:21Z（`date -u`）。
- 结束：2027-01-01T14:24:52Z（`date -u`，演练和记录做完、最后一次提交之前取的）。
- 依据：审查报告 `reviews/pairing_fix_r1.md`（提交 `0e6bdf3`），返工说明 `brief_rework1.md`（提交 `f7103be`）。先读了报告全文，再读返工说明。
- 这一轮没改 `workflows/`（`check_pf5.py` 退出 0，`git status` 里 `workflows/`、`scripts/`、`data/`、`prompts/`、`reviews/` 没有改动），没有重跑 R1 到 R7，没有连真模型，没有调任何 n8n 连接器的工具。

下面的 "README 第 N 行"、"合同第 N 行" 指这一轮改完以后的行号。各项检查的退出码在 `checks.md`（这一轮重新生成的）；这里写的是我跑出来的码。

## 0. 报告和返工说明不一样的地方（照返工说明做的）

1. P0-1：报告说"合同第 11 节如果补述 R1，也按这个范围写"。返工说明第 1.1 节定的是合同不抄 R1 的细节，留概述加指向 README。照返工说明：合同第 11 节没有补 R1 的细节；概述那一句（第 508 行 "Until January 1, 2027 these 4 nodes used n8n's item link (`.item`) instead, and in a test batch whose 1st email failed the pre-check some results were saved under the wrong email (README, Known limitations)."）核过，仍然成立（R1：`results/R1/compare_output.txt`，Z-3 的结果存在 Z-2 名下、Z-4 的存在 Z-3 名下）。
2. P0-3：报告说可以留"演示批次号或一致脱敏的代号"。返工说明第 2.1 节要 `run.json` 记 `start_run_id`。照返工说明记的是 `Start Run` 输出的演示批次号原样（形如 `R-<时间>-<8 位十六进制>`，是工作流自己生成的假批次号，三张表里本来就有，不是实例或账号的信息）。
3. P1-3：报告说"用语法有效的引号或交互输入代替裸尖括号"，并要"旧状态文件已存在时、从零到场景 A 退出 0 的记录"。返工说明第 3 节要每个新实例一个新的 `PF_STATE`、旧状态留着但不能再用，并从零演练。照返工说明：设置值放进一个 `settings.env`，命令块从环境变量读，命令里不再有尖括号；演练时旧的 `.local/pairing_fix/state.json` 留在原处，新实例用新的 `PF_STATE`（第 5 节）。
4. P2-1：报告给了两种改法（固定五段的边界，或引用只读的批准记录）。返工说明第 4 节定了读 `brief_rework1.md` 第 6 节。照返工说明。

## 1. 逐条处理

### P0-1（R1 第 3 轮 `Mark Processed` 读的是哪一轮，分不出来）

- 改了什么：
  - README 第 196 行，原来一句 "`Write Log` and `Mark Processed` got the result of their own round from `Triage Result` and carried that wrong id on." 拆成两句，分开写 `Write Log`（4 轮都读本轮的，依据是 reason）和 `Mark Processed`（第 1、2、4 轮更新到本轮的编号；第 3 轮没有更新到行，记录分不出读的是哪一轮）。
  - `evidence/S6/readme_numbers.md` 第 196 行那一行：原文换成新的一行，出处补了 "all 4 rounds"、"the 1st, 2nd and 4th email" 等。
  - `acceptance.md` 第 33 行："`Write Log`、`Mark Processed` 每一轮取到的都是本轮的 `Triage Result`" 改成分开写。
  - `readme_changes.md` 第 4 节第 5 句：列了 `d06257d` 的句子、现在的两句（5a、5b）和依据。
- 依据：`results/node_items.md` 第 2 节的表（每轮 `Write Log` 那一行的 reason、`Mark Processed` 更新到的行）；导出第 643 到 653 行（`Mark Processed` 按 `email_id` 和 `status = pending` 筛选）。
- 检查：`check_readme.py` 0，`check_part2_sentences.py` 0。

### P0-2（Adapting 的两句和合同第 1 节的一句说宽了）

- 改了什么：
  - README 第 136 行：写准 `Write Log` 读的是结果、`Mark Processed` 读的是 `email_id`；加上 "The new step must still pass on 1 item for each email, as `Write Draft` does, because `Write Log` and `Mark Processed` run on what it passes on."。"This swap has not been built or tested." 留着。
  - README 第 138 行：和 `Start Run` 并列写上另外两个条件（邮件仍经 `Next Email` 每轮 1 封；新的草稿步骤每封交 1 项）。
  - 合同第 19 行的两句（"Swapping the output … has to consume the Triage result."、"With `Start Run` kept, the core and log segments do not change."）照同样的范围改。第 19 行别的句子没动。
  - `readme_changes.md` 第 1 节：两行都列了 `main`、`d06257d`、现在三样；依据里 "没有别的节点名"（不对，还读 `Start Run`）、"只剩 `Start Run`"（说宽了）改对了。第 5 节 (ii)、(iii) 同步。
  - `readme_numbers.md`：README 第 136、138 行现在带数字，各加了一行。
- 依据：导出的连线（第 888 到 905 行 `Next Email` 的循环输出接 `Pre-check`；第 986 到 1029 行 `Triage Result` → `Write Draft` → `Write Log` → `Mark Processed` → `Next Email`）；`Next Email` 的参数只有 `{"options": {}}`（第 209 到 211 行）；`Write Log` 的参数只读 `Start Run.first`、`Triage Result.first`，没有 `$json`、`$input`（用 Python 列出来的，`readme_changes.md` 第 1 节"怎么查的"）；`Mark Processed` 第 647 行读 `email_id`、第 660 行读批次号；R1 到 R7 里 `Write Draft`、`Next Email` 循环输出每次 1 项（`results/node_items.md` 第 1 节）。
- 这三个条件是照文件推的，换输入、换输出没有做过，也没有测过；句子里照实写了（README 第 135、136 行的 "This swap has not been built or tested."），`acceptance.md` "没测到" 第 72 行也写了。
- 检查：`check_readme.py` 0，`check_data.py` 0（改之前、改之后都是 0，退出码没变），`check_part2_sentences.py` 0。

### P0-3（合同说查"本次批次号"，脚本只查行之间相等）

- 改了什么：
  - `pf_n8n.py`：新加 `run_facts`，从原始执行记录取 `start_run_id`（`Start Run` 唯一一次运行唯一一项的 `run_id`）和 `rounds`（`Pre-check` 每次运行经来源 `Next Email` 收到的 email_id）；`run` 子命令把它们写进 `run.json`；新加 `backfill-run-facts` 子命令，用同一段代码给旧的 `run.json` 补上。
  - `results/R1/` 到 `results/R7/` 的 `run.json`：用 `backfill-run-facts` 从 `.local/pairing_fix/executions/` 的原始记录补了这两项，`git diff` 只有加的行（debug1 没补）。`runs.md` 表下面记了这件事。
  - `compare.py scenario`：`[run-id]` 一项，`start_run_id` 不能缺、不能空，草稿行和日志行的 `run_id` 要等于它、`draft_id` 要以它开头，收件行的 `run_id` 也要等于它；`[inbox-columns]` 一项，收件行的列集合要和场景文件那一行一样。
  - 合同第 11 节 "The test"（第 510 行）照脚本实际查的改写（第 2.5 节）。
- 坏样本（`make_bad_samples.py`，`results/bad_samples/outputs.txt`）：S1 批次号全换成空（退出 1，`[run-id]`）、S2 整批换成别的非空批次号（退出 1，`[run-id]`）、S3 收件行删掉 `subject` 列（退出 1，`[inbox-columns]`）；R2 到 R5 各对自己的场景退出 0。
- 检查：`make_bad_samples.py` 0（25 个情况，0 个不符合预期；补充以后 27 个，见第 7 节），`make_compare_outputs.py --check` 0。

### P0-4（`env.md` 说每次都跑了两种工具）

- 改了什么：`env.md` 第 49 行 "Seen in every execution" 改成 "Seen in R1 to R7"，并加一句：调试那一次 debug1（只有 Z-3）只跑了 `lookup_order`，`search_faq` 0 次。
- 依据：`runs.md` "runs per node" 一列：R1 到 R5 `lookup_order` 1、`search_faq` 2，R6、R7 各 12、12；debug1 只有 `lookup_order` 1。
- 检查：无脚本检查；逐次和节点计数对过（用 Python 读 `results/*/run.json` 的 `node_runs`）。

### P0-5（以前的测试范围、3.5.8）

- 改了什么：
  - README 第 196 行："so the earlier test runs did not meet this case" 收窄成 "so the 5 full test runs over these 20 emails (the start of Known limitations) did not meet this case"。
  - `acceptance.md` 第 56 行：照抄的 "别的 n8n 版本（最终复测跑在 n8n Cloud 3.5.8 上）" 旁边标了监工的更正；我原来补的那一段（第 61 行）留着。
  - `readme_numbers.md` 那一行、`readme_changes.md` 第 4 节第 8、9 句同步。
- 依据："5 full test runs" 是 README 第 177 行原有的说法（`readme_numbers.md` 里有它的一行）；记录是 `evidence/S4/runs.md` 的 #7、#15、#19 和 `evidence/S6/runs.md` 的 #2、#8，5 次都是 E-001 到 E-020，`Test Settings` 是导出的默认值；`Select Emails` 的代码只挑邮件、加两个注入标记，不改正文；`data/demo_inbox.csv` 最后一次改在这 5 次之前（`b04f16e`，2026-12-11），20 封的正文去掉空白都不空、最长 362 个字符。
- 检查：`check_readme.py` 0，`check_part2_sentences.py` 0。

### P0-6（四个场景，不是四种顺序）

- 改了什么：README 第 196 行 "4 orders of the 4 fake emails (…)" 改成 "4 scenarios of the 4 fake emails (A: the order above; B: the empty email 2nd; C: the empty email last; D: the order of A, with the 1st email's body over 4000 characters instead of empty)"。`readme_numbers.md` 那一行、`readme_changes.md` 第 4 节第 13 句同步。
- 依据：`results/R2/` 到 `results/R5/` 的 `run.json` 里的 `rounds`（A、D 都是 Z-1 Z-2 Z-3 Z-4，B 是 Z-2 Z-1 Z-3 Z-4，C 是 Z-2 Z-3 Z-4 Z-1）；`scenarios/A.json` 和 `scenarios/D.json` 只差 Z-1 的 `body`（空字符串和 4,329 个字符），用 Python 逐列比的。
- 检查：`check_readme.py` 0。

### P1-1（比对脚本能用错顺序的记录通过场景 A）

- 改了什么（`compare.py scenario`）：
  - `--scenario` 必须给，不给就退出 2；不再从 `run.json` 里找场景。
  - 新加 `[run-status]`（执行状态要是 `success`）、`[rounds]`（`Pre-check` 每轮收到的邮件要等于场景按 `received_at`、再按 `email_id` 排的顺序）、`[before-inbox]`（跑之前的收件表逐行逐列等于场景文件）、`[node-runs]`（`lookup_order`、`search_faq`、`Claude Model` 的次数等于从答案表推出来的，请求数等于 `Claude Model` 的次数）。`run.json` 缺哪一项都算不通过。
  - `RERUN.md` 里的比对命令都带 `--scenario`。
- 坏样本：S4 把 R3、R4 当成 A 判（都退出 1，`[rounds]`、`[before-inbox]` 等）；S5 跑之前 Z-2 的正文改了一个词（退出 1，`[before-inbox]`）；S6 `run.json` 分别删掉 `execution_status`、`rounds`、`node_runs`（都退出 1）；S7 `search_faq` 次数改成 0（退出 1，`[node-runs]`）。R1 仍退出 1，问题行里没有一行以新加的几个标记开头（R1 是因为真的配错才不通过）；R2 到 R5 各对自己的场景退出 0。
- 检查：`make_bad_samples.py` 0，`make_compare_outputs.py --check` 0（R1 到 R5、PF4 的 `compare_output.txt` 用改过的脚本重新生成，内容和上一轮逐字相同）。

### P1-2（pf4 会漏掉豁免以外的差异）

- 改了什么（`compare.py pf4`）：比归一化以后的整行，两边的列集合要一样（缺一列和那一列是空值分开报）；两次的执行状态都要是 `success`；两次跑之前的收件表都要逐行逐列等于 `scenarios/inbox_20.json`；三张表各 20 行、20 个编号各一次。
- 坏样本：P1 R7 的一行草稿多一列 `note`，值是 null（退出 1，报 "column note is only in the second run"）；P2 R7 的一行收件行同样多一列 `note: null`（退出 1）；P3 两边都删掉 E-005 的草稿、日志、收件三行（退出 1，报每张表 19 行）。R6 对 R7 原样退出 0；R7 只改 `created_at`、`logged_at`、`duration_ms` 的对照退出 0。
- 检查：`make_bad_samples.py` 0；`results/PF4/compare_output.txt` 重新生成，退出 0，内容不变。

### P1-3（重跑说明对复跑状态交代不全）

- 改了什么：`RERUN.md` 重写。设置值放进 `settings.env`（模板在第 1 节，`PF_STATE` 每个新实例一个新路径，说明了旧状态为什么要留着但不能再用）；第 1 到 8 块开头读 `PF_SETTINGS` 指的那份文件，第 9 块（清理）不读设置〔返工 2 更正：原来写的是"每个命令块开头读 `PF_SETTINGS` 指的那份文件"〕；命令里不再有尖括号；清理一块删之前核对容器、数据卷的名字和标签。新加 `rerun_blocks.py`：`list` 列出命令块，`check` 对每块跑 `zsh -n`，`run N --log 文件` 用 `zsh -e` 原样执行第 N 块。
- 检查：`rerun_blocks.py check` 0（9 块，`zsh -n` 都是 0）。从零演练的结果在第 5 节。

### P2-1（S6 旧检查的改动范围可以被扩大）

- 改了什么：见第 3 节。
- 检查：`check_part2_sentences.py` 0；`test_check_part2.py` 0（4 个情况：原样 0，README 改一个词 1，`brief_rework1.md` 第 6 节的新句改一个词 1，审查者的样本 1；`results/check_part2_negative.txt`）。

## 2. 比对脚本这一节的其他改动（返工说明第 2.4、2.5 节）

- `make_bad_samples.py` 重写：样本都在临时文件夹里做，做完删掉；不改 `results/R*`。输出在 `results/bad_samples/outputs.txt`（临时路径写成 `<tmp>`）。`d06257d` 的 5 个样本文件夹留在仓库里，现在不读也不写（文件开头写了）。
- 新加 `make_compare_outputs.py`：用现在的 `compare.py` 重新生成 R1 到 R5 和 PF4 的 `compare_output.txt`，`--check` 只比不写。
- 合同第 11 节 "The test" 和 `acceptance.md`（PF-2、PF-3、PF-4 三行，第 0 节保证的第 1 到 3 点）照脚本实际查的写。

## 3. `evidence/S6/check_part2_sentences.py` 的改动（单独报告）

- 改了什么：(B) 项原来从 `evidence/pairing_fix/readme_changes.md` 第 2 节读五对新旧句，现在从 `evidence/pairing_fix/brief_rework1.md` 第 6 节读（从 "\n## 6." 到文件末尾，要正好 10 个代码块，每段旧句在原来的行里正好出现 1 次，按顺序替换）。说明文字和出错信息跟着改。别的 18 项没动。
- 为什么：审查 P2-1，只把 `readme_changes.md` 第 1 对的旧句扩大、同时改 README，原来的检查会放过。`brief_rework1.md` 是监工的文件，执行者不改。
- `readme_changes.md` 第 2 节加了一句：检查读的是 `brief_rework1.md` 第 6 节，这里的五对是给人看的，两边逐字相同。比对办法：用 Python 分别取两个文件那一节的代码块，10 对 10，逐块相等（True）。
- `test_check_part2.py` 改写，4 个情况见上面 P2-1。
- 检查：`check_part2_sentences.py` 0（(B) 整行相等，第 195 行；19 个代码块；0 个问题）；`test_check_part2.py` 0。

## 4. 逐句核对量词和数字（返工说明第 1.6 节）

范围：README 第 136、138、195、196 行，合同第 19 行和第 11 节，`env.md`，`acceptance.md` 里带 each、all、every、only、any、none、no、每、都、所有 或数字的句子。README 和合同的句子用 Python 按句拆开再挑出来（57 句），`env.md`、`acceptance.md` 逐行看。结果：

**README 第 136、138 行**（3 句）："reads each email's result"、"1 item for each email"、"1 per round"：这一轮改的，依据见 P0-2 和 `readme_changes.md` 第 1 节。对得上。

**README 第 195 行**（16 句带数字或量词）：逐字是 `brief_rework1.md` 第 6 节批准的句子（`check_part2_sentences.py` 0）。依据在 `readme_changes.md` 第 3 节，审查报告第 97 行也独立核过。我抽对了这几处：
- "3 kinds of change"：编辑器保存、改布局、直接在文件上替换 13 处（`evidence/S6/reexport.md`、`evidence/S6/layout.md`、`check_pf5.py`）。
- "in 3 ways only"、"lists every difference"：`evidence/S6/reexport.md` 第 2 节。
- "the 5 sticky notes were moved up by 96 and made 96 taller"、"no other node was moved"、"the 10 nodes ... by 180"、"the 2 sticky notes ... 180 taller"、"the 4 reset nodes"、"4 sticky notes"、"node positions and the height of sticky notes only"：`evidence/S6/layout.md` 第 5 到 11 行、第 34 到 167 行。
- "in 13 places"：`check_pf5.py`。"every parameter value are the same" 前面有 "Apart from the changes named in this item"，13 处在其中（`readme_changes.md` 第 3 节）。
- "test copies ... before and after the third change, were run with a fake model"：R1、R6（修之前），R2 到 R5、R7（修之后）。
- "So no file in `workflows/` is byte for byte what the connector returns."：`sanitize_export.py` 会去掉一些字段（`readme_changes.md` 第 3 节），`01` 现在又多了 13 处直接替换。
- 结论：对得上，没有要改的。

**README 第 196 行**（19 句带数字或量词）：
- 第 1 句 "4 nodes"：`check_pf5.py`，`.item` 在 4 个节点里（1、1、10、1 处）。对得上。
- 第 2 句 "4 fake emails"、"the 1st email"、"4000 characters"、"each of the 3 emails after it"：`scenarios/A.json`；`Pre-check` 的代码；`results/R1/compare_output.txt` 第 8 到 11 行（Z-2、Z-3、Z-4 第 1 轮都是工具调用）。对得上。
- 第 3 句 "the 3rd and the 4th"、"the 2nd and ... the 3rd"：`results/node_items.md` 第 2 节第 3、4 轮。对得上。
- 第 4 句 "all 4 rounds"、第 5 句 "the 1st, 2nd and 4th email"、"the 3rd email"：P0-1 改的，对得上。第 4 句后半 "wrote the wrong id with it" 单看读成四轮都写错，这里当时没看出来，补充里改了（第 7 节第 1 条）。
- 第 6 句 "2 drafts and 2 log rows"：`results/R1/compare_output.txt` 第 3 到 7 行。对得上。
- 第 7 句 "did not run in R1 or in any other run of these tests"：debug1、R1 到 R7 八次里都是 "not run"（`results/node_items.md` 第 1 节）。演练的执行也核了，见第 5 节。
- 第 8 句 "was not tried"、"n8n 3.5.8"：P0-5，对得上。
- 第 9 句 "None of the 20 test emails"、"the 5 full test runs"：P0-5 改的，对得上。
- 第 10 句 "13 places"：`check_pf5.py`。对得上。
- 第 11 句 "1 email per round"、"batch size, 1"：`Next Email` 没写 `batchSize`，默认 1；`results/node_items.md` 第 1 节每次 1 项。对得上。
- 第 12 句 "n8n 3.6.5"、"4 scenarios"、"every email exactly 1 row"、"each gave"：P0-6 改的；R2 到 R5 的 `compare_output.txt` 都是 "problems: 0"。对得上。
- 第 13 句 "The 20 test emails ... wrote the same rows apart from ids, times and durations"：`results/PF4/compare_output.txt`，去掉的列是 `run_id`、`draft_id` 里的批次号、`created_at`、`logged_at`、`duration_ms`。对得上。
- 第 14 句 "lists each check"：`acceptance.md` 列了 PF-1 到 PF-7 和第 0 节的 5 点，每项指到文件。对得上。
- 第 15 句 "December 13, 2026"、"the test numbers in this README are from the version before the fix"：`evidence/S6/runs.md` #8；README 的测试数字和生成块没改（`check_readme.py` 0）。对得上。
- 第 16 句 "December 14, 2026"、"13 places"、"has not been run with the real model"：`evidence/S6/layout.md` 第 5 节；`check_pf5.py`；这次没有连真模型（`env.md`、`writes.md`）。对得上。
- 第 17 句 "still say"：三张便签原文（`readme_changes.md` 第 4 节第 18 句）。对得上。
- 第 18 句 "section 11"、"before any change ... is merged"：合同第 512 行 "Every change to `01 Triage & Draft` must run scenario A again ..., and the change is merged only after the test passes."。对得上。

**合同第 19 行**（7 句）：
- "Only the input segment reads or updates `demo_inbox`"、"Only the output segment writes `demo_drafts`, and only the log segment writes `demo_run_log`"（没改的句子）：`01` 里读写这三张表的节点只有 `Read Pending Emails`（读 `demo_inbox`）、`Mark Processed`（更新 `demo_inbox`）、`Write Draft`（`demo_drafts`）、`Write Log`（`demo_run_log`），便签把前两个划在输入段。第 1 节讲的是 `01` 这条流水线；`02` 的重置也写 `demo_inbox`，不在这一节的范围里。对得上。
- "made once per execution by ... `Start Run`"（没改）：`Start Run` 每次执行运行 1 次（R1 到 R7 的 `run.json` 里 `node_runs` 的 `Start Run` 都是 1；`start_run_id` 各 1 个）。对得上。
- "Each email's Triage result reaches them ..."、"1 email per round"：`readme_changes.md` 第 5 节 (i)。对得上。
- (ii)、(iii) "pass on 1 item for each email"、"1 per round"：P0-2 改的。对得上。
- "each segment is framed by sticky notes whose first line names the segment, and each note says which nodes to replace"（没改的句子）：5 张便签的第一行都是段名（`Note Input 1`、`Note Core`、`Note Output`、`Note Log`、`Note Input 2`）。`Note Core` 没有点名要换的节点，它写的是 "Swapping the input or the output does not change this segment."，也就是这一段不用换；所以 "each note says which nodes to replace" 对 `Note Core` 说得宽了一点。这句不在这次改动里，照返工说明第 0 节只改点名的句子，没改；报告里提了（第 6 节）。

**合同第 11 节**（12 句）：
- "the first item of the latest run"、"only while the loop carries 1 email per round"：同 README 第 196 行第 10、11 句。对得上。
- "these 4 nodes"、"1st email"：同 README 第 196 行第 1、2 句。对得上。
- "differs from the workflow only in its name and in the credential of `Claude Model`"：`test_copy_check.md`（别的差别 0 处）。对得上。
- "answers each email with the fixed tool calls"：`fake_model.js`、`answers_4.json`。对得上。
- "4 fake emails"、"for each of which the agent calls a tool"：`scenarios/A.json`；`answers_4.json` 里 Z-2、Z-3、Z-4 都先调工具。对得上。
- "exits 0"、"It checks that ... each of the 4 emails has exactly 1 row ..."：这一轮照 `compare.py` 改写，逐项对到行号（`readme_changes.md` 第 6 节第 10 句）。对得上。
- "Every change ... must run scenario A again"：是规则，不是事实。
- "the runs of January 1, 2027 are listed in `runs.md`"：R1 到 R7、debug1、没开始的那次尝试，还有演练的执行（第 5 节，单独一节）。对得上。

**`env.md`**：
- 第 3 行 "between 12:37 and 12:46 UTC"：`writes.md` 的时间。对得上。
- 第 12 行 "5678 and 5679 were in use by the other 2 containers"：原简报第 4 节写了这两个端口是 `n8n`、`n8n-rehearsal` 的；上一轮我用 `lsof` 看过，但没有把输出留下来，所以这一句只有简报和我的操作作依据，仓库里没有原始输出。这一轮演练时第 1 块用 `lsof` 查过新选的端口是空的（`results/rehearsal/blocks.md`），没有查 5678、5679。
- 第 15 行 "only `docker ps -a` and `docker volume ls` listed them"、"No other container or volume was touched"：上一轮和这一轮我对 `n8n`、`n8n-rehearsal`、`n8n_data`、`n8n_rehearsal` 都只用过这两个列表命令。对得上。
- 第 19 行 "All of them are on the `docker run` command line; none holds a secret"：`RERUN.md` 第 2 节的命令块和上一轮的命令一样。对得上。
- 第 37 行 "all exist in 3.6.5"：上一轮在容器里逐个查过。对得上（那个容器在演练里删了，第 5 节；新容器是同一个镜像）。
- 第 48 行 "1 Anthropic credential"：`writes.md`。对得上。
- 第 49 行：P0-4 改的。对得上。
- 第 50 行 "on every line of every `requests.jsonl`"：R1 到 R7 和 debug1 的 `requests.jsonl`，一共 106 行，每行 `stream` 都是 `false`（用 Python 读的）。对得上。
- 第 54 行 "the 7 tables"、"30"、"12"、"20"、"the 5 `_pass` columns"、"every other column a string"：`data/*.csv` 的行数 30、12、20；合同第 4、6 节。对得上。
- 第 56 行 "Every execution is recorded with mode `manual`"：R1 到 R7 和 debug1 的 `run.json` 里 `execution_mode` 都是 `manual`。对得上。
- 第 58 行 "5 per minute per account"、"one attempt at R7"：上一轮读的源码；`runs.md` #8。对得上。
- 第 59 行 "all Code nodes of `01` are JavaScript"：`01` 的 5 个 Code 节点都没写 `language`，用默认的 JavaScript。对得上。

**`acceptance.md`**：
- 第 9 行 "这个文件里的数字都指向别的文件"：这一轮加的数字（25 个情况，补充以后 27 个；4 个情况、20 行、E-005）都写了出处（`results/bad_samples/outputs.txt`、`results/check_part2_negative.txt`、`compare.py`）。对得上。
- 第 17 到 22 行 PF-2、PF-3、PF-4、PF-7：这一轮改的，对到 `checks.md`、`results/`。
- 第 33 行：P0-1 改的。
- 第 37 行 "两个工具节点"：`runs.md` 第 10 行。对得上。
- 第 43 到 47 行 第 0 节的 5 点："都让它退出 1"、"都退出 0"、"每个节点的替换处数"：`results/bad_samples/outputs.txt`、`make_compare_outputs.py --check`、`diff_check.md`。对得上。第 46 行的文件名单这一轮补了一句（`reviews/pairing_fix_r1.md` 是监工提交的）。
- 第 51 行 "PF-1 到 PF-4 都只用了假模型"：对得上。
- 第 65 行 "8 次执行里都是 not run"：`results/node_items.md` 第 1 节。对得上。
- 第 70 行 "只通过 n8n 的内部接口 `POST /rest/workflows` 导入过"：演练里也是这样导入的（第 5 节）。对得上。
- 最后一节 "开始了 8 次执行"、"容器和数据卷留着，开着"：演练以后改了（第 5 节）。

## 5. 重跑说明和从零演练（返工说明第 3 节）

演练在第 1、2、4 节做完、检查都过、提交（`e556491`）以后做的。每一块的时间、退出码和输出在 `results/rehearsal/blocks.md`，删了什么、建了什么在 `writes.md` 最后一节，执行在 `runs.md` 最后一节（H1 到 H6，不算 PF-1 到 PF-4）。

**删之前核对的三样**（都对，没有停手）：
- `.local/pairing_fix/executions/` 有 debug1、R1 到 R7 共 8 份原始记录，用 Python 的 `json.load` 都读得出来。
- 容器名 `n8n-pairing-test`，标签 `purpose=pairing_fix`（`docker inspect`）。
- 数据卷名 `n8n-pairing-test`，标签 `purpose=pairing_fix`（`docker volume inspect`）。

**做到哪一步、各块的退出码**（每块都是 `rerun_blocks.py run <n>` 从 `RERUN.md` 取出来、用 `zsh -e` 原样跑的；设置值放在 `.local/pairing_fix/rerun-2/settings.env`，用 `PF_SETTINGS` 指过去；端口只绑 127.0.0.1，事先用 `lsof` 查过是空的；`--pull=never`；旧的 `.local/pairing_fix/state.json` 留在原处没动，最后一次改动还是 12:54:23 UTC）：

| 时间（UTC） | 块 | 退出码 |
|---|---|---|
| 14:18:39 | 9 清理（删上一轮的实例） | 0 |
| 14:18:58 | 1 设置 | 0 |
| 14:18:58 | 2 起 n8n，第 1 次 | **1** |
| | 改第 2 块（第 1 次修） | `rerun_blocks.py check` 0 |
| 14:19:45 | 9 清理（删第 1 次起了一半的容器和数据卷） | 0 |
| 14:19:46 | 1 设置 | 0 |
| 14:19:46 | 2 起 n8n，第 2 次 | 0（`Version: 3.6.5`） |
| 14:19:59 | 3 owner 和 API key | 0 |
| 14:20:05 | 4 建表、凭证、假模型 | 0 |
| 14:20:13 | 5 测试副本和导入（修之后） | 0 |
| 14:20:18 | 6 场景 A 跑和比对 | **0**（`compare.py ... --scenario A.json`：problems 0，PASS） |
| 14:20:26 | 7 场景 B、C、D | 0（三个都 PASS） |
| 14:20:36 | 8 修之前的副本、20 封修之前和修之后、pf4 | 0（pf4 PASS） |
| 14:22:02 | 1 设置，再跑一次 | 1（"PF_STATE already exists"，照说明拒绝已有的状态文件） |

- 第 2 块第 1 次失败的原因：n8n 的 `/healthz` 在数据库迁移还没做完的时候就回 200，等待循环 1 秒左右就结束了，这时启动日志里还没有 `Version: 3.6.5`（后来看，它在第 841 行，迁移之后）。修法：等待循环改成等到启动日志里有 `Editor is now accessible`、而且 `curl -fs` 请求 `/healthz` 成功，最多试 180 次，每次没成功就停 1 秒〔返工 2 更正：原来写的是"而且 `/healthz` 回 200，最多 180 秒"〕。只修了 1 次，没有到"修两次还不过"要停手问的地步。
- 没有给 `pf_n8n.py` 加功能（返工说明第 3.1 节）。演练以后加了两处记录用的东西：`make_runs_md.py` 在 `runs.md` 的演练一节末尾加一行 pf4 的结果；`results/rehearsal/*/compare_output.txt` 是块跑完以后只读保存的文件生成的（命令写在 `blocks.md`）。
- 比对结果：A、B、C、D 四个 `compare_output.txt` 和 `PF4/compare_output.txt` 都是 exit code 0。6 次执行里 `Agent Error Result` 都没有跑（`run.json` 的 `node_runs`），所以 README 第 196 行第 7 句在演练以后仍然成立。两份测试副本和 `test_copies/` 里的逐字节相同（sha256 一样）。
- 照原样没有演练到的：修之前的版本跑场景 A 会退出 1 这一句（没有块跑它）；第 1 块"端口被占用"时的拒绝；最后的清理一块（实例留着）。`RERUN.md` 末尾和 `acceptance.md` "没测到" 都写了。

**删了什么、建了什么**：
- 删：上一轮的实例（容器和数据卷 `n8n-pairing-test`，里面的两个测试副本、7 张表、debug1 和 R1 到 R7 的执行）；第 2 块第 1 次起了一半的容器和数据卷（空的，没有账号和数据）。都是用 `RERUN.md` 第 7 节那一块照原样删的，块里先核对名字和标签。
- 建：演练实例（容器和数据卷 `n8n-pairing-test`，标签 `purpose=pairing_fix`），里面 1 个 owner 账号（假的 `example.com` 地址）、2 个 API key（脚本用的 16 个权限；监工用的只读 8 个权限，不在 `RERUN.md` 里，试过写会被拒 HTTP 403）、7 张表、1 个凭证、2 个测试副本（没发布、没激活）、6 次执行。现在开着。
- 本机：`.local/pairing_fix/rerun-2/`（设置文件、状态文件、登录会话、操作记录、原始执行记录、各块的输出）；`.local/pairing_fix/supervisor_read.md` 改成新实例的编号和读法，上一轮的编号留在后面；旧的只读 key 文件挪到 `.local/pairing_fix/superseded/`。
- 没碰：容器 `n8n`、`n8n-rehearsal`，数据卷 `n8n_data`、`n8n_rehearsal`，别的数据库容器和数据卷，都只按名字列过；没用 prune、pull、build，没建网络。

`env.md` 最后一节分开写了两个实例的异同。

## 6. 没做的、不确定的

- 换输入、换输出的三个条件是照文件推的，没有测过（P0-2）。
- 合同第 19 行最后一句 "each note says which nodes to replace" 对 `Note Core` 说得宽了一点（第 4 节）。`Note Core` 里 "Swapping the input or the output does not change this segment."、`Note Log` 里 "does not change this segment as long as Start Run is kept right after the trigger and the new output step keeps the item link back to Triage Result" 也和 P0-2 说的同一类问题：便签在 `workflows/` 里，这一轮一个字节都不能改，README 第 196 行已经写了便签没改。要不要改，请监工定。
- debug1 的 `run.json` 没有补 `start_run_id`、`rounds`（返工说明第 2.1 节说不补）。
- `results/bad_samples/` 下 `d06257d` 的 5 个样本文件夹留着，没删（删文件要先问）；现在的脚本不读不写它们。

## 7. 补充（`brief_rework1b.md`，监工抽查返工 1 以后的三处）

开始 2027-01-01T14:33:49Z，结束 2027-01-01T14:37:34Z（都是 `date -u`，结束是提交之前取的）。这一轮没有动 docker 和 n8n，演练实例没碰，没有重跑任何执行，`workflows/` 没改。

1. **README 第 196 行第 4 句。**
   - 原来："`Write Log` read the current round's `Triage Result` in all 4 rounds (each time it wrote the reason of the current email, not the one of the round before) and wrote the wrong id with it."
   - 现在："`Write Log` read the current round's `Triage Result` in all 4 rounds (each time it wrote the reason of the current email, not the one of the round before); the id it wrote with it was right in the rounds of the 1st and the 2nd email, and wrong in the rounds of the 3rd and the 4th, where that result already carried the wrong id."
   - 依据：`results/node_items.md` 第 2 节的表，`Write Log` 每轮写的 email_id：第 1 轮 Z-1、第 2 轮 Z-2（对），第 3 轮 Z-2、第 4 轮 Z-3（错），和本轮 `Triage Result` 的 email_id 一样。
   - 同步：`evidence/S6/readme_numbers.md` 那一行（原文换成新的一行，出处补了这几个序数）；`readme_changes.md` 第 4 节 5a 的句子和依据；本文件第 4 节第 196 行第 4 句那一条。
   - 检查：`check_readme.py` 0。
2. **`RERUN.md` 的 Rehearsal 一段。** 去掉了 "Every block ended with exit code 0"，照 `results/rehearsal/blocks.md` 的顺序写：第 9 块删旧实例（0）、第 1 块（0）、第 2 块（1，原因）、改等待循环、第 9 块删起了一半的容器和数据卷（0）、从第 1 块重来以后第 1 到 8 块都是 0、场景 A 到 D 和 20 封都通过，最后第 1 块再跑一次拒绝已有的状态文件（1）。`acceptance.md` PF-7 那一行照同样的意思改了，原来的说法标在旁边。检查：`rerun_blocks.py check` 0（9 块，`zsh -n` 都是 0）。
3. **`compare.py scenario` 查草稿行、日志行的列。**
   - 新加 `[row-columns]`：每封邮件的草稿行、日志行，列的集合要正好等于这张表的列（`DRAFT_COLUMNS` 是合同第 6.5 节的 11 列，`LOG_COLUMNS` 是合同第 4 节的 15 列；和 `pf_n8n.py` 的 `TABLES` 里这两张表的列逐个相同，用 Python 比过）。多一列、少一列都报。`compare.py` 开头的说明加了一行；合同第 11 节没改（补充第 3 节说不用加话）。
   - `make_bad_samples.py` 加了 X1（R2 里 Z-3 的草稿行多一列 `extra_col`）、X2（R2 里 Z-3 的日志行多一列 `extra_col`），两份都退出 1，问题行都是 `[row-columns]`。R1 对照要求没有以新标记开头的问题行，`[row-columns]` 加进了这个名单（R1 仍是 0 行）。一共 27 个情况，0 个不符合预期；原来 25 个的输出和补充之前逐行相同，只有 R1 对照那一行的说明文字和最后的总数变了。
   - 重出：`results/R1/` 到 `R5/`、`results/PF4/` 的 `compare_output.txt`（`make_compare_outputs.py`）和 `results/rehearsal/` 的 5 个 `compare_output.txt`，内容都和补充之前逐字节相同（`git status` 里没有变化），退出码照旧（R1 是 1，别的是 0）。
   - `readme_changes.md` 第 6 节第 9、10 句依据里引的 `compare.py` 行号，因为加了几行，改成现在的行号；`acceptance.md` 第 0 节第 1、2 点的 "25 个情况" 改成 27 个，并写了新加的一项。
   - 检查：`make_bad_samples.py` 0，`make_compare_outputs.py --check` 0。
4. 合同第 19 行最后一句和三张便签：照补充第 4 节，这次不改，监工交给用户定。`results/bad_samples/` 下 `d06257d` 的 5 个样本文件夹留着。

退出码（返工说明 1 第 5 节第 3 点那一串，补充改完以后跑的，`checks.md` 是同一次的结果）：`check_pf5.py` 0；`check_redlines.py` 默认模式 0、`--range main..HEAD` 0；`check_readme.py` 0；`check_data.py` 0；`check_prompt.py` 0；`check_segments.py` 0；`check_scorer.py` 0；`check_review.py` 0；`check_part2_sentences.py` 0；`test_check_part2.py` 0；`make_bad_samples.py` 0；`make_inputs.py --check` 0；`RERUN.md` 各块 `zsh -n`（`rerun_blocks.py check`）0。另外 `make_runs_md.py --check`、`node_items.py --check`、`make_compare_outputs.py --check` 都是 0。
