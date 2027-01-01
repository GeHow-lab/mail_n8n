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
