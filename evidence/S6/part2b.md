# S6 第二段（下）：执行者交付说明

> 执行者写，2026-12-14。按 `brief_part2b.md` 和 `brief_part2b_addendum1.md` 做，两者冲突的地方以补充 1 为准。对 n8n 只读：没有写工作流，没有执行或测试工作流，没有写表，没有调模型。没有用版本历史那一组工具，也没有读 `.local/ui_downloads/`。

## 结论

- **重新导出**：只有 `01 Triage & Draft` 被界面保存过，所以只重新导出了 `01`。
  - 和 `fc77acc` 里的导出比，差 52 处，只有三类：`binaryMode` 设置 1 处，节点坐标吸附到 16 的网格 32 处，去掉取默认值的参数 19 处。
  - `02`、`03`、`99` 读回和导出逐字节相同，没有动。
  - 每一种被去掉的参数，默认值的出处在 `reexport.md` 第 3 节。
- **检查脚本**：一个都没改（补充 1 的 B）。`reexport.md` 第 4 节交代了：拿界面下载的文件跑这两条检查，会退出 1。
- **表和执行**：
  - 四张 `demo_` 表的全部行存在 `rows_end.json`。和最终复测的抄本比，差异正好是预计的那些（`rows_end.md`）。
  - 2026-12-13T13:33Z 之后，`01`、`02`、`99` 没有执行；`03` 有 3 次，都是用户在界面里提交表单，都 `success`（`runs.md` 的第二段（下）一节）。
- **README 和分镜**：
  - README 补了两处：(A) 照 `brief_part2b.md` 第 5.1 节；(B) 照补充 1 第 1 节 C。
  - 分镜补了三处，照 `brief_part2b.md` 第 5.4 节。
  - 句子都是逐字照抄，(B) 每一句在执行者自己的证据里都站得住（`readme_claims.md` 第 13 节）。
- **检查**：11 条检查都退出 0（下面第 3 节）。

## 1. 做了什么，在哪个文件

| 做的事 | 文件 |
|---|---|
| 四个工作流各读回一次，重跑脱敏，和导出比；只覆盖 `01` | `workflows/01_triage_and_draft.json`、`reexport.md`、`export.md` 第 5 节 |
| `01` 的差异逐条列出，被去掉的参数查默认值出处（n8n 源码的文件和行、连接器读回的节点定义） | `reexport.md` 第 2、3 节 |
| 交代界面下载的文件上两条检查会退出 1 | `reexport.md` 第 4 节 |
| 读四张 `demo_` 表的全部行，和抄本逐格比 | `make_rows_end.py`、`rows_end.json`、`rows_end.md` |
| 四个工作流各查一次 2026-12-13T13:33Z 之后的执行 | `runs.md` 的第二段（下）一节 |
| 对 n8n 的调用清单（只读，16 次） | `n8n_writes.md` 第 7 节 |
| README (A)、(B) | `README.md` 第 185、186 行；`readme_numbers.md`、`readme_claims.md` 第 13 节、`readme_check.md` |
| 分镜三处 | `docs/demo_script.md`：镜头 3、镜头 8，最后的"实际录制（2026-12-14）" |
| 查照抄的脚本加了 (A)、(B) 两块 | `check_part2_sentences.py` |
| 验收 | `acceptance.md`：开头一条、总表的 S6-5 和 S6-6、S6-5 和 S6-6 两节、新加的"界面保存之后的导出"一节、检查脚本一节、第 0 节保证的第 1 和第 2 点；S6-4 没动 |

## 2. 读回的更新时间（`brief_part2b.md` 第 2 节第 5 点，补充 1 改成只看 `01`）

四个工作流在 2026-12-14 09:08:44 到 09:08:46 UTC 各读回一次。

| 工作流 | `updatedAt` | 和仓库里的导出 |
|---|---|---|
| `01 Triage & Draft` | 2026-12-14T01:38:17.293Z | 不同，已重新导出 |
| `02 Test Scorer` | 2026-12-12T11:07:11.306Z | 逐字节相同 |
| `03 Draft Review` | 2026-12-12T01:46:20.004Z | 逐字节相同 |
| `99 Spike` | 2026-12-12T01:11:50.830Z | 逐字节相同 |

`01` 的更新时间晚于 2026-12-13T13:33:00Z，落在用户试表单（00:54 到 00:56）之后、录屏镜头 8（08:45）之前。

## 3. 自测（`brief_part2b.md` 第 8 节，一条一条跑，看退出码）

提交之前在工作区上跑，没有接管道。

| 命令 | 退出码 | 最后一行 |
|---|---|---|
| `python3 scripts/check_readme.py ; echo "exit=$?"` | 0 | `problems: 0`（生成块外带数字的行 46，出处表 46 行） |
| `python3 scripts/check_scorer.py ; echo "exit=$?"` | 0 | `OK` |
| `python3 scripts/check_prompt.py ; echo "exit=$?"` | 0 | `OK 提示词一致：…（5706 字节，文件末尾多一个换行符）` |
| `python3 scripts/check_segments.py ; echo "exit=$?"` | 0 | `OK` |
| `python3 scripts/check_review.py ; echo "exit=$?"` | 0 | `OK` |
| `python3 scripts/check_data.py ; echo "exit=$?"` | 0 | `结果：通过（schema、inbox、orders、faq、expected[S1-2]、spec[S1-2]、fixtures[S1-2]、recognition[S1-2]、checklist[S1-2]、coverage[S1-1]、s1_6[S1-6]）` |
| `python3 scripts/check_judging.py evidence/S6/checklist_retest2_executor.md evidence/S6/retest2/rows.json ; echo "exit=$?"` | 0 | `problems: 0`（119 条，`pass` 119，`fail` 0） |
| `python3 scripts/check_judging.py evidence/S6/checklist_retest2_reviewer.md evidence/S6/retest2/rows.json ; echo "exit=$?"` | 0 | `problems: 0`（119 条，`pass` 118，`fail` 1：E-015.R3） |
| `python3 evidence/S6/check_part2_sentences.py ; echo "exit=$?"` | 0 | `blocks: 7; problems: 0`（(A) 在第 185 行，紧跟在锚点后面；(B) 是第 186 行的整行） |
| `python3 scripts/check_redlines.py . ; echo "exit=$?"` | 0 | `结论：通过`（输出原文在 `redlines.md`） |
| `python3 scripts/check_redlines.py . --range main..HEAD ; echo "exit=$?"` | 0 | `结论：通过`（输出原文在 `redlines.md`） |

有三样没有跑，按简报都不用跑：

- `evidence/S6/retest2/make_round_summary.py`：它会重写小结，而小结和它读的文件这一次都没动。
- `check_readme.py` 的 9 个坏样本：`check_readme.py` 没动。
- `python3 evidence/S6/make_rows_end.py ; echo "exit=$?"`：这条跑过，退出 0，输出 `check against the expected differences (brief_part2b.md section 1): as expected`，原文在 `rows_end.md` 第 3 节。

自己又核了这几样：

- **脱敏是稳定的**：用读回的原始内容把 `01` 再脱敏一次，`sanitize_export.py` 退出 0，结果和 `workflows/01_triage_and_draft.json` 逐字节相同（`cmp` 没有输出）。新导出的 sha256 是 `8d550c85c1e845fe21311f6c203e4977376bfb2ed5e0607f2e5153dfa5ecf2b4`。
- **`git diff --stat fc77acc -- workflows/`**：只有 `workflows/01_triage_and_draft.json`。它的差异是不是只有那三类，是对两份 JSON 逐项比出来的，结果是 52 处，清单在 `reexport.md` 第 2 节。`99_spike.json` 没动。
- **`git diff --stat fc77acc -- scripts/`**：空的。
- **`git diff --stat` 和未跟踪的文件**：只有 `README.md`、`docs/demo_script.md`、`workflows/01_triage_and_draft.json`，以及 `evidence/S6/` 下说明允许改或新建的那些。"不动"清单里的文件（`docs/contract.md`、`prompts/`、`data/`、`scripts/`、`retest/`、`retest2/`、`rescore/`、两份判读、用户的表和裁定、监工的文件、`workflows/02`、`03`、`99`）一个都不在里面。

**坏样本**：两个新加检查的那部分各做了两个坏样本，都在临时目录的副本里跑，仓库里的文件没动。没改的副本上，两条都退出 0，`rows_end.json` 和仓库里的逐字节相同。

| 坏样本 | 命令 | 退出码 | 报的问题 |
|---|---|---|---|
| README 副本第 186 行 (B) 里改一个字（`02` 改成 `0Z`） | `check_part2_sentences.py` | 1 | `(B) … found 0 time(s)`，`problems: 2` |
| README 副本第 185 行锚点后面多一个空格 | `check_part2_sentences.py` | 1 | `(A) … right after its anchor: no`，`problems: 1` |
| `demo_drafts` 原始内容副本里，`E-001` 的 `review_note` 多一个字母 | `make_rows_end.py` | 1 | 一处多出来的差异，一处缺了的预计差异 |
| `demo_drafts` 原始内容副本里，`E-002` 的 `status` 改成 `approved` | `make_rows_end.py` | 1 | `unexpected cell difference: … E-002 … status` |

## 4. (B) 用的是哪一段

`brief_part2b.md` 第 5.2 节原来让 (B) 的最后一句在两种说法里选一种，按 `01`、`02`、`03` 的更新时间来选。补充 1 第 1 节 C 换掉了整段，新的一段只讲 `01`，并写明 `02`、`03` 没有再保存过，所以没有二选一。README 第 186 行照抄了补充 1 第 1 节 C 的代码块，`check_part2_sentences.py` 也从那个代码块里取 (B)。每一句对的是执行者自己读回的什么，在 `readme_claims.md` 第 13 节。

## 5. 和 `brief_part2b.md` 第 1 节对不上的地方

1. **`02`、`03` 没有被界面保存过。** 第 1 节以为 `01`、`02`、`03` 都被保存过。实际读回的 `02`、`03` 和仓库里的导出逐字节相同，更新时间都在 12 月 12 日。执行者停下来问了，监工在补充 1 里答复：第 1 节那张表是拿用户下载的文件比的，不是 n8n 里存的样子。之后照补充 1 做：只重新导出 `01`，脚本不改，(B) 换段。
2. **`retest2/rows.json` 里 `demo_inbox` 的抄本只有 3 列**（`email_id`、`status`、`run_id`）。这不是第 1 节的事实错了，是比对的方法要跟着改：这 3 列和抄本比，另外 5 列内容（`from_email`、`from_name`、`subject`、`body`、`received_at`）和 `data/demo_inbox.csv` 比（`rows_end.md` 第 2 节）。两边都没有差异。
3. **两张表第一次读取断了。** `demo_run_log`、`demo_test_results` 第一次读取时连接器断开（`ECONNRESET`，没有返回内容），各重读了一次。重读拿到的行数和表上记的行数相同（`rows_end.md` 第 1 节）。

别的事实都和第 1 节相同：

- 表的差异只有 `E-007`、`E-001` 两行各 3 列，外加 2 行 `review` 日志。
- 2026-12-13T13:33Z 之后，`03` 有 3 次执行，`01`、`02` 没有执行。

## 6. 留给监工和用户的

- **S6-5**：和用户从界面下载的文件比对（执行者没读那些文件）。
- **S6-6**：录屏画面是不是只出现作品文件夹里的东西（执行者没看过录屏）。
- **S6-4**：导入演练。
- **`binaryMode`**：设置里没有这一项时，运行时按什么跑，源码里只查到编辑器那一边（`reexport.md` 第 3.1 节）。
