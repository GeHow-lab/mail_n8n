# S6 第 2 次返工（审查第 2 轮复核）

按 `reviews/S6_r2.md` 和 `evidence/S6/brief_rework2.md` 做。开始 2026-12-12T19:16:18Z。只换了说明里点到的 README 句子和它们在两张出处表里的抄本，句子照监工定好的抄，没有新写别的句子；没连 n8n，没动数据、工作流、提示词、脚本、合同、分镜，`rework1.md` 不改。

## 结论

- 审查第 2 轮新报的 P0 3 条都照返工说明改了：README 第 62、74、75、77、149 行。
- 换句子之前按导出核过说明里的事实：三个工作流里所有写表的数据表节点和操作（第 3 节），和 `Updated One Row?` 的条件（`workflows/03_draft_review.json`），都和说明一致，没有要 `ask` 的。
- 自测都按退出码过了（第 4 节）。

## 1. 每处改了哪一行

行号是改后的 `README.md`。

| 条 | README | 改了什么 | 出处表 |
|---|---|---|---|
| 1（转人工不是发邮件） | 第 62 行 | 第二句 "The workflow itself sends an email to a person, whatever the model chose, in 4 cases:" 换成 "The workflow itself marks the email for human review (route `escalate`) in 4 cases:"，后面四种情况不动（整行和说明第 1 节逐字相同） | `readme_claims.md` 第 2 节那一行；`readme_numbers.md` 那一行（数字 4 没变，出处补了这次改的原因） |
| 2（`Message Not Updated` 的条件） | 第 74 行 | 最后加一句 "If the update reports any other number of rows, or the reported row's id, status or review time does not match, the submission ends on `Message Not Updated` and no log row is written." | `readme_claims.md` 第 3 节那一行；`readme_numbers.md` 那一行（这一行原来就带数字，新加的那一句不带数字，照 `check_readme.py` 的规则按整行进表，抄本换成新的整行） |
| 2 | 第 75 行 | 最后一句换成 "The success message and the message shown when `Updated One Row?` does not confirm the update (`Message Not Updated`) also show the matched id." | 同上，两张表各一行 |
| 2 | 第 77 行 | 最后一句换成 "A review adds 1 `review` row once `Updated One Row?` has confirmed the update; a refused form submission, or an update that `Updated One Row?` did not confirm (`Message Not Updated`), writes no log row." | 同上，两张表各一行 |
| 3（首次运行各步写哪些表） | 第 149 行 | 第一句换成说明第 3 节那一句（第 1 步重置、第 2 步给 `demo_drafts`、`demo_run_log` 加行并改 `demo_inbox`、第 3 步给 `demo_test_results` 加行、第 4 步写 `demo_drafts`、`demo_run_log`），第二句 "If the project you imported into …" 不动 | `readme_claims.md` 第 5 节那一行；`readme_numbers.md` 那一行（"step 1" 到 "step 4"，各步的节点和操作） |

第 2 条的三句，依据一栏都写上了三个字段的条件：`Update Draft` 报回正好 1 项，并且这 1 项的 `draft_id`、`status`、`reviewed_at` 分别等于 `found_draft_id`、`new_status`、这次提交的 `reviewed_at`；不成立就走 `Message Not Updated`，不写日志。报回 1 行但三样有一样不对，也走这一路。

说明第 4 节点名的是 `readme_numbers.md` 第 17、24、25、37 行；第 74 行那一句的抄本在第 23 行（"The review form records a decision on 1 draft"），也跟着换了，否则 `check_readme.py` 不过。`readme_claims.md` 除了说明点名的第 29、48、93 行，第 47、52 行是第 74、77 行的抄本，也换了；末尾加了第 10 节，指向这份文件。

## 2. 别的文件

- `evidence/S6/readme_check.md`：主命令和 6 个坏样本照改后的文件重做、重跑，7 份输出和文件里记的逐字节相同（带数字的行仍是 39 行），只加了一句说明重跑过。
- 没动：`docs/contract.md`（第 10 节 Paths 表本来就写了三个字段的条件）、`docs/demo_script.md`、`evidence/S6/acceptance.md`、`evidence/S6/rework1.md`、脚本、数据、工作流、提示词。

## 3. 换句子之前对导出核的事实

三个工作流里不是 `get` 的数据表节点（按名字找表）：

| 工作流 | 节点 | 操作 | 表 |
|---|---|---|---|
| `02` | `Delete All Drafts`、`Delete All Run Log Rows`、`Delete All Test Results` | `deleteRows` | `demo_drafts`、`demo_run_log`、`demo_test_results` |
| `02` | `Reset Inbox` | `update` | `demo_inbox` |
| `02` | `Write Results` | `insert` | `demo_test_results` |
| `01` | `Write Draft`、`Write Log` | `insert` | `demo_drafts`、`demo_run_log` |
| `01` | `Mark Processed` | `update` | `demo_inbox` |
| `03` | `Update Draft` | `update` | `demo_drafts` |
| `03` | `Write Log` | `insert` | `demo_run_log` |

和说明第 3 节的表一致。`Updated One Row?` 的条件是 `$('Update Draft').all().length === 1 && $('Update Draft').all().filter(i => i.json.draft_id === found_draft_id && i.json.status === new_status && i.json.reviewed_at === reviewed_at).length === 1`，false 输出接 `Message Not Updated`，和说明第 2 节一致。四种硬性转人工的路径（`Pre-check Result`、`Agent Result` 的工具出错和输出检查不过、`Agent Error Result`）都只把 `route` 定成 `escalate`，再经 `Triage Result` 写草稿表、日志表、收件表，没有发送的节点，和说明第 1 节一致。

## 4. 自测（`git add` 之后、提交之前，按退出码）

| 命令 | 退出码 |
|---|---|
| `python3 scripts/check_readme.py` | 0（3 个生成块，带数字的行 39，出处表 39） |
| `check_readme.py` 的 6 个坏样本（做法同 `readme_check.md`） | 各 1 |
| `python3 scripts/check_data.py` | 0 |
| `python3 scripts/check_scorer.py` | 0 |
| `python3 scripts/check_review.py` | 0 |
| `python3 scripts/check_prompt.py` | 0 |
| `python3 scripts/check_segments.py` | 0 |
| `python3 scripts/check_judging.py evidence/S6/checklist_retest_executor.md evidence/S6/retest/rows.json` | 0 |
| `python3 scripts/check_judging.py evidence/S6/checklist_retest_reviewer.md evidence/S6/retest/rows.json` | 0 |
| `python3 scripts/check_redlines.py .` | 0（有一行预期的 WARN：27 个历史提交的提交记录里有非示例邮箱，D-009） |
| `python3 scripts/check_redlines.py . --range main..HEAD` | 0（提交之后又跑一遍，也是 0） |

## 5. 没做的

- 没有新写说明以外的句子；"How the agent decides""Safety design" 两节这次没有再逐词通查（说明只要求换点到的句子）。
