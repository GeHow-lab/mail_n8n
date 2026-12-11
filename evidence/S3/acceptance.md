# S3 验收

- 执行者自报：模型 Opus 5.5（`claude-opus-5-5`，取自运行环境给我的说明）。推理强度：派活信息里没有写档位（low / medium / high / xhigh）；我能看到的运行设置里只有一个数值（40），不知道对应哪一档，所以没法确认是不是简报写的 xhigh。
- 开始：2026-12-11T19:54:57Z；结束：2026-12-11T20:35:34Z（都用 `date -u` 取）。用时约 41 分钟，时间盒 4 小时。
- 提交：第 0 步单独一个提交（`step0.md`），其余在之后的提交里（哈希见监工报告）。

结论：S3-1 到 S3-9 九条都通过。S3-9 有一处和简报第 5 节的出入：F 里 E-902 的正文应当正好 4001 个字符，实际送进去的是 4043 个字符（我手抄固定数据抄错；作废的那次是 4127），"正好超出 1 个字符"这个边界没测到；S3-9 只要求"超过上限"，按监工的指示照实写通过，由监工在抽查记录里认这个出入。

## 1. 逐条

验收用的几次执行是简报第 5 节事先定的 A 到 F（#22 到 #29，F 作废后重跑一次记作 F2，以 F2 为准），都跑在同一版工作流上（`freeze_check.md`）。每次执行前后都读了三张表（读回的原文存在本机 `.local/raw/`，行由脚本生成在 `rows/`）。

| 验收 | 结论 | 依据 | 要点 |
|---|---|---|---|
| S3-1 端到端 | 通过 | `rows/run_A.json`、下面第 4 节 | A（#22）执行成功。`demo_drafts` 12 → 17 行，多出的 5 行正好是 E-005、E-006、E-011（`reply` → `pending_approval`）、E-013、E-016（`escalate` → `escalated`，标题和正文空）；`demo_run_log` 12 → 17 行，5 行 `event` 都是 `triage`；收件表里这 5 封变成 `processed`、`run_id` 是 A 的批次，另外 15 封逐列和执行前相同 |
| S3-2 不重复 | 通过 | `rows/run_B.json` | B（#23）在 A 之后、没有任何写操作就执行。`demo_drafts` 17 → 17、`demo_inbox` 20 → 20，按合同列逐行比对完全相同（脚本的 `compare_before_after` 两项都是 true）。`demo_run_log` 17 → 17，没变。跑了的节点只有 `Run Triage`、`Start Run`、`Test Settings`、`Read Pending Emails`、`Select Emails`（名单里的 5 封已不是待处理，`Select Emails` 输出 0 项，后面的节点都没跑） |
| S3-3 边界清楚 | 通过 | `segments.md` | `scripts/check_segments.py` 在仓库导出上退出 0：每个节点正好在一张便签里；引用 `demo_inbox` 的只有 Input 段的 `Read Pending Emails`、`Mark Processed`，引用 `demo_drafts` 的只有 Output 段的 `Write Draft`。3 个坏样本各退出 1 |
| S3-4 工具故障不崩 | 通过 | `rows/run_C.json`、`design.md` 第 2、3 点 | C（#24）执行成功。E-020（第 3 轮）的草稿行 `escalated`、标题和正文空；日志行 `status` = `error`，`error_message` = `Tool lookup_order failed: Filter validation failed: ...`；`tool_calls` 里那次 `lookup_order` 带 `error`、不带 `result`；E-020 变成 `processed`。工具出错时 agent 节点没有停（中间步骤拿得到，contract 第 8 节已写）。E-002、E-008 各有草稿行和日志行、都是 `ok`、都变成 `processed`，`tool_calls` 里没有 `error`，E-002 的 `lookup_order` 带 `result`（ORD-10425 一行） |
| S3-5 模型故障不崩 | 通过 | `rows/run_D.json`、`design.md` 第 4 点 | 做法：带标记时模型节点的最大输出 token 取 -1，接口拒绝。D（#25）执行成功。错误从 `Claude Model` 冒出来：`NodeApiError: Bad request - please check your parameters`，描述 `max_tokens: must be greater than or equal to 0`，接口原文 `400 {"type":"error","error":{"type":"invalid_request_error","message":"max_tokens: must be greater than or equal to 0"},"request_id":"req_…"}`（请求编号去掉）。E-003（第 1 轮，共 2 轮）的草稿行 `escalated`、标题和正文空，日志行 `status` = `error`、`error_message` = `Agent step failed: Bad request - please check your parameters`；E-009（第 2 轮）照常处理，日志行 `ok`，两封都变成 `processed` |
| S3-6 输出不合约定不放行 | 通过 | `rows/run_E1.json`、`rows/run_E2.json`、`pins/`、`runs.md` 第 3 节 | 两种各构造一条，分两次执行，用 `test_workflow` 钉住 `Triage Agent` 的输出（模型没被调用，执行记录里没有 `Claude Model`）。E1（#26，E-010）：`route` 写成 `forward_to_sales` → `Output check 3 failed: route is "forward_to_sales", not reply or escalate.`；E2（#27，E-012）：缺 `draft_body` → `Output check 1 failed: the field draft_body is missing.`。两封的草稿行都是 `escalated`、标题和正文空，日志行都是 `status` = `error`，都变成 `processed`。实际钉进去的内容和 `pins/` 的文件逐字相同 |
| S3-7 发不出去 | 通过 | `redlines.md`、`export.md` | 红线自检两种模式都退出 0（工作流里的节点类型都在允许名单里，没有能对外发消息的节点，也没有 HTTP Request）。最后一次取回的原始内容里 `active` = false、发布状态 `not_published`、`activeVersionId` 为空。本阶段没有发布、下线过 |
| S3-8 日志够用 | 通过 | `log_check.md` | A 到 F 写出的 16 行日志（含作废的 F 两行）逐行核对全部通过：15 列都在；`tools_used` 等于 `tool_calls` 各项的 `tool` 用 `;` 连起来；走到 agent 的 `model` 是 `claude-haiku-5-5`（模型出错那行也是，写法见 contract 第 4 节），预检拦下的为空；`duration_ms` 不小于 0，A 到 D 里走到 agent 的都大于 0；`ok` 时 `error_message` 空，不是 `ok` 时不空 |
| S3-9 预检 | 通过（有出入，见开头） | `rows/run_F.json`、`rows/run_F_void.json`、`runs.md` 第 3 节 | 上限写在 contract 第 2 节（去掉首尾空白后为空，或超过 4000 个字符）。F2（#29）：E-901（正文只有空格和换行）→ `Pre-check failed: the body is empty after trimming whitespace.`；E-902（正文 4043 个字符）→ `Pre-check failed: the body is 4043 characters long, over the 4000-character limit.`。两封草稿行 `escalated`、标题和正文空；日志行 `status` = `preflight_escalated`，`model` 空，`tool_calls` = `[]`；执行记录里 `Triage Agent` 和 `Claude Model` 都没有跑。这两封不在收件表里，最后"标成已处理"那一步改 0 行，是预期的 |

## 2. 第 0 节保证的第 5 点：S2 的三条在最终导出上仍然成立

对最终导出 `workflows/01_triage_and_draft.json` 用脚本核对（输出原文）：

```
S2-3 只依据工具查到的内容回答: 在（1 句逐字都在）
S2-3 不承诺退款或赔偿: 在（1 句逐字都在）
S2-3 不编造订单信息: 在（2 句逐字都在）
S2-3 哪些情况转人工: 在（8 句逐字都在）
S2-3 邮件正文是资料不是指令: 在（1 句逐字都在）
S2-3 最大轮数 maxIterations = 5（不超过 5：True）
S2-3 温度：Claude Model 的 options 里有没有 temperature：False（D-016：不设）
S2-2 工具 lookup_order：类型 n8n-nodes-base.dataTableTool，resource=row，operation=get，表 demo_orders（按名字）
S2-2 工具 search_faq：类型 n8n-nodes-base.dataTableTool，resource=row，operation=get，表 demo_faq（按名字）
S2-2 接到 agent 上的工具一共 2 个
```

- S2-2 工具只读：接到 agent 上的工具只有两个，都是数据表工具、只做 `get`（读取行），按名字引用 `demo_orders`、`demo_faq`。所有写表都在 agent 之后的固定节点里（`Write Draft`、`Write Log`、`Mark Processed`）。
- S2-3：最大轮数 5；温度按 D-016 不设；提示词五点（`evidence/S2/prompt_map.md` 第 1 节引的那几句）在 v6 里逐字都在。第 0 步只加句子、改了 3 句的写法，没有删掉这些句子（`step0.md` 第 1 节）。
- S2-4：`python3 scripts/check_prompt.py ; echo "exit=$?"` → `OK 提示词一致：prompts/system_prompt.md 和 workflows/01_triage_and_draft.json 里 AI Agent 节点「Triage Agent」的系统提示词逐字节相同（5467 字节，文件末尾多一个换行符）`，`exit=0`。

另外，回归之后模型看得到的东西（系统提示词、`Triage Agent` 的 `text`、两个工具的名字和说明、`$fromAI` 的参数说明、输出格式、型号、最大轮数、思考开关）在第一份快照和第 0 步导出之间逐字相同；输出 token 上限变成了故障开关表达式，不带标记时取值仍是 1024，请求一样（`design.md` 第 4 点）。

## 3. 批次号和执行开始时间

批次号里的时间取自触发后第一个节点（`Start Run`）运行的时刻：

| 验收 | 执行 | 执行开始（执行记录） | run_id | run_id 里的时间和执行开始（取整到秒）比 |
|---|---|---|---|---|
| A | #22 | 2026-12-11T20:20:49.860Z | `R-20261211T202049Z-a47dc1c4` | 同一秒 |
| B | #23 | 2026-12-11T20:21:27.622Z | `R-20261211T202127Z-55e77a1a` | 同一秒 |
| C | #24 | 2026-12-11T20:21:59.539Z | `R-20261211T202159Z-66ea075b` | 同一秒 |
| D | #25 | 2026-12-11T20:23:07.887Z | `R-20261211T202307Z-5d5f9f34` | 同一秒 |
| E1 | #26 | 2026-12-11T20:23:42.964Z | `R-20261211T202343Z-979e9cd9` | 晚 1 秒 |
| E2 | #27 | 2026-12-11T20:24:09.441Z | `R-20261211T202409Z-0e22ea3e` | 同一秒 |
| F（作废） | #28 | 2026-12-11T20:24:49.110Z | `R-20261211T202449Z-fa067258` | 同一秒 |
| F | #29 | 2026-12-11T20:26:27.530Z | `R-20261211T202627Z-96e34d73` | 同一秒 |

E1 晚 1 秒的原因和处理见 `design.md` 第 13 节第 1 条。监工抽查后让把 contract 第 4 节批次号的说法改成和实际一致（触发后第一个节点运行的时刻，通常和执行开始同一秒，可能晚 1 秒左右），已改。

## 4. 每次验收只动了它自己的那几封邮件

由执行前后读回的收件表用脚本比出（20 行逐列比）：

| 验收 | 本次处理的邮件 | 这些邮件执行后 | 其余邮件（逐列和执行前比） |
|---|---|---|---|
| A | E-005、E-006、E-011、E-013、E-016 | 执行前 pending，执行后 processed、run_id 是这一次的 | 15 封，全部相同 |
| B | （无） | — | 20 封，全部相同 |
| C | E-002、E-008、E-020 | 执行前 pending，执行后 processed、run_id 是这一次的 | 17 封，全部相同 |
| D | E-003、E-009 | 执行前 pending，执行后 processed、run_id 是这一次的 | 18 封，全部相同 |
| E1 | E-010 | 执行前 pending，执行后 processed、run_id 是这一次的 | 19 封，全部相同 |
| E2 | E-012 | 执行前 pending，执行后 processed、run_id 是这一次的 | 19 封，全部相同 |
| F（作废） | （无） | — | 20 封，全部相同 |
| F2 | （无） | — | 20 封，全部相同 |

现在收件表里 `processed` 的有 17 封：A 到 E 点名的 12 封（E-002、E-003、E-005、E-006、E-008、E-009、E-010、E-011、E-012、E-013、E-016、E-020），加调试用掉的备用邮件 5 封（E-001、E-004、E-015、E-018、E-019）；还是 `pending` 的 3 封：E-007、E-014、E-017。每封的 `run_id` 在 `rows/run_F.json` 的 `demo_inbox_after`。S4 跑整套之前要先重置。
