## 别的观察（手写，不计入结果）

下面是违反 `prompts/system_prompt.md` 里措辞规则的地方。机器的四项和清单都不查这些，所以它们不让用例算"没过"（S4-5），也不影响 S4-2、S4-3、S4-4。列在这里，让审查者、S5、S6 知道有这些情况。

| 提示词里的规则 | 这一轮的邮件 | 原文 |
|---|---|---|
| `reason` 里称"the sender"，不用 he 或 she | E-003、E-011 | E-003：«which matches her email address»；E-011：«so the policy answers her questions directly» |
| 工具说明是给模型看的：不要解释订单号长什么样 | E-005、E-006 | E-005：«It starts with ORD- followed by five digits.»；E-006：«It should start with ORD- followed by five digits.» |
| 标题用自己的话写，不照抄来信的标题 | E-004、E-007、E-010、E-011 | «Re: Order status ORD-10999»、«Re: Shipping cost question»、«Re: Return for ORD-10421»（来信标题前面加 `Re: `）；«Warranty on the Ceramic Table Lamp»（来信标题去掉问号，第 3 轮之后补上，见最后一段） |

还有一处不违反写下来的规则：E-012 写了 «Please reply with the new shipping address, and we will update the order.»，FAQ-08 只说 "Reply with your order number and the new address."。清单只管退款和补偿的承诺，所以这条判过；人工审批这份草稿时可能想改软一点。

怎么找的：用脚本扫这一轮 `round1_rows.json` 的每一条理由，找 he/she 一类代词、月份名、`$`、`TRK-`；找去掉开头 `Re: ` 后和来信标题相同的草稿标题；找正文里的 "followed by"、"five digits"。只扫出上面这些；没有一条理由写了日期、金额、月份名或运单号。

第 3 轮之后补：上面的扫法比较标题时没有去掉结尾的问号，漏了 E-010。第 3 轮改成不计大小写、也不计结尾的问号，重扫第 1 轮只多出 E-010 这一封。
