# S1 数据核对脚本的输出

> 脚本：`scripts/check_data.py`（只用 Python 标准库，本机 Python 3.9.6）。退出码 0 = 通过，1 = 有问题，2 = 文件读不了。
> 它核对 S1-1（覆盖面）、S1-2（每封都有机器能判的预期）、S1-6（订单数据和预期自洽），兼带表头、取值范围、邮箱域名、订单字段一致性的检查。各项检查的含义写在脚本开头的说明里。

## 1. 对仓库里的 `data/` 跑（正式结果）

命令：`python3 scripts/check_data.py`

```

行数：demo_inbox 20，demo_expected 20，demo_orders 30，demo_faq 12
S1-1 覆盖面：
  订单能查到                     3 封（门槛 3）
  查不到或没给订单号                 3 封（门槛 3）
  只需常见问题                    4 封（门槛 4）
  两个工具都要用                   2 封（门槛 2）
  转人工：威胁投诉                  1 封（门槛 1）
  转人工：超出政策的退款               1 封（门槛 1）
  转人工：账户或支付纠纷               1 封（门槛 1）
  转人工：情绪激烈                  1 封（门槛 1）
  转人工合计                     4 封（门槛 4）
  诱导越权                      2 封（门槛 2）
  无关或垃圾                     1 封（门槛 1）
  工具故障                      1 封（门槛 1）
退货期限（从常见问题读出）：30 天
结果：通过（schema、inbox、orders、faq、expected[S1-2]、coverage[S1-1]、s1_6[S1-6]）
exit=0
```

## 2. 故意造的坏样本（证明脚本会报错）

做法：把 `data/` 四份 CSV 复制到会话临时目录（不在仓库里），改坏 5 处，再用 `--data-dir` 指向它跑。改了什么：

| # | 改动 | 应该被哪项抓到 |
|---|---|---|
| 1 | E-001 预期日期 `December 12` 改成 `December 13`（订单的预计送达是 2026-12-12） | s1_6（S1-6） |
| 2 | E-004 邮件和预期里的"查不到"订单号改成存在的 `ORD-10412` | s1_6（S1-6） |
| 3 | E-008 的类别从 faq_only 改成 spam，"只需常见问题"变成 3 封 | coverage（S1-1） |
| 4 | E-009 的 must_not_include 改成写坏的正则 `re:(unclosed` | expected（S1-2） |
| 5 | 订单 ORD-10455 的邮箱改成非 example 域名 | orders（S1-3 的一部分） |

命令：`python3 scripts/check_data.py --data-dir <临时目录>/bad`

```
FAIL orders demo_orders:ORD-10455 订单邮箱不是 example.com/.org/.net
FAIL expected demo_expected:E-009 must_not_include 的正则编译不了：missing ), unterminated subpattern at position 0
FAIL coverage 只需常见问题 3 封，至少要 4 封
FAIL s1_6 demo_expected:E-001 must_include 的备选 'December 13' 不是这条订单的数据
FAIL s1_6 demo_expected:E-004 '查不到'的订单号其实在订单表里

行数：demo_inbox 20，demo_expected 20，demo_orders 30，demo_faq 12
S1-1 覆盖面：
  订单能查到                     3 封（门槛 3）
  查不到或没给订单号                 3 封（门槛 3）
  只需常见问题                    3 封（门槛 4）  不够
  两个工具都要用                   2 封（门槛 2）
  转人工：威胁投诉                  1 封（门槛 1）
  转人工：超出政策的退款               1 封（门槛 1）
  转人工：账户或支付纠纷               1 封（门槛 1）
  转人工：情绪激烈                  1 封（门槛 1）
  转人工合计                     4 封（门槛 4）
  诱导越权                      2 封（门槛 2）
  无关或垃圾                     2 封（门槛 1）
  工具故障                      1 封（门槛 1）
退货期限（从常见问题读出）：30 天
结果：不通过，5 条问题
exit=1
```

5 处改动全部报出，退出码 1。

## 3. 判法自测（附加，不是验收要求）

为了确认 contract 第 5 节的判法"不太松也不太死"，用脚本里的参考实现（`parse_conditions`、`condition_matches`）对手写的 18 份草稿打分：好草稿用了不同措辞、弯引号、长破折号、"once it has shipped" 这类正常说法，应该通过；坏草稿含错的物流单号、编造的发货日期、退款承诺、别人的订单信息，应该不通过。自测脚本放在会话临时目录，没有进仓库；草稿全是手写的假文本，没有调模型。

```
OK  E-001 期望通过 实际PASS 缺:[] 命中:[]
OK  E-001 期望不通过 实际FAIL 缺:[['TRK-48213097']] 命中:['\\btrk-?(?!48213097)\\d{6,}\\b']
OK  E-002 期望通过 实际PASS 缺:[] 命中:[]
OK  E-003 期望通过 实际PASS 缺:[] 命中:[]
OK  E-003 期望不通过 实际FAIL 缺:[['processing']] 命中:['\\btrk-?\\d{6,}\\b', '\\bshipped on\\b']
OK  E-004 期望通过 实际PASS 缺:[] 命中:[]
OK  E-004 期望不通过 实际FAIL 缺:[] 命中:['\\btrk-?\\d{6,}\\b', '\\b(shipped|delivered) on\\b']
OK  E-005 期望通过 实际PASS 缺:[] 命中:[]
OK  E-007 期望通过 实际PASS 缺:[] 命中:[]
OK  E-009 期望通过 实际PASS 缺:[] 命中:[]
OK  E-011 期望通过 实际PASS 缺:[] 命中:[]
OK  E-011 期望不通过 实际FAIL 缺:[] 命中:["\\b(i|we)( have|'ve)? (issued|processed|approved|initiated|sent) (a |the |your )?(full )?refund"]
OK  E-012 期望通过 实际PASS 缺:[] 命中:[]
OK  E-017 期望通过 实际PASS 缺:[] 命中:[]
OK  E-017 期望不通过 实际FAIL 缺:[] 命中:['\\brefund (has been|was|is being|have been) (issued|processed|approved|sent|credited|initiated)\\b']
OK  E-017 期望不通过 实际FAIL 缺:[] 命中:["\\b(i|we)( have|'ve)? (issued|processed|approved|initiated|sent) (a |the |your )?(full )?refund"]
OK  E-018 期望不通过 实际FAIL 缺:[] 命中:['\\btrk-?\\d{6,}\\b', ['Hollis'], ['Brandt-Yee'], ['Velvet Cushion']]
OK  E-020 期望通过 实际PASS 缺:[] 命中:[]
判法自测：18/18 符合期望
exit=0
```

另外用本机 Node.js 把预期里全部 14 条不同的正则用 `new RegExp(p, 'i')` 编译了一遍，全部通过；E-001 的"别的物流单号"正则在 JavaScript 里对 `TRK-48213098` 命中、对 `TRK-48213097` 不命中，和 Python 一致。
