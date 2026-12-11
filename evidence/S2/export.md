# 导出说明（S2-6 的导出和脱敏部分）

结论：`workflows/01_triage_and_draft.json` 是验收结束后取回的第二份快照脱敏得来的。脱敏脚本退出 0，7 个节点，节点名和 n8n 里的一致。同一份原文重跑脚本，得到的文件逐字节相同。红线自检的结果在 `redlines.md`。

## 1. 走了哪几步

1. 第 5 次验收（#13）结束后，用连接器的 `get_workflow_details`（完整内容）取回 `01 Triage & Draft`。
2. 原样存进本机 `.local/raw/01_triage_and_draft.s2_snapshot2.get_workflow_details.json`（不进 git，原文带实例信息）。这就是 `freeze_check.md` 里的第二份快照。
3. `python3 scripts/sanitize_export.py .local/raw/01_triage_and_draft.s2_snapshot2.get_workflow_details.json workflows/01_triage_and_draft.json`
4. `python3 scripts/check_redlines.py .`（两种模式的输出见 `redlines.md`）

另外两项核对：

- 写证据时，把第 3 步的输出改写到会话临时目录重跑了一遍，和仓库里的文件用 `cmp` 比，逐字节相同。仓库文件的 SHA-256 是 `569b93b6f678688a05193a100accceffc5606b62c05b573f67122588a351b4d5`。
- `scripts/check_prompt.py` 用的就是这份导出文件（`prompt_check_output.md`）。

## 2. 脱敏脚本的输出

第 3 步的原文（重跑时的输出，只有最后一行的写入路径不同）：

```
节点数：原始 7，脱敏后 7
节点名一致：是
  - Run Triage
  - Sample Email
  - Triage Agent
  - Claude Model
  - lookup_order
  - search_faq
  - Triage Output
已写入 workflows/01_triage_and_draft.json
exit=0
```

## 3. 节点对照表

n8n 里取回的内容（`nodeCount` 是 7）和导出文件里一致，顺序也一样：

| # | 节点名 | 类型 | 版本 | 做什么 |
|---|---|---|---|---|
| 1 | Run Triage | n8n-nodes-base.manualTrigger | 1 | 手动触发 |
| 2 | Sample Email | n8n-nodes-base.set | 3.5 | 写死的一封邮件：email_id、from_email、from_name、subject、body、received_at 六个字段，验收时一次换一封 |
| 3 | Triage Agent | @n8n/n8n-nodes-langchain.agent | 3.1 | AI Agent。系统提示词是固定文字（`prompts/system_prompt.md`）；用户消息是一句说明加六个字段的 JSON；最大轮数 5；带输出格式；返回中间步骤 |
| 4 | Claude Model | @n8n/n8n-nodes-langchain.lmChatAnthropic | 1.6 | 模型 `claude-haiku-5-5`；最多输出 1024 token；思考关闭；不设温度（D-016，见 `temperature.md`） |
| 5 | lookup_order | n8n-nodes-base.dataTableTool | 1.1 | 只读：按名字引用 `demo_orders`，操作是读取行（get），条件 `order_id` 等于，最多 1 行 |
| 6 | search_faq | n8n-nodes-base.dataTableTool | 1.1 | 只读：按名字引用 `demo_faq`，操作是读取行（get），条件 `topic` 等于，最多 10 行 |
| 7 | Triage Output | @n8n/n8n-nodes-langchain.outputParserStructured | 1.3 | 输出格式：route（reply 或 escalate）、reason、draft_subject、draft_body 四个字段，都必填 |

连线：`Run Triage` → `Sample Email` → `Triage Agent`；`Claude Model`、`lookup_order`、`search_faq`、`Triage Output` 分别作为模型、两个工具、输出格式接到 `Triage Agent` 上。没有别的节点，没有发消息或调外部地址的节点（S2-2）。

## 4. 脱敏去掉了什么

脚本的规则和 S0 一样（`evidence/S0/export.md`），这次实际起作用的是：

- 顶层：工作流 ID、versionId、activeVersionId、activeVersion、parentFolderId（文件夹）、publicationStatus、scopes、isArchived、createdAt、updatedAt、nodeCount、nodeGroups、triggerCount、canExecute、tags、`meta`、取回内容外层的 triggerInfo。只留 name、description、nodes、connections、settings，再写上 `active: false`、`pinData: {}`。
- `meta` 里是 `aiBuilderAssisted`、`builderVariant` 两个键，是连接器建工作流时自己打的标记。本作品没有用 n8n 自带的 AI（Assistant、AI Workflow Builder、Ask AI），工作流是执行者用连接器的 `create_workflow_from_code` 建的、之后用 `update_workflow` 改的。
- settings 里的 `availableInMCP`（D-008），剩下 `executionOrder: v1`。
- 节点上没有凭证字段：取回的内容里 `Claude Model` 本来就没有 credentials，和 S0 的 `99 Spike` 一样。节点也没有 webhookId。
- 节点 `id` 换成按节点名算出的固定 UUID（脚本里的做法，理由见 `evidence/S0/export.md`），不带出 n8n 生成的原值。
- 两个工具节点对数据表是**按名字**引用的（`demo_orders`、`demo_faq`），导出里没有数据表 ID。

导出文件里 `active` 是 false：工作流在 n8n 里也没有发布（取回时的发布状态是未发布），本阶段没有做过发布、下线、归档或删除。
