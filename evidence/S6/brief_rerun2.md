# S6 简报补充 5：E-018 改回 `date:none`（D-026），新一批再评分 1 次

> 第八任监工写，2026-12-13。给 S6 的执行者（Opus 5.5 / high），接着补充 4 的第一步做。先读 `DECISIONS.md` 的 D-026，再读本文件。
> 本文件和补充 4（`brief_rerun.md`）有出入的地方以本文件为准；没提到的照补充 4。

## 0. 一句话

新一轮跑完以后，用户说"E-018 改回去"（D-026）。新跑的这一批 `R-20261213T132149Z-6e14075c` 留着，它是最终复测。E-018 的预期回到 D-024 的样子（`date:none`）。仓库里把 E-018 的改动撤掉，n8n 里把表换回去，对新一批再评分 1 次，然后再 `ask`。

## 1. 最要紧的四条

1. **不重置，不执行 `01 Triage & Draft`，不调模型。**这一步的花费应当是 0。每次执行 `02` 之前先确认这次走的是评分、不是重置。
2. **结果是多少写多少。**
3. `evidence/S6/retest/`、`evidence/S6/rescore/` 仍然一个字节都不动。
4. 补充 4 第 1 节第 4 条列的文件（README、分镜、`acceptance.md`、`readme_*.md`、两份判读、给用户的材料）这一步仍然不碰。

## 2. 仓库里撤掉 E-018 的改动

1. 这 6 个文件恢复成提交 `7812467` 时的内容，逐字节相同：`data/demo_expected.csv`、`scripts/case_spec.json`、`scripts/check_data.py`、`scripts/scoring_fixtures.json`、`docs/contract.md`、`evidence/S1/coverage.md`。恢复完 `git diff 7812467 -- <这 6 个文件>` 应当没有输出。不要在这些文件里加"改过又改回"的说明，经过记在 `DECISIONS.md` 和 `expected_change.md`。
2. `evidence/S6/expected_change.md`：经过不删。`a575ad4` 加的那一节留着，后面再加一节：D-026 把 E-018 这 2 格改回去了，改前、改后照列；现在的 CSV 和提交 `3c74dbf` 那份比又是 37 格（18 + 19），和 D-024 返工之后相同；现在的 CSV 和 `7812467` 的逐字节相同。前面说到 E-018 的句子照现在的事实再理一遍：E-018 最后没有改；中间 D-025 改过，D-026 改回。原因只用 D-025、D-026 里的话。
3. `evidence/S6/expected_change_table.py`：`a575ad4` 里跟着改过的话，改到对现在的 CSV 能退出 0，改了什么写进 `expected_change.md` 或 `retest2/checks.md`。
4. `evidence/S6/retest2/checks.md`：文件头加一句，说明前面记的是 D-025 那时的检查；后面加一节记这次恢复以后的检查。
5. 恢复以后跑：`scripts/check_data.py`、`scripts/check_scorer.py`、`scripts/check_prompt.py`、`scripts/check_segments.py`、`scripts/check_review.py`、红线自检两种模式，按退出码看。`check_data.py` 退出 0 才往下做 n8n 的部分。

## 3. n8n 里把表换回去：2 次改名，不新建

昨天 D-024 那张表（E-018 是 `date:none`）现在叫 `demo_retired_s6b_expected`，内容正是现在要的。

1. 只读：读 `demo_retired_s6b_expected`，和恢复后的 `data/demo_expected.csv` 逐格比，应当差 0 格。有差就 `ask`，不往下。
2. 现在的 `demo_expected`（今天建的，E-018 带日期）改名成 `demo_retired_s6c_expected`。
3. `demo_retired_s6b_expected` 改名回 `demo_expected`。
4. 读回 `demo_expected`，逐格比：对现在的 CSV 差 0 格。`.local/n8n_ids.json` 先备份再改，两张表的编号各归各的名字。
5. 改名报错、或者改完按名字找到的不是预期的那一张：`ask`，不要自己另建表。
6. 四个工作流不改（它们按表名找表）。别的表不碰。

做完以后等用户删的旧表仍是 11 张：多出来的是今天建的那张（`demo_retired_s6c_expected`），`demo_retired_s6b_expected` 这个名字不再有。

## 4. 对新一批再评分 1 次

1. 评之前只读 `demo_drafts`、`demo_run_log`，和 `evidence/S6/retest2/rows.json` 逐格比，应当一格不差。有差就 `ask`。
2. `02 Test Scorer`，`test_workflow` 钉住 `Run Scorer`、`Scorer Settings`（`run_id` = `R-20261213T132149Z-6e14075c`，`reset_demo_data` = `false`），1 次。
3. 读带节点数据的执行记录：四个重置节点没有运行；`Read Expected` 的输出里 E-018 那一行的 `must_not_include` 是带 `date:none` 的那一串（说明评分读的是换回去的表）。
4. 读回 `demo_test_results`：应当是 40 行、2 个 `scored_at`；前一个的 20 行和第一步读回的一格不差。
5. 本机用 `node scripts/scoring.js` 加恢复后的 `data/demo_expected.csv` 评 1 次，和这次 n8n 的逐行比。
6. 把 n8n 的两次评分逐列比（`scored_at` 除外），写明相同还是不同、不同在哪。监工看过新一批 E-018 的草稿和理由，里面没有日期，估计两次相同；这只是给你对数用的，以评出来的为准。
7. 做完四个工作流各取一份，和导出逐字节相同。按工作流 ID 查执行列表：这一步只多 `02` 的 1 次。

这一步 n8n 里一共：写操作 2 次（两次改名），执行 1 次。多做任何一次之前先 `ask`。

## 5. 证据

- `evidence/S6/retest2/results.json` 放最终的结果：这次的 n8n 评分加本机（恢复后的 CSV）。第一次评分（13:23:29Z，按 D-025 那时的预期）的结果另存成 `evidence/S6/retest2/results_d025.json`，内容照原样，文件里或 `notes.md` 里写明它按的是哪一份预期（提交 `a575ad4` 的 CSV）。
- `summary.md` 按最终的结果生成，写明这一批在 n8n 里评过 2 次、各按哪份预期、两次是否相同。
- `notes.md` 加一段经过：D-025 改了 E-018、跑了这一轮、评了第 1 次；D-026 改回、换回表、评了第 2 次。
- `runs.md`、`n8n_writes.md`、`cost.md` 接着往下记（这一步花费 0）。
- 脚本改了哪些，接着记在 `retest2/scripts_diff.md`。

## 6. 提交，然后再 `ask`

报告的内容同补充 4 第 6.4 节，数字用最终的（第 2 次评分），另外写：

- 两次评分是否相同；
- 换回表的读回比对结果，现在各张 `demo_expected` 相关的表叫什么名字；
- 6 个文件是否和 `7812467` 逐字节相同；
- 这一步 n8n 写了几次、执行了几次。

然后等监工回复再做第二步（README、分镜、判读等）。
