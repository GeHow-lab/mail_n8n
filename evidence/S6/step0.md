# S6 第 0 步：看现状，改便签，重新导出

时间按 UTC，2026-12-12。对象用名字指代，不写 ID。连接器读回的原始内容存在本机 `.local/raw/s6/`（不进 git）。对 n8n 的每一个写操作和读操作在 `n8n_writes.md`。

结论：四个工作流只读取一次，脱敏后和仓库里的四份导出逐字节相同，`active` 都是 `false`；`demo_drafts`、`demo_run_log` 的行和 S5 的 T2 一格不差（用户没有在界面里试过表单）。`02 Test Scorer` 只改了便签 `Note Scoring` 里的一句，别的节点一个字没动；取回、脱敏、导出，`check_scorer.py` 退出 0；改前改后导出的差异只有这张便签的 `content`。`03 Draft Review`、`99 Spike` 的导出不用更新，`01 Triage & Draft` 的导出没动。没有执行任何工作流。

## 1. 四个工作流只读比对（简报第 3 节第 1 点）

各用 `get_workflow_details` 取一次（存成 `<NN>.s6_start.get_workflow_details.json`），用 `scripts/sanitize_export.py` 脱敏到临时目录，和 `workflows/` 里的同名文件用 `cmp` 比：

| 工作流 | 脱敏退出码 | `cmp` 退出码 | 原始内容里的 `active` | 发布状态 | 原始内容里的更新时间 |
|---|---|---|---|---|---|
| `01 Triage & Draft` | 0 | 0（逐字节相同） | false | `not_published` | 2026-12-11T22:09:31Z |
| `02 Test Scorer` | 0 | 0（逐字节相同） | false | `not_published` | 2026-12-12T01:37:24Z |
| `03 Draft Review` | 0 | 0（逐字节相同） | false | `not_published` | 2026-12-12T01:46:20Z |
| `99 Spike` | 0 | 0（逐字节相同） | false | `not_published` | 2026-12-12T01:11:50Z |

`01`、`02` 和导出相同，复测可以跑在它们上面。`03`、`99` 相同，按简报不重新导出、不跑 `diff_exports.py`。更新时间都早于 S6 开工，S5 之后没有人在界面里打开过这四个工作流（打开会触发自动保存、改更新时间）。

## 2. `demo_drafts`、`demo_run_log` 和 S5 的 T2 比（简报第 3 节第 2 点）

只读取两张表的全部行（`get_data_table_rows`，各一次，`count` 等于返回的行数，没有截断），原样存成 `.local/raw/s6/start.demo_drafts.json`、`start.demo_run_log.json`。`python3 evidence/S6/make_rows_start.py ; echo "exit=$?"` 去掉系统列 `id`、`createdAt`、`updatedAt`，写成 `rows_start.json`（形状同 `evidence/S5/rows/t2.json`），再和 T2 逐格比（草稿按 `draft_id` 配对，日志按位置配对）。输出原文：

```
rows: demo_drafts 20 (T2 20), demo_run_log 24 (T2 24)
differences from evidence/S5/rows/t2.json: 0
exit=0
```

是简报预计的第一种情况：一格不差。用户还没有在界面里试过表单（`E-007` 仍是 `pending_approval`，`demo_run_log` 仍是 24 行）。

## 3. 改了哪一句（简报第 3 节第 3 点）

一次 `update_workflow`，一个 `setNodeParameter`（节点 `Note Scoring`，路径 `/content`），`versionName`、`versionDescription` 没填（`n8n_writes.md` 的 W1）。便签的位置、宽高、颜色和别的文字都没动。新的全文先由脚本从取回的原文里只替换这一句生成，写进 n8n 后取回，和生成的全文逐字相同。

改之前：

```text
`scored_at` is precise to the second, so leave at least one second between two scorings of the same run; otherwise their rows get the same `scored_at` and cannot be told apart.
```

改之后：

```text
`scored_at` is precise to the second: if two scorings of the same run start within the same second, their rows get the same `scored_at` and cannot be told apart, so leave at least one second between two scorings of the same run.
```

意思照 `docs/contract.md` 5.7（"if two scorings of the same run start within the same second, both sets of rows have the same `run_id` and `scored_at` and cannot be told apart, so leave at least one second between two scorings of the same run"）。

## 4. 取回、脱敏、检查（简报第 3 节第 4 点）

改完取回（存成 `02.s6_step0.get_workflow_details.json`），然后：

```
python3 scripts/sanitize_export.py .local/raw/s6/02.s6_step0.get_workflow_details.json workflows/02_test_scorer.json
```

脱敏脚本退出 0，输出：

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
```

同一份原文重跑一次写到临时目录，和仓库文件 `cmp` 逐字节相同。导出的 sha256：`4f9c31c43809b8c3126d7475be140fbc7233251c7ec065f77f2282aee44c81a6`。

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

## 5. 改前改后导出的差异

改之前取 `s6` 分支起点上的导出（`git show HEAD:workflows/02_test_scorer.json`，即第 1 节逐字节核对过的那一份）。`python3 evidence/S4/diff_exports.py <改之前> workflows/02_test_scorer.json` 的输出（便签全文略，只留路径；改的那一句见第 3 节）：

```
differences: 1
- /nodes/Note Scoring/parameters/content
```

差异只在这一张便签的文字里，别的节点、连线、设置都相同。

## 6. 没做的

- `03 Draft Review`、`99 Spike` 和导出相同，没有重新导出。`01 Triage & Draft` 的导出第一段不动。
- 版本名、版本说明没填（HANDOFF 的 Q4 还在等用户定）。
