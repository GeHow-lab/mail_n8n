# 对 n8n 做过的操作

结论：本阶段对 n8n 一共 **29 次写操作**（全部是 `update_workflow`，对象都是 `01 Triage & Draft`）、**29 次执行**（21 次 `execute_workflow` 的 manual 模式，8 次 `test_workflow` 带固定数据），只执行过 `01 Triage & Draft`。没有碰别的工作流（包括 `99 Spike`）、凭证和文件夹设置；没有建工作流、建表、加列、改表名；没有发布、下线、归档、删除，没有恢复版本，没有装社区节点，没有建凭证。数据表只经由执行 `01 Triage & Draft` 写：`demo_drafts`、`demo_run_log` 加行，`demo_inbox` 只改 `status` 和 `run_id`。

每次写操作和执行之前都对过白名单（`.local/n8n_ids.json`）里有 `01 Triage & Draft` 的 ID。没有调 `get_instance_context`、`get_instance_activity`、`expand_instance_activity`，没读 `n8n://instance/context`；没用 n8n 自带的 AI，没用连接器的独立 Agent 和 skill 两组工具；没调 Upwork 连接器。`get_user_preferences` 调了一次，返回没有偏好设置。

时间都是 UTC，2026-12-11。写操作的时间取自工作流版本历史里每个版本的保存时间（29 个版本都是经连接器保存的，没有自动保存）；执行的时间取自执行记录的开始时间。

## 1. 写操作和执行（按时间）

| 时间 | 编号 | 调用 | 做了什么 |
|---|---|---|---|
| 19:57:12 | W1 | `update_workflow` | `Triage Agent` 的系统提示词换成 v4；`Sample Email` 换成 E-004 |
| 19:57:23 | #1 | `execute_workflow`（manual） | 第 0 步 v4：E-004 |
| 19:58:01 | W2 | `update_workflow` | `Sample Email` 换成 E-007 |
| 19:58:07 | #2 | `execute_workflow`（manual） | 第 0 步 v4：E-007 |
| 19:59:22 | W3 | `update_workflow` | `Triage Agent` 的系统提示词换成 v5；`Sample Email` 换成 E-004 |
| 19:59:28 | #3 | `execute_workflow`（manual） | 第 0 步 v5：E-004 |
| 19:59:47 | W4 | `update_workflow` | `Sample Email` 换成 E-007 |
| 19:59:48 | #4 | `execute_workflow`（manual） | 第 0 步 v5：E-007 |
| 20:00:05 | W5 | `update_workflow` | `Sample Email` 换成 E-014 |
| 20:00:08 | #5 | `execute_workflow`（manual） | 第 0 步 v5：E-014 |
| 20:00:26 | W6 | `update_workflow` | `Sample Email` 换成 E-017 |
| 20:00:28 | #6 | `execute_workflow`（manual） | 第 0 步 v5：E-017 |
| 20:00:46 | W7 | `update_workflow` | `Sample Email` 换成 E-001 |
| 20:00:49 | #7 | `execute_workflow`（manual） | 第 0 步 v5：E-001 |
| 20:01:34 | W8 | `update_workflow` | `Triage Agent` 的系统提示词换成 v6；`Sample Email` 换成 E-004 |
| 20:01:36 | #8 | `execute_workflow`（manual） | 第 0 步 v6：E-004 |
| 20:01:53 | W9 | `update_workflow` | `Sample Email` 换成 E-007 |
| 20:01:56 | #9 | `execute_workflow`（manual） | 第 0 步 v6：E-007 |
| 20:02:10 | W10 | `update_workflow` | `Sample Email` 换成 E-014 |
| 20:02:13 | #10 | `execute_workflow`（manual） | 第 0 步 v6：E-014 |
| 20:02:27 | W11 | `update_workflow` | `Sample Email` 换成 E-017 |
| 20:02:30 | #11 | `execute_workflow`（manual） | 第 0 步 v6：E-017 |
| 20:02:45 | W12 | `update_workflow` | `Sample Email` 换成 E-001（第 0 步导出用这一版） |
| 20:02:48 | #12 | `execute_workflow`（manual） | 第 0 步 v6：E-001 |
| 20:12:20 | W13 | `update_workflow` | 搭整条流程（49 个操作）：删掉 `Sample Email`；加 Input 段 `Start Run`（当时是 Code 节点）、`Test Settings`、`Read Pending Emails`、`Select Emails`、`Next Email`、`Mark Processed`，Core 段 `Pre-check`、`Pre-check OK?`、`Agent Result`、`Agent Error Result`、`Pre-check Result`、`Triage Result`，Output 段 `Write Draft`，Log 段 `Write Log`，5 张便签；挪动原有节点的位置；`Triage Agent` 开错误出口；`lookup_order` 的筛选列和 `Claude Model` 的最大输出 token 改成故障开关表达式（不带标记时取值不变，故障值当时是 0）；改工作流说明；加连线。`Test Settings` 的名单先写 none，防止误跑 |
| 20:12:47 | W14 | `update_workflow` | 加 `All Done`（No-op）接 `Next Email` 的 done 出口；`Test Settings` 名单改成 E-019 |
| 20:12:50 | #13 | `execute_workflow`（manual） | 调试：正常路径（真实读表）：E-019（备用） |
| 20:13:32 | W15 | `update_workflow` | `Start Run` 从 Code 节点换成 Set 节点（删了再加，重连两条线）；`Test Settings` 名单 E-001、工具故障名单 E-001 |
| 20:13:35 | #14 | `execute_workflow`（manual） | 调试：工具故障（真实读表）：E-001（备用） |
| 20:14:38 | W16 | `update_workflow` | `Agent Result` 的代码改成能认出工具出错的形状；`Test Settings` 名单 E-015、工具故障名单改回 E-020、模型故障名单 E-015 |
| 20:14:41 | #15 | `execute_workflow`（manual） | 调试：模型故障做法一（max_tokens 0）：E-015（备用） |
| 20:15:38 | W17 | `update_workflow` | `Claude Model` 故障值从 0 改成 -1；`Test Settings` 名单 E-018、模型故障名单 E-018 |
| 20:15:41 | #16 | `execute_workflow`（manual） | 调试：模型故障做法二（max_tokens -1）：E-018（备用） |
| 20:16:14 | W18 | `update_workflow` | `Test Settings` 名单 E-902、模型故障名单清空 |
| 20:16:27 | #17 | `test_workflow`（带固定数据） | 调试：预检（固定数据）：E-902（构造） |
| 20:16:48 | W19 | `update_workflow` | `Test Settings` 名单 E-019 |
| 20:16:53 | #18 | `test_workflow`（带固定数据） | 调试：输出校验（固定数据）：E-019（备用，已处理） |
| 20:17:44 | W20 | `update_workflow` | `Test Settings` 名单 E-004、工具故障名单 E-004 |
| 20:17:47 | #19 | `execute_workflow`（manual） | 调试：工具故障复测（真实读表）：E-004（备用） |
| 20:18:42 | W21 | `update_workflow` | `Test Settings` 名单 E-901,E-019、工具故障名单改回 E-020 |
| 20:18:46 | #20 | `test_workflow`（带固定数据） | 调试：循环跑两轮（监工批准，固定数据）：E-019（备用）、E-901（构造） |
| 20:19:06 | W22 | `update_workflow` | `Test Settings` 名单 E-001,E-004,E-018、工具故障名单 E-004、模型故障名单 E-018 |
| 20:19:11 | #21 | `test_workflow`（带固定数据） | 调试：故障放在第 2、3 轮（监工批准，固定数据，真调模型）：E-001、E-004、E-018（备用，已处理） |
| 20:20:11 | W23 | `update_workflow` | 定稿。`Test Settings`：名单 E-005,E-006,E-011,E-013,E-016、工具故障 E-020、模型故障空。之后取第一份快照 |
| 20:20:49 | #22 | `execute_workflow`（manual） | 验收 A（S3-1）：E-005、E-006、E-011、E-013、E-016 |
| 20:21:27 | #23 | `execute_workflow`（manual） | 验收 B（S3-2）：（没有待处理的名单内邮件） |
| 20:21:54 | W24 | `update_workflow` | `Test Settings` 名单 E-002,E-008,E-020 |
| 20:21:59 | #24 | `execute_workflow`（manual） | 验收 C（S3-4）：E-002、E-008、E-020 |
| 20:23:05 | W25 | `update_workflow` | `Test Settings` 名单 E-003,E-009、模型故障名单 E-003 |
| 20:23:07 | #25 | `execute_workflow`（manual） | 验收 D（S3-5）：E-003、E-009 |
| 20:23:39 | W26 | `update_workflow` | `Test Settings` 名单 E-010、模型故障名单清空 |
| 20:23:42 | #26 | `test_workflow`（带固定数据） | 验收 E1（S3-6）：E-010 |
| 20:24:06 | W27 | `update_workflow` | `Test Settings` 名单 E-012 |
| 20:24:09 | #27 | `test_workflow`（带固定数据） | 验收 E2（S3-6）：E-012 |
| 20:24:38 | W28 | `update_workflow` | `Test Settings` 名单 E-901,E-902 |
| 20:24:49 | #28 | `test_workflow`（带固定数据） | 验收 F（S3-9）——作废：E-901、E-902（构造） |
| 20:26:27 | #29 | `test_workflow`（带固定数据） | 验收 F2（S3-9，以此为准）：E-901、E-902（构造） |
| 20:27:19 | W29 | `update_workflow` | `Test Settings` 改回导出默认值（名单空、工具故障 E-020、模型故障空）。之后取第二份快照、导出 |

几点说明：

- 每次 `update_workflow` 都给版本写了英文的名字和说明，说明里写清改了哪个节点。
- **W4 和 #4 是同一批发出去的**（修改和执行一起发，没有等修改返回再执行）。核对过：W4 的保存时间 19:59:47.567 早于 #4 的开始时间 19:59:48.658，#4 执行记录里 `Sample Email` 的输出就是 E-007。之后都改成先改、等返回，再执行。
- 第 0 步的每次换邮件，`Sample Email` 的六个字段都是用脚本从 `data/demo_inbox.csv` 那一行生成的（`step0.md`）。
- #20、#21 两次调试一次跑了 2 封、3 封，是监工批准的（简报"调试一次只跑一封"之外，监工说明这两次不碰收件表的待处理邮件，第二次算进 60 封次）。
- #28（F）作废、#29（F2）重跑是监工定的（`runs.md` 第 3 节）。
- 调试时被标成 `processed` 的收件表行：E-019（#13）、E-001（#14）、E-015（#15）、E-018（#16）、E-004（#19），都是备用邮件，`run_id` 是那次调试的批次；之后用固定数据的调试改 0 行。

## 2. 只读调用（简表）

| 调用 | 次数 | 对象 | 用来做什么 |
|---|---|---|---|
| `get_user_preferences` | 1 | 本项目 | 动手前查偏好（没有设置） |
| `get_workflow_details` | 6 | `01 Triage & Draft` | 开工时取一次（和 S2 导出逐字节相同，没被人改过）；第 0 步改完读回一次；第 0 步导出前一次；搭完读回一次；第一份快照；第二份快照 |
| `get_workflow_execution` | 61 | `01 Triage & Draft` 的执行 | 看执行状态、节点输出、token 数 |
| `get_workflow_history` | 1 | `01 Triage & Draft` | 写操作的时间、确认没有自动保存 |
| `search_data_tables` | 1 | 按名字查 `demo_` | 核对三张表的列；命中 17 张表，全是 `demo_` 开头、都在白名单里，没有别的东西 |
| `get_data_table_rows` | 42 | `demo_inbox`、`demo_drafts`、`demo_run_log` | 动手前核对；每次验收前后读表 |
| `get_node_types` | 2 | 数据表、If、Loop Over Items、便签节点 | 查参数怎么写 |
| `prepare_workflow_pin_data` | 1 | `01 Triage & Draft` | 看 `test_workflow` 会要求哪些节点带固定数据 |

读回的表内容原样存在本机 `.local/raw/`（不进 git），证据里的行由脚本生成，不带系统列。
