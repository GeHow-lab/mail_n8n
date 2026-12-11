# S4 导出说明

**结论：两份导出都是 n8n 里的最终版本（简报第 0 节保证的第 1 点）。** 第 3 轮之后用连接器取回两个工作流，原样存进本机 `.local/raw/s4/`，用 `scripts/sanitize_export.py` 脱敏：两次都退出 0，节点名和 n8n 里的一致；写出的文件和仓库里已提交的逐字节相同（`git status` 里两份导出没有改动）。最后一次取回的原始内容里，两个工作流 `active` 都是 `false`，发布状态 `not_published`，`activeVersionId` 为空：都没有发布。两份导出的 `pinData` 都是 `{}`。

| 导出 | 节点 | sha256 | 从哪份原始内容来 |
|---|---|---|---|
| `workflows/01_triage_and_draft.json` | 26（21 个功能节点、5 张便签） | `8041406e93b73739de32ff60707b598a963547318e0035a7d5df739cd59c2ab6` | `01.final.get_workflow_details.json`（22:32:44 取） |
| `workflows/02_test_scorer.json` | 17（14 个功能节点、3 张便签） | `7e4e2ff3533da0394b9823572ceb5bdaa3ff7eddac49eb91d10f98de336bed60` | `02.final.get_workflow_details.json`（22:32:37 取） |

## 1. 走了哪几步

两份导出都是这几步：

1. 用连接器的 `get_workflow_details` 取回完整内容，原样存进 `.local/raw/s4/`（不进 git，原文带实例信息）。
2. `python3 scripts/sanitize_export.py .local/raw/s4/<NN>.final.get_workflow_details.json workflows/<导出文件>`
3. `git status --short workflows/`：没有输出，写出的文件和已提交的逐字节相同。
4. 再用 `evidence/S4/freeze_compare.py` 把同一份原始内容脱敏到临时目录，和导出逐字节比（01 见 `freeze_check.md` 第 2 节，02 见下面第 3 节）。
5. 在导出上跑检查：`check_scorer.py`（`scorer_check.md`）、`check_prompt.py`、`check_segments.py`、`check_data.py`（`acceptance.md`）、红线自检（`redlines.md`）。

两份导出的来历：

- `01 Triage & Draft`：最后一次改是 W10（22:09:31，`Test Settings` 改回默认值）。导出在调优定稿时生成并提交（提交 `974770e`），和第 0 步的导出只差系统提示词（`failures.md`）。之后第 2 轮之前、第 3 轮之前、第 3 轮之后取的快照脱敏后都和它逐字节相同（`freeze_check.md`）。
- `02 Test Scorer`：最后一次改是 W8（21:35:00，加重置入口和便签），第 1 轮之前定稿并提交（提交 `a8071ef`），之后没改过。

## 2. 脱敏脚本的输出

`01 Triage & Draft`（第 2 步的原文）：

```
节点数：原始 26，脱敏后 26
节点名一致：是
  - Run Triage
  - Triage Agent
  - Claude Model
  - lookup_order
  - search_faq
  - Triage Output
  - Test Settings
  - Read Pending Emails
  - Select Emails
  - Next Email
  - Pre-check
  - Pre-check OK?
  - Agent Result
  - Agent Error Result
  - Pre-check Result
  - Triage Result
  - Write Draft
  - Write Log
  - Mark Processed
  - Note Input 1
  - Note Core
  - Note Output
  - Note Log
  - Note Input 2
  - All Done
  - Start Run
已写入 workflows/01_triage_and_draft.json
exit=0
```

`02 Test Scorer`（第 2 步的原文）：

```
节点数：原始 17，脱敏后 17
节点名一致：是
  - Run Scorer
  - Scorer Settings
  - Check Run Id
  - Read Expected
  - Read Drafts
  - Read Run Log
  - Score Batch
  - Write Results
  - Summary
  - Reset Demo Data?
  - Reset Inbox
  - Delete All Drafts
  - Delete All Run Log Rows
  - Delete All Test Results
  - Note Entries
  - Note Reset
  - Note Scoring
已写入 workflows/02_test_scorer.json
exit=0
```

## 3. `02 Test Scorer` 再比一次

命令：`python3 evidence/S4/freeze_compare.py workflows/02_test_scorer.json .local/raw/s4/02.final.get_workflow_details.json ; echo "exit=$?"`

```
export: workflows/02_test_scorer.json sha256 7e4e2ff3533da0394b9823572ceb5bdaa3ff7eddac49eb91d10f98de336bed60
| snapshot | active | sanitize exit | sha256 of sanitized | identical to export |
|---|---|---|---|---|
| 02.final.get_workflow_details.json | False | 0 | 7e4e2ff3533da0394b9823572ceb5bdaa3ff7eddac49eb91d10f98de336bed60 | yes |
OK
exit=0
```

## 4. `02 Test Scorer` 的节点对照表

n8n 里取回的内容（17 个节点）和导出文件一致，顺序也一样。类型和版本取自导出文件。

| # | 节点名 | 类型 | 版本 | 做什么 |
|---|---|---|---|---|
| 1 | Run Scorer | `n8n-nodes-base.manualTrigger` | 1 | 唯一的触发（手动） |
| 2 | Scorer Settings | `n8n-nodes-base.set` | 3.4 | 两个参数：`run_id`（评哪一批，导出时空）、`reset_demo_data`（导出时 `false`） |
| 3 | Check Run Id | `n8n-nodes-base.code` | 2 | 批次号空就报错停下 |
| 4 | Read Expected | `n8n-nodes-base.dataTable` | 1.1 | 读 `demo_expected`（只读） |
| 5 | Read Drafts | `n8n-nodes-base.dataTable` | 1.1 | 按批次号读 `demo_drafts`（只读） |
| 6 | Read Run Log | `n8n-nodes-base.dataTable` | 1.1 | 按批次号读 `demo_run_log` 里 `event` 是 `triage` 的行（只读） |
| 7 | Score Batch | `n8n-nodes-base.code` | 2 | `scripts/scoring.js` 的 PURE FUNCTIONS 部分原样加外壳，每封一行结果 |
| 8 | Write Results | `n8n-nodes-base.dataTable` | 1.1 | `demo_test_results` 加行 |
| 9 | Summary | `n8n-nodes-base.code` | 2 | 汇总这一批的通过数，不写表 |
| 10 | Reset Demo Data? | `n8n-nodes-base.if` | 2.2 | `reset_demo_data` 是 `true` 走重置，`false` 走评分 |
| 11 | Reset Inbox | `n8n-nodes-base.dataTable` | 1.1 | 重置：`demo_inbox` 全部行 `status` 改 `pending`、`run_id` 改空 |
| 12 | Delete All Drafts | `n8n-nodes-base.dataTable` | 1.1 | 重置：删 `demo_drafts` 全部行 |
| 13 | Delete All Run Log Rows | `n8n-nodes-base.dataTable` | 1.1 | 重置：删 `demo_run_log` 全部行 |
| 14 | Delete All Test Results | `n8n-nodes-base.dataTable` | 1.1 | 重置：删 `demo_test_results` 全部行 |
| 15 | Note Entries | `n8n-nodes-base.stickyNote` | 1 | 便签：两个入口各做什么 |
| 16 | Note Reset | `n8n-nodes-base.stickyNote` | 1 | 便签（红色）：重置清哪三张表、收件表改回什么 |
| 17 | Note Scoring | `n8n-nodes-base.stickyNote` | 1 | 便签：评分读哪几张表、写哪一张、不调模型 |

连线：`Run Scorer` → `Scorer Settings` → `Reset Demo Data?`；false 输出 → `Check Run Id` → `Read Expected` → `Read Drafts` → `Read Run Log` → `Score Batch` → `Write Results` → `Summary`；true 输出 → 四个重置节点。没有模型节点，没有能对外发消息的节点（`scorer_check.md`、`redlines.md`）。
