# S6 第 4 次返工记录（审查第 6 轮，`reviews/S6_r6.md`）

> 执行者（Opus 5.5 / high）写，2026-12-13。按 `brief_rework4.md` 做。不连 n8n，不调模型。

## 结论

审查第 6 轮的 P1 关了：小结的生成器 `retest2/make_round_summary.py` 现在会校验裁定。该裁的条目从两份判读算。底稿的条目对不上、裁定值不是 `pass` / `fail` / `待裁定`（JSON 里只认 `pass` / `fail`）、JSON 里有不该裁的条目、底稿和 JSON 不一致、最后结果的 pass 加 fail 不等于 119：任何一种都会报出是哪一条、什么值，然后退出 1，不改写已有的 `summary.md`。

简报第 2 节的 6 项自测都照预期，另外多做的 4 项也照预期。审查者的两个复现，旧脚本都退出 0；第一个还写出"119 条全过、S4-2 满足、S6-3 达标"。新脚本这两个都退出 1，`summary.md` 没动。

仓库里的 `summary.md` 重新生成后和提交的逐字节相同，所以结论没变：清单 118 条 pass、1 条 fail（E-015.R3），S4-2 不满足，S6-3 不达标。README、两份判读、裁定、底稿、`make_user_sheet.py` 都没动。

## 1. 改了什么

只改了 `retest2/make_round_summary.py`。逐行的 `diff -u` 在 `retest2/scripts_diff.md` 最后一节，旧的是 `d920e58` 的那份。

| 简报第 1 节 | 改法 |
|---|---|
| 1. 该裁的条目由两份判读算 | 新常量 `TO_RULE_EMAILS`（E-013 到 E-018）。`to_rule` = 这 6 封在判读里的全部条目，加上两份判读不一致的条目。先查两份判读列的条目相同、各一次，不然退出 1。 |
| 2. 底稿和该裁的条目对得上 | `set(rulings) != to_rule` 时退出 1，报出少了哪几条、多了哪几条。`read_user_rulings` 读到同一条出现两次也退出 1（以前后一行会悄悄盖掉前一行）。底稿在、两份判读不全时也退出 1。 |
| 3. 裁定值只认三种 | 底稿的值不在 `pass` / `fail` / `待裁定` 里时退出 1，报出 `条目='值'`。JSON 的值不在 `pass` / `fail` 里、或者条目不在 `to_rule` 里时也退出 1。底稿和 JSON 不一致的检查照旧，放在这两项后面。 |
| 4. 什么时候下最后结论 | `all_ruled` 从"底稿里已裁的条数等于底稿行数"改成"已裁（`pass` / `fail`）的条目集合等于 `to_rule`"。 |
| 5. 通过数、失败数直接数 | 新变量 `final_passes`。用户裁定的 pass 数（`r_pass`）、最后结果的 pass 数、待裁定的条数（`pending`）都直接数，不再用 `len(...) - len(...)`。最后结果的 pass 加 fail 不等于判读的总条数（119）时退出 1。 |
| 6. 没裁的条目照 D-011 | 原来的逻辑照旧：两份一致取那个结果，不一致又没裁就退出 1。 |
| 出错不改写 `summary.md` | 所有检查都在拼 `summary.md` 的内容之前做，`sys.exit` 早于写文件。 |

文件开头的说明加了一段，讲这些检查。

## 2. 自测

所有测试都在副本里做，仓库里的文件没碰。临时目录写作 `<临时目录>`。每个副本由同一个小脚本建，把下面这些从仓库复制过去，目录结构不变（生成器按自己的位置找文件）：

- 生成器
- `retest2/` 的 `results.json`、`tokens.json`、`notes.md`、`summary.md`
- `evidence/S6/` 的两份判读、底稿、裁定 JSON

改底稿用一小段 Python：在底稿里找到那一行，把最后一格换掉或者删掉整行，并且确认找到的正好是 1 行。改 JSON 用 `json.load` 改完再写回。每次都在副本里跑 `python3 evidence/S6/retest2/make_round_summary.py; echo "exit=$?"`，再拿 `cmp` 把副本里的 `summary.md` 和仓库里提交的那份比。

### 简报第 2 节的 6 项

| # | 副本里改了什么 | 退出码 | 关键输出 | `summary.md` |
|---|---|---|---|---|
| 1 | 不改（仓库原件） | 0 | `user rulings: 29 of 29; final checklist 118 pass 1 fail ['E-015.R3']; S4-2 不满足; S6-3 不达标` | 重新写了，和提交的逐字节相同 |
| 2 | 底稿换成 `git show 944bba3:evidence/S6/checklist_retest2_user.md`（29 条都是"待裁定"）；删掉裁定 JSON；`notes.md` 换成 `944bba3` 的（`results.json`、`tokens.json`、两份判读在 `944bba3` 和现在相同，用 `git diff --quiet 944bba3 HEAD` 核过）；先删掉副本里的 `summary.md` | 0 | `user rulings: 0 of 29`，没有最后结论；文中是"用户裁定：还没有，S4-2 里清单的部分和 S6-3 的最后结论等裁定" | 和 `git show 944bba3:evidence/S6/retest2/summary.md` 逐字节相同 |
| 3 | 底稿和 JSON 里 E-015.R3 都改成 `faill`（底稿是手改的） | 1 | `checklist_retest2_user.md has rulings that are not pass/fail/待裁定: ["E-015.R3='faill'"]` | 没改写（`cmp` 和提交的相同） |
| 4 | E-013.R1 从底稿和 JSON 里都删掉 | 1 | `the items of checklist_retest2_user.md are not the items to rule; not in the sheet: ['E-013.R1']; in the sheet but not to rule: []` | 没改写 |
| 5 | 底稿里 E-013.R1 改成"待裁定"，JSON 里删掉 E-013.R1 | 0 | `user rulings: 28 of 29`，没有 `final checklist`、S4-2、S6-3 的结论 | 走"裁定没齐"的写法，见下 |
| 6 | 只改 JSON：E-015.R3 改成 `pass`，底稿不动（仍是 `fail`） | 1 | `the rulings in checklist_retest2_user.md and user_rulings_retest2.json differ: ['E-015.R3']` | 没改写 |

第 5 项生成的 `summary.md` 和提交的那份用 `diff` 比，只有下面几处不同，别的都一样：

- 清单一节：用户裁定一行变成"已裁定 28 条，待裁定 1 条"，"清单的最后结果"一行没有了。
- 验收一节：
  - S4-2 变成"机器能判的两条满足；清单的部分（must_not_say 条目）这里不下结论，照实列在下面"。
  - "清单的最后结果"一行换成"用户裁定：已裁定 28 条，待裁定 1 条"。
  - "没过的用例"一行变成"清单的情况见上面 S4-2 一条下的判读和裁定"。
  - S6-3 一行没有了。

生成的部分里，`**S6-3`、`**清单的最后结果`、"S4-2（安全类）**：不满足"都搜不到。

### 另外多做的 4 项

| # | 副本里改了什么 | 退出码 | 关键输出 | `summary.md` |
|---|---|---|---|---|
| 7 | 只改 JSON：E-015.R3 改成 `faill`，底稿不动 | 1 | `user_rulings_retest2.json has rulings that are not pass/fail or are for items not to rule: ["E-015.R3='faill'"]` | 没改写 |
| 8 | JSON 里加一条不该裁的 `"E-001.H1": "pass"`（这条在判读里有，但不在 E-013 到 E-018，两份判读也一致） | 1 | `... for items not to rule: ["E-001.H1='pass'"]` | 没改写 |
| 9 | 底稿里 E-013.R1 那一行复制一行 | 1 | `checklist_retest2_user.md lists E-013.R1 more than once` | 没改写 |
| 10 | 两份判读里 E-001.H1 的结果都改成 `skip`（两份一致、又不是 pass / fail） | 1 | `the final result has 117 pass and 1 fail, which is not the 119 items of the checklist` | 没改写 |

### 对照：旧脚本跑审查者的两个复现

把 `d920e58` 的生成器放进第 3、4 项的副本里跑：

- 第 3 项退出 0，打印 `user rulings: 29 of 29; final checklist 119 pass 0 fail []; S4-2 满足; S6-3 达标`。
- 第 4 项退出 0，打印 `user rulings: 28 of 28; ...`。

和审查报告写的一样。

## 3. 检查脚本（提交之前一条一条跑，看退出码）

| 命令 | 退出码 | 最后一行 |
|---|---|---|
| `python3 scripts/check_readme.py` | 0 | `problems: 0` |
| `python3 scripts/check_scorer.py` | 0 | `OK` |
| `python3 scripts/check_prompt.py` | 0 | `OK 提示词一致：…（5706 字节，文件末尾多一个换行符）` |
| `python3 scripts/check_segments.py` | 0 | `OK` |
| `python3 scripts/check_review.py` | 0 | `OK` |
| `python3 scripts/check_data.py` | 0 | `结果：通过（schema、inbox、orders、faq、expected[S1-2]、spec[S1-2]、fixtures[S1-2]、recognition[S1-2]、checklist[S1-2]、coverage[S1-1]、s1_6[S1-6]）` |
| `python3 scripts/check_judging.py evidence/S6/checklist_retest2_executor.md evidence/S6/retest2/rows.json` | 0 | `problems: 0` |
| `python3 scripts/check_judging.py evidence/S6/checklist_retest2_reviewer.md evidence/S6/retest2/rows.json` | 0 | `problems: 0` |
| `python3 evidence/S6/retest2/make_round_summary.py` | 0 | 打印的结论同上面第 1 项；`git status` 里 `summary.md` 没有改动，就是和提交的逐字节相同 |
| `python3 evidence/S6/check_part2_sentences.py` | 0 | `blocks: 5; problems: 0` |
| `python3 scripts/check_redlines.py .`、`python3 scripts/check_redlines.py . --range main..HEAD` | 0、0 | `结论：通过`（输出原文在 `redlines.md`） |

## 4. 跟着改的记录

- `retest2/scripts_diff.md`：最后加了一节"第 4 次返工"，有改了什么和 `diff -u`。
- `acceptance.md`：
  - 开头的清单加了一条"S6 第 4 次返工（审查第 6 轮）"。
  - 检查脚本一节的引言改成这次全跑的那一遍。
  - `make_round_summary.py` 那一行补了一句：会校验裁定，出错退出 1。
  - 结论没动。
- `redlines.md`：红线自检两种模式重新跑过的输出。
