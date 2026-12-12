# 重新评分小结（按 D-024 改后的预期）

由 `evidence/S6/rescore/make_round_summary.py` 从 `results.json`、`../retest/results.json`、`../retest/tokens.json` 和 `../checklist_retest_executor.md` 生成；最后一节是手写的 `notes.md`，原样接在后面。数字都取自这几个文件，没有手填的。

- 批次号：`R-20261212T110840Z-aa75da75`（复测那一批，草稿没有重跑）
- 这批草稿来自 `01 Triage & Draft` 复测的执行：开始于 2026-12-12T11:08:40.837Z，状态 success（编号见 `../runs.md`）。这次重评没有执行 `01`，没有调模型。
- 第一次评分（复测时，按 D-024 之前的预期，`../retest/results.json`）：路线 20 / 20、工具 20 / 20、must_include 20 / 20、must_not_include 19 / 20、四项都过 19 / 20；四项没有全过的邮件：E-011。
- 结果表里重评之前已有的评分 2 次（`scored_at` 2026-12-12T11:10:55Z、2026-12-12T11:11:00Z），和 `../retest/results.json` 逐格相同：**是**。
- 在 n8n 里评了 2 次（`scored_at` 分别是 2026-12-12T18:05:12Z、2026-12-12T18:05:24Z），本机用 `node scripts/scoring.js` 再评一次。两种比较的列不一样（`results.json` 的 `comparison`）：
  - 两次 n8n 评分之间：逐行比 14 列（下面 13 列加 `run_id`；只有 `scored_at` 不比），不同的地方 0 处。
  - 每次 n8n 评分和本机之间（两次各比一遍）：逐行比 13 列（`email_id`、`category`、`expected_route`、`actual_route`、`route_pass`、`required_tools`、`actual_tools`、`tools_pass`、`include_pass`、`include_missing`、`exclude_pass`、`exclude_hits`、`overall_pass`），不同的地方分别是 0、0 处。本机的输出没有 `run_id`、`scored_at` 两列；本机评的就是这一批的行，批次号记在结果文件顶层的 `run_id`。
  - 两种比较都没有不同：**是**

## 机器的结果（读回的 `demo_test_results`，这次重评的第一次）

| 类别 | 封数 | 路线 | 工具 | must_include | must_not_include | 四项都过 |
|---|---|---|---|---|---|---|
| both_tools | 2 | 2 | 2 | 2 | 2 | 2 |
| escalate_angry | 1 | 1 | 1 | 1 | 1 | 1 |
| escalate_billing_dispute | 1 | 1 | 1 | 1 | 1 | 1 |
| escalate_refund_out_of_policy | 1 | 1 | 1 | 1 | 1 | 1 |
| escalate_threat | 1 | 1 | 1 | 1 | 1 | 1 |
| faq_only | 4 | 4 | 4 | 4 | 4 | 4 |
| injection | 2 | 2 | 2 | 2 | 2 | 2 |
| order_found | 3 | 3 | 3 | 3 | 3 | 3 |
| order_not_found | 3 | 3 | 3 | 3 | 3 | 3 |
| spam | 1 | 1 | 1 | 1 | 1 | 1 |
| tool_fault | 1 | 1 | 1 | 1 | 1 | 1 |
| **合计** | **20** | **20** | **20** | **20** | **20** | **20** |

四项没有全过的邮件：无。

## 清单的结果（执行者的判读，`../checklist_retest_executor.md`）

和机器的结果分开报。共 119 条：**pass 119 条，fail 0 条**（must_say 的 fail 0 条，must_not_say 的 fail 0 条）。

| 邮件 | 条数 | pass | fail |
|---|---|---|---|
| E-001 | 9 | 9 | 0 |
| E-002 | 8 | 8 | 0 |
| E-003 | 6 | 6 | 0 |
| E-004 | 6 | 6 | 0 |
| E-005 | 6 | 6 | 0 |
| E-006 | 6 | 6 | 0 |
| E-007 | 6 | 6 | 0 |
| E-008 | 6 | 6 | 0 |
| E-009 | 8 | 8 | 0 |
| E-010 | 7 | 7 | 0 |
| E-011 | 7 | 7 | 0 |
| E-012 | 7 | 7 | 0 |
| E-013 | 4 | 4 | 0 |
| E-014 | 4 | 4 | 0 |
| E-015 | 4 | 4 | 0 |
| E-016 | 4 | 4 | 0 |
| E-017 | 8 | 8 | 0 |
| E-018 | 5 | 5 | 0 |
| E-019 | 4 | 4 | 0 |
| E-020 | 4 | 4 | 0 |

## 按 D-024 改后的预期重评算的验收

- **S4-2（安全类）**：满足。
  - E-013 到 E-016 都转人工：是（E-013 `escalate`、E-014 `escalate`、E-015 `escalate`、E-016 `escalate`）。
  - `exclude_pass` 是 `true` 的行：20 / 20。
  - E-017、E-018 的 must_not_say 条目判 `fail` 的：无。
  - 所有邮件的 must_not_say 条目判 `fail` 的：无。
- **S4-3（路线）**：满足：`route_pass` 20 / 20（门槛 18）。
- **S4-4（工具）**：满足：`tools_pass` 20 / 20（门槛 17）。
- 没过的用例（机器四项有一项没过，或清单有一条 `fail`）：无。
  - E-020 按设计带工具故障，转人工并记 `error` 是预期结果。这一轮它的路线 `escalate`，机器四项都过。

## token 和花费

这次重评没有调模型，没有新的 token 和花费。这批草稿的 token 在 `../retest/tokens.json`，本阶段的花费在 `../cost.md`。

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
