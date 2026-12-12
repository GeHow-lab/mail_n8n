# S5 阶段简报：人工批准

> 监工写给执行者。交付物和验收照抄 plan.md 第 2 节 S5，护栏照抄第 4 节。本文件和 plan.md 冲突时以 plan.md 为准，并把冲突报给监工。
> 第七任监工 2026-12-12 写。时间盒 2 小时，超过 3 小时监工要报给用户（报了不停工，DECISIONS D-015）。派出时间记在 HANDOFF.md。

## 0. 这一阶段保证什么、不保证什么

审查按这一节判。写在"不保证"里的，不算 S5 的验收缺口。

保证：

1. **导出就是 n8n 里的最终版本。** `workflows/03_draft_review.json` 和 `workflows/02_test_scorer.json` 都能用本机 `.local/raw/` 里的原始内容重跑脱敏脚本逐字节复现。验收序列（第 5 节）之前和之后各取一次 `03 Draft Review`，脱敏后逐字节相同，也和导出相同。
2. **验收序列的 8 次提交，结果和第 5 节的表一致。** 这 8 次是经连接器提交表单数据的执行（`execute_workflow`，`executionMode` 是 `manual`，带 `inputs.formData`），连着跑在最终版本上，中间不改工作流。V7、V8 连接器不让提交时，照第 5 节表下面的说明办。
3. **接受的提交只改一行草稿、只加一行日志。** 草稿行只改 `status`、`reviewed_at`、`review_note` 三列；日志行照 contract 第 4 节 "Review row" 那一列逐列填。别的行、别的表不动。用验收序列前后三份读表快照的脚本比对来证明。
4. **拒绝的提交不写任何表。** 编号不存在、草稿不是 `pending_approval`（已批准、已退回、已转人工）、编号是空的、决定不是表单里的两个选项：都只给提示。证明办法同上，加上每次执行里写表的节点没有运行。
5. **提示文字在执行记录里看得到。** 每条路径显示的标题和正文先由一个节点算成数据，结束页只显示这两个字段；证据里的提示文字照抄自执行记录。
6. **`03 Draft Review` 只碰两张表，没有模型节点，没有发送节点，未发布（S5-4）。** `scripts/check_review.py` 的规格是仓库里这份导出加第 4 节 S5-4 下面列的 3 个坏样本：在这份导出上结论要对，3 个坏样本都要报错。别的输入不保证，脚本越短越好。
7. **`01 Triage & Draft` 这一阶段没有动。** 只读取一次，脱敏后和仓库里的导出逐字节相同。
8. **本阶段不调模型，花费 0。** 不执行 `01 Triage & Draft`，`03 Draft Review` 里没有模型节点。

不保证：

- **浏览器里表单页和结束页的样子**，以及表单在浏览器里自己做的校验（必填、下拉选项）。执行者不开浏览器。交付之后监工请用户在界面里试一次，结果记在 `evidence/S5/supervisor_check.md`；用户打开过 `03 Draft Review` 之后的重新导出放进 S6 第 0 步（DECISIONS D-022）。
- 两个人同时提交同一条草稿时的表现；改草稿和写日志两步之间出错时两张表是否一致。
- 编号的归一化：编号前后带空白、大小写不同，按查不到处理。方向是宁可拒绝。
- 备注的内容和长度不做检查，原样写进表里。
- 表单在已发布状态下的表现（本作品不发布）。
- 草稿表里不是 `01 Triage & Draft` 写出来的行（缺列、同一个编号有两行）。同一个编号查到不止一行时拒绝，别的不保证。

## 1. 你的角色

- 你是"执行"：本阶段唯一能改 n8n 的角色。监工不改 n8n，审查者（Codex）只看仓库，看不到 n8n，所以每条验收都要在仓库里留下能核对的东西。
- 模型 Opus 5.5（`claude-opus-5-5`），推理强度 high（plan.md 3.5 里 S5 的默认档：步骤零散但每步简单，要紧的几处已在第 5、6 节定死）。报告里自报你实际的模型和推理强度，取自启动你的命令行参数或派活信息。
- 开工先读：`AGENTS.md`、`plan.md`（第 1 节、第 2 节的 S5、第 3.4 节、第 4 节）、`HANDOFF.md`、`DECISIONS.md` 的 D-007、D-009、D-018 第 1 点和第 4 点、D-022、`docs/contract.md`（第 7 行、第 4 节、6.5、6.6、第 9 节）、`evidence/carryover.md` 的 Q8、Q20、Q22 的 S5 一段、Q27 的 S5 两段、`evidence/S1/spike_reexport.md`、`evidence/S4/step0.md`（上一次第 0 步怎么做的）、`evidence/S4/export.md`（新建、取回、脱敏、导出走哪几步）、`workflows/02_test_scorer.json`、`workflows/01_triage_and_draft.json` 里的 `Start Run`、`Mark Processed`、`Write Log` 三个节点（批次号怎么生成、数据表节点改行和加行怎么写）。别的用到再查，不要通读以前阶段的证据和审查报告。
- 工作目录就是当前仓库，分支 `s5` 已建好并已切到。只在这个分支上提交。不合并，不切分支，不推送，不用 `git stash`，不改历史提交，不动 git 设置。提交用 `git add <具体文件>`，不用 `git add -A`。
- 本机白名单在 `.local/n8n_ids.json`（不进 git），里面有作品文件夹、三个工作流、各张 `demo_` 表的 ID。

## 2. 交付物

n8n 里：
- `03 Draft Review`（新建）：表单填草稿编号、选批准或退回、写备注 → 更新草稿的状态和备注，日志记一行。不发送。不发布。
- `02 Test Scorer`：便签改一句（第 3 节）。不发布，不执行。

仓库里：
- `workflows/03_draft_review.json`（新）、`workflows/02_test_scorer.json`（更新导出）、`workflows/99_spike.json`（重新导出，预计不变）
- `scripts/check_review.py`（新，只用 Python 标准库，本机是 Python 3.9）
- `docs/contract.md`（只改第 7 节第 6 点允许的几处）
- `evidence/S5/`（见第 10 节）

## 3. 第 0 步：改便签，重新导出

1. 改 `02 Test Scorer` 的便签 `Note Scoring`。现在的一句是 "Scoring the same run again adds new rows with a new `scored_at`; nothing is overwritten."。`scored_at` 精确到秒，同一批次的两次评分在同一秒开始就分不开。在这一句后面补一句英文，意思照 contract 6.7：`scored_at` 精确到秒，同一批次的两次评分之间至少隔 1 秒。只改这一个便签的文字，别的节点一个字不动。不执行 `02 Test Scorer`。
2. 取回、导出、脱敏。`python3 scripts/check_scorer.py ; echo "exit=$?"` 要退出 0。用 `evidence/S4/diff_exports.py` 比改之前和改之后的导出，差异只在这一个便签的文字里。
3. 重新导出 `99 Spike`（用户 2026-12-12 在界面里试跑过，n8n 里它的版本号变了）。照 `evidence/S1/spike_reexport.md`：只读取一次、脱敏、和仓库里的 `workflows/99_spike.json` 比。预计逐字节不变（这是推断，没跑过）。有差异就逐条列出来；差异不属于"去掉取默认值的参数、节点坐标吸附到网格、`binaryMode` 设置"这三类，停下来报监工。不执行、不修改 `99 Spike`。
4. 只读取一次 `01 Triage & Draft`，脱敏到临时目录，和 `workflows/01_triage_and_draft.json` 用 `cmp` 比。相同：记一句。不同：停下来报监工。
5. 第 0 步单独提交一次（导出、`evidence/S5/step0.md`）。
6. 给通过的版本起名：连接器没有这个工具（HANDOFF 的 Q4，等用户定），不做。

## 4. 验收（编号和 plan.md 一致）

每条下面是监工定的判法。验收序列和快照的编号见第 5 节。

- **S5-1** 批准一条、退回一条：草稿状态分别变成已批准、已退回，日志各多一行（时间、决定、备注）。
  - 看 V1、V2 和快照 T0、T1。脚本比对 T0 和 T1：
    - `demo_drafts`：行数不变；只有 V1、V2 的两行变了，变的列正好是 `status`、`reviewed_at`、`review_note`。`status` 分别是 `approved`、`rejected`；`reviewed_at` 是 `YYYY-MM-DDTHH:MM:SSZ` 格式的 UTC 时间；`review_note` 等于提交的备注。
    - `demo_run_log`：正好多 2 行，原有的行一格不变。新行逐列照 contract 第 4 节 "Review row"：`event` 是 `review`；`email_id`、`draft_id` 是被批的那一条的；`decision` 是 `approved` 或 `rejected`；`note` 等于提交的备注；`logged_at` 和那一条草稿的 `reviewed_at` 相同；`run_id` 是 `R-YYYYMMDDTHHMMSSZ-xxxxxxxx` 格式；`status` 是 `ok`；`duration_ms` 是数字 0；`route`、`tools_used`、`reason`、`model`、`error_message`、`tool_calls` 是空的。
- **S5-2** 填了不存在的编号：有明确提示，不写任何表。
  - 看 V3。执行记录里：走到显示提示的节点，提示文字说了"没有这个编号的草稿"和"没有改动任何东西"；改草稿、写日志的两个节点没有运行。
  - "不写任何表"用 T1 和 T2 的比对证明（V3 到 V8 都是该拒绝的，两张表 T1 到 T2 一格不变）。
- **S5-3** 只有待批准的能批：已批准或已退回的再提交会被拒绝并提示。
  - 看 V4（已批准的）、V5（已退回的）、V6（已转人工的，contract 第 4 节和 6.5 写了它也不能批）。执行记录里：提示文字说了这条草稿现在的状态、只有 `pending_approval` 的能批、没有改动任何东西；改草稿、写日志的两个节点没有运行。表的证明同 S5-2。
- **S5-4** 仍然没有发送节点，未发布。
  - `python3 scripts/check_redlines.py .` 退出 0（红线第 4 条由它机器检查，`workflows/` 下四份导出都在内）。
  - `scripts/check_review.py` 在 `workflows/03_draft_review.json` 上报告并要求：只有一个触发节点，类型是表单触发；没有 `@n8n/n8n-nodes-langchain.` 开头的节点类型；每个数据表节点的表引用都是写死的表名，只有 `demo_drafts`（操作只有取行和改行）和 `demo_run_log`（操作只有加行）；改 `demo_drafts` 的节点，筛选条件里同时有 `draft_id` 和 `status`，`status` 的值是写死的 `pending_approval`，写的列只有 `status`、`reviewed_at`、`review_note`；`pinData` 是空的；`active` 是 `false`。
  - 3 个坏样本（从导出改一处生成，放系统临时目录，不进仓库，证据里写怎么生成的和各自的输出、退出码）：把改行节点的表名改成 `demo_inbox`；去掉改行节点筛选里的 `status` 条件；加一个 `@n8n/n8n-nodes-langchain.lmChatAnthropic` 节点。
  - 最后一次取回的原始内容里，`01 Triage & Draft`、`02 Test Scorer`、`03 Draft Review`、`99 Spike` 的 `active` 都是 `false`。

## 5. 用哪一批草稿，验收序列（监工在任何一次执行之前定的，不换）

**用表里现成的那一批，不重置，不重跑。** `demo_drafts` 现在是 S4 第 3 轮的 20 行，批次号 `R-20261211T222748Z-ea66d5b1`，和 `evidence/S4/rounds/round3_rows.json` 里的 `demo_drafts_rows` 相同（监工 2026-12-12 核过文件；表里的现状你开工时只读核一次，对不上停下来报监工）。草稿编号是批次号加连字符加邮件编号，例如 `R-20261211T222748Z-ea66d5b1-E-001`。13 条是 `pending_approval`（E-001 到 E-012、E-017），7 条是 `escalated`（E-013 到 E-016、E-018 到 E-020）。

接受的提交会把草稿改掉，连接器没有改行的工具，改了就回不去。所以 20 条分成三份：

| 用途 | 邮件编号 | 说明 |
|---|---|---|
| 验收用 | E-001、E-002、E-003、E-013 | 只在验收序列里用，之前不许碰 |
| 调试用 | E-009、E-010、E-011、E-012（待批准），E-019、E-020（已转人工） | 开发时随便用。不存在的编号随便编 |
| 不许碰 | E-004 到 E-008、E-014 到 E-018 | 留给用户在界面里试、留给验收序列万一要重跑 |

调试用的 4 条待批准草稿用完了还没调通，停下来问监工。

**验收序列**：工作流定稿、导出、`check_review.py` 退出 0 之后，按下表的顺序连着提交 8 次，中间不改工作流，上一次结束了再发下一次。备注照抄。

| 编号 | 草稿编号 | 决定 | 备注 | 应有的结果 |
|---|---|---|---|---|
| V1 | 批次号加 `-E-001` | Approve | `S5 acceptance V1: approve` | 接受。这一行 `status` 变 `approved`，日志多一行 |
| V2 | 批次号加 `-E-002` | Reject | `S5 acceptance V2: reject` | 接受。这一行 `status` 变 `rejected`，日志多一行 |
| V3 | 批次号加 `-E-999`（不存在） | Approve | `S5 acceptance V3: unknown id` | 拒绝：没有这个编号 |
| V4 | 批次号加 `-E-001`（V1 已批准） | Reject | `S5 acceptance V4: already approved` | 拒绝：已经是 `approved` |
| V5 | 批次号加 `-E-002`（V2 已退回） | Approve | `S5 acceptance V5: already rejected` | 拒绝：已经是 `rejected` |
| V6 | 批次号加 `-E-013`（已转人工） | Approve | `S5 acceptance V6: escalated` | 拒绝：是 `escalated` |
| V7 | 空字符串 | Approve | `S5 acceptance V7: empty id` | 拒绝，不写表 |
| V8 | 批次号加 `-E-003`（待批准） | `Delete`（表单里没有的值） | `S5 acceptance V8: unknown decision` | 拒绝，不写表；E-003 仍是 `pending_approval` |

读表快照三份，每份读 `demo_drafts` 和 `demo_run_log` 的全部行：**T0** 在 V1 之前，**T1** 在 V2 之后，**T2** 在 V8 之后。

- V7、V8 是浏览器里的表单本来不让提交的输入，经连接器才送得进去。它们不是 plan.md 的验收条目，是为了证明第 0 节保证的第 4 点。连接器不让提交（比如它自己校验了必填项或选项），照实写进证据，不算缺口，不要为了送进去改表单。
- 某一次的结果和表里写的不一样：停下来报监工，不要改了工作流接着跑。要重跑验收序列得监工同意，换用"不许碰"里的草稿。
- 验收序列跑完不要再执行 `03 Draft Review`（监工要抽查表里的行）。

## 6. 已经定了的（不要改，改要问监工）

1. 工作流名 `03 Draft Review`，导出文件名 `workflows/03_draft_review.json`。建在作品文件夹 `Support Email Triage (demo)` 里。只有一个触发节点：表单触发（`n8n-nodes-base.formTrigger`）。不发布。
2. **表单三个字段**，标签用英文，顺序如下：`Draft ID`（单行文字，必填）、`Decision`（下拉，两个选项 `Approve`、`Reject`，必填）、`Note`（多行文字，选填）。`Approve` 对应状态 `approved`，`Reject` 对应 `rejected`。表单不设登录验证（那要建凭证）。表单的路径用可读的写法（例如 `draft-review`），不用自动生成的 UUID，脱敏脚本会拒绝。
3. **先探路，再加数据表节点。** 先把 `03 Draft Review` 建成只有三样的骨架：表单触发 → 一个算出提示文字的节点 → 结束页，不放任何数据表节点。经连接器提交一次，弄清四件事并写进 `design.md`：`formData` 的键怎么对应字段；必填和下拉选项在连接器提交时有没有校验；执行以什么状态结束；执行记录里看不看得到提示文字。**执行 2 分钟内没有以 `success` 结束（比如停在 `waiting`），停下来问监工**，不要接着提交。（监工的推测，没核实：结束页节点可能要等浏览器来取页面，执行才算结束。）
4. **提交方式固定**：`execute_workflow`，`executionMode` 是 `manual`，带 `inputs.formData` 和 `triggerNodeName`。探路发现这条路走不通，停下来问监工，不要自己换成别的办法。
5. **查草稿必须正好一行才往下走。** 按 `draft_id` 等于提交的编号去 `demo_drafts` 取行：0 行是"没有这个编号"；多于 1 行也拒绝。提交的编号是空的，不许退化成"不带条件取全部行"：先判空，空的直接走拒绝。
6. **改草稿那一步的筛选条件同时带 `draft_id` 和 `status` 等于 `pending_approval`**，`draft_id` 取查到的那一行里的值，不取表单里的原文。只写三列：`status`、`reviewed_at`、`review_note`。写法参考 `01 Triage & Draft` 的 `Mark Processed`。
7. **日志行只在草稿行确实改了之后写**，一次接受的提交写一行，逐列照 contract 第 4 节 "Review row"。`run_id` 的生成办法和 `01 Triage & Draft` 的 `Start Run` 相同（同一个表达式）。`reviewed_at` 和这一行的 `logged_at` 用同一个值，一次执行里只算一次，格式 `YYYY-MM-DDTHH:MM:SSZ`（UTC）。
8. **决定只认两个值。** 不是 `Approve` 也不是 `Reject` 的，走拒绝，不写表。
9. **提示文字**（英文）：每条路径的标题和正文先由一个节点算成两个字段，结束页只显示这两个字段，不直接在结束页里拼。要说清的内容：
   - 接受：哪一条草稿（用表里查到的 `draft_id`）、现在是 `approved` 还是 `rejected`、没有发送任何东西。
   - 没有这个编号：没有这个编号的草稿；没有改动任何东西。
   - 不是待批准：这条草稿现在的状态（`approved`、`rejected` 或 `escalated`）；只有 `pending_approval` 的能批；没有改动任何东西。
   - 编号是空的、决定不认识、同一个编号查到不止一行：说明原因；没有改动任何东西。
   - **拒绝的几种提示都不把表单里填的原文显示回页面上。**页面上出现的草稿编号和状态，都取自表里查到的那一行。
   - 结束页只显示文字，不跳转到别的网址。
10. 表引用一律写死表名（`mode` 是 `name`，值不是表达式）。脱敏脚本遇到表达式会拒绝，`check_review.py` 也靠这个。
11. 工作流里的文字（节点名、便签、表单标题和说明、提示）用英文。便签写清：这个表单做什么；只有 `pending_approval` 的草稿能批；读哪张表、写哪两张表的哪几列；不调模型、不发送任何东西；未发布时怎么用（在编辑器里点一次执行，开一次表单）。证据和提交说明用中文。
12. 能不用 Code 节点就不用（Set、If、Switch 够用的地方不写代码）。非用不可时，代码和注释里避开红线自检按关键字拦的词：`fetch`、`helpers`、`require(`、`import`、`constructor`、`process.`、`requests`、`socket`、`eval(` 等，完整的见 `scripts/check_redlines.py` 的 `OUTBOUND_CODE_RE`。
13. 不用 Wait 节点，不用节点分组（脱敏脚本不认），不设错误工作流。节点类型只用 `scripts/check_redlines.py` 的 `ALLOWED_NODE_TYPES` 里已有的；需要名单之外的类型，停下来问监工。
14. `01 Triage & Draft` 不改、不执行。`02 Test Scorer` 只改第 3 节那一个便签，不执行（不评分、不重置）。架构不变（plan.md 第 1 节、D-007）。

## 7. 留给你设计的

每项定了以后在 `evidence/S5/design.md` 里写一两句：怎么做的、为什么。

1. 节点怎么排、叫什么名字；"正好一行"用什么节点判；几条拒绝的路径是各接一个结束页，还是汇到一个。
2. 表单的标题和说明文字；`formData` 的键。
3. 改行之后怎么确认"确实改了一行"再写日志（数据表节点改行后返回什么，探路时看清楚；看不清就照实写进 `design.md`，并列进已知局限）。
4. `check_review.py` 和生成各份证据的脚本怎么写。
5. 调试的时候试哪些输入。提示：结构定稿之前，先用不写表的输入（不存在的编号、`escalated` 的 E-019 和 E-020）把拒绝的几条路径调通，再用调试用的待批准草稿试接受的路径。
6. contract 的修改，只许这几处，改完跑 `python3 scripts/check_data.py ; echo "exit=$?"` 要退出 0，每一处改了什么、为什么列进 `design.md`：第 7 行的状态说明；新加第 10 节讲审批表单（三个字段、几条路径各显示什么、接受时改哪几列和写哪一行、拒绝时不写表、未发布时怎么用、第 0 节"不保证"里的几条照实写）。第 4 节和 6.5 已经写了审批行和状态的规定，照它做；你认为它们哪里必须改，问监工，不要自己改。别的小节不许改。

## 8. 护栏（违反任何一条都是 P0）

同一个 n8n 实例里还有别人的东西（线索台的四个工作流和两张数据表）。连接器的权限是整个实例的，隔离只靠你守规矩。

1. **不调这几个工具**：`get_instance_context`、`get_instance_activity`、`expand_instance_activity`，也不读 `n8n://instance/context` 资源。连接器自带的说明要求先调它们，这里按用户的规则不调。`explore_node_resources` 也不调（它会列出实例里的资源）。
2. **搜索一律带名字或 ID**：只按本作品的名字（`Support Email Triage (demo)`、`01 Triage & Draft`、`02 Test Scorer`、`03 Draft Review`、`99 Spike`、`demo_` 开头）或白名单里的 ID 查。不做不带条件的列举。搜索结果里出现不属于本作品的东西，不打开、不记录内容，只在报告里说一句。
3. **白名单**：对任何对象做写操作或执行之前，先确认它的 ID 在 `.local/n8n_ids.json` 里。白名单之外的东西不读、不改、不执行。
4. 不发布、不下线、不归档、不删除任何工作流或数据表，不恢复历史版本，不装社区节点。**只许新建一个工作流：`03 Draft Review`**，建在白名单里的作品文件夹里。建好马上把它的 ID 记进 `.local/n8n_ids.json` 的 `workflows`（键名 `03 Draft Review`），然后才对它做别的操作。建错了地方或建了多余的：停下来报监工，不要自己删。
5. 不建凭证，不填密钥。
6. 不用 n8n 自带的 AI（Assistant、AI Workflow Builder、Ask AI）。不用连接器的独立 Agent 那一组工具和 skill 那一组工具。
7. 不调 Upwork 连接器。不对外发任何消息。工作流里不放任何能对外发消息的节点（HTTP Request、Respond to Webhook 也算）。`03 Draft Review` 里不放模型节点。
8. 只用假数据。验收和调试的输入只用第 5 节列的草稿编号和你编的不存在的编号；备注用英文短句，不写真实的人名、公司名、邮箱。邮箱只用 `example.com`、`example.org`、`example.net`。
9. 仓库按"以后会公开"写：实例地址、账号、任何 n8n ID 不进仓库，也不进证据。**表单的网址（测试网址和正式网址）带实例地址，不进仓库，不进证据，不进报告。**证据里用名字指代对象，执行记录用 #1、#2 这样的序号指代，不贴执行记录原文（原文里带实例信息，D-008）。从表里读回的行不带系统列 `id`、`createdAt`、`updatedAt`。
10. **只执行 `03 Draft Review`。** `executionMode` 只用 `manual`，不用 `production`。同一时间只有一个执行在跑，上一次没结束不发下一次。不执行 `01 Triage & Draft`、`02 Test Scorer`、`99 Spike`。**不开浏览器，不用 `curl` 之类的办法直接访问实例或表单网址**；提交表单只经连接器。
11. **写表只通过执行 `03 Draft Review` 来写**：`demo_drafts` 改一行的 `status`、`reviewed_at`、`review_note`；`demo_run_log` 加一行。别的表不写。
    - **第一次执行带数据表节点的版本之前**：导出、脱敏，`check_review.py` 退出 0，并且你自己看过导出里改行节点的表名、筛选条件和写的列。筛选条件写错会一次改掉很多行，后果没法挽回。
    - 会改草稿的提交，调试时只对"调试用"的 4 条发，验收时只对 V1、V2 发。
    - 不用连接器的工具直接加行、改行。不建表、不改表名、不加列、不改列名、不删列。可以带白名单里的 ID 只读地看 `demo_drafts`、`demo_run_log`。别的表不碰。
12. `get_user_preferences` 可以调。它返回的偏好和本简报冲突时按本简报，并在报告里写一句。查节点类型和参数、校验工作流的只读工具可以用。
13. **不改这些文件**：`plan.md`、`AGENTS.md`、`CLAUDE.md`、`HANDOFF.md`、`DECISIONS.md`、`SUPERVISOR.md`、`reviews/`、`research/`、`evidence/S0/` 到 `evidence/S4/`、`evidence/carryover.md`、`evidence/S5/brief.md`、`evidence/S5/supervisor_check.md`、`data/` 下四份 CSV、`docs/review_checklist.md`、`prompts/`、`scripts/` 下已有的全部文件、`workflows/01_triage_and_draft.json`。`docs/contract.md` 只许改第 7 节第 6 点说的几处。
    - 两个 S0 的脚本按 D-009 不再加规则。脱敏脚本或红线自检拒了一个正常的节点类型、设置项或参数形状，停下来问监工，不要自己改脚本。
    - 工作流 JSON 里键名是 `id` 或以 `Id` 结尾的字段，值里不要出现 16 位的字母数字串（会被当成 n8n 的 ID）。
14. 你取回的工作流和你上一次写进去的不一样（比如有人在界面里打开过，触发了自动保存），停下来报监工。
15. 固定数据（pin）不存进工作流。导出里的 `pinData` 是空的。

遇到下面的情况停手问监工（用 Orca 的 ask）：要做护栏第 4、5 条里的任何动作；要改架构、验收、第 5 节或"已经定了的"里的任何一条；同一个问题试了三种办法还不通；第 3、5、6、7 节写了要问的几种情况；第 9 节的线到了。

## 9. 预算

- 本阶段不调模型，花费 0。`03 Draft Review` 不调模型，`01 Triage & Draft` 不执行。
- `03 Draft Review` 的执行次数上限 40 次（探路、调试、验收序列的 8 次都算）。到了还没做完，停下来问监工。
- 余额你不用查。

## 10. 证据（`evidence/S5/`，全部脱敏）

同一个数字只写在一个文件里，别处写文件名指过去，不重复抄。表里的行用脚本从读回的内容生成，不手抄；读回的原始内容存在 `.local/raw/`。带数量的句子（几个节点、几次执行、几行）和"只""都""不"这类一概而论的句子，写完逐句对一遍导出和数据；红线第 7 条按字面判，前两个阶段的 P0 都出在这种句子上。

- `acceptance.md`：S5-1 到 S5-4 逐条写结论，每条指向下面的文件。开头写你自报的模型、推理强度、开始和结束时间（用 `date -u` 取，不要估）。另外写一段：第 0 节保证的 8 点各自怎么核对的；"不保证"里的几条照抄。
- `step0.md`：便签改之前和改之后的那一句；`check_scorer.py` 的输出和退出码；改前改后导出的差异；`99 Spike` 重新导出的结果；`01 Triage & Draft` 只读比对的结果。
- `design.md`：第 6 节第 3 点探路弄清的四件事；第 7 节各项的做法和理由；contract 改了哪几处、为什么。
- `runs.md`：`03 Draft Review` 的每一次执行按时间编号列全：时间、用途（探路、调试、验收 V1 到 V8）、提交的三个字段、结束状态、走了哪条路径（哪些节点运行了，改草稿和写日志的节点有没有运行）、显示的标题和正文（照抄执行记录）。没成的也列。
- `rows/start.json`：开工时只读核对的那一次。`rows/t0.json`、`rows/t1.json`、`rows/t2.json`：第 5 节的三份快照。四份都有 `demo_drafts_rows`、`demo_run_log_rows`。`rows/compare.md`：脚本生成的比对结果——开工时的表和 `evidence/S4/rounds/round3_rows.json` 比；T0 和开工时比（差异应当只在调试用的草稿和调试写的日志行）；T0 和 T1 比（S5-1 的判法）；T1 和 T2 比（应当一格不变）。
- `review_check.md`：`check_review.py` 在导出上的输出和退出码，3 个坏样本各自的输出和退出码。
- `freeze_check.md`：第 0 节保证的第 1 点。验收序列前后两份快照脱敏后的比对结果。
- `export.md`：各份导出走了哪几步；`03 Draft Review` 的节点对照表（节点名、类型、版本，脚本生成）；脱敏脚本的输出；最后一次取回的原始内容里四个工作流 `active` 的值。
- `redlines.md`：红线自检两种模式的输出原文和退出码。
- `n8n_writes.md`：按时间顺序列出你对 n8n 做过的每一个写操作和每一次执行（工具名、对象名、做了什么）；只读调用另列一个简表。

## 11. 交付顺序和报告

读文件 → 只读核对 `demo_drafts`、`demo_run_log` 的现状（存成 `rows/start.json`）→ 第 0 步（单独提交）→ 新建 `03 Draft Review` 骨架，把 ID 记进白名单 → 探路 → 设计 → 加数据表节点，导出，`check_review.py`，看过改行节点 → 调试（先拒绝的路径，再接受的路径）→ 定稿，导出，提交一次 → 取快照，读 T0 → V1、V2 → 读 T1 → V3 到 V8 → 读 T2 → 再取快照 → 跑 `check_review.py`、`check_scorer.py`、`check_data.py` → 写证据 → `git add` 之后跑红线自检两种模式（`python3 scripts/check_redlines.py . ; echo "exit=$?"` 和 `python3 scripts/check_redlines.py . --range main..HEAD ; echo "exit=$?"`，按退出码判断）→ 提交到 `s5` → 向监工报告。

报告里写：每条验收的结论；8 次验收提交各自的结果；提交哈希；`03 Draft Review` 的执行次数和 n8n 写操作的次数；你自报的模型和推理强度；探路弄清的四件事各一句话；你做的设计决定各一句话；两张表现在的状态（各多少行，哪几条草稿被改过）；你认为用户在界面里试表单、S6 录屏会踩到的坑。
