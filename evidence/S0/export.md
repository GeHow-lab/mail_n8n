# S0-3 导出说明

## 走了哪几步

1. 连接器 `get_workflow_details`（detailLevel = full）取 `99 Spike` 的完整内容。
2. 原样存进本机 `.local/raw/99_spike.get_workflow_details.json`（不进 git）。
3. `python3 scripts/sanitize_export.py .local/raw/99_spike.get_workflow_details.json workflows/99_spike.json`
4. `python3 scripts/check_redlines.py .`

脚本输出见 selftest.md。

## 节点对照

n8n 里（连接器返回 nodeCount = 5）和 `workflows/99_spike.json` 里一致，顺序也一样：

| # | 节点名 | 类型 |
|---|---|---|
| 1 | Start Spike | n8n-nodes-base.manualTrigger |
| 2 | Spike Agent | @n8n/n8n-nodes-langchain.agent 3.1 |
| 3 | Claude Model | @n8n/n8n-nodes-langchain.lmChatAnthropic 1.6 |
| 4 | Look Up Order | n8n-nodes-base.dataTableTool 1.1（只有读取行） |
| 5 | Probe Agent Output | n8n-nodes-base.code 2（只读 agent 的输出，不对外调用） |

## 脱敏去掉了什么

- 顶层：工作流 ID、versionId、activeVersionId、activeVersion、parentFolderId（文件夹）、publicationStatus、scopes、createdAt、updatedAt、triggerInfo、tags、meta。
- `meta` 整个去掉：里面是 `aiBuilderAssisted: true`、`builderVariant: "mcp"`，是连接器建工作流时自己打的标记，不是 n8n 的实例 ID；去掉是怕它被误读成"用了 n8n 自带的 AI Builder"（红线第 5 条）。本作品没有用 n8n Assistant、AI Workflow Builder、Ask AI，工作流是执行者用连接器的 `create_workflow_from_code` 建的。
- 节点：webhookId（本工作流没有）、凭证 ID（本工作流的模型节点在取回的内容里根本没有 credentials 字段，Gateway credits 是运行时自动挂的，见下面）。
- 全文：实例主机名替换成占位符（本工作流的节点参数里没有出现）。
- 输出写成 `active: false`、`pinData: {}`。

## 节点 id 为什么保留，以及为什么不算实例 ID

- n8n 的工作流文件里每个节点有一个 `id`（UUID），是节点在这张画布上的标识，不指向实例里的任何对象（不是工作流、文件夹、项目、数据表、凭证、执行记录的 ID）。
- 导入时是不是必须有：没实测（简报要求不真的导入）。为了稳妥保留这个字段，但**不保留 n8n 生成的原值**：脚本用节点名算出固定的 UUID（uuid5，命名空间写死在脚本里）。这样同一个节点每次导出的 id 都一样，git 里的差异只反映真实改动；也不会带出任何实例生成的值。
- 如果以后 S6-4 导入演练发现 n8n 要求原值或不接受，再改脚本。

## 取回的内容像不像"从文件导入"能吃的格式

像：取回的 `workflow` 对象里有 `name`、`nodes`（每个节点有 id、name、type、typeVersion、position、parameters）、`connections`（按节点名连线）、`settings`，这正是 n8n 导出工作流文件的主体字段；多出来的是实例相关的字段（ID、版本、发布状态、权限范围等），脱敏时去掉了。**没有真的去导入**（推断，S6-4 导入演练时验证）。

## 和导入有关、监工该知道的两点

- **模型节点没有凭证字段。** 建工作流时连接器返回 `autoAssignedCredentials: Gateway credits（来源 aiGateway）`，但取回的完整内容里 `Claude Model` 没有 `credentials`；执行时请求走的是 n8n 的 Gateway。推断：导入到客户环境后，模型节点会显示没有凭证，客户要自己选 Anthropic 凭证。README 的导入步骤要写这一条。
- **`settings.availableInMCP: true`** 是新建工作流的默认设置（让 n8n 的 MCP 能访问这个工作流），脚本原样保留了。给客户的文件要不要去掉，由监工定。
