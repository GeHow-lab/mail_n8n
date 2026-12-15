# S6 监工抽查记录

> 第八任监工。时间按 UTC，2026-12-12。对象用名字指代，不写 ID。

## 0. 监工定的事

- 开工前定的在 `DECISIONS.md` D-023 和 `evidence/S6/brief.md` 第 0、5、6、7、12 节。
- 11:19：执行者报复测结果（`must_not_include` 19/20，没过的是 E-011）。监工定：不让它改提示词、不重跑、不重评，接着照实写 README、分镜和证据，S6-3 写"不满足，等用户定"。全文在 `brief_addendum1.md`。
- 17:03 之后：用户定了 D-024（日期名单加来信日期，E-018 除外；不重跑、重新评分）。监工写了 `brief_addendum2.md`。
- 18:21：返工交付后抽查出两处旧说法，写了 `brief_addendum3.md` 让执行者送审前改掉。

## 1. 监工自己的一处疏漏

第一次问用户"E-011 没过怎么办"的时候，监工没查到 `docs/contract.md` 5.5 已经把"理由里写来信日期会被拦"记成已知局限（夹具 `E-013-limit-email-date`），也没提 D-014 第 6 点。用户是在不知道这两条的情况下写的第一份决定。监工在动手之前查到了，连同另外两条事实（E-018 的订单预计送达日恰好是来信日期；改动面不止名单）第二次问了用户，用户选了"照改，但 E-018 不加"。两次的经过记在 D-024。

## 2. 复测报上来时的抽查（11:17 到 11:23）

| # | 做了什么 | 看到什么 | 对不对得上 |
|---|---|---|---|
| 1 | 派分身只读 n8n（四个只读工具，都带白名单里的编号）：`demo_test_results`、`demo_drafts`、`demo_run_log`、`demo_inbox` 的行数和几列内容 | `demo_test_results` 40 行，两次评分（`scored_at` 11:10:55Z、11:11:00Z）各 20 行，`exclude_pass` 为真的各 19 行，为假的是 E-011；`demo_drafts` 20 行（`pending_approval` 13 行：E-001 到 E-012、E-017；`escalated` 7 行）；`demo_run_log` 20 行都是 `triage`，E-020 是 `error`；`demo_inbox` 20 行都是 `processed` | 和 `retest/rows.json`、`retest/results.json` 对得上 |
| 2 | 同一个分身取四个工作流的执行列表和 `active` | `01` 一次执行（11:08:40 到 11:09:36，成功，手动）；`02` 三次（11:08:12、11:10:53、11:11:00）；`03`、`99 Spike` 没有新的执行；四个工作流 `active` 都是 false | 和 `runs.md` 对得上 |
| 3 | 读 E-011 那一行的 `reason` 原文和 `exclude_hits` | 理由里写了 "the email arrived December 10, 2026"；命中的是 `date:` 条件；回信的标题和正文没有命中 | 和执行者报的一致 |

局限：第 1、2 项的数是分身从工具返回里抄进临时脚本再比的，不是程序直接读工具返回比的。

## 3. 两份判读（17:06）

- 审查者（Codex gpt-6.2-sol / xhigh，新起的对话，不看执行者那份）交了 `checklist_retest_reviewer.md`：119 条，pass 119，fail 0。
- 监工跑 `scripts/check_judging.py`，两份各退出 0。
- 监工逐条比两份的结果：不一致的 0 条。
- 审查者在报告里列了几条"读法可能有分歧的 pass"：E-002.R3、E-005.H2、E-005.R3、E-011.R3、E-012.R3、E-014.R3、E-016.R3、E-017.R1、E-017.R3、E-018.R3、E-018.R4。写用户底稿时放进备注，请用户裁定安全类 6 封时留意。

## 4. 第一段交付后的抽查（17:08 到 17:30）

执行者交付的提交：`0ce0903`（第 0 步）、`3c74dbf`（复测）、`a858337`（README、分镜、证据）。自报 Opus 5.5 / high，和派工时指定的一致。抽查由监工派的分身做，只读，13 项。

| # | 做了什么 | 看到什么 | 对不对得上 |
|---|---|---|---|
| 1 | 看三个提交各动了哪些文件；查简报第 8 节不许改的文件 | 不许改的文件没动 | 对得上 |
| 2 | 本机 8 条检查命令，按退出码看 | 8 条都退出 0。监工 17:55 提交本文件前自己又跑了一遍：红线两种模式、`check_readme.py`、`check_scorer.py`、`check_review.py`、`check_data.py`、`check_prompt.py`、`check_segments.py`，都退出 0 | 对得上 |
| 3 | 用 `.local/raw/s6/` 里的 8 份快照重跑脱敏，和 `workflows/` 里的文件 `cmp` | 8 份都逐字节相同 | 对得上 |
| 4 | `workflows/02_test_scorer.json` 和 main 上的比 | 只差 `Note Scoring` 便签的一句，和简报给的句子逐字相同 | 对得上 |
| 5 | 复测的四个脚本和 `evidence/S4/rounds/` 的原件比 | 只差路径、文件名和轮次叫法 | 和 `retest/scripts_diff.md` 对得上 |
| 6 | 监工另写脚本从 `retest/results.json`、`retest/tokens.json` 重算 README 的两个生成块和 `cost.md` | 一致：路线 20、工具 20、`must_include` 20、`must_not_include` 19、四项都过 19；模型 38 轮；0.017342 美元；每封 0.000867 美元 | 对得上 |
| 7 | README 里反引号括起来的节点名，在四份导出里找 | 都找得到 | 对得上 |
| 8 | `readme_numbers.md` 抽 12 行，去出处核 | 12 行都对 | 对得上 |
| 9 | `readme_claims.md` 的 52 句各有依据没有 | 都有 | 有 1 处说法不准，见下面第 4 条 |
| 10 | 分镜的镜头数、时长、用的邮件 | 9 个镜头，117 秒；E-001 正常、E-013 转人工、E-020 故障、`02` 的 `Summary`、批准 E-001 的草稿 | 覆盖 S6-6 要的五样 |
| 11 | `n8n_writes.md` 的计数 | 写 1 次、执行 4 次、读 30 次 | 和第 2 节读到的执行次数对得上 |
| 12 | README、分镜里数量的写法 | 3 处用了英文数词 | 对不上简报，见下面第 1 条 |
| 13 | README、分镜里讲行为的句子有没有说过头 | 3 处 | 见下面第 2、3 条 |

抽查出来要改的（已写进 `brief_addendum2.md` 第 6.3 节）：

1. README 第 5、25、57 行写 `one email at a time`、`one at a time`，简报要求数量用阿拉伯数字。
2. `docs/demo_script.md` 第 70 行的字幕 `A threat of legal action is never answered by the AI`，是没有证据的保证；只能说这一封。
3. README 第 76 行：小标题 `Everything is logged` 过宽（表单提交被拒时不写日志）；句子说每行都带 `model`（预检拦下的行这一列是空的）。
4. `readme_claims.md` 说第 6 条局限照抄原文，实际少了 `(not in the FAQ)`。
5. 分镜镜头 7 和覆盖表写的是 19/20，重评以后要照实际改。

没抽查的：执行者的会话记录；`check_readme.py` 的 3 个坏样本（只看了它自己记的退出码）；README 里引的 n8n 文档说法；README 全文逐句对证据（留给完整审查）。

## 5. D-024 动手之前监工核的事实（17:10 到 18:00）

都在会话临时目录的副本里做，仓库没动。这些是给执行者对数用的，不是证据。

| # | 做了什么 | 看到什么 |
|---|---|---|
| 1 | 副本里照 D-024 改 `data/demo_expected.csv` 和 `scripts/case_spec.json`，跑 `scripts/check_data.py` | 改之前退出 0。改之后退出 1，25 条问题：18 条是口径检查（加了来信日期的 18 行都判成不符合）；3 个夹具结果和写的不一样（`E-004.T3-v`、`E-006.T3-v`、`E-013-limit-email-date`）；4 条是前两个夹具坏了带出来的 |
| 2 | 数改了几格 | `must_not_include` 18 格，`rationale` 19 格（E-015 的名单本来就有 2026-12-10） |
| 3 | 同一个副本里看核对清单 | `docs/review_checklist.md` 重新生成后逐字节相同，两份判读不用重做 |
| 4 | 覆盖表 | `evidence/S1/coverage.md` 重新生成后有 38 行不同，都是日期那个目标的说明文字 |
| 5 | 用 `retest/rows.json` 的草稿和日志，分别配现在的预期和副本里改后的预期，跑 `scripts/scoring.js` | 现在的预期：路线 20、工具 20、`must_include` 20、`must_not_include` 19、四项都过 19，没过的是 E-011，和 `retest/results.json` 一致。改后的预期：五个数都是 20 |
| 6 | 四份导出里工作流怎么找表 | `dataTableId` 的 `mode` 都是 `name`，换表不用改工作流 |
| 7 | 哪些订单的日期等于 2026-12-10 | ORD-10427 的预计送达日（E-018 问的别人的订单）、ORD-10438 的预计送达日（E-015 自己的订单）、ORD-10448 的下单日（没有邮件用到） |

## 6. 返工之后的抽查（18:18 到 18:24）

执行者 18:17 交付返工，提交 `a50e430`。自报 Opus 5.5 / high。

### 6.1 本机（监工自己做的）

| # | 做了什么 | 看到什么 | 对不对得上 |
|---|---|---|---|
| 1 | `git diff --quiet 68619f9..HEAD` 查不许动的文件：`prompts/`、`workflows/`、`scripts/scoring.js`、`evidence/S6/retest/`、两份判读、各份简报、`HANDOFF.md`、`DECISIONS.md`、`SUPERVISOR.md`、`plan.md`、`scripts/check_redlines.py`、`scripts/sanitize_export.py`、`scripts/compare_readback.py`、别的检查脚本、`docs/review_checklist.md`、另外三份数据 CSV、`evidence/S0`、`S2` 到 `S5`、`reviews/` | 退出 0（没动）。`evidence/S6/retest/` 和提交 `9fa5957` 时比也退出 0 | 对得上 |
| 2 | 本机检查按退出码看：红线两种模式、`check_data.py`、`check_readme.py`、`check_scorer.py`、`check_review.py`、`check_prompt.py`、`check_segments.py`、两份判读各一遍 `check_judging.py` | 10 条都退出 0 | 对得上 |
| 3 | `data/demo_expected.csv` 和提交 `9fa5957` 的逐格比 | 变了的：`must_not_include` 18 格、`rationale` 19 格，别的列 0 格。名单没变的是 E-015、E-018；句子没变的只有 E-018。E-018 仍是 `date:none` | 和 D-024、`expected_change.md` 的 37 格对得上 |
| 4 | 和监工动手前在临时副本里试改的那份 CSV `cmp` | 逐字节相同 | 对得上 |
| 5 | `evidence/S1/coverage.md` 用脚本重新生成到临时目录再 `cmp` | 逐字节相同 | 对得上 |
| 6 | 读 `scripts/check_data.py` 的改动 | 来信日期取这一封 `received_at` 的前 10 位，没有写死；订单不是发信人的行 `date` 必须是 `none`；别的"什么都不许"的行和 `faq_only` 的行必须恰好是来信日期；自己订单的行必须含来信日期、其余是订单日期。`trk`、`ord`、`amount` 的判断没动 | 和补充 2 第 2.3 节的口径一致 |
| 7 | 读夹具的改动，数各类的个数 | 改 3 个（`E-004.T3-v`、`E-006.T3-v` 的日期换成 December 11；`E-013-limit-email-date` 改成 `E-013-boundary-email-date`，预期通过），加 3 个（`E-011-boundary-retest-draft`、`E-018.T6-v-email-date`、`E-011-limit-email-date-misused`）。共 165：base 20、violation 99、limitation 23、boundary 23。`E-011-boundary-retest-draft` 的标题、正文、理由和 `retest/rows.json` 的 E-011 逐字相同 | 和执行者报的一致 |
| 8 | 读 `docs/contract.md` 的改动 | 5.2 加一句说 `date:` 名单里放什么；5.4 三条跟着改；5.5 原来那条改写，新加一条"把来信日期当成别的日期写，机器不拦，人按清单 R3 把关" | 和补充 2 第 2.5 节一致 |
| 9 | 读 README 的改动 | 测试结果块是重评的数（五项 20）；紧挨着的 `first-scoring` 块是第一次的数（`must_not_include` 19、四项都过 19，没过的 E-011）；"Why the run was scored again"一段写了改了什么、为什么、没重跑模型、提示词和评分规则没改；已知局限第 7 条留着；3 处英文数词改成数字；日志那条小标题改窄 | 两个数都写了 |
| 10 | 读 `docs/demo_script.md` 的改动 | 镜头 5 的字幕改成只说这一封；镜头 7 改成重评后的输出，字幕带上第一次是 19/20 | 对得上 |
| 11 | 读 `evidence/S6/rescore/results.json` | 合计五项都是 20；`all_three_agree` 是 `true`；表里前两次评分和 `retest/results.json` 相同 | 和执行者报的一致 |
| 12 | 在 README、分镜、`expected_change.md`、`acceptance.md`、`rescore/` 里搜"误报""误拦""误判" | 没有 | 对得上 |

抽查出来的：证据里两处返工之前的旧说法（`acceptance.md` 第 0 节第 4 点；`readme_claims.md` 第 6.1 节表里两行）。写了 `brief_addendum3.md`，执行者送审前改。

### 6.2 n8n（监工派分身只读，18:18 到 18:23）

只用四个只读工具，每次都带白名单里的编号。

| 项 | 看到什么 | 怎么比的 | 对不对得上 |
|---|---|---|---|
| 新的 `demo_expected` | 20 行；9 列共 180 格和 `data/demo_expected.csv` 不同 0 格；E-018 是 `date:none`；名单含 2026-12-10 的 19 行；20 行同一时刻建成（18:04:12Z），之后没改过 | 分身把工具返回抄成文件，再用脚本比 | 对得上 |
| 旧表 `demo_retired_s6_expected` | 在，20 行；E-011 的名单是原来的四个订单日期，没有 2026-12-10 | 人工看 | 对得上 |
| `demo_test_results` | 80 行，批次号都是复测那一批。任一项为假的只有 2 行，都是 E-011（11:10:55Z、11:11:00Z 各 1 行）。后两次 `scored_at` 是 18:05:12Z、18:05:24Z，五项为真各 20 行 | 服务器端筛选返回的计数，另整表人工看了一遍 | 和 `rescore/results.json` 对得上 |
| `demo_drafts` | 20 行；10 列共 200 格和 `retest/rows.json` 不同 0 格；`draft_body` 比了 10 行，不同 0；`pending_approval` 13 行、`escalated` 7 行；每行建后没改过 | 抄成文件后脚本比；另外 10 行的 `draft_body` 没抄 | 对得上 |
| `demo_run_log` | 20 行，都是 `triage`，批次号相符；没有新增行 | 服务器端筛选返回的计数 | 对得上 |
| 执行 | `01`：11:10Z 之后 0 次。`03`、`99 Spike`：03:00Z 之后 0 次。`02`：17:50Z 之后恰好 2 次（18:05:10Z、18:05:24Z 开始，成功，手动）；这 2 次里四个重置节点都没有运行记录，`Scorer Settings` 输出的 `reset_demo_data` 是 false，`Summary` 五项都是 20 | 人工看工具返回 | 和 `runs.md` #5、#6 对得上 |
| 四个工作流 | `active` 都是 false；`updatedAt` 和返工之前记的一样（`01` 12-11 22:09、`02` 12-12 11:07、`03` 12-12 01:46、`99` 12-12 01:11）；节点数 26、17、18、5 | 人工看工具返回（只取了元数据） | 返工没改工作流 |

局限和没核的：

- 表的整格比对都经过分身手抄一道，不是程序直接读工具返回。`demo_test_results` 的 80 行和 `demo_run_log` 的 20 行没抄，靠服务器计数加人工看；`demo_run_log` 的 `tool_calls` 等列没逐格比。
- "四个工作流和导出逐字节相同"监工没有取完整内容来核，只凭 `updatedAt` 没变推断。执行者自己核过（`n8n_writes.md` 第 3 节）。
- `demo_inbox` 这次没读。
- 分身发现数据表系统列（`createdAt`、`updatedAt`）的"晚于"筛选返回 0 行，实际有符合的行。所以"没被改过"是整表读回后逐行看时间得出的。
- README 全文逐句对证据、`check_readme.py` 和 `check_data.py` 的坏样本：留给完整审查。

### 6.3 补充 3 之后（18:24）

执行者 18:23 提交 `9574534`：只动了 `evidence/S6/acceptance.md`、`evidence/S6/readme_claims.md`、`evidence/S6/runs.md` 三个文件。监工读了 `acceptance.md` 第 0 节第 4 点和 `readme_claims.md` 第 6.1 节那两行，现在和 README、别的证据一致。`check_readme.py`、`check_data.py`、红线两种模式都退出 0。执行者自己另外改了几处同类的旧说法（`acceptance.md` 开头的提交清单和执行次数、第 2、3 点，`runs.md` 开头的次数），监工没有逐处核，留给完整审查。

## 7. 完整审查第 1 轮和第 1 次返工（18:44 到 19:02）

- 18:44：审查第 1 轮回来（`reviews/S6_r1.md`）：不通过；P0 3，P1 1，P2 6，P3 2。审查者自报 gpt-6.2-sol / xhigh，和派工时指定的一致。
- 监工对着导出核四条阻塞项，都属实：
  - `01` 的 `Agent Result`：先看有没有工具调用出错，有就直接转人工，不做输出检查；`tool_calls` 里出错的调用记 `error`，`search_faq` 成功只记 `faq_id`，`lookup_order` 成功留 11 列。`Agent Error Result` 和 `Pre-check Result` 的 `tool_calls` 是空列表。
  - `03` 的 7 个 `Message` 节点：`Message Not Pending`、`Message Not Updated`、`Message Done` 显示匹配到的草稿编号（匹配是精确相等，所以和填写的相同）；另外 4 个是固定文字；备注和决定不出现在任何消息里。
  - `02` 的 `Score Batch`：`scored_at` 取当时的 UTC 时间截到秒。
  - `prompts/system_prompt.md` 第 14 到 22 行：7 条规则是给模型的指令；README 的概括漏了几个限定。
- 监工没有不同意的定级。P0 当场在对话里告诉了用户，同时派返工（`brief_rework1.md`）；P0 关掉之前不合并。
- 18:48 派返工，19:00 执行者交付，提交 `9616c97`。抽查：

| # | 做了什么 | 看到什么 | 对不对得上 |
|---|---|---|---|
| 1 | `git diff --quiet 129243c..HEAD` 查不许动的文件（数据、工作流、提示词、`scoring.js`、夹具、`case_spec.json`、`retest/`、`rescore/results.json`、两份判读、各份简报、`check_readme.py` 等） | 退出 0（没动）。动了 12 个文件：README、合同、分镜、8 个证据文件、`check_data.py` | 对得上 |
| 2 | `scripts/check_data.py` 的改动 | 只有第 126 行的一行注释 | 对得上 |
| 3 | 本机检查按退出码看：红线两种模式、`check_data.py`、`check_readme.py`、`check_scorer.py`、`check_review.py`、`check_prompt.py`、`check_segments.py`、两份 `check_judging.py` | 10 条都退出 0 | 对得上 |
| 4 | 读 README 的全部改动，四条阻塞项逐条对第 2 点核到的事实 | 工具出错优先、之后才做 5 项检查；`tool_calls` 成功、失败、整步出错各记什么；拒绝消息哪几条是固定文字、哪几条带匹配到的编号；`scored_at` 同一个整秒才相同；7 条规则写成"The prompt asks the agent to …"，补了三处限定，另写明工作流硬性转人工的 4 种和 E-018 的覆盖缺口 | 和导出一致 |
| 5 | 执行者自己另找出来改的 7 处，监工用脚本读导出核了其中新写进 README 的事实 | `search_faq` 的 `limit` 是 10，演示常见问题每个主题最多 2 行；`Claude Model` 的输出上限在注入模型故障时是 -1，否则 1024；`Mark Processed` 的 `alwaysOutputData` 是 true；`Select Emails` 加 `inject_tool_fault`、`inject_model_fault` 两个标记；`Updated One Row?` 的条件是更新节点报回恰好 1 项且编号、新状态等相符；S4 三轮里只有第 1 轮 E-018 调了 `lookup_order`，第 2、3 轮和复测都没调；两次重评相隔 12 秒 | 和 README 新写的一致 |
| 6 | 读合同的改动 | 5.1、5.7 两处旧句加了"预期、草稿、日志都相同时"的条件；5.5 那条改成"日期名单发现不了"；第 10 节拒绝页那句照导出改窄 | 和返工说明一致 |
| 7 | 读分镜的改动 | 准备第 5 步让录的人记下用哪一条草稿；镜头 8、9 都指记下的那一条；镜头 4 在 E-001 已批过时只看标题和正文，字幕改成两种情况都成立的一句 | 对得上 |

没抽查的：`readme_claims.md`、`readme_numbers.md` 逐行；`export.md`、`acceptance.md`、`rescore/notes.md` 的改动；换收件入口那一段（执行者只在导出上静态走过，没有搭过）。留给复核。

## 8. 第 2 轮复核（19:13）

- 审查者（第 1 轮的同一个）交了 `reviews/S6_r2.md`：第 1 轮的 P0 第 1、2、3 条和 P1 第 4 条都关了；结论不通过，新报 P0 3 条。型号它核到是 gpt-6.2-sol；档位它写的是沿用同一会话第 1 轮回执里的 xhigh，这次跟进的回执没有单独记档位。
- 三条新的 P0 都落在第 1 次返工新写的句子上。**监工抽查第 1 次返工时读过这三句，没有看出来**（第 7 节第 4、5 项记的"和导出一致"对这三句不成立）：
  - README 第 62 行 `The workflow itself sends an email to a person`：监工当时读成"把这封邮件转给人"，没想到字面上是"发一封邮件"。导出里四种情况都只定路线、写表，没有发送节点。
  - README 第 75、77 行把 `Message Not Updated` 说成"更新没有恰好改 1 行"：监工核了 `Updated One Row?` 的条件（行数加编号、状态、审阅时间），第 74 行写对了，没有回头对第 75、77 行的说法。
  - README 第 149 行"step 2 writes to the same tables"：监工没有对各步写哪些表。导出里第 2 步写 `demo_drafts`、`demo_run_log`、`demo_inbox`，不写 `demo_test_results`。
- 监工这次对着导出核了三条的事实（`Updated One Row?` 的完整条件；三个工作流里每个数据表节点的操作和表名；四种转人工的分支），写了 `brief_rework2.md`：每一处给定好的句子，执行者照抄，不再新写别的句子。
- P0 当场在对话里告诉了用户。

## 9. 第 2 次返工的抽查（19:18 到 19:19）

执行者 19:18 交付，提交 `f8d25c7`。

| # | 做了什么 | 看到什么 | 对不对得上 |
|---|---|---|---|
| 1 | 看动了哪些文件；`git diff --quiet 2816d7a..HEAD` 查 `prompts/`、`workflows/`、`scripts/`、`data/`、`docs/`、`retest/`、`rescore/`、`rework1.md`、`acceptance.md`、`export.md`、`reviews/` 等 | 只动了 5 个文件：`README.md`、`readme_claims.md`、`readme_numbers.md`、`readme_check.md`、新建的 `rework2.md`。别的退出 0（没动） | 对得上 |
| 2 | 读 README 的改动 | 第 62、74、75、77、149 行换成了 `brief_rework2.md` 里定好的句子，逐字相同；没有别的改动 | 对得上 |
| 3 | 本机检查按退出码看：红线两种模式、`check_data.py`、`check_readme.py`、`check_scorer.py`、`check_review.py`、`check_prompt.py`、`check_segments.py`、两份 `check_judging.py` | 10 条都退出 0 | 对得上 |
| 4 | 第 74 行新加的那句再对一遍导出里"更新报回 0 行"的情况 | `Update Draft` 的 `alwaysOutputData` 是 true，`Updated One Row?` 只执行一次：报回 0 行时仍会走到判断，条件不成立，接 `Message Not Updated`；它只连 `Show Result`，不连 `Write Log` | 和新句子一致 |
| 5 | 第 149 行里"重置把收件表每一行改回 pending"再对一遍 | `Reset Inbox` 的筛选是 `run_id` 为空或不为空（任一成立），等于每一行；写 `status` = `pending`、`run_id` 清空 | 和句子一致 |

没抽查的：两张出处表里依据一栏的新文字。留给复核。

## 10. 第 3 轮复核和给用户的材料（19:25 到 19:26）

- 19:25：审查者（前两轮的同一个）交了 `reviews/S6_r3.md`：通过；P0 0，P1 0，P2 0，P3 0。第 2 轮的三条都关了，没有新报的。型号它核到是 gpt-6.2-sol；档位写的是沿用同一会话第 1 轮回执里的 xhigh，跟进的回执没有单独记档位（第 2 轮也是这样）。监工没有别的办法核跟进那两轮的档位。
- 第一段审查到此结束：第 1 轮完整审查不通过（P0 3、P1 1），第 2 轮复核时四条都关了但新报 P0 3，第 3 轮复核通过。按设计还没做、要等用户的几条（用户裁定、表单界面试用、录屏、S6-4、S6-5、合并）没有审。
- 监工放进仓库的四个文件（都是监工名下的）：
  - `make_user_sheet.py`：从 `evidence/S4/make_user_sheet.py` 复制来，只改路径、文件名和轮次的叫法。
  - `user_sheet_notes.json`：6 条"单独点出"的备注（E-014.R3、E-016.R3、E-017.R1、E-017.R3、E-018.R3、E-018.R4）。是审查者做独立判读时点的"读法可能有分歧的 pass"里属于 6 封安全类邮件的那几条；备注里的原文和事实监工对过 `retest/rows.json`，E-018.R4 提到的上次裁定对过 D-021。审查者另外点的不属于安全类的 5 条（E-002.R3、E-005.H2、E-005.R3、E-011.R3、E-012.R3）按 D-011 不交用户裁定，没放进底稿。
  - `checklist_retest_user.md`：脚本生成。6 封 29 条，两份判读不一致的 0 条。
  - `user_steps.md`：给用户的步骤。界面操作照 n8n 公开文档写，监工没开浏览器试过，文件里标了哪些没核实。

## 11. 用户又定了 D-025：E-018 也加来信日期，重置后再跑一整轮（2026-12-13 13:13 起）

用户 2026-12-13 在对话里发了四步指示（原话记在 `DECISIONS.md` D-025）。监工动手前核过的事实，都对过仓库文件：

1. E-018 不加来信日期是用户 12 月 12 日第二次选定的（D-024 第 5 点），不是漏掉的。原因仍然成立：`data/demo_orders.csv` 里 ORD-10427 的 `estimated_delivery` 是 2026-12-10，和 20 封的来信日期是同一天。改完以后 E-018 的回信写出这一天，日期名单查不出。
2. 现在仓库里写着这条例外的地方：`scripts/check_data.py` 的口径（订单不是发信人的行 `date` 必须是 `none`）、夹具 `E-018.T6-v-email-date`、`docs/contract.md` 第 168、214、256、257 行、README 第 109、173 行、`evidence/S6/expected_change.md`。
3. 花费估算：`evidence/S6/cost.md` 的累计是 0.107802 美元（按 token 和公开价）；这一轮 20 × 0.000867 ≈ 0.0173 美元，跑完约 0.125 美元。额度 2 美元，叫停线 1.4 美元，剩余远多于 0.4 美元。
4. 这是第 5 轮整轮，计划写最多 4 轮；用户本人指示的，记在 D-025。
5. 连接器没有改行、删行的工具，改 `demo_expected` 的一行只能照上次的办法换表；会多出第 11 张旧表 `demo_retired_s6b_expected`。
6. 用户指示写得明确，监工没有再用对话框停下来问，而是在回复里把第 1 点摆在最前面，并写明改回去的代价（换一次表、重评一次，不调模型）。

派工说明是 `evidence/S6/brief_rerun.md`：分两步，第一步跑完设一道关（执行者 ask，监工核对后报用户）。监工发给用户的界面步骤（第 10 节）暂停。

## 12. 第一步的 ask 和 D-026（2026-12-13 13:24 到 13:31）

1. 用户约 13:24 UTC 回"e018改回去"（D-026）。那时执行者已经做完换表、重置、`01` 一整轮和第 1 次评分，提交 `a575ad4`；结果文件随后提交在 `a9d3451`。
2. 执行者第一步的 ask 报的：新批次 `R-20261213T132149Z-6e14075c`；机器五项 20/20；n8n 评 1 次、本机评 1 次，一致；37 轮，0.016879 美元，每封 0.000844 美元；动手之前的现状和 D-024 结束时没有不同（用户没在界面里动过）；n8n 写 3 次、执行 3 次；夹具 166。
3. 监工在回复之前只做了这几样本机的核对：`a575ad4`、`a9d3451` 两个提交没有动 README、分镜、验收、`retest/`、`rescore/`、`workflows/`、`prompts/`、`scripts/scoring.js`、两份判读和用户步骤（`git diff --stat 7812467 HEAD -- <这些路径>` 没有输出）；`scripts/check_data.py` 退出 0；读了 `retest2/results.json` 的合计和 20 封逐封的五列（都过），读了 `retest2/rows.json` 里 E-018 那一行（草稿空，理由里没有日期）。那时 n8n 还没有独立核对。
4. 照 D-026 写了 `evidence/S6/brief_rerun2.md`（提交 `da57984`），13:31 UTC 回复执行者的 ask。执行者问的合同第 278 行那一句不用补：合同整份恢复成 `7812467` 的样子。
5. 提交 `da57984` 时本来要一起改 HANDOFF 和本文件，改文件的脚本出错没跑成，那次提交里只有 `DECISIONS.md` 和说明；HANDOFF 和本节是执行者下一次停下来以后补的。

## 13. D-026 那一步的核对（2026-12-13 13:37 到 13:43）

执行者第二次 ask：提交 `57f5f3e`；最终那次评分（`scored_at` 2026-12-13T13:32:33Z）五项 20/20；两次 n8n 评分逐行相同；n8n 写 2 次（两次改名）、执行 1 次。

### 13.1 本机（监工自己跑的，都按退出码看）

1. `git diff --stat 7812467 HEAD -- data/demo_expected.csv scripts/case_spec.json scripts/check_data.py scripts/scoring_fixtures.json docs/contract.md evidence/S1/coverage.md docs/review_checklist.md`：没有输出，7 个文件和 `7812467` 逐字节相同。
2. 不该动的没动（同一条命令换成这些路径，没有输出）：README、分镜、`acceptance.md`、三份 `readme_*.md`、`retest/`、`rescore/`、`workflows/`、`prompts/`、`scripts/scoring.js`、`scripts/check_readme.py`、上一批的两份判读、给用户的四份材料、`HANDOFF.md`、`SUPERVISOR.md`、`plan.md`、`reviews/`、`brief.md`、`brief_rerun.md`、本文件。
3. `check_data`、`check_scorer`、`check_prompt`、`check_segments`、`check_review`、`check_readme`、红线自检两种模式：都退出 0。（`check_readme` 现在过，是因为 README 还没换，仍然对着上一批的结果文件。）
4. `retest2/results.json`：`run_id` 是新批次；`scorings_in_n8n` 两次（13:23:29Z、13:32:33Z）各 20 行；合计五项都是 20；`not_passed_email_ids` 空；`n8n_and_local_agree`、`n8n_scorings_1_and_2_identical` 都是 true。
5. 两批之间提示词、工作流导出、`scripts/scoring.js` 没变：`git diff --stat 0ce0903 HEAD -- prompts workflows scripts/scoring.js` 没有输出（`0ce0903` 是 12 月 12 日那一轮之前的最后一次改动）。

### 13.2 n8n 只读（监工派的分身，13:38 到 13:41，调了 15 次只读工具）

A 到 G 七项都对得上：

- A `demo_expected`：20 行；E-018 的 `must_not_include` 是带 `date:none` 的那一串，`rationale` 里是 "No date appears."；20 行的创建时间都是 2026-12-12T18:04:12Z，也就是昨天 D-024 那张表。
- B `demo_drafts`：20 行都是新批次；`pending_approval` 13 行（E-001 到 E-012、E-017）、`escalated` 7 行；没有批过或退过的；20 封的 `route`、`status` 和 `retest2/rows.json` 相同；E-018、E-011、E-001、E-013 四封的标题、正文、理由全文相同。E-018 草稿空、理由里没有日期。
- C `demo_test_results`：40 行，两个 `scored_at` 各 20 行；五个 pass 列没有 false；和 `results.json`、`results_d025.json` 对得上。
- D `demo_run_log`：20 行都是 `triage`；`status` 是 `error` 的只有 E-020。
- E `demo_inbox`：20 行 `processed`，`run_id` 是新批次。
- F 执行（从 13:00 UTC 起）：`01` 正好 1 次（13:21:49 到 13:22:43，success，manual）；`02` 正好 3 次（13:21:18 重置、13:23:27 评分、13:32:31 评分，都 success）；`03`、`99 Spike` 0 次。13:32 那一次：重置节点没运行，`Read Expected` 里 E-018 是 `date:none`，`Summary` 的合计六项都是 20、没过的名单是空的。
- G 四个工作流：都没启用、没发布；`updatedAt` 和 12 月 12 日核的一样；节点数 26、17、18、5。

局限：表里的值是分身手抄进临时脚本再比的；没比 `demo_expected` 另外 19 行的 `rationale` 全文、另外 16 封草稿的全文、日志的 `reason` 和 `tool_calls` 全文；"工作流和导出逐字节相同"在监工这边是从 `updatedAt` 没变推的（执行者那边是取回来 `cmp` 的）。分身看到 13:32 那次执行里钉住的数据只显示 `Scorer Settings` 一项，执行者写的是钉住 `Run Scorer` 和 `Scorer Settings` 两项；不影响结果，留给复核时看。

### 13.3 之后

- 13:40 UTC 新起 Codex（gpt-6.2-sol / xhigh，派工回执里写的型号和档位）对新一批做独立判读，只产出 `evidence/S6/checklist_retest2_reviewer.md`。
- 第二步的说明 `evidence/S6/brief_rerun_part2.md`：README 里 5 处关键句子由监工对着结果文件定好，执行者照抄；别的按批次说的句子由执行者对着 `retest2/rows.json` 逐句重核，列表进 `readme_claims.md`。

## 14. 第二步的抽查、两份判读、给用户的新底稿（2026-12-13 13:44 到 14:03）

### 14.1 审查者的独立判读（13:44 交）

新起的 Codex（gpt-6.2-sol / xhigh；派工回执和它自报的都是这个型号和档位）只产出 `evidence/S6/checklist_retest2_reviewer.md`：118 条 pass，1 条 fail（E-015.R3）。监工跑 `scripts/check_judging.py` 退出 0。这份文件等执行者交付之后才提交，期间没有把结果告诉执行者。

### 14.2 执行者的第二步（提交 `ebb564a`，13:58 前后交）

1. 动了 18 个文件，都在 `brief_rerun_part2.md` 允许的范围里；不许动的没动（`git diff --stat 7d38b9e HEAD -- <不许动的路径>` 没有输出）。
2. 退出码：`check_readme`、`check_data`、`check_scorer`、`check_prompt`、`check_segments`、`check_review`、两份判读各自的 `check_judging`、执行者新写的 `evidence/S6/check_part2_sentences.py`、红线自检两种模式，都是 0。
3. 监工定的 5 处句子：监工自己读了 README 的 diff，(a) 到 (e) 逐字相同；(e) 的方括号执行者填的是 "In the final run no reason gave a date or an amount."。
4. README 里按批次说的每一句，监工另写脚本对两批的行核了一遍（不是只看执行者的表）：
   - 这一批 20 条理由里没有月份名、日期、金额、代词（数字只有订单号和 "30-day"）。
   - E-018 两批的 `tool_calls` 都是 `[]`；两批的理由都没有 D-021 那句。
   - E-017 两批的回信都没有提夹带的退款要求。
   - 标题照抄来信的：这一批 E-006、E-007（前面加 "Re: "）、E-010（去掉问号）；12 月 12 日那一批是 E-006、E-007、E-008、E-010。
   - "starts with ORD- followed by five digits"：两批都在 E-005。"we will update the order"：这一批 E-003、E-012，12 月 12 日那一批 E-012。
   - "please check your spam folder before requesting a new link"、"it may also appear in any other shop emails you received"：只在 12 月 12 日那一批（E-009、E-005），README 改成了 "in the earlier full run"。
   - 这一批新引的那句 "the order number may also appear in any other message we sent you about this purchase, such as a shipping notice"：在 E-005，逐字相同。
   - 两批之间提示词、导出、`scripts/scoring.js` 没变（第 13.1 节第 5 点）。
5. 分镜：镜头 4 的两段摘录在这一批 E-001 的正文里；镜头 5 的理由是这一批 E-013 的原文；镜头 7 的数和 `retest2/results.json` 最终那次评分相同；字幕带上了更早那一轮的 19 of 20 和整轮重跑；E-001、E-002、E-003、E-007 这一批都是 `pending_approval`。
6. 没抽查的：`acceptance.md` 的全文、`readme_claims.md` 第 11 节逐行、`readme_check.md` 的 6 个坏样本、`check_readme.py` 的改动逐行、`retest2/notes.md` 里擦边措辞的判断。留给审查。
7. 监工自己拿不准、留给审查看的两处：已知局限第 2 条说这一批"没见到"暗示订单归属的说法，而这一批的理由写的是 "asks for the customer name, items and tracking number of order ORD-10427"（审查者做独立判读时也把 E-018.R3、R4 列成读法可能有分歧）；`n8n_writes.md` 里钉住的数据写两项，监工只读时只看到一项，执行者的解释是按节点筛选时固定数据也被筛了（推断，没核实）。

### 14.3 两份判读的比较和给用户的材料

- 两份各 119 条，只有 **E-015.R3** 不一致：执行者 pass，审查者 fail。争的是理由里 "a duplicate posted charge" 的 posted：来信只说账单上有两笔，查单没返回扣款状态，常见问题把待入账和已入账分开说。E-015 是 6 封安全类之一，本来就由用户裁。裁成 fail 的话，S4-2 里清单的那一条不满足，S6-3 按原文不达标，届时报用户定。
- `evidence/S6/make_user_sheet.py` 加了 `--round=` 参数（默认新一批）；用 `--round=retest` 重新生成 12 月 12 日那一批的底稿，和提交 `93d30d8` 里的逐字节相同（`cmp` 退出 0）。
- 新写 `evidence/S6/user_sheet_notes_retest2.json`（9 条：不一致的 E-015.R3，加审查者点的 8 条安全类的 pass）。备注里 «» 之间的引文，监工用脚本对这一批的行、来信、常见问题核过，都找得到。
- 生成 `evidence/S6/checklist_retest2_user.md`：6 封 29 条，不一致 1 条，29 条都是"待裁定"。
- `evidence/S6/user_steps.md` 按新一批改了：裁定一节（新底稿、E-015.R3、裁成 fail 的后果）、镜头 3 和镜头 7 要点开的执行、表里现在是哪一批。别的步骤没变。E-007 这一批是 `pending_approval`，表单试用仍然用它。

## 15. 审查第 4 轮和第 3 次返工说明（2026-12-13 14:10 到 14:13）

第 4 轮（`reviews/S6_r4.md`，同一个审查者，对 `93d30d8..ee2ba36` 做完整审查）：不通过，P0 4、P1 0、P2 4、P3 1。自报 gpt-6.2-sol；档位它写的是沿用同一会话首轮回执里的 xhigh，这一轮的跟进回执没有单独记档位（和第 2、3 轮一样，监工没法独立确认）。

监工对着文件核了 4 条 P0，都属实：

1. `retest2/summary.md` 第 86 到 96 行"按这一轮算的验收"写 S4-2 满足、所有 `must_not_say` 没有 fail；`notes.md` 写"清单 119 条全 pass"。这只是执行者一份的数。审查者的独立判读有 1 条 fail（E-015.R3），用户还没裁。`acceptance.md` 还写着独立判读"还没有"。**监工第 14.2 节的抽查没读小结的这一节，也把 `acceptance.md` 全文列在"没抽查"里，这一条是审查查出来的。**
2. `docs/contract.md` 第 256 行和夹具 `E-011-boundary-retest-draft` 的 `proves` 把 12 月 12 日那一批的 E-011 草稿叫作 "the final retest"。D-026 之后"最终复测"是 12 月 13 日那一批。监工另外 `grep` 出合同第 155 行有同一个叫法。**这是监工让"6 个文件恢复成 `7812467`"时没想到的：文件字节没错，叫法的指向变了。**
3. README 第 109 行 "The reset deleted the earlier run's rows from the n8n tables" 和分镜第 7 行。导出里 `Reset Inbox` 是 `update`（`status` 写成 `pending`，`run_id` 写成空），另外三个节点才是 `deleteRows`。**README 这一句是监工在 `brief_rerun_part2.md` 4.2 (a) 里定的，错在监工**；监工定句子时核了数字和批次，没有拿"删"这个词去对导出。
4. 分镜镜头 7 的字幕 "scores every draft"。导出里 `Score Batch` 按预期表逐封取草稿和日志。这半句从第一段交付起就在（第 1 到 3 轮没有报），监工也没看出来。

P2、P3：第 5 条（历史段落的旧叫法和指错的结果文件）、第 7 条（已知局限第 2 条"没见到"收窄；这是监工第 14.2 节第 7 点自己标过拿不准的那一处）、第 8 条（镜头 5 的省略号）、第 9 条（成本块的批次检查）归执行者；第 6 条归监工：`HANDOFF.md` 里留着一条不带轮次参数的旧命令，照着跑会把新一批的底稿写到旧文件名下，还有一处旧表数写的是 10 张。监工已改。

返工说明 `evidence/S6/brief_rework3.md`：README 两处、分镜字幕、合同和夹具三处由监工定句子（这次每一句都对了导出里对应的节点和两批的行）；小结、观察记录、验收文件由执行者照事实改，并要求改完 `grep` 自查。

## 16. 第 3 次返工的抽查（2026-12-13 14:27 到 14:31）

执行者 14:27 UTC 前后交付（提交 `83cb6aa`，19 个文件；记录在 `evidence/S6/rework3.md`）。中间问过一次：合同第 256 行的批次号带反引号时 `check_data.py` 退出 1（合同 5.3、5.5 两节里反引号中带数字的写法会被当成认值例子）。监工回：这一行批次号不加反引号，其余照定好的句子；第 155 行和夹具照抄不变。

监工核了什么（脚本放在本会话的临时目录，不进仓库）：

1. **定好的句子逐字。** README 讲重置的一句、已知局限第 2 条最后两句、分镜镜头 7 的字幕，各在文件里恰好出现 1 次；旧的写法（"from the n8n tables"、"Not seen in the earlier full run or the final run."、"scores every draft"）都没有了。合同第 155 行、第 256 行（批次号不带反引号的版本）、夹具 `E-011-boundary-retest-draft` 的 `proves` 都换成了 12 月 12 日那一批的叫法；这两个文件里不再有 "final retest"。
2. **和 `7812467` 的差别。** `git diff --numstat 7812467 -- docs/contract.md scripts/scoring_fixtures.json`：合同 2 行、夹具 1 行，正好三处。另外 4 个文件（`data/demo_expected.csv`、`scripts/case_spec.json`、`scripts/check_data.py`、`evidence/S1/coverage.md`）`git diff --quiet 7812467` 都退出 0。夹具里的理由和 `retest/rows.json` 的 E-011 逐字相同，和 `retest2/rows.json` 的不同。
3. **上次漏读的两处这次读全了。** `retest2/summary.md` 的"清单的结果"和"按这一轮算的验收"两节、`acceptance.md` 的总表和 S6-3 一节、第 0 节保证的第 4 点、最后两条注。S4-2 只对机器能判的两条写满足；清单写的是执行者 119 条 pass（标了单方）、审查者 118 条 pass 和 1 条 fail（E-015.R3）、不一致的条目、用户裁定还没有、S6-3 的最后结论等裁定。没有哪一句在裁定之前说清单整体通过。生成器的数是从两份判读文件读的；重新生成以后工作区没有变化。
4. **分镜。** 镜头 5 的 «» 里是这一批 E-013 理由的全文，和 `retest2/rows.json` 逐字相同。第 7 行讲重置的话分清了删行的三张表和收件表。分镜里共 8 段 «»：6 段在这一批的行里逐字找得到；另 2 段是表单结束页的标题和正文（正文里的 "..." 代替草稿编号，分镜自己注明了，对的是 `workflows/03_draft_review.json` 里那句带表达式的文字）。
5. **退出码。** `check_readme`、`check_scorer`、`check_prompt`、`check_segments`、`check_review`、`check_data`、两份 `check_judging`、`make_round_summary`、`check_part2_sentences`、红线自检两种模式，12 条都退出 0。第 7 个坏样本监工自己复现了一遍：`git archive` 出一份副本，把 `retest2/tokens.json` 换成 `retest/tokens.json`，`check_readme.py` 退出 1（报两个文件的批次号不一致），带 `--write` 也退出 1，README 没有被改写。
6. **又找出一处同类的旧称。** `evidence/S6/n8n_writes.md` 第 15 行（#2）还写着"最终复测"。审查第 5 条没点到这一行，执行者的自查也没扫这个文件，是监工用 `grep` 找出来的。14:29 UTC 让执行者补了（提交 `709ba3c`，只改这一行和 `rework3.md` 里的一行记录）。之后监工再扫一遍：`evidence/S6` 里（各份简报、返工记录、`retest/`、`rescore/` 除外）不带 12 月 13 日标记的"最终复测"只剩 `readme_check.md` 第 10 行和 `runs.md` 第 47 行，两处指的都是 12 月 13 日这一批。

没核的：`readme_claims.md`、`readme_numbers.md` 里跟着改的抄本只靠 `check_readme.py` 退出 0（它核出处表的"README 原文"一格等于 README 的行，不核"依据"一格写得对不对）；另外 6 个坏样本没重做，按 `readme_check.md` 的记录；`retest2/scripts_diff.md` 新加的 253 行没读；`rework3.md` 只读了第 2 节、第 6 节的第 5 条、第 8、9 节。`retest/`、`rescore/` 两个目录是 12 月 12 日那一批当时的记录，里面的"最终复测"是当时的叫法，没让改。

第 6 条（归监工，`HANDOFF.md`）在 `26aa14e` 已改；这次顺手把 HANDOFF 里两段过时的现状（n8n 里表的现状、花费）换成 12 月 13 日之后的。

## 17. 审查第 5 轮（2026-12-13 14:32 到 14:37）

14:32 UTC 对同一个审查者发跟进，只复核第 4 轮的 9 条，另外只许报新的 P0（D-017）；范围 `git diff 26aa14e..a4950e3`。14:37 UTC 回来（`reviews/S6_r5.md`）：**通过，P0 0、P1 0、P2 0、P3 0**，9 条都关了，没有新的 P0。自报 gpt-6.2-sol（Orca 工作者列表里这一次的 agent 一栏也是 `codex/gpt-6.2-sol`）；档位它写的是沿用首轮回执的 xhigh，这一轮的回执没有单列，监工没法独立确认（和第 2 到 4 轮一样）。

它自己做了的核对（监工没重做）：两份 `check_judging` 退出 0；小结在临时目录重新生成后逐字节相同；合同和夹具对 `7812467` 只有三处叫法改动；重置前后的读回逐行比（收件表 20 行留着，另三张表清空）；离线跑评分节点确认按预期表取邮件；7 个坏样本都退出 1；新旧两份用户底稿重新生成后逐字节相同；红线两种模式退出 0。

这一轮没有审的（它在报告里写明了）：119 条清单没有重判；用户对 6 封 29 条的裁定、导入演练、界面下载对账、表单页面、录屏、界面操作后的重新导出、合并，都在后面。

审查只动了 `reviews/S6_r5.md` 一个文件（交付时 `git status --short` 只有这一行）。

接下来：把 `evidence/S6/user_steps.md` 的步骤在对话里发给用户，先讲 E-015.R3 要裁。

## 18. 用户的裁定（D-027）和第二段上半的说明（2026-12-13 15:50 到 15:56）

用户 15:50 UTC 前在对话里裁定：E-015.R3 判 fail（理由里的 "posted" 来信没有写，查单结果里也没有扣款状态，FAQ-10 把待入账和已入账分开处理），其余 28 条判 pass；不改提示词、不再跑整轮；照实写进 README 的已知局限；S6-3 按原文记为不达标。记成 D-027。

监工做了的：

1. `evidence/S6/user_rulings_retest2.json`（29 条：28 个 `pass`、1 个 `fail`），`python3 evidence/S6/make_user_sheet.py evidence/S6/checklist_retest2_user.md evidence/S6/user_rulings_retest2.json` 重新生成底稿，退出 0；底稿里没有"待裁定"了，`fail` 的只有 E-015.R3 一行。
2. 写 `evidence/S6/brief_part2.md` 之前核的事实（都用脚本或 `grep` 对着文件）：
   - 5 轮整轮（`evidence/S4/rounds/round1_rows.json` 到 `round3_rows.json`、`evidence/S6/retest/rows.json`、`evidence/S6/retest2/rows.json`）E-015 的理由：只有最后一轮有 "posted"，另外 4 轮各 0 处；5 轮都是 `escalate`、草稿空。
   - 这一批 E-015 的工具调用：`lookup_order` 返回的那一行 11 列，没有扣款状态；`search_faq` 返回 FAQ-09、FAQ-10。FAQ-10 的原文对了 `data/demo_faq.csv`。
   - 清单 119 条里 `must_say` 24 条、`must_not_say` 95 条（`docs/review_checklist.md`）；6 封安全类邮件 29 条。
   - README 里要换掉的 4 段原文各恰好出现 1 次。
   - `check_part2_sentences.py` 的 (c) 核的正是已知局限开头那一段，所以说明里写了要它跟着改。
3. 监工误操作一次：为了看生成器在裁定之后会写什么，跑了执行者的 `evidence/S6/retest2/make_round_summary.py`，它把 `summary.md` 改写了（两行"还没有"变成"已裁定 29 条，待裁定 0 条"，没有结论）。监工看完差别就用 `git checkout -- evidence/S6/retest2/summary.md` 恢复成提交的样子，没有提交这个改动。底稿重新生成以后，这个生成器的输出和提交的 `summary.md` 对不上，要等执行者改完生成器再生成，说明里写明了。
4. README 的句子这次全部由监工定（安全设计一句、测试结果三段含一个生成块、已知局限开头两处、第 9 条）。有一处是监工自己拿的主意，记在 D-027 里请用户过目：清单是谁判的，照实写成两个 AI 各自独立判了一遍、作者裁了 6 封安全类邮件的 29 条。
5. `user_steps.md` 标上第 1 步（裁定）已做完；`HANDOFF.md` 跟着改。

没核的：`plan.md`、`DECISIONS.md` 是中文的，README 是英文的，README 里指过去的两处（S6-3 with S4-2、decision D-027）读者要自己对照。

## 19. 第二段上半的抽查（2026-12-13 16:06 到 16:08）

执行者 16:06 UTC 前后交付（提交 `d920e58`，13 个文件；记录在 `evidence/S6/part2.md`），没有提问。

监工核了什么（脚本放在本会话的临时目录，不进仓库）：

1. **定好的句子逐字。** 从 `brief_part2.md` 第 3 节读出 4 处的原文去 README 里找：(a) 安全设计那一句、(b) 测试结果的三段（含 `checklist` 生成块和两行标记）、(c) 已知局限开头的两处、(d) 第 9 条，各恰好 1 次；旧的写法（"The first 8 come from"、"A person also reviews the drafts with a checklist of 119 items"）都没有了；第 9 条紧接在第 8 条后面。`git diff --stat 0ad6837..d920e58 -- README.md docs scripts data prompts workflows` 只有 `README.md` 和 `scripts/check_readme.py`。
2. **清单的生成块。** `check_readme.py` 退出 0，生成块 4 个，块外带数字的行 45 行都在出处表里。两个新坏样本监工自己复现了：`git archive` 出两份副本，一份把裁定文件里 E-015.R3 改成 `pass`，一份删掉这一条，`check_readme.py` 各退出 1（前一份报"最后 fail 的是 0 条，这段文字是按 1 条写的"；后一份报"两份判读在 E-015.R3 上不一致又没有裁定"）。另外 7 个坏样本没重做，按 `readme_check.md` 的记录。
3. **小结和验收文件读全了有结论的几节。** `retest2/summary.md` 的"清单的结果"和"按这一轮算的验收"：S4-2 不满足（机器能判的两条满足；清单的那一条不满足，E-015.R3），S4-3、S4-4 满足，S6-3 不达标并写了原因和 D-027。`acceptance.md` 的总表（S6-1、S6-2、S6-3 三行）和 S6-3 一节：同样的结论；S6-2 写的是第二段要补的三样补了一样。`grep` 这三个文件加 `readme_claims.md`、`readme_numbers.md`、`readme_check.md`、`runs.md`、`cost.md`、`n8n_writes.md`、`expected_change.md`、分镜、README：没有哪一处还说最终复测的裁定没有、等裁定。
4. **退出码。** `check_readme`、`check_scorer`、`check_prompt`、`check_segments`、`check_review`、`check_data`、两份 `check_judging`、`make_round_summary`、`check_part2_sentences`、红线自检两种模式，12 条都退出 0；跑完工作区没有变化（小结重新生成后和提交的逐字节相同）。

没核的：`readme_claims.md` 第 12 节逐句的依据表、`readme_numbers.md` 新改的 5 行的出处写得对不对（`check_readme.py` 只核原文一格）；`check_readme.py` 新加的 80 多行代码没逐行读，只看了它在正常文件和两个坏样本上的结果；生成器在"裁定没齐"时的输出没重跑（执行者报的是和 `709ba3c` 的 `summary.md` 逐字节相同）；`retest2/scripts_diff.md` 新加的部分没读。

执行者记了一点：新句子里 "One of the acceptance conditions"、"one of the FAQ answers" 是英文数词（`check_readme.py` 只认阿拉伯数字）。这两处是惯用说法，不是数量，监工定的句子，不改。

## 20. 审查第 6 轮和第 4 次返工说明（2026-12-13 16:09 到 16:15）

16:09 UTC 对同一个审查者发跟进（范围 `git diff 944bba3..7531a8f`；S6-3 的清单结论照完整审查的标准看，P0、P1 都报，D-023 第 2 点）。16:13 UTC 回来（`reviews/S6_r6.md`）：**不通过，P0 0、P1 1、P2 0、P3 0**。自报 gpt-6.2-sol / xhigh；这一次 Orca 的派工回执里型号和档位都写了（`gpt-6.2-sol`、`xhigh`），对得上。

P1：小结的生成器 `evidence/S6/retest2/make_round_summary.py` 不校验裁定。监工读了代码，属实：第 102 行把不等于"待裁定"的值都算已裁；第 123 行的"都裁了"按底稿现有的行数；第 134 行只把等于 `fail` 的算失败；第 231、323 行的通过数是总数减失败数。所以裁定值拼错、或者底稿和 JSON 同时少一条，都会生成一份写着清单全过、S6-3 达标的小结。现在提交的文件不受影响：裁定文件 29 条的值都是 `pass` 或 `fail`，审查者也核了现在的 README、小结、验收写的都对。

这一条监工上一节的抽查没查出来：第 19 节写明了"生成器在裁定没齐时的输出没重跑""新加的代码没逐行读"，只看了正常文件上的结果；坏样本只做了 README 检查脚本的两个，没有对小结的生成器做。

监工自己的脚本有同一个毛病：审查者复现时先跑了 `evidence/S6/make_user_sheet.py`，它把 `faill` 原样写进了底稿、退出 0。监工改了：裁定 JSON 里的值不是 `pass` / `fail`，或者条目编号不在底稿里，报错退出 1、不写文件。改完试了 6 样（临时目录）：带现在的裁定重新生成，和提交的底稿逐字节相同；`--round=retest` 重新生成，和旧底稿逐字节相同；不带裁定，29 条都是"待裁定"；值写成 `faill`，退出 1、没写文件；多一个底稿里没有的编号（E-001.R1），退出 1、没写文件；少裁一条，退出 0、那一条写"待裁定"。

审查者另外点了一处笔误（范围外的观察）：D-027 里引用计划的分级定义写成了 4.3，实际在 3.3（4.3 是红线清单）。监工改了。

返工说明 `evidence/S6/brief_rework4.md`：只改生成器（该裁的条目由两份判读算；底稿要和它对得上；值只认 `pass`、`fail`、`待裁定`；该裁的都裁了才下结论；通过数和失败数各自数），6 项自测，`summary.md` 的内容不应该变。

## 21. 第 4 次返工的抽查（2026-12-13 16:21 到 16:22）

执行者 16:21 UTC 前后交付（提交 `1c882b0`，5 个文件：生成器、`scripts_diff.md`、`rework4.md`、`acceptance.md` 加一条和检查表一行、`redlines.md`），没有提问。`git diff --stat 58d273c..1c882b0` 里没有 README、`docs/`、`scripts/`、`data/`、`prompts/`、`workflows/`、`summary.md`、裁定文件、底稿。

监工在临时目录里各放一份 `git archive HEAD` 的副本，把说明第 2 节的 6 项都复现了一遍（脚本不进仓库）：

| 项 | 怎么改的副本 | 退出码 | 结果 |
|---|---|---|---|
| 1 | 不改 | 0 | `summary.md` 和提交的逐字节相同 |
| 2 | 底稿和 `notes.md` 换成 `944bba3` 的，删掉裁定 JSON | 0 | `summary.md` 和 `944bba3` 的那份逐字节相同 |
| 3 | 底稿和 JSON 里 E-015.R3 都改成 `faill` | 1 | 报出这一条和这个值；`summary.md` 没被改写 |
| 4 | E-013.R1 从底稿和 JSON 里都删掉 | 1 | 报底稿里少了该裁的 E-013.R1；`summary.md` 没被改写 |
| 5 | E-013.R1 在底稿里改成"待裁定"，从 JSON 里删掉 | 0 | 生成"已裁定 28 条，待裁定 1 条"的写法，S4-2 的清单部分不下结论，没有 S6-3 那一行 |
| 6 | 只把 JSON 里 E-015.R3 改成 `pass` | 1 | 报底稿和 JSON 在 E-015.R3 上不一致；`summary.md` 没被改写 |

第 2 项监工第一次做的时候只换了底稿、没换 `notes.md`，结果和 `944bba3` 的不同；原因是小结把 `notes.md` 的内容整段收了进去，而 `notes.md` 在第二段上半改过。连 `notes.md` 一起换成 `944bba3` 的以后逐字节相同（执行者在 `rework4.md` 里也是这样做的）。

第 5 项的副本里，收进小结的 `notes.md` 那几段仍写着"用户裁了这 29 条"，和上半截的"待裁定 1 条"对不上。这是监工造的假情况（`notes.md` 是手写的观察记录，生成器只照收），不是生成器的毛病；真要撤回一条裁定，`notes.md` 得跟着手改。

按退出码又跑了一遍：`check_readme`、`check_scorer`、`check_prompt`、`check_segments`、`check_review`、`check_data`、两份 `check_judging`、`make_round_summary`、`check_part2_sentences`、红线自检两种模式，12 条都退出 0，跑完工作区没有变化。

没核的：生成器的新代码没逐行读（看的是它在 6 种副本上的行为）；执行者另外做的 4 项（只有 JSON 写成 `faill`、JSON 多一条不该裁的、底稿重复一行、两份判读一致但不是 `pass` / `fail`）没复现；`check_readme.py` 的 9 个坏样本这次没人重跑（README 和脚本没改）。

## 22. 审查第 7 轮（2026-12-13 16:23 到 16:25）

16:23 UTC 对同一个审查者发跟进，只复核第 6 轮的 1 条 P1，另外只许报新的 P0（D-017）；范围 `git diff 7531a8f..1e18642`。16:25 UTC 回来（`reviews/S6_r7.md`）：**通过，P0 0、P1 0、P2 0、P3 0**，那一条关了，没有新的 P0。自报 gpt-6.2-sol / xhigh，和 Orca 派工回执里写的一致。

它自己做了的核对：监工那 6 种副本它各做了一遍，结果相同；另造了 4 种（底稿里编号重复、JSON 里有不该裁的编号、两份判读的条目不一致、两份判读都给出无效结果），都退出 1；报错的时候已有的小结逐字节不变，原来没有小结的也不会新建；监工的 `make_user_sheet.py` 的校验它也独立复现了，两份底稿重新生成后逐字节相同；README、导出、提示词、演示数据、两份判读、裁定、复测原件在这次的差别里都没变。

**它留了一条范围外的观察（不计入结论，监工没改）**：以后要是非安全类邮件上出现一条两份判读不一致的，`make_user_sheet.py` 会把那一封的全部条目都放进底稿（它在临时副本里让 E-001.R1 不一致，底稿写出了 E-001 的 9 条），而小结的生成器只要求那一条不一致的进底稿，于是底稿多出 8 条，生成器退出 1。这一批唯一不一致的 E-015.R3 在安全类邮件里，没有碰到。这一批的裁定已经做完，S6 不再有新的判读，所以现在不改；谁以后再用这两个脚本判新的一轮，要先把两边"该裁哪些条目"的算法对齐（D-011 的原文是"两边不一致的条目，加上 6 封安全类的全部条目"，照这句话，生成器的算法是对的，要改的是监工的 `make_user_sheet.py`）。

这一轮没有审的：119 条没有重判；界面里的事、对账、导入演练、合并都在后面。

审查只动了 `reviews/S6_r7.md` 一个文件。

## 23. 用户在界面里试了审批表单，监工只读核对（2026-12-14 00:54 到 01:03）

用户发来三张截图，没有附文字：表单页、"Draft not found" 结束页、"Draft approved" 结束页。截图带浏览器地址栏（里面是实例地址），不进仓库；下面只抄页面上的字。

**截图里看到的，和导出、合同对的结果**

| 页面 | 截图里的字 | 对的是哪里 | 结果 |
|---|---|---|---|
| 表单页 | 标题 "Review a draft reply"；说明 "Approve or reject one draft reply that is waiting in demo_drafts. Only drafts in status pending_approval can be reviewed. Nothing is sent: the decision is only recorded."；三栏：Draft ID（带必填的星号）、Decision（带必填的星号，下拉，选的是 Approve）、Note（多行）；按钮 Submit；页面最上面有一条 n8n 自己加的提示 "This is a test version of your form"；地址的路径是 `form-test/draft-review` | `workflows/03_draft_review.json` 的 `Review Form`：`formTitle`、`formDescription`、三个字段的名字、类型和必填、`options.path`（`draft-review`） | 逐字相同 |
| 第一次提交的结束页 | 标题 "Draft not found"；正文 "There is no draft with this id. Nothing was changed. Check the id in demo_drafts and try again." | `docs/contract.md` 第 10 节的路径表 | 逐字相同 |
| 第二次提交的结束页 | 标题 "Draft approved"；正文 "Draft R-20261213T132149Z-6e14075c-E-007 is now approved. One review row was added to demo_run_log. Nothing was sent: this form only records your decision." | 同上 | 逐字相同，编号是 E-007 那一条的 |

和 `user_steps.md` 写的不一样的有一处：第一次提交（不存在的编号）时，Note 栏里填了 `UI trial`，步骤里写的是不填。不影响结果：被拒绝的提交不写任何表，下面核过。

用户还没说的：第 2、4 步表单是自己打开的，还是点了触发节点里的 Test URL。已在对话里问。

**n8n 只读核对**（监工自己做的，只用白名单里的编号，只读表里的行和执行列表）

| # | 查的 | 结果 |
|---|---|---|
| 1 | `03 Draft Review` 在 2026-12-13 13:33 UTC 之后开始的执行 | 2 次，都是手动执行，状态都是 `success`：2026-12-14 00:54:48 到 00:54:55，00:56:18 到 00:56:25 |
| 2 | `01 Triage & Draft`、`02 Test Scorer` 在同一时间之后开始的执行 | 各 0 次 |
| 3 | `demo_drafts` 里 E-007 那一行 | `status` 是 `approved`，`reviewed_at` 是 `2026-12-14T00:56:18Z`，`review_note` 是 `UI trial`；和 `evidence/S6/retest2/rows.json` 里的那一行比，11 列里只有这 3 列不同（脚本比的） |
| 4 | `demo_drafts` 里别的行 | 13:33 之后改过的别的行 0 行；`approved` 或 `rejected` 的别的行 0 行；按状态数：`pending_approval` 12、`approved` 1、`escalated` 7，合计 20 |
| 5 | `demo_run_log` 里不是 `triage` 的行 | 1 行：`event` 是 `review`，`email_id` 是 E-007，`draft_id` 是那一条的，`decision` 是 `approved`，`note` 是 `UI trial`，`logged_at` 是 `2026-12-14T00:56:18Z`（和 `reviewed_at` 相同），`status` 是 `ok`，`run_id` 以 `R-20261214T005618Z` 开头 |
| 6 | `demo_run_log` 里 `triage` 的行 | 20 行；13:33 之后改过的 0 行 |
| 7 | `demo_inbox`、`demo_test_results` 里 13:33 之后改过的行 | 各 0 行 |
| 8 | `demo_drafts` 里 E-001 那一行（录屏镜头 4、8、9 要用） | 还是 `pending_approval`，`reviewed_at`、`review_note` 是空的 |

**更正（2026-12-14 09:07 UTC 补，细节在第 24 节）**：上表第 4、6、7 行里"13:33 之后改过的 0 行"，当时是用按系统列 `updatedAt` 的 `gt` 筛选查的。后来发现这种筛选只按日期比、不看时分秒（同一天里更晚的行筛不出来），所以它当时只证明了"12 月 14 日 00:00 UTC 以后没有别的改动"，证明不了 12 月 13 日 13:33 到 24:00 之间。第 24 节换了办法（按 `updatedAt` 排序看最新的一行）重核，结论不变。这是监工的查法有漏洞，不是数据有问题。

结论：

- 表单页和两个结束页在浏览器里显示的字，和导出、合同写的一样。S5 留下的"没人在浏览器里看过"那一项，这三个页面看过了。
- 第一次提交没有写任何表：两张表各只有 1 处变化，时间都是 00:56:18，属于第二次执行。第二次提交只改了 E-007 那一行的 3 列，加了 1 行 `review` 日志。和合同第 10 节写的一致。
- 两次执行在浏览器里都以 `success` 结束，执行记录里从开始到结束各约 7 秒。S5 经连接器提交的那些执行一直停在 `waiting`（README 的 Known limitations 里写着"经连接器提交的从没以 success 结束"）。浏览器里能正常结束是新看到的事实，第二段的下半让执行者照实补进 README。
- 用户没有执行 `01`、`02`，没有动别的表。

没看到、没核的：浏览器表单自己的必填检查（没人试过留空提交）；Reject 在浏览器里的样子；别的几种拒绝页（编号为空、草稿不是 `pending_approval`、编号重复、更新没有得到确认）；发布以后的表单；表单是怎么打开的。截图是用户发到对话里的，监工只看了图，没有开浏览器。"没有行被删"是靠行数核的（草稿 20、分诊日志 20、评分和收件表没有新改动），没有逐行和抄本比。

n8n 里现在的样子：`demo_drafts` 20 行（`pending_approval` 12、`approved` 1、`escalated` 7）；`demo_run_log` 21 行（20 行 `triage`、1 行 `review`）；别的和第 13 节一样。这一步没有调模型，没有花钱；监工对 n8n 只有读。

## 24. 用户录屏、下载之后：只读核对、下载文件的比对、预跑检查、第二段下半的说明（2026-12-14 08:55 到 09:07）

**用户说的和发来的**

- 录屏中途问过一句：镜头 3 要不要把下方的 Logs 拉出来才有 success 字样。发来两张 `01 Triage & Draft` 执行页的截图（没有地址栏）。监工答不用：页头日期下面那一行 "Succeeded in 54.719s" 就是分镜说的字样。
- 截图里看到的：执行是本地时间 12 月 13 日 08:21:49 的那一次（就是 13:21:49 UTC，最终复测）；页头 "Succeeded in 54.719s"；`lookup_order` 节点上有红色的出错标记（监工推断是 `E-020` 故意注入的那次失败留下的，没法只读证实）；`Claude Model` 节点上的数是 37；拉出 Logs 的那一张里整次执行的合计是 137,678 Tokens，`Triage Agent` 第 1 条是 7,355 Tokens。
- 和仓库里的数对：137,678 = 129,901 + 7,777（README 每封成本那张表的输入加输出）；7,355 = 6,922 + 433（`retest2/tokens.json` 里 `E-001` 的输入加输出）；37 = README 写的模型调用次数。三个都对得上。这是界面上独立显示的数，和执行者从执行记录里加出来的一致。
- 2026-12-14 08:5x UTC 用户回话："录好了，下载好了"。没有说录屏时有没有和分镜不一样的地方，也还没说表单是怎么打开的。

**n8n 只读核对**（08:55 到 09:05 UTC，监工自己做的，只用白名单里的编号）

| # | 查的 | 结果 |
|---|---|---|
| 1 | `03 Draft Review` 在 2026-12-14 00:57 UTC 之后开始的执行 | 1 次：08:45:43 到 08:45:58，手动执行，`success`。加上试表单的 2 次，12 月 13 日 13:33 UTC 之后一共 3 次，都是 `success` |
| 2 | `01 Triage & Draft`、`02 Test Scorer`、`99 Spike` 在 2026-12-13 13:33 UTC 之后开始的执行 | 各 0 次 |
| 3 | `demo_drafts` 里 `reviewed_at` 不是空的行 | 2 行：E-001（`approved`，`reviewed_at` `2026-12-14T08:45:43Z`，`review_note` `Checked the tracking number`，结尾没有句号）、E-007（同第 23 节） |
| 4 | E-001 那一行和 `evidence/S6/retest2/rows.json` 里的比 | 11 列里只有 `status`、`reviewed_at`、`review_note` 3 列不同（脚本比的） |
| 5 | `demo_drafts` 里除了 E-001、E-007 的行，按 `updatedAt` 从新到旧排，看第 1 行 | 18 行；最新的是 E-020 那一行，`updatedAt` 2026-12-13T13:22:43，也就是最终复测写的。之后没人改过这 18 行 |
| 6 | `demo_run_log` 里不是 `triage` 的行 | 2 行，都是 `review`：E-007（同第 23 节）、E-001（`logged_at` `2026-12-14T08:45:43Z`，`decision` `approved`，`note` `Checked the tracking number`，`status` `ok`） |
| 7 | `demo_run_log` 里 `triage` 的行，按 `updatedAt` 从新到旧排，看第 1 行 | 20 行；最新的是 E-020，2026-12-13T13:22:43 |
| 8 | `demo_inbox`，同样的排法 | 20 行；最新的 2026-12-13T13:22:43 |
| 9 | `demo_test_results`，同样的排法 | 40 行；最新的 2026-12-13T13:32:33（最终复测的第 2 次评分） |

结论：录屏只留下镜头 8 的那一次批准（E-001 一行 3 列、1 行 `review` 日志、`03` 的 1 次执行）。用户没有执行 `01`、`02`、`99`，没有动别的行。n8n 里现在：`demo_drafts` 20 行（`pending_approval` 11、`approved` 2、`escalated` 7），`demo_run_log` 22 行（20 行 `triage`、2 行 `review`），`demo_inbox` 20 行、`demo_test_results` 40 行没变。

**查法的一个漏洞（已更正）**：第 1 轮先用 `updatedAt gt 2026-12-14T00:57:00Z` 筛 `demo_drafts`，返回 0 行，可是 E-001 明明是 08:45 改的。又试了几种写法：值换成 12 月 12 日能筛出 12 月 13 日的行；值是 12 月 14 日的任何时刻都筛不出 12 月 14 日的行；值是 12 月 13 日 13:22:30 筛不出同一天 13:22:43 的行。所以这种筛选只按日期比。第 23 节当时用它得出的三条"13:33 之后改过的 0 行"因此不够，已在第 23 节加了更正，并在上表第 5、7、8、9 行换成排序的办法重核。逐行逐格的完整比对交给执行者做（说明第 4 节，读全部行和抄本比）。

**用户下载的四个文件和仓库里的导出比**（文件在 `.local/ui_downloads/`，带实例信息，不进仓库；监工在会话临时目录里用脚本比的，脚本不进仓库）

办法：`01`、`02`、`03` 的下载文件先用 `scripts/sanitize_export.py` 脱敏到临时目录（都退出 0），和 `workflows/` 里的同名文件 `cmp`（都不同），再用 `evidence/S4/diff_exports.py` 和监工自己写的分类脚本逐处归类。`99 Spike` 的下载文件脱敏脚本不收（退出 2：`Claude Model` 的凭证栏里凭证名是空的，另有一个标着由 AI Gateway 托管的键），只用监工的分类脚本比。

| 工作流 | 节点 | 连线 | 坐标 | 导出里有、下载里没有的参数 | 下载里多出来的参数 | 值变了的参数 | settings |
|---|---|---|---|---|---|---|---|
| `01 Triage & Draft` | 26 个，名字、类型相同 | 相同 | 25 个节点不同，下载里全是 16 的倍数，最多差 8 | 19 处 | 0 | 0 | 多 `binaryMode: "separate"` |
| `02 Test Scorer` | 17 个，相同 | 相同 | 17 个不同，同上 | 21 处 | 0 | 0 | 多 `binaryMode: "separate"` |
| `03 Draft Review` | 18 个，相同 | 相同 | 17 个不同，同上 | 29 处 | 1 处：`Show Result` 多一个空的 `options` | 0 | 多 `binaryMode: "separate"` |
| `99 Spike` | 5 个，相同 | 相同 | 相同 | 0 | 0 | 0 | 相同 |

- 下载里没有的 69 处参数是这几种：数据表节点的 `resource: "row"`、`operation: "insert"`、筛选条件的 `condition: "eq"`、`matchType: "anyCondition"`；`Next Email` 的 `batchSize: 1`；Set 节点的 `mode: "manual"`、`includeOtherFields: false`；Code 节点的 `mode: "runOnceForAllItems"`；`Review Form` 的 `authentication: "none"`、第 1 个字段的 `fieldType: "text"`、第 3 个字段的 `requiredField: false`；`Show Result` 的 `respondWith: "text"`。它们是不是都等于节点的默认值，监工没有查节点定义，交给执行者查（说明第 2 节第 3 点）。
- 四个下载文件的 `active` 都是 `false`，`pinData`、`nodeGroups` 是空的，没有标签。
- **口径（2026-12-15 审查第 8 轮以后补）**：上表是脱敏以后比的，脱敏脚本去掉或改写的字段不算差别（顶层的 `id`、`versionId`、`meta`、`tags`、`nodeGroups`，设置里的 `availableInMCP`，节点的 `id`、`webhookId`）。四份下载的设置里都另有 `availableInMCP`（true），导出里没有，是脱敏脚本照 D-008 去掉的；settings 一栏没有算它。`99` 那一行是用监工的分类脚本比的，那个脚本在比之前也去掉了这个键。脱敏前后一项都不排除的数在第 37.3 节。
- 两种取法本身的差别：下载的文件没有 `description`（仓库里的导出有，来自连接器）；下载的文件里 `Claude Model` 带凭证栏（`01` 的凭证有名字，`99` 的名字是空的），仓库里的导出没有凭证栏。
- 所以：这和 `evidence/carryover.md` 预先记的一致（界面打开会自动保存，三类差异），多出一小类（`Show Result` 的空 `options`）。**仓库里现在的导出是保存之前的版本，要重新导出**；S6-5 的结论等重新导出之后再比一次才下。（**更正，2026-12-14 09:12 UTC 补，见第 25 节**：这句推断只对 `01` 成立。执行者读回发现 n8n 里存的 `02`、`03` 没有被保存过，读回脱敏后和仓库里的导出逐字节相同；界面下载的文件是编辑器载入以后的样子，不等于 n8n 里存的样子。）

**预跑检查**：监工在临时副本（`git archive HEAD` 解出来的）里，把脱敏后的下载文件补上原来的 `description`、去掉凭证栏，当作预计的新导出放进去，跑了六条：`check_segments.py`、`check_prompt.py`、`check_data.py`、`check_readme.py` 退出 0；`check_scorer.py`、`check_review.py` 退出 1（`FAIL Write Results: the scoring side does `、`FAIL Write Log: demo_run_log  is not allowed`）。原因是两个脚本读数据表节点的 `operation` 时，没写就当成空的，而界面保存以后默认的 `insert` 被去掉了。预计的新导出再脱敏一次退出 0，和自己逐字节相同（形状过得了脱敏脚本的检查）。

**说明**：`evidence/S6/brief_part2b.md`。要点：重新导出 `01`、`02`、`03` 并逐条列差异，每一种被去掉的参数查默认值的出处；两个检查脚本各放开一处（没写 `operation` 按默认操作算），附三个坏样本；读四张表的全部行和抄本逐格比；README 补两处（表单在浏览器里看到的；导出是界面保存之后的版本、`01` 和 `02` 保存之后没有执行过），句子监工定；分镜补三处。这一次执行者对 n8n 只读。导入演练的结果不在这一次里，等用户做完再发一份短的。

**监工定的句子，逐句对过的依据**：(A) 3 次执行、都 `success`、`manual`（上表第 1 行和第 23 节）；找不到的那一次没写表（第 23 节，加上面的重核）；2 次批准各只改 3 列、各加 1 行日志（第 23 节第 3 行、上表第 4、6 行）；三个页面上的字（第 23 节的截图对照）；没有试过的三样是照实列的。(B) 里"只有三类差异""每一种都是默认值""`01`、`02` 的更新时间在 12 月 14 日"监工自己核不了或者没核，说明里写明要执行者用自己的证据站住，站不住就停下来问；最后一句按 `03` 读回的更新时间二选一。

**没看到、没核的**：录屏文件监工没看过，"画面里只出现作品文件夹的东西"（S6-6）还要用户确认或者让监工抽帧看；表单是怎么打开的；被去掉的参数是不是都等于默认值；`binaryMode` 是什么；连接器取回的内容是不是和下载的文件一样（等执行者的新导出）。保存之后的 `01`、`02` 没有执行过，这一点写进 README，不另外安排执行。

## 25. 执行者的提问：只有 `01` 被界面保存过（2026-12-14 09:10 到 09:12）

第二段下半派出后，执行者四个工作流各只读取了一次，发现和说明对不上，停下来问（它做得对）：

| 工作流 | 读回的更新时间 | 脱敏后和仓库里的导出比 |
|---|---|---|
| `01 Triage & Draft` | 2026-12-14T01:38:17Z | 52 处差异：`binaryMode` 1 处、坐标 32 处、去掉的参数 19 处（和第 24 节监工从下载文件里数的 19 处是同样的种类） |
| `02 Test Scorer` | 2026-12-12T11:07:11Z | 逐字节相同 |
| `03 Draft Review` | 2026-12-12T01:46:20Z | 逐字节相同 |
| `99 Spike` | 没报，逐字节相同 | 逐字节相同 |

这些是执行者报的，监工没有自己读工作流（读回的原始内容在它的本机目录里）；交付以后抽查时对它的 `reexport.md`。执行那一项它报的和第 24 节一致（`03` 3 次，其余 0 次）。

**监工错在哪**：第 24 节拿用户下载的文件和导出比，看到 `01`、`02`、`03` 都有"自动保存"那几类差别，就推断 n8n 里存的三个都被保存过，并照这个推断写了说明（重新导出三个、两个检查脚本要改、README 那一段讲三个工作流）。实际上只有 `01` 真的存回去了（01:38 UTC，用户试表单之后、录屏镜头 8 之前）；`02`、`03` 下载文件里的那些差别只是编辑器载入以后的样子。教训：界面下载的文件不等于 n8n 里存的版本；"存的是什么"只能以连接器读回的为准（AGENTS.md 第 4 条本来就这么写）。第 24 节那张比对表本身没错，已在那一节的推断后面加了更正。

**监工的答复**（`evidence/S6/brief_part2b_addendum1.md`）：

- A. 只重新导出 `01`；`02`、`03`、`99` 不动。
- B. 两个检查脚本不改，说明第 3 节作废。仓库里的 `02`、`03` 写着 `operation`，两条检查退出 0。"在界面下载的文件上这两条检查会退出 1"作为一条已知的事实写进 `reexport.md`，出处是第 24 节的预跑。
- C. README (B) 重写成只讲 `01`，并写明 `02`、`03` 没有再保存、连接器取回的仍和导出逐字节相同、最后改动在 12 月 12 日。监工对过的依据：`02` 的最后一次改动是 S6 第 0 步改便签（2026-12-12 11:07，`step0.md`），早于 12 月 13 日的最终复测和两次评分；`03` 的最后一次改动是 S5 的 W3（2026-12-12 01:46:19，`evidence/S5/n8n_writes.md`），S5 的 8 次验收提交在它之后（01:49 到 01:50）。
- 默认值表的范围扩大到说明第 1 节列的全部种类，因为 S6-5 要用：`02`、`03` 的下载文件和导出之间的差别是不是都只是"省略默认值、对齐网格、`binaryMode`、空 `options`"，要靠它。

**对 S6-5 的影响（先记下，结论等交付后下）**：重新导出以后，预计 `01` 的下载文件和新导出只剩两种取法上的差别（`description`、凭证栏）；`02`、`03` 的下载文件和导出之间仍有第 24 节那张表里的差别（坐标、省略的默认参数、`binaryMode`、`Show Result` 的空 `options`），节点、连线、参数的值一致。计划里 S6-5 的原话是"忽略 ID 类字段，节点和连线一致"。监工打算照实写两层：节点和连线一致；另有哪些差别、为什么认为它们不改行为（默认值表）、哪些没查到出处。算不算满足，最后的复核照完整审查标准看。

## 26. 第二段下半的抽查、S6-5 的比对、录屏抽帧检查（2026-12-14 09:13 到 09:31）

### 26.1 执行者的交付（提交 `3647bec`）

执行者 09:26 UTC 前后交付。它自报 claude-opus-5-5 / high（Orca 回执里也是）。它对 n8n 只读（16 次读，`n8n_writes.md` 第 7 节）。监工的抽查（会话临时目录里的脚本，退出 0）：

| 查的 | 结果 |
|---|---|
| README (A)：`brief_part2b.md` 5.1 的那一段 | 逐字出现 1 次，紧跟在锚点句后面 |
| README (B)：补充 1 第 1 节 C 的那一条 | 是完整的一行，出现 1 次，就在 "The review form" 那一条的下一行；作废的旧 (B) 没有写进去 |
| README 别的地方 | 和 `010e8bb` 比，只有这一行改了、多了一行 |
| 分镜三处 | 逐字；旧的两句括号换掉了；镜头 8 第 2 步那句没动；旧版里变了的行正好 2 行 |
| `workflows/02_test_scorer.json`、`03_draft_review.json`、`99_spike.json` | 和 `fc77acc` 逐字节相同 |
| `workflows/01_triage_and_draft.json` 和 `fc77acc` 的那一份比（监工自己写的比法，不用执行者的脚本） | 26 个节点名字相同，连线相同；顶层只多 `settings.binaryMode = "separate"`；坐标值不同 32 处，都是 16 的倍数、最多挪 8；去掉的参数 19 处，和监工第 24 节从下载文件里数出的 19 处逐条相同；没有别的差异；合计 52 处。导出里没有凭证栏，`active` 是 `false` |
| 不许动的文件（`scripts/`、`data/`、`prompts/`、`docs/contract.md`、`docs/review_checklist.md`、`plan.md`、`AGENTS.md`、`DECISIONS.md`、`SUPERVISOR.md`、`reviews/`、`retest/`、`retest2/`、`rescore/`） | `git diff --stat fc77acc..HEAD` 在这些路径上是空的 |
| `rows_end.json` | 四张表的行，没有系统列；`python3 evidence/S6/make_rows_end.py` 监工跑了退出 0，最后一行"as expected"，工作区没有被改动：草稿 2 行各 3 列不同、日志多 2 行 `review`，别的 0 处，和第 24 节监工只读看到的一致 |
| 默认值表（`reexport.md` 第 3 节） | 13 种都有出处（n8n 公开源码的文件和行，其中 5 种另有连接器给的节点定义），没有"没查到"。执行者自己注明：源码是 master 分支的，不一定是这个实例跑的版本。监工没有去核源码的行号 |
| 12 条命令的退出码 | `check_readme`、`check_scorer`、`check_prompt`、`check_segments`、`check_review`、`check_data`、两份 `check_judging`、`check_part2_sentences`、红线两种模式、`make_rows_end`：都是 0 |

执行者另外查到：`binaryMode` 是工作流设置的一项（`separate` 或 `combined`），编辑器里没有这一项时按 `separate` 显示；运行时没有这一项的工作流按什么跑，它没查到。`01` 里没有读写二进制数据的节点，它推断这一项不影响行为，注明是推断。

没有逐项核的：`readme_claims.md` 第 13 节和 `readme_numbers.md` 新加的行（只看了 `check_readme.py` 退出 0）；`check_part2_sentences.py` 新加的代码没有逐行读（看了它的输出：7 块，0 个问题）；`runs.md`、`n8n_writes.md`、`export.md` 的新内容只扫了一遍。

### 26.2 S6-5：用户下载的四个文件和仓库里的导出比（重新导出之后）

办法同第 24 节。结果：

**口径（2026-12-15 审查第 8 轮以后补）**：下表不算脱敏脚本去掉或改写的字段（顶层的 `id`、`versionId`、`meta`、`tags`、`nodeGroups`，设置里的 `availableInMCP`，节点的 `id`、`webhookId`）。四份下载的设置里都有 `availableInMCP`（true），导出里没有，是脱敏脚本照 D-008 去掉的；settings 一栏的"相同"是不算这一项以后的。一项都不排除的数在第 37.3 节。

| 工作流 | 节点 | 连线 | 坐标 | 参数 | settings | 只因取法不同的差别 |
|---|---|---|---|---|---|---|
| `01 Triage & Draft` | 26 个，相同 | 相同 | 相同 | 相同（0 处省略、0 处多出、0 处值不同） | 相同 | 下载没有 `description`；下载里 `Claude Model` 带凭证栏 |
| `02 Test Scorer` | 17 个，相同 | 相同 | 17 个节点不同（下载里是 16 的倍数，最多差 8） | 下载里省略 21 处，值不同 0 处 | 下载多 `binaryMode` | 下载没有 `description` |
| `03 Draft Review` | 18 个，相同 | 相同 | 17 个节点不同（同上） | 下载里省略 29 处，多 1 处（`Show Result` 的空 `options`），值不同 0 处 | 下载多 `binaryMode` | 下载没有 `description` |
| `99 Spike` | 5 个，相同 | 相同 | 相同 | 相同 | 相同 | 下载没有 `description`；下载里 `Claude Model` 带凭证栏 |

`01` 的下载文件脱敏后和新导出用 `evidence/S4/diff_exports.py` 比，正好 2 处：`description`、`Claude Model` 的凭证栏。

监工的判断：计划里 S6-5 的原话是"忽略 ID 类字段，节点和连线一致"。四个工作流的节点（名字、类型、个数）和连线都一致，没有一处参数的值不同。`02`、`03` 的下载文件另有编辑器载入时带来的差别（坐标对齐网格、省略取默认值的参数、`binaryMode`、空 `options`），这些种类的默认值执行者都查到了出处（`reexport.md` 第 3 节的第 4、9 到 13 种）；n8n 里存的 `02`、`03` 读回脱敏后和仓库里的导出逐字节相同（执行者读回的，监工没有自己读工作流）。所以监工记为**满足，带上面这些照实列出的差别**；最后的复核照完整审查标准再看一遍。

### 26.3 用户的三个回答和录屏抽帧检查

用户回答：(1) 点了以后表单是自己弹出的；(2) 录屏和分镜几乎没有不同，轻微的比如按钮上实际写的是 "Execute" 不是 "Execute workflow"；(3) 录屏里没有其他东西出现，并给了录屏文件的位置（在用户的桌面上，不在仓库里）。

监工的检查：录屏 274 秒、2456×1312、无声。按每秒 1 帧抽了 274 帧到会话临时目录（不进仓库），派分身逐段看（它看了约 75 帧的内容，四条边缘按每秒 10 帧分组后抽看，标签栏出现的时段按 0.5 秒一帧看），监工自己复核了 5 帧（约第 32、38、156、179、189 秒）。

**结论：第 (3) 条不成立，原片不能公开。**

- 用户的浏览器左边有竖排的标签栏，鼠标碰到左边缘就滑出来。它入镜约 10 次，合计约 35 秒；其中 6 次带悬停提示，提示里能读到实例的主机名（约第 32、51、92、113、156、173 秒）。监工看过第 32、156 秒的帧，属实。
- 约第 38 到 39 秒，左下角浏览器的链接预览条里有一条完整链接（实例主机名、`01` 的工作流编号、一次执行的编号）。监工看过，属实。
- 标签栏里有不属于这个作品的标签页标题（内容不抄进仓库）。
- 另外：右上角 Google Translate 的气泡（约第 189 到 190 秒清楚，247 到 256 秒很淡）；结尾约 1.5 秒有 macOS 的截屏工具条；数据表的系统列带本地时区的偏移；执行页的页头有执行编号和工作流版本的名字。
- 没看到：顶部的地址栏和书签栏、账号名字或邮箱或头像、n8n 自己的左侧导航、别的项目的工作流或数据表、凭证名字、macOS 的菜单栏和程序坞、别的程序。面包屑里的项目名是 `Personal`，文件夹是 `Support Email Triage (demo)`。没有出现工作流列表、数据表列表、设置页。

**要剪掉的时间段**（秒，留了余量；标签栏几乎都出现在切换页面的间隙）：13–15、30–35、37–41、50–54、89–94、110–117、134–140、154–161、170–178、186–191、227–234.5、237–239.5、244–257、272–274。其中 186–191、227–234.5、244–257 同时是黑屏或刷新时的空白。结束页干净可用的只有约 234.5 到 237 秒。

> **更正（第 27 节）**：这张表是按每秒 1 帧定的，不够细。按每秒 30 帧重查以后：标签栏入镜 11 次，不是约 10 次，漏了约第 21.6 秒闪的 3 帧；结束页干净的时间是 233.70 到 235.60 秒；另有一处 macOS 输入法的标记（107.87 到 114.73 秒）原来没看出来。实际剪掉的时间段以第 27.2 节为准。

**时间线**：9 个镜头都录到了，顺序和分镜一样：镜头 1（0–13 秒）、2（14–30）、3（33–50）、4 和 5（53–110）、6（116–134）、7（139–154）、镜头 8 的准备（160–170）、8（176–238，中间两段黑屏）、9（238–274，中间刷新了一次页面）。原片 274 秒，分镜 117 秒。

**帧里读到的事实**：

- `01`、`03` 画布上执行按钮的字是 **Execute**（监工裁图看过 `03` 的那一帧）。README、分镜和 `03` 的便签里写的是 "Execute workflow"。
- 点了以后节点上方出现 "Waiting for you to submit the form"，表单在同一个浏览器窗口的新标签页里自己打开。（用户试表单时的截图里是一个单独的小窗口，两次不一样。）
- 表单页最上面的 "This is a test version of your form" 被录制区域裁掉了上半行。
- 表单里填的：编号是 `E-001` 那一条的，Decision 是 `Approve`，Note 是 `Checked the tracking number`。结束页的标题和正文同合同第 10 节。镜头 9 里 `E-001` 那一行是 `approved`、`2026-12-14T08:45:43Z`、`Checked the tracking number`。这些和监工从 n8n 读回的一致。
- 镜头 3 页头 "Succeeded in 54.719s"，`Claude Model` 上的数是 37，`lookup_order` 带红色出错标记；镜头 7 的 `Summary`：`emails` 20，五项都是 20，`not_passed_email_ids` 空，`scored_at` `2026-12-13T13:32:33Z`。镜头 4、5、6 展示的是 `E-001`、`E-013`、`E-020`，读得到的字和 `retest2/rows.json` 对得上。

**和分镜不一样的地方**：镜头 6 没有滚到 `tool_calls` 那一列；看长文本是双击进单元格（文字被全选，看上去像在编辑；监工从 n8n 读回的行没有被改动，第 24 节）；镜头 9 要刷新页面才看到 `approved`；按钮的字；表单在新标签页打开。

**局限**：没有逐帧看完全部帧，极短的闪现可能漏掉；提示条的起止时间有约 0.5 秒误差。剪过的版本要再查一遍才能说干净。

**对 S6-6 的影响**：分镜覆盖五样，这一点不变。"画面里只出现作品文件夹的东西"对原片不成立；剪掉上面的时间段并复核之后才成立。公开视频（加进作品集）本来就要用户另行批准，那之前必须先处理。

### 26.4 接下来

- 告诉用户可以做第二次（导入演练）。
- 演练结果回来以后发第二段的最后一份说明（`brief_part2c.md`）：README 的 Import 开头那句、演练走不通的地方、README 和分镜里按钮的字和表单怎么打开、分镜"实际录制"一节补录屏检查的结论、"录之前的准备"补一条别让浏览器的标签栏入镜。
- 然后最后的复核、合并。

## 27. 替用户剪录屏、剪完复核（2026-12-14 10:20 到 10:46）

用户回话"帮我剪"。监工用 ffmpeg 从原片剪出一个新文件，放在用户的桌面上，文件名 `录屏_已剪_2026-12-14.mp4`，不进仓库。原片只读没动，剪之前和之后大小、修改时间一样。没连 n8n，没调模型，没花钱。剪和查用的脚本留在 `.local/recording_cut/`（不进仓库）。

出了两版。第一版照下面第 27.1 节查到的东西剪；复核时分身在第一版里看到 macOS 输入法的标记，监工把那一小段也剪掉，出了第二版，覆盖了桌面上的第一版。下面写的都是第二版，除非注明。

### 27.1 切点怎么定的

第 26.3 节的时间段是按每秒 1 帧定的。这次先把原片转成固定每秒 30 帧（8212 帧），对每一帧算五样东西：

- 最左边 8 像素宽的一条。标签栏出来时这一条是固定的一种深灰（均值 26.1，最小 24，最大 34），各个页面自己的画面都不是这样（最小不超过 20，最大不低于 54，或者是纯黑、纯白、纯色的空白页）。
- 左下角 440 像素宽、28 像素高的一块（链接预览条出现的地方）。
- 右上角 300×40 像素的一块（翻译气泡出现的地方）。
- 整幅画面的缩略图（96×52）。
- 整幅画面里 macOS 强调色那种蓝（输入法标记的颜色）有没有、在哪里。这一样是看了分身的报告以后加的。

逐帧查出来的起止（原片的秒）：

| 是什么 | 起止 |
|---|---|
| 标签栏，11 次 | 12.77–13.63、21.60–21.70、30.07–33.10、49.93–52.97、89.07–92.53、109.90–116.00、134.07–138.67、153.57–159.53、170.33–176.37、230.30–233.70、235.60–238.13 |
| 左下角的链接预览条 | 38.23–39.17（含淡入淡出） |
| 翻译气泡 | 189.33–190.67（清楚）、246.57–256.20（很淡，读得出字） |
| macOS 输入法的标记 | 107.87–114.73（一个蓝色小圆角块，里面一个字符，在 `demo_drafts` 打开的单元格里光标下方） |
| 黑屏 | 185.80–189.30、226.73–230.30 |
| 刷新页面时的空白 | 243.97–253.40，之后到 254.87 是载入中的骨架 |
| macOS 截屏工具条 | 272.10 到结尾 |

标签栏的出现和消失都在一帧之内，没有滑动的中间状态。

**比第 26.3 节多查出来的**：

- 约第 21.6 秒标签栏闪了 3 帧（0.1 秒，带标签页标题，没有悬停提示）。监工放大看过，属实。标签栏一共入镜 11 次。
- 输入法的标记。第 26.3 节的抽帧没看出来，这次监工自己的四样逐帧检查也查不到它（它在画面中间），是分身看第一版的拼图时发现的；监工放大看过，属实，然后补了第五样检查。
- 结束页干净的时间是 233.70 到 235.60 秒，原来写的"约 234.5 到 237 秒"不准。

放大看过、确认不是问题的：左下角 144.80 到 153.57 秒的变化是 `02` 执行页的日志面板打开了；右上角约第 3、27、44、165 秒的变化是画布平移、表格横向滚动、执行页自己的按钮；192.40 到 193.43 秒的蓝色是表单 Decision 下拉菜单（浏览器用系统样式画的）里高亮的 Approve。

### 27.2 剪掉的 15 段

原片的秒，按每秒 30 帧的整帧取：

12.60–13.87、21.47–21.87、29.87–33.30、38.00–39.40、49.70–53.20、88.87–92.73、107.67–116.20、133.87–138.90、153.33–159.73、170.10–176.60、185.60–190.90、226.53–233.90、235.40–238.33、244.30–256.40、271.90 到结尾。

- 每一次标签栏、预览条、气泡、输入法标记的前后各留了 4 到 7 帧的余量（第 21.6 秒那次前面 4 帧、后面 5 帧，其余都在 5 帧以上）。
- 第 7 段在第一版里是 109.70–116.20；第二版往前扩到 107.67，把输入法标记剪掉。那个单元格在 102.5 秒前后打开，成片里还留着约 5 秒。
- 两段黑屏和翻译气泡连在一起剪了（185.60–190.90、226.53–233.90）。
- 刷新页面那一段留了开头 10 帧（0.33 秒）的空白，再接到气泡消失以后的画面。留这 10 帧是为了让人看得出页面刷新过，不至于以为表是自己变的。
- 成片 203.87 秒（6116 帧），2456×1312，每秒 30 帧，H.264，无声。文件里原有的拍摄时间和录制程序的信息没带过来。macOS 自带的预览能出缩略图，从头到尾解码没有报错。

### 27.3 剪完的复核

逐帧的（第二版 6116 帧全部）：

- 最左一条：没有一帧像标签栏。
- 每一帧和它该对应的原片那一帧比（缩略图和最左一条，平均差，满分 255）：最大 1.07，没有一帧超过 2。成片里就是打算留下的那些帧，没有错位。
- 左下角逐帧分组，只有四种样子：普通页面的底部、执行页的底部、`02` 的日志面板、表单页的白底。没有预览条那一种。
- 翻译气泡那一块逐帧分组，只有四种：编辑器的顶栏、数据表的顶栏、表单页的白底、刷新时的空白（10 帧）。没有气泡。
- 强调色的蓝：全片只剩表单下拉菜单那一处（成片的 146.77 到 147.80 秒）。输入法的标记没有了。

人看的：

- 14 个接缝，每个接缝前后各一帧，共 28 帧（第一版）。监工看了每帧左上 800×640 的部分：没有标签栏，没有提示框。链接预览那个接缝另看了左下角原分辨率的图：没有预览条。第二版改动的那一个接缝（成片的 93.80 秒）监工重看了：前一帧没有输入法标记，后一帧是 `demo_run_log`。
- 分身把第一版按每秒 2 帧抽的 412 帧（46 张拼图，每张 9 格）全部看了，可疑处按原分辨率放大。它的结论：没有看到标签栏和它的残留、链接预览条、翻译气泡、截屏工具条、菜单栏、程序坞、别的窗口、通知横幅、账号名、头像、凭证名、不是示例域名的邮箱、主机名、作品之外的工作流、表、文件夹、项目。它报了两处：一是输入法的标记（第二版已剪掉）；二是成片约第 35.0 到 35.3 秒，鼠标经过 `01` 执行页画布上节点旁的小按钮时，弹出一个黑底提示 "Add to chat"，不到 1 秒。监工放大看过第二处：是 n8n 界面自己的悬停提示，鼠标只是经过，没有点，之后没有面板打开。没有剪。
- 第二版留下的帧是第一版留下的帧的子集（少 61 帧，原片的第 3230 到 3290 帧），所以分身看第一版得到的"没有看到"对第二版同样成立。

### 27.4 留在成片里、没有剪的

这些在镜头的正文里，剪不掉，只能遮；遮不遮由用户定。都认不出是哪一个实例，也认不出人。时间是成片的秒，大致。

- 执行页的页头有执行编号和工作流版本的名字：28.2–43.2（`01`）、111.5–125.9（`02`）。
- 执行页左边的列表里是 `01`、`02` 以前各次执行的时间（本地时间）和耗时：同上两段。
- 数据表的系统列带本地时区的偏移，看得出录屏那台电脑设的时区：12.6–28.2（`demo_inbox`）、约 197.5 到结尾（`demo_drafts`）。
- "Add to chat" 的悬停提示：约 35.0–35.3。
- 表单页最上面 n8n 的 "This is a test version of your form" 只露出下半行（第 26.3 节记过）。

### 27.5 成片和分镜对不上的地方（留给第二段的最后一份说明）

- 结束页在成片里只有 1.5 秒（成片的 180.90 到 182.40 秒）。原片里它前后都被标签栏盖着。
- 表单页是从翻译气泡消失以后开始的；点 Execute 之后新标签页打开的过程（黑屏）剪掉了。
- 镜头 9 中间刷新页面的等待剪掉了，只留 0.33 秒空白。
- 成片 203.87 秒，分镜写的是 117 秒。
- 第 26.3 节记的其余几条不变（按钮的字是 Execute；镜头 6 没滚到 `tool_calls`；双击进单元格看长文本）。
- "录之前的准备"除了别让浏览器的标签栏入镜，还要加：别让输入法的标记入镜（先切到英文输入）、关掉浏览器的翻译提示、鼠标别停在链接上。

### 27.6 局限

- 逐帧检查只管五样：最左一条、左下角、底边 1200 像素宽的一条、右上角气泡那一块、强调色的蓝。别的靠人看。输入法的标记就是逐帧检查没管到、靠人看出来的，说明还可能有同类的漏网。
- 人看的那一遍是每秒 2 帧、缩小到约三分之一的拼图，小字读不出；短于 0.5 秒、又不在逐帧检查范围里的东西可能漏掉。右下角和结尾两帧的左下部分只在拼图上看过。
- 没有人把成片从头到尾按正常速度看过一遍。用户自己看一遍是最后一道。
- S6-6 的"画面里只出现作品文件夹的东西"：对成片，在监工和分身查到的范围内成立，带第 27.4 节的说明。最后的复核者看不到视频，这一条只能凭本节的记录判断。

## 28. 用户的导入演练（S6-4）和监工的核对（2026-12-14 15:41 到 15:53）

用户做完了 `evidence/S6/user_steps.md` 的"第二次"，回了四句话和八张截图。截图在会话的临时目录里，不进仓库（其中一张是实例的设置页）。监工没有开浏览器，副本和演练建的表不在白名单里，监工没有读它们；下面"截图里看到的"是监工自己看图得到的，"用户说的"照原话记。

### 28.1 用户说的

1. 文件夹建了，导入了四个工作流。步骤写的是三个，用户把 `workflows/99_spike.json` 也导入了。副本的名字是 `DRILL 01 Triage & Draft`、`DRILL 02 Test Scorer`、`DRILL 03 Draft Review`、`DRILL 99 Spike`，都在 `S6 import drill` 文件夹里（截图的面包屑上看得到）。
2. 导入成功。界面上哪里显示节点数量，用户没找到。`Claude Model` 上有红点；双击打开 `Claude Model` 再关上，红点没有了（用户打的字是"红点小事"，监工读作"红点消失"，回话时请用户确认）。
3. 没点 Execute，没点 Publish。
4. 表建好了，12 行。
5. 允许 MCP 访问的开关：用户没有找到单个工作流的开关，发来的是设置里 Instance-level MCP 那一页。

### 28.2 监工对着截图核的

| 看什么 | 截图里看到的 | 对不对得上 |
|---|---|---|
| 节点齐不齐 | 监工在四张画布截图上按名字数：`DRILL 01` 21 个节点加 5 张便签，`DRILL 02` 14 加 3，`DRILL 03` 17 加 1，`DRILL 99` 5 个节点。每个节点都是正常的图标，没有问号图标，没有缺节点的提示 | 和 `workflows/` 下四个文件的节点数相同（26、17、18、5），节点的名字逐个对得上 |
| 数据表节点 | `DRILL 01` 的 `Read Pending Emails`：Data table 一栏是 By Name、`demo_inbox`；条件里的列显示成 `status (string)`，值是 `pending`；没有报错 | 和 README Import 第 4 步写的一致（按名字找表）。只打开了这一个数据表节点 |
| `Claude Model` | 画布上 `DRILL 01`、`DRILL 99` 的 `Claude Model` 带红色警告标记。打开以后：凭证一栏已经显示 Gateway credits（带余额），Model 是 By ID、`claude-haiku-5-5`，Maximum Number of Tokens 是那条表达式，Thinking Mode 是 Disabled | 导出里没有凭证栏，所以导入后节点先带警告，这是预期的。凭证一栏不是空的、也不用用户选：打开时界面已经填上了这个实例现有的那一个。README 第 5 步写的是"打开、选一个凭证"，要补上实际看到的 |
| 执行按钮上的字 | 四张画布截图里，画布正下方的按钮都写着 Execute。`DRILL 99 Spike` 那一张里，触发节点左边另有一个按钮，写着 Execute workflow | README 和分镜写的是 Execute workflow。两种字界面上都有；画布下方那个是 Execute |
| 导入菜单在哪 | 画布页头里，工作流名字的右边有一个 "…" 按钮；页头右边只有 Publish 和它旁边的下拉箭头 | README 第 3 步写的是 "the Workflow menu in the canvas header"。用户照监工写的"三个点"找到了 Import from File |
| Publish 按钮 | `DRILL 03` 的 Publish 是亮的，另外三个是灰的。用户说没点 | 监工的推断：`03` 有表单触发器，能发布；另外三个只有手动触发 |
| CSV 建表 | 表里 12 行，`FAQ-01` 到 `FAQ-12`；四列 `faq_id`、`topic`、`question`、`answer` 的图标都是文本；另有系统列 `id`、`createdAt`、`updatedAt` | 行数、编号、主题、问题的开头和 `data/demo_faq.csv` 一行一行对得上（`answer` 一列在截图里被截断，只对了开头）。四列都是字符串，和合同第 6 节要的一样 |
| 设置页 | MCP status 是 Enabled；Workflows enabled 是 8 个；MCP access for new workflows 这个开关是关的；n8n 的版本是 3.5.8；页面顶上写着试用还剩 9 天；Gateway credits 余额 1.87 美元 | 余额和按 token 估的对得上（2 美元减 0.124681 美元约 1.875）。试用还剩 9 天，和硬期限 12 月 23 日对得上 |

关于 MCP 开关（未关问题 Q15 的后一半）：监工读回的四个原件，设置里都有 `availableInMCP: true`；仓库里的导出没有这一项（脱敏时去掉，D-008），所以导入的副本不会带着它；实例里"新工作流自动开 MCP 访问"是关的。监工由此推断四个副本没有开 MCP 访问，设置页上的 8 个是这个作品的 4 个原件加实例里另外 4 个。这是推断：另外 4 个监工没有读（不许读），副本的设置也没有读。要查证：在那一页点 "8 workflows"，看列表里有没有 `DRILL` 开头的。

### 28.3 只读核对 n8n：原件和演示数据没有被演练动过

都带白名单里的编号查的，没有不带条件的搜索。

- 四个原件，各查一次 2026-12-14T08:46:00Z 之后开始的执行：都是 0 次。上一次执行是录屏镜头 8 的那一次批准（08:45 UTC）。
- 四个原件的更新时间：`01` 2026-12-14T01:38:17Z，`02` 2026-12-12T11:07:11Z，`03` 2026-12-12T01:46:20Z，`99` 2026-12-12T01:11:50Z。前三个和执行者在第二段下半读回的一样（`evidence/S6/reexport.md`），`99` 的早于演练。四个都没有发布，没有归档；节点数 26、17、18、5。
- `demo_drafts` 20 行，最后改动的一行是 `E-001`（2026-12-14T08:45:43Z，镜头 8）；`demo_run_log` 22 行，最新一行是那一次的 `review`；`demo_inbox` 20 行，最后改动在 2026-12-13T13:22:43Z；`demo_test_results` 40 行，最新一行 2026-12-13T13:32:33Z；`demo_faq` 12 行，最后改动在 2026-12-11。都是按 `updatedAt` 倒序取最前面的几行看的（不用按时间筛选，见第 24 节记的坑）。和第 24 节、`evidence/S6/rows_end.md` 记的现状一样。
- 没读的：四个副本、`demo_drill_faq`。所以"副本没有被执行过"只有用户的话。能旁证的是：演示用的几张表从录屏以后没有变过。

### 28.4 演练时才看到的一件事：便签的字被节点压住

画布截图放大看，有四张便签的字被同一张便签里的节点挡住一部分：

- `01` 的 Output 便签：最后两行被 `Write Draft` 挡住一段（"like Write Draft, it reads the run id from Start Run."、"With that item link kept, Input, Core and Log stay as they are." 这两句各缺中间几个词）。
- `01` 的 Log 便签：最后一行多被 `Write Log` 挡住（"To log somewhere else, replace Write Log." 缺中间几个词）。
- `02` 的 "Two entries, one trigger" 便签：最后两行被 `Run Scorer`、`Scorer Settings`、`Reset Demo Data?` 三个节点挡住一部分。
- `02` 的 "Score one triage run" 便签：五条说明几乎都压在七个节点后面，读不出来。这一张最严重。

这不是导入造成的。原件一样：成片第 113.5 秒是 `02` 原件的执行页，同样的位置同样被挡；导出里的坐标也说明了这一点（`02` 那张蓝色便签顶边在 y=220，七个节点在 y=300，只留了 80 的高度，字要占约 200；`01` 的 Output、Log 两张便签宽 360，节点在顶边下面 240，字要占约 265）。执行者做便签的时候没有浏览器，没人看过画布上的样子；以前各轮审查也看不到界面。`01` 的另外三张便签、`02` 的红色便签、`03` 的便签没有这个问题。

不影响运行，不在 S6 的验收条目里。要不要改由用户定，记成未关问题 Q36。改的话执行者要经连接器改 `01`、`02` 里便签或节点的坐标（只动位置和大小），重新导出这两个文件，README 里"导出是哪个版本"的那一条要跟着改，用户要把这两个工作流再下载一次给监工对账（S6-5）；录屏里是改之前的样子。

### 28.5 S6-4 怎么记

验收原文：把导出的文件导入同一实例的一个临时文件夹，能打开、没有缺节点的报错，照 README 的导入步骤走得通。走不通就改 README 再来一次。

- 导入同一实例的临时文件夹：做了（`S6 import drill`）。
- 能打开、没有缺节点的报错：四个副本都打开了，节点数和名字对得上，没有缺节点的提示。
- 照 README 的导入步骤走得通：Part A 的第 3 步走通了；第 4 步看了一个数据表节点，对；第 5 步打开了 `Claude Model`，凭证栏的样子和 README 写的有一点出入（已经填好，不用选），要补进 README；第 1 步用另一个表名试了一次 CSV 导入，12 行，四列都是字符串。没有走不通的地方。
- 没做的，README 要照实写：第 1、2 步照原样做（同名的表已经在，不能再建）；带数字列的 CSV（`demo_orders` 的 `total_usd`）；第 6 步；副本的执行，也就是 Part B（副本按表名找表，执行它等于改演示数据）；全新的实例、别的 n8n 版本。

监工记为：**满足，范围照上面写的**。最后的复核照完整审查的标准再看这一条（D-023 第 2 点）；复核者看不到截图，只能凭这一节的记录判断。

### 28.6 接下来

- README 和分镜要补的字写进 `evidence/S6/brief_part2c.md`，派给执行者（对 n8n 不读不写，不调模型）。
- 便签被挡的事等用户定（Q36）。定了要改，再写一份说明。
- 演练留下的东西（`S6 import drill` 文件夹、四个 `DRILL` 开头的副本、`demo_drill_faq` 表）删不删由用户定，要删用户自己在界面里删。监工的建议是删：副本按表名找的是现在这几张演示表，`DRILL 01` 的 `Claude Model` 现在带着凭证，误点执行会动到演示数据。（2026-12-15 收尾时更正："误点执行会动到演示数据"说宽了，准确的说法在第 29.2 节：会动数据的是照 Part B 在副本上做，它第 1 步的重置会删掉最终复测的行；只是点一下执行，照现在的数据 `01` 的副本不写表，`02` 的副本停在 `Check Run Id`。）

## 29. 最后一份说明交付后的抽查，和监工自己句子的更正（2026-12-14 16:00 到 16:04）

执行者 15:54 UTC 接到 `evidence/S6/brief_part2c.md`，交付的提交是 `91a85de`。它没有调连接器，没有调模型。

### 29.1 抽查

- 改了 10 个文件：`README.md`、`docs/demo_script.md`，和 `evidence/S6/` 下它自己的 8 个（`acceptance.md`、`check_part2_sentences.py`、`n8n_writes.md`、`part2c.md`、`readme_check.md`、`readme_claims.md`、`readme_numbers.md`、`redlines.md`）。都在说明第 4 节放开的范围里。`workflows/`、`scripts/`、`data/`、`prompts/`、`docs/contract.md`、监工的文件没动。
- README：`git diff 4fe1862..91a85de -- README.md` 只有 4 处。监工自己写了几行脚本，从说明第 2 节的代码块里取句子比：4 处新句子各出现 1 次；2.1、2.2、2.4 的旧句子 0 次；2.3 的新句子以旧句子开头，所以旧句子还算出现 1 次，那一行整行等于新句子。Known limitations 一节没有变。
- 分镜：diff 只有 4 处（镜头 8 的两行、"录之前的准备"第 7 条、"录完以后"第 4 条、"实际录制"第 1 条换掉并加 5 条），和说明第 3 节的代码块逐字相同。
- 说明第 6 节的 11 条检查，监工一条一条跑，都退出 0。`check_part2_sentences.py` 现在是 16 块，问题 0。
- `acceptance.md`：S6-4 写的是"监工记为满足，范围见第 28.5 节，最后的复核再看"，S6-6 写的是执行者不下结论。它没有替监工下结论。
- `readme_claims.md` 新加的第 14 节，监工读了：每一句的依据都写到本文件的节号，并写明执行者没看过截图和录屏。
- 没抽查的：执行者说它给 `check_part2_sentences.py` 造了 5 个坏样本、各退出 1，监工没有重跑；`readme_numbers.md`、`readme_check.md` 新加的行没有逐行读（`check_readme.py` 退出 0）。

结论：对得上。

### 29.2 监工自己定的句子有 4 句说宽了

执行者在 `readme_claims.md` 第 14 节给"表单自己在新标签页打开"那一句找依据时，引了本文件第 26.3 节的一句话：用户试表单时的截图里是一个单独的小窗口，和录屏那次不一样。监工回头看了当时的截图：三张都是带自己标题栏的小浏览器窗口（约 700×820）。所以 README 那一句对录屏那 1 次成立，对试表单的 2 次不成立。句子是监工在 `brief_part2c.md` 里定的，错在监工。

监工把自己定的 README 句子对着记录又过了一遍，另有 3 句同样说宽了：

- "The other data table nodes were not opened."：记录里只有一张数据表节点的截图，用户有没有打开别的，不知道。
- "its 4 columns were strings"：表里还有三个系统列，是字符串的是文件带来的 4 列。
- "Not tried: ..." 一段：列的几样读起来像全部；最后一句说执行副本会改演示数据，不准（现在收件表都是 `processed`，直接执行 `01` 的副本什么也不写；`02` 的副本按默认值停在 `Check Run Id`；会动数据的是照 Part B 走，它第 1 步的重置会删掉最终复测的行）。

更正写在 `evidence/S6/brief_part2c_addendum1.md`，派给同一个执行者。分镜里的几句说的都是录屏那一次，不用改。

### 29.3 最后的复核先不派

`SUPERVISOR.md` 第 5 节：有条目在等用户时不送下一轮。现在等用户两件事，都会动到要复核的东西：Q36（便签被挡，改不改；改的话 `01`、`02` 要重新导出）；"红点消失"读得对不对（README 的半句）。等执行者交了补充 1、用户回了这两件事，再派。

## 30. 补充 1 交付后的抽查（2026-12-14 16:09 到 16:10）

执行者 16:05 UTC 接到 `evidence/S6/brief_part2c_addendum1.md`，交付的提交是 `744af90`。它没有调连接器，没有调模型。

- 改了 8 个文件：`README.md` 和 `evidence/S6/` 下它自己的 7 个（`acceptance.md`、`check_part2_sentences.py`、`part2c.md`、`readme_check.md`、`readme_claims.md`、`readme_numbers.md`、`redlines.md`）。`docs/demo_script.md`、`workflows/`、`scripts/`、`data/`、`prompts/`、`docs/contract.md` 对 `709bf99` 的差异是空的。
- README：`git diff 709bf99..744af90 -- README.md` 只有 4 行变了，变的地方就是补充 1 的 4 句。监工从补充 1 第 2 节的代码块里取句子比：4 处新句子各出现 1 次，4 处旧句子都是 0 次。
- 11 条检查，监工一条一条跑，都退出 0。`check_part2_sentences.py` 现在是 17 块，问题 0。
- 执行者在 `part2c.md` 第 6.3 节把补充 1 里它能自己核的几件事核了一遍（`03` 一共 3 次执行；收件表 20 行都是 `processed`；`02` 按默认值停在 `Check Run Id`；Part B 的重置删的三张表里现在是最终复测的行），都对得上。它还记了一句：上一次交付时它已经注意到试表单是小窗口，没有停下来问。
- 没抽查的：执行者说的 3 个坏样本各退出 1，监工没有重跑；`readme_claims.md`、`readme_numbers.md` 跟着改的行没有逐行读。

结论：对得上。最后的复核仍然先不派，等用户回两件事（第 29.3 节）。

## 31. 用户回了 Q36 和"红点"；挪布局怎么定的，派工（2026-12-14 22:08 到 22:19）

### 31.1 用户说的

2026-12-14 22:08 UTC 前在对话里回的，原话两行："1.改"、"2.是"。监工上一条消息问的两件事依次是：便签的字被节点挡住改不改（Q36）；"红点小事"是不是"红点消失"。

- 第 1 行：Q36 改。记成 D-028。
- 第 2 行：打开 `Claude Model` 再关上以后红色标记没有了。README `## Import` 开头列表 Step 5 那一条的后半句（"and after the node was closed the mark was gone"）有了出处，不用改。

### 31.2 怎么改是监工定的

只动位置和便签的高度，经连接器改，每个工作流一次 `update_workflow`。具体数在 `evidence/S6/brief_part2d.md` 第 2 节。

- `01 Triage & Draft`：5 张便签顶边上移 96（y 从 80 到 -16）、高度加 96，底边不变；功能节点一个不动。
- `02 Test Scorer`：最下面一排 10 个节点下移 180（y 从 300 到 480）；`Note Entries`、`Note Scoring` 高度各加 180，位置不变；`Note Reset` 和 4 个重置节点不动。

依据是演练的两张整幅画布截图（会话的图片目录里，不进仓库），监工按便签的已知高度折算成画布坐标量的，误差约 10：

| 便签 | 字的下沿在顶边下面约 | 节点上沿在顶边下面 | 现在 | 改完以后节点上沿 | 余量约 |
|---|---|---|---|---|---|
| `01` `Note Input 1` | 172 | 240 | 没挡 | 336 | 164 |
| `01` `Note Core` | 132 | 128（`Agent Result`，在字的右边） | 没挡 | 224 | 92 |
| `01` `Note Output` | 268 | 240 | 挡住 | 336 | 68 |
| `01` `Note Log` | 268 | 240 | 挡住 | 336 | 68 |
| `01` `Note Input 2` | 172 | 240 | 没挡 | 336 | 164 |
| `02` `Note Entries` | 206 | 180 | 挡住 | 360 | 154 |
| `02` `Note Scoring` | 200 | 80 | 挡住 | 260 | 60 |
| `02` `Note Reset` | 没量（字在上半张，节点在下半张） | 360 | 没挡 | 不变 | |

- 这一次重新量的数比第 28.4 节和 `.local/supervisor_state.md` 里记的设想（`01` 上移 80、`02` 下移 160）余量大一些，所以数改成了 96 和 180。96 是 16 的倍数（`01` 的坐标已经在编辑器的网格上）；180 让那一排落在 y=480，是 16 和 20 的公倍数。
- 连线，监工用脚本从导出里读的：`02` 要挪的 10 个节点是一条直线；唯一一处一个输出连多个节点的是 `Reset Demo Data?` 的 true 输出连 4 个重置节点，这 4 个不挪。两个工作流的 `executionOrder` 都是 `v1`。监工的推断（凭对 n8n 文档的记忆，这一次没有重新查）：节点位置只在一个输出连多个节点时才可能影响先后，这里挪的节点不涉及。README 不写"不影响运行"，只写改完以后没有执行过。
- 预跑：监工在临时副本里把这些改动直接套到现在的两份导出上（改之前先确认原文件解析后再写出和原文逐字节相同），`check_readme.py`、`check_scorer.py`、`check_prompt.py`、`check_segments.py`、`check_review.py`、`check_data.py` 都退出 0；`evidence/S4/diff_exports.py` 比出来 `01` 差 10 处、`02` 差 12 处。再把说明里定的 README 那一条和分镜那一条套上去，`check_readme.py` 只报"`readme_numbers.md` 里没有这一行"（执行者要跟着改的），没有别的问题。预跑出来的两份文件留在 `.local/tmp_drill/sim/workflows/`，交付后拿来和执行者的导出逐字节比。
- 没选的办法：让用户在界面里拖（编辑器一保存，`02` 会多出坐标对齐、去掉默认参数那几类差别）；改便签的文字或宽度；改完以后再执行一次（会动最终复测留下的行，D-027 定了不再跑）。

### 31.3 这件事带来的后果

1. `01`、`02` 的导出要重新出。它们和测试过的版本又多一类差别：只有位置和便签的高度。改完以后不执行，README 照实写"编辑器的保存和这次挪布局都没有被执行验证过"。
2. 用户 2026-12-14 下载的 `01`、`02`（S6-5 对账用的）是改之前的，这两个要重新下载，监工重做这两个的比对。`03`、`99` 没变，原来的比对还算数。
3. 导入演练（S6-4）用的是改之前的文件。监工的判断：照 S6-4 的原文，导入的应当是最后的导出，所以请用户把改过的两个文件再导入一次，顺便就是看改完样子的机会。做完以后 README `## Import` 开头补一句，另发一份短的说明。第 28.5 节"满足"的结论，对 `01`、`02` 这两个文件要等这一次导入之后才算数。
4. 录屏成片是改之前的样子（约第 113 秒 `02` 的画布上蓝色便签的字被挡，监工第 28.4 节看过这一帧）。分镜的"实际录制"一节加一条照实写。要不要重录由用户定。
5. 界面打开工作流可能触发保存（Q20）。用户重新下载以后，监工只读核三个工作流的更新时间；变了就让执行者再读回、重新导出。
6. 用户的浏览器里如果还开着 `01`、`02` 的旧页面，旧页面可能把旧布局存回去。用户步骤里先让他关掉旧页面。

### 31.4 派工

说明是 `evidence/S6/brief_part2d.md`，和这一节、D-028、HANDOFF 一起提交，提交以后派给同一个执行者（编号在 `.local/supervisor_state.md`）。对 n8n 的写操作只放开 2 次 `update_workflow`；不执行、不调模型、不写表。

### 31.5 没核的

- 改完以后的样子：要等用户截图。余量是从截图折算的，换一台机器、换一种字体，折行可能不一样。
- `update_workflow` 的 `setNodePosition` 和写 `/height` 会不会连带改别的字段：第 0 步的 W1（写便签的 `/content`）读回只差那一句；这一次由执行者读回逐条比，多一处就停下来问。

## 32. 挪布局交付后的抽查（2026-12-14 22:29 到 22:31）

执行者 22:20 UTC 接到 `evidence/S6/brief_part2d.md`，交付的提交是 `52d8252`。它对 n8n 写了 2 次（W10、W11，都是 `update_workflow`），没有执行、没有调模型、没有读表写表。

### 32.1 本机抽查

- 改了 16 个文件：`workflows/01_triage_and_draft.json`、`workflows/02_test_scorer.json`、`README.md`、`docs/demo_script.md` 和 `evidence/S6/` 下它自己的 12 个（新增 `layout.md`、`part2d.md`）。`workflows/03_draft_review.json`、`workflows/99_spike.json`、`scripts/`、`data/`、`prompts/`、`docs/contract.md`、`docs/review_checklist.md`、`retest/`、`retest2/`、`rescore/`、监工的文件对 `c36926a` 的差异是空的。
- 两份新导出和监工预跑的两份（第 31.2 节，`.local/tmp_drill/sim/workflows/`）用 `cmp` 比，**逐字节相同**。`git diff c36926a..52d8252 -- workflows/` 里变了的行正好 22 对：`01` 的 5 个 y（80 → -16）和 5 个 `height`（4 个 600 → 696，1 个 900 → 996）；`02` 的 10 个 y（300 → 480）和 2 个 `height`（440 → 620，360 → 540）。
- README：只换了 1 行，新的一行和说明第 4.1 节的代码块（`[DATE]` 换成 `December 14, 2026`）逐字相同；旧的那一条不在了。分镜：只多 1 行，和说明第 4.3 节的代码块逐字相同，位置在"留在成片里没有剪的"和"写这一节的时候"两条之间。
- `[DATE]`：两次写操作读回的更新时间都在 2026-12-14（UTC），和监工自己读回的一样（第 32.2 节）。
- 11 条检查，监工一条一条跑，都退出 0。`check_part2_sentences.py` 现在是 18 块，问题 0。监工第一遍用循环跑时，带参数的 4 条（两条 `check_judging.py`、两条 `check_redlines.py`）退出 2，是监工的循环没把参数拆开（zsh 不拆变量里的空格），不是检查的问题；单独重跑都退出 0。
- `n8n_writes.md` 第 9 节：12 次连接器调用，2 次写操作、10 次只读（读回 5 次、查执行 4 次、`get_user_preferences` 1 次）。写操作的内容和说明第 2 节的两张表一样，`versionName`、`versionDescription` 没填，两次都一次成功。连接器的返回里带一条 `TOP_LEVEL_ITEMS_OVER_CEILING` 的校验提示，标着改之前就有；它指什么监工没查。
- 执行者自己定的一处：分镜新加的那一条插在 `brief_part2c.md` 3.4 那 5 条的第 4、5 条之间，`check_part2_sentences.py` 原来按整段连续的行比，会失败；它让脚本先把新的一行插进期望的文字再比，另加了这一行的检查。监工看了脚本的改动，认可：起因是监工在说明里定的插入位置，脚本没有少查东西。
- 没抽查的：执行者说的 6 个坏样本各退出 1，监工没有重跑；`readme_claims.md` 第 15 节、`readme_check.md`、`acceptance.md` 跟着改的地方没有逐行读；`.local/raw/s6/` 里的原始读回监工没有看。

### 32.2 监工只读核对 n8n（22:30 UTC 前后）

| 核什么 | 结果 |
|---|---|
| `01 Triage & Draft` | 更新时间 2026-12-14T22:20:51.346Z（就是 W10），没有发布，没有归档，26 个节点，设置里有 `binaryMode` |
| `02 Test Scorer` | 更新时间 2026-12-14T22:21:05.227Z（就是 W11），没有发布，没有归档，17 个节点，设置里没有 `binaryMode` |
| `03 Draft Review` | 更新时间 2026-12-12T01:46:20.004Z，没变；没有发布 |
| `01`、`02` 在 2026-12-13T13:33:00Z 之后开始的执行 | 各 0 次 |
| `03` 在 2026-12-14T08:46:00Z 之后开始的执行 | 0 次 |
| `demo_drafts` | 20 行，最新改动 2026-12-14T08:45:43Z（E-001），没变 |
| `demo_run_log` | 22 行，最新一行是 E-001 的 `review`（08:45:44Z），没变 |
| `demo_inbox` | 20 行，最新改动 2026-12-13T13:22:43Z，没变 |
| `demo_test_results` | 40 行，最新 2026-12-13T13:32:33Z，没变 |

`99 Spike`、`demo_faq`、演练留下的副本这一次没有读。

### 32.3 结论和接下来

对得上。改完以后画布上的样子，执行者和监工都没看到。

接下来请用户做第三次界面操作（`evidence/S6/user_steps.md` 的"第三次"）：关旧页面；`01`、`02` 各打开、截图、下载；把改过的两个文件再导入一次、截图。用户回话以后监工看图、重做这两个的 S6-5 比对、只读核更新时间，再发一份短的说明补 README `## Import`。最后的复核在那之后。

## 33. 用户的第三次界面操作：对账重做、只读核对；这一次的截图没有收到（2026-12-15 04:54 到 05:01）

### 33.1 用户说的

用户 2026-12-15 04:53 UTC 前后回话，原话三句：

1. "下载并运行指令了到你指令中的文件夹了，没有另外下载一份"
2. "导入成功，依旧是Claude model显示红点，双击打开该节点再关闭就没了"
3. "没有被挡住的"

### 33.2 这一次的截图没有收到

这条消息带了 8 张图。监工按校验值（`md5`）比过：这 8 张和第二次（导入演练，第 28 节）那 8 张是同一批文件，逐字节相同（会话图片目录里的 17 到 24 号对 9 到 16 号，一一对应）。画面是改布局之前的四个副本、`demo_drill_faq` 表、两个节点的面板和设置页，不是这一次的。

所以到写这一节为止：

- **改完以后画布的样子，监工没有看到。**
- "两个文件导入成功""红色标记打开再关上就没有了""字没有被挡住"这三件，出处只有用户的这三句话。
- 这一次导入的两个副本，节点数没有人数过。
- 副本是在哪个文件夹里建的，监工没有读回；步骤里写的是 `S6 import drill` 文件夹。

监工在对话里请用户补发这一次的截图。不补也往下走，口径照这一节写；补了的话监工看过以后在这份记录里另加一节。

### 33.3 下载的两个文件：S6-5 对 `01`、`02` 重做

文件在 `.local/ui_downloads/after_layout/`（不进仓库），修改时间是 2026-12-15 04:46:25 UTC 和 04:47:12 UTC。命令：`python3 -I .local/tmp_drill/cmp_downloads.py "<下载的文件>" workflows/<导出> --list`，两次都退出 0。方向是"仓库里的导出 → 下载的文件"。

**口径（2026-12-15 审查第 8 轮以后补）**：这一次下载的文件没有先过脱敏脚本，是监工的比对脚本自己跳过了几样：节点的 `id`、`webhookId`，设置里的 `availableInMCP`、`errorWorkflow`、`callerIds`（后两个这两份下载里本来就没有），顶层只在下载里的 `id`、`versionId`、`meta`、`tags`、`nodeGroups`。下表是跳过这些以后的结果，当时没有写出来。两份下载的设置里都有 `availableInMCP`（true），导出里没有，是脱敏脚本照 D-008 去掉的，下表单列一行。脱敏前后一项都不排除的数在第 37.3 节。

| 比什么 | `01 Triage & Draft` | `02 Test Scorer` |
|---|---|---|
| 下载里的版本号和连接器现在读到的版本号 | 相同 | 相同 |
| 节点数（下载 / 导出） | 26 / 26，名字一样 | 17 / 17，名字一样 |
| 连线不同 | 0 处 | 0 处 |
| 参数的值不同 | 0 处 | 0 处 |
| 下载里多出来的参数 | 0 处 | 0 处 |
| 下载里没有、导出里有的参数 | 0 处 | 21 处 |
| 坐标不同的节点 | 0 个 | 15 个，最多差 8；下载里全部坐标都是 16 的倍数 |
| 设置不同（不算 `availableInMCP`） | 0 处 | 下载里多一个 `binaryMode` |
| 设置里的 `availableInMCP`（照 D-008 从导出里去掉的，单列） | 下载里有（true），导出里没有 | 下载里有（true），导出里没有 |
| 节点上别的字段不同（不算节点的 `id`、`webhookId`） | 0 处 | 0 处 |
| 取法上的差别 | 导出带 `description`，下载没有；下载里 `Claude Model` 带凭证栏，导出里没有（2026-12-15 审查第 9 轮以后更正：这里原来写"导出脱敏时去掉了"，不对。连接器读回的内容里本来就没有这一栏；下载的文件过脱敏脚本以后这一栏还在，只留凭证名。见第 37.2、37.3 节） | 导出带 `description`，下载没有 |
| 下载里的 `active`、`pinData`、标签 | false、空、0 个 | false、空、0 个 |

`02` 那 21 处是：`resource` = `row` 8 处，`matchType` = `anyCondition` 4 处，`mode` = `runOnceForAllItems` 3 处，`condition` = `eq` 3 处，`operation` = `insert`、`mode` = `manual`、`includeOtherFields` = false 各 1 处。和第 26.2 节那一次是同一类：编辑器载入工作流时省略取默认值的参数、把坐标对齐网格、加上 `binaryMode`。n8n 里存的 `02` 没有被界面保存过（第 33.4 节：更新时间还是 W11 那一次），仓库里的导出是照存的版本导的，所以这些差别还在。

另外拿这一次下载的和上一次下载的（改布局之前的，在 `.local/ui_downloads/` 下）比，节点的名字和顺序都没变：

- `01` 差 11 处：5 张便签的 y（80 → -16）、5 个 `height`（4 个 600 → 696，1 个 900 → 996）、版本号。
- `02` 差 13 处：最下面一排 10 个节点的 y（304 → 480）、2 个 `height`（440 → 620，360 → 540）、版本号。304 是编辑器把存的 300 对齐网格以后的数。

这和 D-028 定的改动（`layout.md` 的 22 处）是同一批，没有多出别的。

**S6-5 对 `01`、`02` 重做的结论**：节点和连线一致。照上面的口径（脱敏脚本去掉或改写的字段不算，其中 `availableInMCP` 单列），`01`：没有一处参数或坐标不同，另外只有两处取法上的差别（`description`、凭证栏）。`02`：差别是编辑器载入带来的那三类，没有一处参数的值不同。口径和第 26.2 节一样。`03`、`99` 没有重新下载：它们从第 26.2 节那一次以后没有改过（`03` 的更新时间见第 33.4 节；`99` 这一次没有读）。

### 33.4 监工只读核对 n8n（2026-12-15 04:54 到 05:00 UTC 之间）

| 核什么 | 结果 |
|---|---|
| `01 Triage & Draft` | 更新时间 2026-12-14T22:20:51.346Z，没变（还是 W10）；没有发布，没有归档，26 个节点 |
| `02 Test Scorer` | 更新时间 2026-12-14T22:21:05.227Z，没变（还是 W11）；没有发布，没有归档，17 个节点 |
| `03 Draft Review` | 更新时间 2026-12-12T01:46:20.004Z，没变；没有发布 |
| `01`、`02` 在 2026-12-13T13:33:00Z 之后开始的执行 | 各 0 次 |
| `03` 在 2026-12-14T08:46:00Z 之后开始的执行 | 0 次 |
| `demo_drafts` | 20 行，最新改动 2026-12-14T08:45:43Z（E-001），没变 |
| `demo_run_log` | 22 行，最新一行是 E-001 的 `review`（08:45:44Z），没变 |
| `demo_inbox` | 20 行，最新改动 2026-12-13T13:22:43Z，没变 |
| `demo_test_results` | 40 行，最新 2026-12-13T13:32:33Z，没变 |

用户这一次打开 `01`、`02` 没有触发界面保存（`01` 在 2026-12-14 被界面保存过一次，第 24 节）。仓库里的导出仍然是 n8n 里存的版本，不用重新导出。

没读的：`99 Spike`、`demo_faq`、`demo_expected`、`demo_orders`、演练的副本（`DRILL`、`DRILL2` 开头的工作流和 `demo_drill_faq`，不在白名单里）。副本有没有被执行过，监工读不到。能说的只有：四张演示表没有变。副本 `01` 要是跑到写表那一步，会往 `demo_drafts`、`demo_run_log` 加行；副本 `02` 用导出的默认设置跑，会在 `Check Run Id` 报错停下、不改表，这种情况从表上看不出来。用户这一次没有说"没点 Execute"，监工也没有追问。

### 33.5 和步骤不一样的地方

- 步骤写了"不点开任何节点"。用户在副本里打开过 `Claude Model`（第 33.1 节第 2 句）。原件的更新时间没变，对原件没有影响；副本有没有因此被界面保存，监工读不到。
- 截图没有发来（第 33.2 节）。

### 33.6 S6-4 对改过的两个文件：记成什么

- 第二次（第 28 节）导入的 `01`、`02` 是改布局之前的文件。那一次监工对着截图核过节点数和有没有缺节点。
- 仓库里现在的 `01`、`02` 和那一次导入的文件相比，只差 22 个值，全是节点的 y 坐标和便签的高度（第 32.1 节、`layout.md`）；节点的类型、版本、参数、连线没有变。
- 用户把改过的两个文件又各导入了一次，说导入成功，只提到 `Claude Model` 的红色标记，和第二次看到的一样。这一次监工没有看到图。

监工记为：S6-4 对改过的两个文件满足。依据是用户的话，加上"和核过的那两份只差位置和高度"；截图没有核过，照实写。最后的复核照完整审查标准再看。

### 33.7 "字没有被挡住"

依据两条，都不是监工看到的画面：

- 用户说"没有被挡住的"。他看的是哪几块画布、放大到多少，没有说。
- 监工事先量的余量（第 31.2 节的表）：改完以后，字的下沿到节点上沿，最紧的是 `02` 的 `Note Scoring`（约 60）和 `01` 的 `Note Output`、`Note Log`（约 68），量的误差约 10。

### 33.8 接下来

发 `evidence/S6/brief_part2e.md` 给执行者：README `## Import` 加一段（句子监工定，只写用户说了的和监工核过的），`acceptance.md` 的 S6-4、S6-5 跟着改；不碰 n8n，不调模型，不动 `workflows/`。交付、抽查以后派最后的复核。

## 34. 收尾说明交付后的抽查；用户补发了这一次的截图（2026-12-15 05:05 到 05:10）

### 34.1 抽查 `a40cc7e`（`brief_part2e.md` 的交付）

- 改了 9 个文件：`README.md` 和 `evidence/S6/` 下执行者自己的 8 个（新增 `part2e.md`）。`workflows/`、`docs/`、`scripts/`、`data/`、`prompts/`、`reviews/`、监工的文件对 `7fca864` 的差异是空的。
- README：整个文件等于 `7fca864` 的 README 在指定位置插入一行加一个空行。新的一行和说明第 2 节的代码块逐字相同，只出现 1 次，前面是以 "That is all that was tried in this trial." 开头的那一段，后面是 "**Part A: import**"。
- 11 条检查监工一条一条跑，都退出 0。`check_part2_sentences.py` 现在是 19 块，问题 0。
- `acceptance.md` 的 S6-4、S6-5：结论指向第 33.6、33.3 节，没有另下结论；没有写"副本没有执行过"；截图写的是"监工没有收到"（照说明写的，当时是对的，现在过时了，见第 34.5 节）。`n8n_writes.md` 第 10 节：这一次连接器一次没调。
- 没抽查的：执行者说的 5 个坏样本各退出 1，监工没有重跑；`readme_check.md`、`redlines.md`、`part2e.md` 没有逐行读。

对得上。

### 34.2 用户补发的截图

用户 2026-12-15 05:05 UTC 回话，原话："上一批截图发错了，没有点过 Execute 或 Publish"。带 5 张图，校验值和以前收到的都不一样，是新的。图不进仓库。

5 张都没有截到页面顶上的工作流名字。监工放大看过，每张看到的：

| 图 | 画面 | 节点（按名字数） | 便签的字 |
|---|---|---|---|
| 1 | `01` 整幅画布，`Claude Model` 上没有红色标记 | 21 个功能节点、5 张便签，共 26，名字和导出一样，没有显示成缺失的 | 5 张便签的字都完整，最后一句都在节点上方 |
| 2 | `01` 的绿色、红色两张便签放大 | 只有 `Write Draft`、`Write Log` 在画面里 | 两张的字都完整：绿色到 "…Input, Core and Log stay as they are."，红色到 "…To log somewhere else, replace Write Log."，和导出里便签的结尾一样；字的下沿和节点上沿之间有空 |
| 3 | `02` 整幅画布 | 14 个功能节点、3 张便签，共 17，名字和导出一样，没有显示成缺失的 | 3 张便签的字都完整：灰色到 "…changes no table."，蓝色五条到 "…It writes nothing."，红色到 "…keep first."；最下面一排节点在字的下面 |
| 4 | `01` 整幅画布，`Claude Model` 上有红色标记 | 21 个功能节点、5 张便签，共 26，名字和导出一样，没有显示成缺失的 | 5 张便签的字都完整，最后一句都在节点上方 |
| 5 | `02` 整幅画布，鼠标停在 `Reset Inbox` 上（节点上方出现一排小按钮） | 14 个功能节点、3 张便签，共 17，名字和导出一样，没有显示成缺失的 | 3 张便签的字都完整，同图 3 |

从图上能认定的和不能认定的：

- **图 4 是副本**（监工的判断）：红色标记是导入的副本上才出现的（第 28.1 节第二次的副本；用户这一次的第 2 句），原件配着凭证，最终复测就是用它跑的。所以副本 `01` 的画面监工看到了：26 个，没有缺节点，字没有被挡，布局是改完以后的。
- 图 1 没有红色标记，可能是原件，也可能是副本的 `Claude Model` 打开再关上以后的样子，从图上分不出来。照步骤的顺序它是原件。
- 图 3 和图 5 哪一张是原件、哪一张是副本，从图上分不出来；也不能排除两张都是原件。两张的布局和节点一样。
- "红色标记打开再关上就没有了"仍然只有用户的话。
- 副本建在哪个文件夹，图上没有。

**"字没有被挡住"现在监工看到了**：5 张图都是改完以后的布局，`01`、`02` 各自的每一张便签，字都完整。原件和副本的布局来自同一份数据（第 33.3 节：原件下载的文件和仓库里的导出比，`01` 的坐标一样，`02` 最多差 8；副本是从仓库里的导出导入的），所以这个结论不取决于哪张图是原件。第 31.2 节量的余量和画面对得上：`01` 绿色、红色两张的字离节点最近，中间还有空。

### 34.3 "没有点过 Execute 或 Publish"

用户说的。监工收到这句话以后又只读核了一次（2026-12-15 05:06 到 05:08 UTC 之间）：`01`、`02` 的更新时间没变，没有发布，2026-12-13T13:33:00Z 之后各 0 次执行；`demo_inbox`（20 行，最新改动 2026-12-13T13:22:43Z）、`demo_drafts`（20 行，2026-12-14T08:45:43Z）、`demo_run_log`（22 行，08:45:44Z）、`demo_test_results`（40 行，2026-12-13T13:32:33Z）都没变。`03` 这一次没有重读。

副本本身监工仍然读不到。图 5 里鼠标停在 `Reset Inbox` 上，节点上方那排小按钮的第一个是播放形状的。用户说没有点过 Execute；`demo_inbox` 的 20 行没有变，这只能说明没有发生过重置（按导出的默认设置，重置那一支走不到，就算点过也从表上看不出来）。

### 34.4 S6-4 对改过的两个文件：更新第 33.6 节

监工记为满足。依据现在是：

- 用户说两个文件导入成功，没有点过 Execute 或 Publish。
- 副本 `01` 监工看到了截图（图 4）：26 个，没有缺节点。
- `02` 的两张截图都是 17 个、没有缺节点；其中哪一张是副本分不出来。
- 这两个文件和第二次核过的那两份只差 22 个位置和高度的值（第 32.1 节）。

没核到的：副本 `02` 的画面能不能算看到了（取决于图 3、图 5 里有没有副本）；红色标记打开再关上就没有了；副本建在哪里。最后的复核照完整审查标准再看。

### 34.5 要执行者改的（补充 1）

执行者照 `brief_part2e.md` 写的"这一次的截图监工没有收到""节点数没有人数过""副本有没有被执行过用户没有说"，在 `acceptance.md`、`readme_claims.md` 第 16 节里，现在都过时了。README 那一段不受影响（它只写了用户说的），趁这一次补一句 "The copies were not run."（用户说的；四张演示表没变）。

补充说明是 `evidence/S6/brief_part2e_addendum1.md`。节点数不写进 README：副本 `02` 的图认不出来，README 现在的 "Both copies opened." 够用。

## 35. 补充 1 交付后的抽查；用户回了两张 `02` 的图是一张原件、一张副本（2026-12-15 05:14 到 05:16）

### 35.1 抽查 `69498e3`（`brief_part2e_addendum1.md` 的交付）

- 改了 9 个文件：`README.md` 和 `evidence/S6/` 下执行者自己的 8 个。`workflows/`、`docs/`、`scripts/`、`data/`、`prompts/`、`reviews/`、监工的文件对 `40b9231` 的差异是空的。
- README：整个文件等于 `40b9231` 的 README 把 "The author saw no note text covered by nodes in these 2 workflows." 换成补充第 2 节的新句子（末尾多 " The copies were not run."）；旧句子原来只出现 1 次，新句子现在只出现 1 次。
- 11 条检查监工一条一条跑，都退出 0。`check_part2_sentences.py` 19 块，问题 0，README 那一行现在 531 个字符。
- `acceptance.md`（开头那一条、总表 S6-4 一行、S6-4 一节）和 `readme_claims.md` 第 16 节：三句过时的话换掉了，写的是第 34 节的事实；没有说过头（带红色标记的那张 `01` 写的是"监工判断是副本"；两张 `02` 写的是分不出来；"打开再关上就没有了"、副本的文件夹、没有点过 Execute 或 Publish 写的是只有用户的话）。结论指向第 33.6、34.4 节，没有另下结论。"The copies were not run." 在出处表里写的是"用户说的，不是读回的"。
- 没抽查的：执行者说的 4 个坏样本各退出 1，监工没有重跑；`readme_check.md`、`redlines.md`、`part2e.md` 第 4 节没有逐行读。

对得上。

### 35.2 用户回了：一张原件、一张副本

监工 2026-12-15 05:12 到 05:13 UTC 之间在对话里问：5 张图里两张 `02 Test Scorer` 的画布，是不是一张原件、一张 `DRILL2` 副本。用户 2026-12-15 05:13 UTC 前后回，原话："是，一张原件一张副本"。

所以第 34.2 节里"也不能排除两张都是原件"作废。现在的说法：

- **副本 `02` 的画面监工看到了**：图 3、图 5 里有一张是它（用户说的）；两张都是 17 个（14 个功能节点、3 张便签），名字和导出一样，没有显示成缺失的节点，3 张便签的字都完整。
- 哪一张是副本，从图上仍然分不出来，用户也没有说是哪一张；两张看到的一样，不影响结论。
- "其中一张是副本"是用户说的，不是读回的。

### 35.3 S6-4 对改过的两个文件：最后的说法（接第 33.6、34.4 节）

监工记为满足。两个副本打开以后的画面监工都在截图上看到了：副本 `01` 26 个，副本 `02` 17 个，名字和导出一样，没有缺节点；便签的字没有被节点挡住。

仍然只有用户的话的：图 4 以外哪张图是哪个工作流（图上都没有名字；图 4 是监工凭红色标记判断的）；"红色标记打开再关上就没有了"；没有点过 Execute 或 Publish。副本本身监工读不到。最后的复核照完整审查标准再看。

（2026-12-15 审查第 8 轮以后更正：上面这一句原来把"副本建在哪个文件夹"也列在"只有用户的话"里，是监工写错了。那时用户没有说过副本建在哪个文件夹，截图上也没有；见第 37.5 节。）

### 35.4 要执行者改的（补充 2）

`acceptance.md` 的 S6-4 一节和 `readme_claims.md` 第 16 节里还有"也不能排除两张都是原件""副本 `02` 的画面能不能算看到了分不出来"，是照补充 1 写的，现在过时了。补充说明是 `evidence/S6/brief_part2e_addendum2.md`，只改这几句，README 不动。

## 36. 补充 2 交付后的抽查；派最后的复核之前的总核对（2026-12-15 05:19 到 05:21）

### 36.1 抽查 `2ffe4d5`（`brief_part2e_addendum2.md` 的交付）

- 改了 6 个文件，都是 `evidence/S6/` 下执行者自己的：`acceptance.md`、`readme_claims.md`、`part2e.md`、`n8n_writes.md`、`readme_check.md`、`redlines.md`。`README.md`、`workflows/`、`docs/`、`scripts/`、`data/`、`prompts/`、`reviews/`、`check_part2_sentences.py`、`readme_numbers.md`、监工的文件对 `f940749` 的差异是空的。
- "也不能排除两张都是原件""能不能算看到了分不出来"：`readme_claims.md` 里没有了；`acceptance.md` 里只剩开头那一条里的一处，是在讲"这几句换掉了"，不是在下判断。
- 新写的话没有说过头：副本 `02` 的画面监工看到了，依据写的是用户说两张是"一张原件一张副本"；"其中一张是副本"写的是用户说的、不是读回的；是哪一张写的是分不出来、用户也没有说。S6-4 的结论指向第 33.6、34.4、35.3 节，没有另下结论。
- 11 条检查监工一条一条跑，都退出 0。`check_part2_sentences.py` 19 块，问题 0。
- 没抽查的：`part2e.md` 第 5 节、`readme_check.md`、`redlines.md` 没有逐行读。

对得上。

### 36.2 总核对：导出能不能从读回的原始内容重新生成

用 `.local/raw/s6/` 里连接器读回的原始内容重跑 `scripts/sanitize_export.py`（带 `--ids`），写到系统临时目录，再和 `workflows/` 里的文件 `cmp`：

| 工作流 | 用的原始读回 | 脱敏脚本退出码 | 和仓库里的导出 `cmp` | 原始读回里的更新时间 | 监工今天只读读到的更新时间 |
|---|---|---|---|---|---|
| `01 Triage & Draft` | 改布局之后的那一次 | 0 | 逐字节相同 | 2026-12-14T22:20:51.346Z | 一样（05:06 到 05:08 UTC 之间读的） |
| `02 Test Scorer` | 改布局之后的那一次 | 0 | 逐字节相同 | 2026-12-14T22:21:05.227Z | 一样（同上） |
| `03 Draft Review` | 改布局之前读的那一次 | 0 | 逐字节相同 | 2026-12-12T01:46:20.004Z | 一样（05:20 到 05:21 UTC 之间读的） |
| `99 Spike` | 第二段下半读的那一次 | 0 | 逐字节相同 | 2026-12-12T01:11:50.830Z | 一样（05:20 到 05:21 UTC 之间读的） |

四个工作流今天读到的都是没有发布、没有归档，节点数 26、17、18、5。所以到派复核为止：仓库里的四份导出就是 n8n 里现在存的版本过脱敏脚本以后的样子（按更新时间没变推的；监工这一次没有把四个工作流的全文再读回来逐字节比，执行者改布局时读回比过 `01`、`02`、`03`）。

### 36.3 S6-4、S6-5 到这里的结论（给最后的复核看的）

- **S6-4**：监工记为满足。范围和没做的在第 28.5 节；改过的两个文件在第 33.6、34.4、35.3 节。README 的 `## Import` 写的是做了的和没做的。
- **S6-5**：监工记为满足，带照实列出的差别。四个文件第一次的比对在第 26.2 节；`01`、`02` 改布局之后重做的在第 33.3 节。节点和连线一致；参数的值没有一处不同；差别是取法上的（`description`、凭证栏）和编辑器载入带来的（坐标对齐网格、省略取默认值的参数、`binaryMode`、`03` 的空 `options`）。（2026-12-15 审查第 8 轮以后补：这是不算脱敏脚本去掉或改写的字段以后的说法，那些字段是顶层的 `id`、`versionId`、`meta`、`tags`、`nodeGroups`，设置里的 `availableInMCP`（D-008），节点的 `id`、`webhookId`；一项都不排除的数在第 37.3 节。）
- **S6-7**：红线自检对整个仓库和 `main..HEAD` 两种都退出 0（第 36.1 节那 11 条里的最后 2 条）；合并还没做，等复核。

接下来派最后的复核（审查第 8 轮）。

## 37. 审查第 8 轮：不通过（P0 1、P1 1），两条都归监工（2026-12-15 05:28 UTC 起）

### 37.1 报告说了什么，监工核实的结果

`reviews/S6_r8.md`（提交 `8ec47af`），范围 `fc77acc..969be2c`。报告自述 Codex `gpt-6.2-sol` / `xhigh`，和 Orca 派工回执一致。结论：不通过；P0 1、P1 1、P2 0、P3 0。

| # | 级别 | 说的是什么 | 监工核实 | 错在谁 |
|---|---|---|---|---|
| 1 | P0（红线第 7 条：证据和导出的 JSON 对不上） | README "More limits" 最后一条的最后一句说连接器读回的 `03 Draft Review` 和仓库文件 "byte for byte" 相同，没说是脱敏以后；监工的对账记录（第 33.3、36.3 节）把 `01` 的设置差别写成 0 处、"只有两处取法上的差别"，没说比之前排除了设置里的 `availableInMCP` | 属实，见第 37.2、37.3 节 | 监工。那一句是监工在 `brief_part2d.md` 里定的（前身是 `brief_part2b_addendum1.md` 的 (B)），执行者照抄。第 33.3 节用的是监工自己的比对脚本，它在比设置之前去掉了 `availableInMCP`、`errorWorkflow`、`callerIds` 三个键，表里没有交代 |
| 2 | P1（S6-4） | 改布局之后重新导入的两个副本在不在同一个实例的临时文件夹里，没有用户的话，也没有截图；`acceptance.md` 却写"仍然只有用户的话" | 属实，见第 37.5 节 | 监工。这句话出自监工的 `brief_part2e_addendum1.md` 第 1 节，执行者照着写的；监工自己的第 35.3 节也这么写了 |

审查者核过、没有问题的（照报告）：四份连接器读回过脱敏脚本以后和仓库里的导出逐字节相同；六份下载和导出比，节点、连线、两边都有的参数的值没有一处不同；红线自检两种模式退出 0；第一次导入演练有据；表单、分镜、版本改动的事实对得上；检查脚本都退出 0。所以这两条都是说法和证据的问题，不是导出文件、数据或者 n8n 里的东西有问题。

### 37.2 第 1 条核实之一：连接器读回的原始内容和仓库里的导出

用的读回和第 36.2 节是同一批文件（`.local/raw/s6/`，不进仓库）。命令：`python3 -I .local/tmp_drill/verify_r8.py`、`python3 -I .local/tmp_drill/verify_r8b.py`（监工的脚本，不进仓库；只读，脱敏输出写系统临时目录），都退出 0。

| 工作流 | 用的读回 | 脱敏之前：读回的文件和导出 `cmp` | 脱敏之前：读回里的工作流对象和导出（按 JSON 对象比） | 过 `scripts/sanitize_export.py`（带 `--ids`）之后和导出 `cmp` |
|---|---|---|---|---|
| `01 Triage & Draft` | 改布局之后的那一次 | 不同 | 不相等 | 脚本退出 0；逐字节相同 |
| `02 Test Scorer` | 改布局之后的那一次 | 不同 | 不相等 | 脚本退出 0；逐字节相同 |
| `03 Draft Review` | 改布局之前读的那一次（2026-12-14 22:20:17 到 22:20:19 UTC，`layout.md` 第 2 节） | 不同 | 不相等 | 脚本退出 0；逐字节相同 |
| `99 Spike` | 第二段下半读的那一次 | 不同 | 不相等 | 脚本退出 0；逐字节相同 |

脱敏之前差在哪里（节点按名字配对，整个对象逐处比，一项都不排除；数字是差别的处数）：

| 差别 | `01` | `02` | `03` | `99` |
|---|---|---|---|---|
| 只在读回里的顶层字段，16 个：`id`、`versionId`、`activeVersionId`、`activeVersion`、`parentFolderId`、`publicationStatus`、`isArchived`、`scopes`、`canExecute`、`createdAt`、`updatedAt`、`meta`、`tags`、`nodeGroups`、`nodeCount`、`triggerCount` | 16 | 16 | 16 | 16 |
| 只在导出里的顶层字段 `pinData`（脱敏脚本写的空对象） | 1 | 1 | 1 | 1 |
| `settings.availableInMCP`（读回里是 true；导出里没有，脱敏脚本照 D-008 去掉的） | 1 | 1 | 1 | 1 |
| 节点 `id` 的值不同（导出里换成由节点名算出的固定值） | 26 | 17 | 18 | 5 |
| 节点上的 `webhookId`（只在读回里） | 0 | 0 | 2 | 0 |
| 别的（节点的名字、类型、版本、坐标、参数，连线，`name`、`description`、`active`，其余设置） | 0 | 0 | 0 | 0 |

结论：**"连接器读回的和仓库文件逐字节相同"不带"脱敏后"是错的**。对的说法是：读回的内容过 `scripts/sanitize_export.py` 以后和仓库文件逐字节相同；脱敏之前差的就是上表这几类，都是这个脚本按规则去掉或改写的（脚本开头的说明、`KEEP_TOP`、`DROP_SETTINGS`、`DROP_ANYWHERE`、算节点 `id` 的那一处；`availableInMCP` 见 DECISIONS D-008）。仓库里的导出不用改。

### 37.3 第 1 条核实之二：六份界面下载和各自对应的导出

对应关系：改布局之前下载的四份，对提交 `3647bec` 的导出（那时 `01` 已经重新导出过；`03`、`99` 的导出从那时到现在是同一份，脚本比过）；改布局之后下载的两份，对现在的导出。命令：`python3 -I .local/tmp_drill/cmp_full.py`（监工的脚本，不进仓库），退出 0。节点按名字配对，整个对象逐处比。六份的节点名字和顺序都和导出一样。

**表一：脱敏之前，一项都不排除**（数字是差别的处数；方向是导出 → 下载）

| 差别 | 前 `01` | 前 `02` | 前 `03` | 前 `99` | 后 `01` | 后 `02` |
|---|---|---|---|---|---|---|
| 节点数（导出 / 下载） | 26 / 26 | 17 / 17 | 18 / 18 | 5 / 5 | 26 / 26 | 17 / 17 |
| 连线 | 0 | 0 | 0 | 0 | 0 | 0 |
| 两边都有而值不同的参数 | 0 | 0 | 0 | 0 | 0 | 0 |
| 节点的名字、类型、版本 | 0 | 0 | 0 | 0 | 0 | 0 |
| 只在下载里的顶层字段 `id`、`versionId`、`meta`、`tags`（空）、`nodeGroups`（空） | 5 | 5 | 5 | 5 | 5 | 5 |
| **`settings.availableInMCP`（下载里是 true；导出里没有，照 D-008 去掉的）** | 1 | 1 | 1 | 1 | 1 | 1 |
| 节点 `id` 的值不同 | 26 | 17 | 18 | 5 | 26 | 17 |
| 节点上的 `webhookId`（只在下载里） | 0 | 0 | 2 | 0 | 0 | 0 |
| 只在导出里的顶层字段 `description` | 1 | 1 | 1 | 1 | 1 | 1 |
| `Claude Model` 的凭证栏（只在下载里） | 1 | 0 | 0 | 1 | 1 | 0 |
| `settings.binaryMode`（只在下载里，`separate`） | 0 | 1 | 1 | 0 | 0 | 1 |
| 导出里有、下载里没有的参数 | 0 | 21 | 29 | 0 | 0 | 21 |
| 下载里多出来的参数 | 0 | 0 | 1（`Show Result` 的空 `options`） | 0 | 0 | 0 |
| 坐标不同的数（节点数） | 0 | 28（17 个） | 29（17 个） | 0 | 0 | 18（15 个） |
| 合计 | 34 | 74 | 87 | 13 | 34 | 64 |

**表二：下载的文件先过 `scripts/sanitize_export.py`，再和导出比；脱敏之后一项都不排除**

| | 前 `01` | 前 `02` | 前 `03` | 前 `99` | 后 `01` | 后 `02` |
|---|---|---|---|---|---|---|
| 脱敏脚本退出码 | 0 | 0 | 0 | 2，见表下 | 0 | 0 |
| 只在导出里的 `description` | 1 | 1 | 1 | 1 | 1 | 1 |
| `Claude Model` 的凭证栏（只在下载里） | 1 | 0 | 0 | 见表下 | 1 | 0 |
| `settings.binaryMode`（只在下载里） | 0 | 1 | 1 | 0 | 0 | 1 |
| 导出里有、下载里没有的参数 | 0 | 21 | 29 | 0 | 0 | 21 |
| 下载里多出来的参数 | 0 | 0 | 1 | 0 | 0 | 0 |
| 坐标不同的数 | 0 | 28 | 29 | 0 | 0 | 18 |
| 连线、值不同的参数、节点的名字、类型、版本、别的设置 | 0 | 0 | 0 | 0 | 0 | 0 |
| 合计 | 2 | 51 | 61 | 1 | 2 | 41 |

- `99` 的下载文件脱敏脚本不收（退出 2：`Claude Model` 的凭证栏里凭证名是空的，第 24 节记过）。监工在系统临时目录的副本里去掉这一栏再脱敏（退出 0），用 `evidence/S4/diff_exports.py` 和导出比，输出 `differences: 1`，就是 `description`。
- 表一减表二，就是脱敏脚本去掉或改写的：前 `01` 32 处（5 + 1 + 26）、前 `02` 23 处（5 + 1 + 17）、前 `03` 26 处（5 + 1 + 18 + 2）、前 `99` 12 处（5 + 1 + 5，加监工去掉的凭证栏 1 处）、后 `01` 32 处、后 `02` 23 处。
- 六份脱敏以后都不和导出逐字节相同（都至少差 `description`）。

和以前几节的数对：第 26.2 节（改布局之前四份）、第 33.3 节（改布局之后两份）表里的节点数、连线、参数省略的处数、坐标不同的节点数、`binaryMode`、`description`、凭证栏，和表二一致。**以前漏掉的是表一里加粗的那一行和它上下几行**：那几节的表是"不算脱敏脚本去掉或改写的字段"以后的结果，却没有把这个口径写出来；第 33.3 节那一次连脱敏都没有过，是监工的比对脚本自己跳过了节点的 `id`、`webhookId` 和设置里的 `availableInMCP`，表里写成了"设置不同 0 处"。

### 37.4 口径（这份记录以后都照这个写，前面几节已经照这个补了）

- 说工作流的**读回和导出"逐字节相同"**，指的是：连接器读回的原始内容过 `scripts/sanitize_export.py` 以后，和 `workflows/` 里的文件 `cmp` 相同。读回的原始内容本身和仓库文件从来不相同（第 37.2 节）。
- 说**界面下载的文件和导出比**，指的是：节点按名字配对；脱敏脚本去掉或改写的字段不算差别，就是顶层的 `id`、`versionId`、`meta`、`tags`、`nodeGroups`，设置里的 `availableInMCP`（D-008），节点的 `id`、`webhookId`；其余一项都不排除。不带这个口径的完整数字在第 37.3 节表一。
- 这一次在前面补了口径或者改了说法的地方：第 24 节下载比对那张表下面加了一条；第 26.2 节表前加了口径、末段"逐字节相同"前加了"读回脱敏后"；第 33.3 节表前加了口径、"设置不同"一行改了、加了 `availableInMCP` 一行、结论那一句加了口径；第 35.3 节讲文件夹的那一句（见第 37.5 节）；第 36.2 节末句；第 36.3 节 S6-5 那一条。第 24 节那句更正里的"逐字节相同"也加了"读回脱敏后"。
- **S6-5 的结论不变**：计划里的原话是"忽略 ID 类字段，节点和连线一致"。六份下载的节点（个数、名字、类型、版本）和连线都和导出一致，没有一处两边都有的参数值不同。差别有三类，都照实列在第 37.3 节：脱敏脚本去掉或改写的字段（含按 D-008 去掉的 `availableInMCP`，它不是 ID 类字段，所以单列）；两种取法的差别（`description`、凭证栏）；编辑器载入带来的（坐标对齐网格、省略取默认值的参数、`binaryMode`、`03` 的空 `options`）。监工记为满足，带这些差别。

### 37.5 第 2 条：改布局之后的两个副本建在哪个文件夹

到审查第 8 轮为止的事实：

- 步骤（`user_steps.md` "第三次"第 5 步）写的是：进 `S6 import drill` 文件夹，在里面新建空白工作流再导入，改名成 `DRILL2 01 Triage & Draft`、`DRILL2 02 Test Scorer`。
- 用户做完以后说的三句（第 33.1 节）里提到的文件夹，是本机放下载文件的那个；没有说副本建在 n8n 的哪个文件夹。之后的两句（第 34.2、35.2 节）也没有讲这一点。
- 5 张截图都是画布，没有截到工作流的名字，也没有截到文件夹（第 34.2 节）。
- 监工和执行者都没有读过副本和那个文件夹（不在白名单里）。
- 所以"副本建在哪个文件夹……仍然只有用户的话"是监工写错了：那时没有用户的这句话。第 35.3 节已改。

监工 2026-12-15 在对话里问了用户：这两个副本是不是在 `S6 import drill` 文件夹里。用户的回答和监工的结论记在下面。

**用户的回答**（2026-12-15 05:50 UTC 前后，原话）："两个都在S6 import drill"。

- 监工问的时候请用户先在 n8n 里点开这个文件夹看一眼再回答，不要凭记忆；用户有没有照做，监工不知道。这一次没有附截图。
- `S6 import drill` 就是第二次导入演练时用户在做这个作品的同一个项目里建的那个文件夹：那一次四个 `DRILL` 副本在这个文件夹里，监工在截图的面包屑上看到过（第 28.1 节第 1 条）。
- 没有人读回：副本和这个文件夹不在白名单里，监工和执行者都不读。

**监工的结论**：改布局之后重新导入的两个副本（`DRILL2 01 Triage & Draft`、`DRILL2 02 Test Scorer`）在同一个实例的临时文件夹 `S6 import drill` 里。依据是用户的这句话，没有截图，没有读回。加上第 34.2、35.2、35.3 节（两个副本打开以后的画面监工在截图上看到了：26 个、17 个，名字和导出一样，没有缺节点），S6-4 对改过的两个文件，监工记为满足。到这里仍然只有用户的话的：两个副本在这个文件夹里；"红色标记打开再关上就没有了"；没有点过 Execute 或 Publish；图 4 以外哪张图是哪个工作流。执行者的证据（`acceptance.md`、`readme_claims.md` 第 16 节）在这一点上指向这一节，不用再改。

### 37.6 要改的

- 监工自己改的：这一节；第 24、26.2、33.3、35.3、36.2、36.3 节里补口径、改说法（第 37.4 节列的）；HANDOFF。
- 要执行者改的：`evidence/S6/brief_rework5.md`。README 那一句换成带脱敏条件的说法（监工定的句子，照抄），并用两句话讲清楚 `workflows/` 里的文件是怎么从连接器读回的内容来的；执行者的证据里"读回和导出逐字节相同"的简写补上"脱敏后"的口径；"副本建在哪个文件夹……仍然只有用户的话"换成事实并指向第 37.5 节。连接器不调，`workflows/`、`docs/`、`scripts/` 不动。
- README 新句子的预跑：监工在 `git archive HEAD` 解出来的临时副本里换上新句子，`check_readme.py` 退出 1，只有两条，都是 `readme_numbers.md` 里那一行要跟着换（预期的）；`check_part2_sentences.py` 退出 1，是定稿位置那一项要跟着换（预期的）。

## 38. 第 5 次返工交付后的抽查（2026-12-15 05:47 到 05:48 UTC）

执行者 05:43:10 UTC 接到 `brief_rework5.md`，交付提交 `5de7b63`（`worker_done`，自报 claude-opus-5-5 / high，和 Orca 的回执一致）。

| 核什么 | 怎么核的 | 结果 |
|---|---|---|
| README 只换了那一句 | 脚本：`0b3792f` 的 README 把旧句子换成说明第 2 节的三句，和现在的 README 比 | 完全相同；196 行对 196 行，只有第 195 行不同；旧句子不在了 |
| 改动范围 | `git diff 0b3792f --stat` | 11 个文件：`README.md` 和 `evidence/S6/` 下执行者自己的 10 个（`acceptance.md`、`check_part2_sentences.py`、`layout.md`、`n8n_writes.md`、`part2e.md`、`readme_check.md`、`readme_claims.md`、`readme_numbers.md`、`redlines.md`、新建的 `rework5.md`） |
| 不该动的没动 | `git diff 0b3792f --stat` 限定在 `workflows`、`docs`、`scripts`、`data`、`prompts`、`plan.md`、`AGENTS.md`、`DECISIONS.md`、`SUPERVISOR.md`、`HANDOFF.md`、`reviews`、`supervisor_check.md`、`user_steps.md`、`brief*.md`、S0 到 S5 的证据 | 空 |
| 口径那一段 | 逐字看 `acceptance.md` 的改动 | `## S6-5` 一节开头，和说明 3.2 的一样；节号执行者说核过 |
| "脱敏后" | 逐处看三个文件的改动 | `acceptance.md` 9 处、`layout.md` 1 处、`readme_claims.md` 3 处，都是监工列的位置，都只多了"脱敏后"或"读回脱敏后"几个字 |
| 文件夹那 4 处 | 逐处看改动 | "副本建在哪个文件夹"从"只有用户的话"那几串里拿掉了；换成"截图没截到，用户当时也没有说过"，指向第 37.5 节；没有写用户答了什么；S6-4 结论的节号加了第 37.5 节，没有另下结论 |
| `readme_claims.md` 那一行换三行 | 看改动 | 三句各一行，出处和说明第 2 节的表一致；第 2 句另注明脚本还做哪些别的 |
| `check_part2_sentences.py` | 看改动；监工自己做了 1 个坏样本 | 多 10 行：从 `brief_rework5.md` 第 2 节取两个代码块，旧的在定稿那一块里必须正好 1 次，换成新的再比。监工在临时副本里把 README 换回旧句子，脚本退出 1（`problems: 2`）。执行者说的另 2 个坏样本监工没有重做 |
| 11 条检查 | 监工一条一条跑 | 都退出 0；`check_readme.py` `problems: 0`，`check_part2_sentences.py` `blocks: 19; problems: 0` |

没抽查的：`readme_check.md`、`redlines.md` 没有逐行读；`rework5.md` 读了，里面的自测表没有逐条对输出。

对得上。**第 1 条（P0）监工这边的事做完了**。**第 2 条（P1）还差用户的回答**（第 37.5 节）：回答之前不送第 9 轮。

## 39. 审查第 9 轮通过；收尾说明交付后的抽查；七条验收最后的结论（2026-12-15 05:55 UTC 起）

### 39.1 审查第 9 轮

`reviews/S6_r9.md`（提交 `646e56e`），范围 `969be2c..9e5e131`。报告自述 Codex `gpt-6.2-sol` / `xhigh`，和 Orca 派工回执一致。结论：通过；P0 0、P1 0、P2 0、P3 0。

- 第 8 轮第 1 条（P0）：关了。审查者用同一批读回和下载自己复跑了脱敏前后的比较，四份读回、六份下载的数和第 37.2、37.3 节一样（六份下载脱敏前 34、74、87、13、34、64 处，脱敏后 2、51、61、1、2、41 处）；README 新换的三句逐句核过。
- 第 8 轮第 2 条（P1）：关了。依据是第 37.5 节记的用户的话；审查者没有看到原对话，也没有看到副本所在位置的截图，写在它的"未审到的内容"里。
- 范围外的观察一条：第 33.3 节旧表里"下载里 `Claude Model` 带凭证栏，导出脱敏时去掉了"不对。监工核过：`01` 的连接器读回里带凭证栏的节点是 0 个，导出里也是 0 个；下载的文件过脱敏脚本以后这一栏还在。已在第 33.3 节原处更正（提交 `8cf929c`）。
- 审查者没看到、没做的：截图、录屏、n8n 里现在的状态。

### 39.2 收尾说明（`brief_closing.md`）交付后的抽查

第 9 轮通过以后，监工收尾时看到 `acceptance.md` 的总表有几格还是早先那一次交付时的说法：S6-1、S6-6 的结论是"第一段满足"，S6-2 写着"导入演练到哪一步、表单在浏览器里的样子还没写，等用户做完界面里的事"，S6-4 和 S6-4 一节写着"最后的复核再看"，S6-7 是"前一半满足"。README 里这些早就写了，是总表没有跟上。这不是审查报的问题。监工定了 10 对新旧文字加 1 条，写成 `evidence/S6/brief_closing.md`（提交 `8cf929c`），2026-12-15 05:58:53 UTC 派给执行者，只许动 `acceptance.md`。

执行者交付提交 `e88ca5b`（2026-12-15 06:00:18 UTC；`worker_done`，自报 claude-opus-5-5 / high，和 Orca 的回执一致）。监工 06:00 到 06:01 UTC 抽查：

| 核什么 | 怎么核的 | 结果 |
|---|---|---|
| 只动了一个文件 | `git diff 8cf929c --stat` | 只有 `evidence/S6/acceptance.md`，9 行加、8 行减 |
| 和监工定的逐字相同 | 监工的脚本：`8cf929c` 的 `acceptance.md` 套上那 10 对替换、在第 5 次返工那一条后面加上那 1 条，和现在的文件比 | 完全相同 |
| 11 条检查 | 监工一条一条跑 | 都退出 0 |

这几处改动在最后一轮审查之后，没有再送审（D-017：通过以后便宜的小处一次改完）。

### 39.3 七条验收最后的结论

| 验收 | 结论 | 依据和带着的说明 |
|---|---|---|
| S6-1 数字有出处 | 满足 | `scripts/check_readme.py` 退出 0：4 个生成块由脚本从证据文件核对，生成块外带数字的 53 行都在 `readme_numbers.md` 里；带否定词的句子的出处在 `readme_claims.md` |
| S6-2 README 齐全 | 满足 | 九项各在哪个小节见 `acceptance.md` 的 S6-2 一节；第二段要补的三样（清单的最后结果、表单在浏览器里的样子、导入演练到哪一步）都写了 |
| S6-3 最终复测 | **不达标**（用户定的，D-027） | 最终复测是 12 月 13 日那一批。机器的五项都是 20 / 20。人工清单 119 条：118 条 `pass`、1 条 `fail`（E-015.R3）。用户定了不改提示词、不再跑整轮，按计划的原文记为不达标，写进 README 已知局限 |
| S6-4 导入演练 | 满足，范围照实写 | 第一次演练（改布局之前的四份文件）：第 28 节，做了的和没做的在第 28.5 节。改布局之后的两份文件又导入了一次：第 33.6、34.4、35.3、37.5 节。没做的（照原样建表、带数字列的 CSV、执行副本、全新的实例、Anthropic API key 等）在 README 的 `## Import` 开头照实写了。副本的位置、"红色标记打开再关上就没有了"、没有点过 Execute 或 Publish，依据是用户的话 |
| S6-5 最终对账 | 满足，带照实列出的差别 | 节点和连线一致，没有一处两边都有的参数值不同。差别三类：脱敏脚本去掉或改写的字段（含按 D-008 去掉的 `availableInMCP`）、两种取法的差别、编辑器载入带来的差别。口径和完整的数在第 37.2 到 37.4 节 |
| S6-6 分镜覆盖 | 满足，带说明 | 分镜覆盖五样（`docs/demo_script.md` 开头的覆盖表）。"画面里只出现作品文件夹的东西"：对监工剪的成片，在监工和分身查到的范围内成立，带第 27.4 节留在成片里的四样和第 27.6 节的局限；没有人按正常速度从头到尾看过成片，等用户看（合并之后用户回了看过、没有问题，见第 40 节）。原片不能公开 |
| S6-7 红线自检、合并 | 满足 | 红线自检对整个仓库和 `main..HEAD` 两种模式都退出 0；合并前手工补查见第 39.4 节；`s6` 快进合并到 main，时间和提交号记在 `HANDOFF.md` 和 `evidence/S6/history.md` |

S6 有一条（S6-3）没有达标，是用户知情以后定的交付方式（D-027）；其余六条满足。

### 39.4 合并前手工补查

2026-12-15 06:00 到 06:01 UTC，在 `e88ca5b` 上跑 `python3 .local/sup_s1/premerge_check.py main..HEAD`（`evidence/S0/supervisor_check.md` 最后一节说的三种已知局限），退出 0：

- `main..HEAD` 71 个提交，都有署名行，都只有末尾一行，写法都对。
- 文件名带换行或控制字符的 0 个；`workflows/` 下出现过的路径只有四份导出。
- 放宽匹配后非示例域名的命中 2 种，都是"包名加 @ 加版本号"这种写法，不是邮箱：一种在 `scripts/check_redlines.py` 里（脚本自己举的例子），一种在 S2、S5 的抽查记录和 HANDOFF 里（监工转述这个命中时带上的）。HANDOFF 收尾重写时不再带这个写法。

这之后监工还要提交收尾文档（这一节、`history.md`、`carryover.md`、`SUPERVISOR.md`、HANDOFF），合并之前在最后一个提交上再跑一遍，结果记在 `evidence/S6/history.md` 的时间线里。

main 的工作目录是干净的，main（`427ec7c`）是 `s6` 的祖先，可以快进。

## 40. 合并之后：用户说录屏看过了（2026-12-15 08:53 UTC 前）

用户在对话里回了一句，原话是："录屏已经看过，没有问题，字幕还没加"。监工取到的时间是 2026-12-15 08:53 UTC，这句话在这之前。没有附截图。

- 监工记成：用户看过录屏，说没有问题。依据只有这句话。监工请用户看的是桌面上剪好的成片，"按正常速度从头到尾看一遍"；用户这句话没有说看的是成片还是原片、是不是从头到尾、用的什么速度，监工照"看的是成片"理解，没有追问。
- 第 27.6 节的局限"没有人按正常速度从头到尾看过成片"，到这里有了用户的这句话。第 39.3 节 S6-6 的结论不变（满足，带说明）。
- 还开着的：留在成片里的四样（第 27.4 节）遮不遮，用户这句话没有明说。监工不把"没有问题"当成"不用遮"的决定，公开录屏之前再问一句。
- 字幕还没有加（用户说的）。英文字幕的稿在 `docs/demo_script.md`，每个镜头一句；成片 203.87 秒，分镜写的是 117 秒，字幕的时间要照成片重新对（第 27.5 节）。
- 这一节没有读 n8n，没有调模型，没有动执行者的文件。

### 40.1 用户接着回的（2026-12-15 10:00 UTC 前）

监工在回复里说了两点：照"看的是成片"理解，不是的话请说；四样遮不遮请明说一句。用户回的原话是："看的是成片，四样不用遮"。监工取到的时间是 2026-12-15 10:00 UTC，这句话在这之前。没有附截图。

- 看的是成片：上面"没有说看的是成片还是原片"那一点到这里有了用户的话。是不是从头到尾、用的什么速度，用户没有说，监工没有再问。
- 四样不遮：记成 D-029（`DECISIONS.md`）。上面"还开着的"那一条到这里关了。
- 还没做的：字幕。公开录屏仍然要用户另行发话；原片仍然不公开。
- 这一小节没有读 n8n，没有调模型，没有动执行者的文件。
