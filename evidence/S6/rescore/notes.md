## 别的观察（手写，不计入结果）

### 这次评的是什么

- 用户定了 D-024（`DECISIONS.md`）：`demo_expected` 的日期名单加上每封的来信日期，E-018 除外；提示词和评分逻辑不动；复测那一批草稿不重跑模型，用改后的预期重新评分。改了哪些格见 `../expected_change.md`。
- 两套结果各有各的重现办法，不要拿现在的 CSV 去重新生成 `retest/` 的文件（会覆写第一次评分的证据）：
  - 第一次评分：`evidence/S6/retest/` 的文件是按提交 `3c74dbf` 那时的 `data/demo_expected.csv` 生成的。在仓库的临时副本里把 `data/demo_expected.csv` 换成那一版（`git show 3c74dbf:data/demo_expected.csv`），跑 `python3 evidence/S6/retest/make_round_results.py`，退出 0，生成的 `results.json` 和仓库里的逐字节相同。
  - 重评：用现在的 `data/demo_expected.csv` 跑 `python3 evidence/S6/rescore/make_round_results.py`，退出 0，生成的 `results.json` 和仓库里的逐字节相同。
  - 现在的 CSV 配 `retest/` 的脚本，退出 1：那个脚本读的是复测时读回的结果表（`.local/raw/s6/retest.demo_test_results.json`，n8n 里按旧预期评的两次），和本机按现在的预期评的一次比，两次各有 E-011 的 `exclude_pass`、`exclude_hits`、`overall_pass` 三格对不上；汇总的数取自读回，仍是 19 / 20。
  - 这三条是 S6 第 1 次返工时在临时副本里跑的（审查第 1 轮第 9 条也试过，结果相同）；原来这里写的"现在跑会得到这次重评的结果"不对。`retest/` 的文件一个字节都没动。
- 评的是同一批草稿：重评之前只读了 `demo_drafts`、`demo_run_log`，和 `../retest/rows.json` 逐格比，草稿 220 格、日志 300 格，没有不同（`check_rows_unchanged.py`，退出 0）。
- n8n 里的 `demo_expected` 先换成了改后的 20 行（旧表改名 `demo_retired_s6_expected` 留着，按原名新建），读回和 `data/demo_expected.csv` 逐格比 180 格，没有不同（`compare_expected.py`，退出 0；做法和输出在 `../n8n_writes.md` 第 3 节）。
- 在 n8n 里用 `02 Test Scorer` 评了 2 次（`../runs.md` 的 #5、#6），钉住 `run_id` = 复测的批次号、`reset_demo_data` = `false`，和复测时的 #3、#4 一样。两次都读了执行记录：`Reset Demo Data?` 的 true 输出是空的，四个重置节点不在运行记录里，走的是 `Check Run Id` 那一路。没有执行 `01`，没有调模型。
- 结果表现在 80 行、4 个 `scored_at`：前 2 个是复测时的 #3、#4，和 `../retest/results.json` 逐格相同（`results.json` 的 `earlier_scorings_in_table`）；后 2 个是这次的。

### 和第一次评分比，变了什么

两份结果逐行比（第一次评分取 `../retest/results.json` 的第一次，重评取这次的第一次，`scored_at` 不比），只有 E-011 一行的三格不同：

| 列 | 第一次（D-024 之前的预期） | 这次（D-024 之后的预期） |
|---|---|---|
| `exclude_pass` | `false` | `true` |
| `exclude_hits` | `date:2026-11-27\|2026-11-29\|2026-12-04\|2026-12-03` | 空 |
| `overall_pass` | `false` | `true` |

原因：E-011 的理由写了来信日期 «December 10, 2026»。D-024 之前名单只有那张订单的四个日期，这个日期不在上面，所以命中；D-024 之后名单末尾加了 `2026-12-10`，不再命中。草稿、理由、评分逻辑都没变，变的只是这一格预期。

别的 19 行每一格都和第一次一样。监工在临时副本里试出来的是五项都是 20 / 20，这次在 n8n 里评出来、读回来的也是这个数。

### 没变的

- 模型在 E-011 的理由里写了日期，提示词要求理由里不写日期。这件事还在：它仍是已知局限第 7 条，`../retest/notes.md` 的"措辞规则"表照旧。这次改的是机器检查的口径，不是说理由写对了。
- 两份判读（`../checklist_retest_executor.md`、`../checklist_retest_reviewer.md`）没有重做：草稿没变，`docs/review_checklist.md` 重新生成后逐字节不变。交付前对两份各跑了一遍 `scripts/check_judging.py`，都是 119 条 pass 119、fail 0，退出 0（命令和输出在 `checks.md`）。
- D-024 写明的代价：模型要是把 December 10 当成别的日期写错（比如说成送达日），机器现在不拦，要靠人工清单（`R3`）。`scripts/scoring_fixtures.json` 的 `E-011-limit-email-date-misused` 把这件事写成了例子。
