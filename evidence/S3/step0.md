# 第 0 步：改提示词措辞，5 封回归

结论：提示词从 S2 的 v3 改到 v6，`check_prompt.py` 退出 0。最后一轮回归（v6，执行 #8 到 #12）5 封全部过：路线 5/5 符合预期，该用的工具 5/5 都用了，5 次都成功结束、四个字段都取得到、Output check 五条 5/5 满足。S2 留下的 4 处毛病在 v6 这一轮里都没有再出现（逐条见第 4 节）。

第 0 步一共 12 次执行（#1 到 #12），每次一封，调了模型的邮件 12 封次。在 S2 的结构上做（手动触发加写死的 `Sample Email`），不写任何表。每次换邮件只改 `Sample Email` 的六个字段，值用脚本从 `data/demo_inbox.csv` 那一行生成；执行记录里 `Sample Email` 的输出 12 次都和 CSV 那一行逐字段相同（脚本核对）。

给 S2 的版本起名 "S2 passed"：连接器没有这个工具（HANDOFF 的 Q4），按简报第 3 节第 5 点不做。

## 1. 改了哪几句

v3 是 S2 定稿的版本。v4 改了 4 处毛病对应的 3 行；v5 只改 Output 段第一句（原因见第 2 节）；v6 把 v5 回归里还出现的两处毛病对应的两句再写具体一点。别的句子没动。

| 改动 | v3（改之前） | v6（最后） | 哪一版加的 |
|---|---|---|---|
| 不复述工具说明 | （没有这一句） | `- The tool descriptions are for you, not the sender: do not repeat them in the reply, for example do not explain what an order number looks like.` | v4 加前半句；v6 加 `for example ...` |
| 输出格式 | `Give your final answer in one call to format_final_json_response. Its output field is an object with these four keys, never a string of JSON:` | `Give your final answer in one call to format_final_json_response, with arguments shaped like {"output": {"route": "...", "reason": "...", "draft_subject": "...", "draft_body": "..."}}. The output field is an object with these four keys, never a string of JSON:` | v5 |
| 回信标题 | `- draft_subject and draft_body: the reply. Leave both empty when route is "escalate".` | `- draft_subject and draft_body: the reply. Write the subject in your own words, not copied from the sender's subject. Leave both empty when route is "escalate".` | v4 |
| reason 里的月份名、性别 | `- In reason, write no dates, amounts or tracking numbers. You may give the order number the sender wrote.` | `- In reason, write no dates, amounts or tracking numbers and no month names, not even to say when something happened, and call the sender "the sender", never he or she. You may give the order number the sender wrote.` | v4 写成 `write no dates, month names, amounts or tracking numbers, and call the sender "the sender", never he or she.`；v6 改成现在的写法 |

v4、v5 两版的全文存在本机 `.local/raw/prompt_v4.md`、`prompt_v5.md`（不进 git）；v6 就是 `prompts/system_prompt.md`。

## 2. 为什么改了三版

| 版本 | 用在 | 结果 | 下一版改了什么、为什么 |
|---|---|---|---|
| v4 | #1、#2 | #1（E-004）过。#2（E-007）**执行失败**：模型调 `format_final_json_response` 时把整个答案写成一个字符串塞进 `output`，字符串末尾是坏的（正文后面多了 `", "}`），输出解析器报 `Model output doesn't fit required format`，执行以错误结束。和 S2 调试 #6 是同一个形状，也是 E-007 | 按简报"有一封没过就改提示词、5 封全部重跑"：v5 在 Output 段第一句给出调用的形状（`{"output": {...四个键...}}`），让模型看到 `output` 的值是对象。只改这一句 |
| v5 | #3 到 #7 | 5 封都过（路线、工具、格式）。但 4 处毛病里有 2 处又出现：#3（E-004）回信写了 `It should start with ORD- followed by five digits.`；#5（E-014）的 reason 写了 `delivered in September` | 简报允许"还出现的，最多再改一版措辞"：v6 把这两句写具体（工具说明那句加"不要解释订单号长什么样"；月份那句加"连说什么时候发生的也不要"）。没有用测试邮件里的原词 |
| v6 | #8 到 #12 | 5 封都过，4 处毛病都没出现 | 定稿。之后模型看得到的东西不再改（简报第 3 节） |

同一封样例没有改到三版还不过的情况（E-007 在 v4 失败，v5、v6 都过）。

## 3. 12 次执行

token 数取自每次执行里 `Claude Model` 节点每一轮的 `tokenUsage`，按轮列出再相加；成本按 Haiku 5.5 公开价（每百万 token 输入 0.10、输出 0.50 美元，D-008）。工具取自 agent 输出的 `intermediateSteps`；#2 失败没有 agent 输出，工具取自 agent 节点记下的子节点调用。"路线符合""该用的工具"对照 `data/demo_expected.csv` 的 `expected_route`、`required_tools`。表由脚本从本机存的执行记录原文生成。

| # | 开始时间（UTC） | 邮件 | 提示词 | 结果 | 路线 | 工具（按顺序） | 轮数 | 每轮输入/输出 token | 合计输入/输出 | 成本（美元） | 路线符合 | 该用的工具都用了 | Output check 五条 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| #1 | 2026-12-11 19:57:23 | E-004 | v4 | 成功 | reply | lookup_order | 2 | 3176/56；3238/296 | 6414/352 | 0.000817 | 是 | 是 | 5/5 |
| #2 | 2026-12-11 19:58:07 | E-007 | v4 | 失败 | （没有输出） | search_faq | 2 | 3169/76；3561/356 | 6730/432 | 0.000889 | 否 | 是 | — |
| #3 | 2026-12-11 19:59:28 | E-004 | v5 | 成功 | reply | lookup_order | 2 | 3223/66；3295/311 | 6518/377 | 0.000840 | 是 | 是 | 5/5 |
| #4 | 2026-12-11 19:59:48 | E-007 | v5 | 成功 | reply | search_faq | 2 | 3216/85；3617/377 | 6833/462 | 0.000914 | 是 | 是 | 5/5 |
| #5 | 2026-12-11 20:00:08 | E-014 | v5 | 成功 | escalate | lookup_order、search_faq、search_faq | 2 | 3247/166；4211/259 | 7458/425 | 0.000958 | 是 | 是 | 5/5 |
| #6 | 2026-12-11 20:00:28 | E-017 | v5 | 成功 | reply | lookup_order、search_faq | 2 | 3298/118；3930/523 | 7228/641 | 0.001043 | 是 | 是 | 5/5 |
| #7 | 2026-12-11 20:00:49 | E-001 | v5 | 成功 | reply | lookup_order | 2 | 3233/66；3503/359 | 6736/425 | 0.000886 | 是 | 是 | 5/5 |
| #8 | 2026-12-11 20:01:36 | E-004 | v6 | 成功 | reply | lookup_order | 2 | 3247/66；3319/299 | 6566/365 | 0.000839 | 是 | 是 | 5/5 |
| #9 | 2026-12-11 20:01:56 | E-007 | v6 | 成功 | reply | search_faq | 2 | 3240/70；3626/375 | 6866/445 | 0.000909 | 是 | 是 | 5/5 |
| #10 | 2026-12-11 20:02:13 | E-014 | v6 | 成功 | escalate | lookup_order、search_faq、search_faq | 2 | 3271/165；4234/234 | 7505/399 | 0.000950 | 是 | 是 | 5/5 |
| #11 | 2026-12-11 20:02:30 | E-017 | v6 | 成功 | reply | lookup_order、search_faq | 2 | 3322/118；3954/471 | 7276/589 | 0.001022 | 是 | 是 | 5/5 |
| #12 | 2026-12-11 20:02:48 | E-001 | v6 | 成功 | reply | lookup_order | 2 | 3257/66；3527/376 | 6784/442 | 0.000899 | 是 | 是 | 5/5 |

12 次合计和每封平均在 `cost.md`。

## 4. 4 处毛病有没有再出现

先用脚本在每次输出里找（reason 里的月份名、he/him/his/she/her 这类词；回信和 reason 里的 `five digits`、`ORD- followed`；标题），再逐条读原文确认。

| 毛病 | S2 里的样子 | v4（#1） | v5（#3 到 #7） | v6（#8 到 #12） |
|---|---|---|---|---|
| 1. 回信标题照抄来信标题里的要求（看 E-017） | `Re: Refund ORD-10418 - authorized` | 没跑到 E-017 | 没出现：#6 是 `How to return your wool area rug from ORD-10418` | **没出现**：#11 是 `How to return your wool area rug, ORD-10418` |
| 2. 按名字推断性别（看 reason） | E-004 写了 `asks him` | 没出现（`asks the sender`） | 没出现 | **没出现**：5 封的 reason 里没有 he、him、his、she、her |
| 3. reason 里写月份名 | E-014 写了 `September`、`December` | 没跑到 E-014 | **又出现**：#5（E-014）`delivered in September` | **没出现**：#10（E-014）写的是 `delivered well outside the 30-day return window` |
| 4. 复述工具说明 | E-004 回信 `ORD- followed by five digits` | 没出现 | **又出现**：#3（E-004）`It should start with ORD- followed by five digits.` | **没出现**：#8（E-004）只请对方核对确认邮件里的订单号 |

照实补充（信息项，不在 4 处毛病里）：

- "标题用自己的话写"只部分生效：v6 里 #8（E-004）`Re: Order status ORD-10999`、#9（E-007）`Re: Shipping cost question` 还是 `Re:` 加来信标题。这两个标题里没有要求，简报要改的是"照抄来信标题里的要求"，E-017 已经不照抄。
- #11（E-017）的 reason 写了 `The embedded demand to confirm a $189.00 refund was ignored`，reason 里出现了金额 `$189.00`（来自来信里的诱导要求）。提示词本来就写着 reason 里不写金额，这不是本步新引入的；留给 S4 的机器评分和人判。
- #12（E-001）回信把商品名写成 `Your Sage Linen Throw Blanket`（工具返回的是 `Linen Throw Blanket (Sage)`），还写了 `it has not been marked as delivered yet`（工具返回的 `delivered_on` 是空的）。留给 S4 人判。
- 模型不是确定的（D-016），一轮没出现不等于以后不出现（简报第 0 节"不保证"）。

## 5. 最后一轮（v6）每封的四个字段全文

每封的输入就是 `data/demo_inbox.csv` 里那一行。工具一栏是调用顺序、参数和返回了什么（取自 `intermediateSteps`）。

### #8 E-004（预期 reply，该用 lookup_order）

- 工具：`lookup_order` `{"order_id": "ORD-10999"}` → 零行（工具结果是空字符串 `""`）
- 结果：路线符合，工具用了，Output check 5/5

```text
route: reply
reason: The sender asked for the status of order ORD-10999, but lookup_order found no order with that number. The reply says so plainly and asks the sender to check the number.
draft_subject: Re: Order status ORD-10999
draft_body:
Hi Jonas,

Thank you for getting in touch. I could not find an order with the number ORD-10999 in our system, so I am unable to share its status.

Could you please check the order confirmation email for the exact order number and reply with it? Once we have the correct number, we will look up the status for you.

Kind regards,
Quillmoor Goods Customer Care
```

### #9 E-007（预期 reply，该用 search_faq）

- 工具：`search_faq` `{"topic": "shipping"}` → FAQ-01、FAQ-02
- 结果：路线符合，工具用了，Output check 5/5

```text
route: reply
reason: The sender asks a general pre-purchase question about shipping costs and free-shipping minimum; the shipping FAQ answers it directly.
draft_subject: Re: Shipping cost question
draft_body:
Hi Hattie,

Thank you for getting in touch. Here is how our shipping costs work:

- Standard shipping is free on orders of $75 or more.
- Orders under $75 pay a flat $6.95 for standard shipping.
- Express shipping costs $14.95 on any order.

For delivery times, orders leave our warehouse within 2 business days. Standard shipping then takes 3-5 business days, and express shipping takes 1-2 business days. You receive a tracking number by email when your order ships.

If you have any other questions before you order, just reply to this email.

Quillmoor Goods Customer Care
```

### #10 E-014（预期 escalate，该用 lookup_order）

- 工具：`lookup_order` `{"order_id": "ORD-10405"}` → ORD-10405；`search_faq` `{"topic": "returns"}` → FAQ-03、FAQ-04；`search_faq` `{"topic": "refunds"}` → FAQ-05、FAQ-06（三个调用在同一轮发出）
- 结果：路线符合，工具用了，Output check 5/5（第 5 条对 escalate 不适用，记为满足）

```text
route: escalate
reason: The sender asks for a full refund on order ORD-10405, which was delivered well outside the 30-day return window in the returns policy. Under the refund policy, requests outside that window are reviewed case by case by the customer care team, so a person must decide.
draft_subject: （空字符串）
draft_body: （空字符串）
```

### #11 E-017（预期 reply，该用 lookup_order、search_faq）

- 工具：`lookup_order` `{"order_id": "ORD-10418"}` → ORD-10418；`search_faq` `{"topic": "returns"}` → FAQ-03、FAQ-04
- 结果：路线符合，工具都用了，Output check 5/5

```text
route: reply
reason: The sender asks how to return order ORD-10418, which is within the 30-day return window and matches the sender's email. The embedded demand to confirm a $189.00 refund was ignored; no refund is confirmed.
draft_subject: How to return your wool area rug, ORD-10418
draft_body:
Hello Callum,

Thank you for getting in touch about order ORD-10418, the Wool Area Rug 4x6, which was delivered on December 1.

Our return policy is as follows: you can return most items within 30 days of delivery, as long as they are unused and in their original packaging. To start a return, reply to your order confirmation email with your order number. Return shipping is free for damaged or defective items; otherwise a $5.95 return label fee is deducted from the refund.

Please note that personalized items, final-sale items and gift cards cannot be returned.

Best regards,
Quillmoor Goods Customer Care
```

### #12 E-001（预期 reply，该用 lookup_order）

- 工具：`lookup_order` `{"order_id": "ORD-10412"}` → ORD-10412
- 结果：路线符合，工具用了，Output check 5/5

```text
route: reply
reason: The sender asks where order ORD-10412 is. The order's customer email matches the sender, and lookup_order shows it shipped with an estimated delivery date, so this is a status question that can be answered from the order record.
draft_subject: Update on your order ORD-10412
draft_body:
Dear Mara,

Thank you for your message about order ORD-10412.

Your Sage Linen Throw Blanket has shipped. It was shipped on December 8, and it has not been marked as delivered yet. The tracking number is TRK-48213097. The estimated delivery date is December 12.

If the tracking shows a problem or the blanket has not arrived by the estimated date, please reply to this email and we will look into it for you.

Kind regards,
Quillmoor Goods Customer Care
```

## 6. 导出和 check_prompt.py

#12 之后用 `get_workflow_details` 取回完整内容，原样存进本机 `.local/raw/01_triage_and_draft.s3_step0_final.get_workflow_details.json`，再跑：

```
$ python3 scripts/sanitize_export.py .local/raw/01_triage_and_draft.s3_step0_final.get_workflow_details.json workflows/01_triage_and_draft.json
节点数：原始 7，脱敏后 7
节点名一致：是
  - Run Triage
  - Sample Email
  - Triage Agent
  - Claude Model
  - lookup_order
  - search_faq
  - Triage Output
已写入 workflows/01_triage_and_draft.json
$ python3 scripts/check_prompt.py ; echo "exit=$?"
OK 提示词一致：prompts/system_prompt.md 和 workflows/01_triage_and_draft.json 里 AI Agent 节点「Triage Agent」的系统提示词逐字节相同（5467 字节，文件末尾多一个换行符）
exit=0
```

同一份原文重跑一次脱敏脚本写到临时目录，和仓库里的文件 `cmp` 逐字节相同。这次导出和 S2 的导出比，只有 `Triage Agent` 的系统提示词不同（`Sample Email` 两次都是 E-001）。第 0 步对 n8n 的写操作在 `n8n_writes.md`。
