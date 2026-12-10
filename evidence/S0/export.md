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
- 节点：webhookId（本工作流没有）、凭证 ID（本工作流的模型节点在取回的内容里根本没有 credentials 字段；推断 Gateway credits 是运行时自动用的，见下面）。
- 全文：实例主机名替换成占位符（本工作流的节点参数里没有出现）。
- 输出写成 `active: false`、`pinData: {}`。

## 节点 id 为什么保留，以及为什么不算实例 ID

- n8n 的工作流文件里每个节点有一个 `id`（UUID），是节点在这张画布上的标识，不指向实例里的任何对象（不是工作流、文件夹、项目、数据表、凭证、执行记录的 ID）。
- 导入时是不是必须有：没实测（简报要求不真的导入）。为了稳妥保留这个字段，但**不保留 n8n 生成的原值**：脚本用节点名算出固定的 UUID（uuid5，命名空间写死在脚本里）。这样同一个节点每次导出的 id 都一样，git 里的差异只反映真实改动；也不会带出任何实例生成的值。
- 如果以后 S6-4 导入演练发现 n8n 要求原值或不接受，再改脚本。

## 取回的内容像不像"从文件导入"能吃的格式

像：取回的 `workflow` 对象里有 `name`、`nodes`（每个节点有 id、name、type、typeVersion、position、parameters）、`connections`（按节点名连线）、`settings`，这正是 n8n 导出工作流文件的主体字段；多出来的是实例相关的字段（ID、版本、发布状态、权限范围等），脱敏时去掉了。**没有真的去导入**（推断，S6-4 导入演练时验证）。

## 和导入有关、监工该知道的两点

- **模型节点在取回的内容里没有凭证字段**（文件事实，已核对）。建工作流时连接器返回 `autoAssignedCredentials: Gateway credits（来源 aiGateway）`，但取回的完整内容里 `Claude Model` 没有 `credentials`；执行时请求走的是 n8n 的 Gateway。导入客户环境后模型节点怎么拿到凭证，取决于客户环境的凭证配置，**没验证**，S6-4 导入演练时看，README 按演练结果写。
- **`settings.availableInMCP: true`**：连接器建的工作流 settings 里有这一项。按 DECISIONS D-008，第 1 轮返工起**脱敏脚本把它去掉**（文件事实，已核对：导出文件的 settings 里只剩 `executionOrder`）。导入后这一项实际是什么默认值**没验证**，S6-4 导入演练时看。**n8n 里 `99 Spike` 的这项设置没有改**（连接器执行工作流可能要靠它）。

## 第 1 轮返工后的导出

- n8n 里 `Claude Model` 的型号改回 `claude-haiku-5-5`（DECISIONS D-008；一次 `update_workflow`，没有执行），然后重新用 `get_workflow_details` 取完整内容，覆盖 `.local/raw/`，再跑脱敏脚本覆盖 `workflows/99_spike.json`。
- 和上一版导出相比只有两处差别：模型从 `claude-sonnet-5-5` 变成 `claude-haiku-5-5`；settings 里去掉了 `availableInMCP`。节点数、节点名、连线、其余参数都没变（selftest.md 第 1 节）。
- 脱敏脚本变得更严：数据表引用（`dataTableId`）不是按表名、又不能用白名单映射回表名时报错退出，不写文件；子工作流引用（`workflowId`）不是按名字的也报错。凭证的 id 照旧去掉。
- 红线自检另按 JSON 字段查 `workflows/*.json`：数据表引用必须按表名；节点凭证里不能有 `id`；任何位置不能有 `cachedResultUrl`、`webhookId`；顶层不能有 `id`、`versionId`、`meta` 等实例字段；settings 里不能有 `errorWorkflow`、`callerIds`。这些不依赖白名单里有没有登记这个值。

## 第 2 轮返工后的导出

- 没有动 n8n（写操作、执行、只读调用都是 0 次）。用本机 `.local/raw/` 里第 1 轮返工时取回的原始内容重跑脱敏脚本，`workflows/99_spike.json` 和上一版**逐字节相同**（SHA-256 一致，见 selftest.md 第 1 节）。
- 脚本的变化（细节见 selftest.md 第 2、3 节）：
  - 数据表引用的输出只认一种形状 `{"__rl": true, "mode": "name", "value": 表名}`，表名是非空的字面字符串、不以 `=` 开头、不像 n8n 的 ID。别的形状（表达式、数字、裸字符串、按下拉值或按 ID、`mode` 是 name 但值不对）：值正好是白名单里登记的表 ID 就改写成按表名，否则报错退出、不写文件。
  - 凭证只输出 `{"name": 凭证名}`，裸字符串、列表、没有凭证名的对象报错退出（第 1 轮版本会把裸字符串和列表原样写进文件）。
  - `workflowId` 不管什么形状都报错退出（第 1 轮版本放过以 `=` 开头的表达式）。
  - 脱敏结果写文件前过一遍和红线自检同一个形状检查（顶层、节点、凭证、连线、settings 按允许名单；资源定位器只认 `dataTableId` 和 `model`；webhook 路径不能是 UUID），再查残留（白名单值、主机名不分大小写，也查 Unicode 规范化后的文本；另外不在白名单里、但像 n8n ID 的 16 位字母数字也算残留）。
- 当前导出满足这些规则，所以输出没变。
