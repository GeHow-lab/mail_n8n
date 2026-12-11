# 导出说明

结论：`workflows/01_triage_and_draft.json` 是 F2 之后、`Test Settings` 改回默认值后取回的第二份快照脱敏得来的。脱敏脚本退出 0，26 个节点（21 个功能节点、5 张便签），节点名和 n8n 里的一致。同一份原文重跑一次脚本写到临时目录，和仓库里的文件 `cmp` 逐字节相同，SHA-256 是 `42d50e91e693ad229b0d9a4c62cf196cd727b29b15750d25408f03cc70ac6861`。最后一次取回的原始内容里 `active` 是 false，发布状态 `not_published`，`activeVersionId` 为空：工作流没有发布。

## 1. 走了哪几步

1. W29 把 `Test Settings` 改回默认值（only_email_ids 空、tool_fault_email_ids E-020、model_fault_email_ids 空）。之后没有再执行。
2. 用连接器的 `get_workflow_details`（完整内容）取回 `01 Triage & Draft`，原样存进本机 `.local/raw/01_triage_and_draft.s3_snapshot2.get_workflow_details.json`（不进 git）。这就是 `freeze_check.md` 里的第二份快照。
3. `python3 scripts/sanitize_export.py .local/raw/01_triage_and_draft.s3_snapshot2.get_workflow_details.json workflows/01_triage_and_draft.json`
4. 重跑第 3 步写到临时目录，`cmp` 和仓库文件逐字节相同。
5. 在这份导出上跑 `scripts/check_prompt.py`（退出 0，`acceptance.md` 第 2 节）、`scripts/check_segments.py`（退出 0，`segments.md`）、红线自检（`redlines.md`）。

## 2. 脱敏脚本的输出

第 3 步的原文：

```
节点数：原始 26，脱敏后 26
节点名一致：是
  - Run Triage
  - Triage Agent
  - Claude Model
  - lookup_order
  - search_faq
  - Triage Output
  - Test Settings
  - Read Pending Emails
  - Select Emails
  - Next Email
  - Pre-check
  - Pre-check OK?
  - Agent Result
  - Agent Error Result
  - Pre-check Result
  - Triage Result
  - Write Draft
  - Write Log
  - Mark Processed
  - Note Input 1
  - Note Core
  - Note Output
  - Note Log
  - Note Input 2
  - All Done
  - Start Run
已写入 workflows/01_triage_and_draft.json
exit=0
```

脚本起作用的规则和 S2 一样（`evidence/S2/export.md` 第 4 节）：顶层只留 name、description、nodes、connections、settings，写上 `active: false`、`pinData: {}`；去掉 `meta`（连接器打的 `aiBuilderAssisted` 标记）、settings 里的 `availableInMCP`；节点 `id` 换成按节点名算出的固定 UUID。六个数据表节点（两个工具，加上读邮件、写草稿、写日志、标已处理）全是按表名引用（`mode` 是 `name`，值是写死的表名），导出里没有表 ID。`nodeGroups` 是空的（连接器建议把节点分组，没有采纳：脱敏脚本遇到非空的 `nodeGroups` 会拒绝，它的形状没核实过）。

## 3. 节点对照表

n8n 里取回的内容（`nodeCount` 是 26）和导出文件里一致，顺序也一样。"段"取自 `check_segments.py` 的输出。

| # | 节点名 | 类型 | 版本 | 段 | 出错时的设置 |
|---|---|---|---|---|---|
| 1 | Run Triage | n8n-nodes-base.manualTrigger | 1 | Input | 默认（出错就停） |
| 2 | Triage Agent | @n8n/n8n-nodes-langchain.agent | 3.1 | Core | onError = continueErrorOutput |
| 3 | Claude Model | @n8n/n8n-nodes-langchain.lmChatAnthropic | 1.6 | Core | 默认（出错就停） |
| 4 | lookup_order | n8n-nodes-base.dataTableTool | 1.1 | Core | 默认（出错就停） |
| 5 | search_faq | n8n-nodes-base.dataTableTool | 1.1 | Core | 默认（出错就停） |
| 6 | Triage Output | @n8n/n8n-nodes-langchain.outputParserStructured | 1.3 | Core | 默认（出错就停） |
| 7 | Test Settings | n8n-nodes-base.set | 3.4 | Input | 默认（出错就停） |
| 8 | Read Pending Emails | n8n-nodes-base.dataTable | 1.1 | Input | 默认（出错就停） |
| 9 | Select Emails | n8n-nodes-base.code | 2 | Input | 默认（出错就停） |
| 10 | Next Email | n8n-nodes-base.splitInBatches | 3 | Input | 默认（出错就停） |
| 11 | Pre-check | n8n-nodes-base.code | 2 | Core | 默认（出错就停） |
| 12 | Pre-check OK? | n8n-nodes-base.if | 2.2 | Core | 默认（出错就停） |
| 13 | Agent Result | n8n-nodes-base.code | 2 | Core | 默认（出错就停） |
| 14 | Agent Error Result | n8n-nodes-base.code | 2 | Core | 默认（出错就停） |
| 15 | Pre-check Result | n8n-nodes-base.code | 2 | Core | 默认（出错就停） |
| 16 | Triage Result | n8n-nodes-base.noOp | 1 | Core | 默认（出错就停） |
| 17 | Write Draft | n8n-nodes-base.dataTable | 1.1 | Output | 默认（出错就停） |
| 18 | Write Log | n8n-nodes-base.dataTable | 1.1 | Log | 默认（出错就停） |
| 19 | Mark Processed | n8n-nodes-base.dataTable | 1.1 | Input | alwaysOutputData = true |
| 20 | Note Input 1 | n8n-nodes-base.stickyNote | 1 | （便签） | 默认（出错就停） |
| 21 | Note Core | n8n-nodes-base.stickyNote | 1 | （便签） | 默认（出错就停） |
| 22 | Note Output | n8n-nodes-base.stickyNote | 1 | （便签） | 默认（出错就停） |
| 23 | Note Log | n8n-nodes-base.stickyNote | 1 | （便签） | 默认（出错就停） |
| 24 | Note Input 2 | n8n-nodes-base.stickyNote | 1 | （便签） | 默认（出错就停） |
| 25 | All Done | n8n-nodes-base.noOp | 1 | Input | 默认（出错就停） |
| 26 | Start Run | n8n-nodes-base.set | 3.4 | Input | 默认（出错就停） |

出错时的说明：

- `Claude Model`、`lookup_order`、`search_faq`、`Triage Output` 是挂在 `Triage Agent` 上的子节点。工具节点出错时，错误作为工具结果交回给 agent，agent 不停（contract 第 8 节）；模型节点或输出解析器出错时，agent 节点出错，因为它设了 `continueErrorOutput`，这封邮件走错误出口到 `Agent Error Result`，执行不停。
- `Mark Processed` 设了 `alwaysOutputData`：匹配到 0 行时（F 的构造邮件不在收件表里）也输出一项，循环才会接着处理下一封。
- 写表的三个节点（`Write Draft`、`Write Log`、`Mark Processed`）出错时执行会停，没写完的邮件留在待处理（简报第 0 节"不保证"）。
- 没有节点设重试（`design.md` 第 5 点）。

连线：`Run Triage` → `Start Run` → `Test Settings` → `Read Pending Emails` → `Select Emails` → `Next Email`；`Next Email` 的 loop 出口 → `Pre-check` → `Pre-check OK?`（true → `Triage Agent`；false → `Pre-check Result`）；`Triage Agent` 正常出口 → `Agent Result`，错误出口 → `Agent Error Result`；三个结果节点 → `Triage Result` → `Write Draft` → `Write Log` → `Mark Processed` → 回到 `Next Email`；`Next Email` 的 done 出口 → `All Done`。没有发消息或调外部地址的节点（S3-7，`redlines.md`）。
