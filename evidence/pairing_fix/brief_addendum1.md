# pairing_fix 简报补充 1（监工 2027-01-01 13:09 UTC）

执行者跑完 R1 到 R7 以后问了两件事。这里是监工定的，定完才答复。两件都是简报自己的疏漏：第 2 节和第 7 节第 1 点照抄了另一个对话的说法，没有核；第 7 节第 4 点写了"合同别的地方不动"，和第 0 节第 5 条打架（监工搜合同的时候只看了每行开头，漏了第 1 节那三句）。

## 1. 原来的问题怎么写（改简报第 7 节第 1 点的第一条）

照 R1 的记录写，不照简报第 2 节转述的那段话写。执行者报的事实是：

- 四个节点原来都用 `.item`。
- R1 里只有 `Agent Result` 对 `Pre-check` 的那一处取错了：哪一封取成了哪一封，逐封照记录写。
- `Write Log`、`Mark Processed` 对 `Triage Result` 的那 11 处，在 R1 里取到的是本轮的结果；它们只是把 `Agent Result` 写错的 `email_id` 带了下去。
  〔监工更正，2027-01-01，审查第 1 轮 P0-1：这一条说宽了，原句留着不删，以下面为准。记录能确认的是：`Write Log` 四轮取到的都是本轮的 `Triage Result`（每一轮它写下的 reason 都是本轮那封的）；`Mark Processed` 第 1、2、4 轮更新到的行，是本轮 `Triage Result` 里的编号（Z-1、Z-2、Z-3）。第 3 轮，本轮和上一轮的 `Triage Result` 编号都是 Z-2，这一轮没有更新到任何行，从结果分不出它读的是哪一轮。〕
- `Agent Error Result` 在所有执行里都没有跑过。

要求：

1. README 的新条目、合同新加的一节、`acceptance.md` 都照上面四点写，后果只写 R1 看到的。每一句在 `readme_changes.md` 里指到 R1 的哪份文件、哪一行。
2. 四个节点为什么都改：用户的任务书定的是 13 处都改。README 里不要写成"这 13 处都出过错"，也不要写成"另外 12 处不会出错"：写在 R1 里看到了什么、没看到什么。
3. "后面有一封用过工具"这个条件照实写：R1 里后面三封都用了工具；后面的邮件都不用工具的批次没有试过。不为这个加跑。
4. `acceptance.md` 的"没测到"加两条：`Agent Error Result` 那一处改动，修之前、修之后都没有被任何一次执行跑到；后面的邮件都不用工具的批次没有试过。README 的新条目里也写一句 `Agent Error Result` 没有被这些测试跑到。

## 2. 合同第 1 节的三句（改简报第 7 节第 4 点的"合同别的地方不动"和第 8 节第 6 点的名单）

选 (a)：`docs/contract.md` 第 1 节那一段里的三句做最小改动，别的字不动，第 7 行（各节的状态）不动。

1. "the log node reads it through n8n's item link (paired item) back to `Triage Result`"：改成它现在实际怎么读（`Triage Result` 最近一次运行的第一项），并写明这靠的是循环每轮只带一封邮件。"每轮一封"的依据用执行记录里各节点每次运行的项数，写进 `readme_changes.md`。
2. "… and keep the item link back to `Triage Result`, because the log node (and the input segment's last step) look up each email's result through it."：删掉 "and keep the item link back to `Triage Result`" 和 "because …" 那半句，前半句 "has to consume the Triage result" 留着。
3. "With `Start Run` kept and the item link kept, …"：删掉 "and the item link kept"。

连带：

- 这三句的原句、新句、依据记进 `readme_changes.md`。
- 合同全文再搜一遍讲 item link、paired item、日志段和输入段怎样找到"当前这封"的句子；还有别的，照同样的办法做最小改动，并在报告里逐句列出来。没有就写没有。
- `python3 scripts/check_data.py` 仍要退出 0（它逐字核对清单引用的合同原文）。退出码变了，停下来问。
- 那一段最后一句说每张便签写了要换哪些节点，仍然成立；便签里讲 item link 的几句这次不改（简报第 3 节），README 的新条目照实写。

别的都照原简报。
