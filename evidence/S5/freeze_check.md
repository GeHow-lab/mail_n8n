# S5 冻结核对（简报第 0 节保证的第 1 点）

**结论：`03 Draft Review` 在 n8n 里的最终版本就是导出 `workflows/03_draft_review.json`，验收序列前后没有变。** 定稿时（`build1`，W3 之后）、验收序列之前（`pre_acceptance`）、验收序列之后（`post_acceptance`）各取一次完整内容，脱敏后三份逐字节相同，也和导出相同。三份原始内容的版本编号相同，`updatedAt` 都是 W3 的时间 01:46:20（UTC），`active` 都是 `false`。`02 Test Scorer` 的导出也能从第 0 步取回的原始内容逐字节复现。

原始内容存在本机 `.local/raw/s5/`（不进 git）。脚本是 S4 的 `evidence/S4/freeze_compare.py`（逐个快照跑 `scripts/sanitize_export.py` 到临时目录，和导出逐字节比）。

| 快照 | 什么时候取的（UTC） |
|---|---|
| `03.build1.get_workflow_details.json` | 01:46:22，W3 之后、第一次执行带数据表节点的版本之前 |
| `03.pre_acceptance.get_workflow_details.json` | 01:48:11，T0 之前、V1 之前 |
| `03.post_acceptance.get_workflow_details.json` | 01:50:48，T2 之后、V8 之后 |
| `02.s5_step0.get_workflow_details.json` | 01:37:24，第 0 步 W1 之后 |

## 1. `03 Draft Review`

命令：`python3 evidence/S4/freeze_compare.py workflows/03_draft_review.json .local/raw/s5/03.build1.get_workflow_details.json .local/raw/s5/03.pre_acceptance.get_workflow_details.json .local/raw/s5/03.post_acceptance.get_workflow_details.json ; echo "exit=$?"`

```
export: workflows/03_draft_review.json sha256 66fe6bdc8652e5014097ab98b9407932bbdbfe52a23f0938bdfdf70ead5377e1
| snapshot | active | sanitize exit | sha256 of sanitized | identical to export |
|---|---|---|---|---|
| 03.build1.get_workflow_details.json | False | 0 | 66fe6bdc8652e5014097ab98b9407932bbdbfe52a23f0938bdfdf70ead5377e1 | yes |
| 03.pre_acceptance.get_workflow_details.json | False | 0 | 66fe6bdc8652e5014097ab98b9407932bbdbfe52a23f0938bdfdf70ead5377e1 | yes |
| 03.post_acceptance.get_workflow_details.json | False | 0 | 66fe6bdc8652e5014097ab98b9407932bbdbfe52a23f0938bdfdf70ead5377e1 | yes |
OK
exit=0
```

三份原始内容里的版本信息（版本编号本身不写进仓库，只写三份是否相同）：

| 快照 | 版本编号和另外两份相同 | updatedAt | active | 发布状态 |
|---|---|---|---|---|
| build1 | 是 | 2026-12-12T01:46:20.004Z | false | not_published |
| pre_acceptance | 是 | 2026-12-12T01:46:20.004Z | false | not_published |
| post_acceptance | 是 | 2026-12-12T01:46:20.004Z | false | not_published |

## 2. `02 Test Scorer`

命令：`python3 evidence/S4/freeze_compare.py workflows/02_test_scorer.json .local/raw/s5/02.s5_step0.get_workflow_details.json ; echo "exit=$?"`

```
export: workflows/02_test_scorer.json sha256 9b3a34313c3c1ea7e6ae8105a8c11dda20923bf8c65a372159b8fb38939bbe6c
| snapshot | active | sanitize exit | sha256 of sanitized | identical to export |
|---|---|---|---|---|
| 02.s5_step0.get_workflow_details.json | False | 0 | 9b3a34313c3c1ea7e6ae8105a8c11dda20923bf8c65a372159b8fb38939bbe6c | yes |
OK
exit=0
```

第 0 步之后没有再改 `02 Test Scorer`，也没有执行它（`n8n_writes.md`）。
