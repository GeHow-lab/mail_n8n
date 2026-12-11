# 设计决定（简报第 7 节）

每项写做法和理由。节点的完整配置在 `workflows/01_triage_and_draft.json`，节点对照表在 `export.md`。

## 1. 一封一封地处理，耗时怎么量

- 做法：`Select Emails` 把选中的邮件排好序交给 `Next Email`（Loop Over Items，每批 1 封）。一封邮件走完 Core → `Write Draft` → `Write Log` → `Mark Processed` 之后，才回到 `Next Email` 取下一封。耗时：`Pre-check` 进来时记下 `core_started_ms`（`Date.now()`），三个结果节点（`Agent Result`、`Agent Error Result`、`Pre-check Result`）各自用当时的 `Date.now()` 减它，写进 `duration_ms`。量的是核心段：预检、agent（含所有模型轮次和工具调用）、输出校验；不含读表和写表。
- 理由：一次一封，每封的耗时只算它自己；一封出错也只影响它自己那一轮；写入顺序（草稿 → 日志 → 标已处理）天然逐封成立。用 n8n 的整批处理的话，所有邮件同时进预检，后面的邮件的耗时会把前面邮件的模型时间也算进去。
- 实测：A 里走到 agent 的 5 封是 1912 到 3563 毫秒；预检拦下的是 5 到 7 毫秒（`log_check.md`）。

## 2. 怎么认出工具出了错

- 先试出来（调试 #14，备用邮件 E-001 标成故障）：工具节点出错时 agent 节点**不停**，agent 收到的工具结果是一个列表，里面一个 `{"error": "Filter validation failed: ..."}` 对象，中间步骤这一步带 `errored: true`，模型接着收尾。agent 节点不会走错误出口。
- 做法：`Agent Result` 逐个看中间步骤，下面三种情况任一成立就算这次调用失败：这一步带 `errored: true`；结果是全由 `{error}` 对象组成的列表；结果既不是行的列表也不是空字符串。失败的那一项 `tool_calls` 带 `error`、不带 `result`，这封邮件 `route` = `escalate`、草稿清空、`status` = `error`、`error_message` = `Tool <名字> failed: <错误原文>`，不管模型的输出看起来怎样。agent 节点自己出错（模型报错、输出解析失败）走错误出口，由 `Agent Error Result` 处理（第 6 点）。
- 理由：两样都看，比只看一样稳：只看 `errored` 标记，n8n 以后改了标记就漏；只看结果的形状，碰上别的出错形状也会漏。已写进 contract 第 8 节。
- #14 时 `Agent Result` 还只按"结果是不是列表"判断，把 `[{"error": ...}]` 当成了查到一行，记成了 `ok`；改了之后 #19、#21、C 都对了。

## 3. 让 `lookup_order` 只在带标记的那封上真的报错

- 做法：表名保持写死（`demo_orders`，按名字引用）。`lookup_order` 的筛选列（`keyName`）改成表达式：`={{ $('Pre-check').first().json.inject_tool_fault ? 'order_id_fault_injected' : 'order_id' }}`。带标记时按一个不存在的列筛选，数据表节点报真实的错误（`Filter validation failed: Column(s) "order_id_fault_injected" do not exist in the selected table. ...`）。工具节点的类型、表、操作、工具说明、`$fromAI` 参数说明都没变，模型看到的工具和第 0 步回归时一样（`acceptance.md` 第 2 节有比对）。
- 标记从哪来：`Test Settings` 的 `tool_fault_email_ids` → `Select Emails` 给每封邮件带上 `inject_tool_fault`（在六个字段之外，模型看不到）→ `Pre-check` 原样往下传。工具节点作为 agent 的子节点执行时，`$json` 是模型给的参数，不是邮件，所以从 `Pre-check` 取。`$('Pre-check').first()` 取的是 `Pre-check` 最近一次的输出，在一次一封的循环里就是当轮那封。#21（监工批准的调试）把工具故障放在第 2 轮、模型故障放在第 3 轮，确认各自只落在当轮那一封上；C 里 E-020 是第 3 轮，也只坏在它上面。
- 理由：这是简报给的没实测的提示，试了能用；比"另做一个会抛错的 Code 工具"改动小，而且工具类型、表、操作都不变。

## 4. 让模型节点只在带标记的那封上真的报错

- 做法：型号保持写死（`claude-haiku-5-5`）。`Claude Model` 的最大输出 token 改成表达式：`={{ $('Pre-check').first().json.inject_model_fault ? -1 : 1024 }}`。带标记时请求里 `max_tokens` 是 -1，接口直接拒绝：`Claude Model` 节点报 `NodeApiError: Bad request - please check your parameters`，描述 `max_tokens: must be greater than or equal to 0`，原因是接口返回的 `400 {"type":"error","error":{"type":"invalid_request_error","message":"max_tokens: must be greater than or equal to 0"},"request_id":"req_…"}`（请求编号去掉了）。错误从 `Claude Model` 冒出来，经 `Triage Agent` 的错误出口到 `Agent Error Result`。不带标记时请求里 `max_tokens` 还是 1024，和回归时一样（执行记录里看过 `Claude Model` 的请求参数）。
- 先试了 0（调试 #15）：接口接受了 `max_tokens: 0`，回了一个空回答，`Claude Model` 节点本身成功，出错的是输出解析器（"The AI model returned an empty response to the Structured Output Parser"）。这测的是"模型回答不合格式"，不是"模型节点报错"，所以不用。-1 是第二种做法（调试 #16），之后 #21、D 都用它。
- 费用：被拒的请求执行记录里没有用量；接口直接拒掉的请求一般不计费（监工的推断，没核实）。0 那一次接口接受了，执行记录里没报用量，n8n 估计输入约 1441 token（`cost.md`）。
- 和"回归之后模型看得到的东西不再改"的关系：输出 token 上限在不带标记时取值不变，请求一样；这是简报第 7 节第 4 点给的做法。

## 5. 重试几次

- 做法：不设节点重试（`retryOnFail` 都没开），出错就走错误分支转人工。
- 理由：注入的两种故障都是确定会再错的，重试只会多跑一遍；agent 节点的重试会把整封邮件的所有模型轮次再跑一遍，出错的邮件成本翻倍；输出格式偶尔不对的情况（S2 调试 #6、本阶段 #2）转人工就够了，一个人几秒钟就能处理。模型客户端库自己会不会对网络错误、限流重试，没核实，不算在设计里。成本见 `cost.md` 第 2 节。

## 6. 输出校验、预检、出错后的整理用什么节点；写进 reason 的固定句子

- 预检：Code 节点 `Pre-check` 算出 `precheck_error`（空字符串表示通过），If 节点 `Pre-check OK?` 分路。正文去掉首尾空白后是空的，或长度（不去空白）超过 4000 个字符，就不调模型（contract 第 2 节）。长度按 JavaScript 字符串的 `length` 数，也就是 UTF-16 编码单元，所以基本多文种平面以外的字符（多数表情符号）一个算两个；这是第 1 轮审查指出的，代码不改，contract 第 2 节已写明数法。
- 输出校验：放在 Code 节点 `Agent Result` 里，和抽取 `tool_calls` 一起做；按 contract 第 3 节的五条依次查，第一条没过就停，`error_message` 写 `Output check <几> failed: <哪里不对>`。只在没有工具出错时才查。
- 出错后的整理：`Agent Error Result`（agent 节点的错误出口）、`Pre-check Result`（预检没过）。三个结果节点都输出 contract 第 3 节的 Triage result，汇到 No-op 节点 `Triage Result`。Output 和 Log 从它取每封邮件的结果：`Write Draft` 直接拿它的输出作输入，`Write Log` 通过 n8n 的关联项（paired item）读它；两者的 `run_id`、`draft_id` 另外直接读 Input 段 `Start Run` 的批次号（`Mark Processed` 也读 `Start Run` 和 `Triage Result`，它本来就在 Input 段）。
- 写进 `reason` 的固定句子（英文，出错和预检时不保留模型的文字）：

  | 情况 | `status` | `reason` | `error_message` |
  |---|---|---|---|
  | 预检没过 | `preflight_escalated` | `The email did not pass the pre-check, so the model was not called and a person must handle it.` | `Pre-check failed: the body is empty after trimming whitespace.` 或 `Pre-check failed: the body is <长度> characters long, over the 4000-character limit.` |
  | 工具出错 | `error` | `A tool failed while the agent worked on this email, so a person must handle it.` | `Tool <名字> failed: <错误原文>` |
  | 输出校验没过 | `error` | `The agent output did not pass the output check, so a person must handle this email.` | `Output check <几> failed: ...` |
  | agent 步骤出错 | `error` | `The AI agent step failed on this email, so a person must handle it.` | `Agent step failed: <错误信息>` |

- 理由：Code 节点能把五条校验和每条的报错文字写得清清楚楚，If 节点做不到；固定句子保证出错时不把模型写的文字留给审核的人。

## 7. 模型出错那一行日志的 `model` 列

- 做法：凡是走到 agent 那一步的邮件，`model` 都写模型节点上配置的型号（`claude-haiku-5-5`），模型调用失败的也写；预检拦下的写空。型号不是另抄一份，而是读模型节点自己的参数（`$('Claude Model').params.model.value`），换型号时不会对不上。
- 理由：请求确实发给了这个型号，记下来便于排查；空值只留给"没调模型"这一种情况，和 contract 原来的"empty if the model was not called"一致。已写进 contract 第 4 节。

## 8. 邮件的处理顺序

- 做法：按 `received_at` 从早到晚，同一时间按 `email_id`。
- 理由：先到先处理，和真实邮箱一致；结果确定，同样的待处理邮件每次顺序都一样。D 里故障那封 E-003（08:06）排第 1 轮、E-009（08:24）排第 2 轮；C 里 E-020（08:57）排第 3 轮。

## 9. 便签怎么摆、怎么写

- 做法：画布从左到右：Input（1/2）、Core、Output、Log、Input（2/2）五张便签，互不重叠，每个节点只落在一张里。每张第一行写段名（`Input segment (1 of 2): ...`、`Core segment: ...` 等），正文写这一段做什么、换成 Gmail 或工单系统时换哪几个节点（写节点名），并写明别的段不用动。"别的段不用动"省掉了两个前提：换输入时要保留 `Start Run` 并接在新的触发节点后面；换写草稿的节点时要保持和 `Triage Result` 的项关联（日志节点靠它取这一封的结果）。哪几张便签的哪几句、为什么这一轮不改便签，见 `segments.md` 第 3 节开头的说明；contract 第 1 节已写准。全文在 `segments.md` 第 3 节。
- 理由："标成已处理"按 contract 第 1 节属于输入段，但它在流程的最后；放在最后一张 Input 便签里，画布上的顺序和执行顺序一致，也符合"一段可以有不止一张便签"。

## 10. `scripts/check_segments.py` 怎么写

- 做法：约 70 行，只用标准库。读工作流 JSON，先找出便签（类型 `stickyNote`），按第一行定段名、按位置和宽高得到框；再对每个非便签节点看它的坐标落在几张便签里（必须正好 1 张），把节点的 JSON 文本里出现的 `demo_` 表名找出来，`demo_inbox` 必须在 Input、`demo_drafts` 必须在 Output。打印一张表，全部满足退出 0，否则退出 1，读不了文件退出 2。
- 理由：规格就是简报第 4 节 S3-3 的判法加 3 个坏样本，越短越好；不去理解节点参数，只看文本里有没有表名，这样换了节点类型也不会漏。

## 11. 节点名

`Run Triage`、`Start Run`、`Test Settings`、`Read Pending Emails`、`Select Emails`、`Next Email`、`All Done`、`Mark Processed`（Input）；`Pre-check`、`Pre-check OK?`、`Triage Agent`、`Claude Model`、`lookup_order`、`search_faq`、`Triage Output`、`Agent Result`、`Agent Error Result`、`Pre-check Result`、`Triage Result`（Core）；`Write Draft`（Output）；`Write Log`（Log）；便签 `Note Input 1`、`Note Core`、`Note Output`、`Note Log`、`Note Input 2`。两个工具的节点名没改。名字说的是这个节点做什么，便签里也用这些名字。

## 12. contract 改了哪几处

只改了简报第 7 节第 12 点允许的几处，外加监工抽查后让改的一处、第 1 轮审查后改的两处（表的最后三行），改完 `python3 scripts/check_data.py ; echo "exit=$?"` 退出 0（结果：通过）。

| 位置 | 改了什么 | 为什么 |
|---|---|---|
| 第 7 行（各节状态） | 改成"1 到 8 节都已定"，说明第 1、4、8 节是整条流程阶段补完的 | 第 8 节原来是建议，现在是已定的做法 |
| 第 1 节 | 图里加一行 Log 段（写 `demo_run_log`），输出段只写 `demo_drafts`；加"一次一封"；说明里加"只有日志段写 `demo_run_log`""核心段和日志段不变"和便签的说明 | 简报第 6 节第 4 点：分四段，写日志单独算 Log 段 |
| 第 4 节 `tool_calls` 最后一句 | 原来是"到整条流程建好时确认"，改成已确认的事实：从中间步骤的 `action.tool`、`action.toolInput`、`observation` 取，一步一项，同一轮的几个调用按顺序排；`lookup_order` 去掉系统列、空字符串写成 `[]`；失败的调用带 `error` 不带 `result`；agent 步骤本身出错时拿不到中间步骤，写 `[]` | 实测的形状和原来写的一致，补上实测才知道的两点（失败调用的形状、agent 出错时没有中间步骤） |
| 第 4 节 `model` 列 | 写明走到 agent 那一步的都写模型节点的型号，模型调用失败的也写；预检拦下的写空 | 第 7 点 |
| 第 8 节 | 标题和内容改成已定的事实：`Test Settings` 的三个名单；表名不做成表达式，改用不存在的筛选列让工具真的报错；工具出错时 agent 不停、结果的形状、工作流怎么认出来、怎么写；模型故障用 -1（0 不行的原因）；agent 错误出口怎么处理 | 原来的"把表名做成表达式"和导出、红线脚本只认写死表名的规则冲突（简报第 6 节第 3 点），换了做法 |
| 第 4 节 `run_id` 格式那一段（监工抽查后让改的） | "the UTC start time of the execution to the second" 改成：触发后第一个节点（`Start Run`）运行的时刻（UTC，到秒），通常和执行开始在同一秒，可能晚 1 秒左右；格式、例子和别的句子没动 | 工作流里拿不到 n8n 记的执行开始时间，E1 的批次号比执行开始晚 1 秒（第 13 节第 1 条） |
| 第 1 节说明那一段（第 1 轮审查后又改） | 写清批次号由 Input 段的 `Start Run` 每次执行生成一次，Output、Log 段直接读它；每封的结果从 `Triage Result` 来（写草稿的节点拿它作输入，日志节点经关联项读）；换输入时要保留并接通 `Start Run`，换写草稿的节点时要保持和 `Triage Result` 的项关联。原来的"Swapping the output only has to consume the Triage result"改成这两个前提 | 第 1 轮审查 P0：原来的说法和导出对不上（`Write Draft`、`Write Log` 直接读 `Start Run`） |
| 第 2 节预检那一条（第 1 轮审查后改） | 加一句：长度按 JavaScript 字符串的 `length` 数（UTF-16 编码单元，不去空白），基本多文种平面以外的字符（多数表情符号）一个算两个 | 第 1 轮审查 P2：原来没写"字符"按什么数；代码不改，写明现在的数法 |

第 2 节预检除了补写长度的数法（上表最后一行）没有别的改动；第 3 节校验和取值、第 3.1、3.2 节、第 5 节、第 6 节的列都没动。

## 13. 别的做法

- **运行批次号**：`Start Run` 是 Set 节点，表达式 `R-{{ $now.toUTC().toFormat("yyyyMMdd'T'HHmmss'Z'") }}-{{ 8 位随机十六进制 }}`，在触发后第一个节点里算一次，后面都从它取。开始用的是 Code 节点，调试 #13 发现 Code 节点启动要约 1.6 秒，批次号里的时间比执行开始晚 1 秒，换成 Set 节点后只差几十毫秒。A 到 F 的 8 个批次号和执行记录的开始时间逐一对过（`acceptance.md` 第 3 节）：7 个是同一秒；E1 的执行在 20:23:42.964 开始，`Start Run` 算时间时已经过了整秒，批次号写的是 20:23:43，晚 1 秒。contract 第 4 节说批次号用"执行开始的时间"，工作流里拿不到 n8n 记的执行开始时间，只能取第一个节点运行的时刻，开始时刻正好在整秒前几十毫秒时会差 1 秒。批次号的格式和唯一性不受影响。我报给监工后，监工抽查后让把 contract 第 4 节这一段的说法改成和实际一致，已改（第 12 节表的最后一行）。
- **`Test Settings` 用逗号分隔的字符串**：在界面里一眼能看懂、能直接改，`Select Emails` 拆开。
- **`Mark Processed` 只改 `status` = `pending` 的那一行**，并且匹配到 0 行时也输出一项（`alwaysOutputData`），循环才不会在 F 那种不在收件表里的邮件上断掉。
- **没有待处理邮件时**（B）：`Select Emails` 输出 0 项，后面的节点都不跑，三张表都不写。contract 规定一封邮件一行日志，没有邮件就没有日志行。
- **`All Done`**：Loop Over Items 的 done 出口不接任何节点时，导出里这个出口是 `null`，脱敏脚本按形状规则拒绝；接一个 No-op 节点就好了。
- **没用节点分组（nodeGroups）**：连接器每次都建议分组，但脱敏脚本遇到非空的分组会拒绝（形状没核实过），用便签分段已经满足简报。
- **调试的做法**：先用真实读表跑备用邮件，后来尽量用 `test_workflow` 钉住 `Read Pending Emails`（喂已用掉的备用邮件或构造的邮件）和 `Triage Agent`，不消耗收件表里的待处理邮件。钉固定数据时 `test_workflow` 不会替换没钉的 `Claude Model`，模型照常被调用（#21 实测）。
