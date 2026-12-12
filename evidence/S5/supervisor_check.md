# S5 监工抽查记录

> 第七任监工。时间按 UTC，2026-12-12。对象用名字指代，不写 ID。

## 0. 监工定的事

- 开工前定的在 `DECISIONS.md` D-022 和 `evidence/S5/brief.md` 第 0、5、6 节：用哪批草稿、验收序列 V1 到 V8、浏览器里的样子不在 S5 的保证里、两条验收之外的安全做法。
- 01:42：执行者探路后提问（经连接器提交的执行停在结束页，状态 `waiting`）。监工定：结束页照留，判据改成"停在结束页、之前的节点都成功"加读表比对。全文在 `brief_addendum1.md`。定之前派子代理读了 n8n 文档的并发限制两页：并发限制只管正式运行，不管手动执行；`waiting` 占不占名额文档没写。

## 1. 交付后抽查（02:00 到 02:05）

执行者 01:59 交付，提交 b8c5a9b、5ec62f8、835e315。自报 Opus 5.5 / high，和派工时指定的一致。

| # | 做了什么 | 看到什么 | 对不对得上 |
|---|---|---|---|
| 1 | 看三个提交各动了哪些文件；`git diff --quiet main..HEAD` 查简报第 8 节第 13 点不许改的文件 | 三个提交只动了 `evidence/S5/` 下执行者名下的文件、`scripts/check_review.py`（新）、`workflows/02_test_scorer.json`、`workflows/03_draft_review.json`（新）、`docs/contract.md`。不许改的文件退出 0（没动）。`workflows/99_spike.json`、`workflows/01_triage_and_draft.json` 没有差异 | 对得上 |
| 2 | 本机检查，按退出码看：红线自检默认模式和范围模式、`check_review.py`、`check_scorer.py`、`check_data.py`、`check_segments.py`、`check_prompt.py`、`evidence/S5/compare_rows.py` | 8 项都退出 0 | 对得上 |
| 3 | 用 `.local/raw/s5/` 里的原始内容重跑脱敏到临时目录，和 `workflows/` 里的文件 `cmp`：`03 Draft Review` 的三份（定稿、验收前、验收后）、`02 Test Scorer`、`01 Triage & Draft`、`99 Spike` 各一份 | 6 份脱敏都退出 0，`cmp` 都退出 0（逐字节相同） | 对得上 |
| 4 | 读 7 份原始内容里的 `active`；四个工作流各自最后一份里的发布状态和 `activeVersionId` | `active` 7 份都是 false；发布状态都是 `not_published`，`activeVersionId` 都是空值 | 和 `export.md` 第 4 节对得上 |
| 5 | 监工另写一个脚本比四份读表快照（不用执行者的 `compare_rows.py`） | 开工时的两张表和 `evidence/S4/rounds/round3_rows.json` 相同。开工到 T0：草稿只有 E-009、E-010 两行变了，日志多 2 行。T0 到 T1：草稿只有 E-001、E-002 两行变了，变的列都是 `status`、`reviewed_at`、`review_note`；日志多 2 行，原有的行没变；两行新日志逐列符合 contract 第 4 节 "Review row"（11 项判定都过，`duration_ms` 是整数 0）。T1 到 T2：两张表没有任何差异。T2：`approved` 2 行、`rejected` 2 行、`pending_approval` 9 行、`escalated` 7 行 | 和 `rows/compare.md`、`acceptance.md` 第 4 节对得上 |
| 6 | 读导出 `workflows/03_draft_review.json` 的节点、参数、连线，逐项对简报第 6 节 | 18 个节点（表单触发 1、结束页 1、Set 9、Switch 2、If 1、数据表 3、便签 1），没有 Code 节点。`Check Input` 先判空编号和决定，再到 `Find Draft`。`Update Draft` 的筛选是 `draft_id`（取 `Count Matches` 的值）加写死的 `pending_approval`，要全部满足，只写三列。`Write Log` 只接在 `Updated One Row?` 的"是"后面。7 个 `Message` 节点都接到 `Show Result`，`Show Result` 没有出边。5 条拒绝的提示是固定文字或取表里的值，不带表单原文。`run_id` 的表达式和 `01 Triage & Draft` 的 `Start Run` 逐字相同。表单路径是 `draft-review`，不设登录验证 | 和简报第 6 节、`design.md`、contract 第 10 节对得上 |
| 7 | `check_review.py`：监工另造 11 个坏样本（放会话临时目录）：日志表的操作改成删行；结束页加一条出边；表名写成表达式；多加一个手动触发；去掉改行筛选里的 `draft_id`；改行多写一列；`active` 改成 true；`pinData` 不空；`status` 条件写成表达式；筛选改成满足任一条件；取行节点指到 `demo_run_log` | 11 个都退出 1，各报出改的那一处 | 脚本的规格是导出加执行者的 3 个坏样本，这 11 个是规格之外多试的 |
| 8 | 带数量和"只、都、不"的句子对导出和数据：`export.md` 的节点数（18、17、5、26）和四个 sha256；`design.md` 的"7 个 `Message` 节点""没有 Code 节点""16 次执行"；contract 第 10 节 7 行的标题和正文对导出里 7 个 `Message` 节点；`acceptance.md` 的行数 | 都和导出、快照一致 | 对得上 |
| 9 | 派分身只读核对 n8n（四个只读工具，都带白名单里的 ID），见下面 | A 到 D 都对得上 | 对得上 |

第 9 项分身核对的内容和结果：

- **A 表**：`demo_drafts` 20 行、`demo_run_log` 24 行。草稿 20 行的 `draft_id`、`email_id`、`status`、`reviewed_at`、`review_note` 共 100 格，和 `rows/t2.json` 0 处不同。日志里 `review` 正好 4 行，除系统列外 15 列共 60 格 0 处不同；`triage` 20 行的 `email_id`、`status`、`draft_id` 共 60 格 0 处不同。
- **B 工作流状态**：`01 Triage & Draft`、`02 Test Scorer`、`03 Draft Review` 的 `active` 都是 false，发布状态都是 `not_published`。`03 Draft Review` 的更新时间 01:46:20，早于第 2 次执行（01:46:42），调试和验收期间没改过；节点数 18。
- **C 执行记录**：`03 Draft Review` 共 16 条，都是 `waiting`、手动模式，最早 01:39:24，最晚 01:50:41。16 条的开始时间截到秒，和 `runs.md` 逐条相同。`01 Triage & Draft`、`02 Test Scorer` 在 01:25:00 之后的执行都是 0 条。
- **D 两次执行的内容**：#9（V1）运行 11 个节点，前 10 个成功，`Show Result` 是 `waiting`，`Update Draft`、`Write Log` 都运行了；标题 "Draft approved"，正文和 `runs.md` 逐字相同。#11（V3）运行 8 个节点，`Update Draft`、`Updated One Row?`、`Write Log` 没有运行；标题 "Draft not found"，正文逐字相同，没有回显填的编号。两次的节点名单、提交的三个字段都和 `runs.md` 相同。

分身顺带看到的两件事（给审查者和后面的阶段）：

1. **连接器提交表单数据，是把触发节点的输出钉住（执行级的固定数据，`formMode` 是 `mcp`）。** 表单触发节点自己收表单的那一段没有跑到。这在简报第 0 节"不保证"的浏览器那一条之内，由用户界面试用来看。导出里的 `pinData` 是空的。
2. `Show Result` 的运行参数里有 `limitWaitTime: false`：结束页有限时等待的选项，现在没开。监工没有让执行者开：开了以后浏览器里的表现没有人试过。

## 2. 没抽查的

- 表的值是分身手抄进临时文件再用脚本比的。草稿行的 `route`、`run_id`、`draft_subject`、`draft_body`、`reason`、`created_at` 没有从 n8n 再比；`triage` 行只比了 3 列。
- V4 到 V8 和调试的 7 次执行，没有从 n8n 取内容，只看了执行者存在本机的记录生成的 `runs.md`。
- `n8n_writes.md` 里 W3 "45 个操作"这个数没有核对。
- 浏览器里表单页和结束页的样子：没有人看过，等用户界面试用（第 3 节）。
- `Message More Than One`、`Message Not Updated` 两条路径没有实际跑过（`design.md` 第 3 节）；`Check Input` 两个条件同时满足时走哪个口没有实际跑过。监工只读了导出里的条件。

## 3. 用户界面试用

2026-12-12 02:05 UTC：还没做。监工在交付后请用户试一次，步骤写在给用户的消息里：只打开 `03 Draft Review`，先填一个不存在的编号看提示，再批准 E-007 那一条。结果到了记在这里。不挡审查和合并（D-022）。

## 4. 第 1 轮审查和返工 1

- 02:15：第 1 轮完整审查交了（`reviews/S5_r1.md`）：不通过，P0 1、P1 0、P2 2、P3 3。报告自报 gpt-6.2-sol / xhigh，和派工时指定的一致。四条验收的证据审查者独立核对都成立。
- 监工抽查时没看出这条 P0：第 1 节第 8 项读过合同第 10 节，把 "with these values" 读成了编号、状态、时间，没有逐词对 `Updated One Row?` 的表达式。
- 监工认可判级，没有争议。处理照 D-018 的口径：当场告诉用户，同时派返工，P0 关掉之前不合并。返工说明在 `brief_rework1.md`。
- 报告第 3 条（`02 Test Scorer` 便签对一秒边界说得过满）要动 n8n，这一轮不改，留给 S6 第 0 步。报告第 6 条（交接里表的现状）和范围外备注里 Q4 的说法，监工已改。审查者点到 D-022 的“不影响线索台”说得宽，监工已限定到并发名额。
- 02:20：执行者返工 1 交了（651e288）。监工抽查（02:21 做完）：
  - 这个提交只动了 6 份文件：`docs/contract.md`、`evidence/S5/acceptance.md`、`design.md`、`make_runs.py`、`runs.md`、`compare_rows.py`。`workflows/` 和 `scripts/` 从交付那个提交（835e315）到现在没有差异。
  - 检查按退出码看，都是 0：`check_data.py`、`check_review.py`、`check_scorer.py`、`compare_rows.py`、`make_runs.py`、红线自检两种模式。重新生成的 `rows/compare.md` 和 `runs.md` 都和仓库里的逐字节相同。
  - 合同第 10 节改后的三处（Paths 表最后两行的 Case、"What an accepted request writes" 那一段）和 `design.md` 第 3 节，监工逐项对了导出里 `Updated One Row?` 的表达式：返回正好 1 项；这一项的 `draft_id` 等于表里查到的编号、`status` 等于新状态、`reviewed_at` 等于本次的时间；返回行的 `review_note` 不看；成立走 `Write Log`，不成立走 `Message Not Updated`。四处说法和表达式一致。
  - 再搜一遍那几种说法：剩下的只有 `Message Not Updated` 的提示原文（导出里的文字，不改）和 `design.md` 里已经写对的两句。
- 没抽查的：执行者说两个脚本的新判定用坏样本试过，监工没有重做。第 2 轮复核的审查者自己造样本试过，两个都报错（`reviews/S5_r2.md` 备注）。
- 02:25：第 2 轮复核交了（`reviews/S5_r2.md`）：通过，P0 0、P1 0。第 1 轮的 P0 已关，返工范围没有新的 P0。报告自报 gpt-6.2-sol / xhigh。

## 5. 合并前的手工补查

02:26 对 `main..s5` 的 13 个提交跑了监工的补查脚本（红线自检的三处已知缺口，`evidence/S0/supervisor_check.md` 最后一节）：有署名行的提交 13 个，署名行都只在末尾；放宽匹配后非示例域名的命中只有文档和脚本注释里 `pkg@1.2.34` 这种写法，不是邮箱；文件名没有换行或控制字符。之后收尾文档的提交，合并前再跑一次，结果记在 `.local/supervisor_state.md`。
