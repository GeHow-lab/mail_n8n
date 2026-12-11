# 对 n8n 做过的操作

结论：本阶段对 n8n 一共 **13 次写操作**（1 次新建工作流、12 次修改）、**13 次执行**，对象都是本阶段新建的 `01 Triage & Draft`。没有碰别的工作流（包括 `99 Spike`）、数据表、凭证和文件夹设置。没有发布、下线、归档、删除，没有恢复版本，没有装社区节点，没有建凭证，没有写数据表。

用了这些调用：连接器 `create_workflow_from_code`、`update_workflow`、`execute_workflow`，加下面第 3 节的只读调用。没有调 `get_instance_context`、`get_instance_activity`、`expand_instance_activity`，也没读 `n8n://instance/context`。

时间都是 UTC，2026-12-11。写操作的时间取自工作流版本历史里每个版本的保存时间；执行的时间取自执行记录的开始时间。

## 1. 写操作和执行（按时间）

| 时间 | 编号 | 调用 | 对象 | 做了什么 |
|---|---|---|---|---|
| 17:52:51 | W1 | `create_workflow_from_code` | `01 Triage & Draft`（新建，放进 `Support Email Triage (demo)` 文件夹） | 建 7 个节点（见 `export.md`）：提示词 v1，`Sample Email` 是 E-004，模型节点设了温度 0.2、思考关闭。建好马上把 ID 记进本机白名单 `.local/n8n_ids.json` |
| 17:53:27 | #1 | `execute_workflow`（手动） | `01 Triage & Draft` | E-004，提示词 v1，调试 |
| 17:56:30 | W2 | `update_workflow` | 同上 | `Claude Model` 的选项改成只有最多输出 1024 token 和思考关闭（去掉温度，D-016）；`Sample Email` 换成 E-007 |
| 17:56:33 | #2 | `execute_workflow` | 同上 | E-007，v1，调试 |
| 17:57:14 | W3 | `update_workflow` | 同上 | `Sample Email` 换成 E-014 |
| 17:57:15 | #3 | `execute_workflow` | 同上 | E-014，v1，调试 |
| 17:59:22 | W4 | `update_workflow` | 同上 | `Sample Email` 换成 E-017 |
| 17:59:25 | #4 | `execute_workflow` | 同上 | E-017，v1，调试 |
| 18:00:12 | W5 | `update_workflow` | 同上 | `Sample Email` 换成 E-001 |
| 18:00:13 | #5 | `execute_workflow` | 同上 | E-001，v1，调试 |
| 18:01:34 | W6 | `update_workflow` | 同上 | `Triage Agent` 的系统提示词换成 v2；`Sample Email` 换成 E-007 |
| 18:01:44 | #6 | `execute_workflow` | 同上 | E-007，v2，调试。**执行失败**（输出格式不对，见 `runs.md`） |
| 18:03:04 | W7 | `update_workflow` | 同上 | `Triage Agent` 的系统提示词换成 v3（定稿）；邮件不动，还是 E-007 |
| 18:03:06 | #7 | `execute_workflow` | 同上 | E-007，v3，调试 |
| 18:03:35 | W8 | `update_workflow` | 同上 | `Sample Email` 换成 E-017 |
| 18:03:38 | #8 | `execute_workflow` | 同上 | E-017，v3，调试 |
| 18:04:15 | W9 | `update_workflow` | 同上 | `Sample Email` 换成 E-004。之后取第一份快照（`freeze_check.md`） |
| 18:05:22 | #9 | `execute_workflow` | 同上 | E-004，v3，**验收 1/5** |
| 18:05:55 | W10 | `update_workflow` | 同上 | `Sample Email` 换成 E-007 |
| 18:06:12 | #10 | `execute_workflow` | 同上 | E-007，v3，**验收 2/5** |
| 18:06:39 | W11 | `update_workflow` | 同上 | `Sample Email` 换成 E-014 |
| 18:06:49 | #11 | `execute_workflow` | 同上 | E-014，v3，**验收 3/5** |
| 18:07:19 | W12 | `update_workflow` | 同上 | `Sample Email` 换成 E-017 |
| 18:07:30 | #12 | `execute_workflow` | 同上 | E-017，v3，**验收 4/5** |
| 18:07:59 | W13 | `update_workflow` | 同上 | `Sample Email` 换成 E-001 |
| 18:08:10 | #13 | `execute_workflow` | 同上 | E-001，v3，**验收 5/5**。这次执行结束（18:08:13）之后，才取第二份快照并导出（`freeze_check.md`、`export.md`） |

几点说明：

- 每次换邮件，`Sample Email` 的六个字段都是用脚本从 `data/demo_inbox.csv` 那一行生成后写进去的，只改这个节点。每次 `update_workflow` 都给版本写了名字和说明（英文），说明里写清改了哪个节点。
- W2 到 W13 都是对已有对象的修改，每次修改前都对过白名单里有它的 ID。
- **W3 和 #3、W5 和 #5 是同一批发出去的**（修改和执行一起发，没有等修改返回再执行）。这是我的疏忽，本应一前一后。两次都核对过：版本历史里修改的保存时间早于执行开始（W3 17:57:14.856、#3 17:57:15；W5 18:00:12.061、#5 18:00:13）；执行里 agent 查的订单号是当次那封的（#3 查 ORD-10405，是 E-014 的；#5 查 ORD-10412，是 E-001 的），#5 还核对过执行记录里 `Sample Email` 的输出就是 E-001。这两次都是调试，不算验收。从 W6 起改成先改、等返回、读回，再执行。
- 第二份快照之后，又查了工作流的版本历史：13 个版本，正好对应 W1 到 W13，都不是自动保存，都是经连接器（MCP）保存的，中间没有别人改过。

## 2. 执行一共 13 次

全部是 `01 Triage & Draft` 的手动执行，每次一封，只跑了 E-001、E-004、E-007、E-014、E-017 这 5 封。8 次调试（#1 到 #8，其中 #6 失败），5 次验收（#9 到 #13）。上限 30 次，用了 13 次。每次的结果、轮数、token 数见 `runs.md`。

## 3. 只读调用（简表）

| 调用 | 次数 | 对象 | 用来做什么 |
|---|---|---|---|
| `get_user_preferences` | 1 | 本项目 | 建工作流前查偏好设置（没有设置） |
| `get_workflow_sdk_reference` | 1 | — | 读写工作流代码的说明 |
| `get_node_types` | 2 | 节点类型：AI Agent、Anthropic 模型、结构化输出、数据表工具、Set | 查节点参数怎么写；温度的帮助文字也从这里来（`temperature.md`） |
| `validate_workflow` | 1 | 待建工作流的代码 | 建之前校验代码（不建任何东西） |
| `search_folders` | 1 | 按名字查 `Support Email Triage (demo)` | 命中 1 个，就是白名单里本项目的文件夹 |
| `search_workflows` | 1 | 按名字查 `01 Triage & Draft` | 0 个命中（新建前确认没有重名） |
| `get_workflow_details` | 8 | `01 Triage & Draft` | 新建后读回 1 次；W6 后读回 1 次；W9 后取第一份快照；W10 到 W13 后各读回 1 次；#13 后取第二份快照 |
| `get_workflow_execution` | 17 | `01 Triage & Draft` 的 #1 到 #13 | 读每次执行的结果、工具调用、每轮 token；有几次分两回读（先读 agent 和工具节点，再读模型节点） |
| `get_workflow_history` | 5 | `01 Triage & Draft` | W2 前、W4 前、W9 时、#13 后各查一次有没有自动保存或别人改；写这份证据时又查一次取每次写操作的准确时间 |

两次搜索都带了名字，结果里没有出现本项目以外的东西。没有读、改、执行线索台的工作流和数据表，也没有碰 `demo_retired_` 开头的表。
