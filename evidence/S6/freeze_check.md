# S6 冻结核对（简报第 0 节保证的第 1 点）

**结论：复测跑在第 0 步之后的版本上，复测前后没变。** 复测那次执行（#2）之前和两次评分（#3、#4）之后各取一份 `01 Triage & Draft`、`02 Test Scorer`，脱敏后逐字节相同，也和 `workflows/01_triage_and_draft.json`、`workflows/02_test_scorer.json` 逐字节相同。四份快照里 `Test Settings`、`Scorer Settings` 都是导出的默认值，都没有存钉住的数据，`active` 都是 `false`，发布状态都是 `not_published`。

## 1. 四份快照

快照是连接器 `get_workflow_details` 的整段返回，原样存在本机 `.local/raw/s6/`（不进 git，里面带实例信息）。时间是 UTC。

| 快照 | 什么时候取的 | 原始文件 |
|---|---|---|
| `01` 复测之前 | 11:08:31，重置（#1）之后、复测（#2，11:08:40）之前 | `01.retest_before.get_workflow_details.json` |
| `02` 复测之前 | 11:08:32，同上 | `02.retest_before.get_workflow_details.json` |
| `01` 评分之后 | 11:11:52，两次评分（#3、#4）之后 | `01.retest_after.get_workflow_details.json` |
| `02` 评分之后 | 11:11:53，同上 | `02.retest_after.get_workflow_details.json` |

- `01` 两份快照里 n8n 记的版本号相同（不写进仓库），最后修改时间都是 2026-12-11T22:09:31Z（S4 的 W10，本阶段没改过 `01`）。
- `02` 两份快照里 n8n 记的版本号相同，最后修改时间都是 2026-12-12T11:07:11Z，就是第 0 步改便签那一次（`step0.md`）；之后本阶段对 n8n 没有别的写操作。
- `Test Settings`（`01`）：`only_email_ids` 空、`tool_fault_email_ids` 是 `E-020`、`model_fault_email_ids` 空，前后两份相同。
- `Scorer Settings`（`02`）：`run_id` 空、`reset_demo_data` 是 `false`，前后两份相同。重置和两次评分的值都是用 `test_workflow` 钉住传进去的，没有存进工作流（快照里没有 `pinData`）。
- 四个重置节点的表和操作（评分之后的快照里看的）：`Reset Inbox` 改 `demo_inbox` 的行（`status` 改回 `pending`、`run_id` 清空），`Delete All Drafts`、`Delete All Run Log Rows`、`Delete All Test Results` 分别删 `demo_drafts`、`demo_run_log`、`demo_test_results` 的行；`demo_orders`、`demo_faq`、`demo_expected` 不碰。

## 2. 脱敏后逐字节比

`evidence/S4/freeze_compare.py` 把每份快照用 `scripts/sanitize_export.py` 脱敏到临时目录，算 sha256，和导出逐字节比。输出原样：

命令：`python3 evidence/S4/freeze_compare.py workflows/01_triage_and_draft.json .local/raw/s6/01.retest_before.get_workflow_details.json .local/raw/s6/01.retest_after.get_workflow_details.json ; echo "exit=$?"`

```
export: workflows/01_triage_and_draft.json sha256 8041406e93b73739de32ff60707b598a963547318e0035a7d5df739cd59c2ab6
| snapshot | active | sanitize exit | sha256 of sanitized | identical to export |
|---|---|---|---|---|
| 01.retest_before.get_workflow_details.json | False | 0 | 8041406e93b73739de32ff60707b598a963547318e0035a7d5df739cd59c2ab6 | yes |
| 01.retest_after.get_workflow_details.json | False | 0 | 8041406e93b73739de32ff60707b598a963547318e0035a7d5df739cd59c2ab6 | yes |
OK
exit=0
```

命令：`python3 evidence/S4/freeze_compare.py workflows/02_test_scorer.json .local/raw/s6/02.retest_before.get_workflow_details.json .local/raw/s6/02.retest_after.get_workflow_details.json ; echo "exit=$?"`

```
export: workflows/02_test_scorer.json sha256 4f9c31c43809b8c3126d7475be140fbc7233251c7ec065f77f2282aee44c81a6
| snapshot | active | sanitize exit | sha256 of sanitized | identical to export |
|---|---|---|---|---|
| 02.retest_before.get_workflow_details.json | False | 0 | 4f9c31c43809b8c3126d7475be140fbc7233251c7ec065f77f2282aee44c81a6 | yes |
| 02.retest_after.get_workflow_details.json | False | 0 | 4f9c31c43809b8c3126d7475be140fbc7233251c7ec065f77f2282aee44c81a6 | yes |
OK
exit=0
```
