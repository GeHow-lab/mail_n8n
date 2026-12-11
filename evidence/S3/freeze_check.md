# 定稿检查：A 到 F 用的是同一版

结论：验收的 A 到 F（#22 到 #29，含作废的 #28）跑在同一版工作流上。第一份快照是定稿后、A 之前取的，第二份是 F2 之后把 `Test Settings` 改回默认值再取的（就是导出用的那份）。两份脱敏后只差 `Test Settings` 的一个参数值（`only_email_ids`：A 的名单和默认的空值），别的一个字节都没变。两次取回之间对 n8n 的写操作只有 W24 到 W29 六次，每次只用 `setNodeParameter` 改 `Test Settings` 的参数值。

## 1. 两份快照

两份都是 `get_workflow_details` 取回的完整内容，原样存在本机 `.local/raw/`（不进 git，原文带实例信息）：

| 快照 | 文件名 | 什么时候取的 | 当时 `Test Settings`（only / tool / model） |
|---|---|---|---|
| 第一份 | `01_triage_and_draft.s3_snapshot1.get_workflow_details.json` | W23（定稿，设成 A 的名单）之后、#22（A）之前 | E-005,E-006,E-011,E-013,E-016 / E-020 / 空 |
| 第二份 | `01_triage_and_draft.s3_snapshot2.get_workflow_details.json` | #29（F2）之后、W29（改回默认值）之后 | 空 / E-020 / 空 |

第二份就是导出用的那份（`export.md`）。两份取回时 n8n 返回的发布状态都是 `not_published`、`active` 是 false。

## 2. 脚本比对

`freeze_diff.py`（本目录）按节点名配对（不按列表顺序），逐个 JSON 路径比值，列出所有不同的路径，最后一行列出 `Test Settings` 参数以外还有哪些路径不同。

两份脱敏后的比对（第一份脱敏到临时目录，第二份就是 `workflows/01_triage_and_draft.json`），输出原文：

```
differing paths: 1
  /nodes/Test Settings/parameters/assignments/assignments/0/value
    A: "E-005,E-006,E-011,E-013,E-016"
    B: ""
paths outside Test Settings parameters: none
```

两份没脱敏的原文直接比（只看路径，值带实例信息不贴）：

```
differing paths: 3
  /updatedAt
  /versionId
  /nodes/Test Settings/parameters/assignments/assignments/0/value
paths outside Test Settings parameters: /updatedAt, /versionId
```

`versionId`、`updatedAt` 是 n8n 每次保存自动改的版本号和保存时间，不是工作流内容，脱敏时会去掉。

## 3. 两份快照之间的写操作

取自工作流的版本历史（每次保存一个版本，时间是保存时间，UTC）。29 个 S3 版本都是经连接器保存的，没有自动保存（`autosaved` 全是 false），中间没有别人改过。

| 编号 | 时间 | 改了什么 | 之后跑的 |
|---|---|---|---|
| W24 | 20:21:54 | `Test Settings`：only_email_ids 改成 E-002,E-008,E-020 | #24（C） |
| W25 | 20:23:05 | `Test Settings`：only_email_ids 改成 E-003,E-009；model_fault_email_ids 改成 E-003 | #25（D） |
| W26 | 20:23:39 | `Test Settings`：only_email_ids 改成 E-010；model_fault_email_ids 改回空 | #26（E1） |
| W27 | 20:24:06 | `Test Settings`：only_email_ids 改成 E-012 | #27（E2） |
| W28 | 20:24:38 | `Test Settings`：only_email_ids 改成 E-901,E-902 | #28（F，作废）、#29（F2） |
| W29 | 20:27:19 | `Test Settings`：改回导出默认值（only 空、tool E-020、model 空） | 不再执行 |

A（#22）和 B（#23）之间没有写操作（B 用的就是 A 的设置）。完整的写操作清单在 `n8n_writes.md`。

固定数据（E 的 `Triage Agent` 输出、F 的两封邮件）是 `test_workflow` 调用时带的，只在那一次执行里用，没有存进工作流：两份快照里都没有固定数据，导出的 `pinData` 是空的。
