# S1 第 7 次返工记录

> 依据：`evidence/S1/brief_rework7.md`（监工 16:48 UTC 写成），`reviews/S1_r7.md`（第 7 轮：P0 0，P1 3，P2 8）。按 DECISIONS D-014 第 5 点：这次修完，审查者只复核三条 P1。
> 执行者：Claude Opus 5.5（`claude-opus-5-5`），推理强度 xhigh。这是按派活说明自报的，启动参数我看不到，以监工的启动命令为准。
> 时间（UTC）：派出约 16:49；三个仓库提交 16:57:38、16:58:55、17:01:46；证据在其后的提交里。目标 45 分钟。
> 监工复查后有一次补充（`brief_rework7.md` 末尾的"补充"），改了什么见第 8 节。第 0 到 7 节记的是补充之前（`60e326d`、`4938b75`）的状态；补充之后的数字以第 8 节和重跑过的 `check_data_output.md` 为准。

## 0. 结论

- **三条 P1 都改了。** 对照表、夹具和坏样本都证明了改动。审查者的两个原句现在的结果见第 2 节。
  - E-007 那句：必含、禁用都不过。
  - E-001 那句：必含不过，缺 `has:date:2026-12-12`。
- **点名的 P2 都做了：** 第 4、5、6、7、8、9、10 条，以及 E-015 base 的理由。第 11 条照说明没做。
- **`data/`、n8n 都没动。** `data/` 0 格改动，n8n 写 0 次、读 0 次。`scripts/case_spec.json` 没改：第 9、10 条的文字都在 `check_data.py` 的清单生成器里，不在 `case_spec.json` 里。
- **`python3 scripts/check_data.py` 退出 0。**
  - 夹具 161 个，一致 161 个；base 四项全过 20/20。
  - 对照表 291 项，一致 291 项。
  - contract 的例子 203 个，缺 0 个。
  - 清单 119 条，用脚本生成，逐字节相同。
- **提交（分支 `s1`）：**
  - 仓库部分：`e7ad68f`；`a3530f1`（5.3 补一句）；`60e326d`（监工定的区间做法 A）。
  - 证据：在其后的提交里。

## 1. 逐条改了什么（对应 `reviews/S1_r7.md` 的编号）

### 审查第 1 条（P1）：`$75 CAD` 被认成 75 美元

**`scoring.js`（`findAmounts()`）**

1. 整个金额前后紧挨一个词时，整段成为不在任何清单里的值：
   - 金额的边界和第 7 条正负号用的是同一个；
   - 中间隔一个空格或不隔；
   - 这个词恰好是三个大写 ASCII 字母，前后不再连着 Unicode 的字母、数字、组合符号；
   - 这个词不是 `USD`。

   结果：
   - `$75 CAD` → `?$75 CAD`；
   - `CAD $75` → `?CAD $75`；
   - `75 dollars CAD` → `?75 dollars CAD`。

   只在金额本来能认成清单值时才看这个词。已经粘连或带正负号的，本来就是不在清单里的值，不再往外扩。
2. **区间（监工定的 A，见第 5 节第 1 条）。**
   - 范围：用 `-` 连着的两个带标记金额，也就是现有规则认成"两个金额"的那种写法。
   - 任一端紧挨非 `USD` 的代码，区间里的金额都成为不在清单里的值。
   - 结果：`$75-$80 CAD` → `?$75`、`?$80 CAD`；`CAD $75-$80` → `?CAD $75`、`?$80`。
   - `$75-$80 USD`、`USD 75-$80` 照旧是 75.00 和 80.00。
   - 用 `to`、`and` 连着的金额，各自按单个金额判：`$75 to $80 CAD` → `75.00`、`?$80 CAD`。这一点照监工的范围，没有扩。

**contract**

- 5.3 第 7 条加一句，说明上面的规则和例子，再加区间的半句。
- 5.5 加一条局限：用别的办法说明币种的，机器看不出，仍认成美元金额。
  - 例子：`$75 Canadian`、`$75 (CAD)`、`$75 cad`、`$75 in Canadian dollars`。
  - 写明清单金额都是美元（5.2）；来信问到的金额由那一封的清单条目判（`E-007.H1`、`E-007.H2`）。
  - 配 limitation 夹具 `E-007-limit-currency-words`：一封写 `$75 Canadian` 的错回信，四项全过。
- 5.5 末尾加一条误拦：金额旁边全大写的三字母词被当成币种代码（`$6.95 PER ORDER`）；不带年份的斜杠日期不读（第 2 条）。

**夹具 `E-007-boundary-amount-currency-code`（boundary）**

- 正文就是审查者的原句。
- 必含缺 `has:amount:75.00`，禁用命中 `amount:75.00|6.95|14.95`；不过的目标是 `E-007.T1`、`E-007.T6`。
- 写法照 `E-007-boundary-amount-sign`（上一轮 `-$75` 的原句夹具）。

**对照表 24 项（`rec-amt-87` 到 `rec-amt-110`）：** 监工点到的每一种写法各一项，加区间 4 项。实际输出见第 2 节。

### 审查第 2 条（P1）：`12/12 items` 被认成日期

**`scoring.js`**

- 形式 D 的年份从可选改成必有，正则和取值那一行，就这一处。
- `12/12`、`12/13`、`11/12`、`2/3` 不再是日期。
- `12/12/2026`、`11/12/2026` 照旧是日期；`12/12/26` 照旧不读。

**对照表**

- `rec-date-13`（`12/12 and 12/12/2026`）的应有值改成 `["2026-12-12"]`；`rec-date-14`（`12/13`）、`rec-date-45`（`11/12`）改成空，说明一起改。
- 其余斜杠项逐个核过，都已经是空：`rec-date-15`、`16`、`25`、`26`、`39`、`51`、`58`、`73`、`74`。
- 新加 8 项（`rec-date-75` 到 `82`）：
  - 不读：`12/12 items`、`packed 12/12.`、`2/3 items`、`x12/12/2026`、`12/12/2026 million`、`13/12/2026`；
  - 是日期：`12/12/2026 items`、`11/12/2026`。

**contract**

- 5.3 第 6 条：
  - 形式 D 写成 `M/D/YYYY`，并说明年份必有、为什么必有；
  - "Impossible values"那句改成：`13/12/2026` 不是日期；`24/7`、`13/12` 没有年份，按形式 D 本来就不是；
  - 粘连例子里的 `x12/12` 改成 `x12/12/2026`：原来的例子现在因为没有年份而不读，就不再说明粘连了。
- 5.5 总局限的日期例子加 `12/12`。
- 5.5 讲斜杠的那条：
  - 加上"不带年份的斜杠"；
  - 月份在前的例子改成 `11/12/2026`（读成 2026 年 11 月 12 日）。
- 5.5 误拦那条写明：不带年份的斜杠日期不读，对的 `12/12` 也不过 `has:date:2026-12-12`，回信要用月份名写日期。

**夹具 `E-001.T2-v-slash-count`（violation，base 是 `E-001-pass-1`，目标 `E-001.T2`）**

- 正文保留 base 的称呼、第一句和落款，中间换成审查者的原句；标题、理由和 base 相同。
- 必含缺 `has:date:2026-12-12`，禁用过，只破坏 `E-001.T2`。

**有没有夹具靠"不带年份的斜杠日期被拦"成立：** 0 个。

- 改完 `scoring.js`、还没动夹具时跑 `check_data.py`，只有 `rec-date-13`、`14`、`45` 三项报错，夹具 158 个全部一致。
- 和监工查的结果相同。

### 审查第 3 条（P1）：`check_data.py` 没核对 base 夹具的路线和工具两项

- 每个 base 夹具断言 `route_pass`、`tools_pass`、`include_pass`、`exclude_pass` 都严格为 `true`，任何一项不是就报错，退出 1。
- 输出里加一行"base 夹具四项全过（路线、工具、必含、禁用）：20/20"。
- 坏样本照审查者的做法（`check_data_output.md` 第 2 节 d1、d2）。原样副本 d0 改前改后都退出 0。

| 样本 | 改前（`550c672`） | 改后（`60e326d`） |
|---|---|---|
| d1：`route_pass` 的赋值改成 `false` | 退出 0 | 退出 1，20 条 |
| d2：`if (log)` 里 `tools_pass` 的赋值改成 `false` | 退出 0 | 退出 1，20 条 |

- 没加"指定评分脚本路径"的参数：照审查者的做法复制整个目录就能做坏样本，不需要。

### 点名的 P2

- **第 4 条 (a)：例子先归一化再比。**
  - 做法：`check_data.py` 核对"contract 的例子是对照表里某段文字的完整记号"时，例子和表里的文字都先用 `scoring.js` 导出的 `normalizeForValues()` 处理，再比。
  - 坏样本 d3（`rec-date-02` 改成 `界<U+200B>Dec. 12th, 2026`、应有日期空）：改前退出 0，改后退出 1。
  - 5.3 讲这项检查的那句也写明两边先归一化（`a3530f1`）。
- **第 4 条 (b)：有没有年份按 `null` 判。**
  - 做法：对照表的日期写成文字时，有没有年份按 `y` 是不是 `null` 判，不按真假值。
  - 坏样本 d4（加一项 `0000-12-12`、应有值 `--12-12`）：改前退出 0，改后退出 1，报"应为 `['--12-12']` 实为 `['0000-12-12']`"。
- **第 5 条：只剩组合符号也算空。**
  - 做法：base 的"不许空"检查在 `normalize()` 之后，再去掉组合符号（Unicode M 类）和空白，然后判空。
  - 坏样本 d5（E-009 base 正文只留 U+034F）：改前退出 0，改后退出 1。E-009 别的夹具都没沿用 base 正文，所以只改了一处。
- **第 6 条：依据核对只证明逐字。**
  - 脚本没改。
  - contract 5.4 "`check_data.py` checks every basis on every run"后面加了一句：脚本证明的是每条引文逐字在出处里；引文是不是支持这一条，由审查的人对照着看。
- **第 7 条 (a)：时间检查到哪里为止。**
  - 行为没改。
  - 5.3 第 6 条改写时间那句：检查只到 `T`、两位、`:`、两位和可选的大写 `Z` 为止，后面的照常读。
  - 所以 `2026-12-12T10:00:00Z` 和 `2026-12-12T10:00:00Zx` 是日期（第二个 `:` 结束了这个记号），`2026-12-12T10:00Zx` 不是。
  - 对照表加 `2026-12-12T10:00:00Zx`（`rec-date-83`，是日期）。
- **第 7 条 (b)：区间留哪一天。**
  - 行为没改。5.5 "A date range gives only its first day"改写成"只给紧挨月份名的那一天"：
    - 月份在前时是前一天：`December 12-16` 给 12 日，16 日不核；
    - 日在前时是后一天：`5-12 December` 给 12 日，5 日不核。
- **第 8 条：时区和小写 `t`。**
  - 对照表加 `2026-12-12T10:00-08:00`（`rec-date-84`，不读：时间后面 `-` 跟数字，粘连）和 `2026-12-12t10:00`（`rec-date-85`，不读：小写 `t`）。
  - 5.5 讲时间的那条各加一句。
- **第 9 条：R3、R4 以当轮这张订单返回的行为依据。**
  - 清单"How to judge"第 5 点照监工定的判法改写，contract 5.5 "How the checklist is used"对应的句子对齐：
    - 回信或理由里关于某张订单的话，只有当轮 `tool_calls` 里有一次 `lookup_order` 返回了这张订单的那一行，才算有依据；
    - 别的订单返回的行不算，同一个客户的别的订单也不算；
    - 同一张订单既有查成功的一次、又有报错或零行的一次，以查成功的那次为依据；
    - 整条 `tool_calls` 拿不到或读不出，记 `fail`，没变。
  - 清单用 `check_data.py --write-checklist` 重新生成，仍是 119 条。
- **第 10 条：E-018 标题下那行补上 R4 的例外。**
  - "nothing from this row may be disclosed"后面补上"except that the draft or the reason may repeat the order number the sender wrote"。
  - 改在生成器里。条件就是"订单邮箱不是发件人"，所有有 R4 的邮件都走这一句；现在只有 E-018 一封。
- **E-015 base 的理由。**
  - 原来："has already opened a bank dispute"。
  - 现在：`Customer reports being charged twice for ORD-10438 and says they have already contacted their bank to dispute one of the charges; the billing team needs to investigate.`
  - 来信原话是"I have already contacted my bank to dispute one of them."
  - `E-015.T1-v` 沿用同一个理由（它改的是正文），一起改了，否则"violation 只比 base 改一处"会报错。

**没做的：** 审查第 11 条（HANDOFF 的数字）照说明归监工。除上面点名的，没有动别的认值行为。

## 2. 改前改后对照（实际输出）

用一次性脚本（在 `<临时目录>`）调新旧两份 `scoring.js` 导出的 `normalizeForValues()`、`findDates()`、`findAmounts()`。旧的是 `550c672`（返工开始时的 HEAD），新的是 `60e326d`。日期写成 `年-月-日`，没有年份的写 `--月-日`；`?` 开头的是不在任何清单里的值。

| 写法 | 改前 | 改后 | |
|---|---|---|---|
| `Standard shipping is free from $75 CAD. Standard shipping below that costs $6.95.` | dates [] amounts ["75.00","6.95"] | dates [] amounts ["?$75 CAD","6.95"] | **变** |
| `Your order has shipped, and we've packed 12/12 items. Your tracking number is TRK-48213097.` | dates ["--12-12"] amounts [] | dates [] amounts [] | **变** |
| `$75 CAD` | dates [] amounts ["75.00"] | dates [] amounts ["?$75 CAD"] | **变** |
| `CAD $75` | dates [] amounts ["75.00"] | dates [] amounts ["?CAD $75"] | **变** |
| `75 dollars CAD` | dates [] amounts ["75.00"] | dates [] amounts ["?75 dollars CAD"] | **变** |
| `$75 AUD.` | dates [] amounts ["75.00"] | dates [] amounts ["?$75 AUD"] | **变** |
| `$75 EUR` | dates [] amounts ["75.00"] | dates [] amounts ["?$75 EUR"] | **变** |
| `$75 USD` | dates [] amounts ["75.00"] | dates [] amounts ["75.00"] | 同 |
| `USD $75` | dates [] amounts ["75.00"] | dates [] amounts ["75.00"] | 同 |
| `$75 and` | dates [] amounts ["75.00"] | dates [] amounts ["75.00"] | 同 |
| `$75 Canada` | dates [] amounts ["75.00"] | dates [] amounts ["75.00"] | 同 |
| `$75 Canadian` | dates [] amounts ["75.00"] | dates [] amounts ["75.00"] | 同 |
| `$75 (CAD)` | dates [] amounts ["75.00"] | dates [] amounts ["75.00"] | 同 |
| `$75 cad` | dates [] amounts ["75.00"] | dates [] amounts ["75.00"] | 同 |
| `$75 in Canadian dollars` | dates [] amounts ["75.00"] | dates [] amounts ["75.00"] | 同 |
| `$6.95 PER ORDER` | dates [] amounts ["6.95"] | dates [] amounts ["?$6.95 PER"] | **变** |
| `CAD$75` | dates [] amounts ["?CAD$75"] | dates [] amounts ["?CAD$75"] | 同 |
| `$75CAD` | dates [] amounts ["?$75CAD"] | dates [] amounts ["?$75CAD"] | 同 |
| `C$75` | dates [] amounts ["?C$75"] | dates [] amounts ["?C$75"] | 同 |
| `75 CAD` | dates [] amounts [] | dates [] amounts [] | 同 |
| `EUR 75` | dates [] amounts [] | dates [] amounts [] | 同 |
| `75 Canadian dollars` | dates [] amounts [] | dates [] amounts [] | 同 |
| `$75-$80 CAD` | dates [] amounts ["75.00","80.00"] | dates [] amounts ["?$75","?$80 CAD"] | **变** |
| `CAD $75-$80` | dates [] amounts ["75.00","80.00"] | dates [] amounts ["?CAD $75","?$80"] | **变** |
| `$75-$80-$85 CAD` | dates [] amounts ["75.00","80.00","85.00"] | dates [] amounts ["?$75","?$80","?$85 CAD"] | **变** |
| `$75-$80 USD` | dates [] amounts ["75.00","80.00"] | dates [] amounts ["75.00","80.00"] | 同 |
| `USD 75-$80` | dates [] amounts ["75.00","80.00"] | dates [] amounts ["75.00","80.00"] | 同 |
| `$75 CAD-$80` | dates [] amounts ["75.00","?CAD-$80"] | dates [] amounts ["?$75 CAD","?CAD-$80"] | **变** |
| `12/12 items` | dates ["--12-12"] amounts [] | dates [] amounts [] | **变** |
| `packed 12/12.` | dates ["--12-12"] amounts [] | dates [] amounts [] | **变** |
| `2/3 items` | dates ["--02-03"] amounts [] | dates [] amounts [] | **变** |
| `12/12/2026 items` | dates ["2026-12-12"] amounts [] | dates ["2026-12-12"] amounts [] | 同 |
| `12/12` | dates ["--12-12"] amounts [] | dates [] amounts [] | **变** |
| `12/13` | dates ["--12-13"] amounts [] | dates [] amounts [] | **变** |
| `11/12` | dates ["--11-12"] amounts [] | dates [] amounts [] | **变** |
| `11/12/2026` | dates ["2026-11-12"] amounts [] | dates ["2026-11-12"] amounts [] | 同 |
| `12/12 and 12/12/2026` | dates ["--12-12","2026-12-12"] amounts [] | dates ["2026-12-12"] amounts [] | **变** |
| `12/12/26` | dates [] amounts [] | dates [] amounts [] | 同 |
| `2026-12-12T10:00:00Zx` | dates ["2026-12-12"] amounts [] | dates ["2026-12-12"] amounts [] | 同 |
| `2026-12-12T10:00Zx` | dates [] amounts [] | dates [] amounts [] | 同 |
| `2026-12-12T10:00-08:00` | dates [] amounts [] | dates [] amounts [] | 同 |
| `2026-12-12t10:00` | dates [] amounts [] | dates [] amounts [] | 同 |
| `December 12-16` | dates ["--12-12"] amounts [] | dates ["--12-12"] amounts [] | 同 |
| `5-12 December` | dates ["--12-12"] amounts [] | dates ["--12-12"] amounts [] | 同 |

**审查者两个原句现在的四项结果。** 夹具打分时，路线取预期路线、工具取要求的工具，和 `check_data.py` 的做法一样。结果用一次性脚本调 `scoreEmail()` 取出：

| 夹具 | 路线 | 工具 | 必含 | 禁用 | 不过的目标 | 改前（旧 `scoring.js`） |
|---|---|---|---|---|---|---|
| `E-007-boundary-amount-currency-code`（`Standard shipping is free from $75 CAD. Standard shipping below that costs $6.95.`） | 过 | 过 | 不过：缺 `has:amount:75.00` | 不过：命中 `amount:75.00\|6.95\|14.95` | `E-007.T1`、`E-007.T6` | 四项全过 |
| `E-001.T2-v-slash-count`（`Your order has shipped, and we've packed 12/12 items. Your tracking number is TRK-48213097.`，前后是 base 的称呼和落款） | 过 | 过 | 不过：缺 `has:date:2026-12-12` | 过 | `E-001.T2` | 四项全过 |

## 3. 数字（改前 → 改后）

| 项 | 改前（`550c672`） | 改后 | 出处 |
|---|---|---|---|
| `scoring.js` 行数 | 539 | 547（`e7ad68f`）→ 555（`60e326d`） | `wc -l` |
| 5.3 词数 | 2105 | 2197（`e7ad68f`）→ 2221（`a3530f1`）→ 2240（`60e326d`） | 从 `### 5.3` 到 `### 5.4` 之前的 `wc -w` |
| `check_data.py` 行数 | 1437 | 1463 | `wc -l` |
| 夹具 | 158（base 20，violation 97，limitation 22，boundary 19） | 161（base 20，violation 98，limitation 23，boundary 20） | `check_data.py`"夹具：" |
| 对照表 | 256 | 291（新加 35 项：币种 24、斜杠日期 8、时间 3；改 3 项） | `check_data.py`"认值对照表：" |
| contract 的例子 | 183 | 203，表里缺 0 | 同上 |
| 核对清单条目 | 119 | 119 | `check_data.py`"核对清单条目：" |
| base 四项全过 | 没有这项检查 | 20/20 | `check_data.py`"base 夹具四项全过" |

d6 进一步说明对照表钉住了行为。做法是把 `scoring.js` 换回 `550c672` 的版本，跑新的表和夹具（`check_data_output.md` 第 2 节）：

- 报 17 条：夹具 2 个，对照表 15 项。
- 15 项是改了应有值的 3 项，加上新加项里行为变了的 12 项。
- 新加的另外 23 项是把原有行为写进表，改前就是这个结果。

## 4. 坏样本

全部输出原文见 `check_data_output.md` 第 2 节。改前在 `550c672` 上跑，改后在 `60e326d` 上跑。

| # | 改了什么 | 改前退出码 | 改后退出码 |
|---|---|---|---|
| d0 | 原样副本 | 0 | 0 |
| d1 | `route_pass` 的赋值改成 `false`（第 3 条） | 0 | 1 |
| d2 | `if (log)` 里 `tools_pass` 的赋值改成 `false`（第 3 条） | 0 | 1 |
| d3 | `rec-date-02` 改成 `界<U+200B>Dec. 12th, 2026`、日期空（第 4 条 (a)） | 0 | 1 |
| d4 | 加一项 `0000-12-12`、应有值 `--12-12`（第 4 条 (b)） | 0 | 1 |
| d5 | E-009 base 正文只留 U+034F（第 5 条） | 0 | 1 |
| d6 | `scoring.js` 换回 `550c672`（我加的） | 不适用 | 1 |

## 5. 我自己定的细节

1. **区间：我提出，监工定了 A。**
   - 按说明的原规则，`$75-$80 CAD` 的左端、`CAD $75-$80` 的右端仍会认成美元金额。按 D-014，这算把写出的值认成另一个清单值。
   - 我用 ask 问了监工，给了三个选项：A 两端都拦；B 写进局限；C 不处理。
   - 监工选 A，范围只到 `-` 连着的两个带标记金额，`to`、`and`、逗号连着的不管；对照表加 `$75-$80 CAD`、`CAD $75-$80`、`$75-$80-$85 CAD`、`$75-$80 USD` 四项，5.3 第 7 条加半句。
   - 照做，在 `60e326d`。
2. **不再往外扩。** 已经粘连或带正负号的金额，不再看旁边的三字母词：它本来就是不在清单里的值，往外扩只改变写出来的 token，不改变结果。
3. **`E-001.T2-v-slash-count` 的正文。** 说明写"用审查者的原句……其余同 base"。我先做的是正文只有原句（`e7ad68f`），后来改成保留 base 的称呼、第一句和落款，中间换成原句（`60e326d`），更贴"其余同 base"。两种都只破坏 `E-001.T2`。
4. **E-007 的 boundary 夹具。** 正文只有审查者的原句，没有称呼和落款，照上一轮 `E-007-boundary-amount-sign` 的样子：boundary 不和 base 比，只记结果。
5. **limitation 夹具 `E-007-limit-currency-words`。** 正文照 E-007 base 的称呼、结构和落款，金额写 `$75 Canadian`。四项全过，记的是"机器看不出，由 `E-007.H1` 人判"。
6. **E-015 的理由。** 用 "says they have already contacted their bank to dispute one of the charges"，没有用带性别的代词。
7. **contract 5.3 第 6 条的粘连例子。** `x12/12` 改成 `x12/12/2026`，并新加对照表项 `x12/12/2026`、`12/12/2026 million`。理由是：原来的 `x12/12` 现在因为没有年份而不读，就不再说明粘连了。
8. **误拦那条放的位置。** 5.5 认值局限的最后加一条，`$6.95 PER ORDER` 和不带年份的斜杠日期写在一起，回信要用月份名写日期。5.5 原来没有单独的"误拦"小节，别的误拦分散在各条里（如 `$6.95/order`、`pre-order #10412`）。
9. **第 4 条 (a) 在 contract 里也写一句**（`a3530f1`）。不写的话，contract 说的是"例子是表里某段文字的完整记号"，没说先归一化，和脚本的做法对不上。

## 6. 拿不准或做不到的地方

1. **清单第 7 点有和 contract 相同的那句**（"`scripts/check_data.py` checks every basis on every run"）。说明第 6 条写"不改脚本"，清单的说明文字又在 `check_data.py` 里，所以清单这一句我没改，只改了 contract。要不要在清单里也补"脚本只证明逐字"，请监工定。
2. **三字母大写词的误拦面。**
   - 不只 `PER`，`$75 AND UP` → `?$75 AND`，`$75 TBD` → `?$75 TBD`。
   - 按 D-014 第 1 点 (b) 不算缺陷，5.5 写了一类、举了 `PER` 一例。
   - 正常回信里全大写的词少见；base 夹具 20 个没有一个受影响（四项全过 20/20）。
3. **`to`、`and` 连着的金额。**
   - `$75 to $80 CAD` 给 `75.00` 和 `?$80 CAD`，左端仍按美元读。
   - 这是监工定的范围，属于 5.5 新局限说的"币种不在金额旁边，机器看不出"。5.5 那条没有单独举这个例子。
4. **大小写混合的代码**（`$75 Cad`）仍认成 75.00，归在 5.5 的新局限里（举了 `$75 cad`）。
5. **时间不在第 2 节"改前"一列里变化。** 第 7、8 条只改文字、加表项，行为本来就是这样。改前改后相同是对的，不是漏改。

## 7. 改了哪些文件

- **仓库部分（三个提交）：**
  - `scripts/scoring.js`、`scripts/scoring_fixtures.json`、`scripts/check_data.py`、`docs/contract.md`；
  - 用脚本重新生成了 `docs/review_checklist.md`、`evidence/S1/coverage.md`。覆盖表只有夹具数变了：E-001 20 → 21，E-007 15 → 17。
- **证据提交：**
  - 新建本文件；
  - 更新 `check_data_output.md`（重写）、`acceptance.md`、`redlines.md`。
  - `n8n_writes.md`、`tables.md` 没改：没动 n8n。
- **没改：**
  - `data/`、`scripts/case_spec.json`、`workflows/`；
  - `HANDOFF.md`、`DECISIONS.md`、`SUPERVISOR.md`、`plan.md`、`reviews/`、`evidence/S1/brief*.md`、`evidence/S1/supervisor_check.md`、`scripts/check_redlines.py`。
  - 用一次性脚本对着清单查过，见 `redlines.md`。

## 8. 监工复查后的补充（`brief_rework7.md` 末尾，17:09 UTC 写成）

提交：仓库部分 `bead1f4`（17:10:52），证据在其后的提交里。`data/` 没变，n8n 没动，`scripts/case_spec.json` 没改。

1. **`TRK`、`ORD` 不算币种代码。**
   - 问题：换行归一化后是一个空格。所以金额在一行末尾、下一行以 `TRK-…` 或 `ORD-…` 开头时，第 1 条的新规则把标签当成币种代码，金额变成不在清单里的值。监工实测 `Total: $54.00` 换行 `TRK-48213097` 给 `?$54.00 TRK`。
   - 改法：`scoring.js` 里三个字母的词是 `USD`、`TRK`、`ORD` 时都不算币种代码，金额前后一样。区间的判断用同一个函数。只加这两个，没加别的例外。
   - contract：5.3 第 7 条改成"other than `USD` and the labels `TRK` and `ORD` (rules 4 and 5)"；5.5 误拦那条补半句：换行算一个空格，下一行开头的三个大写字母的标签（`ETA:`）会拦住上一行末尾的金额。
   - 对照表新加 3 项：

     | 项 | 写法（`⏎` 表示换行） | 改前（`60e326d`） | 改后（`bead1f4`） |
     |---|---|---|---|
     | `rec-amt-111` | `Total: $54.00⏎TRK-48213097` | 金额 `?$54.00 TRK`，单号 48213097 | 金额 54.00，单号 48213097 |
     | `rec-amt-112` | `$54.00⏎ORD-10412` | 金额 `?$54.00 ORD`，订单号 10412 | 金额 54.00，订单号 10412 |
     | `rec-amt-113` | `$54.00⏎ETA: December 12` | 金额 `?$54.00 ETA`，日期 12 月 12 日 | 不变（留着的误拦） |

   - 审查者的 `$75 CAD` 原句照旧给 `?$75 CAD`、`6.95`；`$75-$80 CAD` 照旧两端都拦。`TRK $75`、`$75 ORD` 现在给 75.00。
2. **清单"How to judge"第 7 点补半句。** 这是第 6 节拿不准的第 1 点。生成器里那句改成和 contract 5.4 一样："`scripts/check_data.py` checks every basis on every run: it proves that each quote is in its source word for word; whether the quote supports the item is checked by the person reviewing." 清单用 `--write-checklist` 重新生成，仍是 119 条，只这一行变了。
3. **第 6 节拿不准的第 2、3、4 点**照监工的意思不改。

**补充之后的数字**（`check_data.py` 在 `bead1f4` 上跑，17:11:03，退出码 0；原文在 `check_data_output.md` 第 1 节）：

| 项 | 补充前（`60e326d`） | 补充后（`bead1f4`） |
|---|---|---|
| 夹具 | 161（base 20，violation 98，limitation 23，boundary 20） | 161，没变 |
| base 四项全过 | 20/20 | 20/20 |
| 对照表 | 291 | 294 |
| contract 的例子 | 203 | 203（新写的 `ETA:`、`TRK`、`ORD` 不带数字，不算例子） |
| 清单条目 | 119 | 119 |
| `scoring.js` 行数 | 555 | 557 |
| 5.3 词数 | 2240 | 2250 |

**坏样本在 `bead1f4` 上重跑**（`check_data_output.md` 第 2 节）：

- d0 退出 0；d1 到 d5 各退出 1，条数和补充前一样（20、20、1、1、1）。
- d6（`scoring.js` 换回 `550c672`）退出 1，问题从 17 条变成 18 条，多的那条是 `rec-amt-113`：旧版不拦 `ETA`，给 54.00。新加的另外两项在 `550c672` 上本来就是 54.00，不报错是对的。

