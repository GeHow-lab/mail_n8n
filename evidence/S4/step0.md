# S4 第 0 步：改便签，重新导出

结论：`01 Triage & Draft` 只改了 4 张便签里的 4 处话（`Note Input 1`、`Note Core`、`Note Output`、`Note Log`），别的节点一个字没动。改完取回、脱敏、导出；`check_segments.py`、`check_prompt.py` 都退出 0；用 `evidence/S4/diff_exports.py` 比 main 上的导出和改后的导出，差异只有这 4 张便签的 `content`。

## 1. 改之前核对 n8n 里的版本

动手前用 `get_workflow_details` 取回 `01 Triage & Draft`，原样存进本机 `.local/raw/s4/01.s4_start.get_workflow_details.json`（不进 git）。和 S3 最后一份快照（`.local/raw/01_triage_and_draft.s3_snapshot2.get_workflow_details.json`）的版本号、更新时间都相同；脱敏后和 main 上的 `workflows/01_triage_and_draft.json` 用 `cmp` 比，逐字节相同。没有人在 S3 之后改过它。

## 2. 改了哪 4 处

照 `evidence/S3/segments.md` 第 3 节开头列的 4 处和 contract 第 1 节的说法改：Output、Log 还要直接读 `Start Run` 的批次号；换输入时保留 `Start Run` 并接在新的触发节点后面；换写草稿的节点时保持和 `Triage Result` 的项关联（`Write Log`、`Mark Processed` 经它取这一封的结果）。只换下面这几句，便签的位置、宽高、颜色和别的文字都没动。一次 `update_workflow`，4 个 `setNodeParameter`（路径 `/content`），见 `n8n_writes.md` 的 W1。

### 1. Note Input 1

改之前：

```text
Core, Output and Log stay as they are.
```

改之后：

```text
Keep Start Run and connect it right after the new trigger: Write Draft, Write Log and Mark Processed read the run id from it. With Start Run kept, Core, Output and Log stay as they are.
```

### 2. Note Core

改之前：

```text
Triage Result is the Triage result of section 3: the only thing Output and Log read.
```

改之后：

```text
Triage Result is the Triage result of section 3: Output and Log take each email's result from it (Write Draft as its input, Write Log through the item link back to Triage Result), and read the run id from Start Run.
```

### 3. Note Output

改之前：

```text
To save drafts in Gmail or a ticket system instead: replace Write Draft. Input, Core and Log stay as they are.
```

改之后：

```text
To save drafts in Gmail or a ticket system instead: replace Write Draft with a step that takes the Triage result and keeps the item link back to Triage Result, because Write Log and Mark Processed look up each email's result through it; like Write Draft, it reads the run id from Start Run. With that item link kept, Input, Core and Log stay as they are.
```

### 4. Note Log

改之前：

```text
Swapping the input or the output for Gmail or a ticket system does not change this segment.
```

改之后：

```text
Write Log reads the run id from Start Run and each email's result from Triage Result through the item link. Swapping the input or the output for Gmail or a ticket system does not change this segment as long as Start Run is kept right after the trigger and the new output step keeps the item link back to Triage Result.
```

## 3. 取回、脱敏、两个检查

改完用 `get_workflow_details` 取回，原样存进 `.local/raw/s4/01.s4_step0.get_workflow_details.json`，然后：

```
python3 scripts/sanitize_export.py .local/raw/s4/01.s4_step0.get_workflow_details.json workflows/01_triage_and_draft.json
```

脱敏脚本退出 0（节点数原始 26、脱敏后 26，节点名一致）。同一份原文重跑一次写到临时目录，和仓库文件 `cmp` 逐字节相同。导出的 SHA-256：`4303593235b7d58f787cc8b9b8cbd613eb3515ac164d78672684854c36f2343e`。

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

`python3 scripts/check_prompt.py ; echo "exit=$?"` 的输出原文：

```
OK 提示词一致：prompts/system_prompt.md 和 workflows/01_triage_and_draft.json 里 AI Agent 节点「Triage Agent」的系统提示词逐字节相同（5467 字节，文件末尾多一个换行符）
exit=0
```

## 4. 改前改后导出的差异

改之前的导出取 main 上的版本（`git show main:workflows/01_triage_and_draft.json`，和第 1 节取回的内容脱敏后相同）。`python3 evidence/S4/diff_exports.py <改之前> workflows/01_triage_and_draft.json` 按节点名对齐，逐个叶子比。输出原文（便签全文很长，这里只留路径；每一处改了哪句见第 2 节）：

```
differences: 4
- /nodes/Note Core/parameters/content
- /nodes/Note Input 1/parameters/content
- /nodes/Note Log/parameters/content
- /nodes/Note Output/parameters/content
```

差异只有 4 张便签的 `content`，别的节点、连线、设置都相同。便签模型看不到，不做回归（简报第 3 节第 3 点）。

## 5. 没做的

给通过的版本起名：连接器没有这个工具（HANDOFF 的 Q4），不做。
