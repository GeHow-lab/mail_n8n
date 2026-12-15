# S6 第 5 次返工：审查第 8 轮的两条，只改字

> 执行者写，2026-12-15。按 `evidence/S6/brief_rework5.md`（接 `0b3792f`）。审查报告 `reviews/S6_r8.md`（`8ec47af`），监工的核实在 `supervisor_check.md` 第 37 节。两条都是监工定的话出的错，导出文件没有问题。

连接器一次没调，不调模型。`workflows/`、`docs/`、`scripts/`、`data/`、`prompts/` 没动。

## 1. P0：读回和导出"逐字节相同"漏了脱敏

1. **README**（说明第 2 节）："More limits" 最后一条（以 `- **The files of` 开头的那一行）只换最后一句，换成说明第 2 节的三句，从说明的代码块用脚本取出来照抄。旧句子在那一行里正好出现 1 次，在行末。这一条仍然是一行，README 别的字没动。
   - 三句执行者对着自己的证据核过，都站得住：第 1 句是 `layout.md` 第 2 节（2026-12-14 22:20:17 到 22:20:19 UTC 读回 `03`，脱敏后 `cmp` 相同，更新时间 2026-12-12T01:46:20.004Z）；第 2 句是 `scripts/sanitize_export.py` 开头的说明和代码（`KEEP_TOP` 只留 `name`、`description`、`nodes`、`connections`、`settings`；`DROP_SETTINGS` 里有 `availableInMCP`；节点 `id` 换成 `node_uuid(name)`）；第 3 句由第 2 句推得出（连接器的返回总带 `id` 等顶层字段，脚本输出里没有），监工的逐类核对在 `supervisor_check.md` 第 37.2 节。
2. `check_part2_sentences.py`：(B) 那一项先套上说明第 2 节的替换（旧的必须在那一条里出现 1 次）再比，别的项没动，仍是 19 项。
3. `readme_claims.md` 第 15 节：旧句子那一行换成三行，出处写到文件和节号。
4. `readme_numbers.md`：那一行跟着换（新加的 "on December 14, 2026" 是 `03` 那一次读回的日期）。
5. `acceptance.md` 的 `## S6-5` 一节开头加了说明 3.2 那一段口径，照抄。括号里的节号执行者核过，都对：`export.md` 第 2 节（脱敏脚本的输出）、`retest2/freeze_check.md` 第 2 节（脱敏后逐字节比）、`reexport.md` 第 1 节（读回）、`layout.md` 第 2 节（改之前读回）、`supervisor_check.md` 第 37.2、37.3、37.4 节。
6. 补"脱敏后"（说明 3.3）：用 `grep -n "逐字节"` 扫了 `acceptance.md`、`layout.md`、`readme_claims.md`，说工作流读回（快照、取回）和导出逐字节相同而那半句没有"脱敏"的，都补上了：
   - `acceptance.md`："`02`、`03`、`99` 读回和导出逐字节相同"（3 处：开头第二段（下）那一条、S6-5 一节、第 0 节保证第 1 点）；"`03` 读回和导出逐字节相同"（开头第二段（再补一份）那一条）；"改之前读回，`01`、`02`、`03` 和导出逐字节相同"（S6-5 一节）；"`03` 没有再保存过，和导出逐字节相同"、"三次读回都和旧导出逐字节相同"（"界面保存之后的导出"一节）；"改布局之前 `01`、`02`、`03` 读回和导出逐字节相同"（第 0 节保证第 1 点）；"执行前快照和导出逐字节相同"（第 0 节保证第 2 点）。一共 9 处，就是监工列的那些，没有漏的。
   - `layout.md`：结论第 4 条。第 2 节的表没动（表上面那句写了脱敏）。
   - `readme_claims.md`：监工列的 3 处（第 8 节表里讲 `n8n_writes.md` 第 3 节那一格、第 15 节讲 `01` 和 `02` 的那两格）。
   - 扫完剩下没加的"逐字节"：讲 CSV、`summary.md`、清单重新生成的；口径那一段本身；`layout.md` 表里的格子；"导出都不是逐字节的测试版本"（讲导出和测试的版本，不是读回）；`readme_claims.md` 第 15 节新那一行里"四份都能重新生成，逐字节相同"（说的就是重新脱敏生成）。
7. 别的证据文件（`part2b.md`、`part2d.md`、`part2e.md`、`n8n_writes.md`、`export.md`、`reexport.md`、`freeze_check.md` 等）没有逐句改，由口径那一段管着。

## 2. P1：副本建在哪个文件夹

说明 3.4 的 4 处都改了：从"仍然只有用户的话"那几串里拿掉"副本建在哪个文件夹"，换成截图没截到、用户当时也没有说过，指向 `supervisor_check.md` 第 37.5 节。用户后来答了什么，执行者没写。

1. `acceptance.md` 开头讲收尾的那一条（照说明写，带一句"原来写成只有用户的话是错的"）。
2. `acceptance.md` 总表的 S6-4 一行；结论指向的节号加上第 37.5 节。
3. `acceptance.md` 的 `## S6-4` 一节讲收尾的那一条，另起一句；结论指向的节号加上第 37.5 节。执行者不另下结论。
4. `readme_claims.md` 第 16 节开头那一段，另起一句；表里 "After the layout change, …" 那一行补"副本在哪个文件夹，见 `supervisor_check.md` 第 37.5 节"。

`part2e.md` 第 5 节里同样的说法是当时的记录，没改，末尾加了一句补记指到这里。

## 3. 记录

- `acceptance.md` 开头加了一条讲第 5 次返工；检查脚本一节写了这一次的结果。
- `part2e.md` 末尾加一句补记；`n8n_writes.md` 第 10 节补一句（这一次也没有调连接器）。
- `readme_check.md`（第 5 节末尾）、`redlines.md` 照老规矩。

## 4. 自测（一条一条跑，看退出码）

| 命令 | 退出码 | 最后一行 |
|---|---|---|
| `python3 scripts/check_readme.py ; echo "exit=$?"` | 0 | `problems: 0`（53 行对 53 行） |
| `python3 scripts/check_scorer.py ; echo "exit=$?"` | 0 | `OK` |
| `python3 scripts/check_prompt.py ; echo "exit=$?"` | 0 | `OK 提示词一致：…` |
| `python3 scripts/check_segments.py ; echo "exit=$?"` | 0 | `OK` |
| `python3 scripts/check_review.py ; echo "exit=$?"` | 0 | `OK` |
| `python3 scripts/check_data.py ; echo "exit=$?"` | 0 | `结果：通过（…）` |
| `python3 scripts/check_judging.py evidence/S6/checklist_retest2_executor.md evidence/S6/retest2/rows.json ; echo "exit=$?"` | 0 | `problems: 0` |
| `python3 scripts/check_judging.py evidence/S6/checklist_retest2_reviewer.md evidence/S6/retest2/rows.json ; echo "exit=$?"` | 0 | `problems: 0` |
| `python3 evidence/S6/check_part2_sentences.py ; echo "exit=$?"` | 0 | `blocks: 19; problems: 0` |
| `python3 scripts/check_redlines.py . ; echo "exit=$?"` | 0 | `结论：通过`（输出原文在 `redlines.md`） |
| `python3 scripts/check_redlines.py . --range main..HEAD ; echo "exit=$?"` | 0 | `结论：通过` |

另外：

- 只换 README、出处表没改时，`check_readme.py` 退出 1、`problems: 2`（预期的，报的就是那一行），换表以后退出 0（`readme_check.md` 第 5 节末尾）。
- `check_part2_sentences.py` 的 3 个坏样本（本机临时目录的副本里改 `README.md`）各退出 1：留着旧句子；新句子少一个词（"byte for byte" 少了 "byte"）；新旧两句都在。
- `git diff HEAD -- README.md`：只有那一行变了。`git diff HEAD --stat`：只有 `README.md` 和 `evidence/S6/` 下说明第 3 节列的文件。
- 暂存的内容里查过 ID、实例主机名、本机用户名和路径、临时目录名、时区偏移，都没有。
