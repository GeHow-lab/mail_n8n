# S3-3 边界核对

结论：`scripts/check_segments.py` 在仓库里的导出 `workflows/01_triage_and_draft.json` 上退出 0：21 个节点（便签以外）每个正好落在一张便签里；引用 `demo_inbox` 的只有 Input 段的 `Read Pending Emails`、`Mark Processed`，引用 `demo_drafts` 的只有 Output 段的 `Write Draft`。3 个坏样本各自退出 1。

脚本的规则（写在脚本开头）：一个节点属于哪一段，看它的坐标（`position`）落在哪一张便签的框里（便签的 `position` 是左上角，加上 `width`、`height`）；便签文字的第一行以 `Input`、`Core`、`Output`、`Log` 之一开头，标明它是哪一段。节点的 JSON 文本里出现 `demo_inbox` 的必须在 Input 段，出现 `demo_drafts` 的必须在 Output 段。只用 Python 标准库。脚本只对这份导出和下面 3 个坏样本负责（简报第 0 节第 4 点）。

## 1. 仓库里的导出

`python3 scripts/check_segments.py ; echo "exit=$?"` 的输出原文：

```
| node | type | segment | demo_ tables |
|---|---|---|---|
| Run Triage | n8n-nodes-base.manualTrigger | Input | - |
| Triage Agent | @n8n/n8n-nodes-langchain.agent | Core | - |
| Claude Model | @n8n/n8n-nodes-langchain.lmChatAnthropic | Core | - |
| lookup_order | n8n-nodes-base.dataTableTool | Core | demo_orders |
| search_faq | n8n-nodes-base.dataTableTool | Core | demo_faq |
| Triage Output | @n8n/n8n-nodes-langchain.outputParserStructured | Core | - |
| Test Settings | n8n-nodes-base.set | Input | - |
| Read Pending Emails | n8n-nodes-base.dataTable | Input | demo_inbox |
| Select Emails | n8n-nodes-base.code | Input | - |
| Next Email | n8n-nodes-base.splitInBatches | Input | - |
| Pre-check | n8n-nodes-base.code | Core | - |
| Pre-check OK? | n8n-nodes-base.if | Core | - |
| Agent Result | n8n-nodes-base.code | Core | - |
| Agent Error Result | n8n-nodes-base.code | Core | - |
| Pre-check Result | n8n-nodes-base.code | Core | - |
| Triage Result | n8n-nodes-base.noOp | Core | - |
| Write Draft | n8n-nodes-base.dataTable | Output | demo_drafts |
| Write Log | n8n-nodes-base.dataTable | Log | demo_run_log |
| Mark Processed | n8n-nodes-base.dataTable | Input | demo_inbox |
| All Done | n8n-nodes-base.noOp | Input | - |
| Start Run | n8n-nodes-base.set | Input | - |
OK
exit=0
```

Input 段有两张便签（一段可以有不止一张，简报第 4 节）：开头一张框住读邮件的几个节点，末尾一张框住 `Mark Processed`。

## 2. 3 个坏样本

坏样本由仓库里的导出复制一份再改一处，放在会话临时目录，不进仓库。

### 坏样本 1：bad1_node_outside

做法：把 `Select Emails` 的坐标改成 [900, 1300]（在所有便签外面）。

输出（表里只留和改动有关的行，其余行和上面相同）：

```
|---|---|---|---|
| Select Emails | n8n-nodes-base.code | - | - |
| Pre-check | n8n-nodes-base.code | Core | - |
| Write Log | n8n-nodes-base.dataTable | Log | demo_run_log |
FAIL node 'Select Emails' is in 0 sticky notes, not exactly 1
FAILED: 1 problem(s)
exit=1
```

### 坏样本 2：bad2_core_mentions_demo_inbox

做法：在 Core 段 `Pre-check` 的代码末尾加一行注释 `// reads demo_inbox directly`。

输出（表里只留和改动有关的行，其余行和上面相同）：

```
|---|---|---|---|
| Select Emails | n8n-nodes-base.code | Input | - |
| Pre-check | n8n-nodes-base.code | Core | demo_inbox |
| Write Log | n8n-nodes-base.dataTable | Log | demo_run_log |
FAIL node 'Pre-check' mentions demo_inbox but is in Core, not Input
FAILED: 1 problem(s)
exit=1
```

### 坏样本 3：bad3_log_mentions_demo_drafts

做法：把 Log 段 `Write Log` 的 `note` 列的值改成 `copied from demo_drafts`。

输出（表里只留和改动有关的行，其余行和上面相同）：

```
|---|---|---|---|
| Select Emails | n8n-nodes-base.code | Input | - |
| Pre-check | n8n-nodes-base.code | Core | - |
| Write Log | n8n-nodes-base.dataTable | Log | demo_drafts, demo_run_log |
FAIL node 'Write Log' mentions demo_drafts but is in Log, not Output
FAILED: 1 problem(s)
exit=1
```

## 3. 每张便签的文字全文

下面的摘录和导出逐字一致，不改。第 1 轮审查指出，有几句没有提到 Output、Log 段还要直接读 Input 段 `Start Run` 的批次号（`Write Draft`、`Write Log` 的 `run_id`、`draft_id` 都取自 `Start Run`），以及 `Write Log`（还有 Input 段的 `Mark Processed`）要经关联项读 `Triage Result`：

- `Note Input 1` 的 `To read from Gmail or a ticket system instead: replace Run Triage, Read Pending Emails and Select Emails ... Core, Output and Log stay as they are.`：没写出 `Start Run` 要保留并接在新的触发节点后面，否则 Output、Log 拿不到批次号。
- `Note Core` 的 `Triage Result is the Triage result of section 3: the only thing Output and Log read.`：不准确，Output、Log 还直接读 `Start Run`。（同一张便签的 `Swapping the input or the output does not change this segment.` 是对的，Core 段不读 `Start Run`。）
- `Note Output` 的 `To save drafts in Gmail or a ticket system instead: replace Write Draft. Input, Core and Log stay as they are.`：没写出新的写草稿节点要保持和 `Triage Result` 的项关联（`Write Log`、`Mark Processed` 靠它取这一封的结果），也没写 `Write Log` 的 `run_id`、`draft_id` 来自 `Start Run`。
- `Note Log` 的 `Swapping the input or the output for Gmail or a ticket system does not change this segment.`：同样省掉了上面两个前提。

准确的说法已写进 contract 第 1 节。便签在 n8n 里，这一轮不改：改了，导出就和验收跑的那一版不一样了。留给 S4 第 0 步，和别的改动一起改。

### Note Input 1（位置 [0, 80]，宽 1260，高 600）

```text
Input segment (1 of 2): pick the emails to triage

Run Triage starts a run by hand. Start Run makes the run id. Test Settings holds the test switches: only_email_ids (empty = every pending email), tool_fault_email_ids (lookup_order fails for these; the test email E-020), model_fault_email_ids (the model call fails for these). Read Pending Emails reads the demo_inbox rows with status pending. Select Emails applies Test Settings, sorts by received_at and passes each email on with the six fields of docs/contract.md section 2 (email_id, from_email, from_name, subject, body, received_at); the two test flags ride along outside those fields. Next Email sends the emails through the rest of the flow one at a time.

To read from Gmail or a ticket system instead: replace Run Triage, Read Pending Emails and Select Emails with a trigger and a step that produce the same six fields, and replace Mark Processed (Input 2 of 2). Core, Output and Log stay as they are.
```

### Note Core（位置 [1300, 80]，宽 1360，高 900）

```text
Core segment: pre-check, AI agent, output check

Pre-check stops an empty body or a body over 4000 characters before the model is called (Pre-check OK? false -> Pre-check Result). Triage Agent (model Claude Model, read-only tools lookup_order and search_faq, format Triage Output) picks the route and drafts the reply. Agent Result records every tool call from the agent's intermediate steps, turns a tool error into an escalation and runs the five output checks of docs/contract.md section 3. Agent Error Result takes the agent's error output (model error or unreadable model output). Triage Result is the Triage result of section 3: the only thing Output and Log read.

Nothing in this segment writes to a table or sends anything. Swapping the input or the output does not change this segment.
```

### Note Output（位置 [2700, 80]，宽 360，高 600）

```text
Output segment: save the draft

Write Draft adds one demo_drafts row per email: status pending_approval for route reply; status escalated, with empty subject and body, for route escalate. Nothing is sent; a person approves or rejects the draft later.

To save drafts in Gmail or a ticket system instead: replace Write Draft. Input, Core and Log stay as they are.
```

### Note Log（位置 [3100, 80]，宽 360，高 600）

```text
Log segment: one log row per email

Write Log adds one demo_run_log row per email, for success and failure alike, with the columns of docs/contract.md section 4 (route, tools used, tool calls, reason, model, duration, status, error).

Swapping the input or the output for Gmail or a ticket system does not change this segment. To log somewhere else, replace Write Log.
```

### Note Input 2（位置 [3500, 80]，宽 360，高 600）

```text
Input segment (2 of 2): mark the email done

Mark Processed sets the email's status to processed and records the run id in demo_inbox, only after its draft row and log row are written. A second run finds nothing left to do.

With Gmail or a ticket system as the input: replace Mark Processed with a step that labels or closes the message there.
```
