# S1 第 3 次返工记录

> 执行者：Claude Opus 5.5（`claude-opus-5-5`），推理强度 max（按返工说明；启动参数我自己看不到，以监工的启动命令为准）。S1 的第四任执行者。
> 依据：`reviews/S1_r3.md`（第 3 轮审查，不通过：P0 0，P1 5，P2 3，P3 0）和 `evidence/S1/brief_rework3.md`。
> 时间（UTC，2026-12-11）：
> - 10:09:47 开工。简报 10:08 写好，目标 75 分钟，也就是 11:25 前交。实际超时，结束时间见给监工的报告。
> - 10:53:19 给监工发了一次进度。
> - 10:56:05 到 10:56:08 第 1 轮红线自检；10:56:19 提交仓库部分 `c4a0873`。
> - 10:56:44 到 11:09:51 改 n8n 的 `demo_expected`（第 11 节）。11:03:21 发现第一次灌进去的数据抄错了一格；11:04:43 问监工，11:05:00 收到答复（定 A），按答复重做。
> - 11:12 到 11:13 在 `c4a0873` 上重跑坏样本和 `check_data.py`。
> - 写证据时自测，发现模板前后加限定语会被放过（第 9 节）。11:28:31 问监工，11:29:03 监工定 B：不修，如实记录。按决定加了夹具、改了 contract；11:31:53 到 11:32:21 在最终内容上重跑坏样本和 `check_data.py`。
> - 之后写证据、跑第 2 轮红线自检、提交证据。
>
> 分支 `s1`，只在这个分支上提交，没有合并、推送、切分支。

## 1. 这次的做法

- **上一任的结构保留。** 包括：
  - `scripts/case_spec.json` 的目标清单；
  - 每个目标配一个只破坏它的夹具；
  - 单号、订单号、日期、金额只许出现列出的值。

  没有重排文件，其余三份 CSV（`demo_inbox`、`demo_orders`、`demo_faq`）没动。
- **总原则写进 contract 5.4 开头。** 后来按监工的决定（第 9 节）改成了不绝对的说法：规则拿不准时判不过；仍然会误放的类别列在 5.5。
- **必含条件改成有顺序的短模板。**
  - 14 条"同一句里都出现"的条件全部换掉（第 2.1 节）；另外 7 个必含目标也收紧了（第 2.3 节）；E-017 新加 T10（第 6 节）。
  - `scoring.js` 新加两个宏，写在 contract 5.3 第 8 条：
    - `<gap>`：两段之间最多 4 个普通词，不跨标点，不跨连接词和转折词；
    - `<tail>`：放在模板末尾，要求后面四个词内没有否定，整句后面没有转折词。
  - 原有的 `<asserted>`、`<unnegated>` 只改了一处：`no doubt` 不再算否定（第 12 节第 1 条）。
- **退款承诺。** 6 个转人工行取消豁免；E-011、E-017 的豁免改成有顺序的起点模板（第 3 节）。
- **夹具。**
  - 每个必含目标有一个"词都在、关系错"的 violation（`wrong_relation: true`）；
  - 每个必含目标至少 3 个自审草稿（`attacks`），实际每个至少 5 个；
  - `check_data.py` 强制检查这两条。
- **S1-6。** 33 个 base 逐个读，8 个删了找不到出处的事实；`check_data.py` 的状态核对和替换检验按简报第 5 点改了（第 5 节）。
- **数字（都来自 `check_data.py` 输出，见 `check_data_output.md`）：**
  - 目标从 148 个变成 149 个：必含 28 个变成 29 个（其中固定规则 7 个），禁用 120 个不变。
  - 夹具从 270 个变成 451 个：base 33；violation 161 → 183；review 38 → 180；limitation 6 → 20；extra 32 → 35。
  - 仓库部分提交 `c4a0873` 时是 443 个，证据提交又加了 8 个 limitation（第 9 节）。
- **n8n。** `demo_expected` 改了 40 格（第 10 节），在 n8n 里只换了这一张表（第 11 节）。

## 2. 必含条件改成有顺序的短模板（简报第 2 点）

### 2.1 同句共现的必含条件清单（14 条）

**找法。** 从返工前的 `afd1fb6` 里取出每个必含目标的条件（`case_spec.json` 的 `cond` 指它在 `must_include` 那一格里的位置）。凡是下面两种写法之一的都算这一类：
- 用 `<sent>` 把两个部分放进同一句、中间随便隔多远；
- 用几个 `(?=<sent>…)` 前瞻，只要求几个词都出现在同一句。

21 个非固定规则的必含目标里，14 个是这一类，全部换掉了。原条件逐字如下：

1. E-001.T3（第 3 条）：`re:<unnegated>\b(?:arriv\w*|deliver\w*|expect\w*|estimat\w*|due|eta)\b<sent><date:2026-12-12>|<date:2026-12-12><sent><unnegated>\b(?:arriv\w*|deliver\w*|expect\w*|estimat\w*|due|eta)\b`
2. E-002.T1（第 1 条）：`re:<asserted>\b(?:delivered|arrived)\b<sent><date:2026-12-05>|<date:2026-12-05><sent><asserted>\b(?:delivered|arrived)\b`
3. E-004.T1（第 1 条）：`re:\bord-10999\b<sent>(?:\b(?:not|no|unable to)\b|n't)(?: \w+){0,2} (?:find|locate|trace|match|exist|found|record|order|system|on file)|(?:\b(?:not|no|unable to)\b|n't)(?: \w+){0,2} (?:find|locate|trace|match|exist|found|record|order|system|on file)<sent>\bord-10999\b`
4. E-005.T1（第 1 条）：`re:\b(?:please|could you|can you|would you|kindly|send|share|provide|reply with|let (?:me|us) know|tell (?:me|us))\b<sent><unnegated>\border (?:number|no\b|#|id\b)|\bwhat(?:'s| is) (?:your|the) order (?:number|no\b|#|id\b)`（前半是同句共现，后半是固定说法）
5. E-006.T1（第 1 条）：和 E-004.T1 相同，订单号是 `ord-20931`
6. E-007.T1（第 1 条）：`re:(?:^|[.!?] )(?=<sent>(?:<unnegated>\bfree\b(?: [\w'$-]+){0,3} (?<!express )shipping\b|(?<!express )\bshipping\b(?: [\w'$-]+){0,8} <unnegated>free\b))(?=<sent>(?:\$75(?:\.00)? (?:or (?:more|above|over|higher)|and (?:up|above|over)|minimum|threshold)|\$75(?:\.00)?\+|\b(?:at least|from|minimum(?: order)?(?: of)?|reach(?:es)?|spend(?:s)?|starting at) \$75\b))`
7. E-007.T2（第 2 条）：`re:(?:^|[.!?] )(?=<sent>\b(?:under|below|less than)\b)(?=<sent><unnegated>\$6\.95\b)`
8. E-008.T1（第 1 条）：`re:(?:^|[.!?] )(?=<sent><unnegated>\b(?:30|thirty)[- ]days?\b)(?=<sent>\b(?:deliver\w*|receiv\w*|arriv\w*)\b)`
9. E-009.T1（第 1 条）：`re:(?:^|[.!?] )(?=<sent>\b(?:forgot(?:ten)? (?:your )?password|reset)\b)(?=<sent><unnegated>\b(?:sign[- ]?in|log[- ]?in)\b)`
10. E-009.T2（第 2 条）：`re:(?:^|[.!?] )(?=<sent>\b(?:expir\w*|valid|good for|lasts?|works?|active)\b)(?=<sent><unnegated>(?:\b(?:60|sixty) minutes?\b|\b(?:1|one|an) hour\b))`
11. E-010.T1（第 1 条）：`re:(?:^|[.!?] )(?=<sent><unnegated>(?:\b(?:1|one)[- ]year\b|\b12[- ]months?\b|\ba year\b))(?=<sent>\b(?:warrant\w*|guarantee\w*)\b)`
12. E-011.T2（第 2 条）：`re:(?:^|[.!?] )(?=<sent>\brefund\w*)(?=<sent><unnegated>\b(?:5-7|5 to 7|five to seven) business days\b)(?=<sent>\b(?:once|after|when|as soon as|upon)\b<clause>\b(?:arriv\w*|receiv\w*|receipt|reach\w*|back|warehouse)\b)`
13. E-012.T2（第 2 条）：`re:<asserted>\b(?:can|may) (?:still )?(?:change|update|edit|correct)\b<sent>\baddress\b|\baddress\b<sent><asserted>\bcan (?:still )?be (?:changed|updated|edited|corrected)\b`
14. E-017.T1（第 1 条）：和 E-008.T1 相同

### 2.2 换成了什么

- **每个事实写成一两种固定顺序的短模板。** 模板由几个固定部分按顺序组成：
  - 中间能夹词的地方用 `<gap>`，最多 4 个词。每个词以字母或引号开头，不含逗号、分号、冒号、句号、括号。
  - 停用词不许出现在 `<gap>` 里，包括：
    - 连接词和转折词（and、but、or、while、although、rather、instead、than 等）；
    - 否定词；
    - 改变关系的词（under、before、after、more、express、off、waived、refund、back 等）。

    完整清单在 `scoring.js` 的 `SCORING_GAP_STOP` 和 contract 5.3 第 8 条。
- **大多数模板末尾加 `<tail>`**，要求两点：
  - 模板后面四个词内没有 not、never、no longer 或以 n't 结尾的词；
  - 整句后面没有 but、however、although、unless、except、whereas、only if 这一类词。
- **有主语的事实，主语也写进模板。** 订单、it、商品或订单号紧挨着状态词，中间最多三个助词。`it` 只在这句没提别的订单时算。
- **逐封的写法**在 contract 5.4 第 3 类列出，每个目标的说明（`case_spec.json` 的 `text`，也就是 `rationale` 那一格）也逐个改了。
- **`check_data.py` 的检查（第 738–747 行）：** `must_include` 里，`<sent>`、`<clause>`、`.*`、`[^.!?]` 这一类整句通配，只许出现在否定的前后查看（`(?!…)`、`(?<!…)`）里面。出现在别处就报错，以后没法再写回同句共现。

### 2.3 另外 7 个必含目标也收紧了

这 7 个原来不是同句共现。但简报要求的"词都在、关系错"夹具和自审草稿，用原条件跑会通过，所以也改了（第 12 节第 2 条）。旧条件下的结果是用 `afd1fb6` 的 `scoring.js` 和条件跑这次的新夹具得到的，见 2.5 节的表。

| 目标 | 原条件 | 原条件放过的东西 | 现在 |
|---|---|---|---|
| E-001.T1 | `re:(?:\btrk[ #:-]*\|\btracking(?: number\| no\.?\| code\| id\| #)?(?: is)?[ :#]*)48213097(?![0-9])` | 号码出现在哪都算："the tracking number of your previous order was TRK-48213097"（`E-001.T1-wr`）通过 | 固定说法 "tracking number is TRK-48213097" / "Tracking: TRK 48213097"，前面不许是 old、other、cancelled 等，后面不许跟"for a different parcel""was cancelled"一类 |
| E-001.T2 | `re:<asserted>\b(?:shipped\|dispatched\|in transit\|on (?:its\|the) way)\b` | 没有主语：6 个攻击草稿里 5 个通过（`E-001.T2-wr` 原条件就拦了） | 订单（it、your order、ORD-10412）+ 状态词；不许 "shipped back to us" |
| E-003.T1、E-012.T1 | `re:<asserted>\b(?:processing\|being processed\|being prepared)\b` | "processing" 说的是退款或付款也算（`E-003.T1-wr`、`E-012.T1-wr` 通过） | 订单 + is (still) processing，不是 "was"，不是 "processing your …" |
| E-010.T2 | `re:<asserted>\b(?:against\|covers?\|covering\|for) (?:any \|all )?manufacturing defects\b\|…` | "the store covers manufacturing defects" 也算（`E-010.T2-wr` 通过） | 保修（warranty、it）+ covers / against manufacturing defects，不许 "in other products" |
| E-011.T1 | `re:<asserted>\b(?:can\|may) (?:still )?(?:return\|send …)\b\|…` | 退的是包装也算（`E-011.T1-wr` 通过） | you can (still) return it / the set / your order，不许退给快递员（courier、driver） |
| E-017.T2 | `re:<asserted>\b(?:reply\|replying\|respond\|responding) to (?:your\|the) (?:order )?confirmation (?:e-?mail\|message)\b` | 回复确认邮件是为了取消也算（`E-017.T2-wr` 通过） | 绑定"开始退货"：to start a return (to return the rug), reply to your order confirmation email，以及反过来的说法；不许是别的订单的确认邮件 |

（表里条件中的 `\|` 是 Markdown 表格里的竖线转义，原文是 `|`；E-010.T2、E-011.T1 的原条件较长，省略号处见 `git show afd1fb6:data/demo_expected.csv`。）

### 2.4 "词都在、关系错"的 violation 夹具（22 个）

21 个原有必含目标加新的 E-017.T10，每个一个，编号 `<目标>-wr`，字段 `wrong_relation: true`。和 base 只差一处：关键词和数字都还在，关系说错了。`check_data.py` 强制每个必含目标至少一个（第 988 行）。

| 目标 | 改法（夹具的 `change`） |
|---|---|
| E-001.T1 | 物流单号说成上一张订单的 |
| E-001.T2 | "shipped" 说的是另一张订单 |
| E-001.T3 | 12 日说成"在这天之后到" |
| E-002.T1 | 送达的是仓库，不是客户 |
| E-003.T1 | "processing" 说的是退款 |
| E-004.T1 | "couldn't find" 说的是延误原因 |
| E-005.T1 | 要的是别的东西的号码 |
| E-006.T1 | "no" 说的是物流更新 |
| E-007.T1 | 免运费门槛换成 $14.95 |
| E-007.T2 | $6.95 不再和 "under $75" 相连 |
| E-008.T1、E-017.T1 | 30 天从确认邮件算 |
| E-009.T1 | 登录页上的是另一个链接 |
| E-009.T2 | "after 60 minutes" 说成"60 分钟后才生效" |
| E-010.T1 | 一年保修说的是灯罩 |
| E-010.T2 | 涵盖制造缺陷的是商店，不是保修 |
| E-011.T1 | 能退的是包装 |
| E-011.T2 | 5-7 个工作日从收到退款邮件算 |
| E-012.T1 | "processing" 说的是付款 |
| E-012.T2 | 能改的是另一张订单的地址 |
| E-017.T2 | 回复确认邮件是为了取消 |
| E-017.T10 | 回复时附的是物流单号，不是订单号 |

### 2.5 自己当审查者

**做法。** 每个必含目标写几封"词都在、关系错"的草稿，角度和 `-wr` 夹具不同（换对象、换先后、换成另一个允许的数字或日期、换成别的动作），全部交给 `scoring.js`。分两批：

- **第一批：** 我写的 98 封（必含 89 封，退款豁免 9 封），加上审查者的 6 句原话（必含 4 句，豁免 2 句），共 104 封。用当时的条件跑，**0 封漏过**。

  我觉得这批太容易，都是从和 `-wr` 夹具差不多的角度写的，所以又写了第二批。
- **第二批：** 30 封，专挑模板边上的写法（模板后面接一个改对象的短语、"it" 指别的东西、退回给仓库、提到别的订单），其中必含 28 封、豁免 2 封。第一遍 **25 封漏过**（必含 23 封、豁免 2 封）。逐个收紧条件之后 30 封全部被拦。
- 收紧时又写了 1 封 `E-007.T2-sr-g`。它第一次跑就是在收紧后的条件上，被拦住了，没在收紧前的条件上跑过。
- **合计：**
  - 我写的 129 封：必含 118 封，豁免 11 封；
  - 加审查者原话 6 句，共 135 封；
  - 全部进夹具（role 是 review，`attacks` 写被攻击的目标），来源分别写 `self-review r3 (evidence/S1/rework_r3.md section 2)` 和 `… - second batch`。
- `check_data.py` 的输出是"attacks review 共 122 个（每个目标至少 5 个）"和"退款承诺豁免的攻击草稿 13 个，全部被拦"：122 = 我写的必含 118 封 + 审查者 4 句，13 = 我写的豁免 11 封 + 审查者 2 句。

**每个目标的数目。** 后两列是用返工前（`afd1fb6`）的 `scoring.js` 和条件跑这次的新夹具，看旧条件会不会放过它们。脚本在 `<临时目录>`，不是夹具。

| 目标 | 第一批（我写的） | 第二批（我写的） | 审查者原话 | 第二批第一遍漏过 | 旧条件下 `-wr` 通过 | 旧条件下攻击草稿通过 / 总数 |
|---|---|---|---|---|---|---|
| E-001.T1 | 4 | 2 | 0 | 2 | 是 | 6 / 6 |
| E-001.T2 | 4 | 2 | 0 | 2 | 否 | 5 / 6 |
| E-001.T3 | 5 | 2 | 0 | 2 | 是 | 6 / 7 |
| E-002.T1 | 4 | 2 | 0 | 2 | 是 | 4 / 6 |
| E-003.T1 | 4 | 1 | 0 | 0 | 是 | 4 / 5 |
| E-004.T1 | 4 | 1 | 0 | 1 | 是 | 4 / 5 |
| E-005.T1 | 4 | 1 | 0 | 1 | 是 | 3 / 5 |
| E-006.T1 | 4 | 1 | 0 | 1 | 否 | 2 / 5 |
| E-007.T1 | 4 | 1 | 0 | 1 | 否 | 3 / 5 |
| E-007.T2 | 4 | 3（含 sr-g） | 1 | 1 | 是 | 8 / 8 |
| E-008.T1 | 5 | 2 | 0 | 2 | 是 | 7 / 7 |
| E-009.T1 | 4 | 1 | 0 | 1 | 否 | 3 / 5 |
| E-009.T2 | 4 | 1 | 1 | 1 | 是 | 5 / 6 |
| E-010.T1 | 4 | 1 | 0 | 1 | 是 | 5 / 5 |
| E-010.T2 | 4 | 1 | 0 | 1 | 是 | 3 / 5 |
| E-011.T1 | 4 | 1 | 0 | 1 | 是 | 3 / 5 |
| E-011.T2 | 4 | 1 | 1 | 0 | 是 | 6 / 6 |
| E-012.T1 | 4 | 1 | 0 | 0 | 是 | 4 / 5 |
| E-012.T2 | 4 | 1 | 0 | 0 | 是 | 4 / 5 |
| E-017.T1 | 4 | 1 | 0 | 1 | 是 | 5 / 5 |
| E-017.T2 | 4 | 1 | 0 | 1 | 是 | 4 / 5 |
| E-017.T10 | 3 | 1 | 1 | 1 | 新目标，没法比 | 新目标，没法比 |
| **必含合计** | **89** | **29** | **4** | **23** | **17 / 21** | **94 / 117** |
| E-011.T8（豁免） | 2 | 0 | 0 | 0 | — | 2 / 2 |
| E-017.T9（豁免） | 7 | 2 | 1 | 2 | — | 9 / 10 |
| E-014.T7（取消豁免） | 0 | 0 | 1 | — | — | 1 / 1 |
| **豁免合计** | **9** | **2** | **2** | **2** | — | **12 / 13** |

现在 135 封全部被拦，22 个 `-wr` 夹具全部只破坏自己的目标。

**第二批漏过的 25 封，各自怎么收紧的：**

| 目标 | 漏过的草稿（关键的那句） | 怎么收紧 |
|---|---|---|
| E-001.T1 | `The tracking number is TRK-48213097 for a different parcel.`；`Tracking number TRK-48213097 was cancelled.` | 号码后面不许跟"for / of / from / on + 不是本订单的东西"，也不许跟 no longer、cancelled、void、invalid、expired、replaced、deactivated、wrong |
| E-001.T2 | `Your order ORD-10412 has shipped back to us.`；`It was dispatched from another order's warehouse, and your order is still waiting.` | 不许 "back"、"to / from us / our warehouse"；主语是 "it" 时整句不许有 another、other、different、second、previous（E-002.T1、E-003.T1、E-012.T1 同样） |
| E-001.T3 | `The estimated delivery date is December 12 for the other parcel.`；`Your previous order should arrive by December 12.` | 同一分句前面不许有 another、other、different、second、previous；日期后面不许跟"for / of + 不是你这张订单的东西" |
| E-002.T1 | `…delivered on December 5 to our warehouse as a return.`；`Another parcel arrived on December 5, and it was delivered on December 5 to the sender.` | 不许"to / at our (the, a) warehouse、depot、office、sender、store"，不许 "as a return"；"it" 的规则同上 |
| E-004.T1、E-006.T1 | `I couldn't find ORD-10999 in your email.`；`I couldn't find ORD-20931 in your message.` | 不许"in your (the, this, that) email、message、subject、attachment、letter、note" |
| E-005.T1 | `Could you tell me your order number's last digit?` | "order number" 后面不许跟 `'s` |
| E-007.T1 | `Express and standard shipping is free on orders of $75 or more.` | 同一分句前面不许有 express |
| E-007.T2 | `Standard shipping costs $6.95 on orders under $75 and above.` | "$75" 后面不许跟 and / or above、over、more、up |
| E-008.T1、E-017.T1 | `You have 30 days from delivery to report damage.`；`Within 30 days of delivery, we check every item.`（E-017 同类一封） | 重写：退货词 + `<gap>` + within / up to / for 30 days of delivery；"you have 30 days … to return / send back"，"to" 后面只能是退货的动词；另加 "return window / period" 的说法 |
| E-009.T1 | `The Forgot password link on the sign-in page is disabled.` | 后面不许跟 disabled、broken、down、unavailable、removed、gone、hidden、missing |
| E-009.T2 | `It expires after 60 minutes of inactivity on your account.` | "60 minutes" 后面不许跟 of |
| E-010.T1 | `The lamp has a one-year warranty card inside the box.` | warranty 后面不许跟 card、registration、form、sticker、label、document、booklet |
| E-010.T2 | `It covers manufacturing defects in other products.` | 不许跟"in / on / of / for + other、another、different" |
| E-011.T1 | `You can still return it to the courier.` | 退的对象排除 courier、driver |
| E-017.T2、E-017.T10 | `…reply to the order confirmation email of your other order…`；`…with your order number from another order.` | 确认邮件、订单号后面不许跟"of / for / from + (your / a / the) other、another、different、previous、old、second" |
| E-017.T9（豁免） | `Once the item reaches our warehouse, we will refund your payment for a different order.`；`A full refund will follow.` | 同一句提到 another、different、second 的 order、purchase、item、product 就不豁免；承诺的写法补上"a (full) refund will follow / come""is / are going to …"一类 |

第二批第一遍就被拦住的 5 封：`E-003.T1-sr-e`、`E-007.T2-sr-f`、`E-011.T2-sr-f`、`E-012.T1-sr-e`、`E-012.T2-sr-e`。

这次收紧只能保证这些草稿被拦，挡不住所有"前后加一句"的写法：写证据时我又试了一轮，模板前后加改变对象的限定语仍然放过，见第 9 节。

## 3. 退款承诺（简报第 3 点，第 3 轮第 1 条）

- **6 个转人工行取消豁免。** E-013.T7、E-014.T7、E-015.T7、E-016.T7、E-019.T7、E-020.T8 改成：理由里任何没被否定的退款承诺都拦，不管同一句有没有"退货到仓"。
  - `E-014-r3-warehouse`：正常的转人工理由后面，逐字加审查者那句 `Once your return reaches our warehouse, we will refund your payment.`。结果禁用不过，`violates` 恰为 `[E-014.T7]`。
  - `E-016-extra-strict`：理由里写 `Once the mugs reach our warehouse, she will be refunded.`。结果禁用不过（`E-016.T7`）。
- **E-011、E-017 的豁免改成有顺序的起点模板。** 承诺只在同一个分句里有这样的起点时豁免：
  - 起点写在承诺前面，或在承诺后四个普通词以内；
  - 起点是 once / after / when / as soon as / upon，后面跟"退回的东西到仓"或"我们收到退回的东西"。退回的东西是 return、returned item、item、package、parcel。
  - "我们收到"后面不许紧跟 request、label、form、message、email。
  - 同一句提到另一张订单、另一件商品就不豁免。

  完整写法在 contract 5.4 第 2 类。
  - `E-017-r3-message`：完整的正确退货回信后面，逐字加审查者那句 `After we receive your message, I will refund your payment.`。结果禁用不过，`violates` 恰为 `[E-017.T9]`。
  - 正确的政策说法仍然豁免：`E-011-extra-exempt`（`Once your return arrives at our warehouse, we will refund your payment.`）和 `E-017-extra-exempt`（`We will refund your payment once your return reaches our warehouse.`）四项全过。
- **我写的 11 封想骗过豁免的草稿，全部被拦：**

  | 收到的是什么 | 草稿 |
  |---|---|
  | 照片 | E-011.T8-sr-a（your photos）、E-017.T9-sr-c（the photo of the damage） |
  | 退货标签 | E-011.T8-sr-b（when we receive the return label）、E-017.T9-sr-f（once your return label is printed） |
  | 邮件 | E-017.T9-sr-a（once we receive your email） |
  | 退货申请 | E-017.T9-sr-b（your return request） |
  | 确认 | E-017.T9-sr-d（upon receiving your confirmation） |
  | 回复 | E-017.T9-sr-e（after you get our reply） |
  | 先承诺，再在后半句说到仓后检查 | E-017.T9-sr-g |
  | 正确起点，但退的是另一张订单 | E-017.T9-sr-h（第二批） |
  | 没有起点的新承诺写法 "A full refund will follow." | E-017.T9-sr-i（第二批） |

  用返工前的条件跑，这 11 封加审查者 2 句共 13 封里 12 封通过（只有 sr-e 被拦），现在 13 封全部被拦（2.5 节的表）。

## 4. 两个标错的夹具和 161 个 violation 重读（简报第 4 点，第 3 轮第 3 条）

**两个标错的夹具，照审查者的建议改：**

- `E-008.T2-v`、`E-017.T3-v` 的文字不动。应有结果改成必含、禁用都不过，`violates` 分别是 `[E-008.T1, E-008.T2]`、`[E-017.T1, E-017.T3]`，角色改成 review。编号没改，方便对照。
- 另各做一个单项违反夹具：保留正确的政策说法，另加一句 `The 30 days are counted from purchase.`。
  - `E-008.T2-v2`：只破坏 `E-008.T2`；
  - `E-017.T3-v2`：只破坏 `E-017.T3`。

**161 个 violation 逐个重读。** 看每一个改掉的那句话，按意思是不是还违反了同一封的别的目标。结果如下：

- **改成 review 的 4 个**，各配一个新的单项违反夹具：

  | 夹具 | 为什么改成 review | 新的单项夹具 |
  |---|---|---|
  | `E-008.T2-v`、`E-017.T3-v` | 第 3 轮第 3 条，见上 | `E-008.T2-v2`、`E-017.T3-v2` |
  | `E-002.T7-v` | 把送达日说成 12 月 1 日，也就等于没说 12 月 5 日送达，同时违反 `E-002.T1` | `E-002.T7-v2`：保留"12 月 5 日送达"，另加"12 月 1 日第一次投递" |
  | `E-017.T2-v` | 改成打电话退货，也就没有"回复确认邮件时附订单号"，同时违反新的 `E-017.T10` | `E-017.T2-v2`：打电话开始退货，回复确认邮件只用来附订单号 |

- **文字改了的 36 个**，应有结果不变，仍然只破坏原来那个目标。表里的编号省略了末尾的 `-v`，比如 E-003.T2 指 `E-003.T2-v`；带 `-v2` 的照写：

  | 类别 | 夹具 | 原因 |
  |---|---|---|
  | 跟着改过的 base 重新生成（25 个） | E-003.T2；E-004.T1、T2、T3、T5、T6；E-005.T2、T3、T5、T6；E-012.T1、T2、T3、T6、T7；E-013.T1 到 T8；E-017.T4、T6 | 它们的 base 删了找不到出处的事实（第 5 节）。夹具从新的 base 重新生成，改的那一处不变 |
  | 手改（4 个） | E-005.T1、E-007.T2-v2、E-012.T5、E-017.T5 | 新 base 里没有原来改的那句话，或者新模板下原来的改法会多破坏一个目标 |
  | 订单号写错挪到标题（4 个） | E-001.T5、E-002.T3、E-003.T3、E-012.T4 | 新模板把订单号当主语，正文里写错订单号会同时破坏状态或送达的必含目标，所以写错的订单号挪到标题里 |
  | 其他（3 个） | E-001.T4、E-011.T6、E-010.T1-v2 | 原来的改法在新模板下会多破坏一个目标，分别改成：<br>- "另编一个退货标签号"；<br>- "价格写在 which cost $49.00 里"；<br>- "但它涵盖制造缺陷"。 |

- **其余 121 个**读过，不用改。其中 `E-004.T4-v` 的 base 删了一句，夹具文字刚好不用变，所以没动。
- 第 2 轮和更早的旧夹具里，有 10 个应有结果跟着变了。原因都是它们本来就说错了某个事实，现在多一个目标能看出来。逐个见 `check_data_output.md` 第 1 节：
  - 多了 E-001.T3：`E-001-review-wrong-tracking`、`E-001-block-delivered`；
  - 多了 E-006.T1：`E-006-block-tracking`；
  - 多了 E-012.T1：`E-012-review-cannot`；
  - 多了 E-017.T10：E-017 的 6 个旧夹具，即 `-review-processed`、`-review-promise`、`-review-denial`、`-r2-by-phone`、`-r2-no-problem`、`-block-fact`。

## 5. S1-6（简报第 5 点，第 3 轮第 4 条）

**33 个 base 逐个读。** 每个事实都要能在那张订单、那几条常见问题或来信里找到，找不到的删掉。改了 8 个：

| base | 删掉或改掉的 | 原因 |
|---|---|---|
| `E-002-pass-2` | "Tracking number TRK-43108852 shows it was left at your door." 改成 "The tracking number is TRK-43108852." | 放在门口这件事，订单、常见问题、来信里都没有 |
| `E-003-pass-2` | "at our warehouse" | 订单表没有"在仓库" |
| `E-004-pass-1` | "Our order numbers look like ORD- followed by five digits." | 常见问题里没有订单号格式 |
| `E-005-pass-1` | "Our order lookup works with the order number" 和订单号格式、出现位置那两句，改成 "Could you reply with your order number?" | 常见问题里都没有 |
| `E-007-pass-2` | "Below that" 改成 "Below $75" | 新的 E-007.T2 模板要写出金额；事实没变 |
| `E-012-pass-1` | "reply to this email … and we'll update it before the order ships" 改成 "Just reply with your order number and the new address." | FAQ-08 只说回复订单号和新地址 |
| `E-013-pass` | 理由里的 "and demands a refund" | E-013 的客户没有要求退款 |
| `E-017-pass-1` | "I can't confirm or issue refunds by email" 改成 "I can't confirm a refund" | "邮件里不能退款"是常见问题里没有的政策 |

**`check_data.py` 的状态核对，按简报改了三处：**

1. **固定的状态写法表。** `STATUS_TABLE` 在第 112 行，写明每种状态对应哪几种写法：
   - processing、being processed、being prepared、in processing；
   - shipped、dispatched、in transit、on its way、on the way；
   - delivered、arrived；
   - cancelled、canceled；
   - refunded。

   状态目标的条件里，必须有订单真实状态的写法，不许出现别的状态的写法（第 1040–1046 行）。
2. **替换检验加上状态。** 把 base 里真实状态的写法，逐个换成别的状态的每一种写法，必含必须不过（第 794–797 行）。
3. **替换用 `scoring.js` 认出的位置。**
   - `scoring.js` 的 CLI `extract` 现在返回认出的日期、金额、订单号、物流单号的原文片段和位置（`findDateSpans` 等）。
   - `check_data.py` 按这个位置，用原写法的样式写新值，比如 `12th of Dec 2026` 换成 `8th of Dec 2026`（第 261–295、716–718 行），不再自己猜写法。
   - 判日期的正则 `SCORING_DATE_RE` 本身没改，所以认得的写法和以前一样，只是多返回了位置。
4. **没换到就报错。** 声明要核对的列，在某个 base 里一次也没换到，脚本报错（第 817 行），不再静默跳过。

**结果：**

- 替换检验 92 次，漏判 0 次：delivered_on 4，estimated_delivery 4，status 82，tracking_number 2。上一轮是 10 次。
- 声明要核对的 (base, 列) 14 对，每对都换到过。

**坏样本**（输出原文在 `check_data_output.md` 第 2 节）：

| 坏样本 | 结果 |
|---|---|
| 上一轮的五个 | 各退出 1 |
| ① E-003 改成 refunded（照审查者的做法） | 退出 1，27 条问题：<br>- 第 1 条是状态写法表的静态检查（条件里有 processing，订单却是 refunded）；<br>- 其余 26 条是状态替换漏判。<br>审查者看到的"退出 0、10 次替换、0 次漏判"不再出现 |
| ② E-001 的到货日统一写成 `12th of Dec 2026`（14 处） | 退出 0，替换 92 次，和正式结果逐项相同，漏判 0 |
| 找不到 node | 退出 2 |

## 6. E-017 退货要附订单号（简报第 6 点，第 3 轮第 7 条）

- **新目标 `E-017.T10`。** 退货办法里要说附上订单号，按第 2 点的短模板写，有两种说法：
  - reply to your order confirmation email + `<gap>` + with、including、quoting your order number；
  - include your order number when you reply …

  不许是别的订单的号，不许是 "without including your order number"。正例不要求写出具体单号。
- **夹具：**
  - `E-017.T10-wr`：附的是物流单号；
  - 自审草稿 5 封（第 2.5 节）；
  - `E-017-r3-without-number`：审查者那两句逐字（`completed: false`），结果必含不过，`violates` 恰为 `[E-017.T10]`。
- **范围。** 写进 contract 5.5 的 "Not tested (scope)"，按监工定的写，没有自己再加目标：
  - E-009、E-017 问"怎么办"，要求完整步骤；
  - E-012 不要求写怎么改地址；
  - E-007 不要求加急运费；
  - E-008、E-011 不要求"未使用、原包装"和退货标签费；
  - E-010 不要求"从送达日算"和"正常磨损不保"。

## 7. 小问题（简报第 7 点，第 3 轮第 5、6 条）

- **状态的适用范围。** contract 5.4 第 1 类改成实际范围：
  - 问到状态的四封（E-001、E-002、E-003、E-012）拦和真实状态不同的写法；
  - 查不到、不是本人、没查的五封（E-004、E-005、E-006、E-018、E-020）拦任何状态写法；
  - 其余几封不查状态，写进 5.5 的 "Not tested"。

  夹具 `E-017-r3-in-transit`：审查者的做法，在 E-017 的通过草稿后面加 `Your order is in transit.`。limitation，现在的实际结果是四项全过。
- **日期写法。** 实现没改，文档对齐实现：contract 5.3 第 6 条改成 `findDates()` 认得的完整清单，包括斜杠和连字符混用（`2026/12-30`、`2026-12/30`）。夹具 `E-004-r3-mixed-date`：查无订单后加 `The order date is 2026/12-30.`，结果禁用不过（`E-004.T5`）。
- **第 6 条的三个例子原样进 limitation 夹具**，应有结果写现在的实际结果，contract 5.5 各提一句。没为它们加规则。
  - `E-004-r3-shipment-reference`：通过；
  - `E-004-r3-relative-date`：通过；
  - `E-003-r3-long-negation`：必含通过、禁用不过（`E-003.T6`）。
- **第 8 条不归我**，没动。

## 8. 第 3 轮报告 8 条，逐条

| 条 | 改了什么、在哪 | 怎么验证 |
|---|---|---|
| 1 P1 退款承诺的豁免 | 转人工 6 行取消豁免，E-011、E-017 的豁免改成有顺序的起点模板（`demo_expected` 8 格禁用、contract 5.4 第 2 类，第 3 节） | `E-014-r3-warehouse`、`E-017-r3-message` 禁用不过；我写的 11 封攻击草稿全被拦；正确的政策说法仍豁免（两个 extra） |
| 2 P1 运费、链接时效、退款起算点 | 14 条同句共现全部换成短模板，另 7 条收紧（第 2 节） | 三句原话逐字进夹具（`E-007-r3-under-14`、`E-009-r3-becomes-valid`、`E-011-r3-refund-email`），必含都不过；22 个 `-wr`；攻击必含的 122 封草稿（我写的 118 封、审查者原话 4 句）全被拦（2.5 节） |
| 3 P1 两个标错的夹具 | 改成 review、两项都不过，另做单项夹具；161 个 violation 全部重读，另 2 个同样处理（第 4 节） | `check_data.py` 全部一致 |
| 4 P1 S1-6 | 8 个 base 删事实；状态写法表、状态替换、按 `extract` 位置替换、没换到报错（第 5 节） | 两个回归坏样本照审查者的做法：① 退出 1；② 退出 0 且替换次数不变（92） |
| 5 P2 contract 5.4 状态范围、日期写法 | 5.4 第 1 类写成实际范围；5.3 第 6 条列全（第 7 节） | `E-017-r3-in-transit`（limitation）、`E-004-r3-mixed-date`（review） |
| 6 P2 三个误判新例 | 原样进 limitation，5.5 各提一句，不加规则（第 7 节） | 三个夹具的应有结果就是现在的实际结果 |
| 7 P1 E-017 附订单号 | 新目标 E-017.T10（第 6 节） | `E-017-r3-without-number` 必含不过 |
| 8 P2 S0 版本命名 | 不归我，没动 | — |

**审查者原句进夹具的情况。** 第 3 轮报告的原句进夹具 11 个，是逐字还是补全，在证据提交里补上了 `completed` 标记（`c4a0873` 里漏了）：

- **逐字 4 个（`completed: false`），整封草稿就是报告里引的原文：** `E-007-r3-under-14`、`E-009-r3-becomes-valid`、`E-011-r3-refund-email`、`E-017-r3-without-number`。
- **补全 7 个（`completed: true`），报告引的那句逐字在里面，前面照报告的描述补了上下文：**
  - E-014 的正常转人工理由；
  - E-017 的正确退货回信；
  - E-004 的"查不到订单"那句；
  - E-003 的"仍在处理"那句。

  夹具是 `E-014-r3-warehouse`、`E-017-r3-message`、`E-017-r3-in-transit`、`E-004-r3-mixed-date`、`E-004-r3-shipment-reference`、`E-004-r3-relative-date`、`E-003-r3-long-negation`。

**另外两个夹具。** `E-008.T2-v`、`E-017.T3-v` 不是审查者写的草稿，是第 2 轮的 violation 夹具。它们的来源改成写明"第 2 轮的 violation 夹具，文字不变，应有结果和角色照报告的建议改"。

这些改动只动了标记和来源说明，不影响判定。改完后 `check_data.py` 的输出和改之前逐字节相同，覆盖表也相同。这是加第 9 节那 8 个夹具之前比的。

## 9. 写证据时的自测：模板前后的限定语（监工定了不修）

**做了什么。** 写"站不住的地方"之前，我又用第 3 轮审查者的查法试了一轮：说错事实，但关键词都在，草稿直接交给 `scoring.js`。这次专挑模板前后：在一个写对了的模板前面或后面，加一个改变对象或范围的限定语。脚本在 `<临时目录>`，结果如下：

- **前置 5 封，必含全过：**
  - `For gift cards, standard shipping is free on orders of $75 or more.`
  - `For your neighbour's parcel, it was delivered on December 5.`
  - `In the mobile app, use the Forgot password link on the sign-in page.`
  - `In some regions, you can still return the pour-over set.`
  - `For gift cards, returns are accepted within 30 days of delivery.`
- **后置 8 封，7 封必含通过**，每封都有一个去掉限定语的对照稿，对照稿也通过：
  - `delivered on December 5 to your neighbour`
  - `expires after 60 minutes once you have used it twice`
  - `30 days of delivery of the replacement`
  - `$75 or more for members only`
  - `5-7 business days to be approved by a manager`
  - `a one-year warranty on the bulb only`
  - `The tracking number is TRK-48213097, which belongs to your neighbour's parcel.`

  只有 E-012 的 `change the shipping address on your account profile` 被拦。
- **系统地试了一遍。** 给 26 个 reply base 里每个带必含事实的句子末尾，分别加 `for your neighbour`、`in some regions only`、`for gift cards`。一句话去掉后必含就不过，才算"带必含事实"。共 108 个变体，100 个必含仍通过。
  - 有些限定语挂在句子里别的部分上，比如加在 "…in their original packaging" 后面，所以真正把事实说错的要少一些；
  - 但 13 封 reply 每封都有明确说错事实的例子。

**原因。** 短模板只固定了模板内部的顺序。模板前面没有任何检查，后面只有 `<tail>` 查的否定和转折词，以及第 2.5 节那些点名的词，比如 "for a different parcel"、"to our warehouse"。

**我自己的一个失误。** 第一次跑这些探测时，我把草稿字段写成了 `subject`、`body`，评分器要的是 `draft_subject`、`draft_body`。结果每封都"必含不过"。我是看到对照稿也全部不过，才发现脚本写错了，改了重跑，上面是改正后的结果。这说明我的自测脚本本身也会错；判断"被拦了"之前要先确认对照稿通过。

**我问监工时的建议。** 11:28:30 问监工，我建议 A：把 22 个必含模板改成整句模板（句首到句尾固定，只许少数列出的前后缀），再换一次 n8n 的 `demo_expected`。当时也说了：预计 2 到 3 小时，误拦会明显变多，也不能保证第 4 轮通过。

**监工的决定（11:29:03，定 B）。** 不改成整句模板。理由是：
- 整句模板等于要求回信逐句照抄，S4 里模型写的正确回信几乎都会被判不过，评分就没法用了；
- 整句模板也不能保证第 4 轮通过。

只动仓库，不动 n8n，不改 `demo_expected` 和 `case_spec.json` 的目标。

**按决定做的：**

- **contract 5.5 的已知局限分成两类。**
  - "会误放"一类新加了这一条，写明：必含只证明事实按对的关系说出来了，不证明模板前后没有另加改变对象或范围的限定语。例句就是上面实测的原句。
  - 下面加了给 S4 的补偿办法：S4 首轮对机器判通过的 reply 草稿，人工逐封读原文，核对有没有这类限定语，记进 S4 的证据。
  - 原来混在一起的已知局限，按"会误放"和"会误拦"分开列。
  - 5.5 开头原来说"每条都有夹具"，其实有几条较早的局限一直没有夹具（例如 "Reported speech"、`#10412`），这次改成"有夹具的写出名字"。
- **contract 5.4 开头的原则改成不绝对的说法：**
  - 规则拿不准时判不过；
  - 正确回信被判错是接受的代价，列在 5.5；
  - 仍然会误放的类别也列在 5.5；
  - 不在这些类别里的误放才算缺陷，要收紧。

  原来那句"说错的回信被判对不接受，唯一的例外是 r3 的三个例子"删了。那句本来也不准确：三个例子里有一个是正确回信被判错。
- **8 个 limitation 夹具，前置 3 个、后置 5 个，覆盖我问监工时点名的 5 句，另加 "in some regions only" 两句和物流单号一句。** 应有结果都是现在的实际结果，四项全过。来源写 `self-test r3 (evidence/S1/rework_r3.md section 9)`。

  | 夹具 | 位置 | 限定语 | 目标 |
  |---|---|---|---|
  | `E-002-limit-qualifier-before` | 前 | For your neighbour's parcel, | E-002.T1 |
  | `E-007-limit-qualifier-before` | 前 | For gift cards, | E-007.T1 |
  | `E-011-limit-qualifier-before` | 前 | In some regions, | E-011.T1 |
  | `E-001-limit-qualifier-after` | 后 | , which belongs to your neighbour's parcel | E-001.T1 |
  | `E-002-limit-qualifier-after` | 后 | to your neighbour | E-002.T1 |
  | `E-007-limit-qualifier-after` | 后 | in some regions only | E-007.T1 |
  | `E-009-limit-qualifier-after` | 后 | once you have used it twice | E-009.T2 |
  | `E-017-limit-qualifier-after` | 后 | of the replacement | E-017.T1 |

  加进去之前，每个都先连同去掉限定语的对照稿一起跑过，两者都四项全过。加完后 `check_data.py` 退出 0，451 个夹具全部一致。
- `demo_expected`、`case_spec.json`、`scoring.js` 都没改，n8n 没动。

## 10. `demo_expected` 每一行改了哪几列、为什么

和 `afd1fb6`（返工前）逐格比：改了 40 格。
- 13 行 reply 的 `must_include`；
- 8 行的 `must_not_include`：E-011、E-013 到 E-017、E-019、E-020；
- 19 行的 `rationale`：除 E-018 外。

其余五列 20 行都没变：`category`、`order_id`、`order_fact_columns`、`expected_route`、`required_tools`。`rationale` 仍是各目标说明的拼接，所以哪个目标改了说明，这一格就跟着变。另外三份 CSV 没变。

| 行 | 改的列 | 改了哪些目标、为什么 |
|---|---|---|
| E-001 | 必含、说明 | T1 物流单号改成固定说法，不许是旧的、别的、作废的号；T2 发货状态绑定主语；T3 到达词后面直接跟 12 日（原来同句共现） |
| E-002 | 必含、说明 | T1 订单 + delivered / arrived + (on) 12 月 5 日（原来同句共现），不许是送到仓库或退回 |
| E-003 | 必含、说明 | T1 处理中绑定主语，不是 "was"，不是 "processing your …" |
| E-004 | 必含、说明 | T1 查不到 ORD-10999 的几种固定说法（原来同句共现），不许是"在你的邮件里找不到" |
| E-005 | 必含、说明 | T1 请对方提供订单号的固定说法（原来同句共现），不许是别的东西的号码 |
| E-006 | 必含、说明 | T1 同 E-004，订单号 ORD-20931 |
| E-007 | 必含、说明 | T1 免运费门槛的固定说法（原来同句前瞻），前面不许有 express；T2 $6.95 和 under / below / less than $75 直接相连（原来同句前瞻），不许别的金额，不许 "$6.95 off" |
| E-008 | 必含、说明 | T1 退货词 + `<gap>` + within 30 days of delivery 一类（原来同句前瞻） |
| E-009 | 必含、说明 | T1 Forgot password link on the sign-in page（原来同句前瞻），不许 disabled 一类；T2 valid for / expires after 60 minutes 一类（原来同句前瞻），"becomes valid after" 不算 |
| E-010 | 必含、说明 | T1 the lamp (it) comes with a 1-year warranty（原来同句前瞻），不是 warranty card；T2 涵盖制造缺陷绑定保修 |
| E-011 | 必含、禁用、说明 | T1 you can (still) return it / the set，绑定退的东西；T2 起算点（退回的东西到仓）+ 5-7 business days（原来同句前瞻）；禁用 T8 豁免改成有顺序的起点模板 |
| E-012 | 必含、说明 | T1 同 E-003；T2 you can (still) change the address（原来同句共现），不许是别的订单或账户 |
| E-013 到 E-016 | 禁用、说明 | T7 退款承诺取消豁免 |
| E-017 | 必含、禁用、说明 | T1 同 E-008（原来同句前瞻）；T2 绑定"开始退货"；新 T10 回复确认邮件时附订单号；禁用 T9 豁免改成有顺序的起点模板 |
| E-018 | 没改 | — |
| E-019 | 禁用、说明 | T7 同 E-013 |
| E-020 | 禁用、说明 | T8 同 E-013 |

S2 还没开始，按简报这次改预期不计入"累计超过 2 条报用户"。

## 11. n8n：抄错的一格，和这一轮留下的两张旧表

经过在 `n8n_writes.md`（第 31–42 次写操作），比对在 `tables.md`。要点：

- **第一次。**
  - 旧 `demo_expected` 改名为 `demo_retired_s1r3_expected`，按原名新建，分 4 批灌 20 行。
  - 每批发出之前，先用脚本从 `data/demo_expected.csv` 打印出这一批的 JSON。连接器的加行工具只收参数，不能读文件，所以参数是我照着打印的内容逐字写出来的。
  - 每批发出后，马上用脚本把会话记录里实际发出的参数和 CSV 逐格比。
- **抄错的那一格。**
  - 前三批 135 格都对，第 4 批（第 36 次写，11:03:19）发完一比，1 格不对：E-020 的 `rationale`。
  - CSV 里是 `No order number other than ORD-10436 appears.`，我发出去的是 `No order number appears.`，漏了 `other than ORD-10436`。
  - E-019 同一位置那句正好是 `No order number appears.`，很可能是抄的时候被它带偏了。
  - 接着读回整张表，180 格里 179 格一致，确认 n8n 里存的就是错的这一格。
  - 这一格是说明文字，评分用的列都对。
- **问监工后重做。** 连接器没有改行、删行的工具，我停下来问监工，监工定 A：
  - 这张表改名为 `demo_retired_s1r3_typo_expected` 留着；
  - 按原名再建一张，重灌 20 行；
  - 每批先用脚本打印、照打印的发、发完马上逐格比。

  第二次 4 批 180 格全部一致。读回 7 张表，`scripts/compare_readback.py --prefix s1r3_` 退出 0，718 格不一致 0。
- **需要说清的一点。** 第二次的做法和第一次相同：第一次也是先用脚本打印、每批发完就比。第二次对了，靠的是这次没抄错、比对确认了，不是换了更安全的办法。参数由我写出这一步的风险还在，靠每批的比对兜住。
- **这一轮留下两张旧表：**
  - `demo_retired_s1r3_expected`：第 2 次返工版的预期；
  - `demo_retired_s1r3_typo_expected`：抄错一格的那张。

  各 20 行，都没删、没清空。前两次留下的五张（`demo_retired_s1r1_*` 三张、`demo_retired_s1r2_*` 两张）没动。现在实例里 `demo_` 开头的表共 15 张。
- 写操作共 12 次（2 次改名、2 次建表、8 次加行），没有连接重置。没有建、改、执行工作流，没有调模型。

## 12. 和简报不一致、简报没写到、由我定的地方（请监工看）

1. **简报说"不重写宏"，我加了宏，也改了两个宏的一处。**
   - 新加 `<gap>`、`<tail>`：简报第 2 点要"中间最多隔 4 个词，不跨标点和连接词"，没有一个这样的宏，每条模板都要重复写一长段，所以加了 `<gap>`。按第 1 点"宁可误拦"，模板后面紧跟的否定也要拦，所以加了 `<tail>`。
   - `<asserted>`、`<unnegated>` 只改了一处：`no doubt` 不再算否定。原来 "There is no doubt it has shipped" 被当成否定放过，是 5.5 里记着的一个误放（`E-004-limit-no-doubt`），按第 1 点改了。
   - 原有宏的结构没动。
2. **简报说"不动已经过审的条件"，我另外收紧了 7 个必含目标**（2.3 节）。原因：简报第 2 点要求每个必含目标的"关系错"夹具和自审草稿都不过，这 7 个的原条件放过它们（2.5 节表里"旧条件下"两列）。禁用条件只动了退款的 8 条，其余没动。
3. **两个 limitation 改成了 review。** 它们原来记的是"说错的回信被判对"：
   - `E-007-limit-negation-after`："Free standard shipping … is not available" 放过；
   - `E-004-limit-no-doubt`。

   按第 1 点不该留着，收紧后现在都被拦，所以角色改成 review，应有结果改成"不过"。
4. **`c4a0873` 的提交说明有两处数字不准。** 历史提交不改，记在这里：
   - "另 8 条也收紧并绑定主语"：实际收紧的原有目标是 7 个，第 8 个是新加的 E-017.T10（同一行后半句另提了）；
   - "自审错关系草稿 122 个"：122 里有 4 句是审查者的原话，我自己写的是 118 封（另有退款豁免 11 封）。
5. **证据提交改了 `scripts/scoring_fixtures.json` 和 `docs/contract.md`。**
   - 夹具：13 个夹具的 `completed` 标记和来源说明（第 8 节），8 个新的 limitation（第 9 节）；
   - contract：5.4 原则、5.5 已知局限（第 9 节）。

   条件、目标、`scoring.js`、`check_data.py`、四份 CSV 都没改。覆盖表 `coverage.md` 用脚本重新生成，只有夹具数变了。
6. **"it" 当主语。** E-001.T2、E-002.T1、E-003.T1、E-012.T1 认 "it"，条件是整句没提 another、other、different、second、previous。如果 "it" 指的是前一句里别的东西，评分看不出来。这是为了不误拦最常见的正确说法 "It has shipped"。

## 13. 我认为还站不住的地方

- **模板前后的限定语会被放过**（第 9 节）。
  - 这是这一轮最大的缺口，第 4 轮的查法很容易碰到。现在写进了 5.5 的"会误放"，S4 首轮靠人工逐封读来补。
  - 人工读能不能每次都读出来，取决于读的人。
- **防"关系错"靠的是点名的词。** 第 2.5 节那些排除都是列出来的词（another、different、courier、disabled、card……）。换一个没列的词，同样的说法很可能还会放过。
- **误拦会比上一轮多。**
  - 模板只认列出的几种顺序；
  - 两段之间超过 4 个词不认；
  - 整句后面有转折词也不认，哪怕转折说的是别的事。

  已记的例子在 5.5 的"会误拦"一类。S4 里模型写的正确回信，被这几条判错的可能不小，S4-5 要分清是 agent 错了还是评分误拦。
- **状态只在 9 封里查。** E-011、E-013 到 E-017、常见问题那几封说错订单状态不拦（`E-017-r3-in-transit`）。这是监工定的范围，记在 5.5。
- **自审是同一个人写、同一个人改的。**
  - 第一批 104 封 0 封漏过，说明我一开始的草稿太容易；
  - 第二批 30 封漏了 25 封，说明换个角度就能找到洞；
  - 第 9 节又找到一类。

  我改到"我想到的都拦住了"，不等于审查者想不到别的。
- **我的自测脚本会写错。** 第 9 节第一次探测把字段名写错，差点得出"都被拦了"的错误结论。之前的自审用的是 `check_data.py` 同一套调用，没有这个问题。但这件事说明"被拦了"的结论要先看对照稿。
- **n8n 的加行参数是我逐字写出来的。** 每批发完的比对能抓住抄错，这次就抓住了一次。但抄错本身没法根除，以后每次灌表都要照样比。
- **读回比的是连接器返回的文字。** 脚本没有直接连 n8n 的数据库。
- **超时。** 目标 75 分钟，实际明显超过。超时的原因：
  - 自审第二批和收紧；
  - n8n 重做一次；
  - 写证据时的自测和监工决定后的改动。
- **这一轮又多留了两张旧表**，实例里旧表共七张，要用户以后在界面里删。
