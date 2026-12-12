# S6 第 1 次返工（完整审查第 1 轮）

按 `reviews/S6_r1.md` 和 `evidence/S6/brief_rework1.md` 做。只改文字和 `scripts/check_data.py` 的一行注释；没连 n8n，没改数据、工作流、提示词、`scripts/scoring.js`、`evidence/S6/retest/`、`evidence/S6/rescore/results.json`。开始 2026-12-12T18:48:15Z。

## 结论

- 四条阻塞项（第 1 到 4 条）都改了：README 的句子收窄到导出里实际的行为，出处两张表跟着改。审查者点名的复核方法执行者先自己做了一遍（见各条）。
- 第 5 到 10 条、第 12 条的旧注释都改了；第 11 条按返工说明不改脚本。
- README "How the agent decides""Safety design" 两节逐词对导出，审查者点的四处之外又找出 7 处同类说法，一并改了（第 2 节）。
- 自测：`check_readme.py`、`check_data.py`、`check_scorer.py`、`check_review.py`、`check_prompt.py`、`check_segments.py`、两份 `check_judging.py`、红线自检两种模式，都退出 0；`check_readme.py` 的 6 个坏样本照改后的文件重做，都退出 1（第 4 节）。
- 拿不准的、没做的在第 5 节。

## 1. 每条改了哪几行、怎么改的

行号是改后的 `README.md`。

| 条 | 改了哪里 | 怎么改的 | 执行者怎么核的 |
|---|---|---|---|
| 1 P0 | README 第 64、76、77 行；`readme_claims.md` 第 2、3 节对应的行 | 第 64 行写清先后：先读 `tool_calls`，有工具调用出错就 `escalate`、`error`，不再做输出检查；没有才做 5 项检查，不过也是 `escalate`、`error`。第 77 行删掉 "every tool call with its input and result"，写成：每条记 `tool` 和 `input`；`lookup_order` 成功记返回的那一行，只留 11 列订单列，没查到是空列表；`search_faq` 成功只记 `faq_id`；出错的调用记错误文字、没有 result；预检拦下和 Agent 整步出错时 `tool_calls` 是空的，出错之前的调用不记。第 76 行（Errors go to a person）补上输出检查不过这一种，"The other emails of the run go on" 限定为 "In these cases" | 读 `Agent Result`、`Agent Error Result`、`Pre-check Result` 的代码（三条路径）；对复测原行（`retest/rows.json`）：E-001 `lookup_order` 一条，键 `tool`、`input`、`result`，`result` 那一行正好 11 列；E-005 `search_faq` 的 `result` 是 `["FAQ-01", "FAQ-02"]`；E-020 `status` `error`，`error_message` 以 "Tool lookup_order failed" 开头，那一条只有 `tool`、`input`、`error`。Agent 整步出错复测没走到，对的是代码和 S3 的调试执行（`evidence/S3/runs.md` #16、#21） |
| 2 P0 | README 第 75 行；`readme_claims.md` 第 3 节那一行；`docs/contract.md` 第 10 节 Paths 段（同类，自查加的） | 删掉 "The message never repeats the text typed into the form"。写成：备注和决定不出现在任何拒绝消息里，没找到的编号也不出现；前四种是固定文字；"不是 `pending_approval`" 那条显示匹配到的草稿的编号和状态，编号取自匹配到的行、按填写的编号精确相等匹配，所以和填写的相同；成功消息和"没有正好改一行"的消息也显示编号。"前置的拒绝分支不写表"保留。合同那句 "A refused request never shows the text typed into the form" 同样改窄 | 读 `03` 的 7 个 `Message` 节点和 `Count Matches` 的表达式；证据表照 `evidence/S5/runs.md` 列了实际跑过的路径（Not Found #2、#11；Not Pending #3、#8、#12–#14；Missing Id #4、#15；Unknown Decision #5、#16；Done），注明 `Message More Than One`、`Message Not Updated` 没跑过 |
| 3 P0 | README 第 169 行（已知局限第 8 条）；`readme_claims.md` 6.1 第 8 条那一行；`readme_numbers.md` 那一行 | 标题改成 "must not get the same `scored_at`"；写明 `scored_at` 是 `Score Batch` 运行时的 UTC 时间截到整秒，同一个整秒才相同，相差不到 1 秒但跨了秒的不同。"隔至少 1 秒"的建议保留。顺带补了重评两次隔 12 秒（18:05:12、18:05:24） | `Score Batch` 代码 `new Date().toISOString().slice(0, 19) + 'Z'`；和便签 `Note Scoring`、合同 5.7 的说法一致 |
| 4 P1 | README 第 60、61、62、78 行；`readme_claims.md` 第 2、3 节 | 第 60、61 行改成 "The prompt asks the agent to …" / "the prompt asks for a reply"；7 条照提示词第 14–22 行补齐限定（第 3 条 "an account access problem the FAQ does not solve"，第 4 条 "strong anger or distress"，第 5 条 "ignoring letter case"）。新加第 62 行：模型选路线，工作流不查是哪条规则；工作流自己硬性转人工的只有 4 种（预检拦下、工具调用出错、输出检查不过、Agent 步骤出错）。第 78 行把 "The tests below check them on 20 fictional emails" 收窄成"测试能说明的只限这 20 封和它们的 119 条清单"，并写明缺口：复测里没有一封走到"订单邮箱不是发信人的"那条规则（E-018 没查单就转了人工），三轮开发里只有第 1 轮走到 | 7 条逐条对原文写在 `readme_claims.md` 那一行；第 1 轮 E-018 调了 `lookup_order`、理由说订单邮箱和发信人不符（`evidence/S4/rounds/round1_rows.md`）；第 2、3 轮和复测没调（`evidence/S4/failures.md` 第 1.5 节、`retest/notes.md`） |
| 5 P2 | README 第 127、128 行；`readme_claims.md` 第 4 节 | 写清：`Start Run`、`Test Settings` 不带上游字段，新的取件步骤要按节点名从触发器取数据，每封一项交给 `Next Email`；`Test Settings` 只给 `Select Emails` 用，换掉以后不起作用，没有两个测试标记就不会注入故障；换 `Mark Processed` 的步骤要每封送 1 项回 `Next Email`（`Mark Processed` 开着 Always Output Data）。换 `Write Draft` 后 `03`、`02` 仍读 `demo_drafts`。两处都写了没搭过、没测过 | 在导出上静态走了一遍：连线、`includeOtherFields`、读 `Test Settings` 的只有 `Select Emails`、两个测试标记在 `lookup_order` 和 `Claude Model` 里缺省时取 `order_id` 和 1024、`Mark Processed` 的 `alwaysOutputData`、`Pre-check` 之后都按节点名取值 |
| 6 P2 | README 第 65、173 行；`docs/contract.md` 5.5 那一条 | 预检：去掉首尾空白后为空（写成 "empty or only whitespace"），或长度超过 4000，长度按 JavaScript 字符串长度、去空白之前、UTF-16 单元，多数 emoji 算 2。日期：改成"日期名单发现不了这种误用，这一封别的检查仍然可能不过；订单日期由人按清单 `R3` 对照当轮查单结果"。合同同一条改法相同，E-011 夹具改说"不被日期名单命中"，E-011 例子和 E-018 例外保留 | `Pre-check` 代码；合同第 2 节；`docs/review_checklist.md` 判读说明第 5 点 |
| 7 P2 | `docs/contract.md` 5.1 Re-scoring、5.7 | 两处都加上"预期、草稿、日志都相同时"；5.1 另写一句：预期变了结果也会变，D-024 之后 E-011 的三格变了 | `rescore/notes.md` 的三格对比 |
| 8 P2 | `docs/demo_script.md` 覆盖表、准备第 5 步、镜头 4、8、9 | 准备第 5 步让录的人把镜头 8、9 用的草稿记下来，镜头 8、9 都指这一条；镜头 4 不管怎样都展示 `E-001` 的内容，`E-001` 已经批过时画面停在标题和正文上、不指 `status`，字幕改成两种情况都成立的 "saved as a draft for a person to review" | 纸面走了一遍"E-001 已批准、改用 E-002"：准备第 5 步记下 E-002（复测时 E-002、E-003 都是 `pending_approval`，`retest/rows.json`）→ 镜头 4 看 E-001 的标题、正文，字幕不说在等批准 → 镜头 8 复制 E-002 的编号、结束页 "Draft …-E-002 is now approved" → 镜头 9 找 E-002 那一行，`approved`。每个画面和字幕都照做得了；"录完以后"第 1 条本来就要报用的是哪一条 |
| 9 P2 | `evidence/S6/export.md` 开头、表、第 1 节、第 2 节和第 3 节标题、第 3 节那段；`evidence/S6/acceptance.md` 开头、总表、S6-3 一节、"不保证"后的注；`evidence/S6/rescore/notes.md` 第 6 行（`rescore/summary.md` 由脚本重新生成） | export：快照分成"第一段交付时最后一次"和"D-024 返工做完之后那一次（现在最后一次）"，`03`、`99` 写明第一段只读一次、返工又读了两次。acceptance：时间按四次交付分开写；总表的 S6-3 分成机器的结果、两份判读的阶段结果、用户裁定还没做三样，不再直接写 S4-2 满足，S6-3 一节同样改；上一次补的注插在列表中间了，移到列表后面。rescore notes：改成两种重现办法各自成立 | 在三份临时副本里跑过：提交 `3c74dbf` 的 CSV 配 `retest/` 的脚本退出 0、生成的和原件逐字节相同；现在的 CSV 配 `retest/` 的脚本退出 1（E-011 三格对不上）；现在的 CSV 配 `rescore/` 的脚本退出 0、逐字节相同 |
| 10 P2 | README 第 149 行（甲、乙之间新加的一段）；`readme_claims.md` 第 5 节 | 写明乙按表名运行：重置删 `demo_drafts`、`demo_run_log`、`demo_test_results` 的行、收件表改回 `pending`，第 2 步写同样的表；项目里已经有这些名字、要留的表时，做到甲就停（那里甲的第 1、2 步跳过），不运行工作流，乙放到有自己演示表的项目里做 | `02` 四个重置节点和 `01` 写表节点都按名字引用；合同第 9 节；D-023 第 6 点 |
| 11 P3 | 不改 | 返工说明第 0 节：不改脚本、不加规则 | — |
| 12 P3 | `scripts/check_data.py` 第 126 行注释 | 改成：这些类别（和没有订单的别的类别，faq_only 除外）不许出现单号和金额，订单号只许本封自己的，日期只许本封的来信日期（D-024）；订单不是发件人的另算，连来信日期也不许。没加"拒绝重复值"的规则 | 对着第 1130–1139 行的判断写的 |

## 2. 自己另外找出来的同类句子

返工说明第 6 节：README "How the agent decides""Safety design" 两节里 every、never、always、only、all、none、exactly 这类词逐个对导出。下面 7 处是审查者没点名、执行者改了的（都同步了出处两表）：

1. 第 58 行 `search_faq` "returns the FAQ answers for 1 topic"：导出 `limit` = 10，一次最多 10 行。补了括号，并写明演示数据每个主题最多 2 行。
2. 第 66 行 "at most 1024 output tokens"：注入模型故障的邮件是 -1。补了括号（模型故障名单导出是空的）。
3. 第 73 行小标题 "A person approves every reply"：读起来像每封回信都会经人批准；实际是每份回信草稿都存成 `pending_approval` 等人处理，人可以退回。改成 "Every reply waits for a person"。
4. 第 74 行 "confirms that exactly 1 row changed"：`Updated One Row?` 查的是更新节点报回的那一行（正好 1 项，编号、新状态、审阅时间都对），不是表里实际变了几行。照条件改写。
5. 第 77 行小标题和末句 "every accepted review is logged" / "An accepted review adds 1 `review` row"：通过检查、做了更新、但 `Updated One Row?` 不成立的提交走 `Message Not Updated`，不写日志。改成 "confirmed review"，末句写明这一种也不写日志。
6. 第 78 行 "unless the order's status is `refunded`" 和 "when the order belongs to someone else"：照提示词第 31、34 行收窄成 "unless `lookup_order` returned the order with status `refunded`" 和 "when the order's email address is not the sender's"。
7. `docs/contract.md` 第 10 节 "A refused request never shows the text typed into the form"：和第 2 条同一个问题，改成"不把表单输入照搬到页面上：决定和备注不显示，页面上的编号和状态取自表里的行；编号精确匹配，所以'不是 pending_approval'那一页上的编号和填写的相同"。

看过、没改的（导出里确实如此）：第 57 行 "1 email at a time"（`Next Email` 的 `batchSize` 1）；第 58 行 "both only read rows"（两个工具都是 `get`）；第 59 行 "It is told to answer only …"（说的是提示词）；第 64 行 "Only when no tool call failed"（`if (failed) … else outputCheck`）；第 71 行 "Nothing is sent" 一条（三个工作流的节点类型、Code 节点里没有外呼、只有 `Claude Model` 调模型、表都是 `demo_` 开头）；第 70 行 "uses only … get rows"；第 75 行 "change no table"（五条前置拒绝分支不连写表节点）、"a row matches only when …"（`Count Matches` 用 `===`）；第 77 行 "Every email that `01 Triage & Draft` processes gets 1 `triage` row"（`Write Log` 每封一行）、"only the 11 order columns"、"only the ids"。

另外改英文数词：第 78 行新写的 "One gap:" 改成 "There is also a gap:"（`check_readme.py` 不认英文数词）。新句子里的 "once" 是连词，不是数量。

## 3. 跟着改的文件

- `evidence/S6/readme_numbers.md`：改了 11 行、加了 3 行（README 第 62、75、149 行），一共 39 行；每行的"出处"照导出写了新加的数（10、2、4、11、119、3、12 等）。
- `evidence/S6/readme_claims.md`：第 2 到 6 节对应的行逐句换成改后的句子，依据照导出重写，每行写明是这次返工改的、为什么。
- `evidence/S6/readme_check.md`：6 个坏样本照改后的文件重做、重跑，输出换成这一次的。
- `evidence/S6/acceptance.md`：见第 1 节第 9 条，另有 S6-1 的行数 36 → 39、S6-6 的覆盖表那一行、检查脚本一节的说明。
- `evidence/S6/rescore/summary.md`：`python3 evidence/S6/rescore/make_round_summary.py` 重新生成，退出 0，只有从 `notes.md` 抄过来的那一段变了。

## 4. 自测（提交之前，`git add` 之后，按退出码）

| 命令 | 退出码 |
|---|---|
| `python3 scripts/check_readme.py` | 0（3 个生成块，生成块外带数字的行 39，出处表 39，`problems: 0`） |
| `check_readme.py` 的 6 个坏样本（做法同 `readme_check.md`） | 各 1 |
| `python3 scripts/check_data.py` | 0 |
| `python3 scripts/check_scorer.py` | 0 |
| `python3 scripts/check_review.py` | 0 |
| `python3 scripts/check_prompt.py` | 0 |
| `python3 scripts/check_segments.py` | 0 |
| `python3 scripts/check_judging.py evidence/S6/checklist_retest_executor.md evidence/S6/retest/rows.json` | 0 |
| `python3 scripts/check_judging.py evidence/S6/checklist_retest_reviewer.md evidence/S6/retest/rows.json` | 0 |
| `python3 scripts/check_redlines.py .` | 0（有一行预期的 WARN：27 个历史提交的提交记录里有非示例邮箱，D-009） |
| `python3 scripts/check_redlines.py . --range main..HEAD` | 0（提交之后又跑一遍，也是 0） |

## 5. 没做的和拿不准的

- 第 11 条（`check_readme.py` 的重复出处行、波浪线围栏）：按返工说明不改脚本。出处表里有没有重复的行，这次是人核的：39 行的 README 原文各不相同。
- 第 5 条换收件入口、换草稿去处：只在导出上静态走过，没有搭过也没有测过，README 照实写了。`$('<trigger name>')` 的写法是 n8n 按节点名取值的通常写法，本项目的节点都这样用，但"新触发器出多项时 `Start Run` 怎么跑"没有试过，README 没有写到这一层。
- 第 8 条分镜：只做了纸面演练，界面里的样子照旧没核实。
- 第 4 条的缺口按证据写：S4 第 1 轮走到了第 5 条规则，后来的两轮和复测没有；以前的两次调提示词重跑（`tune1`、`tune2`）也没走到，README 只写了三轮开发和复测。
- 红线自检的输出没有写回 `redlines.md`（那份记的是 D-024 返工那一次）；这次的退出码记在上表。
