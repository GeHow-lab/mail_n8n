# S6 第二段（下）：四张表的现状（2026-12-14）

> 执行者写。按 `brief_part2b.md` 第 4 节。n8n 只读。

## 结论

和最终复测的抄本比，差异正好是 `brief_part2b.md` 第 1 节预计的那些：

- `demo_drafts`：`E-007`、`E-001` 两行各有 3 列不同，是 `status`、`reviewed_at`、`review_note`。
- `demo_run_log`：多了 2 行 `review`，20 行 `triage` 没变。
- 别的 0 处：`demo_inbox` 20 行、`demo_test_results` 40 行都没变。

脚本自己判断"差异是不是正好这些"，退出 0。

## 1. 怎么读的

2026-12-14 09:16:44 到 09:16:55 UTC，四张表各用 `get_data_table_rows` 读全部行，`limit` 100，不带筛选。每张表返回的 `count` 等于返回的行数：

| 表 | 行数 |
|---|---|
| `demo_drafts` | 20 |
| `demo_run_log` | 22 |
| `demo_inbox` | 20 |
| `demo_test_results` | 40 |

`demo_run_log`、`demo_test_results` 的第一次读取在连接器上断了（`ECONNRESET`，没有返回内容），各重读一次。原始内容存在本机 `.local/raw/s6/part2b.<表名>.json`，不进 git。

没有靠 `updatedAt` 的 `gt` 筛选来证明"某个时间之后没有改动"（`brief_part2b.md` 第 4 节第 5 点说的坑），读的是全部行，逐格比。

## 2. 比什么

脚本是 `evidence/S6/make_rows_end.py`，仿 `make_rows_start.py`。它去掉系统列 `id`、`createdAt`、`updatedAt`，存成 `evidence/S6/rows_end.json`，然后逐格比：

- `demo_drafts`（按 `draft_id`）、`demo_run_log`（按位置）、`demo_inbox`（按 `email_id`）对 `evidence/S6/retest2/rows.json`，也就是最终复测之后的抄本。
- 那份抄本里的 `demo_inbox` 只有 `email_id`、`status`、`run_id` 三列。另外五列（`from_email`、`from_name`、`subject`、`body`、`received_at`）对的是 `data/demo_inbox.csv`，就是这张表载入的数据。这是抄本对不了的那部分，照实换了一个对照。没有哪一列两边都对不上。
- `demo_test_results`（按 `scored_at` 加 `email_id`）对 `evidence/S6/retest2/results.json` 的 `scorings_in_n8n`。两次 n8n 评分各 20 行，每行 15 列都在。

两行 `review` 日志按 `03 Draft Review` 的 `Write Log` 节点会写的样子逐列核了：

- `event` 是 `review`；`email_id`、`logged_at`、`decision` 是 `approved`，`note` 照第 1 节。
- `draft_id` 是那封的草稿编号，`status` 是 `ok`，`duration_ms` 是 0，其余 6 列为空。
- `run_id` 是 `R-` 加提交时刻加 8 位十六进制。

## 3. 输出原文

命令：`python3 evidence/S6/make_rows_end.py ; echo "exit=$?"`

```
rows read: demo_drafts 20, demo_run_log 22, demo_inbox 20, demo_test_results 40
demo_inbox: columns ['email_id', 'run_id', 'status'] compared with retest2/rows.json; columns ['from_email', 'from_name', 'subject', 'body', 'received_at'] compared with data/demo_inbox.csv; columns compared with neither: none
copies: retest2/rows.json demo_drafts 20, demo_run_log 20, demo_inbox 20; retest2/results.json scorings_in_n8n 2 x 20/20 rows
cell differences: 6
- demo_drafts R-20261213T132149Z-6e14075c-E-001: review_note copy='' now='Checked the tracking number'
- demo_drafts R-20261213T132149Z-6e14075c-E-001: reviewed_at copy='' now='2026-12-14T08:45:43Z'
- demo_drafts R-20261213T132149Z-6e14075c-E-001: status copy='pending_approval' now='approved'
- demo_drafts R-20261213T132149Z-6e14075c-E-007: review_note copy='' now='UI trial'
- demo_drafts R-20261213T132149Z-6e14075c-E-007: reviewed_at copy='' now='2026-12-14T00:56:18Z'
- demo_drafts R-20261213T132149Z-6e14075c-E-007: status copy='pending_approval' now='approved'
rows in only one side: 2
- demo_run_log 21: now only: {"decision": "approved", "draft_id": "R-20261213T132149Z-6e14075c-E-007", "duration_ms": 0, "email_id": "E-007", "error_message": "", "event": "review", "logged_at": "2026-12-14T00:56:18Z", "model": "", "note": "UI trial", "reason": "", "route": "", "run_id": "R-20261214T005618Z-ab549fe1", "status": "ok", "tool_calls": "", "tools_used": ""}
- demo_run_log 22: now only: {"decision": "approved", "draft_id": "R-20261213T132149Z-6e14075c-E-001", "duration_ms": 0, "email_id": "E-001", "error_message": "", "event": "review", "logged_at": "2026-12-14T08:45:43Z", "model": "", "note": "Checked the tracking number", "reason": "", "route": "", "run_id": "R-20261214T084543Z-b98c6d1f", "status": "ok", "tool_calls": "", "tools_used": ""}
check against the expected differences (brief_part2b.md section 1): as expected
exit=0
```
