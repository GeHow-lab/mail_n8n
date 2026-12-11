# S4 冻结核对（简报第 0 节保证的第 2 点）

**结论：算数的两轮（第 2、3 轮）跑在同一个版本上。** 第 2 轮之前、第 3 轮之前、第 3 轮之后取的三份 `01 Triage & Draft` 快照，脱敏后逐字节相同，也和 `workflows/01_triage_and_draft.json` 逐字节相同；三份快照里 `Test Settings` 都是默认值；这段时间对 n8n 没有任何改工作流的写操作。

## 1. 三份快照

快照是连接器 `get_workflow_details` 的整段返回，原样存在本机 `.local/raw/s4/`（不进 git，里面带实例信息）。时间是 UTC。

| 快照 | 什么时候取的 | 原始文件 |
|---|---|---|
| 算数的第一轮（第 2 轮）之前 | 22:13:27，第 2 轮的执行（#15，22:13:40）之前 | `01.round2_snapshot.get_workflow_details.json` |
| 算数的第二轮（第 3 轮）之前 | 22:27:39，第 3 轮的执行（#19，22:27:48）之前 | `01.round3_snapshot.get_workflow_details.json` |
| 算数的第二轮（第 3 轮）之后 | 22:32:44，第 3 轮两次评分（#20、#21）之后 | `01.final.get_workflow_details.json` |

另有一份是调优定稿时（W10 之后，22:09:34）取的 `01.tune_final.get_workflow_details.json`，导出就是从它生成的，一起比。

三份快照里 n8n 记的版本号相同（不写进仓库），最后修改时间都是 22:09:31（W10），`active` 都是 `false`，发布状态都是 `not_published`。`Test Settings` 三份都是：`only_email_ids` 空、`tool_fault_email_ids` 是 `E-020`、`model_fault_email_ids` 空（导出时的默认值）。

## 2. 脱敏后逐字节比

命令：

```
python3 evidence/S4/freeze_compare.py workflows/01_triage_and_draft.json \
  .local/raw/s4/01.tune_final.get_workflow_details.json \
  .local/raw/s4/01.round2_snapshot.get_workflow_details.json \
  .local/raw/s4/01.round3_snapshot.get_workflow_details.json \
  .local/raw/s4/01.final.get_workflow_details.json ; echo "exit=$?"
```

`evidence/S4/freeze_compare.py` 把每份快照用 `scripts/sanitize_export.py` 脱敏到临时目录，算 sha256，和导出逐字节比。输出原样：

```
export: workflows/01_triage_and_draft.json sha256 8041406e93b73739de32ff60707b598a963547318e0035a7d5df739cd59c2ab6
| snapshot | active | sanitize exit | sha256 of sanitized | identical to export |
|---|---|---|---|---|
| 01.tune_final.get_workflow_details.json | False | 0 | 8041406e93b73739de32ff60707b598a963547318e0035a7d5df739cd59c2ab6 | yes |
| 01.round2_snapshot.get_workflow_details.json | False | 0 | 8041406e93b73739de32ff60707b598a963547318e0035a7d5df739cd59c2ab6 | yes |
| 01.round3_snapshot.get_workflow_details.json | False | 0 | 8041406e93b73739de32ff60707b598a963547318e0035a7d5df739cd59c2ab6 | yes |
| 01.final.get_workflow_details.json | False | 0 | 8041406e93b73739de32ff60707b598a963547318e0035a7d5df739cd59c2ab6 | yes |
OK
exit=0
```

四份脱敏结果的 sha256 相同，和导出相同，所以三份快照两两之间也逐字节相同。

## 3. 这段时间的写操作

`n8n_writes.md` 第 1 节：最后一次改 `01 Triage & Draft` 是 W10（22:09:31，把 `Test Settings` 的名单改回空），最后一次改 `02 Test Scorer` 是 W8（21:35:00）。W10 之后只有执行：#14 重置 4、#15 第 2 轮、#16 和 #17 评分、#18 重置 5、#19 第 3 轮、#20 和 #21 评分。执行不改工作流：快照里的最后修改时间一直是 22:09:31。两轮之间只做了读表、评分、重置（`runs.md` #16 到 #18）。

`02 Test Scorer` 在第 1 轮之前定稿（W8），之后没改过；它最后一次取回的内容脱敏后和 `workflows/02_test_scorer.json` 逐字节相同（`export.md`）。
