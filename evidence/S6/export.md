# S6（第一段）导出说明

> 2026-12-14 补记：这份写完以后，`01 Triage & Draft` 和 `02 Test Scorer` 又经连接器改过一次布局（只动节点位置和便签的高度，D-028），两份都重新导出了；`01`、`02` 现在的导出见 `layout.md`（改布局前后的差异逐条在那里）。下面的正文没改，说的是改布局之前。

**结论：`workflows/` 下四份导出都是 n8n 里现在的版本。**（D-024 返工之后又核了一遍，见第 4 节：没有重新导出，四份仍然逐字节相同。）（第二段（下）又核了一遍，见第 5 节：`01` 被界面保存过，2026-12-14 重新导出了 `01`，现在的 sha256 是 `8d550c85c1e845fe21311f6c203e4977376bfb2ed5e0607f2e5153dfa5ecf2b4`，下表 `01` 那一行是第一段交付时的；`02`、`03`、`99` 没动。） 本阶段只重新导出了 `workflows/02_test_scorer.json`（第 0 步改了一句便签）；`01`、`03`、`99` 三份没动。第一段交付时，用每个工作流当时最后一次取回的原始内容重跑脱敏脚本，四份都和仓库文件逐字节相同（第 2 节）；D-024 返工动手前后四个工作流又各取了一次，做完之后那一次（`*.d024_end`，2026-12-12 18:06:30–18:06:32）是现在最后一次取回的，脱敏后也都逐字节相同（第 4 节）。两次的原始内容里，四个工作流的 `active` 都是 `false`，发布状态都是 `not_published`，`activeVersionId` 都为空：都没有发布（第 3 节）。四份导出的 `pinData` 都是 `{}`。

| 导出 | 节点 | sha256 | 第一段交付时最后一次取回的原始内容（`.local/raw/s6/`，不进 git；返工时又取的见第 4 节） |
|---|---|---|---|
| `workflows/01_triage_and_draft.json` | 26（21 个功能节点、5 张便签） | `8041406e93b73739de32ff60707b598a963547318e0035a7d5df739cd59c2ab6` | `01.retest_after.get_workflow_details.json`（11:11:52 取，评分之后） |
| `workflows/02_test_scorer.json` | 17（14 个功能节点、3 张便签） | `4f9c31c43809b8c3126d7475be140fbc7233251c7ec065f77f2282aee44c81a6` | `02.retest_after.get_workflow_details.json`（11:11:53 取，评分之后） |
| `workflows/03_draft_review.json` | 18（17 个功能节点、1 张便签） | `66fe6bdc8652e5014097ab98b9407932bbdbfe52a23f0938bdfdf70ead5377e1` | `03.s6_start.get_workflow_details.json`（11:06:28 取，第一段只读这一次；D-024 返工又读了 2 次，第 4 节） |
| `workflows/99_spike.json` | 5（5 个功能节点、0 张便签） | `550e7c487eeb2c8ae2152990f17079338f7e584f48257e6f7af1c168a1e85c8e` | `99.s6_start.get_workflow_details.json`（11:06:29 取，第一段只读这一次；D-024 返工又读了 2 次，第 4 节） |

时间是 2026-12-12 的 UTC 时间（`n8n_writes.md`）。节点数取自脱敏脚本的输出（第 2 节），功能节点和便签的分法同 `evidence/S5/export.md`。

## 1. 各份导出走了哪几步

- `02 Test Scorer`：第 0 步。W1 `update_workflow` 改便签 `Note Scoring` 的一句 → `get_workflow_details` 取回（`02.s6_step0`）→ `python3 scripts/sanitize_export.py .local/raw/s6/02.s6_step0.get_workflow_details.json workflows/02_test_scorer.json` → `python3 scripts/check_scorer.py` 退出 0 → `evidence/S4/diff_exports.py` 比改前改后，只差这张便签的 `content`。步骤和输出原文在 `step0.md` 第 3 到 5 节，导出随第 0 步的提交（`0ce0903`）进了仓库。复测之前（`02.retest_before`）和两次评分之后（`02.retest_after`）各取一次，脱敏后都和这份导出逐字节相同（`freeze_check.md`）。
- `01 Triage & Draft`：第一段不动导出（简报第 2 节）。开工时（`01.s6_start`）、复测之前（`01.retest_before`）、两次评分之后（`01.retest_after`）各取一次，脱敏后都和导出逐字节相同（`step0.md` 第 1 节、`freeze_check.md`）。
- `03 Draft Review`、`99 Spike`：第一段开工时各只读一次，脱敏后和导出逐字节相同，按简报第 3 节第 1 点不重新导出（`step0.md` 第 1 节）。D-024 返工动手前后又各读了一次（`*.d024_start`、`*.d024_end`），脱敏后仍和导出逐字节相同（第 4 节）。

## 2. 脱敏脚本的输出（第一段交付时最后一次取回的原始内容）

命令（`<tmp>` 是 `mktemp -d` 建的系统临时目录，四份各跑一次）：

```
python3 scripts/sanitize_export.py .local/raw/s6/<原始内容> <tmp>/<导出文件名> ; echo "exit=$?"
cmp <tmp>/<导出文件名> workflows/<导出文件名> && echo "cmp: identical"
```

输出原文：

```
== 01.retest_after -> 01_triage_and_draft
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
已写入 <tmp>/01_triage_and_draft.json
exit=0
cmp: identical
== 02.retest_after -> 02_test_scorer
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
已写入 <tmp>/02_test_scorer.json
exit=0
cmp: identical
== 03.s6_start -> 03_draft_review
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
已写入 <tmp>/03_draft_review.json
exit=0
cmp: identical
== 99.s6_start -> 99_spike
节点数：原始 5，脱敏后 5
节点名一致：是
  - Start Spike
  - Spike Agent
  - Claude Model
  - Look Up Order
  - Probe Agent Output
已写入 <tmp>/99_spike.json
exit=0
cmp: identical
```

## 3. 第一段交付时最后一次取回的原始内容里的发布状态

| 工作流 | 原始内容 | `active` | `publicationStatus.status` | `activeVersionId` | `updatedAt` |
|---|---|---|---|---|---|
| `01 Triage & Draft` | `01.retest_after` | `false` | `not_published` | 空 | 2026-12-11T22:09:31Z |
| `02 Test Scorer` | `02.retest_after` | `false` | `not_published` | 空 | 2026-12-12T11:07:11Z（W1 写便签的时间） |
| `03 Draft Review` | `03.s6_start` | `false` | `not_published` | 空 | 2026-12-12T01:46:20Z |
| `99 Spike` | `99.s6_start` | `false` | `not_published` | 空 | 2026-12-12T01:11:50Z |

`01` 的更新时间在复测前后都没变：执行工作流不改工作流本身。`03`、`99` 这两行是第一段开工时读的：第一段只读了这一次（简报第 3 节第 1 点"各只读取一次"），也没有对它们做任何写操作或执行（`n8n_writes.md` 第 1 节）。D-024 返工动手前后又各读了一次，还是没有写操作或执行，`updatedAt` 没变（第 4 节、`n8n_writes.md` 第 3 节）。

## 4. D-024 返工（2026-12-12 18:01 到 18:12）

这次没有改任何工作流，`workflows/` 下四份导出一个字节没动（sha256 同上表）。四个工作流都是按表名找表的（导出里 `dataTableId` 的 `mode` 是 `name`），`demo_expected` 换成新表不用改工作流。

动手之前（18:01:39–18:01:40，`*.d024_start…`）和做完之后（18:06:30–18:06:32，`*.d024_end…`）各取一次，脱敏后都和导出逐字节相同。下面是做完之后那一次的输出原文（`<tmp>` 是本会话的临时目录；每份的节点名清单略去，四份都是"节点名一致：是"）：

```
== 01.d024_end -> 01_triage_and_draft
节点数：原始 26，脱敏后 26
节点名一致：是
已写入 <tmp>/01_triage_and_draft.json
exit=0
cmp: identical
== 02.d024_end -> 02_test_scorer
节点数：原始 17，脱敏后 17
节点名一致：是
已写入 <tmp>/02_test_scorer.json
exit=0
cmp: identical
== 03.d024_end -> 03_draft_review
节点数：原始 18，脱敏后 18
节点名一致：是
已写入 <tmp>/03_draft_review.json
exit=0
cmp: identical
== 99.d024_end -> 99_spike
节点数：原始 5，脱敏后 5
节点名一致：是
已写入 <tmp>/99_spike.json
exit=0
cmp: identical
```

做完之后那一次取回的原始内容里，四个工作流的 `active` 都是 `false`，发布状态都是 `not_published`，`activeVersionId` 都为空；`updatedAt` 和动手之前相同（`01` 2026-12-11T22:09:31Z，`02` 2026-12-12T11:07:11Z，就是第 0 步 W1 那次，`03` 2026-12-12T01:46:20Z，`99 Spike` 2026-12-12T01:11:50Z）。

## 5. 第二段（下）（2026-12-14）

用户在界面里打开过工作流之后，四个工作流各读回一次（2026-12-14 09:08:44–09:08:46 UTC，`*.part2b`，`.local/raw/s6/`，不进 git），用这次的原始内容重跑脱敏脚本，四份都退出 0、节点名一致：

| 导出 | 和仓库里的比 | `updatedAt` | 做了什么 | 现在的 sha256 |
|---|---|---|---|---|
| `workflows/01_triage_and_draft.json` | 不同 | 2026-12-14T01:38:17Z | 重新导出（用这次的脱敏输出覆盖），差异 52 处，只有三类，逐条在 `reexport.md` 第 2 节 | `8d550c85c1e845fe21311f6c203e4977376bfb2ed5e0607f2e5153dfa5ecf2b4` |
| `workflows/02_test_scorer.json` | 逐字节相同 | 2026-12-12T11:07:11Z | 没动 | 同上表 |
| `workflows/03_draft_review.json` | 逐字节相同 | 2026-12-12T01:46:20Z | 没动 | 同上表 |
| `workflows/99_spike.json` | 逐字节相同 | 2026-12-12T01:11:50Z | 没动 | 同上表 |

四个工作流的 `active` 都是 `false`，发布状态都是 `not_published`。新的 `01` 导出再脱敏一次和自己逐字节相同。读回的命令输出、差异清单、去掉的参数的默认值出处都在 `reexport.md`。
