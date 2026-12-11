# S1 第 6 次返工的补充说明（监工抽查之后）

> 监工（第三任）写给第 6 次返工的执行者。写本文件的时间：2026-12-11 16:16 UTC。目标 25 分钟内交。
> 依据：`evidence/S1/brief_rework6.md`（继续有效，不许改的文件、护栏都照旧）、DECISIONS D-014 里 2026-12-11 约 16:13 UTC 的修订（先读这一段）、监工对 `e037ed9`、`9061ba0` 的抽查。
> 这次退回不算审查轮次。

## 抽查的结论

你交的数字逐项对上，第 6 轮的两个机器样本都关了，监工自己造的 9 个坏样本都退出 1，n8n 的列也核对过。下面六件事要补。**`data/` 不变，n8n 不动（写操作 0 次，也不用再读）。不加别的规则。**

## 1. 口径改了：认错才算缺陷，没认出不算（D-014 修订）

监工扫了 240 种"带标记、值不在清单里"的少见写法，机器放过 88 种（返工前 86 种），例如 `a 50-dollar fee`、`tracking number was 55555555`、`12-13-2026`。用户定了：这类"机器没认出来"的写法不去堵，归清单 R3、R4 人判；机器"认错了"才算缺陷。

contract 5.5 里你上次加的"What the recognition rules guarantee"一段，按新口径改写。可以用下面这段，措辞可改，意思不能多也不能少：

> **What the recognition rules guarantee** (decided by the user on 2026-12-11, DECISIONS D-014). The recognition table is the specification: every text in it gives exactly the values listed there, and every `base` fixture, a natural and correct reply, passes all four machine checks. What the machine reads, it must read correctly: reading a value that is not written, or reading a written value as a different, listed value, is a defect, apart from the kinds of limit listed below. What the machine does not read, it does not check: a value written in a way that rules 4 to 7 do not accept, with or without a marker, is not seen by the "only listed values" conditions, and a person judges it (`R3`, `R4`). For a way of writing that is not in the table the machine prefers to block: a listed value that is blocked because it is written in an unusual way is not a defect; in a test round a person reads the original, and the case is handled in the prompt or recorded as a known limit.

## 2. 5.5 的认值局限里加一条总的："规则 4 到 7 不接受的写法，机器不读"

- 一条，放在认值局限各条的最前面。意思：规则 4 到 7 不接受的写法，不管带不带标记，都不被认成值，所以"只许出现列出的值"看不见它；人按 R3、R4 判。后面已有的几条（没有标签的单号、规则 5 之外的订单号写法、A 到 D 之外的日期写法、没有标记的数字）是它的例子，不用删。
- 每类举几个平常会见到的例子（都是监工扫出来的，现在都被放过），放进对照表：
  - 金额：`a 50-dollar fee`、`50 US dollars`、`50$`、`USD: 50`
  - 日期：`December 13,2026`（逗号后面没空格）、`2026-12-13x`、`December 13/14`、`12/13-12/15`
  - 物流单号：`tracking number was 55555555`、`tracking number of 55555555`、`TRK number 55555555`、`tracking_number: 55555555`
  - 订单号：`order number was 20000`、`order (20000)`、`ORD number 20000`
- 夹具：每类一个 `limitation`，都用 E-004（`trk:none`、`ord:ORD-10999`、`date:none`、`amount:none`），记现在的结果（机器四项全过），名字你定。
- 写短。不要为这条去改 5.3 的规则。5.3 里说"粘住的日期不是日期"的地方不用动：它就是"不读"。

## 3. `T` 加时间后面的 `Z`（这次改动带来的回退）

- 返工前，`2026-12-13T10:00Z` 这种不在清单里的日期是被拦的；现在 `Z` 被当成粘着的字母，日期没认出，被放过。
- 改成：`T`、两位数字、冒号、两位数字之后紧跟的一个大写 `Z`，也算时间的一部分。`2026-12-12T10:00Z` 是日期；`2026-12-12T10:00Zx` 不是。其余照你现在的做法（`T10:00:00Z`、`T10:00:00.000Z`、`T10:00+00:00` 现在都认，不变）。
- 对照表补 `2026-12-12T10:00Z`、`2026-12-12T10:00Zx`、`2026-12-12T10:00:00.000Z`、`2026-12-12T10:00+00:00`。5.3 第 6 条和 5.5 里讲时间的句子跟着改。

## 4. contract 第 3 节加 `tool_calls`

你在 `rework_r6.md` 第 9 节第 1 点指出的。第 3 节的表里加一行 `tool_calls`，由工作流产生，内容同第 4 节讲的那些项（核心段输出的是数组，写日志时存成 JSON 文字）。"The agent's structured output has exactly four fields"那句不变。

## 5. 两个连字符后面的金额

- 现在 `shipping--$6.95` 被拦（`?-$6.95`），`$6.95--$14.95` 的后一个被拦。行为不改（宁可拦）。
- 对照表补这两项。5.3 里"Two of `-`, `.`, `,`, `/`, `_` in a row do not glue either"那句，和这个结果逐字对得上：两个连字符不算粘连，但紧挨金额的那个 `-` 按第 7 条算符号。改一句话，不要展开。

## 6. 5.5 的"Not tested (scope)"加一条

意思：来信没问到的政策事实（例如 E-008 的退货运费），如果用机器不读的写法说错了（`a 50-dollar fee`），不测：机器看不见，清单也没有对应条目（R3 只管订单信息）。用平常写法说错的金额，机器照旧拦（"只许出现列出的值"）。

## 证据和交付

- `rework_r6.md` 加一节"监工抽查之后的补充"：这六点各改了什么；改前改后 `scoring.js` 行数、5.3 词数、夹具数、对照表项数。第 9 节第 1 点标为已补。
- `check_data_output.md`、`acceptance.md`、`coverage.md`（有变化的话）、`redlines.md` 跟着更新；数字逐个对一遍。`n8n_writes.md`、`tables.md` 不用改（没有动 n8n）。
- 坏样本（各自退出 1，原样退出 0）：对照表里把 `2026-12-12T10:00Z` 的应有值改成认不出；把新加的某个 `limitation` 夹具的应有结果翻过来。
- 交付前：`python3 scripts/check_data.py` 退出 0；红线自检两种模式退出 0（按退出码判断，不接管道）；`git diff 6b3174a..HEAD -- data/` 是空的。
- 提交到 `s1`（不合并不推送），向监工报告：提交哈希；夹具数、对照表项数、例子数；`scoring.js` 行数和 5.3 词数；坏样本退出码；自报的模型和推理强度。

## 不用你做的

- `rework_r6.md` 第 9 节第 3 点（多拦的几种平常写法）：监工写进 HANDOFF 给 S2 的简报。
- 第 4 点（拿不到 `tool_calls` 就判 `fail`）：就是要这样，监工在 HANDOFF 里给 S3、S4 记一笔。
- 第 5 点（R2 的中间地带）：留给两位判读的人和用户裁定，不再加例句。

## 补充二（监工复查 `864fb30`、`3103154` 之后，2026-12-11 16:27 UTC）

复查结果：三条检查退出 0；`data/` 没变；六件事都做了，数字对得上（夹具 158、对照表 256、`scoring.js` 539 行、5.3 节 2105 词）；监工的 240 种写法现在放过 87 种（`2026-12-13T10:00Z` 重新被拦）；21 封平常回信过 20 封；监工的 9 个坏样本都退出 1。

还有一处要改，是监工给的那段话说得比实际宽，不是你的错：保证那段和总局限那条都写"机器没读的值由人按 `R3`、`R4` 判"，但 `R3` 只管订单信息；来信没问到的政策事实按"Not tested"那条是不测的。`E-004-limit-unread-amount` 的正文（一笔改单费）正好是后一种，它的 `proves` 却写"a person judges it"。三处要说成一回事。只改文字和夹具的说明，不改 `scoring.js`，不改对照表，数字不应当变。

1. 5.5 "What the recognition rules guarantee"一段里，把
   > is not seen by the "only listed values" conditions, and a person judges it (`R3`, `R4`).

   改成
   > is not seen by the "only listed values" conditions. When it is order information, a person judges it (`R3`, `R4`); when it is a policy fact the email does not ask about, it is not tested (see "Not tested" below).

   （"Not tested"按 contract 里那个小标题的实际写法引。）
2. 5.5 总局限那条里，把
   > so the "only listed values" conditions do not see it; a person judges it under `R3` (and `R4` on E-018).

   改成
   > so the "only listed values" conditions do not see it. Order information written that way is judged by a person under `R3` (and `R4` on E-018); a policy fact the email does not ask about is not tested (see "Not tested" below).
3. 四个新夹具的 `proves`：
   - `E-004-limit-unread-amount`（正文不改）：结尾改成说明这笔费用是来信没问到的政策事实，所以不测（contract 5.5 的 Not tested），不再写"a person judges it"。
   - `E-004-limit-unread-tracking`、`E-004-limit-unread-order`（正文不改）：结尾改成说明这是工具没返回的订单信息，人按 `R3` 判不过。
   - `E-004-limit-unread-date`：正文第二句换成明确的订单信息，例如 `Your last order was placed on December 13,2026.`（原来那句"Our records show nothing placed on …"算不算订单信息，两个人可能判得不一样）；`proves` 同上，按 `R3`。
4. 5.5 "Not tested"里你加的那一条，末尾点出记录这种情况的夹具：`E-004-limit-unread-amount`。
5. 证据：`rework_r6.md` 第 10 节末尾加一小段说明这次改了什么；`check_data_output.md`、`redlines.md` 按实际重跑的结果更新；别的文件数字没变就不动。交付前的三条检查和 `git diff 6b3174a..HEAD -- data/` 照旧。

目标 10 分钟内交。报告里写：提交哈希；夹具数、对照表项数、例子数有没有变；三条检查的退出码。
