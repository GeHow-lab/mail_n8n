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
- 第 2 到 5 句都是用户 2026-12-15 的话（`supervisor_check.md` 第 33.1 节），"同一个项目"照步骤写（`user_steps.md` 的"第三次"第 5 步）。交付时这一次的截图监工没有收到（第 33.2 节），证据里照这个写了，没有写成核过截图，也没有写节点数。（之后用户补发了截图，这一条和下一条过时了，见第 4 节。）
- 交付时：副本有没有被执行过，没有人读回，用户也没有说。README 和执行者的证据里都没有写"副本没有执行过"。（之后用户说了没有点过 Execute 或 Publish，见第 4 节。）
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

## 4. 补充 1（`brief_part2e_addendum1.md`，2026-12-15）

起因：交付 `a40cc7e` 的同时，用户补发了这一次的 5 张截图，并说"上一批截图发错了，没有点过 Execute 或 Publish"（`supervisor_check.md` 第 34.2 节）。上面第 2 节里"截图监工没有收到""节点数没有人数过""用户也没有说"这三处过时了。

做了什么（只改字；连接器一次没调，没调模型，`workflows/`、`docs/`、`scripts/` 没动）：

1. README 那一段最后一句后面加 " The copies were not run."：从补充 1 第 2 节的旧、新两个代码块用脚本取出来替换，旧的那句在 README 里正好出现 1 次。README 只有这一行变了，没加节点数。
2. `acceptance.md`：开头讲收尾的那一条、总表的 S6-4 一行、S6-4 一节讲收尾的那一条，换成第 34 节的事实（监工在图上看到的、仍然只有用户的话的、哪张图认不出来）；S6-4 的结论照监工的写，"依据和没核到的见 `supervisor_check.md` 第 33.6、34.4 节"，执行者不另下结论；检查脚本一节。
3. `readme_claims.md` 第 16 节：开头那一段和"是谁看到的"一栏照第 34 节改，加 "The copies were not run." 一行（用户说的，不是读回的）。
4. `readme_numbers.md` 换了那一行（文字变了，出处没变，另注新加的一句不带数字）；`readme_check.md`（第 2、5 节）、`redlines.md` 照老规矩。
5. `check_part2_sentences.py`：收尾那一项先套上补充 1 第 2 节的替换再比，另查补充 1 第 2 节正好 2 个代码块。仍是 19 项。
6. `n8n_writes.md` 第 10 节加一句：补充 1 也没有调连接器。
7. 这一节；第 2 节过时的两条标了"见第 4 节"。

执行者没看过任何截图，证据里图上看到的都照第 34 节写，出处写到节号。5 张图都没截到工作流的名字，所以写的是"监工判断那张 `01` 是副本""两张 `02` 哪张是副本分不出来"；"红色标记打开再关上就没有了"、副本建在哪个文件夹、没有点过 Execute 或 Publish 仍然写成用户的话。

自测（一条一条跑，看退出码）：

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

另外：`check_readme.py` 拿改之前的出处表对新的 README 跑，退出 1、`problems: 2`（预期的）；`check_part2_sentences.py` 的 4 个坏样本各退出 1（`readme_check.md` 第 5 节）；`git diff HEAD -- README.md` 只有那一行变了，变的只是行末多出 " The copies were not run."；`git diff HEAD --stat` 只有 `README.md` 和 `evidence/S6/` 下补充 1 第 3 节列的文件；暂存的内容里查过 ID、实例主机名、本机用户名和路径、临时目录名、时区偏移，都没有。

## 5. 补充 2（`brief_part2e_addendum2.md`，2026-12-15）

起因：交付 `69498e3` 的同时，用户回了监工的问题，5 张图里两张 `02 Test Scorer` 的画布"是，一张原件一张副本"（`supervisor_check.md` 第 35.2 节）。第 4 节写进证据的"也不能排除两张都是原件""副本 `02` 的画面能不能算看到了分不出来"过时了。

做了什么（只换证据里的几句话；连接器一次没调，没调模型；`README.md`、`docs/`、`workflows/`、`scripts/`、`check_part2_sentences.py`、`readme_numbers.md` 都没动）：

1. `acceptance.md`：S6-4 一节讲收尾的那一条，"哪一张是原件、哪一张是副本分不出来，也不能排除两张都是原件"换成：用户说是一张原件一张副本，所以副本 `02` 的画面监工在图上也看到了；"其中一张是副本"是用户说的；是哪一张图上仍然分不出来，用户也没有说，两张看到的一样。开头讲收尾的那一条、总表的 S6-4 一行，在"两张 `02` 哪张是副本分不出来"后面补"用户说是一张原件、一张副本"，开头那一条带上补充 2。S6-4 的结论指向的节号改成"第 33.6、34.4、35.3 节"，执行者不另下结论。
2. `readme_claims.md` 第 16 节：开头那一段同上换；"README 这一段不写节点数"的理由改成"监工定的，`brief_part2e_addendum1.md` 第 2 节"；"Both copies opened." 那一行"是谁看到的"一栏写副本 `02` 的画面监工也看到了（两张里的一张，用户说的；哪一张分不出来）。
3. `n8n_writes.md` 第 10 节补一句：补充 2 也没有调连接器。`readme_check.md`（第 5 节末尾）、`redlines.md` 照老规矩。这一节。

仍然只有用户的话的，照旧写成用户的话：两张 `02` 里有一张是副本；"红色标记打开再关上就没有了"；副本建在哪个文件夹；没有点过 Execute 或 Publish。带红色标记的那张 `01` 是副本，是监工判断的。执行者没看过任何截图。

自测（一条一条跑，看退出码）：`brief_part2e.md` 第 5 节那 11 条都退出 0。

| 命令 | 退出码 |
|---|---|
| `python3 scripts/check_readme.py ; echo "exit=$?"` | 0 |
| `python3 scripts/check_scorer.py ; echo "exit=$?"` | 0 |
| `python3 scripts/check_prompt.py ; echo "exit=$?"` | 0 |
| `python3 scripts/check_segments.py ; echo "exit=$?"` | 0 |
| `python3 scripts/check_review.py ; echo "exit=$?"` | 0 |
| `python3 scripts/check_data.py ; echo "exit=$?"` | 0 |
| `python3 scripts/check_judging.py evidence/S6/checklist_retest2_executor.md evidence/S6/retest2/rows.json ; echo "exit=$?"` | 0 |
| `python3 scripts/check_judging.py evidence/S6/checklist_retest2_reviewer.md evidence/S6/retest2/rows.json ; echo "exit=$?"` | 0 |
| `python3 evidence/S6/check_part2_sentences.py ; echo "exit=$?"` | 0（`blocks: 19; problems: 0`，输出和补充 1 时逐字节相同） |
| `python3 scripts/check_redlines.py . ; echo "exit=$?"` | 0（输出原文在 `redlines.md`） |
| `python3 scripts/check_redlines.py . --range main..HEAD ; echo "exit=$?"` | 0 |

另外：`git diff HEAD --stat` 只有 `evidence/S6/` 下补充 2 第 2 节列的文件，`README.md` 的差异是空的；暂存的内容里查过 ID、实例主机名、本机用户名和路径、临时目录名、时区偏移，都没有。

补记（第 5 次返工）：补充 1、补充 2 里把"副本建在哪个文件夹"写成用户的话是错的（用户没说过；审查第 8 轮第 2 条），第 5 次返工改了，见 `rework5.md`。
