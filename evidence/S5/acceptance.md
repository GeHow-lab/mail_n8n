# S5 验收：人工批准（`03 Draft Review`）

- 执行者自报：模型 Opus 5.5（`claude-opus-5-5`），推理强度 high（取自启动本会话的命令行参数 `--model=claude-opus-5-5 --effort=high`）。
- 开始：2026-12-12 01:35:47 UTC；结束：2026-12-12 01:59:13 UTC（都用 `date -u` 取；结束时间取在提交之前）。
- 本阶段不调模型，花费 0。`03 Draft Review` 执行 16 次（上限 40，没超过 25），对 n8n 写操作 3 次（`n8n_writes.md`）。

## 1. 逐条结论

- **S5-1 批准一条、退回一条：通过。** V1（#9）批准 E-001，V2（#10）退回 E-002。T0 到 T1：`demo_drafts` 行数不变，只有这两行变了，变的列正好是 `status`、`reviewed_at`、`review_note`，`status` 分别是 `approved`、`rejected`，`reviewed_at` 是 UTC 时间，`review_note` 等于提交的备注；`demo_run_log` 正好多 2 行，原有的行一格不变，新行逐列符合 contract 第 4 节 "Review row"（`event` review、`email_id`、`draft_id`、`decision`、`note`、`logged_at` 等于 `reviewed_at`、`run_id` 格式、`status` ok、`duration_ms` 数字 0、其余 6 列空）。脚本判定见 `rows/compare.md` 第 3 节，执行记录见 `runs.md` #9、#10。
- **S5-2 不存在的编号：通过。** V3（#11）走到 `Message Not Found`，送到结束页的标题 `Draft not found`，正文 `There is no draft with this id. Nothing was changed. Check the id in demo_drafts and try again.`；`Update Draft`、`Write Log` 没有运行（`runs.md`）。T1 到 T2 两张表一格不变（`rows/compare.md` 第 4 节）。
- **S5-3 只有待批准的能批：通过。** V4（#12，E-001 已批准）、V5（#13，E-002 已退回）、V6（#14，E-013 已转人工）都走到 `Message Not Pending`，送到结束页的正文分别说这条草稿现在是 `approved`、`rejected`、`escalated`，只有 `pending_approval` 的能批，没有改动任何东西；`Update Draft`、`Write Log` 没有运行（`runs.md`）。表的证明同 S5-2。
- **S5-4 没有发送节点，未发布：通过。**
  - `python3 scripts/check_redlines.py .` 退出 0，`--range main..HEAD` 也退出 0（`redlines.md`）。
  - `python3 scripts/check_review.py` 在导出上退出 0，3 个坏样本都退出 1（`review_check.md`）。
  - 最后一次取回的原始内容里，`01 Triage & Draft`、`02 Test Scorer`、`03 Draft Review`、`99 Spike` 的 `active` 都是 `false`（`export.md` 第 4 节）。

V7（#15，空编号）走到 `Message Missing Id`，V8（#16，决定 `Delete`）走到 `Message Unknown Decision`，都没写表，E-003 仍是 `pending_approval`（`runs.md`、`rows/compare.md` 第 4 节）。连接器没有拦这两个输入，送进了工作流，是工作流自己拒绝的（`design.md` 第 1 节第 2 点）。8 次验收提交的结果和简报第 5 节的表全部一致（`runs.md` 文末，脚本比对）。

其他检查（都在 `git add` 之后、提交之前跑）：

- `python3 scripts/check_scorer.py ; echo "exit=$?"`：exit=0（第 0 步之后的 `02 Test Scorer` 导出，输出原文见 `step0.md` 第 3 节，收尾时重跑结果相同）。
- `python3 scripts/check_data.py ; echo "exit=$?"`：exit=0（contract 改完之后跑，最后一行 `结果：通过（schema、inbox、orders、faq、expected[S1-2]、spec[S1-2]、fixtures[S1-2]、recognition[S1-2]、checklist[S1-2]、coverage[S1-1]、s1_6[S1-6]）`）。
- `python3 evidence/S5/compare_rows.py`：exit=0（`rows/compare.md`）。
- `python3 evidence/S5/make_runs.py .local/raw/s5`：exit=0（`runs.md`）。

## 2. 第 0 节保证的 8 点各自怎么核对的

1. **导出就是 n8n 里的最终版本**：`03 Draft Review` 定稿时、验收序列前、验收序列后各取一次，脱敏后三份逐字节相同、和导出相同（`freeze_check.md` 第 1 节）；`02 Test Scorer` 第 0 步取回的原始内容脱敏后和导出逐字节相同（`freeze_check.md` 第 2 节）；`99 Spike` 重新导出逐字节不变（`step0.md` 第 5 节）。
2. **8 次验收提交的结果和第 5 节一致**：`make_runs.py` 拿每次执行走到的提示节点、改草稿和写日志的节点有没有运行、执行状态，和第 5 节的应有结果比，全部一致（`runs.md`）。8 次连着跑在同一个版本上：之前之后的快照相同，W3 之后没有写操作（`freeze_check.md`、`n8n_writes.md`）。8 次都经连接器提交（`execute_workflow`，`manual`，带 `inputs.formData`），V7、V8 连接器没有拦。
3. **接受的提交只改一行草稿、只加一行日志**：`compare_rows.py` 比 T0 和 T1（第 3 节）：只有 E-001、E-002 两行变了，只变三列；日志只多 2 行、旧行不变、新行逐列照 contract。调试时的两次接受（#6、#7）用 start 和 T0 比也一样（第 2 节）。
4. **拒绝的提交不写任何表**：T1 到 T2 两张表一格不变（`rows/compare.md` 第 4 节），V3 到 V8 的执行记录里 `Update Draft`、`Write Log` 都没有运行（`runs.md`）。
5. **提示文字在执行记录里看得到**：每条路径的标题和正文由一个 `Message` 节点算出，`Show Result` 的标题和正文只取这两个字段（`design.md` 第 2 节第 1 点）；`runs.md` 里"送到结束页的标题、正文"是 `make_runs.py` 从执行记录里结束页之前那个节点的输出照抄的。结束页停在 `waiting`，页面没有人看过；浏览器里页面显示什么，留给用户试用（第 3 节）。
6. **只碰两张表，没有模型节点，没有发送节点，未发布**：`check_review.py`（`review_check.md`）、红线自检（`redlines.md`）、四个工作流的 `active`（`export.md` 第 4 节）。
7. **`01 Triage & Draft` 没有动**：只读取一次，脱敏后和仓库里的导出逐字节相同（`step0.md` 第 6 节）；没有对它的写操作和执行（`n8n_writes.md`）。
8. **不调模型，花费 0**：`01 Triage & Draft` 没有执行，`03 Draft Review` 没有模型节点（`check_review.py` 的 `model nodes: none`），`02 Test Scorer` 没有执行（`n8n_writes.md`）。

## 3. 不保证（照抄简报第 0 节和简报补充 1）

- **浏览器里表单页和结束页的样子**，以及表单在浏览器里自己做的校验（必填、下拉选项）。执行者不开浏览器。交付之后监工请用户在界面里试一次，结果记在 `evidence/S5/supervisor_check.md`；用户打开过 `03 Draft Review` 之后的重新导出放进 S6 第 0 步（DECISIONS D-022）。
- 两个人同时提交同一条草稿时的表现；改草稿和写日志两步之间出错时两张表是否一致。
- 编号的归一化：编号前后带空白、大小写不同，按查不到处理。方向是宁可拒绝。
- 备注的内容和长度不做检查，原样写进表里。
- 表单在已发布状态下的表现（本作品不发布）。
- 草稿表里不是 `01 Triage & Draft` 写出来的行（缺列、同一个编号有两行）。同一个编号查到不止一行时拒绝，别的不保证。
- 经连接器提交的执行不会以 `success` 结束，会一直停在结束页。浏览器里提交后执行怎么结束，由用户在界面里试的那一次来看（D-022）。

## 4. 两张表现在的状态（T2，`rows/t2.json`）

- `demo_drafts` 20 行：被本阶段改过的 4 行是 E-001（`approved`，V1）、E-002（`rejected`，V2）、E-009（`approved`，调试 #6）、E-010（`rejected`，调试 #7）；其余 16 行和开工时相同（`pending_approval` 9 行：E-003 到 E-008、E-011、E-012、E-017；`escalated` 7 行）。
- `demo_run_log` 24 行：开工时的 20 行 triage 行不变，加了 4 行 review 行（调试 2 行、验收 2 行）。
