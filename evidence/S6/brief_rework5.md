# S6 第 5 次返工：审查第 8 轮的两条（都是监工定的话出的错），只改字

> 监工写，2026-12-15。接 `evidence/S6/brief_part2e_addendum2.md`（你交付的 `2ffe4d5`）。护栏不变：连接器一次都不调，不调模型，只改字。`workflows/`、`docs/`、`scripts/`、`data/`、`prompts/` 不动。

## 0. 结论先说

审查第 8 轮（`reviews/S6_r8.md`，提交 `8ec47af`）不通过：P0 1、P1 1。**两条都归监工**：出错的话都是监工定的，你照抄没有错。导出文件没有问题，审查者和监工都复核过：读回的内容过脱敏脚本以后和仓库文件逐字节相同。要你做的是把监工定错的话换掉。

1. **P0**：README "More limits" 最后一条的最后一句，说连接器读回的 `03 Draft Review` 和仓库文件 byte for byte 相同，漏了"过脱敏脚本以后"。原始读回和仓库文件并不相同。证据里同样的简写也要把口径补上。
2. **P1**：证据里写"副本建在哪个文件夹……仍然只有用户的话"，可是用户没有说过这句话。

监工的核实在 `evidence/S6/supervisor_check.md` 第 37 节。

## 1. 事实

### 1.1 读回和导出（出处：`supervisor_check.md` 第 37.2 节）

- 四个工作流，连接器读回的原始内容和 `workflows/` 里的文件都不相同（文件 `cmp` 不同；读回里的工作流对象按 JSON 对象比也不相等）。
- 过 `scripts/sanitize_export.py`（带 `--ids`）以后，四份都和仓库文件逐字节相同。
- 脱敏之前差的只有这几类：只在读回里的 16 个顶层字段（`id`、`versionId`、`activeVersionId`、`activeVersion`、`parentFolderId`、`publicationStatus`、`isArchived`、`scopes`、`canExecute`、`createdAt`、`updatedAt`、`meta`、`tags`、`nodeGroups`、`nodeCount`、`triggerCount`）；只在导出里的 `pinData`（脚本写的空对象）；设置里的 `availableInMCP`（读回里是 true，导出里照 D-008 去掉了）；节点 `id` 的值（导出里换成由节点名算出的固定值）；`03` 另有 2 个节点带 `webhookId`。别的 0 处。
- `03 Draft Review` 用的那一次读回，是你 2026-12-14 22:20:17 到 22:20:19 UTC 读的（`layout.md` 第 2 节）。监工 2026-12-15 05:20 到 05:21 UTC 之间只读看到它的更新时间还是 2026-12-12T01:46:20.004Z（`supervisor_check.md` 第 36.2 节）。

### 1.2 改布局之后的两个副本建在哪个文件夹（出处：`supervisor_check.md` 第 37.5 节）

- 步骤（`user_steps.md` "第三次"第 5 步）写的是进 `S6 import drill` 文件夹再导入。
- 用户做完以后说的话里，提到的文件夹是本机放下载文件的那个；没有说副本建在 n8n 的哪个文件夹。5 张截图都是画布，没有截到文件夹。没有人读过副本和那个文件夹。
- 所以"副本建在哪个文件夹……仍然只有用户的话"是错的。这句话出自监工的 `brief_part2e_addendum1.md` 第 1 节。
- 监工已经在对话里问了用户。**用户的回答和监工的结论只记在 `supervisor_check.md` 第 37.5 节**。你的证据里不写用户答了什么，只写当时的事实并指向那一节；这样不管用户怎么答，你写的都不会过时。

## 2. README：换一句（照抄）

位置：`## Known limitations` 下 "More limits" 的最后一条，就是以 `- **The files of` 开头的那一行。只换这一行的最后一句，别的字一个不动，这一条仍然是一行。

旧的（这一行里正好出现 1 次）：

```
`03 Draft Review` was not saved again: the n8n connector still returns it byte for byte as the file in `workflows/`, last changed on December 12, 2026, before the final full run.
```

新的（三句，接在同一行里，句子之间一个空格）：

```
`03 Draft Review` was not saved again: when it was read through the n8n connector on December 14, 2026, the result, passed through `scripts/sanitize_export.py`, was byte for byte the file in `workflows/`, last changed on December 12, 2026, before the final full run. `scripts/sanitize_export.py` writes the files in `workflows/` from what the connector returns; among other things it leaves out the workflow's ids, dates, version and publication status and the setting `availableInMCP`, and replaces each node id with one computed from the node name. So no file in `workflows/` is byte for byte what the connector returns.
```

每一句的出处（写进 `readme_claims.md`，你照自己的证据核一遍；哪一句你的证据站不住，停下来问监工，不要自己改句子）：

| 句子 | 出处 |
|---|---|
| "`03 Draft Review` was not saved again: when it was read through the n8n connector on December 14, 2026, the result, passed through `scripts/sanitize_export.py`, was byte for byte the file in `workflows/`, last changed on December 12, 2026, before the final full run." | `layout.md` 第 2 节：2026-12-14 22:20:17 到 22:20:19 UTC 读回，脱敏后和导出 `cmp` 相同；更新时间 2026-12-12T01:46:20.004Z，早于最终复测。"last changed … before the final full run" 这半句没有变，出处照原来那一行。监工 2026-12-15 用同一份读回重跑了一遍，脱敏前不同、脱敏后逐字节相同（`supervisor_check.md` 第 37.2 节） |
| "`scripts/sanitize_export.py` writes the files in `workflows/` from what the connector returns; among other things it leaves out the workflow's ids, dates, version and publication status and the setting `availableInMCP`, and replaces each node id with one computed from the node name." | `scripts/sanitize_export.py` 开头的说明和代码：顶层只留 `name`、`description`、`nodes`、`connections`、`settings`（`KEEP_TOP`），所以 `id`、`versionId`、`activeVersionId`、`parentFolderId`、`createdAt`、`updatedAt`、`publicationStatus` 等都不在输出里；`DROP_SETTINGS` 里有 `availableInMCP`（DECISIONS D-008）；节点 `id` 换成由节点名算出的 UUID。四份导出都是这个脚本从读回写出来的：`export.md` 第 2 节，`reexport.md`、`layout.md`（重新导出的那几份），`supervisor_check.md` 第 36.2 节（四份都能重新生成，逐字节相同）。"among other things" 是因为脚本还做别的（见它开头的说明），这里不全列 |
| "So no file in `workflows/` is byte for byte what the connector returns." | `supervisor_check.md` 第 37.2 节：四份读回脱敏之前都和仓库文件不相同，差别逐类列了 |

## 3. 证据里跟着改的

### 3.1 README 的检查

- `evidence/S6/check_part2_sentences.py`：查 "More limits" 最后一条的那一项（定稿在 `brief_part2d.md`），先套上第 2 节的替换再比，做法和补充 1 那一次一样；别的项不变。坏样本至少 2 个，各退出 1：README 留着旧句子；新句子里少一个词。
- `readme_claims.md`：第 15 节里旧句子的那一行，换成第 2 节的三行。
- `readme_numbers.md`：README 那一行带数字，这一行跟着换（监工预跑过：只换 README 时 `check_readme.py` 退出 1，报的就是这一行）。
- `readme_check.md`、`redlines.md` 照老规矩重新生成。

### 3.2 口径：`acceptance.md` 加一段

加在 `## S6-5` 一节里（放在这一节开头），照抄；括号里的节号你核对一下，不对就改成对的：

```
**口径（审查第 8 轮以后补，第 5 次返工）**：这份文件和 S6 别的证据里说工作流的读回（快照、取回、"n8n 里存的版本"）和导出"逐字节相同"，都是指：连接器读回的原始内容用 `scripts/sanitize_export.py` 脱敏以后，和 `workflows/` 里的文件 `cmp` 相同（做法在 `export.md` 第 2 节、`retest2/freeze_check.md` 第 2 节、`reexport.md` 第 1 节、`layout.md` 第 2 节）。读回的原始内容本身和仓库文件不相同：它带着脱敏脚本去掉或改写的字段（顶层的 `id`、`versionId`、日期、发布状态等，设置里的 `availableInMCP`（D-008），节点的 `id`、`webhookId`），逐类的数在 `supervisor_check.md` 第 37.2 节。和用户从界面下载的文件比对是监工做的，口径和完整的数在 `supervisor_check.md` 第 37.3、37.4 节。
```

### 3.3 口径：三个文件里的简写补上"脱敏后"

规则：说的是工作流的读回（或快照、取回、存的版本）和导出"逐字节相同"，而那半句里没有"脱敏"的，补上，比如"读回和导出逐字节相同"写成"读回脱敏后和导出逐字节相同"。讲别的东西逐字节相同的（CSV、小结、清单、提示词文件、行抄本）不动。

监工扫到的位置（行号是提交 `8ec47af` 时的）：

- `acceptance.md`：第 19 行（"`02`、`03`、`99` 读回和导出逐字节相同"）、第 22 行（"`03` 读回和导出逐字节相同"）、第 124 行（同第 19 行那半句）、第 126 行（"改之前读回，`01`、`02`、`03` 和导出逐字节相同"）、第 154 行（"`03` 没有再保存过，和导出逐字节相同"）、第 156 行（"三次读回都和旧导出逐字节相同"）、第 180 行（两处："`02`、`03`、`99` 读回和导出逐字节相同"、"改布局之前 `01`、`02`、`03` 读回和导出逐字节相同"）、第 181 行（"执行前快照和导出逐字节相同"）。
- `layout.md`：结论的第 4 条（"`03 Draft Review` 改之前读回，和 `workflows/03_draft_review.json` 逐字节相同"）。第 2 节的表不用动，表上面那句已经写了脱敏。
- `readme_claims.md`：第 165 行（"四个工作流和导出逐字节相同"）、第 341 行、第 346 行。

你自己再用 `grep -n "逐字节" evidence/S6/acceptance.md evidence/S6/layout.md evidence/S6/readme_claims.md` 扫一遍，有漏的照同样的规则补。

别的证据文件（`part2b.md`、`part2d.md`、`part2e.md`、`n8n_writes.md`、`export.md`、`reexport.md`、`freeze_check.md`、`retest2/`、`rescore/`、`step0.md`、各次 `rework*.md`、S0 到 S5 的证据）是当时的工作记录，不逐句改，由 3.2 那一段口径管着。

### 3.4 副本的文件夹：4 处

把"副本建在哪个文件夹"从"只有用户的话"那几串里拿掉，换成事实加指向。

- `acceptance.md` 开头讲收尾的那一条：
  - 旧：`"红色标记打开再关上就没有了"、副本建在哪个文件夹、没有点过 Execute 或 Publish 仍然只有用户的话。`
  - 新：`"红色标记打开再关上就没有了"、没有点过 Execute 或 Publish 仍然只有用户的话。副本建在哪个文件夹：截图没截到，用户当时也没有说过，这里原来写成"只有用户的话"是错的（审查第 8 轮第 2 条，第 5 次返工改）；监工之后问了用户，回答和结论在 `supervisor_check.md` 第 37.5 节。`
- `acceptance.md` 总表的 S6-4 一行：
  - 旧：`"打开再关上就没了"、副本建在哪个文件夹、没有点过 Execute 或 Publish 仍然只有用户的话。`
  - 新：`"打开再关上就没了"、没有点过 Execute 或 Publish 仍然只有用户的话。副本建在哪个文件夹：截图没截到，用户当时也没有说过；监工之后问了用户，回答和结论在 `supervisor_check.md` 第 37.5 节。`
  - 这一行里"依据和没核到的见第 33.6、34.4、35.3 节"改成"依据和没核到的见第 33.6、34.4、35.3、37.5 节"。
- `acceptance.md` 的 `## S6-4` 一节讲收尾的那一条：把"副本建在哪个文件夹（没有人读回）；"从"仍然只有用户的话的"那一串里拿掉；在这一串后面另起一句：`副本建在哪个文件夹不在这一串里：截图没截到，用户当时也没有说过，没有人读回；监工之后问了用户，回答和结论在 \`supervisor_check.md\` 第 37.5 节。`这一节里 S6-4 的结论指向的节号同样加上第 37.5 节。你不另下结论。
- `readme_claims.md` 第 16 节开头那一段：同上一条，拿掉、另起一句。表里 "After the layout change, the author imported these 2 files again as copies in the same n8n project." 那一行的"是谁看到的"一栏，在"没有人读回"后面补半句：`副本在哪个文件夹，见 \`supervisor_check.md\` 第 37.5 节`。

### 3.5 记录

- 新建 `evidence/S6/rework5.md`：改了哪几处、自测的命令和退出码、坏样本。
- `part2e.md` 末尾加一句：补充 1、补充 2 里"副本建在哪个文件夹"写成用户的话是错的，第 5 次返工改了，见 `rework5.md`。
- `n8n_writes.md`：补一句这一次也没有调连接器。
- `acceptance.md` 开头加一条讲第 5 次返工（改了什么、为什么），检查脚本一节带上 `check_part2_sentences.py` 的改动。

## 4. 不动的

`workflows/`、`docs/`、`scripts/`、`data/`、`prompts/`、`plan.md`、`AGENTS.md`、`DECISIONS.md`、`SUPERVISOR.md`、`HANDOFF.md`、`reviews/`、`evidence/S6/supervisor_check.md`、`evidence/S6/brief*.md`、`evidence/S6/user_steps.md`、S0 到 S5 的证据。README 除了第 2 节那一句，别的字不动。

## 5. 自测和交付

`brief_part2e.md` 第 5 节那 11 条，提交之前一条一条跑，看退出码，都要退出 0。`git diff HEAD --stat`（提交之前）里只有 `README.md` 和 `evidence/S6/` 下第 3 节列的你自己的文件；`README.md` 的差异只有那一行。

交付：提交到 `s6`，然后 `worker_done`，报告里给提交号。
