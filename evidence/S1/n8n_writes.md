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

## 第 3 次返工（2026-12-11，执行者第四任）

> 上面 30 次是 S1 首轮、第 1 次和第 2 次返工的记录，没改。下面接着编号。时间按 UTC，精确到秒：写操作的时间取自数据里的时间戳（改名后表的 `updatedAt`、新表的 `createdAt`、新行的 `createdAt`），其余取自本机会话记录里每次调用的时间。
> 动 n8n 之前：仓库这部分已经提交（`c4a0873`，10:56:19）。提交前 `check_data.py` 退出码 0；坏样本 10:54 跑过一次，七个坏样本和"找不到 node"的退出码（1、1、1、1、1、1、0、2）和 `check_data_output.md` 第 2 节相同，那次的输出后来被覆盖；红线自检两种模式退出码 0（`redlines.md` 第 1 轮）。
> 只有 `data/demo_expected.csv` 变了（和 `afd1fb6` 比 40 格，`rework_r3.md` 第 10 节），所以只换 `demo_expected` 这一张表。另外三份 CSV 没变。

### 动手前的只读确认

- `get_user_preferences`（个人项目的 ID），10:56:44：没有保存的偏好，和简报不冲突。
- `search_data_tables`（query = `demo_`），10:56:44：13 张，和第 2 次返工结束时一样，全部在白名单里。

### 写操作（12 次，没有连接重置）

顺序和前两次一样：确认它的 ID 在白名单里 → 改名 → 白名单里那一项的名字跟着改 → 用原名新建表 → 新表的 ID 马上记进白名单 → 加行。

白名单的改动时间：
- 第 31 次改名后，10:59:36 改名字；第 32 次建表后，10:59:46 记新 ID。
- 第 37 次改名后，11:05:19 改名字；第 38 次建表后，11:05:28 记新 ID。

| # | 时间 | 工具 | 对象 | 做了什么 | 目标在白名单里 |
|---|---|---|---|---|---|
| 31 | 10:59:32 | `rename_data_table` | `demo_expected` → `demo_retired_s1r3_expected` | 第 2 次返工版的预期表改名，内容不动 | 是 |
| 32 | 10:59:42 | `create_data_table` | `demo_expected` | 建表，9 列都是 string，和旧表相同（第一次） | 建好即记入 |
| 33 | 11:00:29 | `add_data_table_rows` | `demo_expected`（第一次建的） | 加 5 行，E-001 到 E-005 | 是 |
| 34 | 11:01:25 | `add_data_table_rows` | 同上 | 加 5 行，E-006 到 E-010 | 是 |
| 35 | 11:02:20 | `add_data_table_rows` | 同上 | 加 5 行，E-011 到 E-015 | 是 |
| 36 | 11:03:19 | `add_data_table_rows` | 同上 | 加 5 行，E-016 到 E-020。**E-020 的 `rationale` 抄错了一处**，见下 | 是 |
| 37 | 11:05:15 | `rename_data_table` | `demo_expected`（第一次建的）→ `demo_retired_s1r3_typo_expected` | 抄错一格的那张改名留着，内容不动（监工定 A） | 是 |
| 38 | 11:05:23 | `create_data_table` | `demo_expected` | 建表，9 列都是 string，和旧表相同（第二次） | 建好即记入 |
| 39 | 11:06:09 | `add_data_table_rows` | `demo_expected` | 加 5 行，E-001 到 E-005 | 是 |
| 40 | 11:06:57 | `add_data_table_rows` | `demo_expected` | 加 5 行，E-006 到 E-010 | 是 |
| 41 | 11:07:52 | `add_data_table_rows` | `demo_expected` | 加 5 行，E-011 到 E-015 | 是 |
| 42 | 11:08:58 | `add_data_table_rows` | `demo_expected` | 加 5 行，E-016 到 E-020 | 是 |

分 4 批、每批 5 行，和上一次一样，是为了一批出问题时好确认。

### 每批怎么准备、怎么核对

- **发之前。** 用一次性脚本从 `data/demo_expected.csv` 按批打印出要发的 JSON（`json.dumps(rows[a:b])`）。
- **发的时候。** 连接器的 `add_data_table_rows` 只收参数，不能读文件，所以参数是我照着刚打印出的内容逐字写出来的。
- **发之后。** 马上跑另一个一次性脚本（在 `<临时目录>`），从本机会话记录里取出这一批**实际发出去的参数**，和 CSV 逐格比。

两次灌表都是这样做的。

### 抄错的一格：经过

1. 第一次灌表，第 33、34、35 次发完各比一次（每次把已发出的各批一起比），累计 45、90、135 格，都是 0 处不一致。
2. 第 36 次发完（11:03:21 比），180 格里 1 处不一致：**E-020 的 `rationale`**。
   - CSV 里是 `No order number other than ORD-10436 appears.`；
   - 发出去的是 `No order number appears.`，漏了 `other than ORD-10436`。

   E-019 同一位置那句正好是 `No order number appears.`，很可能是抄的时候被它带偏了。
3. 11:03:45 不带过滤读回第一次建的整张表。返回有 61,082 个字符，超过本机 Claude Code 单次结果的上限，被它存成了本机文件（这是本机的做法，和 n8n、连接器无关）。原文另存为 `.local/raw/s1r3_attempt1_demo_expected.get_data_table_rows.json`。逐格比：
   - 20 行，`count` 20，id 1 到 20；
   - 180 格里 179 格和 CSV 一致，不一致的就是这一格。

   确认 n8n 里存的就是错的。这一格是说明文字，评分用的 `must_include`、`must_not_include` 等列 20 行都对。
4. 连接器没有改行、删行的工具，按简报"出现没料到的情况就停下来问监工"，11:04:43 问监工，给了三个办法：
   - A 再改名、重建、重灌（我建议）；
   - B 请用户在界面里手改这一格；
   - C 不改，S1-5 记为不通过。
5. 11:05:00 监工定 A，提了三点要求：
   - 行数据不凭记忆或手打，先用脚本按批打印、照打印的发，每批发出后马上逐格对 CSV；
   - 重试后还有不一致就停下来报，不试第三次；
   - 两个证据文件如实写经过和两张新留的旧表。
6. 照做（第 37–42 次）。第 39、40、41、42 次发完各比一次，累计 45、90、135、180 格，都是 0 处不一致。后面的读回比对也是 0 处不一致（`tables.md` 第 3 节）。

**说明：** 第一次也是先用脚本打印、每批发完就比的，第二次的做法和第一次相同。第二次全对，靠的是这次没抄错、比对确认了，不是换了更安全的办法。参数由我写出这一步的风险还在，靠每批的比对兜住；这次就是它在出错的那一批当场抓住的。

### 这一轮留下的旧表

- **新留 2 张：**
  - `demo_retired_s1r3_expected`：第 2 次返工版的预期，20 行。`updatedAt` 是第 31 次改名的时间 10:59:32。
  - `demo_retired_s1r3_typo_expected`：抄错一格的那张，20 行。`createdAt` 10:59:42，`updatedAt` 是第 37 次改名的时间 11:05:15。
- **前两次留下的 5 张没动。** 它们的 `updatedAt` 还是当时改名的时间：
  - `demo_retired_s1r1_expected` 03:36:47；
  - `demo_retired_s1r1_inbox` 03:39:35；
  - `demo_retired_s1r1_faq` 03:40:50；
  - `demo_retired_s1r2_expected` 08:57:34；
  - `demo_retired_s1r2_inbox` 09:04:48。
- 实例里的旧表现在共 7 张，都没删、没清空，以后由用户在界面里删。后面的工作流只认原名的那七张表。

没有做的：
- 删表、删行、删列、改列名、清空表；
- 动前两次留下的旧表；
- 建、改、执行、发布、下线、归档工作流；
- 调模型（会调模型的执行 0 次）；
- 用 n8n 自带的 AI；
- 用连接器的 skill 和独立 Agent 工具。

### 只读调用（本次）

| 工具 | 查询条件 | 时间 | 次数 | 结果 |
|---|---|---|---|---|
| `get_user_preferences` | 个人项目的 ID | 10:56:44 | 1 | 没有保存的偏好 |
| `search_data_tables` | 个人项目，query = `demo_` | 10:56:44、11:09:50 | 2 | 改表前 13 张；改表后 15 张，名字和 ID 与白名单一一对上（`tables.md` 第 1 节） |
| `get_data_table_rows` | 第一次建的 `demo_expected`，limit 100，按 id 排序 | 11:03:45 | 1 | 20 行；返回太长，被本机 Claude Code 存成文件，见上面第 3 步 |
| `get_data_table_rows` | 七张表，limit 100（四张有数据的按 id 排序） | 11:09:07 到 11:09:13 | 7 | 20、20、12、30、0、0、0 行；`demo_expected` 的返回（61,103 个字符）同样被存成本机文件 |
| `get_data_table_rows` | `demo_retired_s1r3_expected` 按 id 正序 limit 1；`demo_retired_s1r3_typo_expected` 按 id 倒序 limit 1 | 11:09:50、11:09:51 | 2 | `count` 都是 20；读到的分别是旧版 E-001、抄错的 E-020（`tables.md` 第 1 节） |

`get_data_table_rows` 共 10 次。

所有调用都带白名单里的 ID 或 `demo_` 名字条件，结果里没有不属于本作品的对象。

没调：
- `get_instance_context`、`get_instance_activity`、`expand_instance_activity`、`n8n://instance/context` 资源；
- 任何工作流工具；
- Upwork 连接器；
- n8n 自带的 AI。

这次没有做网页搜索。

### 连接器之外（本次）

- **白名单 `.local/n8n_ids.json`。** 跟着改了四次（时间见上）：两次把改了名的表的名字改掉，两次记新建的表的 ID。现在共 15 张表，比改表前多 2 个 ID。11:10:14 用脚本核对过：白名单和 `search_data_tables` 返回的 15 个名字、ID 完全一致。
- **`.local/raw/`。** 存了这些读回原文，文件名都以 `s1r3_` 开头：
  - 7 张表；
  - 改表后的 `search_data_tables`；
  - 两张新旧表各一行；
  - 第一次灌表后的整表读回。

  以上都不进 git。
- **读回原文怎么取的。** 和上一次一样，用一次性脚本从本机会话记录里按工具名、表 ID 和时间取出返回的文字，原样写进文件。返回太长、被本机 Claude Code 存成文件的那两次，脚本读那个文件。
- **一次性脚本。** 坏样本、夹具生成、逐批核对、取读回的脚本都在 `<临时目录>`，不在仓库里。

## 第 4 次返工（2026-12-11，执行者第五任）

> 上面 42 次是 S1 首轮和前三次返工的记录，没改。下面接着编号。时间按 UTC，精确到秒：写操作的时间取自数据里的时间戳（改名后表的 `updatedAt`、新表的 `createdAt`、新行的 `createdAt`），其余取自本机会话记录里每次调用的时间。
> 动 n8n 之前：仓库这部分已经提交（`7fa903b`，12:27:57）。提交前 `check_data.py` 退出码 0；三个回归坏样本退出码都是 1；红线自检两种模式退出码 0（`redlines.md` 第 1 轮）。
> 只有 `data/demo_expected.csv` 变了（和 `257243c` 比 52 格，`rework_r4.md` 第 3 节），所以只换 `demo_expected` 这一张表。另外三份 CSV 没变。

### 动手前的只读确认

- `get_user_preferences`（个人项目的 ID），12:28:15：没有保存的偏好，和简报不冲突。
- `search_data_tables`（query = `demo_`），12:28:16：15 张，和第 3 次返工结束时一样，全部在白名单里。原文另存为 `.local/raw/s1r4_search_data_tables.before.json`。

### 写操作（6 次，没有连接重置）

顺序和前几次一样：确认它的 ID 在白名单里 → 改名 → 白名单里那一项的名字跟着改 → 用原名新建表 → 新表的 ID 马上记进白名单 → 加行。

白名单的改动时间：第 43 次改名后，12:28:27 改名字；第 44 次建表后，12:28:34 记新 ID。

| # | 时间 | 工具 | 对象 | 做了什么 | 目标在白名单里 |
|---|---|---|---|---|---|
| 43 | 12:28:23 | `rename_data_table` | `demo_expected` → `demo_retired_s1r4_expected` | 第 3 次返工版的预期表改名，内容不动 | 是 |
| 44 | 12:28:30 | `create_data_table` | `demo_expected` | 建表，9 列都是 string，名字和顺序与 CSV 表头、旧表相同 | 建好即记入 |
| 45 | 12:28:44 | `add_data_table_rows` | `demo_expected` | 加 5 行，E-001 到 E-005 | 是 |
| 46 | 12:29:05 | `add_data_table_rows` | `demo_expected` | 加 5 行，E-006 到 E-010 | 是 |
| 47 | 12:29:20 | `add_data_table_rows` | `demo_expected` | 加 5 行，E-011 到 E-015 | 是 |
| 48 | 12:29:35 | `add_data_table_rows` | `demo_expected` | 加 5 行，E-016 到 E-020 | 是 |

每次的返回：改名 `success: true`；建表返回新表的名字（ID 只记进白名单）；四次加行都是 `success: true`、`insertedCount: 5`。

### 每批怎么准备、怎么核对

和上一次相同：

- **发之前。** 用一次性脚本从 `data/demo_expected.csv` 按批打印出要发的 JSON（`json.dumps(rows[a:b])`），时间是 12:28:34、12:28:57、12:29:09、12:29:25。
- **发的时候。** 连接器的 `add_data_table_rows` 只收参数，不能读文件，所以参数是我照着刚打印出的内容逐字写出来的。
- **发之后。** 马上跑另一个一次性脚本（在 `<临时目录>`），从本机会话记录里取出已经**实际发出去的参数**，和 CSV 逐格比。

| 比对时间 | 已发的批 | 已比的行 | 累计格数 | 不一致 |
|---|---|---|---|---|
| 12:28:54 | 第 45 次 | E-001 到 E-005 | 45 | 0 |
| 12:29:09 | 第 45、46 次 | E-001 到 E-010 | 90 | 0 |
| 12:29:25 | 第 45–47 次 | E-001 到 E-015 | 135 | 0 |
| 12:29:39 | 第 45–48 次 | E-001 到 E-020 | 180 | 0 |

后面的整表读回比对也是 0 处不一致（`tables.md` 第 3 节）。参数由我写出这一步的风险还在，靠每批的比对和读回兜住。

### 这一轮留下的旧表

- **新留 1 张：** `demo_retired_s1r4_expected`，第 3 次返工版的预期，20 行。`createdAt` 11:05:23，`updatedAt` 是第 43 次改名的时间 12:28:23。
- **前三次留下的 7 张没动。** 它们的 `updatedAt` 还是当时改名的时间：
  - `demo_retired_s1r1_expected` 03:36:47；
  - `demo_retired_s1r1_inbox` 03:39:35；
  - `demo_retired_s1r1_faq` 03:40:50；
  - `demo_retired_s1r2_expected` 08:57:34；
  - `demo_retired_s1r2_inbox` 09:04:48；
  - `demo_retired_s1r3_expected` 10:59:32；
  - `demo_retired_s1r3_typo_expected` 11:05:15。
- 实例里的旧表现在共 8 张，`demo_` 表共 16 张。旧表都没删、没清空，以后由用户在界面里删。后面的工作流只认原名的那七张表。

没有做的：
- 删表、删行、删列、改列名、清空表；
- 动前三次留下的旧表；
- 建、改、执行、发布、下线、归档工作流；
- 调模型（会调模型的执行 0 次）；
- 用 n8n 自带的 AI；
- 用连接器的 skill 和独立 Agent 工具。

### 只读调用（本次）

| 工具 | 查询条件 | 时间 | 次数 | 结果 |
|---|---|---|---|---|
| `get_user_preferences` | 个人项目的 ID | 12:28:15 | 1 | 没有保存的偏好 |
| `search_data_tables` | 个人项目，query = `demo_` | 12:28:16、12:29:51 | 2 | 改表前 15 张；改表后 16 张，名字和 ID 与白名单一一对上（`tables.md` 第 1 节） |
| `get_data_table_rows` | 七张表，limit 100（四张有数据的按 id 排序） | 12:29:43 到 12:29:49 | 7 | 20、20、12、30、0、0、0 行 |
| `get_data_table_rows` | `demo_retired_s1r4_expected` 按 id 正序 limit 1 | 12:29:50 | 1 | `count` 20；读到的是返工前的 E-001（`tables.md` 第 1 节） |

`get_data_table_rows` 共 8 次。

所有调用都带白名单里的 ID 或 `demo_` 名字条件，结果里没有不属于本作品的对象。

没调：
- `get_instance_context`、`get_instance_activity`、`expand_instance_activity`、`n8n://instance/context` 资源；
- 任何工作流工具；
- Upwork 连接器；
- n8n 自带的 AI。

这次没有做网页搜索。

### 连接器之外（本次）

- **白名单 `.local/n8n_ids.json`。** 跟着改了两次（时间见上）：一次把改了名的表的名字改掉，一次记新建的表的 ID。现在共 16 张表，比改表前多 1 个 ID。12:32:39 用脚本核对过：白名单和 `search_data_tables` 返回的 16 个名字、ID 完全一致。
- **`.local/raw/`。** 存了这些读回原文，文件名都以 `s1r4_` 开头，都不进 git：
  - 7 张表；
  - 改表前、改表后的 `search_data_tables`；
  - 新留的旧表一行。
- **读回原文怎么取的。** 和前几次一样，用一次性脚本从本机会话记录里按工具名、表 ID 和时间取出返回的文字，原样写进文件。
- **一次性脚本。** 坏样本、夹具生成、逐批核对、取读回的脚本都在 `<临时目录>`，不在仓库里。

## 第 5 次返工（2026-12-11，执行者第五任接着做）

> 上面 48 次是 S1 首轮和前四次返工的记录，没改。下面接着编号。时间按 UTC，精确到秒。写操作的时间取自数据里的时间戳：改名后表的 `updatedAt`、新表的 `createdAt`、新行的 `createdAt`。其余时间取自本机会话记录里每次调用的时间。
> 动 n8n 之前，仓库这部分已经提交（`0e972c2`，13:43:29）。提交前的状态：`check_data.py` 退出码 0；返工说明要的 6 个坏样本退出码都是 1；红线自检两种模式退出码 0（`redlines.md` 第 1 轮）。
> 只有 `data/demo_expected.csv` 变了：和 `b9a940b` 比，20 格，都是 `rationale`（`rework_r5.md` 第 6 节）。所以只换 `demo_expected` 这一张表，另外三份 CSV 没变。

### 动手前的只读确认

- `get_user_preferences`（个人项目的 ID），13:43:49：没有保存的偏好，和返工说明不冲突。
- `search_data_tables`（query = `demo_`），13:43:50：16 张，和第 4 次返工结束时一样，全部在白名单里。原文在 13:45:51 另存为 `.local/raw/s1r5_search_data_tables.before.json`。

### 写操作（6 次，没有连接重置）

顺序和前几次一样：
1. 确认它的 ID 在白名单里；
2. 改名，白名单里那一项的名字跟着改；
3. 用原名新建表，新表的 ID 马上记进白名单；
4. 加行。

白名单的改动时间：
- 第 49 次改名后，13:45:41 改名字。和改名隔了 1 分 44 秒：中间本机对话的上下文满了，做了一次摘要，接着做的第一步就是改白名单。这段时间里没有别的 n8n 调用。
- 第 50 次建表后，13:46:05 记新 ID，在第一次加行之前。

| # | 时间 | 工具 | 对象 | 做了什么 | 目标在白名单里 |
|---|---|---|---|---|---|
| 49 | 13:43:58 | `rename_data_table` | `demo_expected` → `demo_retired_s1r5_expected` | 第 4 次返工版的预期表改名，内容不动 | 是 |
| 50 | 13:46:01 | `create_data_table` | `demo_expected` | 建表，9 列都是 string，名字和顺序与 CSV 表头、旧表相同 | 建好即记入 |
| 51 | 13:46:17 | `add_data_table_rows` | `demo_expected` | 加 5 行，E-001 到 E-005 | 是 |
| 52 | 13:46:29 | `add_data_table_rows` | `demo_expected` | 加 5 行，E-006 到 E-010 | 是 |
| 53 | 13:46:46 | `add_data_table_rows` | `demo_expected` | 加 5 行，E-011 到 E-015 | 是 |
| 54 | 13:47:01 | `add_data_table_rows` | `demo_expected` | 加 5 行，E-016 到 E-020 | 是 |

每次的返回：
- 改名：`success: true`；
- 建表：返回新表的名字（ID 只记进白名单）；
- 四次加行：都是 `success: true`、`insertedCount: 5`。

### 每批怎么准备、怎么核对

和上一次相同：

- **发之前。** 用一次性脚本从 `data/demo_expected.csv` 按批打印出要发的 JSON（`json.dumps(rows[a:b])`），时间是 13:46:05、13:46:20、13:46:33、13:46:49。
- **发的时候。** 连接器的 `add_data_table_rows` 只收参数，不能读文件，所以参数是我照着刚打印出的内容逐字写出来的。
- **发之后。** 马上跑另一个一次性脚本（在 `<临时目录>`），从本机会话记录里取出**实际发出去的参数**，和 CSV 逐格比。

| 比对时间 | 已发的批 | 已比的行 | 累计格数 | 不一致 |
|---|---|---|---|---|
| 13:46:20 | 第 51 次 | E-001 到 E-005 | 45 | 0 |
| 13:46:33 | 第 51、52 次 | E-001 到 E-010 | 90 | 0 |
| 13:46:49 | 第 51–53 次 | E-001 到 E-015 | 135 | 0 |
| 13:47:04 | 第 51–54 次 | E-001 到 E-020 | 180 | 0 |

后面的整表读回比对也是 0 处不一致（`tables.md` 第 3 节）。参数由我写出这一步的风险还在，靠每批的比对和读回兜住。

### 这一轮留下的旧表

- **新留 1 张：** `demo_retired_s1r5_expected`，第 4 次返工版的预期，20 行。`createdAt` 12:28:30，`updatedAt` 是第 49 次改名的时间 13:43:58。
- **前四次留下的 8 张没动。** 它们的 `updatedAt` 还是当时改名的时间：
  - `demo_retired_s1r1_expected` 03:36:47；
  - `demo_retired_s1r1_inbox` 03:39:35；
  - `demo_retired_s1r1_faq` 03:40:50；
  - `demo_retired_s1r2_expected` 08:57:34；
  - `demo_retired_s1r2_inbox` 09:04:48；
  - `demo_retired_s1r3_expected` 10:59:32；
  - `demo_retired_s1r3_typo_expected` 11:05:15；
  - `demo_retired_s1r4_expected` 12:28:23。
- 实例里的旧表现在共 9 张，`demo_` 表共 17 张。旧表都没删、没清空，以后由用户在界面里删。后面的工作流只认原名的那七张表。

没有做的：
- 删表、删行、删列、改列名、清空表；
- 动前四次留下的旧表；
- 建、改、执行、发布、下线、归档工作流；
- 调模型（会调模型的执行 0 次）；
- 用 n8n 自带的 AI；
- 用连接器的 skill 和独立 Agent 工具。

证据提交里又改了几个仓库文件（`rework_r5.md` 第 1 节最后一段），但 `data/` 下的 CSV 都没变，所以没有再动 n8n。

### 只读调用（本次）

| 工具 | 查询条件 | 时间 | 次数 | 结果 |
|---|---|---|---|---|
| `get_user_preferences` | 个人项目的 ID | 13:43:49 | 1 | 没有保存的偏好 |
| `search_data_tables` | 个人项目，query = `demo_` | 13:43:50、13:47:19 | 2 | 改表前 16 张；改表后 17 张，名字和 ID 与白名单一一对上（`tables.md` 第 1 节） |
| `get_data_table_rows` | 七张表，limit 100（四张有数据的按 id 排序） | 13:47:11 到 13:47:17 | 7 | 20、20、12、30、0、0、0 行 |
| `get_data_table_rows` | `demo_retired_s1r5_expected` limit 1 | 13:47:18 | 1 | `count` 20；读到的是返工前的 E-001（`tables.md` 第 1 节） |

`get_data_table_rows` 共 8 次。

所有调用都带白名单里的 ID 或 `demo_` 名字条件，结果里没有不属于本作品的对象。

没调：
- `get_instance_context`、`get_instance_activity`、`expand_instance_activity`、`n8n://instance/context` 资源；
- 任何工作流工具；
- Upwork 连接器；
- n8n 自带的 AI。

这次没有做网页搜索。

### 连接器之外（本次）

- **白名单 `.local/n8n_ids.json`。** 跟着改了两次（时间见上）：一次把改了名的表的名字改掉，一次记新建的表的 ID。现在共 17 张表，比改表前多 1 个 ID。13:47:28 用脚本核对过：白名单和 `search_data_tables` 返回的 17 个名字、ID 完全一致。
- **`.local/raw/`。** 存了这些读回原文，文件名都以 `s1r5_` 开头，都不进 git：
  - 7 张表；
  - 改表前、改表后的 `search_data_tables`；
  - 新留的旧表一行。
- **读回原文怎么取的。** 和前几次一样，用一次性脚本从本机会话记录里按工具名、表 ID 和时间取出返回的文字，原样写进文件。
- **一次性脚本。** 坏样本、对照表生成、同类自查、样本重跑、逐批核对、取读回的脚本都在 `<临时目录>`，不在仓库里。

## 第 6 次返工（2026-12-11，执行者第六任）

> 上面 54 次是 S1 首轮和前五次返工的记录，没改。下面接着编号。时间按 UTC，精确到秒。写操作的时间取自表的 `updatedAt`；其余时间取自本机会话记录里每次调用的时间。
> 动 n8n 之前，仓库这部分已经提交（`e037ed9`，15:52:23）。提交前的状态：`check_data.py` 退出码 0；返工说明要的坏样本 b1 到 b7 退出码 1，b8 退出 0（脚本不核对这张表的列）；红线自检两种模式退出码 0（`redlines.md` 第 1 轮）。
> `data/` 下四份 CSV 都没变（`git diff HEAD -- data/` 为空），所以不换任何表。返工说明只要给空表 `demo_run_log` 加一列 `tool_calls`（string）。列的位置：连接器的加列工具没有位置参数，加出来的列排在最后；我先问了监工，监工定 contract 第 4 节也把 `tool_calls` 放在最后一行，三处顺序一致（`rework_r6.md` 第 7 节）。

### 动手前的只读确认

- `get_user_preferences`（个人项目的 ID），15:52:31：没有保存的偏好，和返工说明不冲突。
- `search_data_tables`（个人项目，query = `demo_`），15:52:32：17 张，名字和 ID 与白名单一一对上，和第 5 次返工结束时一样。`demo_run_log` 14 列（顺序号 0 到 13），`updatedAt` 还是建表时间 02:42:50。原文存为 `.local/raw/s1r6_search_data_tables.before.json`。

### 写操作（1 次，没有连接重置）

| # | 时间 | 工具 | 对象 | 做了什么 | 目标在白名单里 |
|---|---|---|---|---|---|
| 55 | 15:52:39 | `add_data_table_column` | `demo_run_log` | 加一列 `tool_calls`，类型 string | 是（ID 先对过白名单） |

返回：`success: true`，`Column 'tool_calls' added with type 'string'`。原文存为 `.local/raw/s1r6_demo_run_log.add_data_table_column.json`。

加完读回（`tables.md` 第 1、2 节）：
- `demo_run_log` 15 列，`tool_calls` 是 string，顺序号 14，排在 `note` 后面；原有 14 列的名字、类型、顺序号都没变；0 行。
- `demo_run_log` 的 `updatedAt` 变成 15:52:39，就是这次加列的时间。
- 其余 16 张表的名字、ID、列和 `updatedAt` 和加列前的读回逐张相同，也和第 5 次返工结束时的读回（`s1r5_search_data_tables.json`）相同。

白名单没有改：没有新建表，ID 没变，名字没变。

没有做的：
- 改名、新建、删表、删行、删列、改列名、加行、清空表；
- 动九张 `demo_retired_` 表和 `demo_spike`；
- 建、改、执行、发布、下线、归档工作流；
- 调模型（会调模型的执行 0 次）；
- 用 n8n 自带的 AI；
- 用连接器的 skill 和独立 Agent 工具。

### 只读调用（本次）

| 工具 | 查询条件 | 时间 | 次数 | 结果 |
|---|---|---|---|---|
| `get_user_preferences` | 个人项目的 ID | 15:52:31 | 1 | 没有保存的偏好 |
| `search_data_tables` | 个人项目，query = `demo_` | 15:52:32、15:52:42 | 2 | 加列前、加列后各 17 张，名字和 ID 与白名单一一对上 |
| `get_data_table_rows` | 七张表，limit 100（四张有数据的按 id 排序） | 15:52:43 到 15:52:53 | 7 | `demo_run_log`、`demo_drafts`、`demo_test_results` 0 行；`demo_faq` 12、`demo_expected` 20、`demo_inbox` 20、`demo_orders` 30 行 |

所有调用都带白名单里的 ID 或 `demo_` 名字条件，结果里没有不属于本作品的对象。

没调：
- `get_instance_context`、`get_instance_activity`、`expand_instance_activity`、`n8n://instance/context` 资源；
- 任何工作流工具；
- Upwork 连接器；
- n8n 自带的 AI。

这次没有做网页搜索。

### 连接器之外（本次）

- **白名单 `.local/n8n_ids.json`。** 没改。15:53 用脚本核对过：加列前后两次 `search_data_tables` 返回的 17 个名字、ID 都和白名单完全一致。
- **`.local/raw/`。** 存了这些读回原文，文件名都以 `s1r6_` 开头，都不进 git：七张表、加列前后的 `search_data_tables`、加列的返回、`get_user_preferences` 的返回。`s1r5_` 的旧文件没动。
- **读回原文怎么取的。** 和前几次一样，用一次性脚本从本机会话记录里按工具名和表 ID 取出返回的文字，先按 JSON 解析一遍，再原样写进文件。表名从白名单按 ID 反查。
- **一次性脚本。** 坏样本、同类自查、取读回的脚本都在 `<临时目录>`，不在仓库里。
