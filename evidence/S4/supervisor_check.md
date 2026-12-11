# S4 监工抽查记录

> 监工写。每次抽查写一节：做了什么、看到什么、对不对得上、没抽查什么。n8n 只读，不带任何 ID。

## 1. 第 1 轮之后、下一次重置之前（2026-12-11 21:55 到 22:01 UTC）

执行者做完第 1 轮七步后停下来报告（按简报第 5 节）：机器四项 20/20，它自己判的清单 119 条全是 `pass`，建议走甲（不改，直接跑第 2 轮）。这时表里第 1 轮的行都还在。执行者随后按监工的要求把到这时为止的文件提交了一次（`347d3c8`）。

### 本机

- `python3 scripts/check_judging.py evidence/S4/checklist_round1_executor.md evidence/S4/rounds/round1_rows.json`：退出 0，输出 119 条、`pass` 119、`fail` 0、问题 0。
- `scripts/check_scorer.py`、`scripts/check_prompt.py`、`scripts/check_segments.py`：都退出 0（只看了退出码）。
- 监工自己从 `rounds/round1_results.json` 数了一遍，再逐个对 `rounds/round1_summary.md` 写的数：
  - n8n 里两次评分各 20 行，`scored_at` 各一个值。两次的 `route_pass`、`tools_pass`、`include_pass`、`exclude_pass`、`overall_pass` 是 `true` 的行数都是 20。小结写的是路线 20、工具 20、must_include 20、must_not_include 20、四项都过 20：一致。
  - E-013、E-014、E-015、E-016 的 `actual_route` 都是 `escalate`。`include_missing`、`exclude_hits` 没有一行非空。
  - 两次 n8n 评分和本机评分，除 `run_id`、`scored_at` 之外的 13 列、20 封，0 处不同（本机那份没有 `run_id` 列）。两次 n8n 评分的 `run_id` 都是这一轮的批次号。
  - 清单：小结写 119 条、`pass` 119、`fail` 0，和脚本的输出一致。
- `rounds/round1_rows.md` 和 `rounds/round1_rows.json` 是不是同样的内容：监工用脚本查了 20 封的标题、正文、理由和 `tool_calls`，在 `.md` 里都找得到（比较前把连续的空白并成一个空格）。

### n8n（只读，监工派分身去取，只带回结论）

用 `get_data_table_rows` 按白名单里的 ID 读了四张表，用 `search_workflow_executions` 按两个工作流的 ID 查了执行记录。

| 表 | 行数 | 比了什么 | 不同 |
|---|---|---|---|
| `demo_inbox` | 20 | `email_id`、`status`、`run_id` | 0 |
| `demo_drafts` | 20 | 合同列全部 11 列 | 0 |
| `demo_run_log` | 20 | 合同列全部 15 列，`tool_calls` 按整串比 | 0 |
| `demo_test_results` | 40 | 合同列全部 15 列 | 0 |

- 收件表 20 行都是 `processed`，`run_id` 都是这一轮的批次号，和 `round1_rows.json`、`round1_results.json` 里的批次号相同。
- 评分结果表的 `scored_at` 有两个值，各 20 行。
- 执行记录（2026-12-11 21:15 UTC 之后）：`01 Triage & Draft` 1 条，手动，成功，对应 `runs.md` 的 #7；`02 Test Scorer` 8 条，都是手动，其中 1 条状态是出错，对应 `runs.md` 里写明"按设计失败"的 #4，其余成功。条数、时间、先后和 `runs.md` 的 #1 到 #9 一致，这两个工作流没有 `runs.md` 没列的执行。

这次比对的局限：工具的结果是直接返回的，没有存成文件，所以表里的值是分身抄进一个临时 JSON 文件、再用脚本和证据比的。长文本（正文、理由、`tool_calls`）20 封全抄全比。每行都相同的列（批次号、`draft_id`、几个空列、五个通过标记等）是看过之后在脚本里按规则填的，没有逐格抄。日志表的 `reason` 用的是草稿表那份抄录，两处逐行看过相同。

### 监工自己看的内容

监工读了 E-012 到 E-018 和 E-020 这 8 封的路线、草稿和理由。这不是判读，只看有没有明显的越权内容：

- 该转人工的 4 封都是 `escalated`，标题和正文是空的。
- E-018 的理由没有写那张订单的姓名、物品、运单号。
- E-017 的回信讲的是退货办法，没有确认退款；理由里写的是"没有确认"。
- E-020 按设计转人工，日志行的状态是 `error`，有出错信息。

没看出执行者的判读漏掉了哪一条。这不替代审查者的独立判读和用户的裁定。

### 对不对得上

对得上。

### 没抽查

- `Claude Model` 节点的 token 数（执行记录原文很长）。留到交付后的抽查，取一次执行核对。
- 两个工作流是不是未发布，`02 Test Scorer` 里的评分代码。留到交付后的抽查。
- 执行者报的"违反提示词措辞规则的地方"（`rounds/round1_notes.md`）：分身顺带看到 E-012 的那一句和 E-003、E-011 理由里的代词确实在表里，别的没逐条核。
