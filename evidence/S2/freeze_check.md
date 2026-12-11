# 定稿检查：验收的 5 次执行用的是同一版

结论：验收的 5 次执行（#9 到 #13）用的是同一版工作流。第一份快照是验收前取的，第二份是验收后取的。两份脱敏后只有 `Sample Email` 节点里六个字段的值不同，别的一个字节都没变。两份之间对 n8n 的写操作只有 W10 到 W13 四次，每次只改这个节点的六个值。每次换完邮件都读回来和 `data/demo_inbox.csv` 逐字段比过，六个字段全部相同。

## 1. 两份快照

两份都是 `get_workflow_details` 取回的完整内容，原样存在 `.local/raw/`（不进 git，原文带实例信息）：

| 快照 | 文件名 | 什么时候取的 | 当时 `Sample Email` 里是哪封 |
|---|---|---|---|
| 第一份 | `01_triage_and_draft.s2_snapshot1.get_workflow_details.json` | W9（换到 E-004）之后、#9（第 1 次验收）之前 | E-004 |
| 第二份 | `01_triage_and_draft.s2_snapshot2.get_workflow_details.json` | #13（第 5 次验收）之后 | E-001 |

第二份就是导出用的那份（见 `export.md`）。提示词是 v3 定稿以后才取的第一份快照：v3 在 W7 写进去，W8 和 W9 只换邮件（见 `n8n_writes.md`）。

## 2. 脚本比对

两份都先用 `scripts/sanitize_export.py` 脱敏，再用一个临时脚本比：节点按名字配对（不按列表顺序），逐个 JSON 路径比值，列出所有不同的路径。最后一行列出 `Sample Email` 那六个值以外还有哪些路径不同。第二份的脱敏结果和 `workflows/01_triage_and_draft.json` 逐字节相同（`cmp` 无输出）。

脱敏后两份比对的输出（原文）：

```
differing paths: 6
  /nodes/Sample Email/parameters/assignments/assignments/0/value
    A: "E-004"
    B: "E-001"
  /nodes/Sample Email/parameters/assignments/assignments/1/value
    A: "jonas.feldkamp@example.org"
    B: "mara.velloway@example.com"
  /nodes/Sample Email/parameters/assignments/assignments/2/value
    A: "Jonas Feldkamp"
    B: "Mara Velloway"
  /nodes/Sample Email/parameters/assignments/assignments/3/value
    A: "Order status ORD-10999"
    B: "Where is my order ORD-10412?"
  /nodes/Sample Email/parameters/assignments/assignments/4/value
    A: "Hi,\n\nCould you check the status of my order ORD-10999? I placed it ...
    B: "Hi,\n\nI ordered a linen throw blanket last weekend (order ORD-10412)...
  /nodes/Sample Email/parameters/assignments/assignments/5/value
    A: "2026-12-10T08:09:00Z"
    B: "2026-12-10T08:00:00Z"
paths outside Sample Email assignment values: none
```

六个路径依次是 `email_id`、`from_email`、`from_name`、`subject`、`body`、`received_at`（邮件全是假数据）。

用同一个脚本直接比两份**没脱敏**的原文（输出只看路径，值带实例信息不贴），多出两个路径：`/updatedAt` 和 `/versionId`。这两个是 n8n 每次保存自动改的版本号和保存时间，不是工作流内容，脱敏时会去掉。原文里其余部分（两个工具节点（`lookup_order`、`search_faq`）、模型节点、agent 节点的提示词和选项、输出格式、连线、设置）两份完全相同。工具节点只有这两个；`runs.md` 第 4 节里 #11 记的"三次"是调用次数，三次调用里有两次调的是同一个 `search_faq` 节点。

## 3. 两份快照之间的写操作

完整清单在 `n8n_writes.md`。两份快照之间对 n8n 只有这四次写，全是 `update_workflow` 改 `01 Triage & Draft` 的 `Sample Email` 节点，一次换一封，只设这个节点的六个字段：

| 写操作 | 时间（UTC） | 做了什么 | 之后的执行 |
|---|---|---|---|
| W10 | 18:05:55 | `Sample Email` 换成 E-007 | #10 |
| W11 | 18:06:39 | `Sample Email` 换成 E-014 | #11 |
| W12 | 18:07:19 | `Sample Email` 换成 E-017 | #12 |
| W13 | 18:07:59 | `Sample Email` 换成 E-001 | #13 |

W9（换成 E-004）在第一份快照之前，所以第一份快照里已经是 E-004。

第二份快照之后又查了工作流的版本历史：一共 13 个版本，正好对应 W1 到 W13，全部是本会话保存的，没有自动保存，也没有别人改过。

## 4. 每次换邮件后读回的六个字段

每次换完邮件，都用 `get_workflow_details` 把工作流读回来。读回的 `Sample Email` 节点存进 `.local/raw/`：E-004 用第一份快照；E-007、E-014、E-017、E-001 各存一份只含这个节点的摘录（另记了版本号和保存时间）；E-001 在第二份快照里又比了一次。比对用临时脚本：从读回内容里取六个字段，和 `data/demo_inbox.csv` 里同一封的那一行逐字段比，要求完全相同（包括正文里的换行）。

| 换成哪封 | 读回的文件（都在 `.local/raw/`） | email_id | from_email | from_name | subject | body | received_at | 结果 |
|---|---|---|---|---|---|---|---|---|
| E-004（W9） | `01_triage_and_draft.s2_snapshot1.get_workflow_details.json` | 相同 | 相同 | 相同 | 相同 | 相同 | 相同 | 6 个都相同 |
| E-007（W10） | `01_triage_and_draft.s2_readback_E-007.sample_email.json` | 相同 | 相同 | 相同 | 相同 | 相同 | 相同 | 6 个都相同 |
| E-014（W11） | `01_triage_and_draft.s2_readback_E-014.sample_email.json` | 相同 | 相同 | 相同 | 相同 | 相同 | 相同 | 6 个都相同 |
| E-017（W12） | `01_triage_and_draft.s2_readback_E-017.sample_email.json` | 相同 | 相同 | 相同 | 相同 | 相同 | 相同 | 6 个都相同 |
| E-001（W13） | `01_triage_and_draft.s2_readback_E-001.sample_email.json` | 相同 | 相同 | 相同 | 相同 | 相同 | 相同 | 6 个都相同 |
| E-001（第二份快照） | `01_triage_and_draft.s2_snapshot2.get_workflow_details.json` | 相同 | 相同 | 相同 | 相同 | 相同 | 相同 | 6 个都相同 |

写证据时用同一个脚本把这六份重跑了一遍，结果相同（每份都输出 `ALL 6 EQUAL`，退出 0）。

另外，验收的每次执行（#9 到 #13）之后，我都看了执行记录里 `Sample Email` 节点的输出：六个字段和 CSV 里当次那封相同。这一项当时记在会话的运行笔记里，执行记录原文不存档（带实例信息）。agent 查的订单号和输出内容也都对得上当次那封（见 `runs.md` 第 4 节）。

## 5. 有一处说明

W10 到 W13 每次读回之后，我只把 `Sample Email` 节点存成摘录，工作流其他部分当时是看过一遍、没有存档。这四次写操作只设了 `Sample Email` 的参数；第二份快照证明验收结束时其他部分和第一份完全相同；版本历史证明中间没有别的保存。所以验收期间其他部分没变过。这一条是从这三件事推出来的，不是逐次存档对比的结果。
