# pairing_fix 验收记录

- 执行者：模型 Opus 5.5（`claude-opus-5-5`），推理强度 xhigh（取自派活信息：model=claude-opus-5-5，effort=xhigh）。
- 开始：2027-01-01T12:34:13Z（`date -u`）。
- 结束：2027-01-01T13:20:35Z（`date -u`，最后一次提交之前取的）。
- 分支 `fix-pairing`，从 `main` 的 `3f8fbcb` 开出。重现的证据和脚本在提交 `afe07ac` 里，那时 `01` 还没改。改 `01`、README、合同和其余证据在这之后的一个提交里；本文件在那个提交里面，写不进它自己的哈希，哈希见给监工的报告。
- 监工定的两件事在 `brief_addendum1.md`（写法照 R1 的记录；合同第 1 节三句做最小改动）。
- 返工 1（审查第 1 轮，`reviews/pairing_fix_r1.md`；返工说明 `brief_rework1.md`）：开始 2027-01-01T13:52:21Z（`date -u`），结束时间和逐条的处理在 `rework1.md`。这一轮没改 `workflows/`，没有重跑 R1 到 R7；改了几句和记录对不上的话、比对脚本、重跑说明，并照重跑说明从零演练了一次（演练的执行不算 PF-1 到 PF-4）。下面标〔返工 1〕的是这一轮改的。

下面说的 R1 到 R7、#1 到 #9 是 `runs.md` 里的执行序号。这个文件里的数字都指向别的文件，原数只写在那些文件里。

## PF-1 到 PF-7

| 项 | 结论 | 证据 |
|---|---|---|
| PF-1 修之前按场景 A 跑，看得到配错 | 满足 | R1（#2）：`results/R1/compare_output.txt`（退出 1，问题清单）；逐轮的情况在 `results/node_items.md` 第 2 节 |
| PF-2 修之后按同样的顺序跑，都在自己名下，不重复、不遗漏 | 满足 | R2（#4）：`results/R2/compare_output.txt`（退出 0）。〔返工 1〕用加了检查的 `compare.py`（`--scenario` 必须给；执行状态、`Pre-check` 每轮收到的邮件、跑之前的收件表、`Start Run` 的批次号、收件行的列、工具和模型节点的次数）重新生成，仍退出 0，内容和上一轮一样（`make_compare_outputs.py`）；R1 到 R7 的 `run.json` 从原始记录补了 `start_run_id` 和 `rounds`（`runs.md`） |
| PF-3 空邮件放中间、放最后，超长的放最前 | 满足 | R3、R4、R5（#5 到 #7）：`results/R3/`、`results/R4/`、`results/R5/` 的 `compare_output.txt`（都退出 0）。〔返工 1〕同 PF-2，用加了检查的 `compare.py` 重新生成，仍都退出 0。`compare.py` 现在按 `--scenario` 给的文件判，不看 `run.json` 里写的场景：R3、R4 当成 A 去判都退出 1（`results/bad_samples/outputs.txt` 的 S4） |
| PF-4 20 封修之前、修之后各跑一次，逐行相同 | 满足 | R6（#3）、R7（#9）：`results/PF4/compare_output.txt`（退出 0）。〔返工 1〕`compare.py pf4` 现在比整行（两边的列要一样，缺一列和那一列是空值不算一样），还查两次的执行状态、跑之前的收件表等于 `scenarios/inbox_20.json`、三张表各 20 行且 20 个编号各一次；重新生成仍退出 0 |
| PF-5 `01` 和 `main` 只差 13 处，没有 `.item.json`，02、03、99 没改 | 满足 | `diff_check.md`（`check_pf5.py` 的输出，退出 0） |
| PF-6 `check_redlines.py` 和 `check_readme.py` 都通过 | 满足 | `checks.md`（两种模式的红线自检和 `check_readme.py`，都退出 0） |
| PF-7 README 加英文说明；写明以后改 `01` 要重跑 PF-2 | 满足 | README 第 196 行（新条目），第 136、138、195 行的最小改动；`docs/contract.md` 第 1 节三句和新加的第 11 节；逐句依据在 `readme_changes.md`。〔返工 1〕README 第 136、138、196 行和合同第 19 行、第 11 节 "The test" 按审查第 1 轮改窄、改准；改了哪几句、依据和逐句的量词核对在 `rework1.md`，原句、新句和依据在 `readme_changes.md`（标〔返工 1〕）。合同第 11 节指向的 `RERUN.md` 改写以后照它从零演练了一次：删掉上一轮的实例，按第 1 到 6 步重建、跑场景 A 到 D 和 20 封。第 2 块第一次退出 1，改了等待循环，用第 9 块删掉起了一半的容器和数据卷，再从第 1 块重来，这之后第 1 到 8 块都退出 0〔返工 1 补充：原来写的是"各块都退出 0（第 2 步改过一次）"，照 `brief_rework1b.md` 第 2 节改〕；场景 A 的比对退出 0（`results/rehearsal/blocks.md`；演练的执行 H1 到 H6 不算 PF-1 到 PF-4）〔返工 2，审查第 2 轮〕README 第 136 行和合同第 19 行各改了一句（P0-1）；`RERUN.md` 的导言、第 2 块的结尾和说明、演练一节改了（P0-3、P1-1）：第 2 块试满 180 次还没就绪时，现在打印一句话并退出 1。改完以后的第 2 块没有在容器上跑过，只过了 `zsh -n` 和替身测试（`test_rerun_wait.py`，4 个情况，`results/rerun_wait_test.txt`）。改了哪几句在 `rework2.md`。 |

### R1 每封的实际结果（修之前，场景 A，顺序 Z-1 Z-2 Z-3 Z-4）

原文是 `results/R1/compare_output.txt` 第 3 到 7 行的表，行本身在 `results/R1/after.json`：

- Z-1（正文为空，没过预检）：自己的草稿行（`escalated`）和日志行，标成 `processed`。正确。
- Z-2：2 行草稿、2 行日志，一行是自己的内容，一行是 Z-3 的内容；标成 `processed`。
- Z-3：草稿和日志是 Z-4 的内容；标成 `processed`（是在 Z-4 那一轮被标的）。
- Z-4：没有草稿，没有日志，还是 `pending`。

怎么错的（`results/node_items.md` 第 2 节）：第 3 轮（Z-3）和第 4 轮（Z-4）的 `Agent Result` 输出的 email_id 是 Z-2 和 Z-3，内容是本轮的邮件。〔返工 1〕`Write Log` 四轮取到的都是本轮的 `Triage Result`（每轮写下的 reason 是本轮那封的，和上一轮的不一样），第 3、4 轮把错的 email_id 带了下去。`Mark Processed` 第 1、2、4 轮更新到的行是本轮 `Triage Result` 里的编号（Z-1、Z-2、Z-3）；第 3 轮本轮和上一轮的编号都是 Z-2，那一行第 2 轮已经是 `processed`，这一轮没有更新到行，从记录分不出它读的是哪一轮。`Agent Error Result` 没有跑。

判"重现出来了"之前确认的三件事（简报第 2 节）：

1. 假模型那一轮真的让工具节点跑了：R1 里 n8n 跑了 `search_faq`、`lookup_order` 两个工具节点（`runs.md` 第 10 行的各节点次数）。假模型第 2 轮收到的工具结果里有对的订单号和 FAQ 编号，`compare.py` 核对了这一点；R1 的问题清单里没有这一类问题（`results/R1/compare_output.txt`）。
2. 容器里的版本是 3.6.5：`env.md` 第 41 到 43 行。
3. 邮件按场景 A 的顺序处理：`results/node_items.md` 第 2 节，`Pre-check` 四轮依次是 Z-1、Z-2、Z-3、Z-4。

## 第 0 节保证的 5 点各自怎么核对的

1. **修之前按场景 A 跑，看得到配错。** `compare.py scenario` 从场景文件、回答表和 `data/` 的 CSV 推出每封该有的行，再和 R1 之后的三张表逐封、逐列比，还比对假模型收到的请求。R1 退出 1。为了确认比对脚本真能抓到错，`make_bad_samples.py` 从通过的 R2 做了 4 份故意做坏的结果（草稿换了 email_id、删掉一行日志、收件表留成 `pending`、多一行），从 R7 做了 1 份（改了一行的 reason）。5 份都让它退出 1，没坏的 R2 退出 0（`results/bad_samples/outputs.txt`）。〔返工 1〕`make_bad_samples.py` 改成在临时文件夹里做样本、做完删掉，不再写仓库里的样本文件夹；现在一共 27 个情况（〔返工 1 补充〕加了 X1、X2：R2 的一行草稿、一行日志各多一列，都退出 1，`brief_rework1b.md` 第 3 节）：没坏的 R2 到 R5（退出 0）、R1（退出 1，而且不是因为新加的几项）、原来的 5 份、审查点名的 S1 到 S7 和 P1 到 P3（批次号空或换成别的、收件行少一列、跑之前的正文改了、`run.json` 缺执行状态、缺 `rounds`、缺 `node_runs`、`search_faq` 次数为 0、R3 和 R4 当成 A 判、pf4 一边的行多一列空值或两边各少同一封），还有 R7 只改时间的对照（退出 0）。27 个都和预期一样：每份坏样本都退出 1，问题行里有它该抓的那一项（有的样本同时报了别的项，见 `results/bad_samples/outputs.txt`）。
2. **修之后场景 A 到 D，都在自己名下，不重复、不遗漏。** 同一个 `compare.py scenario` 判 R2 到 R5，都退出 0。它判的是：每封草稿 1 行、日志 1 行；内容是自己的；`run_id`、`draft_id` 是这一次的；收件表是 `processed`，带这一次的 `run_id`；没有场景以外的行；没过预检的那封没有请求过假模型；别的每封的请求轮数和工具调用与回答表一致。〔返工 1〕又加了：执行状态是 `success`；`Pre-check` 每轮收到的邮件按 `received_at` 排；跑之前的收件表逐行逐列等于场景文件；"这一次的 run_id" 必须等于 `Start Run` 在这次执行里给出的批次号（`run.json` 的 `start_run_id`，不能缺、不能空）；收件行的列和场景文件那一行一样；〔返工 1 补充〕草稿行、日志行的列正好是这张表该有的列，多一列、少一列都报；`Claude Model`、`lookup_order`、`search_faq` 的运行次数和从回答表推出来的一样，假模型收到的请求数等于 `Claude Model` 的次数。`run.json` 缺了哪一项都算不通过。逐项和合同第 11 节 "The test" 对应（`readme_changes.md` 第 6 节第 10 句）。
3. **20 封修之前、修之后逐行相同。** `compare.py pf4` 比 R6 和 R7 的三张表，去掉编号、时间、耗时几列（哪几列见 `readme_changes.md` 第 4 节第 14 句），逐行比较，还逐封比对假模型收到的请求序列；退出 0。故意改了一行 reason 的坏样本让它退出 1（第 1 点）。〔返工 1〕现在比整行（列的集合也要一样），并查两次都是 `success`、跑之前的收件表都等于 `scenarios/inbox_20.json`、每张表 20 行且 20 个编号各一次。P1 到 P3 三份坏样本（一边的一行草稿多一列空值、一边的一行收件行多一列空值、两边各少同一封 E-005）都让它退出 1；R7 只改时间的对照退出 0。
4. **`01` 只差 13 处，另外三份没改。** `check_pf5.py` 对 `3f8fbcb` 的文件做这两种字节替换，结果和现在的文件逐字节相同；每个节点的替换处数和简报第 3 节的表一致；`.item` 出现 0 次；`02`、`03`、`99` 和 `3f8fbcb` 逐字节相同（`diff_check.md`）。这个分支改动和新加的文件都在简报第 8 节第 6 点的名单里：README.md、docs/contract.md、evidence/S6/readme_numbers.md、evidence/S6/check_part2_sentences.py、workflows/01_triage_and_draft.json，其余都在 evidence/pairing_fix/ 下（`git diff --name-only main` 和 `git status` 列出的，提交前看过）。〔返工 1〕现在 `git diff --name-only main` 还列出 `reviews/pairing_fix_r1.md`，是监工在 `0e6bdf3` 提交的审查报告；这一轮执行者新加的文件都在 evidence/pairing_fix/ 下，改的 evidence/pairing_fix/ 以外的文件只有 README.md、docs/contract.md、evidence/S6/readme_numbers.md、evidence/S6/check_part2_sentences.py（返工说明第 0 节点名的四个）。`results/bad_samples/` 下 `d06257d` 的 5 个样本文件夹留着没删，现在的 `make_bad_samples.py` 不读也不写它们（`results/bad_samples/outputs.txt` 开头写了）。
5. **README 和合同里讲到这件事的每一句话都成立，每一句有出处。** 改过的和新加的每一句，在 `readme_changes.md` 里列了原句、新句和依据，依据指到文件、执行和行。README 里带 `export`、`byte for byte`、`tested`、`item link` 的句子逐句看过（`readme_changes.md` 第 7 节）。合同里讲 item link 和"怎样找到当前这封"的句子也逐句看过（第 5 节末尾），只有第 1 节那三句要改。机器检查：`check_readme.py`（带数字的行都在 `evidence/S6/readme_numbers.md` 里，四个生成块没变）、`check_part2_sentences.py`（最后一条逐字对上；〔返工 1〕五对新旧句现在从 `brief_rework1.md` 第 6 节读，不从 `readme_changes.md` 读）、`check_data.py`（清单引用的合同原文）都退出 0（`checks.md`）。`check_part2_sentences.py` 把新句子改一个词就退出 1（`results/check_part2_negative.txt`）。〔返工 1〕`test_check_part2.py` 现在 4 个情况：原样（0）、README 改一个词（1）、`brief_rework1.md` 第 6 节的新句改一个词（1）、审查者的样本（1）。

## 没测到

PF-1 到 PF-4 都只用了假模型（`fake_model.js`，按 email_id 回固定的工具调用和最后答复），跑在本机 Docker 里临时的 n8n 3.6.5 上，数据都是假的。

简报第 0 节的"不保证"，照抄：

- 真模型下的表现；
- 别的 n8n 版本（最终复测跑在 n8n Cloud 3.5.8 上）；〔返工 1：监工已在 `brief_rework1.md` 第 1.4 节更正这一句：3.5.8 是 2026-12-14 在设置页上看到的版本，最终复测那天的版本没有记录。原句照抄留着。〕
- 第 5 节四个场景以外的顺序和组合（比如连着两封不经过 AI 的、模型出错的邮件夹在中间）；
- `02`、`03`、`99` 三个工作流；
- 用户现有 n8n 里的那份 `01`（这次不动它）。

关于"最终复测跑在 n8n Cloud 3.5.8 上"：我手里的记录只有 2026-12-14 在设置页上看到的 3.5.8（`evidence/S6/brief_part2c.md` 第 19 行），12 月 13 日那天的版本没有记录。所以 README 里照第 145 行写成 "the version of the n8n Cloud project this demo was built in"（`readme_changes.md` 第 4 节第 8 句）。

我自己知道的，再加这些：

- `Agent Error Result` 那一处改动，修之前、修之后都没有被任何一次执行跑到（`results/node_items.md` 第 1 节：8 次执行里都是 "not run"）。
- 后面的邮件都不用工具的批次没有试过。R1 里没过预检那封后面的三封都调了工具；配错是不是要"后面有一封用过工具"才出现，没有分开试。
- 一轮带多于一封邮件的情况没有试过。修法靠的是 `Next Email` 每轮只带一封（默认批量 1）；有人把批量改大，`.first()` 会让同一轮的第二封以后都取到第一封的数据。这是照 n8n 的代码推的（`readme_changes.md` 第 6 节第 3 句），没有跑过。
- 修之前的版本只跑了场景 A 和 20 封。B、C、D 在修之前会不会配错，没有跑。
- 注入模型故障（`Test Settings` 的模型故障名单）没有用过；20 封里 E-020 的工具故障照导出的默认值注入了，修之前、修之后结果一样（PF-4）。
- 改完以后的 `01` 只通过 n8n 的内部接口 `POST /rest/workflows` 导入过临时 n8n，读回来和文件一致（`test_copy_check.md`）。没有照 README Import 一节的界面步骤导入过，也没有在 n8n 编辑器里打开、保存过。
- 三张便签（`Note Core`、`Note Output`、`Note Log`）里讲 item link 的句子没改（简报第 3 节），现在和做法对不上；README 新条目里照实写了。
- README Adapting 和合同第 1 节里讲换掉输入、输出要满足什么的句子，是照改完以后的文件推的；换掉输入、输出这件事没有做过，也没有测过（README 原有的 "This swap has not been built or tested."）。〔返工 1〕这几句现在写了三个条件：留着 `Start Run`；邮件仍经 `Next Email` 每轮送来 1 封；换掉 `Write Draft` 的步骤每封邮件往下交 1 项。这三个条件够不够，同样没有测过。
- 最终那一轮 20 封的真模型测试（2026-12-13）没有重跑，README 的测试数字是修之前那个版本的。
- 另一个仓库里的 Gmail 版有同样的写法，这次没改（简报第 8 节第 5 点）。
- 〔返工 1〕`RERUN.md` 的演练里没有照原样跑到的：修之前的版本跑场景 A 会退出 1 这一句（没有命令块跑它，证据仍是 R1）；第 1 步"端口被占用"时的拒绝（只试了"状态文件已存在"时的拒绝，退出 1）；最后的清理一块（演练实例照返工说明留着没删；清理一块在演练开头照原样跑过两次）。`results/rehearsal/blocks.md` 最后一节。
- 〔返工 1〕演练实例上，执行者没有再逐格核对三张固定数据表和 CSV，也没有在容器里跑 `n8n --version`（版本是第 2 块从启动日志里读的）。〔返工 2，审查第 2 轮 P0-2〕监工之后抽查时在这个容器里跑过 `n8n --version`，打出 3.6.5，并数过这三张表的行数（30、12、20），没有逐格核对（`supervisor_check.md` 第 10.4 节；`env.md` 最后一节）。
- 〔返工 2〕`RERUN.md` 第 2 块改完以后的版本没有在容器上跑过（演练跑的是它之前的两版）；只过了语法检查和替身测试（`results/rerun_wait_test.txt`）。

## 对临时 n8n 和 docker 做了什么

每一个写操作按时间列在 `writes.md`，每一次执行列在 `runs.md`（开始了 8 次执行，算数的 7 次是 R1 到 R7；另有 1 次尝试没有开始执行）。环境和做法在 `env.md`。〔返工 1〕跑 R1 到 R7 的那个实例（容器和数据卷 `n8n-pairing-test`）在演练的第一步删了（2027-01-01 14:18:39 UTC，删之前核对了名字、标签和本机 8 份原始记录）；演练用同样的名字从零建了一个新实例，跑了 6 次执行（`runs.md` 最后一节 H1 到 H6），返工 1 交付时开着（由监工在证据存好以后删，简报第 4 节第 5 点）。删了什么、建了什么在 `writes.md` 最后一节；两个实例的异同在 `env.md` 最后一节。容器 `n8n`、`n8n-rehearsal` 和数据卷 `n8n_data`、`n8n_rehearsal` 只按名字列过，没停、没改、没进去读。〔返工 2〕这一轮执行者没有对临时 n8n 和 docker 做任何操作：没有调 `docker`，没有向 n8n 发请求。
