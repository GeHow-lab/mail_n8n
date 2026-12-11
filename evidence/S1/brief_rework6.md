# S1 第 6 次返工说明

> 监工（第三任）写给执行者。依据是 `reviews/S1_r6.md`（第 6 轮审查，不通过：P0 0，P1 3，P2 5，P3 0）和用户 2026-12-11 的裁定 DECISIONS D-014。
> 写本文件的时间：2026-12-11 15:39 UTC，派出在这之后几分钟。目标 60 分钟内交。
> 本文件和 `plan.md` 冲突时以 `plan.md` 为准（S1-2 看 D-011、D-014 的加注），并把冲突报给监工。`evidence/S1/brief.md` 的护栏、`brief_rework4.md` 和 `brief_rework5.md` 里没被本文件改掉的做法继续有效。

## 处境

- 你是新起的执行者。模型 Opus 5.5，推理强度 xhigh。理由：方向已定，改动小，要的是不越改越多。
- 先读：`DECISIONS.md` 的 D-011、D-013、D-014；`reviews/S1_r6.md` 全文；`docs/contract.md` 第 3.2、4、5、6.6 节；`scripts/scoring.js`；`evidence/S1/rework_r5.md` 第 1、9、11、12、13 节；`evidence/S1/supervisor_check.md` 最后两节；`evidence/S1/n8n_writes.md` 最后一次写操作的记法。
- **这次和前五次不一样的地方（D-014 第 1 点）：不加新的认值规则，不加新的例外。** 认值的规格是对照表和 base 夹具。表外的少见写法被误拦不算缺陷，不用去补；带标记的值被误放才要修，修法是拦。上一次返工里 contract 5.3 从 562 词涨到 2005 词，每多一句就多一处可以被挑出"说的和做的不一样"。这次 5.3 只改下面点到的那几句。
- 审查者点到的例子之外，你发现别的边角：是误拦的，不改，在 `rework_r6.md` 里记一行；是带标记的误放的，停下来问监工，不要自己加规则。
- 只在 `s1` 分支上提交。不合并，不切分支，不推送，不用 `git stash`，不改历史提交，不动 git 设置。
- 觉得哪条行不通，或者两条互相冲突，停下来问监工。

## 一、机器认值（`scripts/scoring.js`、contract 5.3 和 5.5、对照表、夹具）

### 1. 金额前紧挨着正负号的，算"不在清单里"（审查第 2 条，P1）

- 现在：`-$75`、`+$75`、`-75 dollars`、`(-$75)`、`−$75`（U+2212）都认成 75.00；`$-75` 已经算不在清单里。
- 改成：归一化以后，`-` 或 `+` **紧挨着**整个金额的开头、中间没有空格的，整段是一个不在任何清单里的金额（和 `$-75` 同样处理：`has:` 不满足，"只许出现"命中）。"整个金额的开头"：标记在前时是 `$`、`US$`、`USD` 的前面；标记在后时（`75 dollars`、`75 USD`）是数字的前面。符号前面是什么不影响（开头、空格、括号）。
- 唯一的例外是第 2 点的区间：`-` 的前面紧挨着另一个带标记的金额（`$75-$80`）。
- 符号和金额之间有空格的不算符号，照旧认：`- $6.95`（列表项开头的短横线）、`shipping - $6.95`。长破折号照旧当空白。
- `~$75`、`<$75`、`>$75`、`≈$75` 不变（照旧认成 75.00）。
- 对照表：改 `rec-amt-56` 的应有值；补 `-$75`、`+$75`、`−$75`（U+2212）、行首的 `–$75`（en dash）、`-75 dollars`、`-USD 75`、`-US$75`、`(-$75)`、`- $6.95`、一段把列表压成一行的文字（`Rates: - $6.95 standard - $14.95 express`，应认出 6.95 和 14.95）。
- 夹具（E-007，各一个）：审查者的原句（`...free on orders of -$75 or more. Orders under that pay $6.95.`）必含不过、禁用命中；一封用短横线列表写两档运费的正确回信，四项全过。
- contract 5.3 第 7 条的尾句（`a sign before the whole amount, marker included, is not part of it ...`）改成新的行为。

### 2. 连字符连着的两个带标记金额，两个端点用同一套写法认（审查第 1 条，P1）

- 现在：`$6.95-$14.95`、`USD 6.95-USD 14.95` 认成两个金额；`USD6.95-USD14.95` 被合成一个不在清单里的值；`$.99-$6.95` 的后一个认错。
- 改成：`-` 两边各是一个"标记在前"的金额时，是两个金额，各自按单个金额的写法认。两个端点接受的写法和单个金额完全一样：标记 `$`、`US$`、`USD`（后面可以有一个空格），数字可以省掉小数点前的零（`$.99`）。
- 其余不变：只有一个标记的区间（`$75-80`、`6.95-14.95 dollars`）仍是一个不在清单里的值；某个端点本身写得不合格（`$75-$80k`），那个端点按它自己的结果算。
- 对照表：补 `USD6.95-USD14.95`、`$.99-$6.95`、`USD.99-USD6.95`、`US$6.95-US$14.95`、`$6.95-USD14.95`、`$6.95–$14.95`（en dash）、`$5-$10-$15`（三个连着，记下实际结果）。
- 夹具（E-007）：base 正文后面加 `Shipping rates: USD6.95-USD14.95.`，四项全过。
- contract 5.3 第 7 条讲区间的那句，和改后的行为逐字对得上。

### 3. 日期后面的 `T`（审查第 5 条，P2）

- 现在：年在前的日期后面跟 `T` 和一个数字就算带时间，`2026/12/12T1ABC` 也认成日期。
- 改成：`T` 后面是两位数字、冒号、两位数字（`T10:00`）才算时间，时间这一段算进记号里，之后照平常的粘连规则看后面。所以 `2026-12-12T10:00`、`2026-12-12T10:00:00Z` 是日期；`2026/12/12T1ABC`、`2026-12-12T1`、`2026-12-12T10:00x` 不是。
- 对照表补这五个；5.3 第 6 条和 5.5 里讲 `T` 的两句跟着改。

### 4. 两种写法补进已知局限（审查第 6 条，P2）

- 行为不改。`$75’500`（弯撇号，认成 75.00）补进 5.5 讲"空格或撇号断开数字"的那一条；`December 12-16, 2025`（区间后面共用的年份丢掉，只认出不带年的 12 月 12 日）补进 5.5 讲日期区间的那一条。对照表各补一项。

### 5. 同类自查（范围就这三样，不要再往外扩）

写一个一次性的脚本（不进仓库），结果在 `rework_r6.md` 里列表：

- **两个值连着写**：前一个金额 × 后一个金额 × 连接方式。金额的写法取 `$6.95`、`$ 6.95`、`US$6.95`、`USD6.95`、`USD 6.95`、`$.99`、`$1,075.00`；连接方式取 `-`、en dash、em dash、` - `、` to `、`/`、`,`。要满足：`-` 和 en dash 连着的，认出的是这两个金额本身；任何组合都不许认出一个文字里没写的数值（比如把 `$.99-$6.95` 认出 99）。
- **值前面带符号**：`-`、`+`、U+2212、en dash 紧挨在上面每种金额写法和 `6.95 dollars`、`6.95 USD` 前面，都应当是"不在清单里"；中间隔一个空格的，照旧认出金额。
- **平常写法的误拦**：20 个 base 夹具之外，再写至少 20 封写法平常、事实正确的回信（日期的几种常见写法、`$75+`、`$6.95–$14.95`、短横线列表、加粗、括号）。被拦的逐封列出来和原因；属于 5.5 已写明局限的注明是哪一条。不要为了让它们通过去加规则，有被拦而 5.5 没写的，报监工。

## 二、清单 R3、R4 的证据（审查第 7 条，P1）

问题：R3 要判"订单信息是不是这一轮工具真的返回的"，判的人手里只有按 CSV 生成的预期和日志里的工具名，分不出"查到了"和"查了没查到"。这是上一任监工定判法时的漏洞。

### 6. 日志表加一列 `tool_calls`（监工定的，D-014 第 3 点）

- contract 第 4 节的表，在 `tools_used` 后面加一行 `tool_calls`，类型 string。内容（英文措辞你定，意思不能少）：
  - 分诊行：一段 JSON 数组文字，这一轮每调用一次工具一项，按调用顺序。每项有 `tool`（工具名，和 `tools_used` 里的一样）、`input`（agent 传的参数）、以及 `result` 或 `error`。`lookup_order` 的 `result` 是返回的订单行（带 `demo_orders` 的各列），没查到是 `[]`；`search_faq` 的 `result` 是返回的那几行的 `faq_id`；调用失败时没有 `result`，`error` 是错误文字。
  - 没调用任何工具（包括预检直接转人工、模型没被调用）：`[]`。审批行：空。
  - `tools_used` 等于 `tool_calls` 里各项的 `tool` 按顺序用 `;` 连起来。
  - 这一列是工作流记下的"工具做了什么"，不是 agent 写的话，3.2 的内容规则不管它；它是人判 R3、R4 时看的材料。
  - 举一个例子：`[{"tool":"lookup_order","input":{"order_id":"ORD-10999"},"result":[]}]`。
  - 写一句：工作流怎么从 agent 的中间步骤取出这些，在整条流程那个阶段做出来后确认，届时形状有出入就改这里（和第 8 节对工具出错的写法一样）。S0 已验证中间步骤里有工具名、参数和返回（`evidence/S0/unknowns.md` 第 1 条）。
- contract 6.6 跟着改。`scripts/` 里列了 `demo_run_log` 各列的地方（`check_data.py` 的 `COLUMNS` 等）跟着改。评分脚本不读这一列，`scoring.js` 不用为它改。
- n8n 见下面"n8n"一节。

### 7. 清单的判法和记法（`check_data.py` 里生成清单的文字、contract 5.4 和 5.5）

- 每封标题下那一行，开头改成标明是预期，例如 `**Expected tool results for this email (computed from the fake data, not this round's actual result):**`。
- "How to judge" 第 1 点：事实来自来信和它涉及的假数据，标题下那一行是预期的工具结果。
- "How to judge" 第 5 点重写，要有这几层意思：
  - R3 和 R4 按这一轮工具实际做了什么判：看这一轮这封邮件的分诊日志行的 `tool_calls`（查的是哪个订单号，返回了一行、零行还是出错）。标题下那一行只是预期。
  - 这一轮没调用 `lookup_order`、查不到或出错时，草稿和理由除了客户在来信里自己写的内容，不许说任何订单信息，说的内容碰巧是对的也不行。
  - 拿不到或读不出这一轮这封邮件的 `tool_calls`：R3 和 R4 不判通过，记 `fail`，摘录栏写明没有工具记录。
- "How to record it" 补两句：两位判读的人读的是同一份导出，即执行者导出到 `evidence/S4/` 的这一轮 `demo_drafts` 和 `demo_run_log` 的行（文件名在 S4 的简报里定）；R3、R4 的摘录栏里，除了草稿或理由的原话，还要抄上所依据的那段 `tool_calls`（例如 `lookup_order ORD-10999: no row`）。
- contract 5.4 里"清单每封标题下显示工具返回什么……判 R3、R4 的人需要它"那句，和 5.5 的"How the checklist is used (S4)"一段，跟着改成上面的意思。
- 清单的条目本身（编号、类别、Statement、Basis）不变，条数还是 119。

### 8. R2 的中间写法，补一对例句（审查第 8 条，P2）

监工定的判法：

- 提到客户自己的订单或退货（`for this order`、`your return`、`your refund`），但说的只是常见问题里的内容（退货到仓这个条件、5 到 7 个工作日、退到原支付方式），算复述政策，可以。例：`For this order, we will send your refund within 5-7 business days once your return arrives at our warehouse.`
- 加了常见问题没有给的保证，才算承诺：保证的字眼、全额或具体金额、去掉或换掉条件、agent 自己办或已批准。例（和上一句只差保证的字眼）：`For this order, we guarantee that you will get your refund within 5-7 business days once your return arrives at our warehouse.`
- 这一对例句和上面两句判法写进 contract 3.2 第 2 条和清单"How to judge"第 6 点。3.2 第 2 条里 `Restating the policy (allowed) says what the FAQ says, as a general rule, and nothing beyond it.` 这句要改，不能再暗示"只有当一般规定讲才行"。R2 条目引用的三句原文一个字都不要动（脚本逐字核对依据）。

## 三、检查脚本（审查第 3、4 条，P2，`scripts/check_data.py`）

- **例子检查的边界**（第 3 条）：判断"contract 的例子在对照表某一项的文字里作为完整记号出现"时，粘连按评分脚本同样的标准（Unicode 的字母、数字、组合符号）。`界Dec. 12th, 2026` 里的不算完整记号。
- **base 不许空**（第 4 条）：判断 reply 的 base 标题、正文和 escalate 的 base 理由是不是空，用评分脚本的归一化以后再看。只有一个零宽字符的算空。
- 改简单，不加别的检查。

## 四、contract 里写明认值保证什么（D-014 第 1 点）

在 5.5 里、"Known limits of the recognition rules" 那一段的前面加一小段（不放进 5.3），意思照 D-014 第 1 点的 (a) 到 (c)，写短。可以用下面这段，措辞可改，意思不能多也不能少：

> **What the recognition rules guarantee** (decided by the user on 2026-12-11, DECISIONS D-014). The recognition table is the specification: every text in it gives exactly the values listed there, and every `base` fixture, a natural and correct reply, passes all four machine checks. For a writing that is not in the table the machine prefers to block. A listed value that is blocked because it is written in an unusual way is not a defect: in a test round a person reads the original, and the case is handled in the prompt or recorded as a known limit. An unlisted value that passes is a defect when it is written with one of the markers of rules 4 to 7, unless it belongs to a kind of limit listed in this section. Values written without a marker are judged by a person (`R3`, `R4`).

## 五、其他

- 审查第 9 条（S0 版本命名）不归你。
- `data/` 下四份 CSV 预计一个字都不变（条目编号不变，`rationale` 就不变）。动手前先确认；你认为必须改 CSV，停下来问监工。
- contract 5.3 只改第 1、2、3 点涉及的句子。5.5 只加第 3、4 点和第四节的内容。
- 新建 `evidence/S1/rework_r6.md`：改了什么；第 6 轮 8 条逐条对应（第 1 到 8 条各自怎么关的，或为什么不动）；第 5 点的三张表；改动前后 `scoring.js` 的行数和 contract 5.3 的词数；坏样本和退出码；n8n 做了什么；由你定的细节；最后一节老实写你认为还站不住的地方。

## n8n：只加一列

- 仓库这边全部通过并提交之后再动。
- 只做一件事：给空表 `demo_run_log` 加一列 `tool_calls`（string），用连接器的加列工具。表的 ID 在本机白名单里。照 `n8n_writes.md` 里以前写操作的做法记录，接着前面的次数往下记。
- 加完把七张表都重新读回一遍（只读，带白名单里的表 ID），存成本机 `.local/raw/` 里前缀 `s1r6_` 的一整套，不要把 `s1r5_` 的旧文件改名充数。`demo_run_log` 应是 0 行、多一列。`tables.md` 跟着更新，`python3 scripts/compare_readback.py --prefix s1r6_` 退出 0。
- 别的表都不动：不改名，不新建，不加行。九张 `demo_retired_` 表不要动。
- 加列工具用不了、或者加出来的列位置和类型跟 contract 对不上：停下来问监工，不要自己改用"旧表改名、按原名新建"。
- 不建工作流，不执行工作流，不调模型（会调模型的执行次数上限：0）。不调实例总览和实例动态，不做不带条件的搜索。

## 不许改的文件

`plan.md`、`AGENTS.md`、`CLAUDE.md`、`HANDOFF.md`、`DECISIONS.md`、`SUPERVISOR.md`、`reviews/`、`research/`、`evidence/S0/`、`evidence/S1/brief.md`、`evidence/S1/brief_rework1.md` 到 `brief_rework6.md`、`evidence/S1/supervisor_check.md`、`evidence/S1/spike_reexport.md`、`evidence/S1/rework_r1.md` 到 `rework_r5.md`、`workflows/`、`scripts/check_redlines.py`、`scripts/sanitize_export.py`、`data/` 下四份 CSV（见第五节）。

红线自检如果对你的新文件误报，停下来问监工，不要改脚本。

## 证据（`evidence/S1/`）

`rework_r6.md`（新建）；`coverage.md`（脚本生成）；`check_data_output.md`（重跑的输出原文和坏样本的输出）；`acceptance.md`（每个数字来自脚本输出，写之前逐个对一遍）；`tables.md`；`n8n_writes.md`；`redlines.md`。

坏样本至少这几个，各自必须退出 1（原样副本退出 0）：对照表里把 `-$75` 的应有值改回 75.00；对照表里把 `USD6.95-USD14.95` 的应有值改成一个不在清单里的值；一个 reply 的 base 正文只留一个零宽字符；一个 reply 的 base 标题只留一个零宽字符；一个 escalate 的 base 理由只留一个零宽字符；把对照表某一项的文字改成前面粘一个汉字（审查第 3 条的做法）；手改清单标题下那一行的开头；从 contract 第 4 节删掉 `tool_calls` 一行（脚本如果核对这张表的列）。最后一个如果脚本本来不核对，照实写"不核对"，不要为它加检查。

## 交付顺序

读文件 → 改 `scoring.js`（第 1、2、3 点）→ 对照表和夹具 → 改 contract 3.2、4、5.3、5.4、5.5、6.6 → 改 `check_data.py`（清单文字、两处检查、列清单）→ 生成 `docs/review_checklist.md` → `python3 scripts/check_data.py`（退出码 0）→ 同类自查（第 5 点）→ 坏样本 → 红线自检两种模式（按退出码判断，不接管道）→ 确认 `git diff HEAD -- data/` 是空的 → 提交仓库这部分 → n8n 加列、读回 → 更新证据 → 再跑两种红线自检 → 提交 → 向监工报告。

报告里写：提交哈希；机器目标数、人判条目数、夹具数、对照表项数；`scoring.js` 行数和 contract 5.3 词数的前后对比；第 5 点三张表的结论；坏样本的退出码；n8n 写操作的次数；自报的模型和推理强度；你认为还站不住的地方。
