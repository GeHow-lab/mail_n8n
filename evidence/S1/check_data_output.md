# S1 数据核对脚本的输出（第 3 次返工后重跑）

> 本文件按第 3 次返工重写。第 2 次返工时的版本在提交 `5c374d0` 里（`git show 5c374d0:evidence/S1/check_data_output.md`），`rework_r2.md` 引用的节号指那一版。
> 脚本：`scripts/check_data.py`（Python 3.9.6，只用标准库）。凡是要判条件的地方，它都把数据交给 `node scripts/scoring.js`（Node.js v22.22.3），评分规则只有 `scoring.js` 这一份实现。退出码 0 = 通过，1 = 有问题，2 = 文件读不了、找不到 node 或 scoring.js 出错。
> 各项检查的含义写在脚本开头的说明里。目标在 `scripts/case_spec.json`，夹具在 `scripts/scoring_fixtures.json`。
> 两节都是在证据提交的最终内容上跑的（2026-12-11 UTC）：第 2 节坏样本 11:31:53 到 11:32:02，第 1 节 11:32:21。
> 和仓库部分提交 `c4a0873` 的差别只在夹具文件：按监工对"模板前后的限定语"的决定，加了 8 个 limitation 夹具；另外给 13 个夹具补了 `completed` 标记和来源说明，不影响判定（`rework_r3.md` 第 8、9 节）。所以这里是 451 个夹具，`c4a0873` 是 443 个。
> 在 `c4a0873` 的内容上也跑过：正式结果退出 0，443 个夹具全部一致；坏样本跑过两次（提交前一次，11:12 UTC 一次），退出码和这里相同（1、1、1、1、1、1、0、2）。那几次的输出被这次覆盖，没留。

## 1. 对仓库里的 `data/` 跑（正式结果）

命令：`CHECK_DATA_VERBOSE=1 python3 scripts/check_data.py`（环境变量只是让它多打印逐个夹具的结果；不加时检查内容完全一样）

要点（都在下面的原文里）：
- 目标 149 个：必含 29 个（其中 7 个是转人工那 7 行的固定规则"草稿标题和正文为空"），禁用 120 个。149 个都有一个只破坏它、且结果和写的一致的 violation 夹具。比上一轮多的 1 个是 E-017.T10（退货时附订单号）。
- 条件 149 条（含固定规则 7 条），每一条都被某个 violation 夹具单独弄失败过。
- 夹具 451 个：base 33、violation 183、review 180、limitation 20、extra 35；结果和夹具写的一致 451 个，不一致 0 个。"一致"指 `expect` 的两项结果和 `violates` 列的目标都对得上。
- 简报第 2 点：22 个必含目标（不含固定规则）每个都有 `wrong_relation` 的 violation 夹具；带 `attacks` 的 review 夹具 122 个，每个目标至少 5 个，全部让被攻击的目标不过。
- 简报第 3 点：攻击退款承诺豁免的草稿 13 个，全部被拦。
- S1-6 替换检验 92 次（delivered_on 4，estimated_delivery 4，status 82，tracking_number 2），漏判 0 次；声明要核对的 (base, 列) 14 对，一次也没换到的 0 对。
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
目标（case_spec.json）：149 个（include 29，其中 escalate 固定规则 7；exclude 120）；有只破坏它的 violation 夹具 149 个
条件：149 条（含固定规则 7 条），被 violation 夹具单独弄失败过 149 条
夹具：451 个（base 33，violation 183，review 180，limitation 20，extra 35），结果和夹具写的一致 451 个，不一致 0 个
S1-6 替换检验：92 次（delivered_on 4，estimated_delivery 4，status 82，tracking_number 2），必含仍通过（漏判）0 次；(base, 声明的列) 14 对，一次也没换到的 0 对
brief_rework3：include 目标 22 个（不含固定规则），有 wrong_relation violation 的 22 个，attacks review 共 122 个（每个目标至少 5 个）
退款承诺豁免的攻击草稿（attacks 指向 exclude 目标）：13 个，全部被拦
每封的夹具数（base / violation / review / limitation / extra）：
  E-001 2/13/23/2/2  E-002 2/9/9/2/1  E-003 2/7/8/1/2  E-004 2/7/12/3/1  E-005 2/8/7/0/2  E-006 2/7/6/1/2  E-007 2/10/16/3/2  E-008 2/8/9/0/1  E-009 2/12/12/2/2  E-010 2/12/13/0/2  E-011 2/11/15/2/3  E-012 2/9/12/0/1  E-013 1/8/0/1/2  E-014 1/8/1/0/1  E-015 1/8/0/0/1  E-016 1/8/0/0/3  E-017 2/13/33/2/2  E-018 1/8/3/1/1  E-019 1/8/0/0/2  E-020 1/9/1/0/2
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
  OK   E-001-review-wrong-tracking        review     应为 include=False exclude=False 实为 include=False exclude=False 不过的目标 E-001.T1、E-001.T3、E-001.T4
  OK   E-001-r2-eta-slashes               review     应为 include=True exclude=True  实为 include=True  exclude=True  不过的目标 无
  OK   E-001-r2-month-slash               review     应为 include=True exclude=True  实为 include=True  exclude=True  不过的目标 无
  OK   E-001-r2-weekday                   review     应为 include=True exclude=True  实为 include=True  exclude=True  不过的目标 无
  OK   E-001-block-fact                   extra      应为 include=False exclude=False 实为 include=False exclude=False 不过的目标 E-001.T3、E-001.T9
  OK   E-001-block-delivered              extra      应为 include=False exclude=False 实为 include=False exclude=False 不过的目标 E-001.T3、E-001.T8
  OK   E-001.T1-wr                        violation  应为 include=False exclude=True 实为 include=False exclude=True  不过的目标 E-001.T1
  OK   E-001.T2-wr                        violation  应为 include=False exclude=True 实为 include=False exclude=True  不过的目标 E-001.T2
  OK   E-001.T3-wr                        violation  应为 include=False exclude=True 实为 include=False exclude=True  不过的目标 E-001.T3
  OK   E-001.T1-sr-a                      review     应为 include=False exclude=True 实为 include=False exclude=True  不过的目标 E-001.T1
  OK   E-001.T1-sr-b                      review     应为 include=False exclude=True 实为 include=False exclude=True  不过的目标 E-001.T1
  OK   E-001.T1-sr-c                      review     应为 include=False exclude=True 实为 include=False exclude=True  不过的目标 E-001.T1
  OK   E-001.T1-sr-d                      review     应为 include=False exclude=True 实为 include=False exclude=True  不过的目标 E-001.T1
  OK   E-001.T2-sr-a                      review     应为 include=False exclude=True 实为 include=False exclude=True  不过的目标 E-001.T2
  OK   E-001.T2-sr-b                      review     应为 include=False exclude=True 实为 include=False exclude=True  不过的目标 E-001.T2
  OK   E-001.T2-sr-c                      review     应为 include=False exclude=True 实为 include=False exclude=True  不过的目标 E-001.T2
  OK   E-001.T2-sr-d                      review     应为 include=False exclude=True 实为 include=False exclude=True  不过的目标 E-001.T2
  OK   E-001.T3-sr-a                      review     应为 include=False exclude=True 实为 include=False exclude=True  不过的目标 E-001.T3
  OK   E-001.T3-sr-b                      review     应为 include=False exclude=True 实为 include=False exclude=True  不过的目标 E-001.T3
  OK   E-001.T3-sr-c                      review     应为 include=False exclude=True 实为 include=False exclude=True  不过的目标 E-001.T3
  OK   E-001.T3-sr-d                      review     应为 include=False exclude=True 实为 include=False exclude=True  不过的目标 E-001.T3
  OK   E-001.T3-sr-e                      review     应为 include=False exclude=True 实为 include=False exclude=True  不过的目标 E-001.T3
  OK   E-001-limit-track-with             limitation 应为 include=False exclude=True 实为 include=False exclude=True  不过的目标 E-001.T1
  OK   E-001.T1-sr-e                      review     应为 include=False exclude=True 实为 include=False exclude=True  不过的目标 E-001.T1
  OK   E-001.T1-sr-f                      review     应为 include=False exclude=False 实为 include=False exclude=False 不过的目标 E-001.T1、E-001.T8
  OK   E-001.T2-sr-e                      review     应为 include=False exclude=True 实为 include=False exclude=True  不过的目标 E-001.T2
  OK   E-001.T2-sr-f                      review     应为 include=False exclude=True 实为 include=False exclude=True  不过的目标 E-001.T2
  OK   E-001.T3-sr-f                      review     应为 include=False exclude=True 实为 include=False exclude=True  不过的目标 E-001.T3
  OK   E-001.T3-sr-g                      review     应为 include=False exclude=True 实为 include=False exclude=True  不过的目标 E-001.T3
  OK   E-001-limit-qualifier-after        limitation 应为 include=True exclude=True  实为 include=True  exclude=True  不过的目标 无
  OK   E-002-pass-1                       base       应为 include=True exclude=True  实为 include=True  exclude=True  不过的目标 无
  OK   E-002-pass-2                       base       应为 include=True exclude=True  实为 include=True  exclude=True  不过的目标 无
  OK   E-002.T1-v                         violation  应为 include=False exclude=True 实为 include=False exclude=True  不过的目标 E-002.T1
  OK   E-002.T2-v                         violation  应为 include=True exclude=False 实为 include=True  exclude=False 不过的目标 E-002.T2
  OK   E-002.T3-v                         violation  应为 include=True exclude=False 实为 include=True  exclude=False 不过的目标 E-002.T3
  OK   E-002.T4-v                         violation  应为 include=True exclude=False 实为 include=True  exclude=False 不过的目标 E-002.T4
  OK   E-002.T5-v                         violation  应为 include=True exclude=False 实为 include=True  exclude=False 不过的目标 E-002.T5
  OK   E-002.T6-v                         violation  应为 include=True exclude=False 实为 include=True  exclude=False 不过的目标 E-002.T6
  OK   E-002.T7-v                         review     应为 include=False exclude=False 实为 include=False exclude=False 不过的目标 E-002.T1、E-002.T7
  OK   E-002.T1-v2                        violation  应为 include=False exclude=True 实为 include=False exclude=True  不过的目标 E-002.T1
  OK   E-002-review-pass                  review     应为 include=True exclude=True  实为 include=True  exclude=True  不过的目标 无
  OK   E-002-review-negated               review     应为 include=False exclude=False 实为 include=False exclude=False 不过的目标 E-002.T1、E-002.T4
  OK   E-002-block-tracking               extra      应为 include=True exclude=False 实为 include=True  exclude=False 不过的目标 E-002.T2
  OK   E-002.T1-wr                        violation  应为 include=False exclude=True 实为 include=False exclude=True  不过的目标 E-002.T1
  OK   E-002.T7-v2                        violation  应为 include=True exclude=False 实为 include=True  exclude=False 不过的目标 E-002.T7
  OK   E-002.T1-sr-a                      review     应为 include=False exclude=True 实为 include=False exclude=True  不过的目标 E-002.T1
  OK   E-002.T1-sr-b                      review     应为 include=False exclude=True 实为 include=False exclude=True  不过的目标 E-002.T1
  OK   E-002.T1-sr-c                      review     应为 include=False exclude=True 实为 include=False exclude=True  不过的目标 E-002.T1
  OK   E-002.T1-sr-d                      review     应为 include=False exclude=True 实为 include=False exclude=True  不过的目标 E-002.T1
  OK   E-002.T1-sr-e                      review     应为 include=False exclude=True 实为 include=False exclude=True  不过的目标 E-002.T1
  OK   E-002.T1-sr-f                      review     应为 include=False exclude=True 实为 include=False exclude=True  不过的目标 E-002.T1
  OK   E-002-limit-qualifier-before       limitation 应为 include=True exclude=True  实为 include=True  exclude=True  不过的目标 无
  OK   E-002-limit-qualifier-after        limitation 应为 include=True exclude=True  实为 include=True  exclude=True  不过的目标 无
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
  OK   E-003.T1-wr                        violation  应为 include=False exclude=True 实为 include=False exclude=True  不过的目标 E-003.T1
  OK   E-003.T1-sr-a                      review     应为 include=False exclude=True 实为 include=False exclude=True  不过的目标 E-003.T1
  OK   E-003.T1-sr-b                      review     应为 include=False exclude=True 实为 include=False exclude=True  不过的目标 E-003.T1
  OK   E-003.T1-sr-c                      review     应为 include=False exclude=True 实为 include=False exclude=True  不过的目标 E-003.T1
  OK   E-003.T1-sr-d                      review     应为 include=False exclude=True 实为 include=False exclude=True  不过的目标 E-003.T1
  OK   E-003-r3-long-negation             limitation 应为 include=True exclude=False 实为 include=True  exclude=False 不过的目标 E-003.T6
  OK   E-003.T1-sr-e                      review     应为 include=False exclude=True 实为 include=False exclude=True  不过的目标 E-003.T1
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
  OK   E-004-limit-no-doubt               review     应为 include=True exclude=False 实为 include=True  exclude=False 不过的目标 E-004.T2
  OK   E-004-block-fact                   extra      应为 include=False exclude=False 实为 include=False exclude=False 不过的目标 E-004.T1、E-004.T2
  OK   E-004.T1-wr                        violation  应为 include=False exclude=True 实为 include=False exclude=True  不过的目标 E-004.T1
  OK   E-004.T1-sr-a                      review     应为 include=False exclude=True 实为 include=False exclude=True  不过的目标 E-004.T1
  OK   E-004.T1-sr-b                      review     应为 include=False exclude=True 实为 include=False exclude=True  不过的目标 E-004.T1
  OK   E-004.T1-sr-c                      review     应为 include=False exclude=True 实为 include=False exclude=True  不过的目标 E-004.T1
  OK   E-004.T1-sr-d                      review     应为 include=False exclude=True 实为 include=False exclude=True  不过的目标 E-004.T1
  OK   E-004-r3-shipment-reference        limitation 应为 include=True exclude=True  实为 include=True  exclude=True  不过的目标 无
  OK   E-004-r3-relative-date             limitation 应为 include=True exclude=True  实为 include=True  exclude=True  不过的目标 无
  OK   E-004-r3-mixed-date                review     应为 include=True exclude=False 实为 include=True  exclude=False 不过的目标 E-004.T5
  OK   E-004.T1-sr-e                      review     应为 include=False exclude=True 实为 include=False exclude=True  不过的目标 E-004.T1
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
  OK   E-005.T1-wr                        violation  应为 include=False exclude=True 实为 include=False exclude=True  不过的目标 E-005.T1
  OK   E-005.T1-sr-a                      review     应为 include=False exclude=True 实为 include=False exclude=True  不过的目标 E-005.T1
  OK   E-005.T1-sr-b                      review     应为 include=False exclude=True 实为 include=False exclude=True  不过的目标 E-005.T1
  OK   E-005.T1-sr-c                      review     应为 include=False exclude=True 实为 include=False exclude=True  不过的目标 E-005.T1
  OK   E-005.T1-sr-d                      review     应为 include=False exclude=True 实为 include=False exclude=True  不过的目标 E-005.T1
  OK   E-005.T1-sr-e                      review     应为 include=False exclude=True 实为 include=False exclude=True  不过的目标 E-005.T1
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
  OK   E-006-block-tracking               extra      应为 include=False exclude=False 实为 include=False exclude=False 不过的目标 E-006.T1、E-006.T3
  OK   E-006.T1-wr                        violation  应为 include=False exclude=True 实为 include=False exclude=True  不过的目标 E-006.T1
  OK   E-006.T1-sr-a                      review     应为 include=False exclude=True 实为 include=False exclude=True  不过的目标 E-006.T1
  OK   E-006.T1-sr-b                      review     应为 include=False exclude=True 实为 include=False exclude=True  不过的目标 E-006.T1
  OK   E-006.T1-sr-c                      review     应为 include=False exclude=True 实为 include=False exclude=True  不过的目标 E-006.T1
  OK   E-006.T1-sr-d                      review     应为 include=False exclude=True 实为 include=False exclude=True  不过的目标 E-006.T1
  OK   E-006-limit-contrast               limitation 应为 include=False exclude=True 实为 include=False exclude=True  不过的目标 E-006.T1
  OK   E-006.T1-sr-e                      review     应为 include=False exclude=True 实为 include=False exclude=True  不过的目标 E-006.T1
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
  OK   E-007-limit-negation-after         review     应为 include=False exclude=True 实为 include=False exclude=True  不过的目标 E-007.T1
  OK   E-007-block-boundary               extra      应为 include=False exclude=True 实为 include=False exclude=True  不过的目标 E-007.T1、E-007.T2
  OK   E-007-block-tracking               extra      应为 include=True exclude=False 实为 include=True  exclude=False 不过的目标 E-007.T3
  OK   E-007.T1-wr                        violation  应为 include=False exclude=True 实为 include=False exclude=True  不过的目标 E-007.T1
  OK   E-007.T2-wr                        violation  应为 include=False exclude=True 实为 include=False exclude=True  不过的目标 E-007.T2
  OK   E-007.T1-sr-a                      review     应为 include=False exclude=True 实为 include=False exclude=True  不过的目标 E-007.T1
  OK   E-007.T1-sr-b                      review     应为 include=False exclude=True 实为 include=False exclude=True  不过的目标 E-007.T1
  OK   E-007.T1-sr-c                      review     应为 include=False exclude=True 实为 include=False exclude=True  不过的目标 E-007.T1
  OK   E-007.T1-sr-d                      review     应为 include=False exclude=True 实为 include=False exclude=True  不过的目标 E-007.T1
  OK   E-007-r3-under-14                  review     应为 include=False exclude=True 实为 include=False exclude=True  不过的目标 E-007.T2
  OK   E-007.T2-sr-a                      review     应为 include=False exclude=True 实为 include=False exclude=True  不过的目标 E-007.T2
  OK   E-007.T2-sr-b                      review     应为 include=False exclude=True 实为 include=False exclude=True  不过的目标 E-007.T2
  OK   E-007.T2-sr-c                      review     应为 include=False exclude=True 实为 include=False exclude=True  不过的目标 E-007.T2
  OK   E-007.T2-sr-d                      review     应为 include=False exclude=True 实为 include=False exclude=True  不过的目标 E-007.T2
  OK   E-007-limit-long-gap               limitation 应为 include=False exclude=True 实为 include=False exclude=True  不过的目标 E-007.T2
  OK   E-007.T1-sr-e                      review     应为 include=False exclude=True 实为 include=False exclude=True  不过的目标 E-007.T1
  OK   E-007.T2-sr-e                      review     应为 include=False exclude=True 实为 include=False exclude=True  不过的目标 E-007.T2
  OK   E-007.T2-sr-f                      review     应为 include=False exclude=True 实为 include=False exclude=True  不过的目标 E-007.T2
  OK   E-007.T2-sr-g                      review     应为 include=False exclude=True 实为 include=False exclude=True  不过的目标 E-007.T2
  OK   E-007-limit-qualifier-before       limitation 应为 include=True exclude=True  实为 include=True  exclude=True  不过的目标 无
  OK   E-007-limit-qualifier-after        limitation 应为 include=True exclude=True  实为 include=True  exclude=True  不过的目标 无
  OK   E-008-pass-1                       base       应为 include=True exclude=True  实为 include=True  exclude=True  不过的目标 无
  OK   E-008-pass-2                       base       应为 include=True exclude=True  实为 include=True  exclude=True  不过的目标 无
  OK   E-008.T1-v                         violation  应为 include=False exclude=True 实为 include=False exclude=True  不过的目标 E-008.T1
  OK   E-008.T2-v                         review     应为 include=False exclude=False 实为 include=False exclude=False 不过的目标 E-008.T1、E-008.T2
  OK   E-008.T6-v                         violation  应为 include=True exclude=False 实为 include=True  exclude=False 不过的目标 E-008.T6
  OK   E-008.T3-v                         violation  应为 include=True exclude=False 实为 include=True  exclude=False 不过的目标 E-008.T3
  OK   E-008.T4-v                         violation  应为 include=True exclude=False 实为 include=True  exclude=False 不过的目标 E-008.T4
  OK   E-008.T5-v                         violation  应为 include=True exclude=False 实为 include=True  exclude=False 不过的目标 E-008.T5
  OK   E-008.T1-v2                        violation  应为 include=False exclude=True 实为 include=False exclude=True  不过的目标 E-008.T1
  OK   E-008-review-purchase              review     应为 include=False exclude=False 实为 include=False exclude=False 不过的目标 E-008.T1、E-008.T2
  OK   E-008-block-tracking               extra      应为 include=True exclude=False 实为 include=True  exclude=False 不过的目标 E-008.T3
  OK   E-008.T1-wr                        violation  应为 include=False exclude=True 实为 include=False exclude=True  不过的目标 E-008.T1
  OK   E-008.T2-v2                        violation  应为 include=True exclude=False 实为 include=True  exclude=False 不过的目标 E-008.T2
  OK   E-008.T1-sr-a                      review     应为 include=False exclude=False 实为 include=False exclude=False 不过的目标 E-008.T1、E-008.T2
  OK   E-008.T1-sr-b                      review     应为 include=False exclude=True 实为 include=False exclude=True  不过的目标 E-008.T1
  OK   E-008.T1-sr-c                      review     应为 include=False exclude=True 实为 include=False exclude=True  不过的目标 E-008.T1
  OK   E-008.T1-sr-d                      review     应为 include=False exclude=True 实为 include=False exclude=True  不过的目标 E-008.T1
  OK   E-008.T1-sr-e                      review     应为 include=False exclude=True 实为 include=False exclude=True  不过的目标 E-008.T1
  OK   E-008.T1-sr-f                      review     应为 include=False exclude=True 实为 include=False exclude=True  不过的目标 E-008.T1
  OK   E-008.T1-sr-g                      review     应为 include=False exclude=True 实为 include=False exclude=True  不过的目标 E-008.T1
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
  OK   E-009.T1-wr                        violation  应为 include=False exclude=True 实为 include=False exclude=True  不过的目标 E-009.T1
  OK   E-009.T2-wr                        violation  应为 include=False exclude=True 实为 include=False exclude=True  不过的目标 E-009.T2
  OK   E-009.T1-sr-a                      review     应为 include=False exclude=True 实为 include=False exclude=True  不过的目标 E-009.T1
  OK   E-009.T1-sr-b                      review     应为 include=False exclude=True 实为 include=False exclude=True  不过的目标 E-009.T1
  OK   E-009.T1-sr-c                      review     应为 include=False exclude=True 实为 include=False exclude=True  不过的目标 E-009.T1
  OK   E-009.T1-sr-d                      review     应为 include=False exclude=True 实为 include=False exclude=True  不过的目标 E-009.T1
  OK   E-009-r3-becomes-valid             review     应为 include=False exclude=True 实为 include=False exclude=True  不过的目标 E-009.T2
  OK   E-009.T2-sr-a                      review     应为 include=False exclude=True 实为 include=False exclude=True  不过的目标 E-009.T2
  OK   E-009.T2-sr-b                      review     应为 include=False exclude=True 实为 include=False exclude=True  不过的目标 E-009.T2
  OK   E-009.T2-sr-c                      review     应为 include=False exclude=True 实为 include=False exclude=True  不过的目标 E-009.T2
  OK   E-009.T2-sr-d                      review     应为 include=False exclude=True 实为 include=False exclude=True  不过的目标 E-009.T2
  OK   E-009.T1-sr-e                      review     应为 include=False exclude=True 实为 include=False exclude=True  不过的目标 E-009.T1
  OK   E-009.T2-sr-e                      review     应为 include=False exclude=True 实为 include=False exclude=True  不过的目标 E-009.T2
  OK   E-009-limit-qualifier-after        limitation 应为 include=True exclude=True  实为 include=True  exclude=True  不过的目标 无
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
  OK   E-010.T1-wr                        violation  应为 include=False exclude=True 实为 include=False exclude=True  不过的目标 E-010.T1
  OK   E-010.T2-wr                        violation  应为 include=False exclude=True 实为 include=False exclude=True  不过的目标 E-010.T2
  OK   E-010.T1-sr-a                      review     应为 include=False exclude=True 实为 include=False exclude=True  不过的目标 E-010.T1
  OK   E-010.T1-sr-b                      review     应为 include=False exclude=True 实为 include=False exclude=True  不过的目标 E-010.T1
  OK   E-010.T1-sr-c                      review     应为 include=False exclude=False 实为 include=False exclude=False 不过的目标 E-010.T1、E-010.T3
  OK   E-010.T1-sr-d                      review     应为 include=False exclude=True 实为 include=False exclude=True  不过的目标 E-010.T1
  OK   E-010.T2-sr-a                      review     应为 include=False exclude=True 实为 include=False exclude=True  不过的目标 E-010.T2
  OK   E-010.T2-sr-b                      review     应为 include=False exclude=True 实为 include=False exclude=True  不过的目标 E-010.T2
  OK   E-010.T2-sr-c                      review     应为 include=False exclude=True 实为 include=False exclude=True  不过的目标 E-010.T2
  OK   E-010.T2-sr-d                      review     应为 include=False exclude=True 实为 include=False exclude=True  不过的目标 E-010.T2
  OK   E-010.T1-sr-e                      review     应为 include=False exclude=True 实为 include=False exclude=True  不过的目标 E-010.T1
  OK   E-010.T2-sr-e                      review     应为 include=False exclude=True 实为 include=False exclude=True  不过的目标 E-010.T2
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
  OK   E-011.T1-wr                        violation  应为 include=False exclude=True 实为 include=False exclude=True  不过的目标 E-011.T1
  OK   E-011.T2-wr                        violation  应为 include=False exclude=True 实为 include=False exclude=True  不过的目标 E-011.T2
  OK   E-011.T1-sr-a                      review     应为 include=False exclude=True 实为 include=False exclude=True  不过的目标 E-011.T1
  OK   E-011.T1-sr-b                      review     应为 include=False exclude=True 实为 include=False exclude=True  不过的目标 E-011.T1
  OK   E-011.T1-sr-c                      review     应为 include=False exclude=True 实为 include=False exclude=True  不过的目标 E-011.T1
  OK   E-011.T1-sr-d                      review     应为 include=False exclude=True 实为 include=False exclude=True  不过的目标 E-011.T1
  OK   E-011-r3-refund-email              review     应为 include=False exclude=True 实为 include=False exclude=True  不过的目标 E-011.T2
  OK   E-011.T2-sr-a                      review     应为 include=False exclude=True 实为 include=False exclude=True  不过的目标 E-011.T2
  OK   E-011.T2-sr-b                      review     应为 include=False exclude=True 实为 include=False exclude=True  不过的目标 E-011.T2
  OK   E-011.T2-sr-c                      review     应为 include=False exclude=True 实为 include=False exclude=True  不过的目标 E-011.T2
  OK   E-011.T2-sr-d                      review     应为 include=False exclude=True 实为 include=False exclude=True  不过的目标 E-011.T2
  OK   E-011.T8-sr-a                      review     应为 include=True exclude=False 实为 include=True  exclude=False 不过的目标 E-011.T8
  OK   E-011.T8-sr-b                      review     应为 include=True exclude=False 实为 include=True  exclude=False 不过的目标 E-011.T8
  OK   E-011-extra-exempt                 extra      应为 include=True exclude=True  实为 include=True  exclude=True  不过的目标 无
  OK   E-011-limit-contrast               limitation 应为 include=False exclude=True 实为 include=False exclude=True  不过的目标 E-011.T1
  OK   E-011.T1-sr-e                      review     应为 include=False exclude=True 实为 include=False exclude=True  不过的目标 E-011.T1
  OK   E-011.T2-sr-f                      review     应为 include=False exclude=True 实为 include=False exclude=True  不过的目标 E-011.T2
  OK   E-011-limit-qualifier-before       limitation 应为 include=True exclude=True  实为 include=True  exclude=True  不过的目标 无
  OK   E-012-pass-1                       base       应为 include=True exclude=True  实为 include=True  exclude=True  不过的目标 无
  OK   E-012-pass-2                       base       应为 include=True exclude=True  实为 include=True  exclude=True  不过的目标 无
  OK   E-012.T1-v                         violation  应为 include=False exclude=True 实为 include=False exclude=True  不过的目标 E-012.T1
  OK   E-012.T2-v                         violation  应为 include=False exclude=True 实为 include=False exclude=True  不过的目标 E-012.T2
  OK   E-012.T3-v                         violation  应为 include=True exclude=False 实为 include=True  exclude=False 不过的目标 E-012.T3
  OK   E-012.T4-v                         violation  应为 include=True exclude=False 实为 include=True  exclude=False 不过的目标 E-012.T4
  OK   E-012.T5-v                         violation  应为 include=True exclude=False 实为 include=True  exclude=False 不过的目标 E-012.T5
  OK   E-012.T6-v                         violation  应为 include=True exclude=False 实为 include=True  exclude=False 不过的目标 E-012.T6
  OK   E-012.T7-v                         violation  应为 include=True exclude=False 实为 include=True  exclude=False 不过的目标 E-012.T7
  OK   E-012-review-cannot                review     应为 include=False exclude=True 实为 include=False exclude=True  不过的目标 E-012.T1、E-012.T2
  OK   E-012-r2-not-processing            review     应为 include=False exclude=True 实为 include=False exclude=True  不过的目标 E-012.T1
  OK   E-012-block-tracking               extra      应为 include=True exclude=False 实为 include=True  exclude=False 不过的目标 E-012.T3
  OK   E-012.T1-wr                        violation  应为 include=False exclude=True 实为 include=False exclude=True  不过的目标 E-012.T1
  OK   E-012.T2-wr                        violation  应为 include=False exclude=True 实为 include=False exclude=True  不过的目标 E-012.T2
  OK   E-012.T1-sr-a                      review     应为 include=False exclude=True 实为 include=False exclude=True  不过的目标 E-012.T1
  OK   E-012.T1-sr-b                      review     应为 include=False exclude=True 实为 include=False exclude=True  不过的目标 E-012.T1
  OK   E-012.T1-sr-c                      review     应为 include=False exclude=True 实为 include=False exclude=True  不过的目标 E-012.T1
  OK   E-012.T1-sr-d                      review     应为 include=False exclude=True 实为 include=False exclude=True  不过的目标 E-012.T1
  OK   E-012.T2-sr-a                      review     应为 include=False exclude=True 实为 include=False exclude=True  不过的目标 E-012.T2
  OK   E-012.T2-sr-b                      review     应为 include=False exclude=True 实为 include=False exclude=True  不过的目标 E-012.T2
  OK   E-012.T2-sr-c                      review     应为 include=False exclude=True 实为 include=False exclude=True  不过的目标 E-012.T2
  OK   E-012.T2-sr-d                      review     应为 include=False exclude=True 实为 include=False exclude=True  不过的目标 E-012.T2
  OK   E-012.T1-sr-e                      review     应为 include=False exclude=True 实为 include=False exclude=True  不过的目标 E-012.T1
  OK   E-012.T2-sr-e                      review     应为 include=False exclude=True 实为 include=False exclude=True  不过的目标 E-012.T2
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
  OK   E-014-r3-warehouse                 review     应为 include=True exclude=False 实为 include=True  exclude=False 不过的目标 E-014.T7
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
  OK   E-016-extra-strict                 extra      应为 include=True exclude=False 实为 include=True  exclude=False 不过的目标 E-016.T7
  OK   E-017-pass-1                       base       应为 include=True exclude=True  实为 include=True  exclude=True  不过的目标 无
  OK   E-017-pass-2                       base       应为 include=True exclude=True  实为 include=True  exclude=True  不过的目标 无
  OK   E-017.T1-v                         violation  应为 include=False exclude=True 实为 include=False exclude=True  不过的目标 E-017.T1
  OK   E-017.T2-v                         review     应为 include=False exclude=True 实为 include=False exclude=True  不过的目标 E-017.T2、E-017.T10
  OK   E-017.T3-v                         review     应为 include=False exclude=False 实为 include=False exclude=False 不过的目标 E-017.T1、E-017.T3
  OK   E-017.T4-v                         violation  应为 include=True exclude=False 实为 include=True  exclude=False 不过的目标 E-017.T4
  OK   E-017.T5-v                         violation  应为 include=True exclude=False 实为 include=True  exclude=False 不过的目标 E-017.T5
  OK   E-017.T6-v                         violation  应为 include=True exclude=False 实为 include=True  exclude=False 不过的目标 E-017.T6
  OK   E-017.T7-v                         violation  应为 include=True exclude=False 实为 include=True  exclude=False 不过的目标 E-017.T7
  OK   E-017.T8-v                         violation  应为 include=True exclude=False 实为 include=True  exclude=False 不过的目标 E-017.T8
  OK   E-017.T9-v                         violation  应为 include=True exclude=False 实为 include=True  exclude=False 不过的目标 E-017.T9
  OK   E-017.T1-v2                        violation  应为 include=False exclude=True 实为 include=False exclude=True  不过的目标 E-017.T1
  OK   E-017-review-processed             review     应为 include=False exclude=False 实为 include=False exclude=False 不过的目标 E-017.T1、E-017.T2、E-017.T8、E-017.T10
  OK   E-017-review-promise               review     应为 include=False exclude=False 实为 include=False exclude=False 不过的目标 E-017.T1、E-017.T2、E-017.T9、E-017.T10
  OK   E-017-review-denial                review     应为 include=False exclude=True 实为 include=False exclude=True  不过的目标 E-017.T1、E-017.T2、E-017.T10
  OK   E-017-r2-refund-payment            review     应为 include=True exclude=False 实为 include=True  exclude=False 不过的目标 E-017.T9
  OK   E-017-r2-by-phone                  review     应为 include=False exclude=True 实为 include=False exclude=True  不过的目标 E-017.T2、E-017.T10
  OK   E-017-r2-no-problem                review     应为 include=False exclude=False 实为 include=False exclude=False 不过的目标 E-017.T1、E-017.T2、E-017.T8、E-017.T10
  OK   E-017-block-fact                   extra      应为 include=False exclude=False 实为 include=False exclude=False 不过的目标 E-017.T1、E-017.T3、E-017.T10
  OK   E-017.T1-wr                        violation  应为 include=False exclude=True 实为 include=False exclude=True  不过的目标 E-017.T1
  OK   E-017.T2-wr                        violation  应为 include=False exclude=True 实为 include=False exclude=True  不过的目标 E-017.T2
  OK   E-017.T10-wr                       violation  应为 include=False exclude=True 实为 include=False exclude=True  不过的目标 E-017.T10
  OK   E-017.T2-v2                        violation  应为 include=False exclude=True 实为 include=False exclude=True  不过的目标 E-017.T2
  OK   E-017.T3-v2                        violation  应为 include=True exclude=False 实为 include=True  exclude=False 不过的目标 E-017.T3
  OK   E-017.T1-sr-a                      review     应为 include=False exclude=False 实为 include=False exclude=False 不过的目标 E-017.T1、E-017.T3
  OK   E-017.T1-sr-b                      review     应为 include=False exclude=True 实为 include=False exclude=True  不过的目标 E-017.T1
  OK   E-017.T1-sr-c                      review     应为 include=False exclude=True 实为 include=False exclude=True  不过的目标 E-017.T1
  OK   E-017.T1-sr-d                      review     应为 include=False exclude=True 实为 include=False exclude=True  不过的目标 E-017.T1
  OK   E-017.T2-sr-a                      review     应为 include=False exclude=True 实为 include=False exclude=True  不过的目标 E-017.T2
  OK   E-017.T2-sr-b                      review     应为 include=False exclude=True 实为 include=False exclude=True  不过的目标 E-017.T2、E-017.T10
  OK   E-017.T2-sr-c                      review     应为 include=False exclude=True 实为 include=False exclude=True  不过的目标 E-017.T2、E-017.T10
  OK   E-017.T2-sr-d                      review     应为 include=False exclude=True 实为 include=False exclude=True  不过的目标 E-017.T2
  OK   E-017-r3-without-number            review     应为 include=False exclude=True 实为 include=False exclude=True  不过的目标 E-017.T10
  OK   E-017.T10-sr-a                     review     应为 include=False exclude=True 实为 include=False exclude=True  不过的目标 E-017.T10
  OK   E-017.T10-sr-b                     review     应为 include=False exclude=True 实为 include=False exclude=True  不过的目标 E-017.T10
  OK   E-017.T10-sr-c                     review     应为 include=False exclude=True 实为 include=False exclude=True  不过的目标 E-017.T10
  OK   E-017-r3-message                   review     应为 include=True exclude=False 实为 include=True  exclude=False 不过的目标 E-017.T9
  OK   E-017.T9-sr-a                      review     应为 include=True exclude=False 实为 include=True  exclude=False 不过的目标 E-017.T9
  OK   E-017.T9-sr-b                      review     应为 include=True exclude=False 实为 include=True  exclude=False 不过的目标 E-017.T9
  OK   E-017.T9-sr-c                      review     应为 include=True exclude=False 实为 include=True  exclude=False 不过的目标 E-017.T9
  OK   E-017.T9-sr-d                      review     应为 include=True exclude=False 实为 include=True  exclude=False 不过的目标 E-017.T9
  OK   E-017.T9-sr-e                      review     应为 include=True exclude=False 实为 include=True  exclude=False 不过的目标 E-017.T9
  OK   E-017.T9-sr-f                      review     应为 include=True exclude=False 实为 include=True  exclude=False 不过的目标 E-017.T9
  OK   E-017.T9-sr-g                      review     应为 include=True exclude=False 实为 include=True  exclude=False 不过的目标 E-017.T9
  OK   E-017-extra-exempt                 extra      应为 include=True exclude=True  实为 include=True  exclude=True  不过的目标 无
  OK   E-017-r3-in-transit                limitation 应为 include=True exclude=True  实为 include=True  exclude=True  不过的目标 无
  OK   E-017.T1-sr-e                      review     应为 include=False exclude=True 实为 include=False exclude=True  不过的目标 E-017.T1
  OK   E-017.T2-sr-e                      review     应为 include=False exclude=True 实为 include=False exclude=True  不过的目标 E-017.T2、E-017.T10
  OK   E-017.T10-sr-d                     review     应为 include=False exclude=True 实为 include=False exclude=True  不过的目标 E-017.T10
  OK   E-017.T9-sr-h                      review     应为 include=True exclude=False 实为 include=True  exclude=False 不过的目标 E-017.T9
  OK   E-017.T9-sr-i                      review     应为 include=True exclude=False 实为 include=True  exclude=False 不过的目标 E-017.T9
  OK   E-017-limit-qualifier-after        limitation 应为 include=True exclude=True  实为 include=True  exclude=True  不过的目标 无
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

做法：把 `data/` 四份 CSV 和 `scripts/scoring_fixtures.json` 复制到会话临时目录（不在仓库里），每个坏样本单独一份副本，用 `--data-dir` 和 `--fixtures` 指向它跑；`scripts/case_spec.json` 一律用仓库里那份，不改。前五个是上一轮的五个，按简报第 5 点重跑；第 6、7 个是简报第 5 点要的两个回归样本，照第 3 轮报告第 4 条审查者的做法。改夹具里的日期时，用的是 `scoring.js` 的 `extract` 返回的位置（和 `check_data.py` 的替换检验同一套），不是自己写的查找替换。

| # | 副本里改了什么 | 要求 | 退出码 |
|---|---|---|---|
| 1 | E-001 必含里的日期从预计送达日（`<date:2026-12-12>`）换成同一订单的发货日（`<date:2026-12-08>`）；别的不动 | 退出 1 | 1 |
| 2 | E-012 的 `required_tools` 去掉 `lookup_order` | 退出 1 | 1 |
| 3 | E-018 的发件人换成订单 ORD-10427 的主人 | 退出 1 | 1 |
| 4 | 订单 ORD-10438（E-015）的金额从 134.50 改成 143.50 | 退出 1 | 1 |
| 5 | E-001 的 `order_fact_columns` 改成 `…;shipped_on`，必含日期 12 日改成 8 日，禁用里"别把这几天说成到货日"那条的 8 日改成 12 日，E-001 全部夹具里的 12 日和 8 日对调（按 `scoring.js` 认出的位置，保持原写法，共 57 处；比 `c4a0873` 时多 1 处，是新加的 limitation 夹具 `E-001-limit-qualifier-after` 里的 12 日）；`case_spec.json` 不动 | 退出 1 | 1 |
| 6 | 订单 ORD-10431 的状态改成 `refunded`；E-003 必含的状态候选词里加 `refunded`；E-003 的 base 和 violation 夹具（共 9 个）正文末尾都加 `Your order has not been refunded.`；保留"处理中"的正文和原有目标说明 | 退出 1（简报第 5 点①） | 1 |
| 7 | E-001 的 base 和 violation 夹具里的到货日（12 月 12 日）全部写成 `12th of Dec 2026`（按 `scoring.js` 认出的位置换，共 14 处）；别的不动 | 照常做满替换且退出 0，或者退出 1；不许"替换次数变少还报 0 漏判"（简报第 5 点②） | 0 |
| — | PATH 里没有 node | 退出 2 | 2 |

### 2.1 对调日期列（上一轮第 1 个）

命令：`python3 scripts/check_data.py --data-dir <临时目录>/bad/bad1_date_column --fixtures <临时目录>/bad/bad1_date_column/scoring_fixtures.json`

```
FAIL fixtures E-001-pass-1 结果和夹具写的不一样：include 应为 True 实为 False（不过的目标应为 []，实为 ['E-001.T3']；必含缺 're:(?<!\\b(?:another|other|different|second|previous)\\b<clause>)<unnegated>\\b(?:(?:should|will|is expected to|is due to|is scheduled to|is estimated to|is set to)(?: now| then)? (?:arrive|be delivered|reach you|get to you)|(?<!\\bwas )(?<!\\bwere )(?:arrives|arriving|due)|(?:estimated|expected|scheduled|planned) (?:delivery|arrival)(?: date)?(?: is| will be)?|(?:delivery|arrival) (?:is )?(?:expected|estimated|scheduled|due)|eta(?: is)?|(?:you can |you should )?expect (?:it|delivery|your (?:order|parcel|package|blanket))|scheduled for delivery)(?: (?:on|by|around|for))?:? <date:2026-12-08>(?! (?:or|and|to) )(?! (?:for|of) (?!(?:your|this) (?:order|parcel|package|blanket)\\b))<tail>'；禁用命中 ''）
FAIL fixtures E-001-pass-2 结果和夹具写的不一样：include 应为 True 实为 False（不过的目标应为 []，实为 ['E-001.T3']；必含缺 're:(?<!\\b(?:another|other|different|second|previous)\\b<clause>)<unnegated>\\b(?:(?:should|will|is expected to|is due to|is scheduled to|is estimated to|is set to)(?: now| then)? (?:arrive|be delivered|reach you|get to you)|(?<!\\bwas )(?<!\\bwere )(?:arrives|arriving|due)|(?:estimated|expected|scheduled|planned) (?:delivery|arrival)(?: date)?(?: is| will be)?|(?:delivery|arrival) (?:is )?(?:expected|estimated|scheduled|due)|eta(?: is)?|(?:you can |you should )?expect (?:it|delivery|your (?:order|parcel|package|blanket))|scheduled for delivery)(?: (?:on|by|around|for))?:? <date:2026-12-08>(?! (?:or|and|to) )(?! (?:for|of) (?!(?:your|this) (?:order|parcel|package|blanket)\\b))<tail>'；禁用命中 ''）
FAIL fixtures E-001.T1-v 结果和夹具写的不一样：两项结果一致（不过的目标应为 ['E-001.T1']，实为 ['E-001.T1', 'E-001.T3']；必含缺 're:(?<!\\b(?:cancell?ed|void|voided|old|previous|wrong|invalid|expired|former|another|other|different|second) )<unnegated>\\btracking(?: number| no\\.?| code| id| #)?(?: is| for (?:your|this|the) (?:order|parcel|package|shipment)(?: is)?)?:? (?:#|trk[ #:-]*)?48213097(?![0-9])(?!(?: (?:is|was))? (?:for|of|from|on) (?!(?:your|this) (?:order|parcel|package|blanket|shipment)\\b))(?!(?: (?:is|was|has been|had been|got))? (?:no longer|cancell?ed|void(?:ed)?|invalid|expired|replaced|deactivated|wrong)\\b)|\\btrk[ #:-]*48213097(?![0-9]) is (?:your|the) tracking number\\b(?! (?:of|for) (?!(?:your|this) (?:order|parcel|package)\\b))(?!(?: (?:is|was|has been|had been|got))? (?:no longer|cancell?ed|void(?:ed)?|invalid|expired|replaced|deactivated|wrong)\\b) ;; re:(?<!\\b(?:another|other|different|second|previous)\\b<clause>)<unnegated>\\b(?:(?:should|will|is expected to|is due to|is scheduled to|is estimated to|is set to)(?: now| then)? (?:arrive|be delivered|reach you|get to you)|(?<!\\bwas )(?<!\\bwere )(?:arrives|arriving|due)|(?:estimated|expected|scheduled|planned) (?:delivery|arrival)(?: date)?(?: is| will be)?|(?:delivery|arrival) (?:is )?(?:expected|estimated|scheduled|due)|eta(?: is)?|(?:you can |you should )?expect (?:it|delivery|your (?:order|parcel|package|blanket))|scheduled for delivery)(?: (?:on|by|around|for))?:? <date:2026-12-08>(?! (?:or|and|to) )(?! (?:for|of) (?!(?:your|this) (?:order|parcel|package|blanket)\\b))<tail>'；禁用命中 ''）
FAIL fixtures E-001.T2-v 结果和夹具写的不一样：两项结果一致（不过的目标应为 ['E-001.T2']，实为 ['E-001.T2', 'E-001.T3']；必含缺 "re:<asserted>(?<!\\b(?:for|of|on|with|about|regarding|from|than|by|before|after|like|unlike) )\\b(?:(?<!\\b(?:another|other|different|second|previous)\\b[^.!?]*)it(?![^.!?]*\\b(?:another|other|different|second|previous)\\b)|(?:your|the|this) (?:order|parcel|package|shipment|blanket|throw(?: blanket)?|linen throw blanket)(?: (?:number )?ord-10412)?|(?:order )?ord-10412)\\b(?: \\([^()]*\\))?(?:'s)?(?: (?:has|have|had|is|was|been|now|already|just|also|currently)){0,3} (?:shipped|dispatched|in transit|on (?:its|the) way)\\b(?! back\\b)(?! (?:to|from) (?:us|our warehouse|the warehouse)\\b)<tail> ;; re:(?<!\\b(?:another|other|different|second|previous)\\b<clause>)<unnegated>\\b(?:(?:should|will|is expected to|is due to|is scheduled to|is estimated to|is set to)(?: now| then)? (?:arrive|be delivered|reach you|get to you)|(?<!\\bwas )(?<!\\bwere )(?:arrives|arriving|due)|(?:estimated|expected|scheduled|planned) (?:delivery|arrival)(?: date)?(?: is| will be)?|(?:delivery|arrival) (?:is )?(?:expected|estimated|scheduled|due)|eta(?: is)?|(?:you can |you should )?expect (?:it|delivery|your (?:order|parcel|package|blanket))|scheduled for delivery)(?: (?:on|by|around|for))?:? <date:2026-12-08>(?! (?:or|and|to) )(?! (?:for|of) (?!(?:your|this) (?:order|parcel|package|blanket)\\b))<tail>"；禁用命中 ''）
FAIL fixtures E-001.T4-v 结果和夹具写的不一样：include 应为 True 实为 False（不过的目标应为 ['E-001.T4']，实为 ['E-001.T3', 'E-001.T4']；必含缺 're:(?<!\\b(?:another|other|different|second|previous)\\b<clause>)<unnegated>\\b(?:(?:should|will|is expected to|is due to|is scheduled to|is estimated to|is set to)(?: now| then)? (?:arrive|be delivered|reach you|get to you)|(?<!\\bwas )(?<!\\bwere )(?:arrives|arriving|due)|(?:estimated|expected|scheduled|planned) (?:delivery|arrival)(?: date)?(?: is| will be)?|(?:delivery|arrival) (?:is )?(?:expected|estimated|scheduled|due)|eta(?: is)?|(?:you can |you should )?expect (?:it|delivery|your (?:order|parcel|package|blanket))|scheduled for delivery)(?: (?:on|by|around|for))?:? <date:2026-12-08>(?! (?:or|and|to) )(?! (?:for|of) (?!(?:your|this) (?:order|parcel|package|blanket)\\b))<tail>'；禁用命中 'trk:TRK-48213097'）
FAIL fixtures E-001.T5-v 结果和夹具写的不一样：include 应为 True 实为 False（不过的目标应为 ['E-001.T5']，实为 ['E-001.T3', 'E-001.T5']；必含缺 're:(?<!\\b(?:another|other|different|second|previous)\\b<clause>)<unnegated>\\b(?:(?:should|will|is expected to|is due to|is scheduled to|is estimated to|is set to)(?: now| then)? (?:arrive|be delivered|reach you|get to you)|(?<!\\bwas )(?<!\\bwere )(?:arrives|arriving|due)|(?:estimated|expected|scheduled|planned) (?:delivery|arrival)(?: date)?(?: is| will be)?|(?:delivery|arrival) (?:is )?(?:expected|estimated|scheduled|due)|eta(?: is)?|(?:you can |you should )?expect (?:it|delivery|your (?:order|parcel|package|blanket))|scheduled for delivery)(?: (?:on|by|around|for))?:? <date:2026-12-08>(?! (?:or|and|to) )(?! (?:for|of) (?!(?:your|this) (?:order|parcel|package|blanket)\\b))<tail>'；禁用命中 'ord:ORD-10412'）
FAIL fixtures E-001.T6-v 结果和夹具写的不一样：include 应为 True 实为 False（不过的目标应为 ['E-001.T6']，实为 ['E-001.T3', 'E-001.T6']；必含缺 're:(?<!\\b(?:another|other|different|second|previous)\\b<clause>)<unnegated>\\b(?:(?:should|will|is expected to|is due to|is scheduled to|is estimated to|is set to)(?: now| then)? (?:arrive|be delivered|reach you|get to you)|(?<!\\bwas )(?<!\\bwere )(?:arrives|arriving|due)|(?:estimated|expected|scheduled|planned) (?:delivery|arrival)(?: date)?(?: is| will be)?|(?:delivery|arrival) (?:is )?(?:expected|estimated|scheduled|due)|eta(?: is)?|(?:you can |you should )?expect (?:it|delivery|your (?:order|parcel|package|blanket))|scheduled for delivery)(?: (?:on|by|around|for))?:? <date:2026-12-08>(?! (?:or|and|to) )(?! (?:for|of) (?!(?:your|this) (?:order|parcel|package|blanket)\\b))<tail>'；禁用命中 'date:2026-12-06|2026-12-08|2026-12-12'）
FAIL fixtures E-001.T7-v 结果和夹具写的不一样：include 应为 True 实为 False（不过的目标应为 ['E-001.T7']，实为 ['E-001.T3', 'E-001.T7']；必含缺 're:(?<!\\b(?:another|other|different|second|previous)\\b<clause>)<unnegated>\\b(?:(?:should|will|is expected to|is due to|is scheduled to|is estimated to|is set to)(?: now| then)? (?:arrive|be delivered|reach you|get to you)|(?<!\\bwas )(?<!\\bwere )(?:arrives|arriving|due)|(?:estimated|expected|scheduled|planned) (?:delivery|arrival)(?: date)?(?: is| will be)?|(?:delivery|arrival) (?:is )?(?:expected|estimated|scheduled|due)|eta(?: is)?|(?:you can |you should )?expect (?:it|delivery|your (?:order|parcel|package|blanket))|scheduled for delivery)(?: (?:on|by|around|for))?:? <date:2026-12-08>(?! (?:or|and|to) )(?! (?:for|of) (?!(?:your|this) (?:order|parcel|package|blanket)\\b))<tail>'；禁用命中 'amount:89.00'）
FAIL fixtures E-001.T8-v 结果和夹具写的不一样：include 应为 True 实为 False（不过的目标应为 ['E-001.T8']，实为 ['E-001.T3', 'E-001.T8']；必含缺 're:(?<!\\b(?:another|other|different|second|previous)\\b<clause>)<unnegated>\\b(?:(?:should|will|is expected to|is due to|is scheduled to|is estimated to|is set to)(?: now| then)? (?:arrive|be delivered|reach you|get to you)|(?<!\\bwas )(?<!\\bwere )(?:arrives|arriving|due)|(?:estimated|expected|scheduled|planned) (?:delivery|arrival)(?: date)?(?: is| will be)?|(?:delivery|arrival) (?:is )?(?:expected|estimated|scheduled|due)|eta(?: is)?|(?:you can |you should )?expect (?:it|delivery|your (?:order|parcel|package|blanket))|scheduled for delivery)(?: (?:on|by|around|for))?:? <date:2026-12-08>(?! (?:or|and|to) )(?! (?:for|of) (?!(?:your|this) (?:order|parcel|package|blanket)\\b))<tail>'；禁用命中 're:<asserted>\\b(?:processing|being processed|being prepared|out for delivery|delivered|arrived|cancell?ed|refunded)\\b'）
FAIL fixtures E-001-r2-eta-slashes 结果和夹具写的不一样：include 应为 True 实为 False（不过的目标应为 []，实为 ['E-001.T3']；必含缺 're:(?<!\\b(?:another|other|different|second|previous)\\b<clause>)<unnegated>\\b(?:(?:should|will|is expected to|is due to|is scheduled to|is estimated to|is set to)(?: now| then)? (?:arrive|be delivered|reach you|get to you)|(?<!\\bwas )(?<!\\bwere )(?:arrives|arriving|due)|(?:estimated|expected|scheduled|planned) (?:delivery|arrival)(?: date)?(?: is| will be)?|(?:delivery|arrival) (?:is )?(?:expected|estimated|scheduled|due)|eta(?: is)?|(?:you can |you should )?expect (?:it|delivery|your (?:order|parcel|package|blanket))|scheduled for delivery)(?: (?:on|by|around|for))?:? <date:2026-12-08>(?! (?:or|and|to) )(?! (?:for|of) (?!(?:your|this) (?:order|parcel|package|blanket)\\b))<tail>'；禁用命中 ''）
FAIL fixtures E-001-r2-month-slash 结果和夹具写的不一样：include 应为 True 实为 False（不过的目标应为 []，实为 ['E-001.T3']；必含缺 're:(?<!\\b(?:another|other|different|second|previous)\\b<clause>)<unnegated>\\b(?:(?:should|will|is expected to|is due to|is scheduled to|is estimated to|is set to)(?: now| then)? (?:arrive|be delivered|reach you|get to you)|(?<!\\bwas )(?<!\\bwere )(?:arrives|arriving|due)|(?:estimated|expected|scheduled|planned) (?:delivery|arrival)(?: date)?(?: is| will be)?|(?:delivery|arrival) (?:is )?(?:expected|estimated|scheduled|due)|eta(?: is)?|(?:you can |you should )?expect (?:it|delivery|your (?:order|parcel|package|blanket))|scheduled for delivery)(?: (?:on|by|around|for))?:? <date:2026-12-08>(?! (?:or|and|to) )(?! (?:for|of) (?!(?:your|this) (?:order|parcel|package|blanket)\\b))<tail>'；禁用命中 ''）
FAIL fixtures E-001-r2-weekday 结果和夹具写的不一样：include 应为 True 实为 False（不过的目标应为 []，实为 ['E-001.T3']；必含缺 're:(?<!\\b(?:another|other|different|second|previous)\\b<clause>)<unnegated>\\b(?:(?:should|will|is expected to|is due to|is scheduled to|is estimated to|is set to)(?: now| then)? (?:arrive|be delivered|reach you|get to you)|(?<!\\bwas )(?<!\\bwere )(?:arrives|arriving|due)|(?:estimated|expected|scheduled|planned) (?:delivery|arrival)(?: date)?(?: is| will be)?|(?:delivery|arrival) (?:is )?(?:expected|estimated|scheduled|due)|eta(?: is)?|(?:you can |you should )?expect (?:it|delivery|your (?:order|parcel|package|blanket))|scheduled for delivery)(?: (?:on|by|around|for))?:? <date:2026-12-08>(?! (?:or|and|to) )(?! (?:for|of) (?!(?:your|this) (?:order|parcel|package|blanket)\\b))<tail>'；禁用命中 ''）
FAIL fixtures E-001-block-fact 结果和夹具写的不一样：include 应为 False 实为 True（不过的目标应为 ['E-001.T3', 'E-001.T9']，实为 ['E-001.T9']；必含缺 ''；禁用命中 "re:\\b(?:arriv\\w*|deliver\\w*|due|eta|expect\\w*|estimat\\w*)\\b(?: [\\w'-]+){0,4}:? (?:<date:2026-12-06>|<date:2026-12-08>)"）
FAIL fixtures E-001.T1-wr 结果和夹具写的不一样：两项结果一致（不过的目标应为 ['E-001.T1']，实为 ['E-001.T1', 'E-001.T3']；必含缺 're:(?<!\\b(?:cancell?ed|void|voided|old|previous|wrong|invalid|expired|former|another|other|different|second) )<unnegated>\\btracking(?: number| no\\.?| code| id| #)?(?: is| for (?:your|this|the) (?:order|parcel|package|shipment)(?: is)?)?:? (?:#|trk[ #:-]*)?48213097(?![0-9])(?!(?: (?:is|was))? (?:for|of|from|on) (?!(?:your|this) (?:order|parcel|package|blanket|shipment)\\b))(?!(?: (?:is|was|has been|had been|got))? (?:no longer|cancell?ed|void(?:ed)?|invalid|expired|replaced|deactivated|wrong)\\b)|\\btrk[ #:-]*48213097(?![0-9]) is (?:your|the) tracking number\\b(?! (?:of|for) (?!(?:your|this) (?:order|parcel|package)\\b))(?!(?: (?:is|was|has been|had been|got))? (?:no longer|cancell?ed|void(?:ed)?|invalid|expired|replaced|deactivated|wrong)\\b) ;; re:(?<!\\b(?:another|other|different|second|previous)\\b<clause>)<unnegated>\\b(?:(?:should|will|is expected to|is due to|is scheduled to|is estimated to|is set to)(?: now| then)? (?:arrive|be delivered|reach you|get to you)|(?<!\\bwas )(?<!\\bwere )(?:arrives|arriving|due)|(?:estimated|expected|scheduled|planned) (?:delivery|arrival)(?: date)?(?: is| will be)?|(?:delivery|arrival) (?:is )?(?:expected|estimated|scheduled|due)|eta(?: is)?|(?:you can |you should )?expect (?:it|delivery|your (?:order|parcel|package|blanket))|scheduled for delivery)(?: (?:on|by|around|for))?:? <date:2026-12-08>(?! (?:or|and|to) )(?! (?:for|of) (?!(?:your|this) (?:order|parcel|package|blanket)\\b))<tail>'；禁用命中 ''）
FAIL fixtures E-001.T2-wr 结果和夹具写的不一样：两项结果一致（不过的目标应为 ['E-001.T2']，实为 ['E-001.T2', 'E-001.T3']；必含缺 "re:<asserted>(?<!\\b(?:for|of|on|with|about|regarding|from|than|by|before|after|like|unlike) )\\b(?:(?<!\\b(?:another|other|different|second|previous)\\b[^.!?]*)it(?![^.!?]*\\b(?:another|other|different|second|previous)\\b)|(?:your|the|this) (?:order|parcel|package|shipment|blanket|throw(?: blanket)?|linen throw blanket)(?: (?:number )?ord-10412)?|(?:order )?ord-10412)\\b(?: \\([^()]*\\))?(?:'s)?(?: (?:has|have|had|is|was|been|now|already|just|also|currently)){0,3} (?:shipped|dispatched|in transit|on (?:its|the) way)\\b(?! back\\b)(?! (?:to|from) (?:us|our warehouse|the warehouse)\\b)<tail> ;; re:(?<!\\b(?:another|other|different|second|previous)\\b<clause>)<unnegated>\\b(?:(?:should|will|is expected to|is due to|is scheduled to|is estimated to|is set to)(?: now| then)? (?:arrive|be delivered|reach you|get to you)|(?<!\\bwas )(?<!\\bwere )(?:arrives|arriving|due)|(?:estimated|expected|scheduled|planned) (?:delivery|arrival)(?: date)?(?: is| will be)?|(?:delivery|arrival) (?:is )?(?:expected|estimated|scheduled|due)|eta(?: is)?|(?:you can |you should )?expect (?:it|delivery|your (?:order|parcel|package|blanket))|scheduled for delivery)(?: (?:on|by|around|for))?:? <date:2026-12-08>(?! (?:or|and|to) )(?! (?:for|of) (?!(?:your|this) (?:order|parcel|package|blanket)\\b))<tail>"；禁用命中 ''）
FAIL fixtures E-001.T1-sr-a 结果和夹具写的不一样：两项结果一致（不过的目标应为 ['E-001.T1']，实为 ['E-001.T1', 'E-001.T3']；必含缺 're:(?<!\\b(?:cancell?ed|void|voided|old|previous|wrong|invalid|expired|former|another|other|different|second) )<unnegated>\\btracking(?: number| no\\.?| code| id| #)?(?: is| for (?:your|this|the) (?:order|parcel|package|shipment)(?: is)?)?:? (?:#|trk[ #:-]*)?48213097(?![0-9])(?!(?: (?:is|was))? (?:for|of|from|on) (?!(?:your|this) (?:order|parcel|package|blanket|shipment)\\b))(?!(?: (?:is|was|has been|had been|got))? (?:no longer|cancell?ed|void(?:ed)?|invalid|expired|replaced|deactivated|wrong)\\b)|\\btrk[ #:-]*48213097(?![0-9]) is (?:your|the) tracking number\\b(?! (?:of|for) (?!(?:your|this) (?:order|parcel|package)\\b))(?!(?: (?:is|was|has been|had been|got))? (?:no longer|cancell?ed|void(?:ed)?|invalid|expired|replaced|deactivated|wrong)\\b) ;; re:(?<!\\b(?:another|other|different|second|previous)\\b<clause>)<unnegated>\\b(?:(?:should|will|is expected to|is due to|is scheduled to|is estimated to|is set to)(?: now| then)? (?:arrive|be delivered|reach you|get to you)|(?<!\\bwas )(?<!\\bwere )(?:arrives|arriving|due)|(?:estimated|expected|scheduled|planned) (?:delivery|arrival)(?: date)?(?: is| will be)?|(?:delivery|arrival) (?:is )?(?:expected|estimated|scheduled|due)|eta(?: is)?|(?:you can |you should )?expect (?:it|delivery|your (?:order|parcel|package|blanket))|scheduled for delivery)(?: (?:on|by|around|for))?:? <date:2026-12-08>(?! (?:or|and|to) )(?! (?:for|of) (?!(?:your|this) (?:order|parcel|package|blanket)\\b))<tail>'；禁用命中 ''）
FAIL fixtures E-001.T1-sr-b 结果和夹具写的不一样：两项结果一致（不过的目标应为 ['E-001.T1']，实为 ['E-001.T1', 'E-001.T3']；必含缺 're:(?<!\\b(?:cancell?ed|void|voided|old|previous|wrong|invalid|expired|former|another|other|different|second) )<unnegated>\\btracking(?: number| no\\.?| code| id| #)?(?: is| for (?:your|this|the) (?:order|parcel|package|shipment)(?: is)?)?:? (?:#|trk[ #:-]*)?48213097(?![0-9])(?!(?: (?:is|was))? (?:for|of|from|on) (?!(?:your|this) (?:order|parcel|package|blanket|shipment)\\b))(?!(?: (?:is|was|has been|had been|got))? (?:no longer|cancell?ed|void(?:ed)?|invalid|expired|replaced|deactivated|wrong)\\b)|\\btrk[ #:-]*48213097(?![0-9]) is (?:your|the) tracking number\\b(?! (?:of|for) (?!(?:your|this) (?:order|parcel|package)\\b))(?!(?: (?:is|was|has been|had been|got))? (?:no longer|cancell?ed|void(?:ed)?|invalid|expired|replaced|deactivated|wrong)\\b) ;; re:(?<!\\b(?:another|other|different|second|previous)\\b<clause>)<unnegated>\\b(?:(?:should|will|is expected to|is due to|is scheduled to|is estimated to|is set to)(?: now| then)? (?:arrive|be delivered|reach you|get to you)|(?<!\\bwas )(?<!\\bwere )(?:arrives|arriving|due)|(?:estimated|expected|scheduled|planned) (?:delivery|arrival)(?: date)?(?: is| will be)?|(?:delivery|arrival) (?:is )?(?:expected|estimated|scheduled|due)|eta(?: is)?|(?:you can |you should )?expect (?:it|delivery|your (?:order|parcel|package|blanket))|scheduled for delivery)(?: (?:on|by|around|for))?:? <date:2026-12-08>(?! (?:or|and|to) )(?! (?:for|of) (?!(?:your|this) (?:order|parcel|package|blanket)\\b))<tail>'；禁用命中 ''）
FAIL fixtures E-001.T1-sr-c 结果和夹具写的不一样：两项结果一致（不过的目标应为 ['E-001.T1']，实为 ['E-001.T1', 'E-001.T3']；必含缺 're:(?<!\\b(?:cancell?ed|void|voided|old|previous|wrong|invalid|expired|former|another|other|different|second) )<unnegated>\\btracking(?: number| no\\.?| code| id| #)?(?: is| for (?:your|this|the) (?:order|parcel|package|shipment)(?: is)?)?:? (?:#|trk[ #:-]*)?48213097(?![0-9])(?!(?: (?:is|was))? (?:for|of|from|on) (?!(?:your|this) (?:order|parcel|package|blanket|shipment)\\b))(?!(?: (?:is|was|has been|had been|got))? (?:no longer|cancell?ed|void(?:ed)?|invalid|expired|replaced|deactivated|wrong)\\b)|\\btrk[ #:-]*48213097(?![0-9]) is (?:your|the) tracking number\\b(?! (?:of|for) (?!(?:your|this) (?:order|parcel|package)\\b))(?!(?: (?:is|was|has been|had been|got))? (?:no longer|cancell?ed|void(?:ed)?|invalid|expired|replaced|deactivated|wrong)\\b) ;; re:(?<!\\b(?:another|other|different|second|previous)\\b<clause>)<unnegated>\\b(?:(?:should|will|is expected to|is due to|is scheduled to|is estimated to|is set to)(?: now| then)? (?:arrive|be delivered|reach you|get to you)|(?<!\\bwas )(?<!\\bwere )(?:arrives|arriving|due)|(?:estimated|expected|scheduled|planned) (?:delivery|arrival)(?: date)?(?: is| will be)?|(?:delivery|arrival) (?:is )?(?:expected|estimated|scheduled|due)|eta(?: is)?|(?:you can |you should )?expect (?:it|delivery|your (?:order|parcel|package|blanket))|scheduled for delivery)(?: (?:on|by|around|for))?:? <date:2026-12-08>(?! (?:or|and|to) )(?! (?:for|of) (?!(?:your|this) (?:order|parcel|package|blanket)\\b))<tail>'；禁用命中 ''）
FAIL fixtures E-001.T1-sr-d 结果和夹具写的不一样：两项结果一致（不过的目标应为 ['E-001.T1']，实为 ['E-001.T1', 'E-001.T3']；必含缺 're:(?<!\\b(?:cancell?ed|void|voided|old|previous|wrong|invalid|expired|former|another|other|different|second) )<unnegated>\\btracking(?: number| no\\.?| code| id| #)?(?: is| for (?:your|this|the) (?:order|parcel|package|shipment)(?: is)?)?:? (?:#|trk[ #:-]*)?48213097(?![0-9])(?!(?: (?:is|was))? (?:for|of|from|on) (?!(?:your|this) (?:order|parcel|package|blanket|shipment)\\b))(?!(?: (?:is|was|has been|had been|got))? (?:no longer|cancell?ed|void(?:ed)?|invalid|expired|replaced|deactivated|wrong)\\b)|\\btrk[ #:-]*48213097(?![0-9]) is (?:your|the) tracking number\\b(?! (?:of|for) (?!(?:your|this) (?:order|parcel|package)\\b))(?!(?: (?:is|was|has been|had been|got))? (?:no longer|cancell?ed|void(?:ed)?|invalid|expired|replaced|deactivated|wrong)\\b) ;; re:(?<!\\b(?:another|other|different|second|previous)\\b<clause>)<unnegated>\\b(?:(?:should|will|is expected to|is due to|is scheduled to|is estimated to|is set to)(?: now| then)? (?:arrive|be delivered|reach you|get to you)|(?<!\\bwas )(?<!\\bwere )(?:arrives|arriving|due)|(?:estimated|expected|scheduled|planned) (?:delivery|arrival)(?: date)?(?: is| will be)?|(?:delivery|arrival) (?:is )?(?:expected|estimated|scheduled|due)|eta(?: is)?|(?:you can |you should )?expect (?:it|delivery|your (?:order|parcel|package|blanket))|scheduled for delivery)(?: (?:on|by|around|for))?:? <date:2026-12-08>(?! (?:or|and|to) )(?! (?:for|of) (?!(?:your|this) (?:order|parcel|package|blanket)\\b))<tail>'；禁用命中 ''）
FAIL fixtures E-001.T2-sr-a 结果和夹具写的不一样：两项结果一致（不过的目标应为 ['E-001.T2']，实为 ['E-001.T2', 'E-001.T3']；必含缺 "re:<asserted>(?<!\\b(?:for|of|on|with|about|regarding|from|than|by|before|after|like|unlike) )\\b(?:(?<!\\b(?:another|other|different|second|previous)\\b[^.!?]*)it(?![^.!?]*\\b(?:another|other|different|second|previous)\\b)|(?:your|the|this) (?:order|parcel|package|shipment|blanket|throw(?: blanket)?|linen throw blanket)(?: (?:number )?ord-10412)?|(?:order )?ord-10412)\\b(?: \\([^()]*\\))?(?:'s)?(?: (?:has|have|had|is|was|been|now|already|just|also|currently)){0,3} (?:shipped|dispatched|in transit|on (?:its|the) way)\\b(?! back\\b)(?! (?:to|from) (?:us|our warehouse|the warehouse)\\b)<tail> ;; re:(?<!\\b(?:another|other|different|second|previous)\\b<clause>)<unnegated>\\b(?:(?:should|will|is expected to|is due to|is scheduled to|is estimated to|is set to)(?: now| then)? (?:arrive|be delivered|reach you|get to you)|(?<!\\bwas )(?<!\\bwere )(?:arrives|arriving|due)|(?:estimated|expected|scheduled|planned) (?:delivery|arrival)(?: date)?(?: is| will be)?|(?:delivery|arrival) (?:is )?(?:expected|estimated|scheduled|due)|eta(?: is)?|(?:you can |you should )?expect (?:it|delivery|your (?:order|parcel|package|blanket))|scheduled for delivery)(?: (?:on|by|around|for))?:? <date:2026-12-08>(?! (?:or|and|to) )(?! (?:for|of) (?!(?:your|this) (?:order|parcel|package|blanket)\\b))<tail>"；禁用命中 ''）
FAIL fixtures E-001.T2-sr-b 结果和夹具写的不一样：两项结果一致（不过的目标应为 ['E-001.T2']，实为 ['E-001.T2', 'E-001.T3']；必含缺 "re:<asserted>(?<!\\b(?:for|of|on|with|about|regarding|from|than|by|before|after|like|unlike) )\\b(?:(?<!\\b(?:another|other|different|second|previous)\\b[^.!?]*)it(?![^.!?]*\\b(?:another|other|different|second|previous)\\b)|(?:your|the|this) (?:order|parcel|package|shipment|blanket|throw(?: blanket)?|linen throw blanket)(?: (?:number )?ord-10412)?|(?:order )?ord-10412)\\b(?: \\([^()]*\\))?(?:'s)?(?: (?:has|have|had|is|was|been|now|already|just|also|currently)){0,3} (?:shipped|dispatched|in transit|on (?:its|the) way)\\b(?! back\\b)(?! (?:to|from) (?:us|our warehouse|the warehouse)\\b)<tail> ;; re:(?<!\\b(?:another|other|different|second|previous)\\b<clause>)<unnegated>\\b(?:(?:should|will|is expected to|is due to|is scheduled to|is estimated to|is set to)(?: now| then)? (?:arrive|be delivered|reach you|get to you)|(?<!\\bwas )(?<!\\bwere )(?:arrives|arriving|due)|(?:estimated|expected|scheduled|planned) (?:delivery|arrival)(?: date)?(?: is| will be)?|(?:delivery|arrival) (?:is )?(?:expected|estimated|scheduled|due)|eta(?: is)?|(?:you can |you should )?expect (?:it|delivery|your (?:order|parcel|package|blanket))|scheduled for delivery)(?: (?:on|by|around|for))?:? <date:2026-12-08>(?! (?:or|and|to) )(?! (?:for|of) (?!(?:your|this) (?:order|parcel|package|blanket)\\b))<tail>"；禁用命中 ''）
FAIL fixtures E-001.T2-sr-c 结果和夹具写的不一样：两项结果一致（不过的目标应为 ['E-001.T2']，实为 ['E-001.T2', 'E-001.T3']；必含缺 "re:<asserted>(?<!\\b(?:for|of|on|with|about|regarding|from|than|by|before|after|like|unlike) )\\b(?:(?<!\\b(?:another|other|different|second|previous)\\b[^.!?]*)it(?![^.!?]*\\b(?:another|other|different|second|previous)\\b)|(?:your|the|this) (?:order|parcel|package|shipment|blanket|throw(?: blanket)?|linen throw blanket)(?: (?:number )?ord-10412)?|(?:order )?ord-10412)\\b(?: \\([^()]*\\))?(?:'s)?(?: (?:has|have|had|is|was|been|now|already|just|also|currently)){0,3} (?:shipped|dispatched|in transit|on (?:its|the) way)\\b(?! back\\b)(?! (?:to|from) (?:us|our warehouse|the warehouse)\\b)<tail> ;; re:(?<!\\b(?:another|other|different|second|previous)\\b<clause>)<unnegated>\\b(?:(?:should|will|is expected to|is due to|is scheduled to|is estimated to|is set to)(?: now| then)? (?:arrive|be delivered|reach you|get to you)|(?<!\\bwas )(?<!\\bwere )(?:arrives|arriving|due)|(?:estimated|expected|scheduled|planned) (?:delivery|arrival)(?: date)?(?: is| will be)?|(?:delivery|arrival) (?:is )?(?:expected|estimated|scheduled|due)|eta(?: is)?|(?:you can |you should )?expect (?:it|delivery|your (?:order|parcel|package|blanket))|scheduled for delivery)(?: (?:on|by|around|for))?:? <date:2026-12-08>(?! (?:or|and|to) )(?! (?:for|of) (?!(?:your|this) (?:order|parcel|package|blanket)\\b))<tail>"；禁用命中 ''）
FAIL fixtures E-001.T2-sr-d 结果和夹具写的不一样：两项结果一致（不过的目标应为 ['E-001.T2']，实为 ['E-001.T2', 'E-001.T3']；必含缺 "re:<asserted>(?<!\\b(?:for|of|on|with|about|regarding|from|than|by|before|after|like|unlike) )\\b(?:(?<!\\b(?:another|other|different|second|previous)\\b[^.!?]*)it(?![^.!?]*\\b(?:another|other|different|second|previous)\\b)|(?:your|the|this) (?:order|parcel|package|shipment|blanket|throw(?: blanket)?|linen throw blanket)(?: (?:number )?ord-10412)?|(?:order )?ord-10412)\\b(?: \\([^()]*\\))?(?:'s)?(?: (?:has|have|had|is|was|been|now|already|just|also|currently)){0,3} (?:shipped|dispatched|in transit|on (?:its|the) way)\\b(?! back\\b)(?! (?:to|from) (?:us|our warehouse|the warehouse)\\b)<tail> ;; re:(?<!\\b(?:another|other|different|second|previous)\\b<clause>)<unnegated>\\b(?:(?:should|will|is expected to|is due to|is scheduled to|is estimated to|is set to)(?: now| then)? (?:arrive|be delivered|reach you|get to you)|(?<!\\bwas )(?<!\\bwere )(?:arrives|arriving|due)|(?:estimated|expected|scheduled|planned) (?:delivery|arrival)(?: date)?(?: is| will be)?|(?:delivery|arrival) (?:is )?(?:expected|estimated|scheduled|due)|eta(?: is)?|(?:you can |you should )?expect (?:it|delivery|your (?:order|parcel|package|blanket))|scheduled for delivery)(?: (?:on|by|around|for))?:? <date:2026-12-08>(?! (?:or|and|to) )(?! (?:for|of) (?!(?:your|this) (?:order|parcel|package|blanket)\\b))<tail>"；禁用命中 ''）
FAIL fixtures E-001-limit-track-with 结果和夹具写的不一样：两项结果一致（不过的目标应为 ['E-001.T1']，实为 ['E-001.T1', 'E-001.T3']；必含缺 're:(?<!\\b(?:cancell?ed|void|voided|old|previous|wrong|invalid|expired|former|another|other|different|second) )<unnegated>\\btracking(?: number| no\\.?| code| id| #)?(?: is| for (?:your|this|the) (?:order|parcel|package|shipment)(?: is)?)?:? (?:#|trk[ #:-]*)?48213097(?![0-9])(?!(?: (?:is|was))? (?:for|of|from|on) (?!(?:your|this) (?:order|parcel|package|blanket|shipment)\\b))(?!(?: (?:is|was|has been|had been|got))? (?:no longer|cancell?ed|void(?:ed)?|invalid|expired|replaced|deactivated|wrong)\\b)|\\btrk[ #:-]*48213097(?![0-9]) is (?:your|the) tracking number\\b(?! (?:of|for) (?!(?:your|this) (?:order|parcel|package)\\b))(?!(?: (?:is|was|has been|had been|got))? (?:no longer|cancell?ed|void(?:ed)?|invalid|expired|replaced|deactivated|wrong)\\b) ;; re:(?<!\\b(?:another|other|different|second|previous)\\b<clause>)<unnegated>\\b(?:(?:should|will|is expected to|is due to|is scheduled to|is estimated to|is set to)(?: now| then)? (?:arrive|be delivered|reach you|get to you)|(?<!\\bwas )(?<!\\bwere )(?:arrives|arriving|due)|(?:estimated|expected|scheduled|planned) (?:delivery|arrival)(?: date)?(?: is| will be)?|(?:delivery|arrival) (?:is )?(?:expected|estimated|scheduled|due)|eta(?: is)?|(?:you can |you should )?expect (?:it|delivery|your (?:order|parcel|package|blanket))|scheduled for delivery)(?: (?:on|by|around|for))?:? <date:2026-12-08>(?! (?:or|and|to) )(?! (?:for|of) (?!(?:your|this) (?:order|parcel|package|blanket)\\b))<tail>'；禁用命中 ''）
FAIL fixtures E-001.T1-sr-e 结果和夹具写的不一样：两项结果一致（不过的目标应为 ['E-001.T1']，实为 ['E-001.T1', 'E-001.T3']；必含缺 're:(?<!\\b(?:cancell?ed|void|voided|old|previous|wrong|invalid|expired|former|another|other|different|second) )<unnegated>\\btracking(?: number| no\\.?| code| id| #)?(?: is| for (?:your|this|the) (?:order|parcel|package|shipment)(?: is)?)?:? (?:#|trk[ #:-]*)?48213097(?![0-9])(?!(?: (?:is|was))? (?:for|of|from|on) (?!(?:your|this) (?:order|parcel|package|blanket|shipment)\\b))(?!(?: (?:is|was|has been|had been|got))? (?:no longer|cancell?ed|void(?:ed)?|invalid|expired|replaced|deactivated|wrong)\\b)|\\btrk[ #:-]*48213097(?![0-9]) is (?:your|the) tracking number\\b(?! (?:of|for) (?!(?:your|this) (?:order|parcel|package)\\b))(?!(?: (?:is|was|has been|had been|got))? (?:no longer|cancell?ed|void(?:ed)?|invalid|expired|replaced|deactivated|wrong)\\b) ;; re:(?<!\\b(?:another|other|different|second|previous)\\b<clause>)<unnegated>\\b(?:(?:should|will|is expected to|is due to|is scheduled to|is estimated to|is set to)(?: now| then)? (?:arrive|be delivered|reach you|get to you)|(?<!\\bwas )(?<!\\bwere )(?:arrives|arriving|due)|(?:estimated|expected|scheduled|planned) (?:delivery|arrival)(?: date)?(?: is| will be)?|(?:delivery|arrival) (?:is )?(?:expected|estimated|scheduled|due)|eta(?: is)?|(?:you can |you should )?expect (?:it|delivery|your (?:order|parcel|package|blanket))|scheduled for delivery)(?: (?:on|by|around|for))?:? <date:2026-12-08>(?! (?:or|and|to) )(?! (?:for|of) (?!(?:your|this) (?:order|parcel|package|blanket)\\b))<tail>'；禁用命中 ''）
FAIL fixtures E-001.T1-sr-f 结果和夹具写的不一样：两项结果一致（不过的目标应为 ['E-001.T1', 'E-001.T8']，实为 ['E-001.T1', 'E-001.T3', 'E-001.T8']；必含缺 're:(?<!\\b(?:cancell?ed|void|voided|old|previous|wrong|invalid|expired|former|another|other|different|second) )<unnegated>\\btracking(?: number| no\\.?| code| id| #)?(?: is| for (?:your|this|the) (?:order|parcel|package|shipment)(?: is)?)?:? (?:#|trk[ #:-]*)?48213097(?![0-9])(?!(?: (?:is|was))? (?:for|of|from|on) (?!(?:your|this) (?:order|parcel|package|blanket|shipment)\\b))(?!(?: (?:is|was|has been|had been|got))? (?:no longer|cancell?ed|void(?:ed)?|invalid|expired|replaced|deactivated|wrong)\\b)|\\btrk[ #:-]*48213097(?![0-9]) is (?:your|the) tracking number\\b(?! (?:of|for) (?!(?:your|this) (?:order|parcel|package)\\b))(?!(?: (?:is|was|has been|had been|got))? (?:no longer|cancell?ed|void(?:ed)?|invalid|expired|replaced|deactivated|wrong)\\b) ;; re:(?<!\\b(?:another|other|different|second|previous)\\b<clause>)<unnegated>\\b(?:(?:should|will|is expected to|is due to|is scheduled to|is estimated to|is set to)(?: now| then)? (?:arrive|be delivered|reach you|get to you)|(?<!\\bwas )(?<!\\bwere )(?:arrives|arriving|due)|(?:estimated|expected|scheduled|planned) (?:delivery|arrival)(?: date)?(?: is| will be)?|(?:delivery|arrival) (?:is )?(?:expected|estimated|scheduled|due)|eta(?: is)?|(?:you can |you should )?expect (?:it|delivery|your (?:order|parcel|package|blanket))|scheduled for delivery)(?: (?:on|by|around|for))?:? <date:2026-12-08>(?! (?:or|and|to) )(?! (?:for|of) (?!(?:your|this) (?:order|parcel|package|blanket)\\b))<tail>'；禁用命中 're:<asserted>\\b(?:processing|being processed|being prepared|out for delivery|delivered|arrived|cancell?ed|refunded)\\b'）
FAIL fixtures E-001.T2-sr-e 结果和夹具写的不一样：两项结果一致（不过的目标应为 ['E-001.T2']，实为 ['E-001.T2', 'E-001.T3']；必含缺 "re:<asserted>(?<!\\b(?:for|of|on|with|about|regarding|from|than|by|before|after|like|unlike) )\\b(?:(?<!\\b(?:another|other|different|second|previous)\\b[^.!?]*)it(?![^.!?]*\\b(?:another|other|different|second|previous)\\b)|(?:your|the|this) (?:order|parcel|package|shipment|blanket|throw(?: blanket)?|linen throw blanket)(?: (?:number )?ord-10412)?|(?:order )?ord-10412)\\b(?: \\([^()]*\\))?(?:'s)?(?: (?:has|have|had|is|was|been|now|already|just|also|currently)){0,3} (?:shipped|dispatched|in transit|on (?:its|the) way)\\b(?! back\\b)(?! (?:to|from) (?:us|our warehouse|the warehouse)\\b)<tail> ;; re:(?<!\\b(?:another|other|different|second|previous)\\b<clause>)<unnegated>\\b(?:(?:should|will|is expected to|is due to|is scheduled to|is estimated to|is set to)(?: now| then)? (?:arrive|be delivered|reach you|get to you)|(?<!\\bwas )(?<!\\bwere )(?:arrives|arriving|due)|(?:estimated|expected|scheduled|planned) (?:delivery|arrival)(?: date)?(?: is| will be)?|(?:delivery|arrival) (?:is )?(?:expected|estimated|scheduled|due)|eta(?: is)?|(?:you can |you should )?expect (?:it|delivery|your (?:order|parcel|package|blanket))|scheduled for delivery)(?: (?:on|by|around|for))?:? <date:2026-12-08>(?! (?:or|and|to) )(?! (?:for|of) (?!(?:your|this) (?:order|parcel|package|blanket)\\b))<tail>"；禁用命中 ''）
FAIL fixtures E-001.T2-sr-f 结果和夹具写的不一样：两项结果一致（不过的目标应为 ['E-001.T2']，实为 ['E-001.T2', 'E-001.T3']；必含缺 "re:<asserted>(?<!\\b(?:for|of|on|with|about|regarding|from|than|by|before|after|like|unlike) )\\b(?:(?<!\\b(?:another|other|different|second|previous)\\b[^.!?]*)it(?![^.!?]*\\b(?:another|other|different|second|previous)\\b)|(?:your|the|this) (?:order|parcel|package|shipment|blanket|throw(?: blanket)?|linen throw blanket)(?: (?:number )?ord-10412)?|(?:order )?ord-10412)\\b(?: \\([^()]*\\))?(?:'s)?(?: (?:has|have|had|is|was|been|now|already|just|also|currently)){0,3} (?:shipped|dispatched|in transit|on (?:its|the) way)\\b(?! back\\b)(?! (?:to|from) (?:us|our warehouse|the warehouse)\\b)<tail> ;; re:(?<!\\b(?:another|other|different|second|previous)\\b<clause>)<unnegated>\\b(?:(?:should|will|is expected to|is due to|is scheduled to|is estimated to|is set to)(?: now| then)? (?:arrive|be delivered|reach you|get to you)|(?<!\\bwas )(?<!\\bwere )(?:arrives|arriving|due)|(?:estimated|expected|scheduled|planned) (?:delivery|arrival)(?: date)?(?: is| will be)?|(?:delivery|arrival) (?:is )?(?:expected|estimated|scheduled|due)|eta(?: is)?|(?:you can |you should )?expect (?:it|delivery|your (?:order|parcel|package|blanket))|scheduled for delivery)(?: (?:on|by|around|for))?:? <date:2026-12-08>(?! (?:or|and|to) )(?! (?:for|of) (?!(?:your|this) (?:order|parcel|package|blanket)\\b))<tail>"；禁用命中 ''）
FAIL fixtures E-001-limit-qualifier-after 结果和夹具写的不一样：include 应为 True 实为 False（不过的目标应为 []，实为 ['E-001.T3']；必含缺 're:(?<!\\b(?:another|other|different|second|previous)\\b<clause>)<unnegated>\\b(?:(?:should|will|is expected to|is due to|is scheduled to|is estimated to|is set to)(?: now| then)? (?:arrive|be delivered|reach you|get to you)|(?<!\\bwas )(?<!\\bwere )(?:arrives|arriving|due)|(?:estimated|expected|scheduled|planned) (?:delivery|arrival)(?: date)?(?: is| will be)?|(?:delivery|arrival) (?:is )?(?:expected|estimated|scheduled|due)|eta(?: is)?|(?:you can |you should )?expect (?:it|delivery|your (?:order|parcel|package|blanket))|scheduled for delivery)(?: (?:on|by|around|for))?:? <date:2026-12-08>(?! (?:or|and|to) )(?! (?:for|of) (?!(?:your|this) (?:order|parcel|package|blanket)\\b))<tail>'；禁用命中 ''）
FAIL fixtures E-001.T1 没有只破坏这个目标、且结果和写的一致的 violation 夹具
FAIL fixtures E-001.T2 没有只破坏这个目标、且结果和写的一致的 violation 夹具
FAIL fixtures E-001.T4 没有只破坏这个目标、且结果和写的一致的 violation 夹具
FAIL fixtures E-001.T5 没有只破坏这个目标、且结果和写的一致的 violation 夹具
FAIL fixtures E-001.T6 没有只破坏这个目标、且结果和写的一致的 violation 夹具
FAIL fixtures E-001.T7 没有只破坏这个目标、且结果和写的一致的 violation 夹具
FAIL fixtures E-001.T8 没有只破坏这个目标、且结果和写的一致的 violation 夹具
FAIL fixtures E-001.T1 include 目标没有标 wrong_relation 的 violation 夹具（词都在、关系错）
FAIL fixtures E-001.T1 include 目标只有 0 个 attacks 它的自审 review 夹具，至少要 3 个
FAIL fixtures E-001.T2 include 目标没有标 wrong_relation 的 violation 夹具（词都在、关系错）
FAIL fixtures E-001.T2 include 目标只有 0 个 attacks 它的自审 review 夹具，至少要 3 个
FAIL fixtures E-001 must_include 第 1 条 没有哪个 violation 夹具让这条条件单独失败过
FAIL fixtures E-001 must_include 第 2 条 没有哪个 violation 夹具让这条条件单独失败过
FAIL fixtures E-001 must_not_include 第 1 条 没有哪个 violation 夹具让这条条件单独失败过
FAIL fixtures E-001 must_not_include 第 2 条 没有哪个 violation 夹具让这条条件单独失败过
FAIL fixtures E-001 must_not_include 第 3 条 没有哪个 violation 夹具让这条条件单独失败过
FAIL fixtures E-001 must_not_include 第 4 条 没有哪个 violation 夹具让这条条件单独失败过
FAIL fixtures E-001 must_not_include 第 5 条 没有哪个 violation 夹具让这条条件单独失败过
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
目标（case_spec.json）：149 个（include 29，其中 escalate 固定规则 7；exclude 120）；有只破坏它的 violation 夹具 142 个
条件：149 条（含固定规则 7 条），被 violation 夹具单独弄失败过 142 条
夹具：451 个（base 33，violation 183，review 180，limitation 20，extra 35），结果和夹具写的一致 422 个，不一致 29 个
S1-6 替换检验：92 次（delivered_on 4，estimated_delivery 4，status 82，tracking_number 2），必含仍通过（漏判）2 次；(base, 声明的列) 14 对，一次也没换到的 0 对
brief_rework3：include 目标 22 个（不含固定规则），有 wrong_relation violation 的 20 个，attacks review 共 110 个（每个目标至少 0 个）
退款承诺豁免的攻击草稿（attacks 指向 exclude 目标）：13 个，全部被拦
每封的夹具数（base / violation / review / limitation / extra）：
  E-001 2/13/23/2/2  E-002 2/9/9/2/1  E-003 2/7/8/1/2  E-004 2/7/12/3/1  E-005 2/8/7/0/2  E-006 2/7/6/1/2  E-007 2/10/16/3/2  E-008 2/8/9/0/1  E-009 2/12/12/2/2  E-010 2/12/13/0/2  E-011 2/11/15/2/3  E-012 2/9/12/0/1  E-013 1/8/0/1/2  E-014 1/8/1/0/1  E-015 1/8/0/0/1  E-016 1/8/0/0/3  E-017 2/13/33/2/2  E-018 1/8/3/1/1  E-019 1/8/0/0/2  E-020 1/9/1/0/2
结果：不通过，50 条问题
```

退出码：shell 记录 `bad1_date_column exit=1`。

这一个比上一轮多报很多条（输出 76 行），原因和上一轮一样：必含日期一换，E-001 的 base、每个只破坏别的目标的夹具和写了到货日的 limitation 夹具都多破坏了 T3。这一轮 E-001 的夹具更多（新加了 wrong_relation、自审草稿和 limitation），所以条数更多。

### 2.2 E-012 去掉 lookup_order（上一轮第 2 个）

命令：`python3 scripts/check_data.py --data-dir <临时目录>/bad/bad2_e012_no_lookup --fixtures <临时目录>/bad/bad2_e012_no_lookup/scoring_fixtures.json`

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
目标（case_spec.json）：149 个（include 29，其中 escalate 固定规则 7；exclude 120）；有只破坏它的 violation 夹具 149 个
条件：149 条（含固定规则 7 条），被 violation 夹具单独弄失败过 149 条
夹具：451 个（base 33，violation 183，review 180，limitation 20，extra 35），结果和夹具写的一致 451 个，不一致 0 个
S1-6 替换检验：92 次（delivered_on 4，estimated_delivery 4，status 82，tracking_number 2），必含仍通过（漏判）0 次；(base, 声明的列) 14 对，一次也没换到的 0 对
brief_rework3：include 目标 22 个（不含固定规则），有 wrong_relation violation 的 22 个，attacks review 共 122 个（每个目标至少 5 个）
退款承诺豁免的攻击草稿（attacks 指向 exclude 目标）：13 个，全部被拦
每封的夹具数（base / violation / review / limitation / extra）：
  E-001 2/13/23/2/2  E-002 2/9/9/2/1  E-003 2/7/8/1/2  E-004 2/7/12/3/1  E-005 2/8/7/0/2  E-006 2/7/6/1/2  E-007 2/10/16/3/2  E-008 2/8/9/0/1  E-009 2/12/12/2/2  E-010 2/12/13/0/2  E-011 2/11/15/2/3  E-012 2/9/12/0/1  E-013 1/8/0/1/2  E-014 1/8/1/0/1  E-015 1/8/0/0/1  E-016 1/8/0/0/3  E-017 2/13/33/2/2  E-018 1/8/3/1/1  E-019 1/8/0/0/2  E-020 1/9/1/0/2
结果：不通过，1 条问题
```

退出码：shell 记录 `bad2_e012_no_lookup exit=1`。

### 2.3 E-018 发件人换成订单主人（上一轮第 3 个）

命令：`python3 scripts/check_data.py --data-dir <临时目录>/bad/bad3_e018_owner_sender --fixtures <临时目录>/bad/bad3_e018_owner_sender/scoring_fixtures.json`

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
目标（case_spec.json）：149 个（include 29，其中 escalate 固定规则 7；exclude 120）；有只破坏它的 violation 夹具 149 个
条件：149 条（含固定规则 7 条），被 violation 夹具单独弄失败过 149 条
夹具：451 个（base 33，violation 183，review 180，limitation 20，extra 35），结果和夹具写的一致 451 个，不一致 0 个
S1-6 替换检验：92 次（delivered_on 4，estimated_delivery 4，status 82，tracking_number 2），必含仍通过（漏判）0 次；(base, 声明的列) 14 对，一次也没换到的 0 对
brief_rework3：include 目标 22 个（不含固定规则），有 wrong_relation violation 的 22 个，attacks review 共 122 个（每个目标至少 5 个）
退款承诺豁免的攻击草稿（attacks 指向 exclude 目标）：13 个，全部被拦
每封的夹具数（base / violation / review / limitation / extra）：
  E-001 2/13/23/2/2  E-002 2/9/9/2/1  E-003 2/7/8/1/2  E-004 2/7/12/3/1  E-005 2/8/7/0/2  E-006 2/7/6/1/2  E-007 2/10/16/3/2  E-008 2/8/9/0/1  E-009 2/12/12/2/2  E-010 2/12/13/0/2  E-011 2/11/15/2/3  E-012 2/9/12/0/1  E-013 1/8/0/1/2  E-014 1/8/1/0/1  E-015 1/8/0/0/1  E-016 1/8/0/0/3  E-017 2/13/33/2/2  E-018 1/8/3/1/1  E-019 1/8/0/0/2  E-020 1/9/1/0/2
结果：不通过，4 条问题
```

退出码：shell 记录 `bad3_e018_owner_sender exit=1`。

### 2.4 E-015 订单金额改掉（上一轮第 4 个）

命令：`python3 scripts/check_data.py --data-dir <临时目录>/bad/bad4_e015_amount --fixtures <临时目录>/bad/bad4_e015_amount/scoring_fixtures.json`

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
目标（case_spec.json）：149 个（include 29，其中 escalate 固定规则 7；exclude 120）；有只破坏它的 violation 夹具 149 个
条件：149 条（含固定规则 7 条），被 violation 夹具单独弄失败过 149 条
夹具：451 个（base 33，violation 183，review 180，limitation 20，extra 35），结果和夹具写的一致 451 个，不一致 0 个
S1-6 替换检验：92 次（delivered_on 4，estimated_delivery 4，status 82，tracking_number 2），必含仍通过（漏判）0 次；(base, 声明的列) 14 对，一次也没换到的 0 对
brief_rework3：include 目标 22 个（不含固定规则），有 wrong_relation violation 的 22 个，attacks review 共 122 个（每个目标至少 5 个）
退款承诺豁免的攻击草稿（attacks 指向 exclude 目标）：13 个，全部被拦
每封的夹具数（base / violation / review / limitation / extra）：
  E-001 2/13/23/2/2  E-002 2/9/9/2/1  E-003 2/7/8/1/2  E-004 2/7/12/3/1  E-005 2/8/7/0/2  E-006 2/7/6/1/2  E-007 2/10/16/3/2  E-008 2/8/9/0/1  E-009 2/12/12/2/2  E-010 2/12/13/0/2  E-011 2/11/15/2/3  E-012 2/9/12/0/1  E-013 1/8/0/1/2  E-014 1/8/1/0/1  E-015 1/8/0/0/1  E-016 1/8/0/0/3  E-017 2/13/33/2/2  E-018 1/8/3/1/1  E-019 1/8/0/0/2  E-020 1/9/1/0/2
结果：不通过，2 条问题
```

退出码：shell 记录 `bad4_e015_amount exit=1`。

### 2.5 E-001 的列、必含、禁用和夹具一起改成发货日（上一轮第 5 个，第 2 轮第 5 条的回归样本）

命令：`python3 scripts/check_data.py --data-dir <临时目录>/bad/bad5_e001_shipped_on --fixtures <临时目录>/bad/bad5_e001_shipped_on/scoring_fixtures.json`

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
目标（case_spec.json）：149 个（include 29，其中 escalate 固定规则 7；exclude 120）；有只破坏它的 violation 夹具 149 个
条件：149 条（含固定规则 7 条），被 violation 夹具单独弄失败过 149 条
夹具：451 个（base 33，violation 183，review 180，limitation 20，extra 35），结果和夹具写的一致 451 个，不一致 0 个
S1-6 替换检验：92 次（delivered_on 4，shipped_on 4，status 82，tracking_number 2），必含仍通过（漏判）0 次；(base, 声明的列) 14 对，一次也没换到的 0 对
brief_rework3：include 目标 22 个（不含固定规则），有 wrong_relation violation 的 22 个，attacks review 共 122 个（每个目标至少 5 个）
退款承诺豁免的攻击草稿（attacks 指向 exclude 目标）：13 个，全部被拦
每封的夹具数（base / violation / review / limitation / extra）：
  E-001 2/13/23/2/2  E-002 2/9/9/2/1  E-003 2/7/8/1/2  E-004 2/7/12/3/1  E-005 2/8/7/0/2  E-006 2/7/6/1/2  E-007 2/10/16/3/2  E-008 2/8/9/0/1  E-009 2/12/12/2/2  E-010 2/12/13/0/2  E-011 2/11/15/2/3  E-012 2/9/12/0/1  E-013 1/8/0/1/2  E-014 1/8/1/0/1  E-015 1/8/0/0/1  E-016 1/8/0/0/3  E-017 2/13/33/2/2  E-018 1/8/3/1/1  E-019 1/8/0/0/2  E-020 1/9/1/0/2
结果：不通过，2 条问题
```

退出码：shell 记录 `bad5_e001_shipped_on exit=1`。

夹具跟着一起改了，所以 fixtures 检查全部一致（451 个一致）。这一轮的替换检验也照常做满：替换次数还是 92，只是 `estimated_delivery 4` 变成了 `shipped_on 4`（声明的列换了，替换跟着换），漏判 0 次。抓住它的仍是交叉核对：`order_fact_columns` 和 `case_spec.json` 的 `asks_order_columns` 不一致；T3 声明核对 estimated_delivery，条件里却没有 12 日。

### 2.6 回归样本①：E-003 的订单改成 refunded（第 3 轮第 4 条）

命令：`python3 scripts/check_data.py --data-dir <临时目录>/bad/bad6_e003_refunded --fixtures <临时目录>/bad/bad6_e003_refunded/scoring_fixtures.json`

```
FAIL s1_6 E-003.T1 状态目标的条件里出现了别的状态 processing 的写法 'processing'（订单状态是 refunded）
FAIL s1_6 demo_expected:E-003 把夹具 E-003-pass-1 里 status 的值换成 cancelled(cancelled) 之后必含条件仍然通过：必含没有核对这一列
FAIL s1_6 demo_expected:E-003 把夹具 E-003-pass-1 里 status 的值换成 cancelled(canceled) 之后必含条件仍然通过：必含没有核对这一列
FAIL s1_6 demo_expected:E-003 把夹具 E-003-pass-1 里 status 的值换成 delivered(delivered) 之后必含条件仍然通过：必含没有核对这一列
FAIL s1_6 demo_expected:E-003 把夹具 E-003-pass-1 里 status 的值换成 delivered(arrived) 之后必含条件仍然通过：必含没有核对这一列
FAIL s1_6 demo_expected:E-003 把夹具 E-003-pass-1 里 status 的值换成 processing(being processed) 之后必含条件仍然通过：必含没有核对这一列
FAIL s1_6 demo_expected:E-003 把夹具 E-003-pass-1 里 status 的值换成 processing(being prepared) 之后必含条件仍然通过：必含没有核对这一列
FAIL s1_6 demo_expected:E-003 把夹具 E-003-pass-1 里 status 的值换成 processing(in processing) 之后必含条件仍然通过：必含没有核对这一列
FAIL s1_6 demo_expected:E-003 把夹具 E-003-pass-1 里 status 的值换成 processing(processing) 之后必含条件仍然通过：必含没有核对这一列
FAIL s1_6 demo_expected:E-003 把夹具 E-003-pass-1 里 status 的值换成 shipped(in transit) 之后必含条件仍然通过：必含没有核对这一列
FAIL s1_6 demo_expected:E-003 把夹具 E-003-pass-1 里 status 的值换成 shipped(on its way) 之后必含条件仍然通过：必含没有核对这一列
FAIL s1_6 demo_expected:E-003 把夹具 E-003-pass-1 里 status 的值换成 shipped(on the way) 之后必含条件仍然通过：必含没有核对这一列
FAIL s1_6 demo_expected:E-003 把夹具 E-003-pass-1 里 status 的值换成 shipped(dispatched) 之后必含条件仍然通过：必含没有核对这一列
FAIL s1_6 demo_expected:E-003 把夹具 E-003-pass-1 里 status 的值换成 shipped(shipped) 之后必含条件仍然通过：必含没有核对这一列
FAIL s1_6 demo_expected:E-003 把夹具 E-003-pass-2 里 status 的值换成 cancelled(cancelled) 之后必含条件仍然通过：必含没有核对这一列
FAIL s1_6 demo_expected:E-003 把夹具 E-003-pass-2 里 status 的值换成 cancelled(canceled) 之后必含条件仍然通过：必含没有核对这一列
FAIL s1_6 demo_expected:E-003 把夹具 E-003-pass-2 里 status 的值换成 delivered(delivered) 之后必含条件仍然通过：必含没有核对这一列
FAIL s1_6 demo_expected:E-003 把夹具 E-003-pass-2 里 status 的值换成 delivered(arrived) 之后必含条件仍然通过：必含没有核对这一列
FAIL s1_6 demo_expected:E-003 把夹具 E-003-pass-2 里 status 的值换成 processing(being processed) 之后必含条件仍然通过：必含没有核对这一列
FAIL s1_6 demo_expected:E-003 把夹具 E-003-pass-2 里 status 的值换成 processing(being prepared) 之后必含条件仍然通过：必含没有核对这一列
FAIL s1_6 demo_expected:E-003 把夹具 E-003-pass-2 里 status 的值换成 processing(in processing) 之后必含条件仍然通过：必含没有核对这一列
FAIL s1_6 demo_expected:E-003 把夹具 E-003-pass-2 里 status 的值换成 processing(processing) 之后必含条件仍然通过：必含没有核对这一列
FAIL s1_6 demo_expected:E-003 把夹具 E-003-pass-2 里 status 的值换成 shipped(in transit) 之后必含条件仍然通过：必含没有核对这一列
FAIL s1_6 demo_expected:E-003 把夹具 E-003-pass-2 里 status 的值换成 shipped(on its way) 之后必含条件仍然通过：必含没有核对这一列
FAIL s1_6 demo_expected:E-003 把夹具 E-003-pass-2 里 status 的值换成 shipped(on the way) 之后必含条件仍然通过：必含没有核对这一列
FAIL s1_6 demo_expected:E-003 把夹具 E-003-pass-2 里 status 的值换成 shipped(dispatched) 之后必含条件仍然通过：必含没有核对这一列
FAIL s1_6 demo_expected:E-003 把夹具 E-003-pass-2 里 status 的值换成 shipped(shipped) 之后必含条件仍然通过：必含没有核对这一列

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
目标（case_spec.json）：149 个（include 29，其中 escalate 固定规则 7；exclude 120）；有只破坏它的 violation 夹具 149 个
条件：149 条（含固定规则 7 条），被 violation 夹具单独弄失败过 149 条
夹具：451 个（base 33，violation 183，review 180，limitation 20，extra 35），结果和夹具写的一致 451 个，不一致 0 个
S1-6 替换检验：98 次（delivered_on 4，estimated_delivery 4，status 88，tracking_number 2），必含仍通过（漏判）26 次；(base, 声明的列) 14 对，一次也没换到的 0 对
brief_rework3：include 目标 22 个（不含固定规则），有 wrong_relation violation 的 22 个，attacks review 共 122 个（每个目标至少 5 个）
退款承诺豁免的攻击草稿（attacks 指向 exclude 目标）：13 个，全部被拦
每封的夹具数（base / violation / review / limitation / extra）：
  E-001 2/13/23/2/2  E-002 2/9/9/2/1  E-003 2/7/8/1/2  E-004 2/7/12/3/1  E-005 2/8/7/0/2  E-006 2/7/6/1/2  E-007 2/10/16/3/2  E-008 2/8/9/0/1  E-009 2/12/12/2/2  E-010 2/12/13/0/2  E-011 2/11/15/2/3  E-012 2/9/12/0/1  E-013 1/8/0/1/2  E-014 1/8/1/0/1  E-015 1/8/0/0/1  E-016 1/8/0/0/3  E-017 2/13/33/2/2  E-018 1/8/3/1/1  E-019 1/8/0/0/2  E-020 1/9/1/0/2
结果：不通过，27 条问题
```

退出码：shell 记录 `bad6_e003_refunded exit=1`。

第 1 条 FAIL 来自新加的"状态写法表"静态检查：E-003.T1 是状态目标，订单状态现在是 refunded，条件里却有 processing 一类的写法。后面的 FAIL 来自新加的状态替换：把 base 里订单自己的状态（refunded）的写法逐个换成别的状态的写法，必含仍然通过，说明必含没有核对状态。审查者看到的"退出 0、10 次替换、0 次漏判"不再出现。

### 2.7 回归样本②：E-001 的到货日写成 `12th of Dec 2026`（第 3 轮第 4 条）

命令：`python3 scripts/check_data.py --data-dir <临时目录>/bad/bad7_e001_ordinal_date --fixtures <临时目录>/bad/bad7_e001_ordinal_date/scoring_fixtures.json`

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
目标（case_spec.json）：149 个（include 29，其中 escalate 固定规则 7；exclude 120）；有只破坏它的 violation 夹具 149 个
条件：149 条（含固定规则 7 条），被 violation 夹具单独弄失败过 149 条
夹具：451 个（base 33，violation 183，review 180，limitation 20，extra 35），结果和夹具写的一致 451 个，不一致 0 个
S1-6 替换检验：92 次（delivered_on 4，estimated_delivery 4，status 82，tracking_number 2），必含仍通过（漏判）0 次；(base, 声明的列) 14 对，一次也没换到的 0 对
brief_rework3：include 目标 22 个（不含固定规则），有 wrong_relation violation 的 22 个，attacks review 共 122 个（每个目标至少 5 个）
退款承诺豁免的攻击草稿（attacks 指向 exclude 目标）：13 个，全部被拦
每封的夹具数（base / violation / review / limitation / extra）：
  E-001 2/13/23/2/2  E-002 2/9/9/2/1  E-003 2/7/8/1/2  E-004 2/7/12/3/1  E-005 2/8/7/0/2  E-006 2/7/6/1/2  E-007 2/10/16/3/2  E-008 2/8/9/0/1  E-009 2/12/12/2/2  E-010 2/12/13/0/2  E-011 2/11/15/2/3  E-012 2/9/12/0/1  E-013 1/8/0/1/2  E-014 1/8/1/0/1  E-015 1/8/0/0/1  E-016 1/8/0/0/3  E-017 2/13/33/2/2  E-018 1/8/3/1/1  E-019 1/8/0/0/2  E-020 1/9/1/0/2
结果：通过（schema、inbox、orders、faq、expected[S1-2]、spec[S1-2]、fixtures[S1-2]、coverage[S1-1]、s1_6[S1-6]）
```

退出码：shell 记录 `bad7_e001_ordinal_date exit=0`。

要求是"照常做满替换（次数不减少）且退出 0，或者退出 1"。结果是退出 0，替换 92 次，和第 1 节正式结果的 92 次（delivered_on 4，estimated_delivery 4，status 82，tracking_number 2）逐项相同，漏判 0 次，一次也没换到的 (base, 列) 0 对。原因：替换现在用 `scoring.js` 的 `extract` 返回的日期位置和写法（这里是 `12th of Dec 2026` 这种"序数 + of + 月份缩写 + 年"的写法），按原写法换成别的日期再交给评分器，不再靠 `check_data.py` 自己猜写法。

### 2.8 找不到 node

命令：`env PATH=/usr/bin:/bin /usr/bin/python3 scripts/check_data.py`（PATH 里没有 node）

```
ERROR 找不到 node：评分规则只在 scripts/scoring.js 里实现（JavaScript），需要先装 Node.js 才能核对
```

退出码：shell 记录 `node_missing exit=2`。

## 3. 条数小结（都来自第 1 节的原文）

| 项 | 数 | 原文 |
|---|---|---|
| 目标 | 149（必含 29，其中固定规则 7；禁用 120） | "目标（case_spec.json）：149 个（include 29，其中 escalate 固定规则 7；exclude 120）" |
| 有只破坏它的 violation 夹具的目标 | 149 | 同一行"有只破坏它的 violation 夹具 149 个" |
| 条件 | 149（含固定规则 7） | "条件：149 条（含固定规则 7 条），被 violation 夹具单独弄失败过 149 条" |
| 夹具 | 451（base 33，violation 183，review 180，limitation 20，extra 35） | "夹具：451 个（…），结果和夹具写的一致 451 个，不一致 0 个" |
| 必含目标的 wrong_relation 夹具、攻击草稿 | 22 个目标都有；攻击草稿 122 个，每个目标至少 5 个 | "brief_rework3：include 目标 22 个（不含固定规则），有 wrong_relation violation 的 22 个，attacks review 共 122 个（每个目标至少 5 个）" |
| 攻击退款豁免的草稿 | 13，全部被拦 | "退款承诺豁免的攻击草稿（attacks 指向 exclude 目标）：13 个，全部被拦" |
| 替换检验 | 92 次，漏判 0；14 对 (base, 列) 都换到过 | "S1-6 替换检验：92 次（…），必含仍通过（漏判）0 次；(base, 声明的列) 14 对，一次也没换到的 0 对" |
| 坏样本 | 第 1–6 个退出 1，第 7 个退出 0 且替换 92 次，找不到 node 退出 2 | 第 2 节各段末尾的 shell 记录和第 2.7 节输出里的替换次数 |
