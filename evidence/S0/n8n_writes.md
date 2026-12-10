# S0 对 n8n 的操作清单

> 时间按 UTC，2026-12-10。对象一律用名字指代，不写 ID。所有对象的 ID 都在建好后立刻记进本机白名单 `.local/n8n_ids.json`（不进 git）。
> 白名单里的对象：个人项目（只用来放作品文件夹）、作品文件夹 `Support Email Triage (demo)`、工作流 `99 Spike`、数据表 `demo_spike`、实例主机名。

## 写操作和执行（按时间顺序）

| # | 时间 | 工具 | 对象 | 做了什么 | 目标在白名单里 |
|---|---|---|---|---|---|
| 1 | 17:53 | `create_folder` | `Support Email Triage (demo)` | 在个人项目根目录建作品文件夹 | 建好即记入 |
| 2 | 17:53 | `create_data_table` | `demo_spike` | 建表，三列都是字符串：order_id、status、eta | 建好即记入 |
| 3 | 17:53 | `add_data_table_rows` | `demo_spike` | 加 3 行假数据：SP-1001 shipped 2026-12-14；SP-1002 processing 2026-12-18；SP-1003 delivered 2026-12-08 | 是 |
| 4 | 17:54 | `create_workflow_from_code` | `99 Spike` | 在作品文件夹里建工作流：手动触发 → AI Agent（最大轮数 3、返回中间步骤），挂 Claude 模型节点（Haiku 5.5，凭证由连接器自动挂 Gateway credits）和数据表工具（只读，按表名引用 `demo_spike`） | 建好即记入 |
| 5 | 17:55 | `execute_workflow`（manual） | `99 Spike` | 执行 #1（会调模型的执行第 1 次，上限 6 次；这次执行里 2 轮模型调用） | 是 |
| 6 | 17:55 | `update_workflow` | `99 Spike` | 加 Code 节点 `Probe Agent Output`，接在 agent 后面（只读 agent 的输出，不对外调用） | 是 |
| 7 | 17:55 | `execute_workflow`（manual） | `99 Spike` | 执行 #2（会调模型的执行第 2 次，上限 6 次；这次执行里 2 轮模型调用） | 是 |
| 8 | 17:55 | `update_workflow` | `99 Spike` | `Claude Model` 的型号改成 `claude-sonnet-5-5` | 是 |
| 9 | 17:55 | `execute_workflow`（manual） | `99 Spike` | 执行 #3（会调模型的执行第 3 次，上限 6 次；这次执行里 2 轮模型调用） | 是 |
| 10 | 18:11 | `update_workflow` | `99 Spike` | 第 1 轮返工：`Claude Model` 的型号改回 `claude-haiku-5-5`（DECISIONS D-008）。改完没有执行 | 是（改之前对过白名单） |

没有做的：发布、下线、归档、删除、恢复历史版本、装社区节点、建凭证、填密钥、改别的工作流或数据表、用连接器的 skill 和独立 Agent 工具。

第 1 轮返工只新增了第 10 条这一次写操作，没有新增执行，累计仍是 3 次执行，每次 2 轮模型调用，共 6 次模型调用。`99 Spike` 的 `availableInMCP` 设置没有改（只在导出文件里去掉）。

第 2 轮返工（2026-12-10 约 18:30 UTC 起，新起的执行者）没有对 n8n 做任何操作：写操作、执行、只读调用都是 0 次，没有新增模型调用。导出文件是用本机 `.local/raw/` 里第 1 轮返工时取回的原始内容重跑脱敏脚本得到的，和上一版逐字节相同（selftest.md 第 1 节）。

## 只读调用（简表）

| 工具 | 查询条件 | 结果 |
|---|---|---|
| `search_projects` | type = personal | 1 条（本人的个人项目） |
| `get_user_preferences` | projectId = 个人项目 | 没有保存的偏好，和简报不冲突 |
| `search_folders` | 个人项目，query = "Support Email Triage" | 0 条（建之前确认没有重名） |
| `search_data_tables` | 个人项目，query = "demo_" | 0 条 |
| `search_workflows` | 个人项目，query = "99 Spike" | 0 条 |
| `list_n8n_gateway_services` | 无参数（返回 Gateway 支持的节点和凭证类型，不涉及实例里的对象） | Anthropic 聊天模型节点在名单里 |
| `get_workflow_sdk_reference`、`search_nodes`、`get_node_types` | 节点名称（AI Agent、Anthropic Chat Model、data table tool、manual trigger） | 节点定义，不涉及实例里的对象 |
| `validate_workflow` | 本工作流的代码 | 通过 |
| `get_workflow_details` | `99 Spike` 的 ID（2 次：建好后一次，导出时一次） | 导出那次原样存进 `.local/raw/` |
| `explore_node_resources` | Anthropic 模型列表，凭证填 aiGateway | 报错：凭证不存在 |
| `list_credentials` | query = "Gateway credits"，type = anthropicApi | 0 条 |
| `get_workflow_execution` | `99 Spike` 的 ID + 执行 #1、#2、#3 | 取 token 数和输出 |
| `search_workflow_executions` | workflowId = `99 Spike` 的 ID | 3 条，全是本工作流的手动执行 |
| `get_workflow_details`（第 1 轮返工） | `99 Spike` 的 ID，detailLevel = full（18:11，改型号之后） | 原样覆盖 `.local/raw/`，再脱敏覆盖 `workflows/99_spike.json` |

搜索结果里没有出现过无关条目（所有搜索都带名字或 ID 过滤，结果要么 0 条，要么只有本作品的对象）。

没调：`get_instance_context`、`get_instance_activity`、`expand_instance_activity`、`n8n://instance/context` 资源；n8n 自带的 AI；Upwork 连接器。

## 连接器之外

- WebFetch 读了一页 n8n 公开文档（docs.n8n.io/data/data-tables/），用于 S0-5 第 5 条。
- 本机写文件：`.local/n8n_ids.json`、`.local/raw/`（都不进 git）；临时的违规样本放在会话的临时目录里，不在仓库内。
