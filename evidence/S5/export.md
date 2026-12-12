# S5 导出说明

**结论：`workflows/03_draft_review.json` 和 `workflows/02_test_scorer.json` 都是 n8n 里的最终版本，`workflows/99_spike.json` 重新导出后逐字节不变。** 最后一次取回的原始内容里，四个工作流的 `active` 都是 `false`，发布状态都是 `not_published`，`activeVersionId` 都为空：都没有发布（第 4 节）。四份导出的 `pinData` 都是 `{}`。

| 导出 | 节点 | sha256 | 从哪份原始内容来 |
|---|---|---|---|
| `workflows/03_draft_review.json` | 18（17 个功能节点、1 张便签） | `66fe6bdc8652e5014097ab98b9407932bbdbfe52a23f0938bdfdf70ead5377e1` | 03.post_acceptance.get_workflow_details.json（01:50:48 取；01:46:22、01:48:11 取的两份脱敏后相同，见 `freeze_check.md`） |
| `workflows/02_test_scorer.json` | 17（14 个功能节点、3 张便签） | `9b3a34313c3c1ea7e6ae8105a8c11dda20923bf8c65a372159b8fb38939bbe6c` | 02.s5_step0.get_workflow_details.json（01:37:24 取，`step0.md`） |
| `workflows/99_spike.json` | 5（5 个功能节点、0 张便签） | `550e7c487eeb2c8ae2152990f17079338f7e584f48257e6f7af1c168a1e85c8e` | 99.s5_step0.get_workflow_details.json（01:37:35 取，`step0.md`） |
| `workflows/01_triage_and_draft.json` | 26（21 个功能节点、5 张便签） | `8041406e93b73739de32ff60707b598a963547318e0035a7d5df739cd59c2ab6` | 本阶段没改；01.s5_step0.get_workflow_details.json（01:37:42 取）脱敏后和它逐字节相同（`step0.md`） |

## 1. `03 Draft Review` 走了哪几步

1. W2 `create_workflow_from_code` 在作品文件夹 `Support Email Triage (demo)` 里建骨架（`Review Form` → `Build Message` → `Show Result`），之前先用 `validate_workflow` 校验过代码。建好马上把 ID 记进 `.local/n8n_ids.json`（不进 git）。
2. 探路一次（执行 #1，`design.md` 第 1 节）。
3. W3 `update_workflow`（45 个操作）：删掉 `Build Message`，加完整的审批流程和便签（`n8n_writes.md`）。
4. `get_workflow_details` 取回完整内容，原样存成 `.local/raw/s5/03.build1.get_workflow_details.json`（不进 git，原文带实例信息）。
5. `python3 scripts/sanitize_export.py .local/raw/s5/03.build1.get_workflow_details.json workflows/03_draft_review.json`，然后 `python3 scripts/check_review.py` 退出 0，并且自己看过导出里 `Update Draft` 的表名（`demo_drafts`）、筛选（`draft_id` 等于查到的那一行的值，且 `status` 等于 `pending_approval`，两条都要满足）和写的三列，才第一次执行带数据表节点的版本（#2）。
6. 调试（#2 到 #8）没有改工作流。定稿提交（`5ec62f8`）。
7. 验收序列前后各取一次（`pre_acceptance`、`post_acceptance`），脱敏后和导出逐字节相同（`freeze_check.md`）。最后一份重跑脱敏写到临时目录，和仓库文件 `cmp` 相同（第 2 节）。

`02 Test Scorer` 和 `99 Spike` 的步骤见 `step0.md`。

## 2. 脱敏脚本的输出（`03 Draft Review`，最后一次取回的原始内容）

命令：`python3 scripts/sanitize_export.py .local/raw/s5/03.post_acceptance.get_workflow_details.json <tmp>/03.json ; echo "exit=$?"`，再 `cmp <tmp>/03.json workflows/03_draft_review.json`（`<tmp>` 是 `mktemp -d` 建的系统临时目录）。

```
节点数：原始 18，脱敏后 18
节点名一致：是
  - Review Form
  - Show Result
  - Read Input
  - Check Input
  - Find Draft
  - Count Matches
  - Check Draft
  - Update Draft
  - Updated One Row?
  - Write Log
  - Message Done
  - Message Missing Id
  - Message Unknown Decision
  - Message Not Found
  - Message More Than One
  - Message Not Pending
  - Message Not Updated
  - Note Review
已写入 <tmp>/03.json
exit=0
cmp: identical
```

## 3. 节点对照表（`python3 evidence/S5/node_table.py` 生成，读 `workflows/03_draft_review.json`）

| node | type | version | goes to |
|---|---|---|---|
| Review Form | `n8n-nodes-base.formTrigger` | 2.8 | 0: Read Input |
| Show Result | `n8n-nodes-base.form` | 2.6 | - |
| Read Input | `n8n-nodes-base.set` | 3.4 | 0: Check Input |
| Check Input | `n8n-nodes-base.switch` | 3.2 | 0: Message Missing Id; 1: Message Unknown Decision; 2: Find Draft |
| Find Draft | `n8n-nodes-base.dataTable` | 1.1 | 0: Count Matches |
| Count Matches | `n8n-nodes-base.set` | 3.4 | 0: Check Draft |
| Check Draft | `n8n-nodes-base.switch` | 3.2 | 0: Message Not Found; 1: Message More Than One; 2: Message Not Pending; 3: Update Draft |
| Update Draft | `n8n-nodes-base.dataTable` | 1.1 | 0: Updated One Row? |
| Updated One Row? | `n8n-nodes-base.if` | 2.2 | 0: Write Log; 1: Message Not Updated |
| Write Log | `n8n-nodes-base.dataTable` | 1.1 | 0: Message Done |
| Message Done | `n8n-nodes-base.set` | 3.4 | 0: Show Result |
| Message Missing Id | `n8n-nodes-base.set` | 3.4 | 0: Show Result |
| Message Unknown Decision | `n8n-nodes-base.set` | 3.4 | 0: Show Result |
| Message Not Found | `n8n-nodes-base.set` | 3.4 | 0: Show Result |
| Message More Than One | `n8n-nodes-base.set` | 3.4 | 0: Show Result |
| Message Not Pending | `n8n-nodes-base.set` | 3.4 | 0: Show Result |
| Message Not Updated | `n8n-nodes-base.set` | 3.4 | 0: Show Result |
| Note Review | `n8n-nodes-base.stickyNote` | 1 | - |

18 nodes (1 sticky notes); pinData {}; active false

`goes to` 一栏是每个输出口（从 0 数）接到哪个节点。`Show Result` 没有出边（简报补充 1 第 3 点）。

## 4. 最后一次取回的原始内容里四个工作流的 `active`

| 工作流 | 原始内容 | active | 发布状态 | activeVersionId |
|---|---|---|---|---|
| 01 Triage & Draft | `01.s5_step0.get_workflow_details.json` | false | not_published | 空 |
| 02 Test Scorer | `02.s5_step0.get_workflow_details.json` | false | not_published | 空 |
| 03 Draft Review | `03.post_acceptance.get_workflow_details.json` | false | not_published | 空 |
| 99 Spike | `99.s5_step0.get_workflow_details.json` | false | not_published | 空 |

四份原始内容是本阶段对这四个工作流各自最后一次取回（`n8n_writes.md` 第 2 节）。
