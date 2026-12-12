# S5 返工说明 1（第 1 轮审查之后）

> 监工 2026-12-12 写给执行者。先读 `reviews/S5_r1.md` 的第 1、2、4、5 条。
> **这一轮不动 n8n**：不改工作流，不执行，不读表。`workflows/` 下的文件一个字不动。只改文字和两个证据脚本。

## 1. P0（报告第 1 条，红线第 7 条）：合同和设计记录对"什么时候写日志"说得和导出不一样

导出里 `Updated One Row?` 的条件是：`Update Draft` 返回正好 1 项，并且这一项的 `draft_id`、`status`、`reviewed_at` 三个值都和预期相同。返回行里的 `review_note` 它不看。条件成立走 `Write Log`，不成立走 `Message Not Updated`。条件里没有"是不是并发"这回事。

要改的：

1. `docs/contract.md` 第 10 节 "What an accepted request writes" 那一段。现在写的是 "Only after the update has reported exactly one changed row with these values"，而前面列的值里有 `review_note`。改成照上面的条件逐项写：返回正好一行，这一行的 `draft_id`、`status`、`reviewed_at` 和预期相同，`Write Log` 才加一行；返回行里的 `review_note` 不核对；否则走 `Message Not Updated`，不写日志行。`review_note` 只留在"写哪三列"的说明里。
2. 同一节 Paths 表最后两行的 "Case" 一栏。现在是 "the update reports exactly one changed row" 和 "does not report exactly one changed row"，改成和第 1 点一致的条件。"Title" 和 "Message" 两栏是导出里的原文，不改。
3. `evidence/S5/design.md` 第 3 节 `Message Not Updated` 那一条。现在写"要两次提交同时进行才会出现"。改成：走这条路径的条件就是 `Updated One Row?` 不成立（照上面的条件写）；两次提交同时进行是会触发它的一个例子；这条路径没有实际跑过。
4. **把同样的说法都找一遍。** 在 `docs/contract.md` 第 10 节和 `evidence/S5/` 下你名下的文件里搜 `exactly one changed row`、`with these values`、`同时进行`、`并发`、`确实改了`、`改了一行`，每一句都对一遍 `Updated One Row?` 的表达式，说宽了、说窄了的都改。`design.md` 第 2 节第 3 点已经写对，不动。以前的提交说明不改。

关闭标准（审查者写的）：合同、设计记录和导出，对"写日志"和"转入 `Message Not Updated`"的条件说法一致；逐项对得上返回项数、三个值的检查和两个出口。

## 2. P2（报告第 2 条）：`runs.md` 把三样东西混在一起说

连接器提交表单数据，是把触发节点 `Review Form` 的输出钉住（执行级的固定数据，`formMode` 是 `mcp`）；表单触发节点自己收表单的那一段没有跑到。提示文字是送到结束页的输入，结束页停在 `waiting`，页面没有人看过。

改 `evidence/S5/make_runs.py`，重新生成 `runs.md`：

1. 开头的说明段补一句上面的事实。
2. 节点名单里 `Review Form` 标成"连接器固定输出，记录状态 `success`"。
3. "显示的标题""显示的正文"改叫"送到结束页的标题""送到结束页的正文"。
4. `acceptance.md`、`design.md` 里把提示文字说成"显示的"的句子，照同样的说法改。

## 3. P3（报告第 4 条）：`make_runs.py` 的结论比它判的宽

文末写"验收 V1 到 V8 和简报第 5 节的应有结果全部一致"，但脚本只判了走到的提示节点、写表的节点有没有运行、结束状态，没有比提交的字段和提示文字。

做法：把简报第 5 节表里 V1 到 V8 的三个字段（草稿编号、决定、备注）和应有的提示标题写进脚本，加进判定。有一处不同就把这一次列为不一致，退出 1。文末的结论不用改。不用另造坏样本。

## 4. P3（报告第 5 条）：`compare_rows.py` 把 `false` 当成整数 0

第 123 行的判定改成 `type(值) is int and 值 == 0`。重新生成 `rows/compare.md`，预计逐字节不变；变了照实说。

## 5. 这一轮不改的

- 报告第 3 条（`02 Test Scorer` 的便签对一秒边界说得过满）：要改 n8n，留给 S6 第 0 步，监工记进 `evidence/carryover.md`。
- 报告第 6 条（`HANDOFF.md` 里表的现状）：归监工，已改。
- `scripts/check_review.py`、`workflows/`、`rows/*.json`、简报和补充、`supervisor_check.md`、`reviews/`：不动。别的不许改的文件同简报第 8 节第 13 点。

## 6. 交付

改完跑下面这些，按退出码判断，都要退出 0：

```
python3 scripts/check_data.py ; echo "exit=$?"
python3 scripts/check_review.py ; echo "exit=$?"
python3 evidence/S5/compare_rows.py ; echo "exit=$?"
python3 evidence/S5/make_runs.py .local/raw/s5 > evidence/S5/runs.md ; echo "exit=$?"
git add <改过的文件>
python3 scripts/check_redlines.py . ; echo "exit=$?"
python3 scripts/check_redlines.py . --range main..HEAD ; echo "exit=$?"
```

`git diff --stat HEAD` 里只有这几份：`docs/contract.md`、`evidence/S5/design.md`、`evidence/S5/acceptance.md`、`evidence/S5/make_runs.py`、`evidence/S5/runs.md`、`evidence/S5/compare_rows.py`、`evidence/S5/rows/compare.md`（没变就不在内）。`workflows/` 没有差异。

在 `s5` 上提交一次，向监工报告：每一条改了哪几处（文件和行）；第 1 节第 4 点搜到并改掉的句子；各项检查的退出码；`rows/compare.md` 变没变。
