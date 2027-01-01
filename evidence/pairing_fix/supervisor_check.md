# pairing_fix 监工抽查记录

> 监工（Fable 5.2）2027-01-01 13:22 到 13:31 UTC 做的，执行者交付（提交 `d06257d`）之后、送审之前。监工用的脚本都是自己另写的，放在系统临时目录，不进仓库；没有重跑执行者的生成脚本。对临时 n8n 只做了读（用执行者留的只读 key 发 GET 请求，另有 `docker ps`、`docker inspect`、`docker volume inspect` 和一次 `docker exec … n8n --version`）。没有碰容器 `n8n`、`n8n-rehearsal` 和它们的数据卷，没有调 n8n 连接器。

## 1. 交了什么

- `main..fix-pairing` 共 4 个提交：`e0275f4`（简报）、`afe07ac`（重现和 R6，`01` 还没改）、`321a4a4`（简报补充 1）、`d06257d`（13 处、README、合同、其余证据）。作者和提交者都是代号，时间都是 `+0000`。
- `evidence/pairing_fix/` 以外改了 5 个文件：`workflows/01_triage_and_draft.json`、`README.md`、`docs/contract.md`、`evidence/S6/readme_numbers.md`、`evidence/S6/check_part2_sentences.py`。都在简报第 8 节第 6 点的名单里（合同第 1 节是补充 1 加进去的）。
- 执行者自报 Opus 5.5 / xhigh；Orca 的回执里配置和实际运行的都是 `claude-opus-5-5`、`xhigh`，对得上。

## 2. PF-5：监工自己比的

另写脚本比 `3f8fbcb` 和 `fix-pairing` 上的 `workflows/01_triage_and_draft.json`：

- `3f8fbcb` 那份里 `$('Pre-check').item.json` 2 处、`$('Triage Result').item.json` 11 处，共 13 处；把这两种写法整体换成 `.first().json` 以后和现在的文件逐字节相同。文件从 45418 字节变成 45457 字节，多 39 字节，正好是 13 处各多 3 个字节。
- 按解析后的内容逐个节点、逐个值比：有差别的值只在 4 个节点里，处数是 `Agent Result` 1、`Agent Error Result` 1、`Write Log` 10、`Mark Processed` 1；每一处差别都只是上面那种替换。顶层别的键、节点名单、连线没有差别。
- 现在的文件里 `.item` 出现 0 次。两个代码节点里的 `try {` 和 `} catch (e) {` 都还在。5 张便签和 `3f8fbcb` 的完全一样。
- `workflows/` 下另外三份和 `3f8fbcb` 逐字节相同，文件名单没变。
- 脚本自己验过：拿 `3f8fbcb` 和它自己比，退出 1。

执行者的 `check_pf5.py` 监工也跑了一次，退出 0。

## 3. PF-6 和别的检查（都按退出码）

- `python3 scripts/check_redlines.py .`：退出 0。`python3 scripts/check_redlines.py . --range main..HEAD`：退出 0。
- `check_readme.py`、`check_data.py`、`check_prompt.py`、`check_segments.py`、`check_scorer.py`、`check_review.py`、`evidence/S6/check_part2_sentences.py`：一条一条跑，都退出 0。派活之前监工在 `3f8fbcb` 上跑过同样这 7 个，也都退出 0。
- 分支的全部改动里搜了本机路径、用户名、`example` 以外的邮箱域名、长得像密钥的字符串（`n8n_api_`、`eyJ`、`sk-ant` 开头的）：没有。拿临时 n8n 里 2 个工作流和 7 张表的编号到仓库里逐个搜：没有。

## 4. 从临时 n8n 读回来，和证据对

环境：容器 `n8n-pairing-test`，镜像 `n8nio/n8n:3.6.5`，`n8n --version` 打印 3.6.5；2027-01-01 12:37 UTC 建的；端口只绑在 `127.0.0.1`；没有重启策略；挂的数据卷是同名的那一个；容器和数据卷都带标签 `purpose=pairing_fix`。

读了什么：执行列表、全部 8 次执行的完整记录、2 个工作流、7 张表的行。

1. **执行列表**：8 次，都是 `success`、`manual`，先后顺序和 `runs.md` 里开始了执行的 8 行一致（debug1、R1、R6、R2、R3、R4、R5、R7）；每一次实例记的开始时间比 `runs.md` 里的晚不到 2 秒（`runs.md` 记的是脚本发起的时间）。
2. **存在 n8n 里的两个工作流**：都没有激活。和仓库里的文件比（修之前的比 `3f8fbcb`，修之后的比 `fix-pairing`），各节点只差 `Claude Model` 的凭证（节点编号没有比），连线相同，工作流名字不同。和仓库里的两份测试副本比，也只差凭证那一项（仓库里的副本只写了凭证的名字，没有编号）。
3. **执行记录里存的工作流快照**（R1、R2、R3、R5 四次）：仓库文件里每个节点的每个值，快照里都有而且相同；快照比文件多 50 个值（n8n 填上的默认值和凭证）。8 次执行的快照里 `.item.json` 的个数：debug1、R1、R6 是 13，R2、R3、R4、R5、R7 是 0。
4. **R1 逐轮**（监工自己从原始记录里取的）：

   | 轮 | 这一轮的邮件（`Pre-check` 的输出） | `Triage Result` 里的 email_id | `Triage Result` 里的 reason 是哪封的 | `Write Draft` 写的 email_id | `Write Log` 写的 email_id 和 reason | `Mark Processed` 更新到的行 |
   |---|---|---|---|---|---|---|
   | 1 | Z-1（没过预检） | Z-1 | 预检的那句话 | Z-1 | Z-1，预检的那句话 | Z-1 |
   | 2 | Z-2 | Z-2 | Z-2 | Z-2 | Z-2，Z-2 的 | Z-2 |
   | 3 | Z-3 | Z-2 | Z-3 | Z-2 | Z-2，Z-3 的 | 没有 |
   | 4 | Z-4 | Z-3 | Z-4 | Z-3 | Z-3，Z-4 的 | Z-3 |

   四轮里 `Write Log` 写的 email_id、`reason`、`tools_used`、`route`、`status`、`tool_calls` 都和同一轮 `Triage Result` 里的一样（按完整的值比的）；R2、R3、R5 的各轮也是。这和 `results/node_items.md` 第 2 节、README 新条目里 R1 的说法一致。有一处证据分不出来，照实写：第 3 轮 `Mark Processed` 要标的是 Z-2，本轮的 `Triage Result` 和上一轮的 `Triage Result` 里 email_id 都是 Z-2，所以这一轮看不出它取的是哪一轮的；第 1、2、4 轮它更新的都是本轮 `Triage Result` 里的那个编号。
5. **R2、R3、R5 逐轮**：每一轮 `Triage Result`、`Write Draft`、`Write Log` 里的 email_id 都是这一轮的邮件，`Mark Processed` 更新的也是它。
6. **8 次执行都看了的**：`Agent Error Result` 一次都没跑；`Pre-check` 每次运行都只有 1 项；轮数是 1、4、20、4、4、4、4、20（按上面列表的顺序）；模型节点的运行次数是 2、6、37、6、6、6、6、37；`lookup_order` 是 1、1、12、1、1、1、1、12；`search_faq` 是 0、2、12、2、2、2、2、12。R1 里 `lookup_order` 那 1 次输出 1 项，`search_faq` 的 2 次各输出 2 项：工具节点是 n8n 真的跑的。
7. **`Next Email` 的批量**：仓库文件里这个节点的参数只有 `options: {}`；R2 的执行快照里 n8n 填上的是 `batchSize: 1`。README 里 "keeps its default batch size, 1" 对得上。
8. **存下来的表和实例里的表**：实例里现在的 `demo_drafts`、`demo_run_log`、`demo_inbox`（各 20 行，去掉系统列）和 `results/R7/after.json` 完全相同，顺序也相同。另外四张表的行数：`demo_orders` 30、`demo_faq` 12、`demo_expected` 20、`demo_test_results` 0。
9. **存下来的行和原始执行记录**：R1、R2、R5 三次，执行记录里 `Write Draft`、`Write Log` 各次输出的行（去掉系统列）和 `results/<次>/after.json` 里的 `demo_drafts`、`demo_run_log` 完全相同（各 4 行）；`run.json` 里各节点的运行次数、开始时间和执行记录相同。

## 5. PF-1 到 PF-4：监工另写的比对和坏样本

- 另写一个判读脚本（只吃 `results/` 里存的文件、场景文件和 `answers_4.json`），和执行者的 `compare.py` 各跑一遍：

  | | 监工的脚本 | 执行者的 `compare.py` |
  |---|---|---|
  | R1（修之前，场景 A） | 退出 1 | 退出 1 |
  | R2、R3、R4、R5 | 都退出 0 | 都退出 0 |
  | R6 对 R7（20 封） | 退出 0 | 退出 0 |

  监工的脚本在 R1 上数出的问题是 19 条，执行者的是 17 条：两个脚本拆条的办法不一样，点到的是同样三件事（Z-2 多一行草稿和一行日志而且内容是 Z-3 的、Z-3 的行是 Z-4 的内容、Z-4 没有行而且还是 `pending`）。
- R6 对 R7：`demo_drafts` 20 行对 20 行、`demo_run_log` 20 行对 20 行，按写入顺序逐行比；`demo_inbox` 20 行按 email_id 比；假模型的请求 37 次对 37 次。没比的列只有 `run_id`（`draft_id` 里的 `run_id` 换成占位以后照比）、`created_at`、`logged_at`、`duration_ms`。R7 的日志里 `status` 是 `ok` 的 19 行、`error` 的 1 行。
- 监工另造 14 个样本喂给执行者的 `compare.py`（在系统临时目录里改副本，和执行者自己那 5 个坏样本不一样）：
  - 从 R2 改的 8 个坏样本：两封的草稿正文对调（编号不动）、一行日志的 `tools_used` 改掉、`tool_calls` 里的订单号改掉、一行日志多出一份、一封的收件行换成别的 `run_id`、一行草稿的 `draft_id` 结尾换成别的邮件、一行日志的 `reason` 换成别的邮件的、请求记录里加一条 Z-1 的请求。8 个都退出 1。
  - 从 R7 改的 4 个坏样本（和 R6 比）：改一格 `reason`、两行草稿对调、一行日志的 email_id 改掉、一封的收件行留成 `pending`。4 个都退出 1。
  - 2 个对照：原样的 R2 退出 0；R7 只改时间和耗时，和 R6 比仍然退出 0。

## 6. README 和合同：逐句对

监工逐句读了 README 第 136、138、195、196 行和合同第 1 节那一段、第 11 节的全文，每个说法对的是下面这些：

- 第 136、138 行和合同第 1 节：`Write Log`、`Mark Processed` 现在读的是 `$('Triage Result').first()`，对的是文件（第 2 节）。"因为循环每轮只带一封"对的是第 4 节第 6、7 点。
- 第 195 行："3 kinds"、第三件事在这一条里点了名，所以 "Apart from the changes named in this item …" 仍然成立；`01` 这份文件上一次改动是提交 `3e12a88`（2026-12-14 22:29 UTC，改布局以后的导出），第三件事在它之后；测试副本用假模型跑过、`02` 没有跑，对的是第 4 节第 1、2 点（实例里只有那两个测试副本）。
- 第 196 行：R1 的经过和结果对的是第 4 节第 4 点和第 5 节；"`Agent Error Result` did not run … in any other run" 对的是第 4 节第 6 点；"None of the 20 test emails fails the pre-check" 是监工派活之前用脚本数的（`data/demo_inbox.csv` 20 封，正文 76 到 362 个字符，没有空的）；"4 orders … each gave every email exactly 1 row …" 对的是 R2 到 R5；"wrote the same rows apart from ids, times and durations" 对的是第 5 节；"the December 14, 2026 export" 对的是 `3e12a88` 的日期；三张便签没改对的是第 2 节，这三张便签里确实还写着 item link（派活之前监工搜过）。
- "the earlier test runs did not meet this case"：以前几轮整轮跑的都是这 20 封。S3 的执行 F 跑过两封没过预检的构造邮件，那次的判法要求模型节点没有跑（`evidence/S3/brief.md` 第 91、104 行），验收记的是通过（`evidence/S3/acceptance.md`），所以那一次也没有"预检拦下一封之后又有邮件用工具"的情况。别的阶段的调试执行监工没有逐次查。
- 合同第 11 节："The copy differs from the workflow only in its name and in the credential of `Claude Model`" 对的是第 4 节第 2 点；它说 `compare.py` 查的那几样，对的是第 5 节的坏样本。
- `evidence/S6/check_part2_sentences.py` 的改动：只在 (B) 项里加了一步，从 `readme_changes.md` 第 2 节读 5 对新旧句子，每个旧句在那一条里必须正好出现一次，换完以后仍然要和 README 的一整行相等。监工读了这 13 行改动，没有看到放松别的判断。执行者在临时副本里把新句子改一个词、它退出 1 的记录在 `results/check_part2_negative.txt`，监工没有重做。

## 7. 简报里监工写错或没核的，照实记

1. 简报第 2 节和第 7 节第 1 点照抄了另一个对话的说法（"`$('Pre-check').item` 和 `$('Triage Result').item` 都会取到更早的一封"）。R1 里取错的只有 `Agent Result` 对 `Pre-check` 的那一处。执行者停下来问了，补充 1 改成照 R1 写。
2. 简报第 7 节第 4 点写"合同别的地方不动"，漏了合同第 1 节三句讲 item link 的话（监工搜的时候只看了每行开头）。执行者停下来问了，补充 1 定了做最小改动。
3. 简报第 0 节写"最终复测跑在 n8n Cloud 3.5.8 上"，监工没有核。执行者查到的记录只有 2026-12-14 设置页上看到的 3.5.8，README 用的是 "the version of the n8n Cloud project this demo was built in"，和 README 原有的第 145 行一致。`acceptance.md` 的"没测到"里照抄了简报那一句，并在下面写明了这一点。

## 8. 监工定过的事（审查时照这些看）

- PF-3 的"放在中间"是场景 B（Z-2、Z-1、Z-3、Z-4）。算数的是 R1 到 R7，判法在简报第 5.5 节，都是任何一次执行之前定的。
- `docs/review_checklist.md` 是 `scripts/check_data.py` 生成的，不能手改，所以"以后改 `01` 都要重跑 PF-2"写在 `docs/contract.md` 第 11 节。
- 便签不改：PF-5 只许 13 处。三张便签里讲 item link 的句子现在和做法对不上，README 新条目里写明了，要不要另改由用户定。
- 补充 1 的两条。
- 改了一个以前的检查脚本（`evidence/S6/check_part2_sentences.py`），要单独报给用户。

## 9. 没抽查的

- `fake_model.js`、`pf_n8n.py`、`make_test_copy.py`、`node_items.py` 没有逐行读；它们产出的结果监工是另外从实例和存下来的文件核的（第 4、5 节）。
- `RERUN.md` 没有照着从零做一遍。
- `answers_20.json` 和 `evidence/S6/retest2/` 的关系没有核（简报里只是建议，不是要求）。
- R4、R6、R7 的逐轮内容没有像 R1、R2、R3、R5 那样逐轮看，只看了第 4 节第 6 点的那几个数和第 5 节的表。
- `readme_changes.md` 里每一句的依据，监工是自己另外对的记录（第 6 节），没有逐行核它写的行号。`evidence/S6/readme_numbers.md` 新加和改过的两行只看了 `check_readme.py` 的退出码和大意。
- `writes.md` 列的写操作没有逐条和实例对；对过的是结果（2 个工作流、7 张表、8 次执行）。
- 假模型现在还在不在跑没有看。

## 10. 返工 1 的抽查（2027-01-01 14:26 到 14:40 UTC）

审查第 1 轮不通过（`reviews/pairing_fix_r1.md`，P0 6、P1 3、P2 1）。10 条监工都认，返工说明 `brief_rework1.md`（`f7103be`）。执行者交回 `e556491`、`2ffdebc`。监工抽查后又提了三处小的（`brief_rework1b.md`，`722bd1f`），执行者交回 `cc70889`。下面是对 `cc70889` 这个头做的。监工自己的脚本和读回的记录在本机 `.local/pairing_fix/supervisor_readback/`，不进仓库。

### 10.1 没动的和检查的退出码

- `workflows/` 和 `d06257d` 相比 0 处不同。监工自己的脚本（第 2 节那个）再跑一遍：和 `3f8fbcb` 只差 13 处，四个节点 1、1、10、1 处，五张便签相同，另外三份导出逐字节相同。
- `f7103be` 之后，执行者没有改 `scripts/`、`data/`、`prompts/`、`reviews/`、`brief*.md`、`supervisor_check.md`；改的 `evidence/pairing_fix/` 以外的文件只有 `README.md`、`docs/contract.md`、`evidence/S6/readme_numbers.md`、`evidence/S6/check_part2_sentences.py`；没有删文件。
- 监工重跑，都退出 0：`check_pf5.py`；`scripts/check_redlines.py .` 和 `--range main..HEAD`；`check_readme.py`、`check_data.py`、`check_prompt.py`、`check_segments.py`、`check_scorer.py`、`check_review.py`；`evidence/S6/check_part2_sentences.py`；`test_check_part2.py`；`make_bad_samples.py`（27 个情况）；`make_compare_outputs.py --check`；`make_inputs.py --check`；`rerun_blocks.py check`。

### 10.2 `run.json` 新加的两项

R1 到 R7 的 `run.json` 和 `f7103be` 相比只多了 `start_run_id`、`rounds` 两个键，别的键没变。监工在原来那个实例删掉之前读回过 8 次执行（第 4 节），从自己那份拷贝里取了 `Start Run` 输出的批次号和 `Pre-check` 每次运行输出的邮件编号：7 次都和 `run.json` 里新加的两项相同。执行者的取法是读 `Pre-check` 每次运行的输入，监工读的是输出，两种取法结果一样。

### 10.3 比对脚本

读了 `compare.py` 和 `pf_n8n.py` 的改动。另写了 36 个情况（不和执行者的样本重复做法），在临时目录里做，都和预期一样：

- `scenario` 模式要退出 1 的 16 个：只改 `run.json` 的批次号；三张表整批换成另一个批次号而 `run.json` 不动；只改一行草稿编号的前缀；收件行多一列；跑之前草稿表不空；`rounds` 换了顺序；执行状态是 error；`lookup_order` 次数改成 2；请求记录少一行；R5（场景 D）当成 A 判；R2（场景 A）当成 D 判；跑之前收件表换了行序；`start_run_id` 缺了；批次号连 `run.json` 一起全置空；`node_runs` 里缺 `search_faq`；收件表前后都少同一列。不给 `--scenario` 退出 2。
- `pf4` 模式要退出 1 的 7 个：R7 一行日志少一列；R6 跑之前一封的正文改了；R7 执行状态是 error；两边都把 E-005 的行换成 E-006 的拷贝（仍是 20 行）；R7 一行草稿正文改了；R7 两行草稿换了位置；R7 一行收件行留成 pending。
- 对照 12 个：R2 到 R5 各对自己的场景、演练的 A 到 D 各对自己的场景、R6 对 R7、演练的前后两次 20 封、R7 只改时间和耗时，都退出 0；R1 对 A 退出 1。
- `e556491` 那一版，草稿行或日志行多一列时 `scenario` 模式仍退出 0（监工试出来的，补充第 3 条）。`cc70889` 以后监工再试 4 个多一列的样本，都退出 1。
- 仍然不查的：`scenario` 模式不看 `duration_ms` 的值（每次执行都不一样）。

### 10.4 从重建的临时 n8n 读回（只读 key）

- 容器 `n8n-pairing-test`：镜像 `n8nio/n8n:3.6.5`，2027-01-01T14:19:46Z 建的，标签 `purpose=pairing_fix`，不自动重启，端口只绑本机回环地址，挂的数据卷同名同标签。`docker exec n8n-pairing-test n8n --version` 打出 3.6.5。别的容器和数据卷监工只按名字列过：`n8n` 显示已运行 8 天，`n8n-rehearsal` 是监工接手之前建的，都没有重启过的迹象。
- 6 次执行，都是 success、manual。逐次和 `results/rehearsal/<标签>/` 对：执行状态、各节点运行次数、`Start Run` 的批次号、`Pre-check` 的顺序都相同；`Write Draft`、`Write Log` 每次运行的输出等于存下来的草稿行、日志行；`Agent Error Result` 6 次都没有运行；`Pre-check` 每次运行都是 1 项。执行自带的工作流快照：修之前那一次（before20）有 13 处 `.item.json`，另外 5 次是 0 处；快照里仓库文件的每个节点参数和全部连线都在。
- 2 个工作流（两个测试副本），都没有激活。现在三张表的内容等于最后一次执行（after20）存下来的 `after.json`；`demo_orders` 30 行、`demo_faq` 12 行、`demo_expected` 20 行、`demo_test_results` 0 行。
- 监工多做的一件，照实记：用只读 key 向建工作流的接口发过一次空的 POST，想看它是不是真的只读，回的是 HTTP 403，什么都没有写进去。执行者已经试过同样的事，这一次没有必要。

### 10.5 重跑说明

`RERUN.md` 里 9 个 `sh` 代码块，监工另外取出来各跑 `zsh -n`，都退出 0，里面没有尖括号占位。演练的顺序和退出码（`results/rehearsal/blocks.md`）和 `writes.md` 最后一节、第 10.4 节读回的 6 次执行的开始时间对得上。监工没有自己照着再跑一遍这些块。

### 10.6 S6 检查脚本

`check_part2_sentences.py` 的改动只有一处：五对新旧句改从 `brief_rework1.md` 第 6 节读（监工用脚本从 `d06257d` 的 `readme_changes.md` 第 2 节原样抄的，抄完核过：在 `main` 的那一行上依次替换五对，得到的就是现在 README 第 195 行）。在仓库的临时副本里试了 4 个情况：把第一对旧句放宽到旁边的日期、同时改 `readme_changes.md` 和 README，退出 1；只改 README 一个词，退出 1；第 6 节只剩 9 个代码块，退出 1；`readme_changes.md` 整个拿走，退出 0（脚本不再读它）。

### 10.7 改过的句子，逐句对记录

- README 第 196 行第 4 句（`Write Log`）：四轮读的都是本轮的 `Triage Result`，编号在第 1、2 封那两轮是对的，在第 3、4 封那两轮是错的。对的是第 4 节第 4 点。
- 第 5 句（`Mark Processed`）：第 1、2、4 封那三轮更新到的是本轮 `Triage Result` 里的编号（第 1、2、3 封）；第 3 封那一轮本轮和上一轮的编号都是第 2 封，那一行已经是 `processed`，没有行被更新，记录分不出它读的是哪一轮。对的是第 4 节第 4 点。
- 第 9 句 "the 5 full test runs over these 20 emails"：README 第 177 行原有的说法。监工查了 `evidence/S4/runs.md` 的 #7、#15、#19 和 `evidence/S6/runs.md` 的 #2、#8：5 次都是 E-001 到 E-020，开关是导出的默认值；`data/demo_inbox.csv` 最后一次改动（`b04f16e`，2026-12-11 08:54 UTC）在这 5 次之前；`Test Settings` 的三个开关和 `Select Emails` 的代码只能挑邮件、注入工具故障和模型故障，不改正文。
- 第 13 句 "4 scenarios"：A、D 顺序相同，D 只把第 1 封的正文换成超长的。对的是 R2 到 R5 的 `rounds` 和场景文件。
- README 第 136、138 行和合同第 19 行的两句：`Write Log` 读结果、`Mark Processed` 读 `email_id`；三个条件（留着 `Start Run`；邮件仍经 `Next Email` 每轮 1 封；换掉草稿的那一步每封往下交 1 项）。监工照导出文件核过连线和参数（`Next Email` 的循环输出接 `Pre-check`，没有写批量大小；`Triage Result` → `Write Draft` → `Write Log` → `Mark Processed` → `Next Email`；`Write Log` 的参数不读自己的输入）。这些条件是照文件推的，换输入、换输出没有做过，句子里写了没有测过。
- 合同第 11 节 "The test" 那一段：它说 `compare.py` 查的每一样，监工在第 10.3 节各有一个样本打过。
- `env.md`：两种工具都运行限定到 R1 到 R7，debug1 只跑了 `lookup_order`。对的是第 4 节第 6 点。"the same 17 environment variables" 监工数了 `RERUN.md` 第 2 节的命令，是 17 个。两份演练用的测试副本和 `test_copies/` 里的 sha256 相同。

### 10.8 私密内容

把本机存的密钥、密码、账号、工作流和凭证的编号、端口、登录会话共 40 个值，在 `main..HEAD` 新加的全部行里逐个搜：0 处命中。命中的只有各次执行的开始时间，那是证据本身。

### 10.9 这一轮监工定的，和写错的

- 合同第 11 节不把 R1 的细节抄进去，留概述加指向 README。这改了补充 1 第 1 节第 1 条对合同的要求。
- 为了照 `RERUN.md` 从零演练，允许执行者核对名字、标签和本机 8 份原始记录以后，同名删掉再重建临时容器和数据卷。这放开了简报第 4 节第 5 点"算数的 7 次执行必须都留在交付时的那个实例里"。R1 到 R7 跑的那个实例 2027-01-01 14:18:39 UTC 已经删了，它的执行记录现在只在仓库的 `results/` 和本机的两份拷贝里。
- 简报第 7 节第 9 点让检查脚本从执行者能改的 `readme_changes.md` 读新旧句，是监工定错的（审查 P2-1），这一轮改了。
- 执行者提的两件这次不改，汇报时交给用户定：合同第 19 行最后一句 "each note says which nodes to replace" 对 `Note Core` 说宽了（不是这次改动带出来的）；三张便签里讲 item link 的话。
- `results/bad_samples/` 下 `d06257d` 的 5 个样本文件夹留着没删，现在的脚本不读也不写它们。

### 10.10 这一轮没抽查的

- `RERUN.md` 的块监工没有自己再跑；演练是执行者跑的，监工核的是结果。
- `readme_changes.md`、`rework1.md` 里写的行号没有逐个核。
- `rerun_blocks.py`、`make_bad_samples.py`、`make_compare_outputs.py`、`make_runs_md.py` 没有逐行读，核的是它们的产出和退出码。
- 假模型在新实例里现在还在不在跑没有看。

## 11. 返工 2 的抽查（2027-01-01 14:48 到 15:29 UTC）

审查第 2 轮不通过（`reviews/pairing_fix_r2.md`，`9f5cf0a`：P0 4、P1 1；第 1 轮的 10 条都关了）。5 条监工都认。返工说明 2 是 `brief_rework2.md`（`1766fbf`），执行者交回 `70fabc9`。监工抽查后又提了一件（`brief_rework2b.md`，`e45679f`），执行者交回 `e323773`。第 11.1 节是写返工说明 2 之前做的（14:48 到 15:06 UTC），第 11.2 节是对 `70fabc9` 做的，第 11.3 节是对 `e323773` 做的。监工自己的脚本在系统临时目录，不进仓库。

### 11.1 返工说明 2 里的新句子是监工给的

- 第 2 轮的 5 条都出在返工 1 新写的文字和 `RERUN.md` 第 2 块里。监工这次没有让执行者自己重写，而是把每一句新话写好给它照抄：26 处替换，另加 7 段（`brief_rework2.md` 第 2、3 节）。26 处里有 19 处是监工自己把返工 1 新写的文字逐句再看一遍找出来的，其中 2 处和审查的条目合在一处。所以这些句子要是不对，责任在监工。
- 写之前监工对过的：
  - 连线：导出里 `Triage Result` → `Write Draft` → `Write Log` → `Mark Processed`（第 986 到 1018 行）；R1 到 R7 里 `Write Draft`、`Write Log` 每次运行各交出 1 项（`results/node_items.md` 第 1 节）。
  - `RERUN.md` 的 9 个块在 `e556491`、`2ffdebc`、`9f5cf0a` 三个提交里逐块比：第 1、3 到 9 块逐字节相同；第 2 块 `e556491` 和后两个不同，只差 `docker run` 命令后面的几行。
  - 设置文件模板的 8 行和第 3 块加的一行；`pf_n8n.py` 里端口、账号、密码、密钥都只从环境变量读，没有默认值，`fake_model.js` 的端口从命令行参数来；`127.0.0.1` 写在 `RERUN.md` 和这两个脚本里；5678 在 `RERUN.md` 和这两个脚本里，当时只出现在第 2 块的 `docker run` 里（现在 `RERUN.md` 第 5 行的新句也提到它）。
  - `compare.py` 的 `scenario` 模式读哪些文件（第 86、94、103、186 到 192 行）。
  - `results/rehearsal/` 下 7 个文件夹各有哪些文件；`git log` 里这些文件是 `2ffdebc` 一起加的；两份测试副本和 `test_copy_check.md` 是第 5、8 块用 `--out`、`--report` 写的。
  - R2 到 R5、`results/PF4/`、演练的 A 到 D 和 `PF4/` 共 10 份 `compare_output.txt` 的最后一行都是 `exit code: 0`。
  - `results/bad_samples/outputs.txt` 里有的坏样本不止报一项（S1、S2 除了 `[run-id]` 还报了收件行的批次号；S4 的两份报了 `[rounds]` 和 `[before-inbox]` 两项；S5 除了 `[before-inbox]` 还报了一行）。
- 套用试过：监工在系统临时目录的一份本地克隆里把当时的 26 处和 `RERUN.md`、`blocks.md` 加的 3 段套上去（其中 `RERUN.md` 第 5 行和讲 `compare.py` 读哪些文件的那两句，套完以后监工又改过措辞，没有重新套；这两句没有脚本读），同步了数字表第 33 行，跑 `check_readme.py`、`check_data.py`、`check_segments.py`、`check_review.py`、`check_part2_sentences.py`、`check_pf5.py`、`rerun_blocks.py check`，都退出 0。
- 第 2 块的新结尾（审查 P1-1）：监工自己写了一个替身模拟（`docker`、`curl`、`sleep` 换成 shell 函数，不启动容器，不发请求），4 个情况：日志就绪而 `/healthz` 一直失败；`/healthz` 成功而日志一直没有就绪那一行；第 5 次起两样都就绪；两样都就绪但没有版本行。新的块退出 1、1、0、1；`9f5cf0a` 里的块退出 0、0、0、1：第 1 个是审查说的那种情况，第 2 个是同一个毛病的另一条路。

### 11.2 执行者交回以后核的

- 26 处：用监工写说明时的那份清单数，新句在所在文件里各出现 1 次，旧句 0 次。加的 7 段逐字都在。`runs.md` 那一句是在 `make_runs_md.py` 里改的，`make_runs_md.py --check` 退出 0。
- `README.md`、`docs/contract.md` 各 1 行有改动。`evidence/S6/readme_numbers.md` 第 33 行第一格等于现在的 README 第 136 行，后两格没变。
- `RERUN.md` 的 9 个块和 `9f5cf0a` 比，只有第 2 块不同；第 2 块和监工模拟过的那一版逐字节相同。
- `workflows/` 和 `d06257d` 相比 0 处不同；监工第 2 节那个脚本再跑一遍，仍是 13 处（1、1、10、1）。`1766fbf` 之后，执行者没有改 `workflows/`、`scripts/`、`data/`、`prompts/`、`reviews/`、`docs/review_checklist.md`、`compare.py`、`pf_n8n.py`、`make_bad_samples.py`、`make_compare_outputs.py`、`rerun_blocks.py`、`fake_model.js`、`scenarios/`、监工的 `brief*.md` 和 `supervisor_check.md`；`results/` 下只改了 `rehearsal/blocks.md`、新加了 `rerun_wait_test.txt`；没有删文件。
- 监工重跑，都退出 0：`check_readme.py`、`check_data.py`、`check_prompt.py`、`check_segments.py`、`check_scorer.py`、`check_review.py`；`evidence/S6/check_part2_sentences.py`；`check_pf5.py`；`make_inputs.py --check`、`make_runs_md.py --check`、`node_items.py --check`、`make_compare_outputs.py --check`；`make_bad_samples.py`（27 个情况）；`test_check_part2.py`；`rerun_blocks.py check`（9 块）；`test_rerun_wait.py`；`scripts/check_redlines.py .` 和 `--range main..HEAD`。跑完 `git status` 没有变化。监工自己的替身模拟对着现在的 `RERUN.md` 再跑一遍：1、1、0、1。
- `test_rerun_wait.py` 读了一遍：第 2 块是用 `rerun_blocks.py` 的 `blocks()` 从文件里取的；三个替身是 shell 函数；另在 `PATH` 最前面放了同名的小程序，被叫到会记下来。`results/rerun_wait_test.txt` 里 8 个情况的退出码是 1、1、0、1 和 0、0、0、1，"real commands reached" 都是 0。
- `rework2.md` 表里写的行号，监工逐个对过，都对。
- `results/bad_samples/outputs.txt` 里 20 份坏样本的问题行，监工逐份看过：每份都有它该抓的那一项（`acceptance.md` 第 43 行新改的那一句说的事）。
- 执行者说这一轮没有碰 Docker 和 n8n。监工从临时 n8n 只读读回：还是 6 次执行，最后一次 14:20:41 UTC 结束；2 个工作流，都没有激活，最后一次改动 14:20:36 UTC；容器是 14:19:46 UTC 起的，重启次数 0。这些时间都在返工 2 开始之前。读了两次，`70fabc9` 之后一次，`e323773` 之后（15:28 UTC）一次，结果一样。这一轮监工对临时 n8n 只发过这几次读的请求，对 docker 只用过列名字和 `inspect`。

### 11.3 补充：`rework1.md` 的三处

- 执行者在汇报里指出 `rework1.md` 第 218 行写等待循环"最多 180 秒"不对（是最多试 180 次，每次没成功停 1 秒）。监工把 `rework1.md` 正文又看了一遍，同一类的还有第 92 行"每个命令块开头读 `PF_SETTINGS` 指的那份文件"（第 9 块不读）。这两句写的时候就不对，就地更正并标出来，标题下那一行跟着改（`brief_rework2b.md`）。
- 交回以后核的：`rework1.md` 相对 `70fabc9` 只有 3 行有改动（第 3、92、218 行），补充给的新句各出现 1 次；`70fabc9` 之后执行者只改了 `rework1.md`、`rework2.md`、`checks.md`；第 11.2 节说的 26 处仍然是新句各 1 次、旧句 0 次；第 11.2 节那些检查和监工的替身模拟在 `e323773` 上又跑了一遍，都退出 0，跑完 `git status` 没有变化。

### 11.4 私密内容

把本机存的密钥、密码、账号、工作流和凭证的编号、端口、登录会话共 39 个值，在 `9f5cf0a` 之后新加的全部行里逐个搜：0 处命中。新加的行里没有 example 以外域名的邮箱，没有本机的用户名和用户目录。

### 11.5 监工写错、漏看的，照实记

- 第 10.7 节对 README 第 136 行和合同第 19 行的核对，只核了三个条件和连线，没有逐字看"`Write Log` and `Mark Processed` run on what it passes on"这半句。它按字面是错的（审查第 2 轮 P0-1）。那一节的判断在这一点上作废。
- 第 10.4 节记的 `docker exec n8n-pairing-test n8n --version` 是监工在执行者交付以后跑的。执行者写的"这个容器里没有跑过"当时是对的，监工这一跑让它变成不对的，监工当时没有想到要回头改那一句（审查第 2 轮 P0-2）。
- 第 10.5 节只核了 `RERUN.md` 的块和演练的顺序，没有逐句看 `RERUN.md` 的说明文字和 `results/rehearsal/blocks.md`（审查第 2 轮 P0-3、P0-4），也没有试等待循环等满以后的那条路（P1-1）。
- 写返工说明 2 之前监工逐句看返工 1 新写的文字，`rework1.md` 第 92、218 行这两句没有看出来；第 218 行是执行者指出的。
- 返工说明 2 第 12 处的依据里，监工原来写"脚本里这几样都只从环境变量读，没有默认值"，对 `fake_model.js` 说宽了（它的端口从命令行参数来），"本文件"指的其实是 `RERUN.md`。已在 `brief_rework2.md` 里就地更正并标明；给执行者照抄的新句没有变。

### 11.6 这一轮监工定的

- 改完以后的第 2 块没有在容器上跑过，只过了 `zsh -n` 和替身测试。要在容器上跑，就得把演练实例删掉重建，前面的证据里讲"演练实例"的地方又要跟着改。审查第 2 轮 P1-1 的关闭条件是模拟，监工照这个做，没有重建。`RERUN.md` 的演练一节、`results/rehearsal/blocks.md` 和 `acceptance.md` 的"没测到"都写了这一点。
- `rework1.md` 是返工 1 交付时的记录，正文不重写，只就地更正上面两句，并在标题下注明。
- 仍然不改、汇报时交给用户定的，和第 10.9 节一样：合同第 19 行最后一句对 `Note Core` 说宽了；三张便签里讲 item link 的话；`results/bad_samples/` 下 `d06257d` 的 5 个样本文件夹。

### 11.7 这一轮没抽查的

- 改完以后的第 2 块没有在容器上跑过（第 11.6 节）。
- 第 2 节到第 10 节核过、这一轮没有变的东西没有重核；R1 到 R7 和演练的结果文件这一轮没有变。
- `test_rerun_wait.py` 之外，这一轮没有新的脚本；`make_runs_md.py` 只看了改的那一行。
- `rework2.md` 里的开始、结束时间没有办法核。

## 12. 审查第 3 轮、合并、删临时容器（2027-01-01 15:30 到 15:37 UTC）

- 审查第 3 轮（最后一轮）：送审的头是 `aaa8210`。报告 `reviews/pairing_fix_r3.md`，监工原样提交在 `56d1ece`。结论：通过，P0 0、P1 0、P2 0、P3 0；第 2 轮的 5 条都关了，PF-1 到 PF-7 都满足。审查者自报 `gpt-6.2-sol` / `xhigh`，Orca 回执里配置的和实际运行的也是这两个值。审查者在跑的时候监工没有提交，没有动分支引用；它交回以后 `git status` 里只多了报告这一个文件。
- 合并：先看了 main 所在的那个工作目录，是干净的，main 在 `3f8fbcb`。2027-01-01 15:35:50 UTC 快进合并：`git merge --ff-only fix-pairing`，退出 0，main 到了 `56d1ece`（`3f8fbcb` 之后 19 个提交）。只做了快进。没有推送，公开仓库还在 `3f8fbcb`。
- 删临时容器和数据卷（任务书第五节第 6 点，合并以后做的）：
  - 删之前核对的：本机留着演练 6 次执行的原始记录（执行者的一份 6 个文件，监工读回的一份），加上前一个实例 8 次执行的原始记录，都用 `json.load` 读得出来。容器名 `n8n-pairing-test`，标签 `purpose=pairing_fix`，2027-01-01 14:19:46 UTC 建的，只挂了同名的数据卷；数据卷名 `n8n-pairing-test`，同样的标签。
  - 2027-01-01 15:36:14 UTC 用 `python3 evidence/pairing_fix/rerun_blocks.py run 9` 跑了 `RERUN.md` 第 7 节那一块（它自己先核对名字和标签，再 `docker stop`、`docker rm`、`docker volume rm`），退出 0，打出 3 行 `n8n-pairing-test`。
  - 删之后 `docker ps -a` 和 `docker volume ls` 里没有 `n8n-pairing-test` 了。别的容器（`n8n`、`n8n-rehearsal` 和 5 个数据库容器）和数据卷（`n8n_data`、`n8n_rehearsal` 和 2 个数据库数据卷）都还列着，监工只按名字列过它们；`n8n` 显示已运行 8 天，`n8n-rehearsal` 显示已运行 4 小时，和删之前一样。
  - `RERUN.md` 的 Rehearsal 一节写的"演练没有照原样跑最后的清理"仍然是对的：这一次是监工在合并以后跑的，不是演练的一部分。
- 监工对 docker 做过的写操作只有这一次删除。整个任务里监工对临时 n8n 发过的写请求只有第 10.4 节记的那一次被拒绝的空 POST。
- 没有做的：没有推送；没有动用户现有的 n8n；没有连真模型；没有调 n8n、Upwork、Gmail 的连接器。

## 13. 推送（2027-01-01 15:51 UTC）和用户当天定的几件

### 13.1 推送之前查的（都在 main `af358e0` 上，`af358e0` 提交之后、15:46 UTC 之前做的）

- 提交身份：`git log main --format='%an <%ae> | %cn <%ce>' | sort -u` 只有 1 行，名字是 `Portfolio Author`，邮箱和仓库设置里的 `user.email` 相同。
- `.local/prepub/rewrite2.py … --verify` 退出 0：306 个提交，身份和时区有出入的 0 个。
- `python3 scripts/check_redlines.py . --range main --strict-history` 退出 0。
- 时区：306 个提交的作者时间和提交时间都是 `+0000`。
- `origin/main`（`3f8fbcb`）是 main 的祖先；要推的是 21 个提交，和 `3f8fbcb` 比动了 154 个文件（新加 145 个，改 9 个，删 0 个）。
- 这 21 个提交新加的行和提交说明，监工另外扫了一遍：密钥、令牌、带密码的网址、webhook 或表单的网址、不是本机的网址 0 处；文件里的邮箱域名只有 example.com、example.net、example.org，提交说明里只有末尾署名行那一个；本机的用户目录路径和姓名 0 处。4 个测试副本的 JSON（`test_copies/` 下 2 个，`results/rehearsal/` 下 2 个）里按名字引用了假凭证 `Fake Anthropic (pairing test)`，没有凭证编号，没有密钥。
- 预演：`git push --dry-run origin main` 退出 0，只有 1 行 `3f8fbcb..af358e0  main -> main`。预演以后读回，公开仓库的 main 仍是 `3f8fbcb`。

### 13.2 用户的话和推送

- 监工把上面 21 个提交和 154 个文件列给了用户。用户 2027-01-01 回复："可以推送。只跑 git push origin main，只推到 af358e0 为止的这 21 个提交。推之前再确认一次 main 还是 af358e0，不是就先停下告诉我。推完核对公开仓库的 main 是不是 af358e0，告诉我。"
- 15:51:13 UTC 推之前再看了一次：本机 main 和 `fix-pairing` 都是 `af358e0`，两个工作目录都是干净的；`git ls-remote origin` 读到公开仓库的 main 是 `3f8fbcb`，只有 `HEAD` 和 `refs/heads/main` 两个引用；要推的是 21 个提交。
- 15:51:18 到 15:51:24 UTC：`git push origin main`，退出 0，输出 1 行 `3f8fbcb..af358e0  main -> main`。只跑了这一条，没有推别的引用。
- 推完读回：`git ls-remote origin` 的 `HEAD` 和 `refs/heads/main` 都是 `af358e0`（整个哈希和本机的相同）；`git fetch origin` 以后 `origin/main` 和本机 main 相同，谁也不比谁多。托管平台的公开接口读到：仓库是公开的，默认分支 main，分支只有 main 1 个；main 上最新的 21 个提交的哈希和本机 `git rev-list -21 main` 逐个相同；最新 30 个提交显示的作者账号只有 1 个，是仓库所有者，作者名都是 `Portfolio Author`。读平台接口的第一次请求断了一次（EOF），重试读到的。
- 这之后的提交（本节所在的这一个起）只改记录文档，照 D-033 查过直接推。

### 13.3 用户 2027-01-01 定的几件（D-035）

- `01` 里三张便签和 `docs/contract.md` 第 19 行最后一句的旧说法：这次不改，下次动 `01` 时一起改，再重跑一次。
- 用户现有 n8n 里的 `01`：先不换，记明它是修之前的版本。监工整个任务里没有连过用户现有的 n8n，这一句没有读回核过。
- `results/bad_samples/` 下 5 个旧样本文件夹：留着，不删。
- 审查三轮只管这一次；以后两轮不过就停下来问用户。
- D-034：用户说推送以后再看。

### 13.4 推送以后（2027-01-01 15:55 UTC 起）

- 记录提交 `35e8871`（本节前面的 13.1 到 13.3、D-035、HANDOFF、SUPERVISOR、carryover）：只动了 5 个记录文档。照 D-033 用本机的 `.local/prepub/push_records.py` 查了五样，都过：只动记录文档；署名只有一行；逐个提交的比较通过；`check_redlines.py . --range main --strict-history` 退出 0；预演只有 1 行 `af358e0..35e8871  main -> main`。2027-01-01 15:56 UTC 推了，推完读回公开仓库的 main 是 `35e8871`，和本机 main 相同。
- 用户之后的话（2027-01-01）：D-034 看过，同意。下次动 `01` 时一起改的再加一件：README 已知局限里 2027-01-01 那一条缩成三四句，只写原来什么情况会配错、哪天修的、修后只用假模型测过，细节指向 `evidence/pairing_fix/`；这次不改 README。记进了 HANDOFF（"等你的事"第 7 条、"下一步"第 3 条、Q40）、D-034、D-035、`SUPERVISOR.md` 和 `evidence/carryover.md` 的 Q40。README 这一次没有动。
