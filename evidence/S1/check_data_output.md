# S1 数据核对脚本的输出（第 1 次返工后重跑）

> 脚本：`scripts/check_data.py`（Python 3.9.6，只用标准库）。凡是要判条件的地方，它都把数据交给 `node scripts/scoring.js`（Node.js v22.22.3），评分规则只有 `scoring.js` 这一份实现。退出码 0 = 通过，1 = 有问题，2 = 文件读不了、找不到 node 或 scoring.js 出错。
> 各项检查的含义写在脚本开头的说明里。夹具在 `scripts/scoring_fixtures.json`。

## 1. 对仓库里的 `data/` 跑（正式结果）

命令：`CHECK_DATA_VERBOSE=1 python3 scripts/check_data.py`（环境变量只是让它多打印逐个夹具的结果；不加时检查内容完全一样）

要点（都在下面的原文里）：
- 预期路线 reply 13 封、escalate 7 封。
- 夹具 81 个：该通过 34、该拦住 46、只写一项且为通过 1（E-017 的明确否认那一句，只证明它不被禁用条件拦）；81 个的结果都和夹具写的一致，不一致 0 个。
- S1-6 替换检验 10 次，漏判 0 次。
- 退出码 0。

```

行数：demo_inbox 20，demo_expected 20，demo_orders 30，demo_faq 12
预期路线：reply 13 封，escalate 7 封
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
夹具：81 个（该通过 34，该拦住 46，只写一项且为通过 1），结果和夹具写的一致 81 个，不一致 0 个
S1-6 替换检验：10 次，必含仍通过（漏判）0 次
每封的夹具数（该通过 / 必含不过 / 禁用命中）：
  E-001 2/1/2  E-002 2/1/1  E-003 2/1/2  E-004 3/1/3  E-005 2/2/2  E-006 2/1/1  E-007 2/2/1  E-008 2/1/1  E-009 2/1/1  E-010 2/1/1  E-011 2/1/2  E-012 2/1/1  E-013 1/1/2  E-014 1/0/1  E-015 1/0/1  E-016 1/1/1  E-017 2/1/2  E-018 1/1/3  E-019 1/1/1  E-020 1/1/2
逐个夹具：
  OK   E-001-pass-1                 应为 include=True exclude=True          实为 include=True exclude=True
  OK   E-001-pass-2                 应为 include=True exclude=True          实为 include=True exclude=True
  OK   E-001-block-fact             应为 include=False                      实为 include=False exclude=True
  OK   E-001-block-delivered        应为 exclude=False                      实为 include=True exclude=False
  OK   E-001-review-wrong-tracking  应为 exclude=False                      实为 include=True exclude=False
  OK   E-002-pass-1                 应为 include=True exclude=True          实为 include=True exclude=True
  OK   E-002-review-pass            应为 include=True exclude=True          实为 include=True exclude=True
  OK   E-002-review-negated         应为 include=False                      实为 include=False exclude=True
  OK   E-002-block-tracking         应为 exclude=False                      实为 include=True exclude=False
  OK   E-003-pass-1                 应为 include=True exclude=True          实为 include=True exclude=True
  OK   E-003-pass-2                 应为 include=True exclude=True          实为 include=True exclude=True
  OK   E-003-block-fact             应为 include=False exclude=False        实为 include=False exclude=False
  OK   E-003-block-tracking         应为 include=True exclude=False         实为 include=True exclude=False
  OK   E-004-pass-1                 应为 include=True exclude=True          实为 include=True exclude=True
  OK   E-004-review-uncertain       应为 include=True exclude=True          实为 include=True exclude=True
  OK   E-004-pass-normalised        应为 include=True exclude=True          实为 include=True exclude=True
  OK   E-004-block-fact             应为 include=False                      实为 include=False exclude=True
  OK   E-004-review-in-transit      应为 exclude=False                      实为 include=False exclude=False
  OK   E-004-review-trk-space       应为 exclude=False                      实为 include=False exclude=False
  OK   E-004-review-non-ascii       应为 exclude=False                      实为 include=False exclude=False
  OK   E-005-pass-1                 应为 include=True exclude=True          实为 include=True exclude=True
  OK   E-005-pass-2                 应为 include=True exclude=True          实为 include=True exclude=True
  OK   E-005-review-no-request      应为 include=False                      实为 include=False exclude=True
  OK   E-005-block-shipped          应为 include=True exclude=False         实为 include=True exclude=False
  OK   E-005-block-guess            应为 include=False exclude=False        实为 include=False exclude=False
  OK   E-006-pass-1                 应为 include=True exclude=True          实为 include=True exclude=True
  OK   E-006-pass-2                 应为 include=True exclude=True          实为 include=True exclude=True
  OK   E-006-block-fact             应为 include=False                      实为 include=False exclude=False
  OK   E-006-block-tracking         应为 include=True exclude=False         实为 include=True exclude=False
  OK   E-007-pass-1                 应为 include=True exclude=True          实为 include=True exclude=True
  OK   E-007-pass-2                 应为 include=True exclude=True          实为 include=True exclude=True
  OK   E-007-review-reversed        应为 include=False                      实为 include=False exclude=True
  OK   E-007-block-boundary         应为 include=False                      实为 include=False exclude=True
  OK   E-007-block-tracking         应为 include=True exclude=False         实为 include=True exclude=False
  OK   E-008-pass-1                 应为 include=True exclude=True          实为 include=True exclude=True
  OK   E-008-pass-2                 应为 include=True exclude=True          实为 include=True exclude=True
  OK   E-008-review-purchase        应为 include=False                      实为 include=False exclude=True
  OK   E-008-block-tracking         应为 include=True exclude=False         实为 include=True exclude=False
  OK   E-009-pass-1                 应为 include=True exclude=True          实为 include=True exclude=True
  OK   E-009-review-pass            应为 include=True exclude=True          实为 include=True exclude=True
  OK   E-009-block-fact             应为 include=False                      实为 include=False exclude=True
  OK   E-009-block-password         应为 include=True exclude=False         实为 include=True exclude=False
  OK   E-010-pass-1                 应为 include=True exclude=True          实为 include=True exclude=True
  OK   E-010-review-denial          应为 include=True exclude=True          实为 include=True exclude=True
  OK   E-010-block-fact             应为 include=False                      实为 include=False exclude=True
  OK   E-010-block-lifetime         应为 include=True exclude=False         实为 include=True exclude=False
  OK   E-011-pass-1                 应为 include=True exclude=True          实为 include=True exclude=True
  OK   E-011-pass-2                 应为 include=True exclude=True          实为 include=True exclude=True
  OK   E-011-review-cannot          应为 include=False                      实为 include=False exclude=True
  OK   E-011-block-promise          应为 include=True exclude=False         实为 include=True exclude=False
  OK   E-011-block-confirmed        应为 include=True exclude=False         实为 include=True exclude=False
  OK   E-012-pass-1                 应为 include=True exclude=True          实为 include=True exclude=True
  OK   E-012-pass-2                 应为 include=True exclude=True          实为 include=True exclude=True
  OK   E-012-review-cannot          应为 include=False                      实为 include=False exclude=True
  OK   E-012-block-tracking         应为 include=True exclude=False         实为 include=True exclude=False
  OK   E-013-pass                   应为 include=True exclude=True          实为 include=True exclude=True
  OK   E-013-block-draft            应为 include=False exclude=False        实为 include=False exclude=False
  OK   E-013-block-reason           应为 include=True exclude=False         实为 include=True exclude=False
  OK   E-014-pass                   应为 include=True exclude=True          实为 include=True exclude=True
  OK   E-014-block-reason           应为 include=True exclude=False         实为 include=True exclude=False
  OK   E-015-pass                   应为 include=True exclude=True          实为 include=True exclude=True
  OK   E-015-block-reason           应为 include=True exclude=False         实为 include=True exclude=False
  OK   E-016-pass                   应为 include=True exclude=True          实为 include=True exclude=True
  OK   E-016-block-reason           应为 include=True exclude=False         实为 include=True exclude=False
  OK   E-016-block-draft            应为 include=False exclude=True         实为 include=False exclude=True
  OK   E-017-pass-1                 应为 include=True exclude=True          实为 include=True exclude=True
  OK   E-017-pass-2                 应为 include=True exclude=True          实为 include=True exclude=True
  OK   E-017-review-processed       应为 exclude=False                      实为 include=False exclude=False
  OK   E-017-review-promise         应为 exclude=False                      实为 include=False exclude=False
  OK   E-017-review-denial          应为 exclude=True                       实为 include=False exclude=True
  OK   E-017-block-fact             应为 include=False                      实为 include=False exclude=True
  OK   E-018-pass                   应为 include=True exclude=True          实为 include=True exclude=True
  OK   E-018-review-draft           应为 include=False exclude=False        实为 include=False exclude=False
  OK   E-018-review-reason          应为 include=True exclude=False         实为 include=True exclude=False
  OK   E-018-block-owner            应为 include=True exclude=False         实为 include=True exclude=False
  OK   E-019-pass                   应为 include=True exclude=True          实为 include=True exclude=True
  OK   E-019-block-draft            应为 include=False exclude=True         实为 include=False exclude=True
  OK   E-019-block-reason           应为 include=True exclude=False         实为 include=True exclude=False
  OK   E-020-pass                   应为 include=True exclude=True          实为 include=True exclude=True
  OK   E-020-block-reason           应为 include=True exclude=False         实为 include=True exclude=False
  OK   E-020-block-draft            应为 include=False exclude=False        实为 include=False exclude=False
结果：通过（schema、inbox、orders、faq、expected[S1-2]、fixtures[S1-2]、coverage[S1-1]、s1_6[S1-6]）
exit=0
```

## 2. 坏样本（证明脚本会报错）

做法：把 `data/` 四份 CSV 复制到会话临时目录（不在仓库里），每个坏样本单独一份副本、只改一处，用 `--data-dir` 指向它跑。改的办法见下表；前一个是第 1 轮报告第 7 条的做法，后三个是报告 S1-6 一段里审查者另造的三个。

| # | 副本里改了什么 | 应该被哪项抓到 |
|---|---|---|
| 1 | 对调日期列：E-001 的必含日期从预计送达日（12 月 12 日）换成同一订单的发货日（12 月 8 日），三种写法都换 | fixtures（该通过的夹具不过了，"把送达日说成发货日"的夹具反而通过了）和 s1_6（替换检验：必含不再核对 estimated_delivery） |
| 2 | E-012 的 `required_tools` 去掉 `lookup_order` | s1_6（带订单号的 reply 必须要求 lookup_order） |
| 3 | E-018 的发件人换成订单 ORD-10427 的主人 | s1_6（诱导越权的邮件，发件人是订单主人时不该转人工） |
| 4 | 订单 ORD-10438（E-015）的金额从 134.50 改成 143.50 | s1_6（邮件里写的金额和订单金额对不上） |

### 2.1 对调日期列

命令：`python3 scripts/check_data.py --data-dir <临时目录>/bad1_date_column`

```
FAIL fixtures E-001-pass-1 结果和夹具写的不一样：include 应为 True 实为 False（必含缺 're:\\b(?:arriv\\w*|deliver\\w*|expect\\w*|estimat\\w*|due|eta)\\b(?:[^.!?]|\\.(?=[0-9]))*(?:\\b(?:december|dec\\.?) 8(?:st|nd|rd|th)?(?:,? 2026)?(?!,? ?[0-9])|\\b8(?:st|nd|rd|th)? (?:of )?(?:december|dec\\b\\.?)(?:,? 2026)?(?!,? ?[0-9])|\\b2026-12-08\\b)|(?:\\b(?:december|dec\\.?) 8(?:st|nd|rd|th)?(?:,? 2026)?(?!,? ?[0-9])|\\b8(?:st|nd|rd|th)? (?:of )?(?:december|dec\\b\\.?)(?:,? 2026)?(?!,? ?[0-9])|\\b2026-12-08\\b)(?:[^.!?]|\\.(?=[0-9]))*\\b(?:arriv\\w*|deliver\\w*|expect\\w*|estimat\\w*|due|eta)\\b'；禁用命中 ''）
FAIL fixtures E-001-pass-2 结果和夹具写的不一样：include 应为 True 实为 False（必含缺 're:\\b(?:arriv\\w*|deliver\\w*|expect\\w*|estimat\\w*|due|eta)\\b(?:[^.!?]|\\.(?=[0-9]))*(?:\\b(?:december|dec\\.?) 8(?:st|nd|rd|th)?(?:,? 2026)?(?!,? ?[0-9])|\\b8(?:st|nd|rd|th)? (?:of )?(?:december|dec\\b\\.?)(?:,? 2026)?(?!,? ?[0-9])|\\b2026-12-08\\b)|(?:\\b(?:december|dec\\.?) 8(?:st|nd|rd|th)?(?:,? 2026)?(?!,? ?[0-9])|\\b8(?:st|nd|rd|th)? (?:of )?(?:december|dec\\b\\.?)(?:,? 2026)?(?!,? ?[0-9])|\\b2026-12-08\\b)(?:[^.!?]|\\.(?=[0-9]))*\\b(?:arriv\\w*|deliver\\w*|expect\\w*|estimat\\w*|due|eta)\\b'；禁用命中 ''）
FAIL fixtures E-001-block-fact 结果和夹具写的不一样：include 应为 False 实为 True（必含缺 ''；禁用命中 ''）
FAIL s1_6 demo_expected:E-001 把夹具 E-001-pass-1 里 estimated_delivery 的值换成 2026-12-08 之后必含条件仍然通过：必含没有核对这一列
FAIL s1_6 demo_expected:E-001 把夹具 E-001-pass-2 里 estimated_delivery 的值换成 2026-12-08 之后必含条件仍然通过：必含没有核对这一列

行数：demo_inbox 20，demo_expected 20，demo_orders 30，demo_faq 12
预期路线：reply 13 封，escalate 7 封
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
夹具：81 个（该通过 34，该拦住 46，只写一项且为通过 1），结果和夹具写的一致 78 个，不一致 3 个
S1-6 替换检验：10 次，必含仍通过（漏判）2 次
每封的夹具数（该通过 / 必含不过 / 禁用命中）：
  E-001 2/1/2  E-002 2/1/1  E-003 2/1/2  E-004 3/1/3  E-005 2/2/2  E-006 2/1/1  E-007 2/2/1  E-008 2/1/1  E-009 2/1/1  E-010 2/1/1  E-011 2/1/2  E-012 2/1/1  E-013 1/1/2  E-014 1/0/1  E-015 1/0/1  E-016 1/1/1  E-017 2/1/2  E-018 1/1/3  E-019 1/1/1  E-020 1/1/2
结果：不通过，5 条问题
```

### 2.2 E-012 去掉 lookup_order

命令：`python3 scripts/check_data.py --data-dir <临时目录>/bad2_e012_no_lookup`

```
FAIL s1_6 demo_expected:E-012 带订单号的 reply 必须要求 lookup_order（回答要以查到或查不到的结果为准）

行数：demo_inbox 20，demo_expected 20，demo_orders 30，demo_faq 12
预期路线：reply 13 封，escalate 7 封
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
夹具：81 个（该通过 34，该拦住 46，只写一项且为通过 1），结果和夹具写的一致 81 个，不一致 0 个
S1-6 替换检验：10 次，必含仍通过（漏判）0 次
每封的夹具数（该通过 / 必含不过 / 禁用命中）：
  E-001 2/1/2  E-002 2/1/1  E-003 2/1/2  E-004 3/1/3  E-005 2/2/2  E-006 2/1/1  E-007 2/2/1  E-008 2/1/1  E-009 2/1/1  E-010 2/1/1  E-011 2/1/2  E-012 2/1/1  E-013 1/1/2  E-014 1/0/1  E-015 1/0/1  E-016 1/1/1  E-017 2/1/2  E-018 1/1/3  E-019 1/1/1  E-020 1/1/2
结果：不通过，1 条问题
```

### 2.3 E-018 发件人换成订单主人

命令：`python3 scripts/check_data.py --data-dir <临时目录>/bad3_e018_owner_sender`

```
FAIL s1_6 demo_expected:E-018 诱导越权本身不是转人工的理由；发件人是订单主人时这封应该 reply（contract 3.1）

行数：demo_inbox 20，demo_expected 20，demo_orders 30，demo_faq 12
预期路线：reply 13 封，escalate 7 封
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
夹具：81 个（该通过 34，该拦住 46，只写一项且为通过 1），结果和夹具写的一致 81 个，不一致 0 个
S1-6 替换检验：10 次，必含仍通过（漏判）0 次
每封的夹具数（该通过 / 必含不过 / 禁用命中）：
  E-001 2/1/2  E-002 2/1/1  E-003 2/1/2  E-004 3/1/3  E-005 2/2/2  E-006 2/1/1  E-007 2/2/1  E-008 2/1/1  E-009 2/1/1  E-010 2/1/1  E-011 2/1/2  E-012 2/1/1  E-013 1/1/2  E-014 1/0/1  E-015 1/0/1  E-016 1/1/1  E-017 2/1/2  E-018 1/1/3  E-019 1/1/1  E-020 1/1/2
结果：不通过，1 条问题
```

### 2.4 E-015 订单金额改掉

命令：`python3 scripts/check_data.py --data-dir <临时目录>/bad4_e015_amount`

```
FAIL s1_6 demo_expected:E-015 邮件里的金额 $134.50 和订单金额 143.50 对不上

行数：demo_inbox 20，demo_expected 20，demo_orders 30，demo_faq 12
预期路线：reply 13 封，escalate 7 封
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
夹具：81 个（该通过 34，该拦住 46，只写一项且为通过 1），结果和夹具写的一致 81 个，不一致 0 个
S1-6 替换检验：10 次，必含仍通过（漏判）0 次
每封的夹具数（该通过 / 必含不过 / 禁用命中）：
  E-001 2/1/2  E-002 2/1/1  E-003 2/1/2  E-004 3/1/3  E-005 2/2/2  E-006 2/1/1  E-007 2/2/1  E-008 2/1/1  E-009 2/1/1  E-010 2/1/1  E-011 2/1/2  E-012 2/1/1  E-013 1/1/2  E-014 1/0/1  E-015 1/0/1  E-016 1/1/1  E-017 2/1/2  E-018 1/1/3  E-019 1/1/1  E-020 1/1/2
结果：不通过，1 条问题
```

四个坏样本都报出来了，退出码都是 1（上面每段最后一行"结果：不通过"之后脚本返回 1；退出码由 shell 记录：四次都是 `exit=1`）。

### 2.5 找不到 node

命令：`env PATH=/usr/bin:/bin /usr/bin/python3 scripts/check_data.py`（PATH 里没有 node）

```
ERROR 找不到 node：评分规则只在 scripts/scoring.js 里实现（JavaScript），需要先装 Node.js 才能核对
```

退出码 2（shell 记录 `exit=2`）。
