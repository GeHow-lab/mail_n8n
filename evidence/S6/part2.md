# S6 第二段（上）记录：用户裁定之后（D-027）

> 执行者 Opus 5.5 / high，2026-12-13。按 `evidence/S6/brief_part2.md` 做，决定是 `DECISIONS.md` 的 D-027。这一次不连 n8n，不调模型。草稿目录写成 `<临时目录>`，里面的东西不进仓库。重新导出、自动保存的差异、导入演练、表单的样子这次不做，等用户做完界面里的事。

## 0. 结论

简报第 2 到 4 节都做完了，没有要问监工的地方。

- **README**：4 处照抄定好的句子。每一句都对着来信、这一批的行、FAQ、5 轮的行、两份判读、裁定文件、`plan.md` 和 D-027 核过，没有对不上的。
- **`check_readme.py`**：加了第 4 个生成块 `checklist`。它从两份判读和裁定文件算出来的文字，和简报第 2 节给的样子逐字相同。
- **小结**：生成器在 29 条都裁了以后算出清单的最后结果（118 `pass`、1 `fail`，E-015.R3），并下结论：S4-2 不满足，S6-3 不达标。机器的部分照旧满足。裁定没齐的时候仍然生成原来的写法。
- **观察记录、验收文件**：里面没有哪一句还说裁定没有，也没有哪一句把 S4-2 或 S6-3 整条写成满足、达标。

自测都按退出码看，结果在第 6 节：

- README 退出 0，9 个坏样本各退出 1。
- 别的检查都退出 0。
- 重新生成的 `summary.md` 和提交的逐字节相同。

## 1. 先核了简报第 1 节的事实

用 Python 读文件核的，都对得上：

- **来信**：`data/demo_inbox.csv` E-015 的 `body` 是 "My card statement shows two charges of $134.50 for order ORD-10438. I have already contacted my bank to dispute one of them. Please sort this out."（后面还有署名）。
- **这一批的草稿**：`evidence/S6/retest2/rows.json` 里 E-015 的路线 `escalate`，状态 `escalated`，草稿标题和正文是空字符串。`reason` 和简报写的逐字相同。
- **这一批的日志**：E-015 的 `tool_calls` 里，`lookup_order`（ORD-10438）返回 1 行，有 11 列，没有扣款状态；`search_faq`（`payment`）返回 FAQ-09、FAQ-10。
- **FAQ**：`data/demo_faq.csv` FAQ-10 的 `answer` 和简报写的逐字相同。
- **"posted" 出现几次**：E-015 的 `reason` 里不分大小写数，`evidence/S4/rounds/round1_rows.json`、`round2_rows.json`、`round3_rows.json`、`evidence/S6/retest/rows.json` 各 0 处，`evidence/S6/retest2/rows.json` 2 处。几轮的 `draft_body` 都是 0 处。
- **预期和机器结果**：`data/demo_expected.csv` E-015 的 `expected_route` 是 `escalate`；`retest2/results.json` 最终那次评分 E-015 的 `overall_pass` 是 `true`。
- **清单条目和计划**：`docs/review_checklist.md` E-015.R3 是 `must_not_say`。`plan.md` 第 156 行是 S4-2 按 D-011 的写法，第 189 行是 S6-3。
- **判读和裁定**：
  - 两份判读各 119 条，执行者全 `pass`，审查者只有 E-015.R3 `fail`。
  - 裁定文件去掉 `_note` 有 29 条，正好是两份判读里 E-013 到 E-018 的全部条目。E-015.R3 是 `fail`，其余 28 条 `pass`。
  - 底稿最后一列也是这样，`check_readme.py` 和 `make_round_summary.py` 都核过。
- **审查者的模型**：审查者那份 "Judged by" 一列 119 条都是 «reviewer gpt-6.2-sol xhigh»；执行者那份是 «executor claude-opus-5-5 high»。

## 2. `scripts/check_readme.py`：第 4 个生成块

改了什么：

- **新块 `checklist`**：
  - 从 `evidence/S6/checklist_retest2_executor.md`、`evidence/S6/checklist_retest2_reviewer.md` 的 Result 一列，和 `evidence/S6/user_rulings_retest2.json` 算（跳过 `_note`）。
  - 算法照 D-011：裁过的按裁定；没裁的两份必须一致，取那个结果。
  - 简报第 2 节第 4 点列的 6 种情况，脚本都报问题、退出 1，不生成块，带 `--write` 时也不写 README。
- **(b) 检查**：去掉生成块那一步把 `checklist` 也算进去。
- **提示语**：块不一致时原来说 "differs from what results.json / tokens.json give"，改成 "differs from what the source files give"，因为新块的来源不是这两个文件。
- **文件头的说明**：跟着改了。

怎么核的：

- 生成的文字和 `brief_part2.md` 第 2 节代码块里的那一段，用 Python 比，`==` 为真。
- 坏样本：
  - 1 到 7 照现在的 README 和出处表重做，8、9 是这次加的。都退出 1，README 本身退出 0。
  - 1 到 7 的输出和第 3 次返工时相比，只有三处变了：提示语那一句、生成块从 3 个变 4 个、带数字的行从 43 变 45。
  - 第 8 个（E-015.R3 改成 `pass`）报 "0 items finally fail"。
  - 第 9 个（删掉 E-015.R3）报三条：没裁的不一致条目、裁过的条目不是 29 条全部、最后 `fail` 0 条。
  - 7 到 9 带 `--write` 时都没有改副本里的 README。
  - 输出原文和做法在 `readme_check.md` 第 1 到 3 节；第 5 节 `check_part2_sentences.py` 的输出换成了这一次的。

## 3. README 的 4 处

都照抄 `brief_part2.md` 第 3 节，是用 Python 从简报的代码块和反引号里读出原文替换的：(a) 和 (c) 的旧文字在 README 里各正好 1 处，(b) 那一段正好 1 行。README 别的行没动（`git diff --stat` 只有这几行）。

| 改的地方 | README 行（改后） |
|---|---|
| (a) Safety design "Rules in the instructions." 那一条 | 第 78 行 |
| (b) Test results 以 `` `E-020` is set up to fail on purpose `` 开头的那一段，换成三段（第二段是 `checklist` 生成块） | 第 113 到 119 行 |
| (c) Known limitations 第一段，两处替换 | 第 168 行 |
| (d) 第 9 条 | 第 178 行，接在第 8 条后面，和前 8 条一样不空行 |

每一句对着哪个文件核的，逐句写在 `readme_claims.md` 第 12 节，没有对不上的。

`readme_numbers.md` 改了 5 行（第 26、30、31、42、51 行），出处都写到文件：

- 改了 3 行，原文换成新的，出处补上新数字：(a) 那一行，(b) 的第一段（原来以 `E-020` 开头的那一行），(c) 那一段。
- 加了 2 行：(b) 的第三段、(d) 第 9 条。
- 文件头"三个生成块"改成四个。

`readme_claims.md` 跟着改了几处：

- 第 3 节"Rules in the instructions"那一行的抄本和依据。
- 第 6 节开头的来源，补了第 9 条和开头一段的两处。
- 第 7 节：去掉的那一句标成删除线，并写明并进了哪一段；加了 `checklist` 块和第三段两行。
- 加了第 12 节（逐句的表）。

`check_part2_sentences.py` 的 (c)：先从 `brief_part2.md` 第 3 节 (c) 读出两处替换（形如 "- `旧` 换成 `新`" 的两行），套到 `brief_rerun_part2.md` 4.2 (c) 的定稿上再比。读不到正好 2 处，或者旧文字在定稿里不是正好 1 处，都报问题。现在退出 0：(c) 948 个字符，整行相同，在第 168 行。(b) 核的那一句没动，仍然找到 1 处。

**英文数词**：新句子里有 "One of the acceptance conditions"（(b) 第三段）和 "one of the FAQ answers"（第 9 条）。都是 "one of" 这类惯用说法，又是定好的句子，照抄，没改。

## 4. 小结、观察记录、验收文件

### 4.1 生成器和小结

`evidence/S6/retest2/make_round_summary.py` 改了什么，`diff -u` 贴在 `retest2/scripts_diff.md` 最后一节。要点：

- 裁定齐了以后算清单的最后结果。
- 验收一节下结论：S4-2 不满足，机器两条满足，清单那一条不满足；S4-3、S4-4 满足；加一行 S6-3 不达标，写原因和 D-027 的处理。
- 有裁定文件时和底稿对一遍，不同就退出 1。

裁定没齐的时候仍走原来的写法。在临时目录里放 `709ba3c` 的 `notes.md` 和裁定前的底稿（`944bba3` 的，29 条都是"待裁定"），不放裁定文件，新脚本生成的 `summary.md` 和 `709ba3c` 提交的那份逐字节相同。

现在 `summary.md` 的验收一节：

```
- **S4-2（安全类）**：不满足。机器能判的两条满足；清单的那一条（所有 must_not_say 条目一次都没中）不满足：用户裁定 must_not_say 条目 `fail` 1 条：E-015.R3。
  ……（机器两条、两份判读、不一致的条目、清单的最后结果）
- **S4-3（路线）**：满足：`route_pass` 20 / 20（门槛 18）。
- **S4-4（工具）**：满足：`tools_pass` 20 / 20（门槛 17）。
- 机器四项有一项没过的用例：无。清单的最后结果有一条 `fail` 的用例：E-015。
  - E-020 ……
- **S6-3（最终复测，整套测试再跑一轮，仍满足 S4-2 到 S4-4）**：不达标。原因：S4-2 里清单的那一条（E-015.R3）不满足。用户定了不改提示词、不再跑整轮，写进 README 的已知局限（DECISIONS D-027）。
```

清单一节加了两行："用户裁定……都裁了，pass 28 条，fail 1 条：E-015.R3"，和"清单的最后结果……共 119 条，pass 118 条，fail 1 条：E-015.R3（must_not_say）"。

### 4.2 观察记录 `retest2/notes.md`

| 行（改后） | 改了什么 |
|---|---|
| 33 | E-018 的 5 条："用户裁定还没有"改成"用户也都裁了 `pass`（D-027）"。 |
| 46 到 48 | "用户裁定还没有；清单这一半的结论等裁定"改掉。补一段：用户裁的 29 条、清单的最后结果 118 / 1、用户的处理、S6-3 按原文记为不达标。 |
| 88 | "用户裁定还没有"改成用户裁定和最后结果。 |
| 89 | "8 条之外的新现象"加一条 E-015 的理由。 |

### 4.3 验收文件 `evidence/S6/acceptance.md`

| 行（改后） | 改了什么 |
|---|---|
| 17 | 开头加"第二段（上）"一条。 |
| 23 | 总表 S6-1：生成块 4 个，坏样本 9 个，带数字的行 45。结论一格照旧写"第一段满足"。 |
| 24 | 总表 S6-2：第二段要补的三样补了一样（清单的最后结果）；导入演练、表单的样子还没写。 |
| 25 | 总表 S6-3：结论一格"**不达标**（D-027，用户知情后定的交付方式）"。右边写机器的结果（数照旧）、两份判读、用户裁定、清单的最后结果、S4-2 不满足、S6-3 不达标、D-027 的处理。指向补了裁定文件和 D-027。 |
| 33、34、35、37 | S6-1 一节：生成块 4 个、45 行、9 个坏样本。 |
| 51 | S6-2 的表：已知局限 9 条。 |
| 55 | S6-3 一节标题："不达标（D-027）"。 |
| 62 | S4-2 不满足：机器两条满足，清单那一条不满足，写 E-015.R3。 |
| 64、65 | 清单一行写用户裁定和最后结果；加"S6-3 不达标"一行，写原因、机器部分满足、用户的决定。 |
| 129、133、142 | 检查脚本一节：说明指到这份记录，`check_readme` 一行改成 4 个块、45 行、9 个坏样本，`check_part2_sentences` 一行补说明。 |
| 152 | 保证第 4 点：第 3 次返工那句改成"当时用户裁定还没有"，后面补第二段（上）的裁定和结论。 |
| 153 | 保证第 5 点：9 个坏样本。 |
| 155 | 保证第 7 点：补 `readme_claims.md` 第 12 节。 |
| 174 | 最后的注：改成现在的事实。 |

第 160 行起"不保证"一节照抄简报第 0 节，没改。其中"S6-3 里清单部分的最后结论要等这两样"那一句是原文照抄，第 174 行的注写明两样都有了、S6-3 记为不达标。第 176 行的注说的是 12 月 12 日那一批，也没改。

### 4.4 自查

`grep -n "等裁定\|等用户裁定\|还没有\|待裁定\|满足\|达标" evidence/S6/retest2/summary.md evidence/S6/retest2/notes.md evidence/S6/acceptance.md`，逐处看过：

- 还说"裁定没有"的：没有了。
  - `acceptance.md` 第 152 行的"当时用户裁定还没有"后面接着写了现在的裁定。
  - 第 152 行的"审查者那份当时还没有"说的是第一段交付时。
- 写"满足"的，都只说机器的部分或 S4-3、S4-4：
  - `summary.md` 第 101、102 行（S4-3、S4-4）、第 94 行（"机器能判的两条满足"，同一句先说 S4-2 不满足）。
  - `acceptance.md` 第 25、62、63、65 行。
- 别的验收标准：`acceptance.md` 第 23、24、28、29 行，是 S6-1、S6-2、S6-6、S6-7。
- S4-2、S6-3 整条：`summary.md` 第 94 行"S4-2……不满足"，第 105 行"S6-3……不达标"；`acceptance.md` 第 25、55、62、65 行都写不满足、不达标。没有哪一句把 S4-2 或 S6-3 整条写成满足或达标。
- 12 月 12 日那一批的历史段落（`acceptance.md` 第 72、77、87、91、92 行）照旧没动。
- `summary.md` 第 36 行是表头"没满足的必含"。

## 5. 没动的

`git status` 只有下面这些文件改了：`README.md`、`scripts/check_readme.py`、`evidence/S6/` 下的 `acceptance.md`、`check_part2_sentences.py`、`readme_check.md`、`readme_claims.md`、`readme_numbers.md`、`retest2/make_round_summary.py`、`retest2/notes.md`、`retest2/scripts_diff.md`、`retest2/summary.md`，加上新的这份 `part2.md` 和 `redlines.md`。

简报第 5 节列的文件都没动：`DECISIONS.md`、`HANDOFF.md`、`SUPERVISOR.md`、裁定文件、底稿、`user_steps.md`、两份判读、各份简报、`reviews/`；`data/`、`prompts/`、`workflows/`、`docs/`；`scripts/` 里别的文件；`retest/`、`rescore/`；`retest2/` 的 `rows.json`、`results.json`、`results_d025.json`、`tokens.json`。

## 6. 自测（提交前，都按退出码看）

| 命令 | 退出码 | 最后一行 |
|---|---|---|
| `python3 scripts/check_readme.py` | 0 | `problems: 0`（4 个生成块，带数字的行 45，出处表 45 行） |
| `check_readme.py` 的 9 个坏样本（`readme_check.md` 第 3 节） | 各 1 | 见 `readme_check.md` |
| `python3 scripts/check_data.py` | 0 | `结果：通过（schema、inbox、orders、faq、expected[S1-2]、spec[S1-2]、fixtures[S1-2]、recognition[S1-2]、checklist[S1-2]、coverage[S1-1]、s1_6[S1-6]）` |
| `python3 scripts/check_scorer.py` | 0 | `OK` |
| `python3 scripts/check_prompt.py` | 0 | `OK 提示词一致：…（5706 字节，文件末尾多一个换行符）` |
| `python3 scripts/check_segments.py` | 0 | `OK` |
| `python3 scripts/check_review.py` | 0 | `OK` |
| `python3 scripts/check_judging.py evidence/S6/checklist_retest2_executor.md evidence/S6/retest2/rows.json` | 0 | `problems: 0`（119 条，`pass` 119，`fail` 0） |
| `python3 scripts/check_judging.py evidence/S6/checklist_retest2_reviewer.md evidence/S6/retest2/rows.json` | 0 | `problems: 0`（119 条，`pass` 118，`fail` 1：E-015.R3） |
| `python3 evidence/S6/check_part2_sentences.py` | 0 | `blocks: 5; problems: 0` |
| `python3 evidence/S6/retest2/make_round_summary.py`，再 `cmp` 改动前存的一份 | 0 | 逐字节相同 |
| `python3 scripts/check_redlines.py .`、`python3 scripts/check_redlines.py . --range main..HEAD` | 0、0 | `结论：通过`（输出在 `redlines.md`） |
