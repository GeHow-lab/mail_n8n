# S6 第二段（收尾）：README `## Import` 加一段，验收文件跟着改

> 监工写，2026-12-15。接 `evidence/S6/brief_part2d.md`（交付了，抽查过，`evidence/S6/supervisor_check.md` 第 32 节）。护栏沿用 `evidence/S6/brief.md` 第 8 节，这一次收紧的地方见第 4 节。

## 0. 结论先说

用户做完了第三次界面操作：改完布局的 `01`、`02` 各下载了一次，改过的两个文件又各导入了一次。监工重做了这两个的对账，只读核过 n8n。记录在 `evidence/S6/supervisor_check.md` 第 33 节。

这一次你只改字：

1. README 的 `## Import` 加 1 段，句子监工定好了，照抄（第 2 节）。
2. 你自己的证据跟着改（第 3 节）。

**不碰 n8n（连接器一次都不调），不调模型，不动 `workflows/`。**

## 1. 事实（出处都是 `evidence/S6/supervisor_check.md` 第 33 节）

- 用户 2026-12-15 回话，原话三句：
  1. "下载并运行指令了到你指令中的文件夹了，没有另外下载一份"
  2. "导入成功，依旧是Claude model显示红点，双击打开该节点再关闭就没了"
  3. "没有被挡住的"
- **这一次的截图监工没有收到**（消息里带的 8 张图是第二次导入演练的那 8 张，逐字节相同）。所以"导入成功""红色标记打开再关上就没有了""字没有被挡住"的出处只有用户这三句话；这一次导入的两个副本，节点数没有人数过；副本建在哪个文件夹，没有读回。你也没看过任何截图。
- 监工只读核过 n8n（2026-12-15 04:54 到 05:00 UTC 之间）：`01`、`02`、`03` 的更新时间都没变（`01`、`02` 还是 W10、W11 那两次，`03` 还是 2026-12-12T01:46:20Z），都没有发布；`01`、`02` 在最终复测之后、`03` 在录屏之后，没有新的执行；`demo_drafts`、`demo_run_log`、`demo_inbox`、`demo_test_results` 的行数和最新改动时间没变。用户这一次打开 `01`、`02` 没有触发界面保存，所以**仓库里的导出仍然是 n8n 里存的版本，不用重新导出**。
- 监工重做了 `01`、`02` 的对账（S6-5，第 33.3 节）：下载的文件和仓库里的导出，节点和连线一致；`01` 没有一处参数或坐标不同，只有两处取法上的差别（导出带 `description`；下载带凭证栏）；`02` 的差别是编辑器载入带来的三类（21 处省略的默认参数、15 个节点的坐标对齐网格、多一个 `binaryMode`），没有一处参数的值不同。
- 演练的副本不在白名单里，监工没有读。副本有没有被执行过，监工读不到，用户这一次也没有说。**README 这一段不写"副本没有执行过"，你的证据里也不要写。**

## 2. README：`## Import` 加 1 段（照抄）

加在以 `That is all that was tried in this trial.` 开头的那一段后面、`**Part A: import**` 前面，前后各空一行。一行：

```
That trial used the files of `01 Triage & Draft` and `02 Test Scorer` as they were before the layout change of December 14, 2026 (see the last item under Known limitations). After the layout change, the author imported these 2 files again as copies in the same n8n project. Both copies opened. `Claude Model` in the copy of `01 Triage & Draft` again had a red warning mark, and again the mark was gone after the node was opened and closed. The author saw no note text covered by nodes in these 2 workflows.
```

每一句的出处，照这个写进 `readme_claims.md`：

| 句子 | 出处 | 是谁看到的 |
|---|---|---|
| That trial used the files ... as they were before the layout change of December 14, 2026 | 导入演练在 2026-12-14 15:53 UTC 之前（`supervisor_check.md` 第 28 节）；布局是 2026-12-14 22:20 到 22:21 UTC 改的（`layout.md`、`n8n_writes.md` 第 9 节） | 记录 |
| After the layout change, the author imported these 2 files again as copies in the same n8n project. | 用户的第 2 句；监工给的步骤（`user_steps.md` 的"第三次"）；原件的更新时间没变，所以不是导进原件（第 33.4 节） | 用户说的；"同一个项目"照步骤写，没有读回 |
| Both copies opened. | 用户的第 2 句"导入成功" | 用户说的，监工没看到图 |
| `Claude Model` ... again had a red warning mark, and again the mark was gone ... | 用户的第 2 句 | 用户说的，监工没看到图 |
| The author saw no note text covered by nodes in these 2 workflows. | 用户的第 3 句 | 用户说的，监工没看到图 |

README 别的地方不动。这一段不写这一次导入的日期（用户没有说，监工没有读回），不写节点数，不写"没有执行过"。这一段里哪一句你觉得站不住，不要改写，停下来 ask。

分镜 `docs/demo_script.md` 不动。

## 3. 你自己的证据要跟着改的

- 新增 `evidence/S6/part2e.md`（交付说明）。
- `acceptance.md`：
  - 开头那一串"第二段……"的条目后面加一条，讲这一次。
  - **S6-4**（总表那一行和 S6-4 一节）：把"改过的两个文件等用户再导入一次"换成做了什么：用户又导入了一次，说了哪两句；监工没看到这一次的截图，节点数没有人数过；和第二次核过的那两份只差 22 个位置和高度的值。结论照监工的写："监工记为满足，依据和没核过的见 `supervisor_check.md` 第 33.6 节，最后的复核再看"，你不另下结论。
  - **S6-5**（总表那一行和 S6-5 一节）：用户重新下载了 `01`、`02`；这一次打开没有触发界面保存，导出不用重做；对账监工重做了，结论在 `supervisor_check.md` 第 33.3 节，你不写结论，也不读 `.local/ui_downloads/`。
  - 检查脚本那张表：按这一次的结果更新。
- `readme_claims.md`：加一节（第 16 节），照第 2 节的表。
- `readme_numbers.md`：新的一段里的数（December 14, 2026；2 files；2 workflows）。`readme_check.md`、`redlines.md` 照老规矩。
- `n8n_writes.md`：加一节，写明这一次连接器一次没调；全阶段的写操作总数不变。
- `check_part2_sentences.py`：加 1 项，查 README 里有且只有一行和第 2 节的代码块整行相等，并且这一行在以 `That is all that was tried in this trial.` 开头的那一行后面、`**Part A: import**` 那一行前面。别的检查不动。

## 4. 护栏（在 `brief.md` 第 8 节的基础上）

收紧：

- 连接器一次都不调（读也不读）。不执行、不测试任何工作流，不调模型，不开浏览器，不用 `curl` 之类的办法访问实例。
- 不读 `.local/ui_downloads/`、`.local/recording_cut/`、`.local/tmp_drill/`，不读用户桌面上的录屏，不读会话的图片目录。
- 能改的文件只有：`README.md`（只做第 2 节）和 `evidence/S6/` 下第 3 节列的你自己的文件。
- 不动 `workflows/`、`scripts/`、`data/`、`prompts/`、`docs/`、`evidence/S6/retest/`、`retest2/`、`rescore/`、两份判读、用户的底稿和裁定、监工的文件。检查脚本过不去，不要改 `scripts/` 下的脚本，ask。

仓库里不写实例地址、任何 n8n ID、执行编号、凭证的名字和编号、时区的偏移值、本机路径。

## 5. 自测和交付

提交之前一条一条跑，看退出码（不要接管道）：

```
python3 scripts/check_readme.py ; echo "exit=$?"
python3 scripts/check_scorer.py ; echo "exit=$?"
python3 scripts/check_prompt.py ; echo "exit=$?"
python3 scripts/check_segments.py ; echo "exit=$?"
python3 scripts/check_review.py ; echo "exit=$?"
python3 scripts/check_data.py ; echo "exit=$?"
python3 scripts/check_judging.py evidence/S6/checklist_retest2_executor.md evidence/S6/retest2/rows.json ; echo "exit=$?"
python3 scripts/check_judging.py evidence/S6/checklist_retest2_reviewer.md evidence/S6/retest2/rows.json ; echo "exit=$?"
python3 evidence/S6/check_part2_sentences.py ; echo "exit=$?"
python3 scripts/check_redlines.py . ; echo "exit=$?"
python3 scripts/check_redlines.py . --range main..HEAD ; echo "exit=$?"
```

都要退出 0。

还要自己核一遍：

- `git diff HEAD -- README.md`（提交之前）只多第 2 节那一行和一个空行，没有删掉或改动任何一行。
- `git diff HEAD --stat` 里只有第 4 节放开的文件；`workflows/`、`docs/` 的差异是空的。

交付：提交到 `s6`，`evidence/S6/part2e.md` 写做了什么、每条自测的命令和退出码、有没有和第 1 节对不上的地方。然后 `worker_done`，报告里给提交号。

遇到第 2 节写了要 ask 的情况，或者同一个问题试了三种办法还不通，停下来 ask。
