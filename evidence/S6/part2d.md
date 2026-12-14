# S6 第二段（再补一份）交付说明：改 `01`、`02` 的布局，重新导出

> 执行者写，2026-12-14。按 `evidence/S6/brief_part2d.md`（D-028，接 `c36926a`）。

## 1. 做了什么

1. **改布局**（说明第 2 节）：经连接器各 1 次 `update_workflow`，只动节点位置和便签的高度。
   - W10，`01 Triage & Draft`：5 张便签上移 96、加高 96（10 个操作），功能节点没动。
   - W11，`02 Test Scorer`：最下面一排 10 个节点下移 180，`Note Entries`、`Note Scoring` 加高 180（12 个操作）；`Note Reset` 和 4 个重置节点没动。
   - 操作逐条在 `layout.md` 第 3 节，每一次连接器调用在 `n8n_writes.md` 第 9 节。
2. **读回和重新导出**（说明第 3 节）：每次改完读回一次，和改之前的导出比，`01` 差 10 处、`02` 差 12 处，正好是说明第 3 节第 1 点的清单（`diff_exports.py` 的输出原文在 `layout.md` 第 4 节）。用读回的内容覆盖了 `workflows/01_triage_and_draft.json`、`workflows/02_test_scorer.json`，再脱敏一次逐字节相同。
3. **README 换 1 条、分镜加 1 条**（说明第 4 节）：从说明的代码块用脚本取出来照抄，`[DATE]` 填 `December 14, 2026`。README 别的地方没动，分镜别的地方没动。
4. **证据**（说明第 5 节）：新增 `layout.md`、这份 `part2d.md`；改了 `n8n_writes.md`（第 9 节、开头一句）、`reexport.md` 和 `export.md`（开头各加一句带日期的话，正文没改）、`runs.md`（最后加一节）、`acceptance.md`、`readme_numbers.md`（换了 1 行）、`readme_claims.md`（第 15 节）、`readme_check.md`、`redlines.md`、`check_part2_sentences.py`。

没做的：没有执行、没有测试任何工作流（`execute_workflow`、`test_workflow` 都没用），没有读表、写表，没有调模型，没有发布、归档；`03 Draft Review`、`99 Spike` 没改；演练留下的副本没读、没碰；版本历史那一组工具没用；没开浏览器；没读 `.local/ui_downloads/`、`.local/recording_cut/`、`.local/tmp_drill/` 和用户桌面上的录屏。`scripts/`、`data/`、`prompts/`、`docs/contract.md`、`docs/review_checklist.md`、`workflows/03_draft_review.json`、`workflows/99_spike.json`、`retest/`、`retest2/`、`rescore/`、两份判读、用户的底稿和裁定、监工的文件都没动。`make_round_summary.py` 没跑。

## 2. 时间（2026-12-14，UTC）

| 什么 | 发出 | 返回 | 读回的更新时间 |
|---|---|---|---|
| 改之前读回 `01`、`02`、`03` | 22:20:17 | 22:20:19 | `01` 2026-12-14T01:38:17.293Z，`02` 2026-12-12T11:07:11.306Z，`03` 2026-12-12T01:46:20.004Z |
| W10 `update_workflow`（`01`） | 22:20:50 | 22:20:51 | 读回（22:20:54）2026-12-14T22:20:51.346Z |
| W11 `update_workflow`（`02`） | 22:21:04 | 22:21:05 | 读回（22:21:08）2026-12-14T22:21:05.227Z |
| 覆盖导出 | 22:21:18 | — | — |
| 导出之后查执行 | 22:21:21 | 22:21:23 | `01`、`02` 各 0 次 |

两次 `update_workflow` 都在 2026-12-14（UTC），所以 README 的 `[DATE]` 填 `December 14, 2026`（说明第 3 节第 4 点）。

改之前和改之后读回，`01`、`02`、`03` 的 `active` 都是 `false`，发布状态都是 `not_published`。

## 3. 和说明第 1 节对得上吗

对得上，没有要 ask 的地方：

- 改之前读回的三份和仓库里的导出逐字节相同；三个更新时间和说明写的一样。
- 2026-12-13T13:33:00Z 之后 `01`、`02` 的执行都是 0 次（说明第 1 节说 08:46 之后没有执行，这里查的范围更早，也是 0）。
- `get_user_preferences` 返回没有偏好，和说明不冲突。
- 差异正好是 10 处和 12 处；`02` 的设置里仍没有 `binaryMode`，`01` 的仍有。
- README 别处没有和新的这一条矛盾的话：搜了 "byte"，另一处是 "`scripts/check_prompt.py` checks that they are byte for byte the ones in `01 Triage & Draft`"，说的是提示词，改布局后 `check_prompt.py` 仍退出 0；没有说 `02` 的导出和测试的版本逐字节相同的句子。

执行者自己定的一件事（说明没写到，报告里说清楚）：分镜新加的那 1 条按说明第 4.3 节插在 `brief_part2c.md` 3.4 加的 5 条的第 4、5 条之间，`check_part2_sentences.py` 原来对那 5 条按整段连续的行比，插进去以后会失败。说明第 5 节说"别的检查不动"，执行者没有删这项检查，而是让它先把第 4.3 节那 1 条插到第 4、5 条之间再比（和 (a)、(c) 先套上后来定的替换再比是同一个做法）；另外加了第 4.3 节那 1 条的检查。如果监工觉得这样不行，要改回来的只有脚本里标了 `brief_part2d.md 4.3` 的那几行。

改完以后画布上便签的字还挡不挡，执行者没看过（不开浏览器），`layout.md` 里也没有这样写。

## 4. 自测（一条一条跑，看退出码）

| 命令 | 退出码 | 最后一行 |
|---|---|---|
| `python3 scripts/check_readme.py ; echo "exit=$?"` | 0 | `problems: 0`（52 行对 52 行） |
| `python3 scripts/check_scorer.py ; echo "exit=$?"` | 0 | `OK` |
| `python3 scripts/check_prompt.py ; echo "exit=$?"` | 0 | `OK 提示词一致：…（5706 字节，文件末尾多一个换行符）` |
| `python3 scripts/check_segments.py ; echo "exit=$?"` | 0 | `OK` |
| `python3 scripts/check_review.py ; echo "exit=$?"` | 0 | `OK` |
| `python3 scripts/check_data.py ; echo "exit=$?"` | 0 | `结果：通过（…）` |
| `python3 scripts/check_judging.py evidence/S6/checklist_retest2_executor.md evidence/S6/retest2/rows.json ; echo "exit=$?"` | 0 | `problems: 0`（119 条，`pass` 119） |
| `python3 scripts/check_judging.py evidence/S6/checklist_retest2_reviewer.md evidence/S6/retest2/rows.json ; echo "exit=$?"` | 0 | `problems: 0`（119 条，`pass` 118，`fail` 1：E-015.R3） |
| `python3 evidence/S6/check_part2_sentences.py ; echo "exit=$?"` | 0 | `blocks: 18; problems: 0` |
| `python3 scripts/check_redlines.py . ; echo "exit=$?"` | 0 | `结论：通过`（输出原文在 `redlines.md`） |
| `python3 scripts/check_redlines.py . --range main..HEAD ; echo "exit=$?"` | 0 | `结论：通过` |

另外：

- `check_part2_sentences.py` 的 6 个坏样本（本机临时目录的副本里改）各退出 1：README 换回旧的那一条；新的那一条把 "moved up by 96" 改成 69；新旧两条都在；`[DATE]` 没填；分镜那 1 条删掉；分镜那 1 条挪到最后。
- `check_readme.py` 拿换之前的出处表对新的 README 跑，退出 1、`problems: 2`（预期的），换表以后退出 0（`readme_check.md` 第 2 节）。
- `git diff HEAD -- workflows/`：只有 `01`、`02` 两份，22 行改动，就是 22 个值（`01`：5 个 `"height"`、5 个 y；`02`：2 个 `"height"`、10 个 y）。
- `git diff --stat`：只有说明第 6 节允许的文件。README 的改动只有那 1 行，分镜只多了那 1 行。
- 暂存的内容里查过：`.local/n8n_ids.json` 里的每一个值（含实例主机名和项目编号）、本机用户名、本机路径、临时目录名、时区偏移，都没有。
