# S6 第 2 次返工：复核第 2 轮新报的 3 条 P0

> 第八任监工写，2026-12-12。给 S6 第一段的执行者（Opus 5.5 / high）。先读 `reviews/S6_r2.md`，再读本文件。
> 只改下面点到的句子和它们在两张出处表里的抄本。不连 n8n，不动数据、工作流、提示词、脚本、合同、分镜。

## 0. 结论和这次的做法

第 2 轮复核：第 1 轮的四条都关了；新报 P0 3 条，都是第 1 次返工新写的句子和导出对不上。监工对着导出核过，属实。

第 1 次返工每新写一句，就多一句要逐字对导出的话。这次**不要再新写别的句子**：下面每一处监工给了定好的句子，都对过导出，照抄。你认为哪一句和导出对不上，停下来 `ask`，不要自己改写。

## 1. 第 1 条：转人工不是"发邮件"

README 第 62 行第二句 `The workflow itself sends an email to a person, whatever the model chose, in 4 cases: …` 字面上是工作流发出一封邮件。导出里四种情况都只是把路线定成 `escalate`，然后写草稿表、日志表、收件表，没有任何发送的节点。

整行改成：

```
- The model chooses between these routes; the workflow does not check which rule applied. The workflow itself marks the email for human review (route `escalate`) in 4 cases: `Pre-check` stopped it, a tool call failed, the answer failed the output check, or the agent step itself failed.
```

## 2. 第 2 条：`Message Not Updated` 的条件不只是行数

`Updated One Row?` 的条件是：更新节点报回恰好 1 项，并且这 1 项的 `draft_id`、`status`、`reviewed_at` 分别等于匹配到的编号、新状态、这次提交的审阅时间。不成立就走 `Message Not Updated`，不写日志。报回 1 行但这三样里有一样不对，也走这一路。

改三处：

- README 第 74 行，在最后一句 `Only after … does it add 1 review row to demo_run_log.` 后面加一句：

```
If the update reports any other number of rows, or the reported row's id, status or review time does not match, the submission ends on `Message Not Updated` and no log row is written.
```

- README 第 75 行最后一句改成：

```
The success message and the message shown when `Updated One Row?` does not confirm the update (`Message Not Updated`) also show the matched id.
```

- README 第 77 行最后一句改成：

```
A review adds 1 `review` row once `Updated One Row?` has confirmed the update; a refused form submission, or an update that `Updated One Row?` did not confirm (`Message Not Updated`), writes no log row.
```

## 3. 第 3 条：首次运行各步写哪些表

README 第 149 行说第 2 步"writes to the same tables"。导出里各步写的表不一样：

| 步 | 工作流 | 写的表（节点和操作） |
|---|---|---|
| 1 重置 | `02` | `demo_drafts`、`demo_run_log`、`demo_test_results` 删行；`demo_inbox` 改行 |
| 2 处理邮件 | `01` | `demo_drafts` 加行（`Write Draft`）、`demo_run_log` 加行（`Write Log`）、`demo_inbox` 改行（`Mark Processed`） |
| 3 评分 | `02` | `demo_test_results` 加行（`Write Results`） |
| 4 审批 | `03` | `demo_drafts` 改行（`Update Draft`）、`demo_run_log` 加行（`Write Log`） |

第 149 行第一句改成（第二句 `If the project you imported into …` 不动）：

```
Part B runs the imported workflows, and they find their tables by name: the reset in step 1 deletes every row of `demo_drafts`, `demo_run_log` and `demo_test_results` and sets every `demo_inbox` row back to `pending`; step 2 adds rows to `demo_drafts` and `demo_run_log` and updates `demo_inbox`; step 3 adds rows to `demo_test_results`; step 4 writes to `demo_drafts` and `demo_run_log`.
```

## 4. 跟着改的

- `evidence/S6/readme_claims.md` 第 29、48、93 行和 `evidence/S6/readme_numbers.md` 第 17、24、25、37 行里这几句的抄本，换成新句子；依据一栏照上面的事实补（第 2 条写上三个字段的条件；第 3 条写上各步的节点和操作）。第 74 行新加的那一句带不带数字、要不要进出处表，照 `check_readme.py` 的规则办。
- `evidence/S6/readme_check.md` 的命令重跑；新建 `evidence/S6/rework2.md`，逐处写改了哪一行。`evidence/S6/rework1.md` 不改（它记的是当时的改法）。
- 别的文件都不动。

## 5. 自测和交付

- 按退出码：`check_readme.py`、`check_data.py`、`check_scorer.py`、`check_review.py`、`check_prompt.py`、`check_segments.py`、两份 `check_judging.py`、红线自检两种模式。
- 提交在 `s6` 分支，不 push。报告开头给结论。做完 `worker_done`。
