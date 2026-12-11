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

## 第 2 次返工（2026-12-11，执行者第三任）

> 上面 21 次是 S1 首轮和第 1 次返工的记录，没改。下面接着编号。时间按 UTC，精确到秒：写操作的时间取自数据里的时间戳（改名后表的 `updatedAt`、新表的 `createdAt`、新行的 `createdAt`），其余取自本机会话记录里每次调用的时间。
> 动 n8n 之前：仓库这部分已经提交（`db07482`，08:54:03）；`check_data.py` 退出码 0，五个坏样本各退出 1，红线自检两种模式退出码 0（`redlines.md` 第 1 轮）。
> **中间断网。** 04:49:55 到 08:41:07（约 3 小时 51 分）电脑合盖、网络断开，这段时间没有任何操作。断网时我还在改仓库文件，没碰过 n8n。恢复后先看了 `git status` 和 `check_data.py` 的结果，确认工作区和离开时一样；在 n8n 上又按名字搜了一次 `demo_retired_s1r2_`，0 张，确认断网前没动过 n8n。

### 动手前的只读确认

- `get_user_preferences`（个人项目的 ID）调了 5 次：前 4 次连接被重置（ECONNRESET），第 5 次返回没有保存的偏好，和简报不冲突。
- `search_data_tables`（query = `demo_`）调了 2 次：第 1 次连接被重置；第 2 次 11 张表，和第 1 次返工结束时一样，全部在白名单里。
- `search_data_tables`（query = `demo_retired_s1r2_`）：0 张。

### 写操作（成功 9 次；另有 3 次连接被重置，逐次读回确认没生效后才重试）

每张表的顺序和上一次一样：确认它的 ID 在白名单里 → 改名 → 白名单里那一项的名字跟着改 → 用原名新建表 → 新表的 ID 马上记进白名单 → 加行。白名单的改动时间：`demo_expected` 改名后 08:57:40 改名字、建表后 08:58:01 记新 ID；`demo_inbox` 改名后 09:04:54 改名字、建表后 09:05:11 记新 ID。

| # | 时间 | 工具 | 对象 | 做了什么 | 目标在白名单里 |
|---|---|---|---|---|---|
| 22 | 08:57:34 | `rename_data_table` | `demo_expected` → `demo_retired_s1r2_expected` | 旧预期表改名，内容不动 | 是 |
| 23 | 08:57:49 | `create_data_table` | `demo_expected` | 建表，9 列都是 string，和旧表相同 | 建好即记入 |
| 24 | 08:59:06 | `add_data_table_rows` | `demo_expected` | 加 5 行，`data/demo_expected.csv` 的 E-001 到 E-005 | 是 |
| 25 | 09:01:38 | `add_data_table_rows` | `demo_expected` | 加 5 行，E-006 到 E-010（第一次在 09:00:20 连接被重置，见下） | 是 |
| 26 | 09:03:22 | `add_data_table_rows` | `demo_expected` | 加 5 行，E-011 到 E-015（第一次在 09:02:24 连接被重置，见下） | 是 |
| 27 | 09:04:09 | `add_data_table_rows` | `demo_expected` | 加 5 行，E-016 到 E-020 | 是 |
| 28 | 09:04:48 | `rename_data_table` | `demo_inbox` → `demo_retired_s1r2_inbox` | 旧邮件表改名，内容不动（第一次在 09:04:20 连接被重置，见下） | 是 |
| 29 | 09:05:05 | `create_data_table` | `demo_inbox` | 建表，8 列都是 string，和旧表相同 | 建好即记入 |
| 30 | 09:05:40 | `add_data_table_rows` | `demo_inbox` | 加 20 行，内容是 `data/demo_inbox.csv` | 是 |

`demo_expected` 分 4 批、每批 5 行：20 行转成 JSON 约 32,000 个字符（最长一行约 2,700），连接器这次一直在重置连接，分小批是为了一批失败时好确认、好重试。`demo_inbox` 约 7,700 个字符，一批加完。`demo_orders`、`demo_faq` 和三张空表没动（CSV 和列都没变）。

**第 23 次和第 24 次之间仓库又提交了一次。** 08:58 准备第一批数据时，我发现 E-001、E-002 两行的日期条件里写的是 `[\w\'-]`：`'` 前面多了一个反斜杠。JavaScript 正则里 `\'` 就是 `'`，判法不变，但这是多余的写法，别的行都没有。我在 CSV 里删了这个反斜杠（会话临时目录里的生成脚本也同样改了），重跑 `check_data.py`（退出码 0，目标 148 个、夹具 270 个全部一致），红线自检两种模式退出码 0，08:58:34 提交 `afd1fb6`，然后从改好的 CSV 取数据加行。所以 n8n 里装的是 `afd1fb6` 的内容，第 3 节的逐格比对也是拿它比的。

**三次连接被重置，怎么确认没生效：**

1. 09:00:20，第 25 次的第一次尝试（E-006 到 E-010）。读 `demo_expected`（limit 1，按 `createdAt` 倒序），`count` 是 5，说明这一批一行都没进去；09:01:35 重试，返回 `insertedCount` 5。
2. 09:02:24，第 26 次的第一次尝试（E-011 到 E-015）。先按 `email_id = E-003` 过滤读了一次，`count` 是 1——这是过滤后的条数，回答不了问题，是我读错了办法；接着不带过滤、按 `id` 倒序读 1 行，`count` 是 10，最后一行是 E-010（id 10），说明这一批没进去；09:03:19 重试，返回 `insertedCount` 5。
3. 09:04:20，第 28 次的第一次尝试（`demo_inbox` 改名）。按名字搜 `inbox`，还是 `demo_inbox` 和 `demo_retired_s1r1_inbox` 两张，没有 `demo_retired_s1r2_inbox`，说明没改成；09:04:45 重试成功。

事后的旁证：`demo_expected` 读回 20 行，`count` 20，id 从 1 到 20 没有空号；`demo_retired_s1r2_inbox` 的 `updatedAt` 是 09:04:48，正是重试那次的时间。

第一批加完后（08:59:26）按 `email_id = E-001` 读了 1 行，和 CSV 的 E-001 对过，九列都相同，才接着加后面几批。

留下的旧表：这次新留 2 张，`demo_retired_s1r2_expected`（20 行）、`demo_retired_s1r2_inbox`（20 行）。上一次留下的 3 张 `demo_retired_s1r1_*` 没动：它们的 `updatedAt` 还是上一次改名的时间（03:36:47、03:39:35、03:40:50）。都没删、没清空，以后由用户在界面里删。

没有做的：删表、删行、删列、改列名、清空表；动 `demo_retired_s1r1_*`；建、改、执行、发布、下线、归档工作流；调模型（会调模型的执行 0 次）；用 n8n 自带的 AI；用连接器的 skill 和独立 Agent 工具。

### 只读调用（本次）

| 工具 | 查询条件 | 次数 | 结果 |
|---|---|---|---|
| `get_user_preferences` | 个人项目的 ID | 5 | 前 4 次连接被重置；第 5 次：没有保存的偏好 |
| `search_data_tables` | 个人项目，query = `demo_` | 3 | 第 1 次连接被重置；改表前 11 张；改表后 13 张（`tables.md` 第 1 节） |
| `search_data_tables` | 个人项目，query = `demo_retired_s1r2_` | 1 | 0 张（动手前确认） |
| `search_data_tables` | 个人项目，query = `inbox` | 1 | 2 张：`demo_inbox`、`demo_retired_s1r1_inbox`（确认第 28 次第一次尝试没生效） |
| `get_data_table_rows` | `demo_expected`，加行过程中核对 | 4 | 上面"怎么确认没生效"里的四次：E-001 一行；`count` 5；过滤后 `count` 1；`count` 10、最后一行 E-010 |
| `get_data_table_rows` | 七张表，limit 100（四张有数据的按编号排序） | 10 | 3 次连接被重置（`demo_inbox` 2 次、`demo_drafts` 1 次），重试成功；20、20、12、30、0、0、0 行，原文存本机 `.local/raw/` |
| `get_data_table_rows` | 两张 `demo_retired_s1r2_*`，limit 1 和 limit 3 | 4 | 各有 1 次连接被重置，重试成功；`count` 都是 20，读到的行是改之前的内容（`tables.md` 第 1 节） |

`get_data_table_rows` 共 18 次，其中 5 次连接被重置。所有调用都带白名单里的 ID 或名字条件（`demo_`、`demo_retired_s1r2_`、`inbox`），结果里没有不属于本作品的对象。没调：`get_instance_context`、`get_instance_activity`、`expand_instance_activity`、`n8n://instance/context` 资源；任何工作流工具；Upwork 连接器；n8n 自带的 AI。这次没有做网页搜索。

### 连接器之外（本次）

- 本机写文件：`.local/n8n_ids.json` 里两张旧表的名字改成 `demo_retired_s1r2_*`，加了两张新表的 ID（现在共 13 张表）；`.local/raw/` 存了 7 张表的读回原文、改表后的 `search_data_tables` 原文、两张 `demo_retired_s1r2_*` 的读回，文件名都以 `s1r2_` 开头。都不进 git。
- 读回原文这次不是手抄的：连接器的返回会原样记在本机的会话记录里，我用一个一次性脚本按工具名、表 ID 和时间从会话记录里取出返回的文字，原样写进 `.local/raw/`（做法见 `tables.md` 第 3 节）。
- 坏样本、夹具生成脚本、取读回的脚本都在会话临时目录，不在仓库里。
