# S3 监工抽查记录

> 第五任监工，2026-12-11 20:38 到 20:44 UTC。抽查的是执行者交付的三个提交 `1bbf292`、`5b283bb`、`0f5fe2e`。数字以 `evidence/S3/` 里各文件为准，这里只写"监工自己算的和证据写的一不一样"。

结论：对得上，送第 1 轮审查。有两处出入监工认下（第 7 节第 1、2 点），其中一处让执行者改了 contract 的一句话（第 9 节）。

## 1. 交了什么

- 改动的文件都在简报允许的范围里：`prompts/system_prompt.md`、`workflows/01_triage_and_draft.json`、`scripts/check_segments.py`（新文件）、`docs/contract.md`、`evidence/S3/`。
- 简报第 8 节第 13 点列的不许改的文件，`main..HEAD` 里只有监工自己的两个提交动过其中的 `HANDOFF.md`、`evidence/carryover.md`、`evidence/S3/brief.md`。`scripts/` 下已有的文件没有改动。

## 2. 本机跑的检查（都按退出码判）

| 检查 | 退出码 |
|---|---|
| `python3 scripts/check_redlines.py .` | 0 |
| `python3 scripts/check_redlines.py . --range main..HEAD` | 0 |
| `python3 scripts/check_prompt.py` | 0 |
| `python3 scripts/check_data.py` | 0 |
| `python3 scripts/check_segments.py` | 0 |

- 导出复现：用 `.local/raw/` 里第二份快照重跑 `scripts/sanitize_export.py` 到临时目录，和 `workflows/01_triage_and_draft.json` 做 `cmp`，逐字节相同。
- 冻结：把第一份快照（A 之前取的）也脱敏到临时目录，和导出逐节点比。26 个节点里只有 `Test Settings` 不同，不同的只有 `only_email_ids` 的值（A 的名单和空）；连线、设置、别的顶层字段都相同。和 `freeze_check.md` 写的一致。

## 3. 表里的行

监工另写了一个脚本（在会话临时目录，没进仓库），按简报第 4 节的判法逐条核 `rows/run_*.json`，没有不符：

- 行数首尾相接：A、B、C、D、E1、E2、作废的 F、F2，每一次"执行前"的行数等于上一次"执行后"的行数，三张表都是。
- A（S3-1）：草稿行和日志行的 `email_id` 正好是点名的 5 封；`route` 和 `status` 配对正确；转人工的草稿标题和正文是空的；`draft_id`、`run_id` 的格式对；收件表里这 5 封是 `processed`、`run_id` 是 A 的。
- B（S3-2）：三张表行数都没变，没有这一次的行；B 之后的收件表 20 行和 A 之后的完全相同。
- C（S3-4）：E-020 草稿 `escalated` 且为空，日志 `error`、`error_message` 非空，`tool_calls` 里 `lookup_order` 那一项有 `error` 没有 `result`；E-002、E-008 日志 `ok`、`tool_calls` 里没有 `error`；E-002 的 `lookup_order` 结果只有 `demo_orders` 的 11 个合同列。
- D（S3-5）：E-003 草稿 `escalated` 且为空，日志 `error`、`error_message` 非空；E-009 日志 `ok`。
- E1、E2（S3-6）：各一行，草稿 `escalated` 且为空，日志 `error`，`error_message` 分别点名 Output check 第 3 条和第 1 条。
- F2 和作废的 F（S3-9）：两封都是草稿 `escalated` 且为空，日志 `preflight_escalated`、`model` 为空、`tool_calls` 是 `[]`、`error_message` 非空；收件表行数不变，里面没有 `E-901`、`E-902`。
- S3-8：A 到 F 写出的日志行逐行核：列和 contract 第 4 节的顺序一致；`tools_used` 等于 `tool_calls` 各项的 `tool` 用 `;` 连起来；`status` 是 `ok` 当且仅当 `error_message` 为空；走到 agent 的行 `model` 是 `claude-haiku-5-5`；A、C、D 里走到 agent 的行 `duration_ms` 大于 0。核的行数和 `log_check.md` 写的相同。

## 4. 执行记录里的数

从 `runs.md` 第 1 节那张表自己加了一遍：执行次数、调了模型的封次、输入和输出 token 的合计、按公开价算的成本，和 `cost.md` 写的逐个相同。成本是用 token 的合计乘单价算的，和 `cost.md` 的合计相同；另外把 `runs.md` 表里每行已经四舍五入的成本列直接相加，会比它少 0.000002 美元，是取整造成的。（这一句第 1 轮审查后改写过，原来的写法把两种算法说混了，见 `reviews/S3_r1.md` 第 3 条。）

调试写进草稿表、日志表的行数，按 `runs.md` 里 #13 到 #21 各处理了几封加起来，等于 `rows/run_A.json` 里 A 执行前的行数。收件表里 `processed` 的封数等于点名的 12 封加调试用掉的 5 封。

## 5. 导出的 JSON 里看的

- 模型看得到的东西：`Triage Agent` 的 `text` 和 main 上的逐字相同；系统提示词、两个工具的说明、输出格式和第 0 步那个提交里的逐字相同；最大轮数 5；只有一个模型节点，型号写死 `claude-haiku-5-5`；连到 agent 的工具只有 `lookup_order`、`search_faq`，都是数据表工具、读取行。
- 故障开关：`lookup_order` 相对第 0 步只有筛选条件的列名变成了表达式，表名是写死的；模型节点的输出 token 上限是表达式（带标记时 -1，否则 1024）。
- 引用 `demo_` 表的节点：`Read Pending Emails`（读 `demo_inbox`）、`Mark Processed`（改 `demo_inbox`）、`Write Draft`（往 `demo_drafts` 加行）、`Write Log`（往 `demo_run_log` 加行），加两个工具。没有别的。
- `Test Settings`：名单空、工具故障 `E-020`、模型故障空。`pinData` 是空的；`settings` 只有执行顺序一项，没有错误工作流；`active` 是 false。
- 出错设置：`Triage Agent` 是出错走错误出口；`Mark Processed` 是没有结果也往下走；没有节点设重试。
- 预检的条件：正文去掉首尾空白后为空，或长度大于 4000。
- 5 张便签的第一行分别是 Input（1/2）、Core、Output、Log、Input（2/2）；除 Core 以外的 4 张都提到了 Gmail、工单和替换。便签全文没有细读。
- 提示词相对 main 改了 5 句：简报点名的 4 处，加一句输出格式的调用形状。
- `docs/contract.md` 的改动落在第 7 行、第 1 节、第 4 节两处、第 8 节，都在简报第 7 节第 12 点允许的范围里。

## 6. n8n 只读核对

监工派分身去做，只用了四个只读工具，每次都带白名单里的 ID：`get_workflow_details` 1 次、`search_workflow_executions` 1 次、`get_workflow_execution` 3 次、`get_data_table_rows` 5 次。带回的结论：

| 核对项 | 对不对得上 |
|---|---|
| `01 Triage & Draft` 未发布：`active` 是 false，没有已发布版本 | 对得上 |
| 版本号和更新时间等于本机第二份快照里的（导出之后没人改过） | 对得上 |
| `Test Settings` 现在的三个值等于导出里的默认值 | 对得上 |
| 节点名的集合等于导出文件里的 | 对得上 |
| 派出执行者之后这个工作流的执行次数、每次的开始时间（到秒）、状态，和 `runs.md` 逐条比；最后一次验收之后没有新的执行 | 对得上 |
| D：错误出在 `Claude Model`，接口返回 400，请求里的输出 token 上限是 -1；出错的是 E-003，排在第 1 轮；E-009 照常跑完 | 对得上 |
| D 里 E-009 那一封 `Claude Model` 两轮的输入、输出 token，分身自己加的和 `runs.md` 的相同 | 对得上 |
| F2：执行记录里没有 `Claude Model` 的运行数据；E-902 的长度和 `runs.md` 写的相同；E-901 的正文只有空格和换行；`Mark Processed` 两轮都没有改到行 | 对得上 |
| `demo_drafts`、`demo_run_log` 的行数等于 `rows/run_F.json` 里执行后的行数 | 对得上 |
| `demo_inbox` 20 行的 `status`、`run_id` 和 `rows/run_F.json` 逐行比 | 对得上 |
| C 的 3 行日志（`status`、`error_message`、`tools_used`、`tool_calls`、`duration_ms`）和 `rows/run_C.json` 逐字比 | 对得上 |
| A 的 5 行草稿（`email_id`、`route`、`status`、标题、`run_id`）和 `rows/run_A.json` 逐项比；收件表里这 5 封的 `run_id` 是 A 的 | 对得上 |

分身顺带看到的：工作流的元数据里有连接器打的"由 MCP 建"的标记。这个标记 S0 起就有，`99 Spike` 和以前的快照里都有，`evidence/S0/export.md` 写过它是连接器建工作流时自己打的，脱敏时整个去掉；不是用了 n8n 自带的 AI。

分身比对时，n8n 那一侧的值是从工具返回里抄进临时文件再和证据比的，都是短字符串。

## 7. 监工认下的出入和中途定的事

1. **F 的 E-902 不是正好 4001 个字符。** 简报第 5 节定的是 4001，实际送进去的长度见 `runs.md` 第 3 节（第一次作废，重跑一次仍没对上）。原因是固定数据只能由执行者手抄进连接器的调用参数。监工事先定了只重跑一次、不跑第三次。plan.md 的 S3-9 只要求"超过长度上限"，实际长度满足；"正好超出 1 个字符"没测到，监工认这个出入。预检的条件在导出的 JSON 里看得到（第 5 节）。
2. **批次号里的时间可能比执行开始晚 1 秒。** 工作流里拿不到 n8n 记的执行开始时间，取的是第一个节点运行的时刻。验收里 E1 晚了 1 秒，调试 #13 也有一次。不影响任何一条验收。监工让执行者把 contract 第 4 节那一句改成和实际一致（第 9 节）。
3. **调试 #20、#21 一次跑了 2 封、3 封。** 执行者先问的，监工批准：#20 不调模型，为的是让循环跑到第 2 轮；#21 真调模型，把故障标记放在第 2、3 轮，确认标记落在当轮那一封上。
4. **第 0 步多改了一句输出格式。** 回归时 E-007 的输出解析失败，按简报第 3 节"有一封没过就改、5 封全部重跑"改的，在允许的范围里。
5. **执行者没法确认自己的推理强度。** 它只看得到一个数值。监工派它时指定的是 `claude-opus-5-5`、xhigh，Orca 回执里的模型和推理强度也是这两个值。
6. S3-6、S3-9 两种都测，是监工在简报里加的（plan.md 写的是"或"）。

## 8. 没抽查的

- `check_segments.py` 的 3 个坏样本没有自己重造，只看了 `segments.md` 里记的退出码（三个都是 1）。
- `step0.md`、`design.md`、`log_check.md`、`n8n_writes.md`、`export.md` 没有通读；`n8n_writes.md` 里写操作的次数没有和 n8n 的版本历史对。
- 第 0 步里执行者报的"有一次修改和一次执行同一批发出"，只听了它的说法（保存时间早于执行开始，执行里的邮件是对的），没有自己看那次执行。
- A、C 的执行记录没有取（取了 D 和 F2）。
- 便签全文没有细读。

## 9. 抽查之后的小修

执行者交了提交 `4096bc4`，只改了三个文件，没有动 n8n：

- `docs/contract.md` 第 4 节讲 `run_id` 的那一段：时间从"执行开始的时间"改成"触发后第一个节点（`Start Run`）运行的时刻，通常和执行开始在同一秒，有时晚 1 秒左右"。这一段别的话没变。
- `evidence/S3/design.md`：contract 改动清单加了这一条，注明是监工抽查后让改的；`evidence/S3/acceptance.md`：一句话跟着改。

监工看了这个提交的改动，然后重跑：`check_data.py`、`check_prompt.py`、`check_segments.py`、红线自检两种模式，退出码都是 0；导出文件和重跑脱敏的结果仍然逐字节相同（这个提交没有碰工作流文件）。

## 10. 第 1 次返工之后（2026-12-11 20:56 UTC）

第 1 轮审查（`reviews/S3_r1.md`）：P0 1、P1 0、P2 1、P3 1。返工说明是 `evidence/S3/brief_rework1.md`。执行者交了提交 `3fd1ae7`，没有动 n8n。

- 改动只在三个文件：`docs/contract.md`（第 1 节那一段、第 2 节预检那一条）、`evidence/S3/design.md`、`evidence/S3/segments.md`。`workflows/`、`prompts/`、`scripts/`、`evidence/S3/rows/`、`evidence/S3/pins/`、`runs.md`、`cost.md`、`reviews/` 在这个提交里没有改动。
- P0 改成的说法，监工对着导出核了一遍：`Triage Result` 只连到 `Write Draft`，`Write Draft` 连到 `Write Log`，`Write Log` 连到 `Mark Processed`；`Write Draft` 的参数里用当前项、也读 `Start Run`；`Write Log` 和 `Mark Processed` 的参数里通过关联项读 `Triage Result`、也读 `Start Run`。和 contract 第 1 节、`design.md` 现在写的一致。
- 便签原文的摘录没有改；`segments.md` 在摘录前加了一段，点名 4 句没写全前提的话。便签本身在 n8n 里，这一轮不改，留给 S4 第 0 步（监工定的）。
- P2：contract 第 2 节写明了长度按 JavaScript 字符串的 `length` 数，代码没改。
- P3：监工自己改了本文件第 4 节讲成本的那一句。
- 重跑：`check_data.py`、`check_prompt.py`、`check_segments.py`、红线自检两种模式，退出码都是 0；导出文件和重跑脱敏的结果仍然逐字节相同。
- 监工第一次重跑红线自检时，把命令和参数放进一个变量里循环，本机的 shell 不拆分变量里的空格，两种模式都得到退出码 2（脚本根本没跑起来）。照原样单独再跑，都是 0。记在这里，免得以后看到 2 以为是红线。

## 11. 审查结果和合并前补查（2026-12-11 21:02 UTC）

- 第 1 轮（`reviews/S3_r1.md`）：不通过，P0 1、P1 0、P2 1、P3 1。第 2 轮只复核（`reviews/S3_r2.md`）：通过，P0 已关，没有新的 P0。两份报告自报的都是 gpt-6.2-sol / xhigh，和派出时指定的一致。
- 第 2 轮顺带指出 `design.md` 里一句话和同一文件的改动清单不一致（P3）。执行者改了那一行（提交 `edb42a1`），监工看了改动。
- 最后一个执行者提交之后重跑：`check_data.py`、`check_prompt.py`、`check_segments.py`、红线自检两种模式，退出码都是 0；导出文件和重跑脱敏的结果逐字节相同。
- 合并前手工补查（`evidence/S0/supervisor_check.md` 最后一节的三种已知局限，用本机的 `.local/sup_s1/premerge_check.py main..HEAD`）：范围里每个提交都只有末尾一行署名；文件名没有换行或控制字符，`workflows/` 下只有两个工作流文件；放宽匹配后非示例域名的命中只有两处版本号写法（`scripts/check_redlines.py` 里的，和 `evidence/S2/supervisor_check.md` 引它的那一处），不是邮箱。
- 这一节写完之后还有一个收尾提交（本文件、交接、经过等），合并前对它再跑一次同样的补查。

