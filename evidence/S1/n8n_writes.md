# S1 对 n8n 的操作清单

> 时间按 UTC，2026-12-11。对象一律用名字指代，不写 ID。每建一张表，紧接着把它的 ID 记进本机白名单 `.local/n8n_ids.json`（不进 git），再做下一步。写入行之前，确认目标表的 ID 在白名单里。
> 本阶段没有建、改、执行任何工作流，没有调模型。

## 写操作（按时间顺序，共 11 次）

| # | 时间 | 工具 | 对象 | 做了什么 | 目标在白名单里 |
|---|---|---|---|---|---|
| 1 | 02:41 | `create_data_table` | `demo_inbox` | 建表，8 列都是 string | 建好即记入 |
| 2 | 02:41 | `create_data_table` | `demo_expected` | 建表，8 列都是 string | 建好即记入 |
| 3 | 02:42 | `create_data_table` | `demo_orders` | 建表，11 列，`total_usd` 是 number，其余 string | 建好即记入 |
| 4 | 02:42 | `create_data_table` | `demo_faq` | 建表，4 列都是 string | 建好即记入 |
| 5 | 02:42 | `create_data_table` | `demo_drafts` | 建表，11 列都是 string | 建好即记入 |
| 6 | 02:43 | `create_data_table` | `demo_run_log` | 建表，14 列，`duration_ms` 是 number，其余 string | 建好即记入 |
| 7 | 02:43 | `create_data_table` | `demo_test_results` | 建表，15 列，5 个 `*_pass` 是 boolean，其余 string | 建好即记入 |
| 8 | 02:44 | `add_data_table_rows` | `demo_faq` | 加 12 行，内容是 `data/demo_faq.csv` | 是 |
| 9 | 02:44 | `add_data_table_rows` | `demo_orders` | 加 30 行，内容是 `data/demo_orders.csv`（`total_usd` 按数字写入） | 是 |
| 10 | 02:45 | `add_data_table_rows` | `demo_inbox` | 加 20 行，内容是 `data/demo_inbox.csv` | 是 |
| 11 | 02:45 | `add_data_table_rows` | `demo_expected` | 加 20 行，内容是 `data/demo_expected.csv` | 是 |

七张表都建在个人项目下（`create_data_table` 只能指定项目，不能指定文件夹）。各列的完整定义见 `tables.md` 第 1 节。

没有做的：第 0 步给 `99 Spike` 的版本起名（见下）；发布、下线、归档、删除；删表、删列、改列名；恢复历史版本；装社区节点；建凭证、填密钥；建或改工作流；执行工作流；用连接器的 skill 和独立 Agent 工具；用 n8n 自带的 AI。

## 第 0 步：给 `99 Spike` 的当前版本起名"S0 passed"——没做成

连接器没有给已有版本起名或改名的工具。和版本有关的工具里：`get_workflow_history`、`get_workflow_version`、`get_workflow_versions_diff` 只读；`restore_workflow_version` 是恢复，简报禁止；`update_workflow` 有 `versionName` 参数，但它只能和一次内容改动一起提交，生成的是一个新版本，不是给现有版本起名。简报要求"不改工作流内容、不要用别的办法代替"，所以没有做。需要的话请用户在 n8n 界面里的版本历史里手动起名。

顺带看到的（只读）：`99 Spike` 版本历史里最新的一条是 2026-12-11 00:19 的界面自动保存（不是经连接器改的）。和它前一个版本（2026-12-10 18:11，经连接器把型号改回 Haiku 5.5 的那次）比，没有增删节点和连线；有改动标记的三个节点里，`Look Up Order` 和 `Probe Agent Output` 只是去掉了几个取默认值的参数（`resource`、`returnAll`、过滤条件里的 `condition`、`mode`、`language`），`Claude Model` 有改动标记但差异为空。推断：是用户在界面里打开过这个工作流（HANDOFF 提到的凭证栏截图），界面保存时去掉了默认值。`workflows/99_spike.json` 是按 18:11 那个版本导出的，本阶段没有重新导出（S1 不导出工作流）。要不要重新导出、在哪个版本上起名，请监工定。

## 只读调用（简表）

| 工具 | 查询条件 | 次数 | 结果 |
|---|---|---|---|
| `get_workflow_history` | `99 Spike` 的 ID，limit 3 | 1 | 3 个版本，见上一节 |
| `get_workflow_versions_diff` | `99 Spike` 的 ID，最新两个版本 | 1 | 见上一节 |
| `get_user_preferences` | 个人项目的 ID | 1 | 没有保存的偏好，和简报不冲突 |
| `search_data_tables` | 个人项目，query = `demo_` | 2 | 建表前 1 条（`demo_spike`）；建表后 8 条（7 张新表加 `demo_spike`） |
| `get_data_table_rows` | 四张有数据的表，limit 100，按编号排序 | 4 | 20、20、30、12 行 |
| `get_data_table_rows` | 三张空表，limit 5 | 3 | 都是 0 行 |
| `get_data_table_rows` | `demo_faq` topic = refunds；`demo_orders` order_id = ORD-10999 | 2 | 2 行；0 行（`tables.md` 第 4 节） |
| `get_workflow_details`（补充任务） | `99 Spike` 的 ID，detailLevel = full | 1 | 原样存进本机 `.local/raw/`，重新导出 `workflows/99_spike.json`（`spike_reexport.md`） |

所有查询都带白名单里的 ID 或 `demo_` 名字条件，结果里没有出现不属于本作品的东西。

没调：`get_instance_context`、`get_instance_activity`、`expand_instance_activity`、`n8n://instance/context` 资源；`search_workflows`、`search_projects`（项目 ID 已在白名单里，不用再查）；n8n 自带的 AI；Upwork 连接器。

## 连接器之外

- 网页搜索 1 次：查编造的店名 "Quillmoor" 有没有撞上真实的家居店，没有找到同名的店（只是搜索结果里没有，不等于世界上一定没有）。
- 本机写文件：`.local/n8n_ids.json` 加了 7 张表的 ID（不进 git）。生成 CSV 的一次性脚本、坏样本、判法自测都放在会话临时目录，不在仓库里。
