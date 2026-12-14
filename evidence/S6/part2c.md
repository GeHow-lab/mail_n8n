# S6 第二段（最后一份）：执行者交付说明

> 执行者写，2026-12-14。按 `brief_part2c.md` 做。这一次没有碰 n8n：没调连接器的工具，读也没读，没有写、没有执行。也没调模型，没花钱。`workflows/`、`scripts/`、`data/`、`prompts/`、`docs/contract.md`、`docs/review_checklist.md` 和监工的文件都没动。没读 `.local/ui_downloads/`、`.local/recording_cut/`，也没看用户桌面上的录屏。

## 结论

- **README 改了 4 处**，都照抄 `brief_part2c.md` 第 2 节：
  - `## Import` 开头：换成一段、四条列表、再一段；
  - Part A 第 3 步：括号里补了导入菜单在哪；
  - Part A 第 7 步：补了一句按钮上的字；
  - Part B 第 4 步：补了一句表单自己在新标签页打开。
  - 四处的旧句子在改之前都只出现一次。别的地方没动，Known limitations 和 Part A 第 5 步一个字没改。
- **分镜改了 4 处**，都照抄第 3 节：
  - 镜头 8 的第 1、2 步；
  - "录之前的准备"加了第 7 条；
  - "录完以后"加了第 4 条；
  - "实际录制"一节改了第 1 条，在第 4 条后面加了 5 条。
- **事实全部来自** `brief_part2c.md` 第 1 节和 `supervisor_check.md` 第 26.3、27、28 节。执行者没看过截图和录屏，证据里照实写了。
  - 执行者能自己核的只有几样：节点数对导出、`data/demo_faq.csv` 的行数和列数、表的个数、导出里 `Read Pending Emails` 按名字找 `demo_inbox`、导出里 `Claude Model` 不带凭证。这几样都对得上。
- **跟着改的证据**：`readme_numbers.md`、`readme_claims.md`（第 5 节表里 7 行，加第 14 节）、`readme_check.md`、`acceptance.md`、`n8n_writes.md`（第 8 节）、`check_part2_sentences.py`。
- **检查**：11 条都退出 0。`check_part2_sentences.py` 新加的检查做了 5 个坏样本，各退出 1。

## 1. 改了什么

| 文件 | 改了什么 |
|---|---|
| `README.md` | `brief_part2c.md` 第 2.1 到 2.4 节，4 处。替换是用脚本从说明的代码块里取文字做的，没有手打 |
| `docs/demo_script.md` | 第 3.1 到 3.4 节，4 处。同样从代码块里取 |
| `evidence/S6/readme_numbers.md` | 改了 3 行（`## Import` 开头、Part A 第 3 步、Part B 第 4 步），加了 6 行（四条列表、"Not tried" 一段、Part A 第 7 步）。3.5.8 记作"别的"（版本号，不是数量） |
| `evidence/S6/readme_claims.md` | 第 5 节表里的"开头"、甲 1、甲 3、甲 4、甲 5、甲 7、乙 4 这 7 行：改"界面里核实过没有"一栏，出处写到 `supervisor_check.md` 的节号。甲、乙之间那一行的最后一栏原来写"导入演练还没做"，现在改成"没有执行副本"。甲 2、甲 6、乙 1、乙 2、乙 3 没有新的核实，没改。新加第 14 节，新句子逐句对依据，带 not、no、all、only、already 的都在表里 |
| `evidence/S6/readme_check.md` | 第 2 节换成这一次的输出（52 行对 52 行）。第 5 节换成 `check_part2_sentences.py` 这一次的输出，标题改了 |
| `evidence/S6/acceptance.md` | 开头加一条；总表的 S6-4、S6-6 两行；S6-4、S6-6 两节各加一段；检查脚本一节（引言、`check_readme.py`、`check_part2_sentences.py` 两行）。S6-4 的结论照说明写"监工记为满足，范围见 `supervisor_check.md` 第 28.5 节，最后的复核再看"。S6-6 的"画面里只出现作品文件夹的东西"执行者不下结论 |
| `evidence/S6/n8n_writes.md` | 加第 8 节：这一次没有调用连接器 |
| `evidence/S6/check_part2_sentences.py` | 原有的 7 项检查没动，加了 9 项，见下面第 3 节 |
| `evidence/S6/redlines.md` | 这一次两条红线检查的输出 |

## 2. 自测（`brief_part2c.md` 第 6 节，一条一条跑，看退出码，没有接管道）

| 命令 | 退出码 | 最后一行 |
|---|---|---|
| `python3 scripts/check_readme.py ; echo "exit=$?"` | 0 | `problems: 0`（生成块外带数字的行 52，出处表 52 行） |
| `python3 scripts/check_scorer.py ; echo "exit=$?"` | 0 | `OK` |
| `python3 scripts/check_prompt.py ; echo "exit=$?"` | 0 | `OK 提示词一致：…（5706 字节，文件末尾多一个换行符）` |
| `python3 scripts/check_segments.py ; echo "exit=$?"` | 0 | `OK` |
| `python3 scripts/check_review.py ; echo "exit=$?"` | 0 | `OK` |
| `python3 scripts/check_data.py ; echo "exit=$?"` | 0 | `结果：通过（schema、inbox、orders、faq、expected[S1-2]、spec[S1-2]、fixtures[S1-2]、recognition[S1-2]、checklist[S1-2]、coverage[S1-1]、s1_6[S1-6]）` |
| `python3 scripts/check_judging.py evidence/S6/checklist_retest2_executor.md evidence/S6/retest2/rows.json ; echo "exit=$?"` | 0 | `problems: 0` |
| `python3 scripts/check_judging.py evidence/S6/checklist_retest2_reviewer.md evidence/S6/retest2/rows.json ; echo "exit=$?"` | 0 | `problems: 0` |
| `python3 evidence/S6/check_part2_sentences.py ; echo "exit=$?"` | 0 | `blocks: 16; problems: 0`（输出原文在 `readme_check.md` 第 5 节） |
| `python3 scripts/check_redlines.py . ; echo "exit=$?"` | 0 | `结论：通过`（输出原文在 `redlines.md`） |
| `python3 scripts/check_redlines.py . --range main..HEAD ; echo "exit=$?"` | 0 | `结论：通过`（输出原文在 `redlines.md`） |

`evidence/S6/retest2/make_round_summary.py` 没跑，说明说这一次不用跑。`check_readme.py` 没动，它的 9 个坏样本没重跑。

还跑过一次预期会失败的：README 改完、`readme_numbers.md` 还没改的时候，`check_readme.py` 退出 1，`problems: 12`。9 行是新的、不在表里，3 行是旧的、已经不在 README 里。改完表以后退出 0。

另外核了这几样：

- **`git diff --stat`**：只有 `README.md`、`docs/demo_script.md`，加上 `evidence/S6/` 下的 `acceptance.md`、`check_part2_sentences.py`、`n8n_writes.md`、`readme_check.md`、`readme_claims.md`、`readme_numbers.md`、`redlines.md`，另新增 `part2c.md`。都是说明第 4 节放开的。
- **`git diff --stat 4fe1862 -- workflows/ scripts/ data/ prompts/ docs/contract.md docs/review_checklist.md`**：空的。
- **`git diff -U0 -- README.md`**：改的只有第 2.1 到 2.4 节的 4 处，别的行没动。
- **`git diff -U0 -- docs/demo_script.md`**：改的只有第 3.1 到 3.4 节的 4 处，别的行没动。

## 3. `check_part2_sentences.py` 加的检查和坏样本

新加的检查都从 `brief_part2c.md` 的代码块里取文字，不在脚本里抄句子。

- **README，第 2 节的 8 个代码块，按旧、新成对**：
  - 新的文字在 README 里只出现一次。2.1、2.3 要是完整的行；2.2、2.4 是一步里的一段，查行内。
  - 2.1、2.2、2.4 的旧文字不能再出现。
  - 2.3 的新句以旧句开头，所以这一处查的是"没有哪一行等于旧句"。
- **分镜，第 3 节的 7 个代码块**，查 5 项：
  - 3.1 和 3.4 的第 1 条：新的是完整的行，出现一次，旧的不在。
  - 3.2：新的出现一次，上一行以 `6. ` 开头。
  - 3.3：新的出现一次，上一行以 `3. ` 开头。
  - 3.4 加的 5 条：作为完整的行出现一次，上一行以 `- 录屏期间没有执行过` 开头。
- 总数从 7 变成 16。

坏样本在 `.local/`（git 不跟踪）下的副本里跑，仓库里的文件没动。没改的副本上退出 0。

| 坏样本 | 退出码 | 报的问题 |
|---|---|---|
| README 2.1 新文字里改一个字（`separate folder` 改成 `separate fo1der`） | 1 | `README 2.1: … found 0 time(s)`，`problems: 1` |
| README 第 3 步换回 2.2 的旧文字 | 1 | `README 2.2: … found 0 time(s) …; old text gone: no`，`problems: 2` |
| README 第 7 步换回 2.3 的旧行 | 1 | `README 2.3: … found 0 time(s) …; old text gone: no`，`problems: 2` |
| 分镜里把 3.2 那一行挪到第 6 条前面 | 1 | `demo_script 3.2: … line before begins with '6. ': no`，`problems: 1` |
| 分镜镜头 8 换回 3.1 的旧文字 | 1 | `demo_script 3.1: … found 0 time(s) …; old text gone: no`，`problems: 2` |

## 4. 和说明第 1 节对不上的地方

没有。下面这些执行者自己能对的，都对得上：

- 节点数 26、17、18、5：和导出相同（`export.md` 开头的表，`99` 是 5）。
- `data/demo_faq.csv`：12 行数据，4 列（`faq_id`、`topic`、`question`、`answer`）。
- "the 7 tables"：等于 Part A 第 1 步的 4 张加第 2 步的 3 张。
- 导出里的两个节点：
  - `Read Pending Emails` 按名字（`mode` `name`）找 `demo_inbox`，条件的列是 `status`；
  - `Claude Model` 没有 `credentials`，所以导入后带警告是讲得通的。
- 录屏时表单那一次的提交：和执行者第二段（下）读回的对得上（`rows_end.md`、`runs.md`）。

有两点不算矛盾，照实记下：

- README 写的是 "the 3 workflow files were imported"。用户其实导入了四个，另外一个是 `99_spike.json`（`supervisor_check.md` 第 28.1 节）。README 只说要交付的那三个，没说"只导入了三个"。
- Step 5 那句 "after the node was closed the mark was gone"：说明第 1 节写的是"用户说的"。`supervisor_check.md` 第 28.1 节记了，用户的原话是监工读作"红点消失"的，并写了回话时请用户确认。执行者在 `readme_claims.md` 第 5、14 节照这个写了，句子照抄没改。

## 5. 留下的

- **S6-4、S6-6 的最后结论**：由监工和最后的复核定。
- **成片还没有人按正常速度从头到尾看过一遍**：见分镜"实际录制"一节的最后一条和 `supervisor_check.md` 第 27.6 节。
- **便签的字被节点挡住（Q36）**：等用户定。这一次没处理，README 里也没写。
