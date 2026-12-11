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

## 第 1 次返工（2026-12-11，执行者第二任）

> 上面 11 次是 S1 首轮的记录，没改。下面接着编号。时间按 UTC，取自工具返回的时间戳（表的 `createdAt`、改名后表的 `updatedAt`、行的 `createdAt`），精确到分钟。
> 动 n8n 之前，仓库这部分已经提交（`9049512`），`check_data.py` 退出码 0，红线自检两种模式退出码 0（`redlines.md` 第 1 节）。

### 动手前确认的工具清单

连接器里和数据表有关的工具只有 8 个：`search_data_tables`、`get_data_table_rows`、`create_data_table`、`rename_data_table`、`add_data_table_rows`、`add_data_table_column`、`rename_data_table_column`、`delete_data_table_column`。**没有改行、删行、删表、清空表的工具**，和监工看到的一致。所以按简报的办法：旧表改名留着，用原名新建表再灌数据。删列和改列名的工具这次没用。

### 写操作（共 10 次）

每张表的顺序都是：确认它的 ID 在白名单里 → 改名 → 白名单里那一项的名字跟着改 → 用原名新建表 → 新表的 ID 马上记进白名单 → 加行。

| # | 时间 | 工具 | 对象 | 做了什么 | 目标在白名单里 |
|---|---|---|---|---|---|
| 12 | 03:36 | `rename_data_table` | `demo_expected` → `demo_retired_s1r1_expected` | 旧预期表改名，内容不动 | 是 |
| 13 | 03:37 | `create_data_table` | `demo_expected` | 建表，9 列都是 string（比旧表多 `order_fact_columns`） | 建好即记入 |
| 14 | 03:38 | `add_data_table_rows` | `demo_expected` | 加 10 行，`data/demo_expected.csv` 的 E-001 到 E-010 | 是 |
| 15 | 03:39 | `add_data_table_rows` | `demo_expected` | 加 10 行，E-011 到 E-020 | 是 |
| 16 | 03:39 | `rename_data_table` | `demo_inbox` → `demo_retired_s1r1_inbox` | 旧邮件表改名，内容不动 | 是 |
| 17 | 03:40 | `create_data_table` | `demo_inbox` | 建表，8 列都是 string，和旧表相同 | 建好即记入 |
| 18 | 03:40 | `add_data_table_rows` | `demo_inbox` | 加 20 行，内容是 `data/demo_inbox.csv` | 是 |
| 19 | 03:40 | `rename_data_table` | `demo_faq` → `demo_retired_s1r1_faq` | 旧常见问题表改名，内容不动 | 是 |
| 20 | 03:41 | `create_data_table` | `demo_faq` | 建表，4 列都是 string，和旧表相同 | 建好即记入 |
| 21 | 03:41 | `add_data_table_rows` | `demo_faq` | 加 12 行，内容是 `data/demo_faq.csv` | 是 |

改名、同名建表都一次成功，没有遇到报错或没料到的情况。`demo_orders`、`demo_drafts`、`demo_run_log`、`demo_test_results` 没动（`demo_orders` 的 CSV 没改；后三张是空表，列没改）。

留下的旧表 3 张：`demo_retired_s1r1_expected`（20 行）、`demo_retired_s1r1_inbox`（20 行）、`demo_retired_s1r1_faq`（12 行）。没删、没清空，以后由用户在界面里删。

没有做的：删表、删行、删列、改列名、清空表；建、改、执行、发布、下线、归档工作流；调模型（会调模型的执行 0 次）；用 n8n 自带的 AI；用连接器的 skill 和独立 Agent 工具。

### 只读调用（本次）

| 工具 | 查询条件 | 次数 | 结果 |
|---|---|---|---|
| `get_user_preferences` | 个人项目的 ID | 1 | 没有保存的偏好 |
| `search_data_tables` | 个人项目，query = `demo_` | 3 | 改表前 2 次（第 1 次连接被重置 ECONNRESET，重试成功，8 张表）；改表后 1 次，11 张表（`tables.md` 第 1 节） |
| `get_data_table_rows` | 三张新表 `demo_expected`、`demo_inbox`、`demo_faq`，limit 100，按编号排序 | 3 | 20、20、12 行，原文存本机 `.local/raw/` |
| `get_data_table_rows` | `demo_orders`，limit 100，按编号排序 | 1 | 30 行，原文存本机 |
| `get_data_table_rows` | `demo_drafts`、`demo_run_log`、`demo_test_results`，limit 100 | 4 | 都是 0 行（`demo_test_results` 第 1 次连接被重置，重试成功） |
| `get_data_table_rows` | 三张 `demo_retired_s1r1_*`，limit 1 | 3 | `count` 20、20、12，第一行是改之前的内容 |

所有调用都带白名单里的 ID 或 `demo_` 名字条件，结果里没有不属于本作品的对象。没调：`get_instance_context`、`get_instance_activity`、`expand_instance_activity`、`n8n://instance/context` 资源；任何工作流工具；Upwork 连接器。

### 连接器之外（本次）

- 本机写文件：`.local/n8n_ids.json` 里三张旧表的名字改成 `demo_retired_s1r1_*`，加了三张新表的 ID（现在共 11 张表）；`.local/raw/` 存了 7 张表的读回原文和一份去掉 ID 的列清单。都不进 git。
- 坏样本、夹具生成用的一次性脚本、读回比对的篡改自测都在会话临时目录，不在仓库里。
