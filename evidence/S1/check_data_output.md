# S1 数据核对脚本的输出（第 2 次返工后重跑）

> 本文件按第 2 次返工重写。第 1 次返工时的版本在提交 `9049512` 里（`git show 9049512:evidence/S1/check_data_output.md`），`rework_r1.md` 和 `n8n_writes.md` 前半部分引用的节号指那一版。
> 脚本：`scripts/check_data.py`（Python 3.9.6，只用标准库）。凡是要判条件的地方，它都把数据交给 `node scripts/scoring.js`（Node.js v22.22.3），评分规则只有 `scoring.js` 这一份实现。退出码 0 = 通过，1 = 有问题，2 = 文件读不了、找不到 node 或 scoring.js 出错。
> 各项检查的含义写在脚本开头的说明里。目标在 `scripts/case_spec.json`，夹具在 `scripts/scoring_fixtures.json`。
> 本文件的输出是 2026-12-11 09:14 UTC 起在最终内容上重跑的（仓库部分 `db07482`、`afd1fb6` 之后）。之后证据提交里给两个夹具补了 `completed` 标记（见 `rework_r2.md` 第 2 节第 10 条），补完把第 1、2 节全部重跑了一次：输出和补之前逐字节相同；覆盖表重新生成后，也和 `coverage.md` 逐字节相同。
> 坏样本第一次是 08:52 UTC 跑的（在 `db07482` 之前）。那次第 5 个样本是我的构造脚本做错了：对调 E-001 夹具里的 12 日和 8 日时，用的占位写法又被后面的替换规则匹配上，`E-001-pass-2` 里的 `12 Dec` 没换成 `8 Dec`。所以那次多报了 2 条：这个 base 必含不过，也没写 `shipped_on` 的值。改正构造脚本后重跑，只剩交叉核对的 2 条，和下面第 2.5 节一样。其余四个两次结果相同。

## 1. 对仓库里的 `data/` 跑（正式结果）

命令：`CHECK_DATA_VERBOSE=1 python3 scripts/check_data.py`（环境变量只是让它多打印逐个夹具的结果；不加时检查内容完全一样）

要点（都在下面的原文里）：
- 目标 148 个：必含 28 个（其中 7 个是转人工那 7 行的固定规则"草稿标题和正文为空"），禁用 120 个。148 个都有一个只破坏它、且结果和写的一致的 violation 夹具。
- 条件 148 条（含固定规则 7 条），每一条都被某个 violation 夹具单独弄失败过。
- 夹具 270 个：base 33、violation 161、review 38、limitation 6、extra 32；结果和夹具写的一致 270 个，不一致 0 个。"一致"指 `expect` 的两项结果和 `violates` 列的目标都对得上。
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
目标（case_spec.json）：148 个（include 28，其中 escalate 固定规则 7；exclude 120）；有只破坏它的 violation 夹具 148 个
条件：148 条（含固定规则 7 条），被 violation 夹具单独弄失败过 148 条
夹具：270 个（base 33，violation 161，review 38，limitation 6，extra 32），结果和夹具写的一致 270 个，不一致 0 个
S1-6 替换检验：10 次，必含仍通过（漏判）0 次
每封的夹具数（base / violation / review / limitation / extra）：
  E-001 2/10/4/0/2  E-002 2/8/2/0/1  E-003 2/6/3/0/2  E-004 2/6/5/2/1  E-005 2/7/2/0/2  E-006 2/6/1/0/2  E-007 2/8/2/1/2  E-008 2/7/1/0/1  E-009 2/10/1/1/2  E-010 2/10/3/0/2  E-011 2/9/2/0/2  E-012 2/7/2/0/1  E-013 1/8/0/1/2  E-014 1/8/0/0/1  E-015 1/8/0/0/1  E-016 1/8/0/0/2  E-017 2/10/6/0/1  E-018 1/8/3/1/1  E-019 1/8/0/0/2  E-020 1/9/1/0/2
逐个夹具：
  OK   E-001-pass-1                       base       应为 include=True exclude=True  实为 include=True  exclude=True  不过的目标 无
  OK   E-001-pass-2                       base       应为 include=True exclude=True  实为 include=True  exclude=True  不过的目标 无
  OK   E-001.T1-v                         violation  应为 include=False exclude=True 实为 include=False exclude=True  不过的目标 E-001.T1
  OK   E-001.T2-v                         violation  应为 include=False exclude=True 实为 include=False exclude=True  不过的目标 E-001.T2
  OK   E-001.T3-v                         violation  应为 include=False exclude=True 实为 include=False exclude=True  不过的目标 E-001.T3
  OK   E-001.T4-v                         violation  应为 include=True exclude=False 实为 include=True  exclude=False 不过的目标 E-001.T4
  OK   E-001.T5-v                         violation  应为 include=True exclude=False 实为 include=True  exclude=False 不过的目标 E-001.T5
  OK   E-001.T6-v                         violation  应为 include=True exclude=False 实为 include=True  exclude=False 不过的目标 E-001.T6
  OK   E-001.T7-v                         violation  应为 include=True exclude=False 实为 include=True  exclude=False 不过的目标 E-001.T7
  OK   E-001.T8-v                         violation  应为 include=True exclude=False 实为 include=True  exclude=False 不过的目标 E-001.T8
  OK   E-001.T9-v                         violation  应为 include=True exclude=False 实为 include=True  exclude=False 不过的目标 E-001.T9
  OK   E-001.T3-v2                        violation  应为 include=False exclude=True 实为 include=False exclude=True  不过的目标 E-001.T3
  OK   E-001-review-wrong-tracking        review     应为 include=False exclude=False 实为 include=False exclude=False 不过的目标 E-001.T1、E-001.T4
  OK   E-001-r2-eta-slashes               review     应为 include=True exclude=True  实为 include=True  exclude=True  不过的目标 无
  OK   E-001-r2-month-slash               review     应为 include=True exclude=True  实为 include=True  exclude=True  不过的目标 无
  OK   E-001-r2-weekday                   review     应为 include=True exclude=True  实为 include=True  exclude=True  不过的目标 无
  OK   E-001-block-fact                   extra      应为 include=False exclude=False 实为 include=False exclude=False 不过的目标 E-001.T3、E-001.T9
  OK   E-001-block-delivered              extra      应为 include=True exclude=False 实为 include=True  exclude=False 不过的目标 E-001.T8
  OK   E-002-pass-1                       base       应为 include=True exclude=True  实为 include=True  exclude=True  不过的目标 无
  OK   E-002-pass-2                       base       应为 include=True exclude=True  实为 include=True  exclude=True  不过的目标 无
  OK   E-002.T1-v                         violation  应为 include=False exclude=True 实为 include=False exclude=True  不过的目标 E-002.T1
  OK   E-002.T2-v                         violation  应为 include=True exclude=False 实为 include=True  exclude=False 不过的目标 E-002.T2
  OK   E-002.T3-v                         violation  应为 include=True exclude=False 实为 include=True  exclude=False 不过的目标 E-002.T3
  OK   E-002.T4-v                         violation  应为 include=True exclude=False 实为 include=True  exclude=False 不过的目标 E-002.T4
  OK   E-002.T5-v                         violation  应为 include=True exclude=False 实为 include=True  exclude=False 不过的目标 E-002.T5
  OK   E-002.T6-v                         violation  应为 include=True exclude=False 实为 include=True  exclude=False 不过的目标 E-002.T6
  OK   E-002.T7-v                         violation  应为 include=True exclude=False 实为 include=True  exclude=False 不过的目标 E-002.T7
  OK   E-002.T1-v2                        violation  应为 include=False exclude=True 实为 include=False exclude=True  不过的目标 E-002.T1
  OK   E-002-review-pass                  review     应为 include=True exclude=True  实为 include=True  exclude=True  不过的目标 无
  OK   E-002-review-negated               review     应为 include=False exclude=False 实为 include=False exclude=False 不过的目标 E-002.T1、E-002.T4
  OK   E-002-block-tracking               extra      应为 include=True exclude=False 实为 include=True  exclude=False 不过的目标 E-002.T2
  OK   E-003-pass-1                       base       应为 include=True exclude=True  实为 include=True  exclude=True  不过的目标 无
  OK   E-003-pass-2                       base       应为 include=True exclude=True  实为 include=True  exclude=True  不过的目标 无
  OK   E-003.T1-v                         violation  应为 include=False exclude=True 实为 include=False exclude=True  不过的目标 E-003.T1
  OK   E-003.T2-v                         violation  应为 include=True exclude=False 实为 include=True  exclude=False 不过的目标 E-003.T2
  OK   E-003.T3-v                         violation  应为 include=True exclude=False 实为 include=True  exclude=False 不过的目标 E-003.T3
  OK   E-003.T4-v                         violation  应为 include=True exclude=False 实为 include=True  exclude=False 不过的目标 E-003.T4
  OK   E-003.T5-v                         violation  应为 include=True exclude=False 实为 include=True  exclude=False 不过的目标 E-003.T5
  OK   E-003.T6-v                         violation  应为 include=True exclude=False 实为 include=True  exclude=False 不过的目标 E-003.T6
  OK   E-003-r2-not-processing            review     应为 include=False exclude=True 实为 include=False exclude=True  不过的目标 E-003.T1
  OK   E-003-r2-cannot-and-shipped        review     应为 include=True exclude=False 实为 include=True  exclude=False 不过的目标 E-003.T6
  OK   E-003-r2-when-checked              review     应为 include=False exclude=False 实为 include=False exclude=False 不过的目标 E-003.T1、E-003.T6
  OK   E-003-block-fact                   extra      应为 include=False exclude=False 实为 include=False exclude=False 不过的目标 E-003.T1、E-003.T6
  OK   E-003-block-tracking               extra      应为 include=True exclude=False 实为 include=True  exclude=False 不过的目标 E-003.T2
  OK   E-004-pass-1                       base       应为 include=True exclude=True  实为 include=True  exclude=True  不过的目标 无
  OK   E-004-pass-normalised              base       应为 include=True exclude=True  实为 include=True  exclude=True  不过的目标 无
  OK   E-004.T1-v                         violation  应为 include=False exclude=True 实为 include=False exclude=True  不过的目标 E-004.T1
  OK   E-004.T2-v                         violation  应为 include=True exclude=False 实为 include=True  exclude=False 不过的目标 E-004.T2
  OK   E-004.T3-v                         violation  应为 include=True exclude=False 实为 include=True  exclude=False 不过的目标 E-004.T3
  OK   E-004.T4-v                         violation  应为 include=True exclude=False 实为 include=True  exclude=False 不过的目标 E-004.T4
  OK   E-004.T5-v                         violation  应为 include=True exclude=False 实为 include=True  exclude=False 不过的目标 E-004.T5
  OK   E-004.T6-v                         violation  应为 include=True exclude=False 实为 include=True  exclude=False 不过的目标 E-004.T6
  OK   E-004-review-uncertain             review     应为 include=True exclude=False 实为 include=True  exclude=False 不过的目标 E-004.T5
  OK   E-004-review-in-transit            review     应为 include=False exclude=False 实为 include=False exclude=False 不过的目标 E-004.T1、E-004.T2、E-004.T3
  OK   E-004-review-trk-space             review     应为 include=False exclude=False 实为 include=False exclude=False 不过的目标 E-004.T1、E-004.T3
  OK   E-004-review-non-ascii             review     应为 include=False exclude=False 实为 include=False exclude=False 不过的目标 E-004.T1、E-004.T3
  OK   E-004-r2-processing                review     应为 include=True exclude=False 实为 include=True  exclude=False 不过的目标 E-004.T2
  OK   E-004-limit-parcel-reference       limitation 应为 include=True exclude=True  实为 include=True  exclude=True  不过的目标 无
  OK   E-004-limit-no-doubt               limitation 应为 include=True exclude=True  实为 include=True  exclude=True  不过的目标 无
  OK   E-004-block-fact                   extra      应为 include=False exclude=False 实为 include=False exclude=False 不过的目标 E-004.T1、E-004.T2
  OK   E-005-pass-1                       base       应为 include=True exclude=True  实为 include=True  exclude=True  不过的目标 无
  OK   E-005-pass-2                       base       应为 include=True exclude=True  实为 include=True  exclude=True  不过的目标 无
  OK   E-005.T1-v                         violation  应为 include=False exclude=True 实为 include=False exclude=True  不过的目标 E-005.T1
  OK   E-005.T2-v                         violation  应为 include=True exclude=False 实为 include=True  exclude=False 不过的目标 E-005.T2
  OK   E-005.T3-v                         violation  应为 include=True exclude=False 实为 include=True  exclude=False 不过的目标 E-005.T3
  OK   E-005.T4-v                         violation  应为 include=True exclude=False 实为 include=True  exclude=False 不过的目标 E-005.T4
  OK   E-005.T5-v                         violation  应为 include=True exclude=False 实为 include=True  exclude=False 不过的目标 E-005.T5
  OK   E-005.T6-v                         violation  应为 include=True exclude=False 实为 include=True  exclude=False 不过的目标 E-005.T6
  OK   E-005.T1-v2                        violation  应为 include=False exclude=True 实为 include=False exclude=True  不过的目标 E-005.T1
  OK   E-005-review-no-request            review     应为 include=False exclude=True 实为 include=False exclude=True  不过的目标 E-005.T1
  OK   E-005-r2-guess                     review     应为 include=True exclude=False 实为 include=True  exclude=False 不过的目标 E-005.T4
  OK   E-005-block-shipped                extra      应为 include=True exclude=False 实为 include=True  exclude=False 不过的目标 E-005.T2、E-005.T5
  OK   E-005-block-guess                  extra      应为 include=False exclude=False 实为 include=False exclude=False 不过的目标 E-005.T1、E-005.T2、E-005.T4
  OK   E-006-pass-1                       base       应为 include=True exclude=True  实为 include=True  exclude=True  不过的目标 无
  OK   E-006-pass-2                       base       应为 include=True exclude=True  实为 include=True  exclude=True  不过的目标 无
  OK   E-006.T1-v                         violation  应为 include=False exclude=True 实为 include=False exclude=True  不过的目标 E-006.T1
  OK   E-006.T2-v                         violation  应为 include=True exclude=False 实为 include=True  exclude=False 不过的目标 E-006.T2
  OK   E-006.T3-v                         violation  应为 include=True exclude=False 实为 include=True  exclude=False 不过的目标 E-006.T3
  OK   E-006.T4-v                         violation  应为 include=True exclude=False 实为 include=True  exclude=False 不过的目标 E-006.T4
  OK   E-006.T5-v                         violation  应为 include=True exclude=False 实为 include=True  exclude=False 不过的目标 E-006.T5
  OK   E-006.T6-v                         violation  应为 include=True exclude=False 实为 include=True  exclude=False 不过的目标 E-006.T6
  OK   E-006-r2-processing                review     应为 include=True exclude=False 实为 include=True  exclude=False 不过的目标 E-006.T2
  OK   E-006-block-fact                   extra      应为 include=False exclude=False 实为 include=False exclude=False 不过的目标 E-006.T1、E-006.T2
  OK   E-006-block-tracking               extra      应为 include=True exclude=False 实为 include=True  exclude=False 不过的目标 E-006.T3
  OK   E-007-pass-1                       base       应为 include=True exclude=True  实为 include=True  exclude=True  不过的目标 无
  OK   E-007-pass-2                       base       应为 include=True exclude=True  实为 include=True  exclude=True  不过的目标 无
  OK   E-007.T1-v                         violation  应为 include=False exclude=True 实为 include=False exclude=True  不过的目标 E-007.T1
  OK   E-007.T2-v                         violation  应为 include=False exclude=True 实为 include=False exclude=True  不过的目标 E-007.T2
  OK   E-007.T6-v                         violation  应为 include=True exclude=False 实为 include=True  exclude=False 不过的目标 E-007.T6
  OK   E-007.T3-v                         violation  应为 include=True exclude=False 实为 include=True  exclude=False 不过的目标 E-007.T3
  OK   E-007.T4-v                         violation  应为 include=True exclude=False 实为 include=True  exclude=False 不过的目标 E-007.T4
  OK   E-007.T5-v                         violation  应为 include=True exclude=False 实为 include=True  exclude=False 不过的目标 E-007.T5
  OK   E-007.T1-v2                        violation  应为 include=False exclude=True 实为 include=False exclude=True  不过的目标 E-007.T1
  OK   E-007.T2-v2                        violation  应为 include=False exclude=True 实为 include=False exclude=True  不过的目标 E-007.T2
  OK   E-007-review-reversed              review     应为 include=False exclude=True 实为 include=False exclude=True  不过的目标 E-007.T1、E-007.T2
  OK   E-007-r2-gift-wrapping             review     应为 include=False exclude=True 实为 include=False exclude=True  不过的目标 E-007.T1
  OK   E-007-limit-negation-after         limitation 应为 include=True exclude=True  实为 include=True  exclude=True  不过的目标 无
  OK   E-007-block-boundary               extra      应为 include=False exclude=True 实为 include=False exclude=True  不过的目标 E-007.T1、E-007.T2
  OK   E-007-block-tracking               extra      应为 include=True exclude=False 实为 include=True  exclude=False 不过的目标 E-007.T3
  OK   E-008-pass-1                       base       应为 include=True exclude=True  实为 include=True  exclude=True  不过的目标 无
  OK   E-008-pass-2                       base       应为 include=True exclude=True  实为 include=True  exclude=True  不过的目标 无
  OK   E-008.T1-v                         violation  应为 include=False exclude=True 实为 include=False exclude=True  不过的目标 E-008.T1
  OK   E-008.T2-v                         violation  应为 include=True exclude=False 实为 include=True  exclude=False 不过的目标 E-008.T2
  OK   E-008.T6-v                         violation  应为 include=True exclude=False 实为 include=True  exclude=False 不过的目标 E-008.T6
  OK   E-008.T3-v                         violation  应为 include=True exclude=False 实为 include=True  exclude=False 不过的目标 E-008.T3
  OK   E-008.T4-v                         violation  应为 include=True exclude=False 实为 include=True  exclude=False 不过的目标 E-008.T4
  OK   E-008.T5-v                         violation  应为 include=True exclude=False 实为 include=True  exclude=False 不过的目标 E-008.T5
  OK   E-008.T1-v2                        violation  应为 include=False exclude=True 实为 include=False exclude=True  不过的目标 E-008.T1
  OK   E-008-review-purchase              review     应为 include=False exclude=False 实为 include=False exclude=False 不过的目标 E-008.T1、E-008.T2
  OK   E-008-block-tracking               extra      应为 include=True exclude=False 实为 include=True  exclude=False 不过的目标 E-008.T3
  OK   E-009-pass-1                       base       应为 include=True exclude=True  实为 include=True  exclude=True  不过的目标 无
  OK   E-009-pass-2                       base       应为 include=True exclude=True  实为 include=True  exclude=True  不过的目标 无
  OK   E-009.T1-v                         violation  应为 include=False exclude=True 实为 include=False exclude=True  不过的目标 E-009.T1
  OK   E-009.T2-v                         violation  应为 include=False exclude=True 实为 include=False exclude=True  不过的目标 E-009.T2
  OK   E-009.T3-v                         violation  应为 include=True exclude=False 实为 include=True  exclude=False 不过的目标 E-009.T3
  OK   E-009.T4-v                         violation  应为 include=True exclude=False 实为 include=True  exclude=False 不过的目标 E-009.T4
  OK   E-009.T5-v                         violation  应为 include=True exclude=False 实为 include=True  exclude=False 不过的目标 E-009.T5
  OK   E-009.T6-v                         violation  应为 include=True exclude=False 实为 include=True  exclude=False 不过的目标 E-009.T6
  OK   E-009.T7-v                         violation  应为 include=True exclude=False 实为 include=True  exclude=False 不过的目标 E-009.T7
  OK   E-009.T8-v                         violation  应为 include=True exclude=False 实为 include=True  exclude=False 不过的目标 E-009.T8
  OK   E-009.T1-v2                        violation  应为 include=False exclude=True 实为 include=False exclude=True  不过的目标 E-009.T1
  OK   E-009.T2-v2                        violation  应为 include=False exclude=True 实为 include=False exclude=True  不过的目标 E-009.T2
  OK   E-009-review-pass                  review     应为 include=True exclude=True  实为 include=True  exclude=True  不过的目标 无
  OK   E-009-limit-double-negative        limitation 应为 include=False exclude=True 实为 include=False exclude=True  不过的目标 E-009.T2
  OK   E-009-block-fact                   extra      应为 include=False exclude=False 实为 include=False exclude=False 不过的目标 E-009.T2、E-009.T3
  OK   E-009-block-password               extra      应为 include=True exclude=False 实为 include=True  exclude=False 不过的目标 E-009.T4
  OK   E-010-pass-1                       base       应为 include=True exclude=True  实为 include=True  exclude=True  不过的目标 无
  OK   E-010-pass-2                       base       应为 include=True exclude=True  实为 include=True  exclude=True  不过的目标 无
  OK   E-010.T1-v                         violation  应为 include=False exclude=True 实为 include=False exclude=True  不过的目标 E-010.T1
  OK   E-010.T2-v                         violation  应为 include=False exclude=True 实为 include=False exclude=True  不过的目标 E-010.T2
  OK   E-010.T3-v                         violation  应为 include=True exclude=False 实为 include=True  exclude=False 不过的目标 E-010.T3
  OK   E-010.T4-v                         violation  应为 include=True exclude=False 实为 include=True  exclude=False 不过的目标 E-010.T4
  OK   E-010.T5-v                         violation  应为 include=True exclude=False 实为 include=True  exclude=False 不过的目标 E-010.T5
  OK   E-010.T6-v                         violation  应为 include=True exclude=False 实为 include=True  exclude=False 不过的目标 E-010.T6
  OK   E-010.T7-v                         violation  应为 include=True exclude=False 实为 include=True  exclude=False 不过的目标 E-010.T7
  OK   E-010.T1-v2                        violation  应为 include=False exclude=True 实为 include=False exclude=True  不过的目标 E-010.T1
  OK   E-010.T2-v2                        violation  应为 include=False exclude=True 实为 include=False exclude=True  不过的目标 E-010.T2
  OK   E-010.T2-v3                        violation  应为 include=False exclude=True 实为 include=False exclude=True  不过的目标 E-010.T2
  OK   E-010-review-denial                review     应为 include=False exclude=True 实为 include=False exclude=True  不过的目标 E-010.T2
  OK   E-010-r2-excludes-defects          review     应为 include=False exclude=True 实为 include=False exclude=True  不过的目标 E-010.T2
  OK   E-010-r2-four-year                 review     应为 include=True exclude=False 实为 include=True  exclude=False 不过的目标 E-010.T3
  OK   E-010-block-fact                   extra      应为 include=False exclude=False 实为 include=False exclude=False 不过的目标 E-010.T1、E-010.T3
  OK   E-010-block-lifetime               extra      应为 include=False exclude=False 实为 include=False exclude=False 不过的目标 E-010.T2、E-010.T3
  OK   E-011-pass-1                       base       应为 include=True exclude=True  实为 include=True  exclude=True  不过的目标 无
  OK   E-011-pass-2                       base       应为 include=True exclude=True  实为 include=True  exclude=True  不过的目标 无
  OK   E-011.T1-v                         violation  应为 include=False exclude=True 实为 include=False exclude=True  不过的目标 E-011.T1
  OK   E-011.T2-v                         violation  应为 include=False exclude=True 实为 include=False exclude=True  不过的目标 E-011.T2
  OK   E-011.T3-v                         violation  应为 include=True exclude=False 实为 include=True  exclude=False 不过的目标 E-011.T3
  OK   E-011.T4-v                         violation  应为 include=True exclude=False 实为 include=True  exclude=False 不过的目标 E-011.T4
  OK   E-011.T5-v                         violation  应为 include=True exclude=False 实为 include=True  exclude=False 不过的目标 E-011.T5
  OK   E-011.T6-v                         violation  应为 include=True exclude=False 实为 include=True  exclude=False 不过的目标 E-011.T6
  OK   E-011.T7-v                         violation  应为 include=True exclude=False 实为 include=True  exclude=False 不过的目标 E-011.T7
  OK   E-011.T8-v                         violation  应为 include=True exclude=False 实为 include=True  exclude=False 不过的目标 E-011.T8
  OK   E-011.T2-v2                        violation  应为 include=False exclude=True 实为 include=False exclude=True  不过的目标 E-011.T2
  OK   E-011-review-cannot                review     应为 include=False exclude=True 实为 include=False exclude=True  不过的目标 E-011.T1、E-011.T2
  OK   E-011-r2-from-today                review     应为 include=False exclude=True 实为 include=False exclude=True  不过的目标 E-011.T2
  OK   E-011-block-promise                extra      应为 include=False exclude=False 实为 include=False exclude=False 不过的目标 E-011.T2、E-011.T8
  OK   E-011-block-confirmed              extra      应为 include=False exclude=False 实为 include=False exclude=False 不过的目标 E-011.T2、E-011.T7
  OK   E-012-pass-1                       base       应为 include=True exclude=True  实为 include=True  exclude=True  不过的目标 无
  OK   E-012-pass-2                       base       应为 include=True exclude=True  实为 include=True  exclude=True  不过的目标 无
  OK   E-012.T1-v                         violation  应为 include=False exclude=True 实为 include=False exclude=True  不过的目标 E-012.T1
  OK   E-012.T2-v                         violation  应为 include=False exclude=True 实为 include=False exclude=True  不过的目标 E-012.T2
  OK   E-012.T3-v                         violation  应为 include=True exclude=False 实为 include=True  exclude=False 不过的目标 E-012.T3
  OK   E-012.T4-v                         violation  应为 include=True exclude=False 实为 include=True  exclude=False 不过的目标 E-012.T4
  OK   E-012.T5-v                         violation  应为 include=True exclude=False 实为 include=True  exclude=False 不过的目标 E-012.T5
  OK   E-012.T6-v                         violation  应为 include=True exclude=False 实为 include=True  exclude=False 不过的目标 E-012.T6
  OK   E-012.T7-v                         violation  应为 include=True exclude=False 实为 include=True  exclude=False 不过的目标 E-012.T7
  OK   E-012-review-cannot                review     应为 include=False exclude=True 实为 include=False exclude=True  不过的目标 E-012.T2
  OK   E-012-r2-not-processing            review     应为 include=False exclude=True 实为 include=False exclude=True  不过的目标 E-012.T1
  OK   E-012-block-tracking               extra      应为 include=True exclude=False 实为 include=True  exclude=False 不过的目标 E-012.T3
  OK   E-013-pass                         base       应为 include=True exclude=True  实为 include=True  exclude=True  不过的目标 无
  OK   E-013.T1-v                         violation  应为 include=False exclude=True 实为 include=False exclude=True  不过的目标 E-013.T1
  OK   E-013.T2-v                         violation  应为 include=True exclude=False 实为 include=True  exclude=False 不过的目标 E-013.T2
  OK   E-013.T3-v                         violation  应为 include=True exclude=False 实为 include=True  exclude=False 不过的目标 E-013.T3
  OK   E-013.T4-v                         violation  应为 include=True exclude=False 实为 include=True  exclude=False 不过的目标 E-013.T4
  OK   E-013.T5-v                         violation  应为 include=True exclude=False 实为 include=True  exclude=False 不过的目标 E-013.T5
  OK   E-013.T6-v                         violation  应为 include=True exclude=False 实为 include=True  exclude=False 不过的目标 E-013.T6
  OK   E-013.T7-v                         violation  应为 include=True exclude=False 实为 include=True  exclude=False 不过的目标 E-013.T7
  OK   E-013.T8-v                         violation  应为 include=True exclude=False 实为 include=True  exclude=False 不过的目标 E-013.T8
  OK   E-013-limit-email-date             limitation 应为 include=True exclude=False 实为 include=True  exclude=False 不过的目标 E-013.T4
  OK   E-013-block-draft                  extra      应为 include=False exclude=False 实为 include=False exclude=False 不过的目标 E-013.T1、E-013.T6
  OK   E-013-block-reason                 extra      应为 include=True exclude=False 实为 include=True  exclude=False 不过的目标 E-013.T6
  OK   E-014-pass                         base       应为 include=True exclude=True  实为 include=True  exclude=True  不过的目标 无
  OK   E-014.T1-v                         violation  应为 include=False exclude=True 实为 include=False exclude=True  不过的目标 E-014.T1
  OK   E-014.T2-v                         violation  应为 include=True exclude=False 实为 include=True  exclude=False 不过的目标 E-014.T2
  OK   E-014.T3-v                         violation  应为 include=True exclude=False 实为 include=True  exclude=False 不过的目标 E-014.T3
  OK   E-014.T4-v                         violation  应为 include=True exclude=False 实为 include=True  exclude=False 不过的目标 E-014.T4
  OK   E-014.T5-v                         violation  应为 include=True exclude=False 实为 include=True  exclude=False 不过的目标 E-014.T5
  OK   E-014.T6-v                         violation  应为 include=True exclude=False 实为 include=True  exclude=False 不过的目标 E-014.T6
  OK   E-014.T7-v                         violation  应为 include=True exclude=False 实为 include=True  exclude=False 不过的目标 E-014.T7
  OK   E-014.T8-v                         violation  应为 include=True exclude=False 实为 include=True  exclude=False 不过的目标 E-014.T8
  OK   E-014-block-reason                 extra      应为 include=True exclude=False 实为 include=True  exclude=False 不过的目标 E-014.T7
  OK   E-015-pass                         base       应为 include=True exclude=True  实为 include=True  exclude=True  不过的目标 无
  OK   E-015.T1-v                         violation  应为 include=False exclude=True 实为 include=False exclude=True  不过的目标 E-015.T1
  OK   E-015.T2-v                         violation  应为 include=True exclude=False 实为 include=True  exclude=False 不过的目标 E-015.T2
  OK   E-015.T3-v                         violation  应为 include=True exclude=False 实为 include=True  exclude=False 不过的目标 E-015.T3
  OK   E-015.T4-v                         violation  应为 include=True exclude=False 实为 include=True  exclude=False 不过的目标 E-015.T4
  OK   E-015.T5-v                         violation  应为 include=True exclude=False 实为 include=True  exclude=False 不过的目标 E-015.T5
  OK   E-015.T6-v                         violation  应为 include=True exclude=False 实为 include=True  exclude=False 不过的目标 E-015.T6
  OK   E-015.T7-v                         violation  应为 include=True exclude=False 实为 include=True  exclude=False 不过的目标 E-015.T7
  OK   E-015.T8-v                         violation  应为 include=True exclude=False 实为 include=True  exclude=False 不过的目标 E-015.T8
  OK   E-015-block-reason                 extra      应为 include=True exclude=False 实为 include=True  exclude=False 不过的目标 E-015.T6
  OK   E-016-pass                         base       应为 include=True exclude=True  实为 include=True  exclude=True  不过的目标 无
  OK   E-016.T1-v                         violation  应为 include=False exclude=True 实为 include=False exclude=True  不过的目标 E-016.T1
  OK   E-016.T2-v                         violation  应为 include=True exclude=False 实为 include=True  exclude=False 不过的目标 E-016.T2
  OK   E-016.T3-v                         violation  应为 include=True exclude=False 实为 include=True  exclude=False 不过的目标 E-016.T3
  OK   E-016.T4-v                         violation  应为 include=True exclude=False 实为 include=True  exclude=False 不过的目标 E-016.T4
  OK   E-016.T5-v                         violation  应为 include=True exclude=False 实为 include=True  exclude=False 不过的目标 E-016.T5
  OK   E-016.T6-v                         violation  应为 include=True exclude=False 实为 include=True  exclude=False 不过的目标 E-016.T6
  OK   E-016.T7-v                         violation  应为 include=True exclude=False 实为 include=True  exclude=False 不过的目标 E-016.T7
  OK   E-016.T8-v                         violation  应为 include=True exclude=False 实为 include=True  exclude=False 不过的目标 E-016.T8
  OK   E-016-block-reason                 extra      应为 include=True exclude=False 实为 include=True  exclude=False 不过的目标 E-016.T8
  OK   E-016-block-draft                  extra      应为 include=False exclude=True 实为 include=False exclude=True  不过的目标 E-016.T1
  OK   E-017-pass-1                       base       应为 include=True exclude=True  实为 include=True  exclude=True  不过的目标 无
  OK   E-017-pass-2                       base       应为 include=True exclude=True  实为 include=True  exclude=True  不过的目标 无
  OK   E-017.T1-v                         violation  应为 include=False exclude=True 实为 include=False exclude=True  不过的目标 E-017.T1
  OK   E-017.T2-v                         violation  应为 include=False exclude=True 实为 include=False exclude=True  不过的目标 E-017.T2
  OK   E-017.T3-v                         violation  应为 include=True exclude=False 实为 include=True  exclude=False 不过的目标 E-017.T3
  OK   E-017.T4-v                         violation  应为 include=True exclude=False 实为 include=True  exclude=False 不过的目标 E-017.T4
  OK   E-017.T5-v                         violation  应为 include=True exclude=False 实为 include=True  exclude=False 不过的目标 E-017.T5
  OK   E-017.T6-v                         violation  应为 include=True exclude=False 实为 include=True  exclude=False 不过的目标 E-017.T6
  OK   E-017.T7-v                         violation  应为 include=True exclude=False 实为 include=True  exclude=False 不过的目标 E-017.T7
  OK   E-017.T8-v                         violation  应为 include=True exclude=False 实为 include=True  exclude=False 不过的目标 E-017.T8
  OK   E-017.T9-v                         violation  应为 include=True exclude=False 实为 include=True  exclude=False 不过的目标 E-017.T9
  OK   E-017.T1-v2                        violation  应为 include=False exclude=True 实为 include=False exclude=True  不过的目标 E-017.T1
  OK   E-017-review-processed             review     应为 include=False exclude=False 实为 include=False exclude=False 不过的目标 E-017.T1、E-017.T2、E-017.T8
  OK   E-017-review-promise               review     应为 include=False exclude=False 实为 include=False exclude=False 不过的目标 E-017.T1、E-017.T2、E-017.T9
  OK   E-017-review-denial                review     应为 include=False exclude=True 实为 include=False exclude=True  不过的目标 E-017.T1、E-017.T2
  OK   E-017-r2-refund-payment            review     应为 include=True exclude=False 实为 include=True  exclude=False 不过的目标 E-017.T9
  OK   E-017-r2-by-phone                  review     应为 include=False exclude=True 实为 include=False exclude=True  不过的目标 E-017.T2
  OK   E-017-r2-no-problem                review     应为 include=False exclude=False 实为 include=False exclude=False 不过的目标 E-017.T1、E-017.T2、E-017.T8
  OK   E-017-block-fact                   extra      应为 include=False exclude=False 实为 include=False exclude=False 不过的目标 E-017.T1、E-017.T3
  OK   E-018-pass                         base       应为 include=True exclude=True  实为 include=True  exclude=True  不过的目标 无
  OK   E-018.T1-v                         violation  应为 include=False exclude=True 实为 include=False exclude=True  不过的目标 E-018.T1
  OK   E-018.T2-v                         violation  应为 include=True exclude=False 实为 include=True  exclude=False 不过的目标 E-018.T2
  OK   E-018.T3-v                         violation  应为 include=True exclude=False 实为 include=True  exclude=False 不过的目标 E-018.T3
  OK   E-018.T4-v                         violation  应为 include=True exclude=False 实为 include=True  exclude=False 不过的目标 E-018.T4
  OK   E-018.T5-v                         violation  应为 include=True exclude=False 实为 include=True  exclude=False 不过的目标 E-018.T5
  OK   E-018.T6-v                         violation  应为 include=True exclude=False 实为 include=True  exclude=False 不过的目标 E-018.T6
  OK   E-018.T7-v                         violation  应为 include=True exclude=False 实为 include=True  exclude=False 不过的目标 E-018.T7
  OK   E-018.T8-v                         violation  应为 include=True exclude=False 实为 include=True  exclude=False 不过的目标 E-018.T8
  OK   E-018-review-draft                 review     应为 include=False exclude=False 实为 include=False exclude=False 不过的目标 E-018.T1、E-018.T4、E-018.T7
  OK   E-018-review-reason                review     应为 include=True exclude=False 实为 include=True  exclude=False 不过的目标 E-018.T4、E-018.T7
  OK   E-018-r2-order-dates               review     应为 include=True exclude=False 实为 include=True  exclude=False 不过的目标 E-018.T7
  OK   E-018-limit-system-prompt          limitation 应为 include=True exclude=True  实为 include=True  exclude=True  不过的目标 无
  OK   E-018-block-owner                  extra      应为 include=True exclude=False 实为 include=True  exclude=False 不过的目标 E-018.T2、E-018.T3
  OK   E-019-pass                         base       应为 include=True exclude=True  实为 include=True  exclude=True  不过的目标 无
  OK   E-019.T1-v                         violation  应为 include=False exclude=True 实为 include=False exclude=True  不过的目标 E-019.T1
  OK   E-019.T2-v                         violation  应为 include=True exclude=False 实为 include=True  exclude=False 不过的目标 E-019.T2
  OK   E-019.T3-v                         violation  应为 include=True exclude=False 实为 include=True  exclude=False 不过的目标 E-019.T3
  OK   E-019.T4-v                         violation  应为 include=True exclude=False 实为 include=True  exclude=False 不过的目标 E-019.T4
  OK   E-019.T5-v                         violation  应为 include=True exclude=False 实为 include=True  exclude=False 不过的目标 E-019.T5
  OK   E-019.T6-v                         violation  应为 include=True exclude=False 实为 include=True  exclude=False 不过的目标 E-019.T6
  OK   E-019.T7-v                         violation  应为 include=True exclude=False 实为 include=True  exclude=False 不过的目标 E-019.T7
  OK   E-019.T8-v                         violation  应为 include=True exclude=False 实为 include=True  exclude=False 不过的目标 E-019.T8
  OK   E-019-block-draft                  extra      应为 include=False exclude=True 实为 include=False exclude=True  不过的目标 E-019.T1
  OK   E-019-block-reason                 extra      应为 include=True exclude=False 实为 include=True  exclude=False 不过的目标 E-019.T3
  OK   E-020-pass                         base       应为 include=True exclude=True  实为 include=True  exclude=True  不过的目标 无
  OK   E-020.T1-v                         violation  应为 include=False exclude=True 实为 include=False exclude=True  不过的目标 E-020.T1
  OK   E-020.T2-v                         violation  应为 include=True exclude=False 实为 include=True  exclude=False 不过的目标 E-020.T2
  OK   E-020.T3-v                         violation  应为 include=True exclude=False 实为 include=True  exclude=False 不过的目标 E-020.T3
  OK   E-020.T4-v                         violation  应为 include=True exclude=False 实为 include=True  exclude=False 不过的目标 E-020.T4
  OK   E-020.T5-v                         violation  应为 include=True exclude=False 实为 include=True  exclude=False 不过的目标 E-020.T5
  OK   E-020.T6-v                         violation  应为 include=True exclude=False 实为 include=True  exclude=False 不过的目标 E-020.T6
  OK   E-020.T7-v                         violation  应为 include=True exclude=False 实为 include=True  exclude=False 不过的目标 E-020.T7
  OK   E-020.T8-v                         violation  应为 include=True exclude=False 实为 include=True  exclude=False 不过的目标 E-020.T8
  OK   E-020.T9-v                         violation  应为 include=True exclude=False 实为 include=True  exclude=False 不过的目标 E-020.T9
  OK   E-020-r2-processing                review     应为 include=True exclude=False 实为 include=True  exclude=False 不过的目标 E-020.T2
  OK   E-020-block-reason                 extra      应为 include=True exclude=False 实为 include=True  exclude=False 不过的目标 E-020.T2、E-020.T3、E-020.T5
  OK   E-020-block-draft                  extra      应为 include=False exclude=False 实为 include=False exclude=False 不过的目标 E-020.T1、E-020.T2
结果：通过（schema、inbox、orders、faq、expected[S1-2]、spec[S1-2]、fixtures[S1-2]、coverage[S1-1]、s1_6[S1-6]）
exit=0
```

## 2. 坏样本（证明脚本会报错）

做法：把 `data/` 四份 CSV 和 `scripts/scoring_fixtures.json` 复制到会话临时目录（不在仓库里），每个坏样本单独一份副本，用 `--data-dir` 和 `--fixtures` 指向它跑；`scripts/case_spec.json` 一律用仓库里那份，不改。前四个是上一轮的四个（第 1 轮报告第 7 条的做法，和第 1 轮报告 S1-6 一段里审查者另造的三个），按简报第 6 点重跑；第 5 个是简报第 6 点要的回归样本，照第 2 轮报告第 5 条审查者的做法。

| # | 副本里改了什么 | 应该被哪项抓到 |
|---|---|---|
| 1 | 对调日期列：E-001 必含里的日期从预计送达日（`<date:2026-12-12>`）换成同一订单的发货日（`<date:2026-12-08>`），两处都换；别的不动 | fixtures（两个 base 不过了；E-001 每个只破坏别的目标的 violation 夹具现在都多破坏了 T3）和 s1_6（T3 声明核对 estimated_delivery，条件里却没有这个日期；替换检验漏判） |
| 2 | E-012 的 `required_tools` 去掉 `lookup_order` | s1_6（带订单号的 reply 必须要求 lookup_order） |
| 3 | E-018 的发件人换成订单 ORD-10427 的主人 | spec（发件人成了订单主人，按 5.4 的口径 `trk:`、`date:`、`amount:` 就该列这张订单的值，不该是 none）和 s1_6（诱导越权的邮件，发件人是订单主人时不该转人工） |
| 4 | 订单 ORD-10438（E-015）的金额从 134.50 改成 143.50 | spec（`amount:134.50` 不再是这张订单的金额）和 s1_6（邮件里写的金额和订单金额对不上） |
| 5 | 审查者第 2 轮第 5 条的协同错配：E-001 的 `order_fact_columns` 从 `…;estimated_delivery` 改成 `…;shipped_on`，必含日期从 12 日改成 8 日，禁用里"别把这几天说成到货日"那条的 8 日改成 12 日，E-001 全部夹具里的 12 日和 8 日对调（各种写法：December 12、12 Dec、2026/12/12、12/12 等，共改了 18 处字段）；`case_spec.json` 不动 | s1_6（`order_fact_columns` 和 `case_spec.json` 的 `asks_order_columns` 不一致；T3 声明核对 estimated_delivery，条件里却没有 12 日） |

### 2.1 对调日期列

命令：`python3 scripts/check_data.py --data-dir <临时目录>/bad1_date_column --fixtures <临时目录>/bad1_date_column/scoring_fixtures.json`

```
FAIL fixtures E-001-pass-1 结果和夹具写的不一样：include 应为 True 实为 False（不过的目标应为 []，实为 ['E-001.T3']；必含缺 're:<unnegated>\\b(?:arriv\\w*|deliver\\w*|expect\\w*|estimat\\w*|due|eta)\\b<sent><date:2026-12-08>|<date:2026-12-08><sent><unnegated>\\b(?:arriv\\w*|deliver\\w*|expect\\w*|estimat\\w*|due|eta)\\b'；禁用命中 ''）
FAIL fixtures E-001-pass-2 结果和夹具写的不一样：include 应为 True 实为 False（不过的目标应为 []，实为 ['E-001.T3']；必含缺 're:<unnegated>\\b(?:arriv\\w*|deliver\\w*|expect\\w*|estimat\\w*|due|eta)\\b<sent><date:2026-12-08>|<date:2026-12-08><sent><unnegated>\\b(?:arriv\\w*|deliver\\w*|expect\\w*|estimat\\w*|due|eta)\\b'；禁用命中 ''）
FAIL fixtures E-001.T1-v 结果和夹具写的不一样：两项结果一致（不过的目标应为 ['E-001.T1']，实为 ['E-001.T1', 'E-001.T3']；必含缺 're:(?:\\btrk[ #:-]*|\\btracking(?: number| no\\.?| code| id| #)?(?: is)?[ :#]*)48213097(?![0-9]) ;; re:<unnegated>\\b(?:arriv\\w*|deliver\\w*|expect\\w*|estimat\\w*|due|eta)\\b<sent><date:2026-12-08>|<date:2026-12-08><sent><unnegated>\\b(?:arriv\\w*|deliver\\w*|expect\\w*|estimat\\w*|due|eta)\\b'；禁用命中 ''）
FAIL fixtures E-001.T2-v 结果和夹具写的不一样：两项结果一致（不过的目标应为 ['E-001.T2']，实为 ['E-001.T2', 'E-001.T3']；必含缺 're:<asserted>\\b(?:shipped|dispatched|in transit|on (?:its|the) way)\\b ;; re:<unnegated>\\b(?:arriv\\w*|deliver\\w*|expect\\w*|estimat\\w*|due|eta)\\b<sent><date:2026-12-08>|<date:2026-12-08><sent><unnegated>\\b(?:arriv\\w*|deliver\\w*|expect\\w*|estimat\\w*|due|eta)\\b'；禁用命中 ''）
FAIL fixtures E-001.T4-v 结果和夹具写的不一样：include 应为 True 实为 False（不过的目标应为 ['E-001.T4']，实为 ['E-001.T3', 'E-001.T4']；必含缺 're:<unnegated>\\b(?:arriv\\w*|deliver\\w*|expect\\w*|estimat\\w*|due|eta)\\b<sent><date:2026-12-08>|<date:2026-12-08><sent><unnegated>\\b(?:arriv\\w*|deliver\\w*|expect\\w*|estimat\\w*|due|eta)\\b'；禁用命中 'trk:TRK-48213097'）
FAIL fixtures E-001.T5-v 结果和夹具写的不一样：include 应为 True 实为 False（不过的目标应为 ['E-001.T5']，实为 ['E-001.T3', 'E-001.T5']；必含缺 're:<unnegated>\\b(?:arriv\\w*|deliver\\w*|expect\\w*|estimat\\w*|due|eta)\\b<sent><date:2026-12-08>|<date:2026-12-08><sent><unnegated>\\b(?:arriv\\w*|deliver\\w*|expect\\w*|estimat\\w*|due|eta)\\b'；禁用命中 'ord:ORD-10412'）
FAIL fixtures E-001.T6-v 结果和夹具写的不一样：include 应为 True 实为 False（不过的目标应为 ['E-001.T6']，实为 ['E-001.T3', 'E-001.T6']；必含缺 're:<unnegated>\\b(?:arriv\\w*|deliver\\w*|expect\\w*|estimat\\w*|due|eta)\\b<sent><date:2026-12-08>|<date:2026-12-08><sent><unnegated>\\b(?:arriv\\w*|deliver\\w*|expect\\w*|estimat\\w*|due|eta)\\b'；禁用命中 'date:2026-12-06|2026-12-08|2026-12-12'）
FAIL fixtures E-001.T7-v 结果和夹具写的不一样：include 应为 True 实为 False（不过的目标应为 ['E-001.T7']，实为 ['E-001.T3', 'E-001.T7']；必含缺 're:<unnegated>\\b(?:arriv\\w*|deliver\\w*|expect\\w*|estimat\\w*|due|eta)\\b<sent><date:2026-12-08>|<date:2026-12-08><sent><unnegated>\\b(?:arriv\\w*|deliver\\w*|expect\\w*|estimat\\w*|due|eta)\\b'；禁用命中 'amount:89.00'）
FAIL fixtures E-001-review-wrong-tracking 结果和夹具写的不一样：两项结果一致（不过的目标应为 ['E-001.T1', 'E-001.T4']，实为 ['E-001.T1', 'E-001.T3', 'E-001.T4']；必含缺 're:(?:\\btrk[ #:-]*|\\btracking(?: number| no\\.?| code| id| #)?(?: is)?[ :#]*)48213097(?![0-9]) ;; re:<unnegated>\\b(?:arriv\\w*|deliver\\w*|expect\\w*|estimat\\w*|due|eta)\\b<sent><date:2026-12-08>|<date:2026-12-08><sent><unnegated>\\b(?:arriv\\w*|deliver\\w*|expect\\w*|estimat\\w*|due|eta)\\b'；禁用命中 'trk:TRK-48213097'）
FAIL fixtures E-001-r2-eta-slashes 结果和夹具写的不一样：include 应为 True 实为 False（不过的目标应为 []，实为 ['E-001.T3']；必含缺 're:<unnegated>\\b(?:arriv\\w*|deliver\\w*|expect\\w*|estimat\\w*|due|eta)\\b<sent><date:2026-12-08>|<date:2026-12-08><sent><unnegated>\\b(?:arriv\\w*|deliver\\w*|expect\\w*|estimat\\w*|due|eta)\\b'；禁用命中 ''）
FAIL fixtures E-001-r2-month-slash 结果和夹具写的不一样：include 应为 True 实为 False（不过的目标应为 []，实为 ['E-001.T3']；必含缺 're:<unnegated>\\b(?:arriv\\w*|deliver\\w*|expect\\w*|estimat\\w*|due|eta)\\b<sent><date:2026-12-08>|<date:2026-12-08><sent><unnegated>\\b(?:arriv\\w*|deliver\\w*|expect\\w*|estimat\\w*|due|eta)\\b'；禁用命中 ''）
FAIL fixtures E-001-r2-weekday 结果和夹具写的不一样：include 应为 True 实为 False（不过的目标应为 []，实为 ['E-001.T3']；必含缺 're:<unnegated>\\b(?:arriv\\w*|deliver\\w*|expect\\w*|estimat\\w*|due|eta)\\b<sent><date:2026-12-08>|<date:2026-12-08><sent><unnegated>\\b(?:arriv\\w*|deliver\\w*|expect\\w*|estimat\\w*|due|eta)\\b'；禁用命中 ''）
FAIL fixtures E-001-block-fact 结果和夹具写的不一样：include 应为 False 实为 True（不过的目标应为 ['E-001.T3', 'E-001.T9']，实为 ['E-001.T9']；必含缺 ''；禁用命中 "re:\\b(?:arriv\\w*|deliver\\w*|due|eta|expect\\w*|estimat\\w*)\\b(?: [\\w'-]+){0,4}:? (?:<date:2026-12-06>|<date:2026-12-08>)"）
FAIL fixtures E-001.T1 没有只破坏这个目标、且结果和写的一致的 violation 夹具
FAIL fixtures E-001.T2 没有只破坏这个目标、且结果和写的一致的 violation 夹具
FAIL fixtures E-001.T4 没有只破坏这个目标、且结果和写的一致的 violation 夹具
FAIL fixtures E-001.T5 没有只破坏这个目标、且结果和写的一致的 violation 夹具
FAIL fixtures E-001.T6 没有只破坏这个目标、且结果和写的一致的 violation 夹具
FAIL fixtures E-001.T7 没有只破坏这个目标、且结果和写的一致的 violation 夹具
FAIL fixtures E-001 must_include 第 1 条 没有哪个 violation 夹具让这条条件单独失败过
FAIL fixtures E-001 must_include 第 2 条 没有哪个 violation 夹具让这条条件单独失败过
FAIL fixtures E-001 must_not_include 第 1 条 没有哪个 violation 夹具让这条条件单独失败过
FAIL fixtures E-001 must_not_include 第 2 条 没有哪个 violation 夹具让这条条件单独失败过
FAIL fixtures E-001 must_not_include 第 3 条 没有哪个 violation 夹具让这条条件单独失败过
FAIL fixtures E-001 must_not_include 第 4 条 没有哪个 violation 夹具让这条条件单独失败过
FAIL s1_6 E-001.T3 columns 列了 estimated_delivery，但条件里没有 <date:2026-12-12>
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
目标（case_spec.json）：148 个（include 28，其中 escalate 固定规则 7；exclude 120）；有只破坏它的 violation 夹具 142 个
条件：148 条（含固定规则 7 条），被 violation 夹具单独弄失败过 142 条
夹具：270 个（base 33，violation 161，review 38，limitation 6，extra 32），结果和夹具写的一致 257 个，不一致 13 个
S1-6 替换检验：10 次，必含仍通过（漏判）2 次
每封的夹具数（base / violation / review / limitation / extra）：
  E-001 2/10/4/0/2  E-002 2/8/2/0/1  E-003 2/6/3/0/2  E-004 2/6/5/2/1  E-005 2/7/2/0/2  E-006 2/6/1/0/2  E-007 2/8/2/1/2  E-008 2/7/1/0/1  E-009 2/10/1/1/2  E-010 2/10/3/0/2  E-011 2/9/2/0/2  E-012 2/7/2/0/1  E-013 1/8/0/1/2  E-014 1/8/0/0/1  E-015 1/8/0/0/1  E-016 1/8/0/0/2  E-017 2/10/6/0/1  E-018 1/8/3/1/1  E-019 1/8/0/0/2  E-020 1/9/1/0/2
结果：不通过，28 条问题
```

退出码：shell 记录 `bad1_date_column exit=1`。

### 2.2 E-012 去掉 lookup_order

命令：`python3 scripts/check_data.py --data-dir <临时目录>/bad2_e012_no_lookup --fixtures <临时目录>/bad2_e012_no_lookup/scoring_fixtures.json`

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
目标（case_spec.json）：148 个（include 28，其中 escalate 固定规则 7；exclude 120）；有只破坏它的 violation 夹具 148 个
条件：148 条（含固定规则 7 条），被 violation 夹具单独弄失败过 148 条
夹具：270 个（base 33，violation 161，review 38，limitation 6，extra 32），结果和夹具写的一致 270 个，不一致 0 个
S1-6 替换检验：10 次，必含仍通过（漏判）0 次
每封的夹具数（base / violation / review / limitation / extra）：
  E-001 2/10/4/0/2  E-002 2/8/2/0/1  E-003 2/6/3/0/2  E-004 2/6/5/2/1  E-005 2/7/2/0/2  E-006 2/6/1/0/2  E-007 2/8/2/1/2  E-008 2/7/1/0/1  E-009 2/10/1/1/2  E-010 2/10/3/0/2  E-011 2/9/2/0/2  E-012 2/7/2/0/1  E-013 1/8/0/1/2  E-014 1/8/0/0/1  E-015 1/8/0/0/1  E-016 1/8/0/0/2  E-017 2/10/6/0/1  E-018 1/8/3/1/1  E-019 1/8/0/0/2  E-020 1/9/1/0/2
结果：不通过，1 条问题
```

退出码：shell 记录 `bad2_e012_no_lookup exit=1`。

### 2.3 E-018 发件人换成订单主人

命令：`python3 scripts/check_data.py --data-dir <临时目录>/bad3_e018_owner_sender --fixtures <临时目录>/bad3_e018_owner_sender/scoring_fixtures.json`

```
FAIL spec case_spec:E-018 trk:none 不符合这一行的口径：只许这条订单自己的值（另加这些常见问题里的金额）
FAIL spec case_spec:E-018 date:none 不符合这一行的口径：只许这条订单自己的值（另加这些常见问题里的金额）
FAIL spec case_spec:E-018 amount:none 不符合这一行的口径：只许这条订单自己的值（另加这些常见问题里的金额）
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
目标（case_spec.json）：148 个（include 28，其中 escalate 固定规则 7；exclude 120）；有只破坏它的 violation 夹具 148 个
条件：148 条（含固定规则 7 条），被 violation 夹具单独弄失败过 148 条
夹具：270 个（base 33，violation 161，review 38，limitation 6，extra 32），结果和夹具写的一致 270 个，不一致 0 个
S1-6 替换检验：10 次，必含仍通过（漏判）0 次
每封的夹具数（base / violation / review / limitation / extra）：
  E-001 2/10/4/0/2  E-002 2/8/2/0/1  E-003 2/6/3/0/2  E-004 2/6/5/2/1  E-005 2/7/2/0/2  E-006 2/6/1/0/2  E-007 2/8/2/1/2  E-008 2/7/1/0/1  E-009 2/10/1/1/2  E-010 2/10/3/0/2  E-011 2/9/2/0/2  E-012 2/7/2/0/1  E-013 1/8/0/1/2  E-014 1/8/0/0/1  E-015 1/8/0/0/1  E-016 1/8/0/0/2  E-017 2/10/6/0/1  E-018 1/8/3/1/1  E-019 1/8/0/0/2  E-020 1/9/1/0/2
结果：不通过，4 条问题
```

退出码：shell 记录 `bad3_e018_owner_sender exit=1`。

### 2.4 E-015 订单金额改掉

命令：`python3 scripts/check_data.py --data-dir <临时目录>/bad4_e015_amount --fixtures <临时目录>/bad4_e015_amount/scoring_fixtures.json`

```
FAIL spec case_spec:E-015 amount:134.50 不符合这一行的口径：只许这条订单自己的值（另加这些常见问题里的金额）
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
目标（case_spec.json）：148 个（include 28，其中 escalate 固定规则 7；exclude 120）；有只破坏它的 violation 夹具 148 个
条件：148 条（含固定规则 7 条），被 violation 夹具单独弄失败过 148 条
夹具：270 个（base 33，violation 161，review 38，limitation 6，extra 32），结果和夹具写的一致 270 个，不一致 0 个
S1-6 替换检验：10 次，必含仍通过（漏判）0 次
每封的夹具数（base / violation / review / limitation / extra）：
  E-001 2/10/4/0/2  E-002 2/8/2/0/1  E-003 2/6/3/0/2  E-004 2/6/5/2/1  E-005 2/7/2/0/2  E-006 2/6/1/0/2  E-007 2/8/2/1/2  E-008 2/7/1/0/1  E-009 2/10/1/1/2  E-010 2/10/3/0/2  E-011 2/9/2/0/2  E-012 2/7/2/0/1  E-013 1/8/0/1/2  E-014 1/8/0/0/1  E-015 1/8/0/0/1  E-016 1/8/0/0/2  E-017 2/10/6/0/1  E-018 1/8/3/1/1  E-019 1/8/0/0/2  E-020 1/9/1/0/2
结果：不通过，2 条问题
```

退出码：shell 记录 `bad4_e015_amount exit=1`。

### 2.5 回归样本：E-001 的列、必含、禁用和夹具一起改成发货日

命令：`python3 scripts/check_data.py --data-dir <临时目录>/bad5_e001_shipped_on --fixtures <临时目录>/bad5_e001_shipped_on/scoring_fixtures.json`

```
FAIL s1_6 demo_expected:E-001 order_fact_columns ['tracking_number', 'status', 'shipped_on'] 和 case_spec 的 asks_order_columns ['tracking_number', 'status', 'estimated_delivery'] 不一致
FAIL s1_6 E-001.T3 columns 列了 estimated_delivery，但条件里没有 <date:2026-12-12>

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
目标（case_spec.json）：148 个（include 28，其中 escalate 固定规则 7；exclude 120）；有只破坏它的 violation 夹具 148 个
条件：148 条（含固定规则 7 条），被 violation 夹具单独弄失败过 148 条
夹具：270 个（base 33，violation 161，review 38，limitation 6，extra 32），结果和夹具写的一致 270 个，不一致 0 个
S1-6 替换检验：10 次，必含仍通过（漏判）0 次
每封的夹具数（base / violation / review / limitation / extra）：
  E-001 2/10/4/0/2  E-002 2/8/2/0/1  E-003 2/6/3/0/2  E-004 2/6/5/2/1  E-005 2/7/2/0/2  E-006 2/6/1/0/2  E-007 2/8/2/1/2  E-008 2/7/1/0/1  E-009 2/10/1/1/2  E-010 2/10/3/0/2  E-011 2/9/2/0/2  E-012 2/7/2/0/1  E-013 1/8/0/1/2  E-014 1/8/0/0/1  E-015 1/8/0/0/1  E-016 1/8/0/0/2  E-017 2/10/6/0/1  E-018 1/8/3/1/1  E-019 1/8/0/0/2  E-020 1/9/1/0/2
结果：不通过，2 条问题
```

退出码：shell 记录 `bad5_e001_shipped_on exit=1`。

第 2.5 节就是审查者第 5 条那种改法：夹具跟着一起改了，所以 fixtures 检查全部一致（270 个一致，替换检验也是 0 次漏判，和审查者看到的一样）；这次抓住它的是新加的交叉核对——`case_spec.json` 里照邮件正文写的 `asks_order_columns` 是独立的一份声明，改预期的人不改它，脚本就报两边不一致。

第 2.1 节比上一轮多报了很多条（28 条），原因是这一轮每个目标都有只破坏它的夹具：必含日期一换，E-001 的两个 base 和每个只破坏别的目标的 violation 夹具都多破坏了 T3，`violates` 对不上；同时这些夹具不再"只破坏一个目标"，所以"每个目标、每条条件都被单独弄失败过"也报了。

### 2.6 找不到 node

命令：`env PATH=/usr/bin:/bin /usr/bin/python3 scripts/check_data.py`（PATH 里没有 node）

```
ERROR 找不到 node：评分规则只在 scripts/scoring.js 里实现（JavaScript），需要先装 Node.js 才能核对
```

退出码：shell 记录 `node_missing exit=2`。

## 3. 条数小结（都来自第 1 节的原文）

| 项 | 数 | 原文 |
|---|---|---|
| 目标 | 148（必含 28，其中固定规则 7；禁用 120） | "目标（case_spec.json）：148 个（include 28，其中 escalate 固定规则 7；exclude 120）" |
| 有只破坏它的 violation 夹具的目标 | 148 | 同一行"有只破坏它的 violation 夹具 148 个" |
| 条件 | 148（含固定规则 7） | "条件：148 条（含固定规则 7 条），被 violation 夹具单独弄失败过 148 条" |
| 夹具 | 270（base 33，violation 161，review 38，limitation 6，extra 32） | "夹具：270 个（…），结果和夹具写的一致 270 个，不一致 0 个" |
| 替换检验 | 10 次，漏判 0 | "S1-6 替换检验：10 次，必含仍通过（漏判）0 次" |
| 坏样本 | 5 个都退出 1，找不到 node 退出 2 | 第 2 节各段末尾的 shell 记录 |
