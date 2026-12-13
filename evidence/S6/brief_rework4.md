# S6 第 4 次返工说明：审查第 6 轮（`reviews/S6_r6.md`）的 1 条 P1

> 第八任监工写，2026-12-13。给 S6 的执行者（Opus 5.5 / high），接着原来的对话做。先读 `reviews/S6_r6.md`，再读本文件。
> 这一次不连 n8n，不调模型。只改一个生成脚本和它的记录。README、验收的结论、两份判读、裁定都不变。

## 0. 结论先说

第 6 轮：不通过，P0 0、P1 1。现在提交的 README、小结、验收文件写的都对（118 条 pass、1 条 fail，S4-2 不满足，S6-3 不达标），审查者逐条核过。P1 是小结的生成器 `evidence/S6/retest2/make_round_summary.py` 不校验裁定：裁定值写错（比如把 `fail` 拼成 `faill`）或者少了一条该裁的，它照样退出 0，还会写出"清单 119 条全部通过、S4-2 满足、S6-3 达标"。监工读了代码，属实：

- 第 101 到 108 行：凡是不等于"待裁定"的值都算已裁，只比底稿和 JSON 一不一致。
- 第 123 到 135 行：只把等于 `fail` 的算进失败，别的值都当成没失败；"都裁了"是按底稿里现有的行数的，不是按该裁的条目数的。
- 通过数是总数减失败数算出来的。

监工这边已经改了的（你不用管）：`evidence/S6/make_user_sheet.py` 加了校验，裁定 JSON 里的值不是 `pass` / `fail`、或者条目编号不在底稿里，报错退出 1、不写文件；`DECISIONS.md` D-027 里引用计划章节的一处笔误（4.3 改成 3.3）。

## 1. 要改成什么样

只改 `evidence/S6/retest2/make_round_summary.py`：

1. **该裁的条目由两份判读算，不由底稿算。** 该裁的条目 = E-013 到 E-018 这 6 封的全部条目，加上两份判读结果不一致的条目（D-011）。按现在的文件是 29 条。
2. **底稿和该裁的条目要对得上。** 底稿（`checklist_retest2_user.md`）里的条目编号集合必须等于第 1 点算出来的集合；多了、少了都报错，退出码不是 0，不写 `summary.md`。
3. **裁定值只认三种。** 底稿"用户裁定"一列只能是 `pass`、`fail`、`待裁定`；裁定 JSON（有的话）里的值只能是 `pass`、`fail`，条目编号必须在该裁的条目里。有别的值或者别的编号：报错，退出码不是 0，不写 `summary.md`（已有的 `summary.md` 保持原样，不要先清空再报错）。底稿和 JSON 不一致照旧报错。
4. **什么时候下最后结论。** 该裁的条目每一条都是 `pass` 或 `fail` 才下结论（清单的最后结果、S4-2、S6-3）。有"待裁定"的：照现在"裁定没齐"的写法生成（已裁定几条、待裁定几条，结论等裁定）。
5. **通过数、失败数都直接数。** 最后结果里 `pass` 的条数和 `fail` 的条数各自数出来，两个加起来必须等于清单的总条数（119），不等就报错。不再用总数减失败数。
6. 没裁的条目（另外 90 条）照 D-011：两份判读一致就取那个结果；不一致又不在该裁的条目里，这种情况按第 1 点不会出现，出现了报错。

别的行为不变。

## 2. 自测（都在临时目录的副本里做，记下命令、退出码、关键输出）

1. 仓库里的原件：重新生成，退出 0，`summary.md` 和提交的逐字节相同（结论仍是 E-015.R3 不过、S4-2 不满足、S6-3 不达标）。
2. 裁定之前的底稿（`git show 944bba3:evidence/S6/checklist_retest2_user.md`，没有裁定 JSON）：退出 0，生成的 `summary.md` 和 `944bba3` 的那份逐字节相同。
3. 审查者的第一个复现：副本里把裁定 JSON 和底稿里 E-015.R3 的值都改成 `faill`（底稿要手改，监工的 `make_user_sheet.py` 现在不肯生成这种底稿了）。应当：退出码不是 0，报出是哪一条、什么值；`summary.md` 没有被改写。
4. 审查者的第二个复现：副本里把 E-013.R1 从裁定 JSON 和底稿里都删掉。应当：退出码不是 0（底稿和该裁的条目对不上）；`summary.md` 没有被改写。
5. 少裁一条：副本里把 E-013.R1 在底稿里改成"待裁定"、从 JSON 里删掉。应当：退出 0，生成"裁定没齐"的写法（已裁定 28 条、待裁定 1 条），没有 S4-2、S6-3 的最后结论。
6. 只有 JSON 写错、底稿没动（JSON 里 E-015.R3 改成 `pass`）：照旧报底稿和 JSON 不一致，退出码不是 0。

## 3. 跟着改的记录

- `evidence/S6/retest2/scripts_diff.md`：生成器这次改了什么。
- `evidence/S6/rework4.md`（新建）：改了哪几处、上面 6 项自测的命令和结果。
- `evidence/S6/acceptance.md`：开头的清单里加一条"S6 第 4 次返工（审查第 6 轮）"，一两句；检查脚本一节里 `make_round_summary.py` 那一行如果要补就补。结论不动。
- `summary.md` 的内容不应该变；变了就说明改出了别的差别，查清楚再交。

## 4. 不动的

README、`docs/`、`scripts/`、`data/`、`prompts/`、`workflows/`、两份判读、`evidence/S6/user_rulings_retest2.json`、`evidence/S6/checklist_retest2_user.md`、`evidence/S6/make_user_sheet.py`、`DECISIONS.md`、`HANDOFF.md`、各份简报、`reviews/`、`retest2/` 的 `rows.json`、`results.json`、`results_d025.json`、`tokens.json`、`notes.md`。

## 5. 交付

- 按退出码看：`check_readme`、`check_data`、`check_scorer`、`check_prompt`、`check_segments`、`check_review`、两份 `check_judging`、`check_part2_sentences`、红线自检两种模式；重新生成 `summary.md` 后和提交的逐字节相同。
- 提交在 `s6` 分支上，不 push。做完 `worker_done`，报告开头给结论。
