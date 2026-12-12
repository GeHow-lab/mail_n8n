# S5 第 0 步：改便签，重新导出

时间按 UTC，2026-12-12。对象用名字指代，不写 ID。原始内容存在本机 `.local/raw/s5/`（不进 git）。

结论：`02 Test Scorer` 只改了便签 `Note Scoring` 的一处（在原句后面补一句），别的节点一个字没动；取回、脱敏、导出，`check_scorer.py` 退出 0；改前改后导出的差异只有这张便签的 `content`。`99 Spike` 重新导出，和仓库里的逐字节相同。`01 Triage & Draft` 只读取一次，脱敏后和仓库里的导出逐字节相同。没有执行任何工作流。

## 1. 改之前核对

动手前取回 `02 Test Scorer`（存成 `02.s5_start.get_workflow_details.json`）：版本号和 S4 最后一份快照（`.local/raw/s4/02.final.get_workflow_details.json`）相同；用 `evidence/S4/freeze_compare.py` 脱敏后和仓库里的 `workflows/02_test_scorer.json` 比，逐字节相同（sha256 `7e4e2ff3533da0394b9823572ceb5bdaa3ff7eddac49eb91d10f98de336bed60`，`active` 为 False）。S4 之后没有人改过它。

## 2. 改了哪一句

一次 `update_workflow`，一个 `setNodeParameter`（节点 `Note Scoring`，路径 `/content`），见 `n8n_writes.md` 的 W1。只在 "Write Results" 那一条的原句后面补一句，便签的位置、宽高、颜色和别的文字都没动。

改之前：

```text
- **Write Results** adds one row per email to `demo_test_results`. Scoring the same run again adds new rows with a new `scored_at`; nothing is overwritten.
```

改之后：

```text
- **Write Results** adds one row per email to `demo_test_results`. Scoring the same run again adds new rows with a new `scored_at`; nothing is overwritten. `scored_at` is precise to the second, so leave at least one second between two scorings of the same run; otherwise their rows get the same `scored_at` and cannot be told apart.
```

意思照 contract 6.7 的 `scored_at` 一行。`02 Test Scorer` 没有执行。

## 3. 取回、脱敏、检查

改完取回（存成 `02.s5_step0.get_workflow_details.json`），然后：

```
python3 scripts/sanitize_export.py .local/raw/s5/02.s5_step0.get_workflow_details.json workflows/02_test_scorer.json
```

脱敏脚本退出 0（节点数原始 17、脱敏后 17，节点名一致）。同一份原文重跑一次写到临时目录，和仓库文件 `cmp` 逐字节相同。导出的 sha256：`9b3a34313c3c1ea7e6ae8105a8c11dda20923bf8c65a372159b8fb38939bbe6c`。

`python3 scripts/check_scorer.py ; echo "exit=$?"` 的输出原文：

```
model nodes: none
scoring code: PURE FUNCTIONS part of scripts/scoring.js (26612 characters) found 1 time(s) in Score Batch
| node | table | operation | reached from reset |
|---|---|---|---|
| Read Expected | demo_expected | get | no |
| Read Drafts | demo_drafts | get | no |
| Read Run Log | demo_run_log | get | no |
| Write Results | demo_test_results | insert | no |
| Reset Inbox | demo_inbox | update | yes |
| Delete All Drafts | demo_drafts | deleteRows | yes |
| Delete All Run Log Rows | demo_run_log | deleteRows | yes |
| Delete All Test Results | demo_test_results | deleteRows | yes |
defaults in Scorer Settings: run_id='' reset_demo_data=False
OK
exit=0
```

## 4. 改前改后导出的差异

改之前取 `s5` 分支起点上的导出（`git show HEAD:workflows/02_test_scorer.json`，即第 1 节核对过的那一份）。`python3 evidence/S4/diff_exports.py <改之前> workflows/02_test_scorer.json` 的输出（便签全文见第 2 节，这里只留路径）：

```
differences: 1
- /nodes/Note Scoring/parameters/content
```

差异只有这一张便签的 `content`，别的节点、连线、设置都相同。

## 5. `99 Spike` 重新导出

照 `evidence/S1/spike_reexport.md`：只读取一次（`get_workflow_details`，存成 `99.s5_step0.get_workflow_details.json`），没有执行、没有修改。原始内容里更新时间是 2026-12-12 01:11:50（用户界面试跑那次之后），`active` 为 false，发布状态 `not_published`。

`python3 scripts/sanitize_export.py .local/raw/s5/99.s5_step0.get_workflow_details.json workflows/99_spike.json` 退出 0（节点数原始 5、脱敏后 5，节点名一致）。写出的文件和仓库里的 `workflows/99_spike.json` 逐字节相同（先写到临时目录用 `cmp` 比过，`diff_exports.py` 报 `differences: 0`；写进仓库后 `git status` 里它没有改动）。和预计的一样，没有差异要列。

## 6. `01 Triage & Draft` 只读比对

只读取一次（存成 `01.s5_step0.get_workflow_details.json`），没有执行、没有修改。原始内容里的更新时间是 2026-12-11 22:09:31（S4 的最后一次改动 W10），`active` 为 false。脱敏到临时目录，和 `workflows/01_triage_and_draft.json` 用 `cmp` 比：逐字节相同。

## 7. 没做的

给通过的版本起名：连接器没有这个工具（HANDOFF 的 Q4），不做。

更正（S5 收尾时补）：上面这句不准。连接器的 `update_workflow` 带两个可选参数 `versionName`、`versionDescription`，W1（这一步）和 W3 调用时都填了（W1 填的是 `Note Scoring: one-second gap` 和一句英文说明，W3 见 `n8n_writes.md`）。n8n 里有没有因此给版本起了名，没有核实：本阶段没有调读版本历史的工具（`get_workflow_history`），简报没要求。所以"连接器能不能给版本起名"仍是未核实，留给 HANDOFF 的 Q4 定。
