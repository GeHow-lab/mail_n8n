# S6 第二段（收尾）交付说明：README `## Import` 加一段

> 执行者写，2026-12-15。按 `evidence/S6/brief_part2e.md`（接 `7fca864`）。

## 1. 做了什么

只改字。

1. **README**（说明第 2 节）：`## Import` 加 1 段，从说明的代码块用脚本取出来照抄，加在以 "That is all that was tried in this trial." 开头的那一段后面、"**Part A: import**" 前面，前后各空一行。README 别处没动。
2. **证据**（说明第 3 节）：
   - 新增这份 `part2e.md`。
   - `acceptance.md`：开头加一条讲这一次；总表的 S6-4、S6-5 两行和 S6-4、S6-5 两节；检查脚本一节。S6-4 的结论照监工的写（改过的两个文件，依据和没核过的见 `supervisor_check.md` 第 33.6 节），S6-5 的对账结论只写"见 `supervisor_check.md` 第 33.3 节"，执行者不另下结论。
   - `readme_claims.md` 加第 16 节，照说明第 2 节的表，出处写到文件和节号，每一句写明是谁看到的。
   - `readme_numbers.md` 加 1 行（December 14, 2026；these 2 files；these 2 workflows）。
   - `readme_check.md`（第 2 节、第 5 节）、`redlines.md` 照老规矩。
   - `n8n_writes.md` 加第 10 节：这一次连接器一次没调；全阶段执行者的写操作仍是 11 次、执行仍是 10 次。
   - `check_part2_sentences.py` 加 1 项：README 里有且只有一行和说明第 2 节的代码块整行相等，并且在该在的两行之间。别的检查没动。一共 19 项。

没做的：连接器一次都没调（读也没读），没有执行、测试任何工作流，没调模型，没开浏览器。`workflows/`、`docs/`、`scripts/`、`data/`、`prompts/`、`retest/`、`retest2/`、`rescore/`、两份判读、用户的底稿和裁定、监工的文件都没动。没读 `.local/ui_downloads/`、`.local/recording_cut/`、`.local/tmp_drill/`、用户桌面上的录屏和会话的图片目录。执行者没看过任何截图。

## 2. 和说明第 1 节对得上吗

对得上，没有要 ask 的地方。README 这一段的 5 句，执行者逐句对过出处：

- 第 1 句的两个时间：导入演练在 2026-12-14 15:41 到 15:53 UTC（`supervisor_check.md` 第 28 节标题）；改布局在 2026-12-14 22:20 到 22:21 UTC（`layout.md`、`n8n_writes.md` 第 9 节）。前一个早于后一个。
- 第 2 到 5 句都是用户 2026-12-15 的话（`supervisor_check.md` 第 33.1 节），"同一个项目"照步骤写（`user_steps.md` 的"第三次"第 5 步）。这一次的截图监工没有收到（第 33.2 节），证据里照这个写了，没有写成核过截图，也没有写节点数。
- 副本有没有被执行过，没有人读回，用户也没有说。README 和执行者的证据里都没有写"副本没有执行过"。
- 用户这一次打开 `01`、`02` 没有触发界面保存（第 33.4 节），所以 `workflows/` 没有重新导出。

## 3. 自测（一条一条跑，看退出码）

| 命令 | 退出码 | 最后一行 |
|---|---|---|
| `python3 scripts/check_readme.py ; echo "exit=$?"` | 0 | `problems: 0`（53 行对 53 行） |
| `python3 scripts/check_scorer.py ; echo "exit=$?"` | 0 | `OK` |
| `python3 scripts/check_prompt.py ; echo "exit=$?"` | 0 | `OK 提示词一致：…（5706 字节，文件末尾多一个换行符）` |
| `python3 scripts/check_segments.py ; echo "exit=$?"` | 0 | `OK` |
| `python3 scripts/check_review.py ; echo "exit=$?"` | 0 | `OK` |
| `python3 scripts/check_data.py ; echo "exit=$?"` | 0 | `结果：通过（…）` |
| `python3 scripts/check_judging.py evidence/S6/checklist_retest2_executor.md evidence/S6/retest2/rows.json ; echo "exit=$?"` | 0 | `problems: 0`（119 条，`pass` 119） |
| `python3 scripts/check_judging.py evidence/S6/checklist_retest2_reviewer.md evidence/S6/retest2/rows.json ; echo "exit=$?"` | 0 | `problems: 0`（119 条，`pass` 118，`fail` 1：E-015.R3） |
| `python3 evidence/S6/check_part2_sentences.py ; echo "exit=$?"` | 0 | `blocks: 19; problems: 0` |
| `python3 scripts/check_redlines.py . ; echo "exit=$?"` | 0 | `结论：通过`（输出原文在 `redlines.md`） |
| `python3 scripts/check_redlines.py . --range main..HEAD ; echo "exit=$?"` | 0 | `结论：通过` |

另外：

- `check_readme.py` 拿加之前的出处表对新的 README 跑，退出 1、`problems: 1`（预期的），加了那一行以后退出 0（`readme_check.md` 第 2 节）。
- `check_part2_sentences.py` 新加那一项的 5 个坏样本（本机临时目录的副本里改）各退出 1：那一段删掉、改一个词、出现两次、挪到 "**Part A: import**" 后面、挪到 "That is all that was tried" 那一段前面。
- `git diff HEAD -- README.md`：只多那一行和一个空行，没有删掉或改动任何一行。
- `git diff HEAD --stat`：只有 `README.md` 和 `evidence/S6/` 下说明第 3 节列的文件；`workflows/`、`docs/` 的差异是空的。
- 暂存的内容里查过：`.local/n8n_ids.json` 里的每一个值（含实例主机名和项目编号）、本机用户名、本机路径、临时目录名、时区偏移，都没有。
