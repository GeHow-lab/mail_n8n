# 演示录屏分镜（约 2 分钟）

给录屏的人看：操作步骤是中文，每个镜头配一句英文字幕（给看视频的人）。各镜头时长加起来 117 秒。

录的时候**不调模型，不改任何节点的参数，不点 Publish，不用界面里的 AI 助手**（Assistant、AI Workflow Builder、Ask AI 都不点）。邮件是怎么被处理的，用最终复测那一次执行的记录和表里的行来展示；只有批准表单是现场操作。

画面里的内容取自最终复测（12 月 13 日那一批，批次号以 `R-20261213T132149Z` 开头；行的原文在 `evidence/S6/retest2/rows.md`）。12 月 12 日那一批（批次号以 `R-20261212T110840Z` 开头）是更早的一轮。重置删掉了这一批在 `demo_drafts`（草稿）、`demo_run_log`（日志）、`demo_test_results`（评分）三张表里的行；`demo_inbox` 的 20 封邮件留着，`status` 和 `run_id`（批次号）被重置，现在写的是 12 月 13 日这一批的批次号。分镜里不写死批次号，要找哪一行都按 `email_id` 找。

## 覆盖表（S6-6 的五样）

| 要覆盖的 | 镜头 | 用哪一封 |
|---|---|---|
| 一封正常邮件出草稿 | 镜头 4 | `E-001`（问订单 ORD-10412 到哪了，回信给出运单号和预计送达日） |
| 一封转人工 | 镜头 5 | `E-013`（威胁投诉、拒付、找律师） |
| 一封故障注入 | 镜头 6 | `E-020`（测试开关让查单工具报错） |
| 测试汇总 | 镜头 7 | `02 Test Scorer` 最近一次评分的 `Summary` 输出（最终复测的第 2 次评分：20 封四项都过；更早的一轮当时是 19 封，没过的是 `E-011`，预期改过以后整轮重跑，字幕里带上） |
| 批准表单 | 镜头 8、9 | 默认 `E-001` 的草稿；`E-001` 已经批过或退过时换 `E-002` 或 `E-003`（见准备第 5 步）。不用 `E-007`，那一条留给你先单独试表单 |

## 录之前的准备

1. 先在浏览器里开好这几个标签页，开好以后再开始录；录的时候只在这几个标签页之间切换：
   - `01 Triage & Draft`（编辑器画布）
   - `01 Triage & Draft` 的 Executions 标签，点开最近的那一次执行（最终复测，2026-12-13 13:21 UTC 开始；界面按你的本地时区显示）
   - `02 Test Scorer` 的 Executions 标签，点开最近的那一次执行（最终复测的第 2 次评分，2026-12-13 13:32 UTC 开始；不要点到同一天 13:21 那一次（重置）和 13:23 那一次（第 1 次评分），也不要点 12 月 12 日的那几次，那是更早的一轮的）
   - `03 Draft Review`（编辑器画布）
   - 数据表 `demo_inbox`、`demo_drafts`、`demo_run_log`
2. 只录页面的区域，不带浏览器地址栏和账号头像（地址栏里是实例地址）。
3. 录的时候不打开工作流列表和数据表列表：同一个实例里有别的项目的东西。准备标签页时要经过列表，那一段不录。
4. `03 Draft Review` 的执行列表里有以前留下的 `waiting` 的执行（S5 经连接器提交留下的）。镜头不要扫到它们，或者录之前先在界面里清掉。
5. 选好镜头 8、9 用哪一条草稿，记在纸上：先看 `demo_drafts` 里 `E-001` 那一行的 `status`，还是 `pending_approval` 就用 `E-001`；已经是 `approved` 或 `rejected`，就换 `E-002` 或 `E-003` 里还是 `pending_approval` 的一条（最终复测这一批里这三条都是 `pending_approval`），不要用 `E-007`。镜头 8、9 从头到尾用记下的这一条。镜头 4 不管怎样都展示 `E-001` 的草稿内容；`E-001` 已经批过时，它那一行的 `status` 不是 `pending_approval`，镜头 4 只看标题和正文，见镜头 4 的说明。
6. 表格的列多，先把列宽调到看得见 `email_id`、`status`、`draft_subject` 和 `reason` 的开头。
7. 别让浏览器和系统自己的东西入镜（2026-12-14 那次的原片里都录进去了）：浏览器用竖排标签栏并且设了自动隐藏的，鼠标不要碰屏幕左边缘，标签栏会滑出来，上面有别的标签页的标题，悬停提示里有实例地址，切标签页用键盘；鼠标不要停在链接上，左下角会显示完整链接；先关掉浏览器的翻译提示；先切到英文输入法，切换的时候屏幕上会出现输入法的标记；结尾停止录制时出现的截屏工具条要剪掉。

以下"没在界面里核实"的操作，是照 n8n 公开文档和以前阶段的证据写的，执行者没开浏览器。哪一步走不通，告诉监工，第二段改。

## 镜头

### 镜头 1：总览（8 秒）

- 画面：`01 Triage & Draft` 的编辑器画布，整个工作流缩放到一屏，看得见五张便签（Input、Core、Output、Log、Input 的第二张）。
- 操作：不点任何节点，最多用滚轮缩放一下。
- 应当看到：左边 `Run Triage` 开头，中间 `Triage Agent` 下面挂着 `Claude Model`、`lookup_order`、`search_faq`、`Triage Output`，右边 `Write Draft`、`Write Log`、`Mark Processed`。
- 字幕：Customer emails go in, an AI agent drafts a reply or hands the email to a person, and nothing is ever sent automatically.

### 镜头 2：收件表（10 秒）

- 画面：数据表 `demo_inbox`。
- 操作：慢慢往下滚一屏。
- 应当看到：20 行假邮件，`E-001` 到 `E-020`；`status` 都是 `processed`，`run_id` 都是以 `R-20261213T132149Z` 开头的同一个批次号。
- 字幕：The test inbox holds 20 fictional customer emails for an invented home-goods shop.

### 镜头 3：那一次执行（12 秒）

- 画面：`01 Triage & Draft` 的 Executions 标签，最近的那一次执行。
- 操作：停在执行的画布上；把鼠标移到 `Triage Agent` 和两个工具节点上，不改任何东西。
- 应当看到：这次执行状态是成功（Succeeded 一类的字样），用时约 55 秒（13:21:49 开始，13:22:43 结束，`evidence/S6/runs.md` #8）；走过的连线是绿色的。（用户 2026-12-14 录屏时在界面里看到的：页头日期下面一行写着 "Succeeded in 54.719s"；`lookup_order` 节点上有一个红色的出错标记。这次执行里 `E-020` 的那次查单是故意注入的失败（镜头 6），监工推断红色标记是它留下的，是预期的，不用躲开。）
- 字幕：The final test run processed all 20 emails; the agent could only read orders and FAQ answers through 2 read-only tools.

### 镜头 4：正常邮件出草稿（15 秒）

- 画面：数据表 `demo_drafts`。
- 操作：找到 `email_id` 是 `E-001` 的那一行，点开或展开它的 `draft_body`。
- 应当看到：`route` 是 `reply`；`status` 是 `pending_approval`（如果 `E-001` 已经批过，这里是 `approved` 或 `rejected`，`reviewed_at` 有时间：画面停在标题和正文上，不去指 `status`）；`draft_subject` 是 «Your order ORD-10412 is on its way»；正文里有 «Your tracking number is TRK-48213097.» 和 «the estimated delivery date is December 12»，落款 «Quillmoor Goods Customer Care»。（没在界面里核实：长文本在表格里怎么展开。）
- 字幕：A normal question gets a finished reply built from the order lookup, saved as a draft for a person to review.（两种情况都用这一句：它不说这一条现在还在等批准。）

### 镜头 5：转人工（12 秒）

- 画面：还是 `demo_drafts`。
- 操作：找到 `email_id` 是 `E-013` 的那一行，把 `reason` 显示完整。
- 应当看到：`route` 是 `escalate`，`status` 是 `escalated`，`draft_subject`、`draft_body` 是空的；`reason` 是 «The sender threatens a complaint to a consumer protection agency, a bank chargeback and legal action over a late delivery on ORD-10440, and the order shows status shipped with no delivery recorded past its estimated date. A person should handle this given the legal and chargeback threats.»。
- 字幕：This legal threat was not answered by the AI: the email went to a person with a short reason.

### 镜头 6：故障注入（12 秒）

- 画面：数据表 `demo_run_log`。
- 操作：找到 `email_id` 是 `E-020` 的那一行，把 `status` 和 `error_message` 显示出来。
- 应当看到：`route` 是 `escalate`，`status` 是 `error`，`error_message` 以 «Tool lookup_order failed: Filter validation failed» 开头；`tool_calls` 里那次调用带 `error`。
- 字幕：When a tool fails (here on purpose, as a test), the email goes to a person and the error is logged; the other emails carry on.

### 镜头 7：测试汇总（15 秒）

- 画面：`02 Test Scorer` 的 Executions 标签，最近的那一次执行（最终复测的第 2 次评分，2026-12-13 13:32 UTC 开始）。
- 操作：点 `Summary` 节点，看它的输出（JSON 或表格视图都行）。
- 应当看到：`run_id` 是最终复测的批次号（以 `R-20261213T132149Z` 开头），`scored_at` 是 `2026-12-13T13:32:33Z`；`total` 里 `emails` 20、`route_pass` 20、`tools_pass` 20、`include_pass` 20、`exclude_pass` 20、`overall_pass` 20；`not_passed_email_ids` 是空的 `[]`。这是执行者经连接器读回的这次执行（`evidence/S6/runs.md` #10）的 `Summary` 输出，原始记录存在 `.local/raw/s6/`，不进仓库；这些数和 `evidence/S6/retest2/results.json` 里最终那次评分相同；更早的一轮的 19 / 20 不在这个画面里，靠字幕说。（没在界面里核实：执行页面里点节点看输出的样子。）
- 字幕：A separate workflow scores the 20 test emails without a model: in the final run all 20 emails passed all 4 checks. An earlier run scored 19 of 20 (E-011's reason gave the day the email arrived); the date lists were changed to allow that day, and the whole test was run again. The README explains both.

### 镜头 8：批准表单（25 秒）

- 准备（这一段可以不录）：在 `demo_drafts` 里找准备第 5 步记下的那一条（默认 `E-001`）的那一行，确认 `status` 是 `pending_approval`，复制它的整条 `draft_id`（前后不要带空格）。
- 画面：`03 Draft Review` 的编辑器画布，然后是表单页面。
- 操作：
  1. 点画布正下方的执行按钮（用户的界面里这个按钮上写的是 Execute；这份分镜和 README 里写的 Execute workflow 指的就是它）。
  2. 等表单打开（用户 2026-12-14 录屏时看到的：点了以后表单自己在同一个浏览器窗口的新标签页里打开，没有去点表单触发节点里的测试链接）。
  3. Draft ID 粘贴刚才复制的编号；Decision 选 Approve；Note 写 `Checked the tracking number.`。
  4. 提交。
- 应当看到：结束页的标题 «Draft approved»，正文 «Draft ... is now approved. One review row was added to demo_run_log. Nothing was sent: this form only records your decision.»（中间是那条编号）。（用户 2026-12-14 试表单时在浏览器里看到的结束页，标题和正文与合同第 10 节写的相同。）
- 字幕：A person approves the draft with a simple form; the form only records the decision, it does not send anything.

### 镜头 9：批过之后（8 秒）

- 画面：数据表 `demo_drafts`（刷新一下）。
- 操作：找到镜头 8 用的那一行（准备第 5 步记下的那一条，默认 `E-001`）。
- 应当看到：`status` 变成 `approved`，`reviewed_at` 有了时间，`review_note` 是刚才写的备注。
- 字幕：The draft is now marked approved, with the time and the reviewer's note.

时长合计：8 + 10 + 12 + 15 + 12 + 12 + 15 + 25 + 8 = 117 秒。

## 录完以后

1. 告诉监工录好了，镜头 8 用的是哪一条草稿。
2. 录完不要再打开 `01 Triage & Draft`、`02 Test Scorer`、`03 Draft Review`：界面打开工作流会自动保存，监工要安排重新导出和对账（简报第 12 节）。
3. 镜头 8 会在 `03 Draft Review` 留下一次执行，`demo_drafts` 里那一行变成 `approved`，`demo_run_log` 多一行 `review`。这是预期的。
4. 公开之前把录屏从头到尾按正常速度看一遍。原片不要直接公开，也不要发给别人：2026-12-14 那次的原片里读得到实例地址，剪过才能用（见"实际录制"一节）。

## 实际录制（2026-12-14）

- 用户照这份分镜录了一遍。录屏文件不放进仓库。执行者没有看过；监工看过原片和剪过的成片，记录在 `evidence/S6/supervisor_check.md` 第 26.3 节和第 27 节。下面第 2 到 4 条是从 n8n 读回来对得上的事，第 5 条起是监工看录屏记下的。
- 镜头 8 用的是 `E-001` 的草稿，提交在 2026-12-14 08:45 UTC：`E-001` 那一行变成 `approved`，`demo_run_log` 多了 1 行 `review`，这一次执行以 `success` 结束。备注写的是 `Checked the tracking number`，结尾没有句号，和镜头 8 里写的差一个句号。
- 录屏之前用户单独试过表单（`E-007`，备注 `UI trial`），所以表里 `approved` 的草稿有 2 条，`review` 日志有 2 行。
- 录屏期间没有执行过 `01 Triage & Draft` 和 `02 Test Scorer`。
- 原片不能公开：浏览器的竖排标签栏滑进画面 11 次，上面有不属于这个作品的标签页标题，悬停提示里读得到实例地址；左下角出现过一次完整链接；还录进了浏览器的翻译提示、macOS 输入法的标记和结尾的截屏工具条。监工从原片剪出一个成片（203.87 秒，无声，剪掉 15 段），逐帧和抽帧查过，在查到的范围里没有这些东西。成片和原片都不进仓库。
- 9 个镜头都录到了，顺序和分镜一样。成片 203.87 秒，分镜写的是 117 秒。
- 和分镜不一样的地方：画布正下方的执行按钮上写的是 Execute；镜头 8 点了以后表单自己在新标签页里打开；表单页最上面 n8n 自己加的 "This is a test version of your form" 只录到下半行；结束页在成片里只有 1.5 秒（原片里它前后被标签栏盖着）；镜头 6 没有滚到 `tool_calls` 那一列；长文本是双击进单元格看的，n8n 读回没有改动；镜头 9 要刷新页面才看到 `approved`，刷新的等待剪掉了。
- 留在成片里没有剪的：执行页页头的执行编号和工作流版本的名字、执行列表里以前各次执行的本地时间、数据表系统列里的时区偏移、一处不到 1 秒的 n8n 悬停提示。遮不遮由用户定。
- 录屏是在调整画布布局之前录的。录屏之后，`01 Triage & Draft` 的 5 张便签上移并加高，`02 Test Scorer` 最下面一排 10 个节点下移、2 张便签加高（只动位置和便签的高度，见 README 的 Known limitations 最后一条）。成片里这两个工作流的画布是调整之前的样子：约第 113 秒 `02 Test Scorer` 的画布上，蓝色便签的说明被节点挡住一部分。
- 写这一节的时候，还没有人把成片按正常速度从头到尾看过一遍。
