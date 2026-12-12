# S6 监工抽查记录

> 第八任监工。时间按 UTC，2026-12-12。对象用名字指代，不写 ID。

## 0. 监工定的事

- 开工前定的在 `DECISIONS.md` D-023 和 `evidence/S6/brief.md` 第 0、5、6、7、12 节。
- 11:19：执行者报复测结果（`must_not_include` 19/20，没过的是 E-011）。监工定：不让它改提示词、不重跑、不重评，接着照实写 README、分镜和证据，S6-3 写"不满足，等用户定"。全文在 `brief_addendum1.md`。
- 17:03 之后：用户定了 D-024（日期名单加来信日期，E-018 除外；不重跑、重新评分）。监工写了 `brief_addendum2.md`。
- 18:25：返工交付后抽查出两处旧说法，写了 `brief_addendum3.md` 让执行者送审前改掉。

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

## 6. 返工之后的抽查

（执行者照 `brief_addendum2.md` 交付之后补。）
