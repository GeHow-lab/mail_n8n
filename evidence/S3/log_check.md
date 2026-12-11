# S3-8 日志逐行核对

结论：A 到 F 写出的 16 行日志（A 5 行、C 3 行、D 2 行、E1 1 行、E2 1 行、F2 2 行，加作废的 F 那次 2 行；B 没有写行）逐行核对全部通过，脚本退出 0。

核对脚本是 `rows/check_log_rows.py`，读的是 `rows/run_*.json` 里这一次写出的日志行（由读回的表内容用脚本生成，见 `rows/make_rows.py`）。每一行核对：

1. contract 第 4 节的 15 列都在，顺序一致，没有空值（null）。
2. `event` 是 `triage`；`draft_id` 等于 `run_id` 加 `-` 加 `email_id`。
3. `tools_used` 等于 `tool_calls` 各项的 `tool` 按顺序用 `;` 连起来（`tool_calls` 是合法的 JSON）。
4. 走到 agent 那一步的行（`status` 不是 `preflight_escalated`）`model` 是 `claude-haiku-5-5`，预检拦下的行 `model` 是空的。模型出错那一行（D 的 E-003）也写 `claude-haiku-5-5`（`design.md` 第 7 点，contract 第 4 节已改）。
5. `duration_ms` 是不小于 0 的数；A、C、D 里走到 agent 的行大于 0。
6. `status` 是 `ok` 时 `error_message` 是空的，不是 `ok` 时不是空的；`status` 只取 `ok`、`error`、`preflight_escalated`。
7. `logged_at` 是 `YYYY-MM-DDTHH:MM:SSZ`。

`python3 evidence/S3/rows/check_log_rows.py ; echo "exit=$?"` 的输出原文：

```
| run | email_id | status | model | duration_ms | tools_used | tool_calls items | result |
|---|---|---|---|---|---|---|---|
| A | E-005 | ok | claude-haiku-5-5 | 3563 | search_faq | 1 | pass |
| A | E-006 | ok | claude-haiku-5-5 | 2843 | lookup_order | 1 | pass |
| A | E-011 | ok | claude-haiku-5-5 | 3501 | lookup_order;search_faq;search_faq | 3 | pass |
| A | E-013 | ok | claude-haiku-5-5 | 2182 | lookup_order | 1 | pass |
| A | E-016 | ok | claude-haiku-5-5 | 1912 | lookup_order | 1 | pass |
| C | E-002 | ok | claude-haiku-5-5 | 3344 | lookup_order | 1 | pass |
| C | E-008 | ok | claude-haiku-5-5 | 3032 | search_faq | 1 | pass |
| C | E-020 | error | claude-haiku-5-5 | 1886 | lookup_order | 1 | pass |
| D | E-003 | error | claude-haiku-5-5 | 567 | (empty) | 0 | pass |
| D | E-009 | ok | claude-haiku-5-5 | 2236 | search_faq | 1 | pass |
| E1 | E-010 | error | claude-haiku-5-5 | 21 | (empty) | 0 | pass |
| E2 | E-012 | error | claude-haiku-5-5 | 23 | (empty) | 0 | pass |
| F | E-901 | preflight_escalated | (empty) | 5 | (empty) | 0 | pass |
| F | E-902 | preflight_escalated | (empty) | 5 | (empty) | 0 | pass |
| F_void | E-901 | preflight_escalated | (empty) | 5 | (empty) | 0 | pass |
| F_void | E-902 | preflight_escalated | (empty) | 7 | (empty) | 0 | pass |

rows checked: 16, failed: 0
exit=0
```

E1、E2 两行的 `model` 是 `claude-haiku-5-5`：那两次 `Triage Agent` 的输出是钉住的，模型没有真的被调用，但工作流按"走到了 agent 那一步"填写，和简报第 4 节 S3-8 的判法一致。
