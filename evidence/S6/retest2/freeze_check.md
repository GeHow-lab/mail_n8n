# D-025 重跑的冻结核对（brief_rerun.md 第 4 节第 3、8 步）

**结论：这一轮跑在仓库里导出的版本上，跑之前和评分之后都没变。** 执行 `01`（#8）之前和评分（#9）之后各取一份 `01 Triage & Draft`、`02 Test Scorer`，脱敏后和 `workflows/01_triage_and_draft.json`、`workflows/02_test_scorer.json` 逐字节相同（动手之前那一份也相同，见 `before.md`）。四份快照里 `Test Settings`、`Scorer Settings` 都是导出的默认值，都没有存钉住的数据，`active` 都是 `false`，发布状态都是 `not_published`。这一轮没有用 `update_workflow`。

## 1. 四份快照

快照是连接器 `get_workflow_details` 的整段返回，原样存在本机 `.local/raw/s6/`（不进 git）。时间是 2026-12-13 UTC，取的是发出调用的时刻。

| 快照 | 什么时候取的 | 原始文件 |
|---|---|---|
| `01` 执行之前 | 13:21:39，重置（#7，13:21:18）之后、执行 `01`（#8，13:21:49）之前 | `01.rerun_pre_exec.get_workflow_details.json` |
| `02` 执行之前 | 13:21:39，同上 | `02.rerun_pre_exec.get_workflow_details.json` |
| `01` 评分之后 | 13:23:54，评分（#9，13:23:27 到 13:23:29）之后 | `01.rerun_after.get_workflow_details.json` |
| `02` 评分之后 | 13:23:55，同上 | `02.rerun_after.get_workflow_details.json` |

- `01` 几份快照里 n8n 记的版本号相同（不写进仓库），最后修改时间都是 2026-12-11T22:09:31Z。
- `02` 几份快照里 n8n 记的版本号相同，最后修改时间都是 2026-12-12T11:07:11Z（S6 第 0 步那一次）。
- `Test Settings`（`01`）：`only_email_ids` 空、`tool_fault_email_ids` 是 `E-020`、`model_fault_email_ids` 空，前后两份相同。
- `Scorer Settings`（`02`）：`run_id` 空、`reset_demo_data` 是 `false`，前后两份相同。重置和评分的值都是用 `test_workflow` 钉住传进去的，没有存进工作流（快照里没有 `pinData`）。

## 2. 脱敏后逐字节比

`evidence/S4/freeze_compare.py` 把每份快照用 `scripts/sanitize_export.py` 脱敏到临时目录，算 sha256，和导出逐字节比。输出原样：

命令：`python3 evidence/S4/freeze_compare.py workflows/01_triage_and_draft.json .local/raw/s6/01.rerun_pre_exec.get_workflow_details.json .local/raw/s6/01.rerun_after.get_workflow_details.json ; echo "exit=$?"`

```
export: workflows/01_triage_and_draft.json sha256 8041406e93b73739de32ff60707b598a963547318e0035a7d5df739cd59c2ab6
| snapshot | active | sanitize exit | sha256 of sanitized | identical to export |
|---|---|---|---|---|
| 01.rerun_pre_exec.get_workflow_details.json | False | 0 | 8041406e93b73739de32ff60707b598a963547318e0035a7d5df739cd59c2ab6 | yes |
| 01.rerun_after.get_workflow_details.json | False | 0 | 8041406e93b73739de32ff60707b598a963547318e0035a7d5df739cd59c2ab6 | yes |
OK
exit=0
```

命令：`python3 evidence/S4/freeze_compare.py workflows/02_test_scorer.json .local/raw/s6/02.rerun_pre_exec.get_workflow_details.json .local/raw/s6/02.rerun_after.get_workflow_details.json ; echo "exit=$?"`

```
export: workflows/02_test_scorer.json sha256 4f9c31c43809b8c3126d7475be140fbc7233251c7ec065f77f2282aee44c81a6
| snapshot | active | sanitize exit | sha256 of sanitized | identical to export |
|---|---|---|---|---|
| 02.rerun_pre_exec.get_workflow_details.json | False | 0 | 4f9c31c43809b8c3126d7475be140fbc7233251c7ec065f77f2282aee44c81a6 | yes |
| 02.rerun_after.get_workflow_details.json | False | 0 | 4f9c31c43809b8c3126d7475be140fbc7233251c7ec065f77f2282aee44c81a6 | yes |
OK
exit=0
```


## 3. D-026 之后的快照（`brief_rerun2.md` 第 4 节第 7 步）

第 2 次评分（#10，13:32:31 开始）之后，13:32:40 到 13:32:42 四个工作流各取一份，脱敏后和导出逐字节相同。这一步只有两次改名和 #10，没有改工作流（它们按表名找表）。`02` 的快照里 `Scorer Settings` 仍是导出的默认值（`run_id` 空、`reset_demo_data` 是 `false`），没有 `pinData`；四个都没启用、没发布。

命令：`python3 evidence/S4/freeze_compare.py workflows/01_triage_and_draft.json .local/raw/s6/01.rerun2_after.get_workflow_details.json ; echo "exit=$?"`

```
export: workflows/01_triage_and_draft.json sha256 8041406e93b73739de32ff60707b598a963547318e0035a7d5df739cd59c2ab6
| snapshot | active | sanitize exit | sha256 of sanitized | identical to export |
|---|---|---|---|---|
| 01.rerun2_after.get_workflow_details.json | False | 0 | 8041406e93b73739de32ff60707b598a963547318e0035a7d5df739cd59c2ab6 | yes |
OK
exit=0
```

命令：`python3 evidence/S4/freeze_compare.py workflows/02_test_scorer.json .local/raw/s6/02.rerun2_after.get_workflow_details.json ; echo "exit=$?"`

```
export: workflows/02_test_scorer.json sha256 4f9c31c43809b8c3126d7475be140fbc7233251c7ec065f77f2282aee44c81a6
| snapshot | active | sanitize exit | sha256 of sanitized | identical to export |
|---|---|---|---|---|
| 02.rerun2_after.get_workflow_details.json | False | 0 | 4f9c31c43809b8c3126d7475be140fbc7233251c7ec065f77f2282aee44c81a6 | yes |
OK
exit=0
```

命令：`python3 evidence/S4/freeze_compare.py workflows/03_draft_review.json .local/raw/s6/03.rerun2_after.get_workflow_details.json ; echo "exit=$?"`

```
export: workflows/03_draft_review.json sha256 66fe6bdc8652e5014097ab98b9407932bbdbfe52a23f0938bdfdf70ead5377e1
| snapshot | active | sanitize exit | sha256 of sanitized | identical to export |
|---|---|---|---|---|
| 03.rerun2_after.get_workflow_details.json | False | 0 | 66fe6bdc8652e5014097ab98b9407932bbdbfe52a23f0938bdfdf70ead5377e1 | yes |
OK
exit=0
```

命令：`python3 evidence/S4/freeze_compare.py workflows/99_spike.json .local/raw/s6/99.rerun2_after.get_workflow_details.json ; echo "exit=$?"`

```
export: workflows/99_spike.json sha256 550e7c487eeb2c8ae2152990f17079338f7e584f48257e6f7af1c168a1e85c8e
| snapshot | active | sanitize exit | sha256 of sanitized | identical to export |
|---|---|---|---|---|
| 99.rerun2_after.get_workflow_details.json | False | 0 | 550e7c487eeb2c8ae2152990f17079338f7e584f48257e6f7af1c168a1e85c8e | yes |
OK
exit=0
```
