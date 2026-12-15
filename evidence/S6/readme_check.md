# S6 check_readme.py 的结果

规格见 `evidence/S6/brief.md` 第 6 节第 5 点，D-024 之后按 `brief_addendum2.md` 第 6.1 节改过，换成 12 月 13 日这一批时按 `brief_rerun_part2.md` 第 4.1 节又改过。脚本 `scripts/check_readme.py`，只用 Python 标准库，本机 Python 3.9。不带参数时读 `README.md` 和 `evidence/S6/readme_numbers.md`；带两个参数时依次是 README 和出处表的路径。`--write` 只在写 README 时用来填生成块，检查时不带。

## 1. 脚本现在核什么（换成 12 月 13 日这一批以后）

生成块 4 个（第二段（上）按 `brief_part2.md` 第 2 节加了 `checklist`）：

- `test-results`：从 `evidence/S6/retest2/results.json` 生成（最终复测，12 月 13 日那一批；数取第 2 次 n8n 评分，即 D-026 之后那一次）。第一行 "all 3 results agree" 取 `n8n_and_local_agree` 和 `n8n_scorings_1_and_2_identical` 都为真；"3" 是 n8n 评分次数加本机 1 次。
- `earlier-run`（替换原来的 `first-scoring`）：从 `evidence/S6/retest/results.json`（当时的预期）和 `evidence/S6/rescore/results.json`（D-024 改后的预期重评）生成。两个文件的批次号必须相同，而且不能是最终复测的批次号，不然报错。
- `cost`：从 `evidence/S6/retest2/tokens.json` 生成。块里的说明句没变（"in the final full run"）。第 3 次返工（`brief_rework3.md` 第 6 节第 9 条）加了一条：`tokens.json` 的 `run_id` 必须等于 `retest2/results.json` 的 `run_id`，不等就报问题、退出 1；带 `--write` 时也先核这一条，不等就不写 README。
- `checklist`（第二段（上）加的）：从两份判读 `evidence/S6/checklist_retest2_executor.md`、`evidence/S6/checklist_retest2_reviewer.md` 的 Result 一列和用户裁定 `evidence/S6/user_rulings_retest2.json`（跳过 `_note`）算清单的最后结果（D-011：裁过的按裁定，没裁的两份判读必须一致，取那个结果）。文字只按现在这一种情况写，所以下面任何一种都报问题、退出 1，不生成块：两份判读的条目编号不同；裁定里有清单没有的编号，或者值不是 `pass` / `fail`；有两份不一致又没裁的条目；裁过的条目不正好是 E-013 到 E-018 的全部条目；两份不一致的条目数不是 1；最后 `fail` 的条目数不是 1。按现在的文件生成的文字和 `brief_part2.md` 第 2 节给的样子逐字相同（用 Python 比的，`==` 为真）。
- 块不一致时的提示从 "differs from what results.json / tokens.json give" 改成 "differs from what the source files give"（第 4 个块的来源不是这两个文件）。

检查 (b) 没变：生成块之外带阿拉伯数字的行都要在 `readme_numbers.md` 里，出处不空。

以前的做法（D-024 之后：`test-results` 从 `rescore/results.json`、`first-scoring` 从 `retest/results.json`、`cost` 从 `retest/tokens.json` 生成）见这个文件的 git 历史。

## 2. 在交付的 README 上

命令：`python3 scripts/check_readme.py ; echo "exit=$?"`

第二段（下）加了 (A)、(B) 两处以后（`brief_part2b.md` 5.1、`brief_part2b_addendum1.md` 第 1 节 C）：(A) 加在原来那一行里，(B) 是新的一行，`readme_numbers.md` 跟着改了那一行、加了一行，当时 46 行对 46 行。

第二段（最后一份）改了 `## Import` 的 4 处以后（`brief_part2c.md` 第 2 节）：开头那一行换了，后面多了四条列表和 "Not tried" 一段（5 行带数字），Part A 第 3 步、Part B 第 4 步换了一行里的一段，Part A 第 7 步多了一句带版本号 3.5.8 的（这一行原来去掉行首序号以后不带数字，不在表里）。`readme_numbers.md` 跟着改了 3 行、加了 6 行。改表之前先跑了一次：退出 1，`problems: 12`（9 行新的不在表里、3 行旧的不在 README 里），是预期的。脚本没改，9 个坏样本这一次没有重跑。改完表以后：

```
generated blocks: 4 checked
README lines with a digit outside the blocks: 52; rows in readme_numbers.md: 52
problems: 0
exit=0
```

补充 1（`brief_part2c_addendum1.md`）换了 README 的 4 句，都在带数字的行里（列表的 Step 4、Step 1 两条，列表后面那一段，Part B 第 4 步），行数不变。换完、改表之前跑：退出 1，`problems: 8`（4 行新的不在表里、4 行旧的不在 README 里），是预期的。`readme_numbers.md` 跟着改了这 4 行以后又是 52 行对 52 行、`problems: 0`、退出 0。

第二段（再补一份）（`brief_part2d.md` 第 4.1 节）把 "More limits" 最后一条整条换掉：换前换后都是 1 行带数字的，行数不变。`readme_numbers.md` 换了那一行（新的出处写到 `layout.md`、`reexport.md`、`runs.md` 的节）。拿换之前的出处表（`HEAD` 里的那份，放在本机临时目录）对新的 README 跑一次，退出 1，是预期的：

```
generated blocks: 4 checked
README lines with a digit outside the blocks: 52; rows in readme_numbers.md: 52
PROBLEM README line with a digit is not in readme_numbers.md: - **The files of `01 Triage & Draft` and `02 Test Scorer` in `workflows/` are not byte for byte the 
PROBLEM readme_numbers.md row is not a README line with a digit: - **`workflows/01_triage_and_draft.json` is the version the n8n editor saved, not byte for byte the 
problems: 2
exit=1
```

换了表以后：52 行对 52 行、`problems: 0`、退出 0（输出同上面那一段）。脚本没改，9 个坏样本这一次没有重跑。

第二段（收尾）（`brief_part2e.md` 第 2 节）在 `## Import` 加了 1 段，带数字（December 14, 2026；2 files；2 workflows），是新的一行。拿加之前的出处表（`HEAD` 里的那份，放在本机临时目录）对新的 README 跑一次，退出 1，是预期的：

```
generated blocks: 4 checked
README lines with a digit outside the blocks: 53; rows in readme_numbers.md: 52
PROBLEM README line with a digit is not in readme_numbers.md: That trial used the files of `01 Triage & Draft` and `02 Test Scorer` as they were before the layout
problems: 1
exit=1
```

`readme_numbers.md` 加了这一行以后：53 行对 53 行、`problems: 0`、退出 0。脚本没改，9 个坏样本这一次没有重跑。

补充 1（`brief_part2e_addendum1.md` 第 2 节）在这一行末尾加了 " The copies were not run."，行数不变，行的文字变了。拿改之前的出处表（`HEAD` 里的那份，放在本机临时目录）对新的 README 跑一次，退出 1，是预期的：

```
generated blocks: 4 checked
README lines with a digit outside the blocks: 53; rows in readme_numbers.md: 53
PROBLEM README line with a digit is not in readme_numbers.md: That trial used the files of `01 Triage & Draft` and `02 Test Scorer` as they were before the layout
PROBLEM readme_numbers.md row is not a README line with a digit: That trial used the files of `01 Triage & Draft` and `02 Test Scorer` as they were before the layout
problems: 2
exit=1
```

`readme_numbers.md` 换了那一行以后：53 行对 53 行、`problems: 0`、退出 0。脚本没改，9 个坏样本这一次没有重跑。

## 3. 9 个坏样本

放在本会话的 scratchpad 下的 `readme_bad/`，不进仓库。第二段（上）README 改了 4 处、加了第 4 个生成块，1 到 7 照原来的做法从现在的文件重做了一遍；8、9 是这一次加的，对着 `checklist` 块。1 到 6 是把交付的文件复制一份，用 Python 做一处字符串替换生成的；7 到 9 在临时目录里放一份副本，只改一个来源文件。生成时都断言了被替换的原文恰好出现 1 次。

| 坏样本 | 怎么生成的 | 命令 | 退出码 |
|---|---|---|---|
| 1 `bad1_README.md` | 每封成本生成块表格里的输入 token 数 `129901` 改成 `129902` | `python3 scripts/check_readme.py <临时目录>/readme_bad/bad1_README.md evidence/S6/readme_numbers.md` | 1 |
| 2 `bad2_README.md` | 在生成块之外、`` `02 Test Scorer` and `03 Draft Review` do not call a model. `` 这一行后面加一行 `Each run takes about 60 seconds.`；出处表不动 | `python3 scripts/check_readme.py <临时目录>/readme_bad/bad2_README.md evidence/S6/readme_numbers.md` | 1 |
| 3 `bad3_readme_numbers.md` | 复制 `evidence/S6/readme_numbers.md`，把 README 原文以 `- It has 2 tools` 开头的那一行的"出处"一格清空 | `python3 scripts/check_readme.py README.md <临时目录>/readme_bad/bad3_readme_numbers.md` | 1 |
| 4 `bad4_README.md` | 测试结果表合计一行，`must_not_include` 的 `**20**` 改成 `**19**` | `python3 scripts/check_readme.py <临时目录>/readme_bad/bad4_README.md evidence/S6/readme_numbers.md` | 1 |
| 5 `bad5_README.md` | `earlier-run` 块里 `` `must_not_include` 19 of 20, all 4 checks 19 of 20 `` 改成两个 `20 of 20` | `python3 scripts/check_readme.py <临时目录>/readme_bad/bad5_README.md evidence/S6/readme_numbers.md` | 1 |
| 6 `bad6_README.md` | 把 `earlier-run` 块（两行注释和中间的一段）整个删掉 | `python3 scripts/check_readme.py <临时目录>/readme_bad/bad6_README.md evidence/S6/readme_numbers.md` | 1 |
| 7 `bad7_repo/` | 临时目录里放一份副本（`README.md`、`scripts/check_readme.py`、`evidence/S6/readme_numbers.md`、三个结果文件、`retest2/tokens.json`、两份判读、裁定文件照原样复制），只把 `evidence/S6/retest2/tokens.json` 换成 `evidence/S6/retest/tokens.json`（12 月 12 日那一批的） | 在副本目录里先 `python3 scripts/check_readme.py --write`，再 `python3 scripts/check_readme.py` | 都是 1；`--write` 没有改副本里的 README（`cmp` 和仓库的相同） |
| 8 `bad8_repo/` | 同样的副本，只把裁定文件里的 `"E-015.R3": "fail"` 改成 `"E-015.R3": "pass"` | 同 7 | 都是 1；README 没改 |
| 9 `bad9_repo/` | 同样的副本，只把裁定文件里 `"E-015.R3": "fail",` 这一行删掉 | 同 7 | 都是 1；README 没改 |

坏样本 1 的输出：

```
generated blocks: 4 checked
README lines with a digit outside the blocks: 45; rows in readme_numbers.md: 45
PROBLEM block cost: differs from what the source files give
problems: 1
exit=1
```

坏样本 2 的输出：

```
generated blocks: 4 checked
README lines with a digit outside the blocks: 46; rows in readme_numbers.md: 45
PROBLEM README line with a digit is not in readme_numbers.md: Each run takes about 60 seconds.
problems: 1
exit=1
```

坏样本 3 的输出（脚本把过长的行截到 100 个字符后再打印）：

```
generated blocks: 4 checked
README lines with a digit outside the blocks: 45; rows in readme_numbers.md: 45
PROBLEM readme_numbers.md: empty source for: - It has 2 tools, and both only read rows: `lookup_order` finds 1 order in `demo_orders` by its orde
problems: 1
exit=1
```

坏样本 4 的输出：

```
generated blocks: 4 checked
README lines with a digit outside the blocks: 45; rows in readme_numbers.md: 45
PROBLEM block test-results: differs from what the source files give
problems: 1
exit=1
```

坏样本 5 的输出：

```
generated blocks: 4 checked
README lines with a digit outside the blocks: 45; rows in readme_numbers.md: 45
PROBLEM block earlier-run: differs from what the source files give
problems: 1
exit=1
```

坏样本 6 的输出：

```
generated blocks: 4 checked
README lines with a digit outside the blocks: 45; rows in readme_numbers.md: 45
PROBLEM block earlier-run: found 0 times, expected once
problems: 1
exit=1
```

坏样本 7 的输出（先 `--write`，再检查）：

```
generated blocks: 4 checked
README lines with a digit outside the blocks: 45; rows in readme_numbers.md: 45
PROBLEM tokens.json is about another run than retest2/results.json: R-20261212T110840Z-aa75da75, R-20261213T132149Z-6e14075c
problems: 1
exit=1
```

```
generated blocks: 4 checked
README lines with a digit outside the blocks: 45; rows in readme_numbers.md: 45
PROBLEM tokens.json is about another run than retest2/results.json: R-20261212T110840Z-aa75da75, R-20261213T132149Z-6e14075c
PROBLEM block cost: differs from what the source files give
problems: 2
exit=1
```

坏样本 8 的输出（先 `--write`，再检查）：

```
generated blocks: 4 checked
README lines with a digit outside the blocks: 45; rows in readme_numbers.md: 45
PROBLEM checklist: 0 items finally fail; the block is written for 1
problems: 1
exit=1
```

```
generated blocks: 4 checked
README lines with a digit outside the blocks: 45; rows in readme_numbers.md: 45
PROBLEM checklist: 0 items finally fail; the block is written for 1
problems: 1
exit=1
```

坏样本 9 的输出（先 `--write`，再检查）：

```
generated blocks: 4 checked
README lines with a digit outside the blocks: 45; rows in readme_numbers.md: 45
PROBLEM checklist: the 2 judgings differ on E-015.R3 and it has no ruling
PROBLEM checklist: the ruled items are not exactly all 29 items of E-013 to E-018
PROBLEM checklist: 0 items finally fail; the block is written for 1
problems: 3
exit=1
```

```
generated blocks: 4 checked
README lines with a digit outside the blocks: 45; rows in readme_numbers.md: 45
PROBLEM checklist: the 2 judgings differ on E-015.R3 and it has no ruling
PROBLEM checklist: the ruled items are not exactly all 29 items of E-013 to E-018
PROBLEM checklist: 0 items finally fail; the block is written for 1
problems: 3
exit=1
```

坏样本 1、4、5、7 的提示一句跟着脚本改成了 "differs from what the source files give"，别的输出和第 3 次返工时相同，只有两处数跟着变：生成块从 3 个变成 4 个，带数字的行和出处表从 43 行变成 45 行（坏样本 2 是 46 行对 45 行）。

第 7 个的对照（第 3 次返工时做的）：同一份副本换回 `ebb564a` 的脚本，`--write` 退出 0，把 12 月 12 日那一批的 token 数（输入 133727）写进了副本的 README，再检查也是 `problems: 0`。

9 个坏样本都退出 1，交付的 README 退出 0。别的输入不保证（简报第 0 节第 5 点）。

## 4. 生成块的文字和说明里的样子对得上

`brief_rerun_part2.md` 4.1 节给的两段样子（`test-results` 第一行、`earlier-run` 整段），和 README 里生成出来的逐字相同（用 Python 比的，`==` 为真）。

## 5. 监工定的句子逐字照抄（第一次是 5 处，后来加到 README 12 处、分镜 5 处）

命令：`python3 evidence/S6/check_part2_sentences.py ; echo "exit=$?"`（脚本说明见文件头：在 README 里找 `brief_rerun_part2.md` 4.2 节五个代码块的文字，(e) 只找方括号之前的部分；(a)、(c) 还核整行相同；第 3 次返工起，(a) 先把讲重置的旧句换成 `brief_rework3.md` 第 3 节定好的新句再找；第二段（上）起，(c) 先套上 `brief_part2.md` 第 3 节 (c) 的两处替换再找）

第二段（下）起它还查 (A)、(B)；第二段（最后一份）起还查 `brief_part2c.md` 第 2 节 README 的 4 处（新的在、旧的不在）和第 3 节分镜的 4 处（5 项，新的在、旧的不在、加的那几行接在该接的行后面），说明在文件头。补充 1（`brief_part2c_addendum1.md`）起，README 2.1、2.4 的新文字先套上补充 1 的替换再找，另查补充 1 的 4 句旧句子已经不在。补充 1 提交之前的输出：

```
(a) 1482 chars, found 1 time(s) in README.md, line [109]; whole line equal: yes, line 109
(b) 306 chars, found 1 time(s) in README.md, line [78]
(c) 948 chars, found 1 time(s) in README.md, line [175]; whole line equal: yes, line 175
(d) 214 chars, found 1 time(s) in README.md, line [184]
(e) 496 chars, found 1 time(s) in README.md, line [183]
(A) 870 chars, found 1 time(s) in README.md, line [192]; right after its anchor: yes
(B) 981 chars, found 1 time(s) in README.md, line [193]; whole line equal: yes, line 193
README 2.1: new text 1685 chars, found 1 time(s) as whole lines, line 145; old text gone: yes
README 2.2: new text 154 chars, found 1 time(s) inside a line, line [158]; old text gone: yes
README 2.3: new text 247 chars, found 1 time(s) as whole lines, line 162; old text gone: yes
README 2.4: new text 300 chars, found 1 time(s) inside a line, line [171]; old text gone: yes
README addendum 1: 4 of 4 old sentences gone
demo_script 3.1: new text 158 chars, found 1 time(s) as whole lines, line 92; old text gone: yes
demo_script 3.2: new text 191 chars, found 1 time(s) as whole lines, line 32; line before begins with '6. ': yes
demo_script 3.3: new text 82 chars, found 1 time(s) as whole lines, line 113; line before begins with '3. ': yes
demo_script 3.4 added items: new text 573 chars, found 1 time(s) as whole lines, line 121; line before begins with '- 录屏期间没有执行过': yes
demo_script 3.4 first item: new text 142 chars, found 1 time(s) as whole lines, line 117; old text gone: yes
blocks: 17; problems: 0
exit=0
```

第二段（再补一份）（`brief_part2d.md` 第 5 节）起，(B) 查的是 `brief_part2d.md` 第 4.1 节的代码块（`[DATE]` 换成 `December 14, 2026`）整行相等，另查旧的那一条的开头 `` **`workflows/01_triage_and_draft.json` is the version the n8n editor saved `` 已经不在；分镜加 1 项，查第 4.3 节那 1 条整行出现 1 次、前一行以 "- 留在成片里没有剪的" 开头、后一行以 "- 写这一节的时候" 开头；第 4.3 节那 1 条插在 `brief_part2c.md` 3.4 加的 5 条中间，所以 3.4 那一项先把它插到第 4、5 条之间再比。一共 18 项。6 个坏样本（在本机临时目录的副本里改，`README.md` 换回旧的那一条、新的那一条改一个数、新旧两条都在、`[DATE]` 没填、分镜那 1 条删掉、分镜那 1 条挪到最后）各退出 1。这一次提交之前的输出：

```
(a) 1482 chars, found 1 time(s) in README.md, line [109]; whole line equal: yes, line 109
(b) 306 chars, found 1 time(s) in README.md, line [78]
(c) 948 chars, found 1 time(s) in README.md, line [175]; whole line equal: yes, line 175
(d) 214 chars, found 1 time(s) in README.md, line [184]
(e) 496 chars, found 1 time(s) in README.md, line [183]
(A) 870 chars, found 1 time(s) in README.md, line [192]; right after its anchor: yes
(B) 1827 chars, found 1 time(s) in README.md, line [193]; whole line equal: yes, line 193; old item gone: yes
README 2.1: new text 1685 chars, found 1 time(s) as whole lines, line 145; old text gone: yes
README 2.2: new text 154 chars, found 1 time(s) inside a line, line [158]; old text gone: yes
README 2.3: new text 247 chars, found 1 time(s) as whole lines, line 162; old text gone: yes
README 2.4: new text 300 chars, found 1 time(s) inside a line, line [171]; old text gone: yes
README addendum 1: 4 of 4 old sentences gone
demo_script 3.1: new text 158 chars, found 1 time(s) as whole lines, line 92; old text gone: yes
demo_script 3.2: new text 191 chars, found 1 time(s) as whole lines, line 32; line before begins with '6. ': yes
demo_script 3.3: new text 82 chars, found 1 time(s) as whole lines, line 113; line before begins with '3. ': yes
demo_script 3.4 added items: new text 783 chars, found 1 time(s) as whole lines, line 121; line before begins with '- 录屏期间没有执行过': yes
demo_script 3.4 first item: new text 142 chars, found 1 time(s) as whole lines, line 117; old text gone: yes
demo_script 4.3 (brief_part2d.md): 209 chars, found 1 time(s) as whole lines, line 125; between the right lines: yes
blocks: 18; problems: 0
exit=0
```

第二段（收尾）（`brief_part2e.md` 第 3 节）起，另查 `brief_part2e.md` 第 2 节的代码块：README 里有且只有一行和它整行相等，这一行在以 "That is all that was tried in this trial." 开头的那一行后面、"**Part A: import**" 那一行前面。一共 19 项，别的检查没动。5 个坏样本（在本机临时目录的副本里改 `README.md`：那一段删掉、改一个词、出现两次、挪到 "**Part A: import**" 后面、挪到 "That is all that was tried" 那一段前面）各退出 1。这一次提交之前的输出：

```
(a) 1482 chars, found 1 time(s) in README.md, line [109]; whole line equal: yes, line 109
(b) 306 chars, found 1 time(s) in README.md, line [78]
(c) 948 chars, found 1 time(s) in README.md, line [177]; whole line equal: yes, line 177
(d) 214 chars, found 1 time(s) in README.md, line [186]
(e) 496 chars, found 1 time(s) in README.md, line [185]
(A) 870 chars, found 1 time(s) in README.md, line [194]; right after its anchor: yes
(B) 1827 chars, found 1 time(s) in README.md, line [195]; whole line equal: yes, line 195; old item gone: yes
README 2.1: new text 1685 chars, found 1 time(s) as whole lines, line 145; old text gone: yes
README 2.2: new text 154 chars, found 1 time(s) inside a line, line [160]; old text gone: yes
README 2.3: new text 247 chars, found 1 time(s) as whole lines, line 164; old text gone: yes
README 2.4: new text 300 chars, found 1 time(s) inside a line, line [173]; old text gone: yes
README addendum 1: 4 of 4 old sentences gone
demo_script 3.1: new text 158 chars, found 1 time(s) as whole lines, line 92; old text gone: yes
demo_script 3.2: new text 191 chars, found 1 time(s) as whole lines, line 32; line before begins with '6. ': yes
demo_script 3.3: new text 82 chars, found 1 time(s) as whole lines, line 113; line before begins with '3. ': yes
demo_script 3.4 added items: new text 783 chars, found 1 time(s) as whole lines, line 121; line before begins with '- 录屏期间没有执行过': yes
demo_script 3.4 first item: new text 142 chars, found 1 time(s) as whole lines, line 117; old text gone: yes
demo_script 4.3 (brief_part2d.md): 209 chars, found 1 time(s) as whole lines, line 125; between the right lines: yes
README part2e (brief_part2e.md section 2): 506 chars, whole line equal 1 time(s), line [154]; between the right lines: yes
blocks: 19; problems: 0
exit=0
```

补充 1（`brief_part2e_addendum1.md` 第 3 节）起，收尾那一项先把补充 1 第 2 节的替换（旧 → 新，旧的必须在那一段里出现 1 次）套上再比，另查补充 1 第 2 节的代码块正好 2 个。仍是 19 项，别的检查没动。4 个坏样本（本机临时目录的副本里改）各退出 1：README 是补充 1 之前的样子、新加的那一句改一个词、新加的那一句出现两次、补充 1 第 2 节少了新的那个代码块。这一次提交之前的输出：

```
(a) 1482 chars, found 1 time(s) in README.md, line [109]; whole line equal: yes, line 109
(b) 306 chars, found 1 time(s) in README.md, line [78]
(c) 948 chars, found 1 time(s) in README.md, line [177]; whole line equal: yes, line 177
(d) 214 chars, found 1 time(s) in README.md, line [186]
(e) 496 chars, found 1 time(s) in README.md, line [185]
(A) 870 chars, found 1 time(s) in README.md, line [194]; right after its anchor: yes
(B) 1827 chars, found 1 time(s) in README.md, line [195]; whole line equal: yes, line 195; old item gone: yes
README 2.1: new text 1685 chars, found 1 time(s) as whole lines, line 145; old text gone: yes
README 2.2: new text 154 chars, found 1 time(s) inside a line, line [160]; old text gone: yes
README 2.3: new text 247 chars, found 1 time(s) as whole lines, line 164; old text gone: yes
README 2.4: new text 300 chars, found 1 time(s) inside a line, line [173]; old text gone: yes
README addendum 1: 4 of 4 old sentences gone
demo_script 3.1: new text 158 chars, found 1 time(s) as whole lines, line 92; old text gone: yes
demo_script 3.2: new text 191 chars, found 1 time(s) as whole lines, line 32; line before begins with '6. ': yes
demo_script 3.3: new text 82 chars, found 1 time(s) as whole lines, line 113; line before begins with '3. ': yes
demo_script 3.4 added items: new text 783 chars, found 1 time(s) as whole lines, line 121; line before begins with '- 录屏期间没有执行过': yes
demo_script 3.4 first item: new text 142 chars, found 1 time(s) as whole lines, line 117; old text gone: yes
demo_script 4.3 (brief_part2d.md): 209 chars, found 1 time(s) as whole lines, line 125; between the right lines: yes
README part2e (brief_part2e.md section 2): 531 chars, whole line equal 1 time(s), line [154]; between the right lines: yes
blocks: 19; problems: 0
exit=0
```

补充 2（`brief_part2e_addendum2.md`）只换了证据里的几句话，README、`readme_numbers.md` 和这个脚本都没动。提交之前重跑：输出和上面补充 1 那一段逐字节相同，`blocks: 19; problems: 0`，退出 0。`check_readme.py` 也仍是 53 行对 53 行、`problems: 0`、退出 0。

S6 第 5 次返工（`brief_rework5.md` 第 2 节）换了 "More limits" 最后一条的最后一句（这一条仍是一行，带数字）。只换 README、出处表没改时跑 `check_readme.py`，退出 1，是预期的：

```
generated blocks: 4 checked
README lines with a digit outside the blocks: 53; rows in readme_numbers.md: 53
PROBLEM README line with a digit is not in readme_numbers.md: - **The files of `01 Triage & Draft` and `02 Test Scorer` in `workflows/` are not byte for byte the 
PROBLEM readme_numbers.md row is not a README line with a digit: - **The files of `01 Triage & Draft` and `02 Test Scorer` in `workflows/` are not byte for byte the 
problems: 2
exit=1
```

`readme_numbers.md` 换了那一行以后：53 行对 53 行、`problems: 0`、退出 0。`check_part2_sentences.py` 的 (B) 先套上 `brief_rework5.md` 第 2 节的替换（旧的必须在那一条里出现 1 次）再比；3 个坏样本（本机临时目录的副本里改 `README.md`：留着旧句子、新句子少一个词、新旧句子都在）各退出 1。提交之前的输出：

```
(a) 1482 chars, found 1 time(s) in README.md, line [109]; whole line equal: yes, line 109
(b) 306 chars, found 1 time(s) in README.md, line [78]
(c) 948 chars, found 1 time(s) in README.md, line [177]; whole line equal: yes, line 177
(d) 214 chars, found 1 time(s) in README.md, line [186]
(e) 496 chars, found 1 time(s) in README.md, line [185]
(A) 870 chars, found 1 time(s) in README.md, line [194]; right after its anchor: yes
(B) 2271 chars, found 1 time(s) in README.md, line [195]; whole line equal: yes, line 195; old item gone: yes
README 2.1: new text 1685 chars, found 1 time(s) as whole lines, line 145; old text gone: yes
README 2.2: new text 154 chars, found 1 time(s) inside a line, line [160]; old text gone: yes
README 2.3: new text 247 chars, found 1 time(s) as whole lines, line 164; old text gone: yes
README 2.4: new text 300 chars, found 1 time(s) inside a line, line [173]; old text gone: yes
README addendum 1: 4 of 4 old sentences gone
demo_script 3.1: new text 158 chars, found 1 time(s) as whole lines, line 92; old text gone: yes
demo_script 3.2: new text 191 chars, found 1 time(s) as whole lines, line 32; line before begins with '6. ': yes
demo_script 3.3: new text 82 chars, found 1 time(s) as whole lines, line 113; line before begins with '3. ': yes
demo_script 3.4 added items: new text 783 chars, found 1 time(s) as whole lines, line 121; line before begins with '- 录屏期间没有执行过': yes
demo_script 3.4 first item: new text 142 chars, found 1 time(s) as whole lines, line 117; old text gone: yes
demo_script 4.3 (brief_part2d.md): 209 chars, found 1 time(s) as whole lines, line 125; between the right lines: yes
README part2e (brief_part2e.md section 2): 531 chars, whole line equal 1 time(s), line [154]; between the right lines: yes
blocks: 19; problems: 0
exit=0
```
