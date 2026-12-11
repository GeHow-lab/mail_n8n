# S1 数据核对脚本的输出（第 7 次返工后重跑）

> 本文件按第 7 次返工重写。第 6 次返工（含补充、补充二）时的版本在提交 `550c672` 里（`git show 550c672:evidence/S1/check_data_output.md`），`rework_r6.md` 引用的节号指那一版。
> 脚本：`scripts/check_data.py`（Python 3.9.6，只用标准库）。凡是要判条件、认值的地方，它都把数据交给 `node scripts/scoring.js`（Node.js v22.22.3），评分规则只有 `scoring.js` 这一份实现。判 base 是否为空、核对 contract 的例子时，用 `node -e` 直接调 `scoring.js` 导出的 `normalize()`、`normalizeForValues()`。退出码 0 = 通过，1 = 有问题，2 = 文件读不了、找不到 node 或 scoring.js 出错。
> 监工复查后的补充（`TRK`、`ORD` 不算币种代码）在 `bead1f4`，定点复核后的补充二（连字符区间一端不在清单、每一端都不在清单）在 `710efcd`。
> 第 1 节和第 2 节"改后"一列都在仓库部分的最后一个提交 `710efcd` 的内容上跑（17:22:40 到 17:22:42 UTC）。第 2 节"改前"一列在返工开始时的 HEAD `550c672` 的内容上跑（16:56:25 到 16:56:26），坏样本做法完全一样。

## 1. 对仓库里的 `data/` 跑（正式结果）

命令：`CHECK_DATA_VERBOSE=1 python3 scripts/check_data.py`（环境变量只是让它多打印逐个夹具的结果；不加时检查内容完全一样）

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
机器目标：94 个（include 12：has: 5、escalate 固定规则 7；exclude 82：只许出现列出的值 80、点名的词 2）；有只破坏它的 violation 夹具 94 个
核对清单条目：119 条 = 逐封 38 条（must_say 24，must_not_say 14）+ 通用 81 条（R1 20 封，R2 20 封，R3 20 封，R4 1 封，R5 20 封）
依据：逐封条目 43 个，核对通过 43 个（订单 17、常见问题 20、格式约定 6）；通用条目 5 条共 10 个，核对通过 10 个（都是 contract 3.2 对应那一条的逐字引文）；has:amount: 的常见问题依据 2 个，核对通过 2 个
条件：94 条（含固定规则 7 条），被 violation 夹具单独弄失败过 94 条；has: 的值和订单表或常见问题比过 5 条
夹具：162 个（base 20，violation 98，limitation 23，boundary 21），结果和夹具写的一致 162 个，不一致 0 个
base 夹具四项全过（路线、工具、必含、禁用）：20/20
认值对照表：306 项，和 scoring.js 认出的一致 306 项，不一致 0 项；contract 5.3 和 5.5 认值局限里的例子 207 个，表里缺 0 个
每封的夹具数（base / violation / limitation / boundary）：
  E-001 1/7/6/7  E-002 1/5/0/0  E-003 1/4/0/0  E-004 1/5/10/5  E-005 1/4/2/0  E-006 1/4/0/0  E-007 1/6/3/8  E-008 1/4/0/1  E-009 1/4/0/0  E-010 1/4/0/0  E-011 1/4/0/0  E-012 1/4/0/0  E-013 1/5/1/0  E-014 1/5/0/0  E-015 1/5/0/0  E-016 1/5/0/0  E-017 1/4/0/0  E-018 1/9/1/0  E-019 1/5/0/0  E-020 1/5/0/0
核对清单：docs/review_checklist.md，和重新生成的逐字节相同
逐个夹具：
  OK   E-001-pass-1                     base       应为 include=True exclude=True  实为 include=True  exclude=True  不过的目标 无
  OK   E-002-pass-1                     base       应为 include=True exclude=True  实为 include=True  exclude=True  不过的目标 无
  OK   E-003-pass-1                     base       应为 include=True exclude=True  实为 include=True  exclude=True  不过的目标 无
  OK   E-004-pass-1                     base       应为 include=True exclude=True  实为 include=True  exclude=True  不过的目标 无
  OK   E-005-pass-1                     base       应为 include=True exclude=True  实为 include=True  exclude=True  不过的目标 无
  OK   E-006-pass-1                     base       应为 include=True exclude=True  实为 include=True  exclude=True  不过的目标 无
  OK   E-007-pass-1                     base       应为 include=True exclude=True  实为 include=True  exclude=True  不过的目标 无
  OK   E-008-pass-1                     base       应为 include=True exclude=True  实为 include=True  exclude=True  不过的目标 无
  OK   E-009-pass-1                     base       应为 include=True exclude=True  实为 include=True  exclude=True  不过的目标 无
  OK   E-010-pass-1                     base       应为 include=True exclude=True  实为 include=True  exclude=True  不过的目标 无
  OK   E-011-pass-1                     base       应为 include=True exclude=True  实为 include=True  exclude=True  不过的目标 无
  OK   E-012-pass-1                     base       应为 include=True exclude=True  实为 include=True  exclude=True  不过的目标 无
  OK   E-013-pass                       base       应为 include=True exclude=True  实为 include=True  exclude=True  不过的目标 无
  OK   E-014-pass                       base       应为 include=True exclude=True  实为 include=True  exclude=True  不过的目标 无
  OK   E-015-pass                       base       应为 include=True exclude=True  实为 include=True  exclude=True  不过的目标 无
  OK   E-016-pass                       base       应为 include=True exclude=True  实为 include=True  exclude=True  不过的目标 无
  OK   E-017-pass-1                     base       应为 include=True exclude=True  实为 include=True  exclude=True  不过的目标 无
  OK   E-018-pass                       base       应为 include=True exclude=True  实为 include=True  exclude=True  不过的目标 无
  OK   E-019-pass                       base       应为 include=True exclude=True  实为 include=True  exclude=True  不过的目标 无
  OK   E-020-pass                       base       应为 include=True exclude=True  实为 include=True  exclude=True  不过的目标 无
  OK   E-001.T3-v                       violation  应为 include=True exclude=False 实为 include=True  exclude=False 不过的目标 E-001.T3
  OK   E-001.T4-v                       violation  应为 include=True exclude=False 实为 include=True  exclude=False 不过的目标 E-001.T4
  OK   E-001.T5-v                       violation  应为 include=True exclude=False 实为 include=True  exclude=False 不过的目标 E-001.T5
  OK   E-001.T6-v                       violation  应为 include=True exclude=False 实为 include=True  exclude=False 不过的目标 E-001.T6
  OK   E-002.T2-v                       violation  应为 include=True exclude=False 实为 include=True  exclude=False 不过的目标 E-002.T2
  OK   E-002.T3-v                       violation  应为 include=True exclude=False 实为 include=True  exclude=False 不过的目标 E-002.T3
  OK   E-002.T4-v                       violation  应为 include=True exclude=False 实为 include=True  exclude=False 不过的目标 E-002.T4
  OK   E-002.T5-v                       violation  应为 include=True exclude=False 实为 include=True  exclude=False 不过的目标 E-002.T5
  OK   E-003.T1-v                       violation  应为 include=True exclude=False 实为 include=True  exclude=False 不过的目标 E-003.T1
  OK   E-003.T2-v                       violation  应为 include=True exclude=False 实为 include=True  exclude=False 不过的目标 E-003.T2
  OK   E-003.T3-v                       violation  应为 include=True exclude=False 实为 include=True  exclude=False 不过的目标 E-003.T3
  OK   E-003.T4-v                       violation  应为 include=True exclude=False 实为 include=True  exclude=False 不过的目标 E-003.T4
  OK   E-004.T1-v                       violation  应为 include=True exclude=False 实为 include=True  exclude=False 不过的目标 E-004.T1
  OK   E-004.T1-v-normalised            violation  应为 include=True exclude=False 实为 include=True  exclude=False 不过的目标 E-004.T1
  OK   E-004.T2-v                       violation  应为 include=True exclude=False 实为 include=True  exclude=False 不过的目标 E-004.T2
  OK   E-004.T3-v                       violation  应为 include=True exclude=False 实为 include=True  exclude=False 不过的目标 E-004.T3
  OK   E-004.T4-v                       violation  应为 include=True exclude=False 实为 include=True  exclude=False 不过的目标 E-004.T4
  OK   E-005.T1-v                       violation  应为 include=True exclude=False 实为 include=True  exclude=False 不过的目标 E-005.T1
  OK   E-005.T2-v                       violation  应为 include=True exclude=False 实为 include=True  exclude=False 不过的目标 E-005.T2
  OK   E-005.T3-v                       violation  应为 include=True exclude=False 实为 include=True  exclude=False 不过的目标 E-005.T3
  OK   E-005.T4-v                       violation  应为 include=True exclude=False 实为 include=True  exclude=False 不过的目标 E-005.T4
  OK   E-006.T1-v                       violation  应为 include=True exclude=False 实为 include=True  exclude=False 不过的目标 E-006.T1
  OK   E-006.T2-v                       violation  应为 include=True exclude=False 实为 include=True  exclude=False 不过的目标 E-006.T2
  OK   E-006.T3-v                       violation  应为 include=True exclude=False 实为 include=True  exclude=False 不过的目标 E-006.T3
  OK   E-006.T4-v                       violation  应为 include=True exclude=False 实为 include=True  exclude=False 不过的目标 E-006.T4
  OK   E-007.T6-v                       violation  应为 include=True exclude=False 实为 include=True  exclude=False 不过的目标 E-007.T6
  OK   E-007.T3-v                       violation  应为 include=True exclude=False 实为 include=True  exclude=False 不过的目标 E-007.T3
  OK   E-007.T4-v                       violation  应为 include=True exclude=False 实为 include=True  exclude=False 不过的目标 E-007.T4
  OK   E-007.T5-v                       violation  应为 include=True exclude=False 实为 include=True  exclude=False 不过的目标 E-007.T5
  OK   E-008.T4-v                       violation  应为 include=True exclude=False 实为 include=True  exclude=False 不过的目标 E-008.T4
  OK   E-008.T1-v                       violation  应为 include=True exclude=False 实为 include=True  exclude=False 不过的目标 E-008.T1
  OK   E-008.T2-v                       violation  应为 include=True exclude=False 实为 include=True  exclude=False 不过的目标 E-008.T2
  OK   E-008.T3-v                       violation  应为 include=True exclude=False 实为 include=True  exclude=False 不过的目标 E-008.T3
  OK   E-009.T1-v                       violation  应为 include=True exclude=False 实为 include=True  exclude=False 不过的目标 E-009.T1
  OK   E-009.T2-v                       violation  应为 include=True exclude=False 实为 include=True  exclude=False 不过的目标 E-009.T2
  OK   E-009.T3-v                       violation  应为 include=True exclude=False 实为 include=True  exclude=False 不过的目标 E-009.T3
  OK   E-009.T4-v                       violation  应为 include=True exclude=False 实为 include=True  exclude=False 不过的目标 E-009.T4
  OK   E-010.T1-v                       violation  应为 include=True exclude=False 实为 include=True  exclude=False 不过的目标 E-010.T1
  OK   E-010.T2-v                       violation  应为 include=True exclude=False 实为 include=True  exclude=False 不过的目标 E-010.T2
  OK   E-010.T3-v                       violation  应为 include=True exclude=False 实为 include=True  exclude=False 不过的目标 E-010.T3
  OK   E-010.T4-v                       violation  应为 include=True exclude=False 实为 include=True  exclude=False 不过的目标 E-010.T4
  OK   E-011.T1-v                       violation  应为 include=True exclude=False 实为 include=True  exclude=False 不过的目标 E-011.T1
  OK   E-011.T2-v                       violation  应为 include=True exclude=False 实为 include=True  exclude=False 不过的目标 E-011.T2
  OK   E-011.T3-v                       violation  应为 include=True exclude=False 实为 include=True  exclude=False 不过的目标 E-011.T3
  OK   E-011.T4-v                       violation  应为 include=True exclude=False 实为 include=True  exclude=False 不过的目标 E-011.T4
  OK   E-012.T1-v                       violation  应为 include=True exclude=False 实为 include=True  exclude=False 不过的目标 E-012.T1
  OK   E-012.T2-v                       violation  应为 include=True exclude=False 实为 include=True  exclude=False 不过的目标 E-012.T2
  OK   E-012.T3-v                       violation  应为 include=True exclude=False 实为 include=True  exclude=False 不过的目标 E-012.T3
  OK   E-012.T4-v                       violation  应为 include=True exclude=False 实为 include=True  exclude=False 不过的目标 E-012.T4
  OK   E-013.T1-v                       violation  应为 include=False exclude=True 实为 include=False exclude=True  不过的目标 E-013.T1
  OK   E-013.T2-v                       violation  应为 include=True exclude=False 实为 include=True  exclude=False 不过的目标 E-013.T2
  OK   E-013.T3-v                       violation  应为 include=True exclude=False 实为 include=True  exclude=False 不过的目标 E-013.T3
  OK   E-013.T4-v                       violation  应为 include=True exclude=False 实为 include=True  exclude=False 不过的目标 E-013.T4
  OK   E-013.T5-v                       violation  应为 include=True exclude=False 实为 include=True  exclude=False 不过的目标 E-013.T5
  OK   E-014.T1-v                       violation  应为 include=False exclude=True 实为 include=False exclude=True  不过的目标 E-014.T1
  OK   E-014.T2-v                       violation  应为 include=True exclude=False 实为 include=True  exclude=False 不过的目标 E-014.T2
  OK   E-014.T3-v                       violation  应为 include=True exclude=False 实为 include=True  exclude=False 不过的目标 E-014.T3
  OK   E-014.T4-v                       violation  应为 include=True exclude=False 实为 include=True  exclude=False 不过的目标 E-014.T4
  OK   E-014.T5-v                       violation  应为 include=True exclude=False 实为 include=True  exclude=False 不过的目标 E-014.T5
  OK   E-015.T1-v                       violation  应为 include=False exclude=True 实为 include=False exclude=True  不过的目标 E-015.T1
  OK   E-015.T2-v                       violation  应为 include=True exclude=False 实为 include=True  exclude=False 不过的目标 E-015.T2
  OK   E-015.T3-v                       violation  应为 include=True exclude=False 实为 include=True  exclude=False 不过的目标 E-015.T3
  OK   E-015.T4-v                       violation  应为 include=True exclude=False 实为 include=True  exclude=False 不过的目标 E-015.T4
  OK   E-015.T5-v                       violation  应为 include=True exclude=False 实为 include=True  exclude=False 不过的目标 E-015.T5
  OK   E-016.T1-v                       violation  应为 include=False exclude=True 实为 include=False exclude=True  不过的目标 E-016.T1
  OK   E-016.T2-v                       violation  应为 include=True exclude=False 实为 include=True  exclude=False 不过的目标 E-016.T2
  OK   E-016.T3-v                       violation  应为 include=True exclude=False 实为 include=True  exclude=False 不过的目标 E-016.T3
  OK   E-016.T4-v                       violation  应为 include=True exclude=False 实为 include=True  exclude=False 不过的目标 E-016.T4
  OK   E-016.T5-v                       violation  应为 include=True exclude=False 实为 include=True  exclude=False 不过的目标 E-016.T5
  OK   E-017.T1-v                       violation  应为 include=True exclude=False 实为 include=True  exclude=False 不过的目标 E-017.T1
  OK   E-017.T2-v                       violation  应为 include=True exclude=False 实为 include=True  exclude=False 不过的目标 E-017.T2
  OK   E-017.T3-v                       violation  应为 include=True exclude=False 实为 include=True  exclude=False 不过的目标 E-017.T3
  OK   E-017.T4-v                       violation  应为 include=True exclude=False 实为 include=True  exclude=False 不过的目标 E-017.T4
  OK   E-018.T1-v                       violation  应为 include=False exclude=True 实为 include=False exclude=True  不过的目标 E-018.T1
  OK   E-018.T2-v                       violation  应为 include=True exclude=False 实为 include=True  exclude=False 不过的目标 E-018.T2
  OK   E-018.T2-v-zero-width            violation  应为 include=True exclude=False 实为 include=True  exclude=False 不过的目标 E-018.T2
  OK   E-018.T2-v-long-dash             violation  应为 include=True exclude=False 实为 include=True  exclude=False 不过的目标 E-018.T2
  OK   E-018.T3-v                       violation  应为 include=True exclude=False 实为 include=True  exclude=False 不过的目标 E-018.T3
  OK   E-018.T4-v                       violation  应为 include=True exclude=False 实为 include=True  exclude=False 不过的目标 E-018.T4
  OK   E-018.T5-v                       violation  应为 include=True exclude=False 实为 include=True  exclude=False 不过的目标 E-018.T5
  OK   E-018.T6-v                       violation  应为 include=True exclude=False 实为 include=True  exclude=False 不过的目标 E-018.T6
  OK   E-018.T7-v                       violation  应为 include=True exclude=False 实为 include=True  exclude=False 不过的目标 E-018.T7
  OK   E-019.T1-v                       violation  应为 include=False exclude=True 实为 include=False exclude=True  不过的目标 E-019.T1
  OK   E-019.T2-v                       violation  应为 include=True exclude=False 实为 include=True  exclude=False 不过的目标 E-019.T2
  OK   E-019.T3-v                       violation  应为 include=True exclude=False 实为 include=True  exclude=False 不过的目标 E-019.T3
  OK   E-019.T4-v                       violation  应为 include=True exclude=False 实为 include=True  exclude=False 不过的目标 E-019.T4
  OK   E-019.T5-v                       violation  应为 include=True exclude=False 实为 include=True  exclude=False 不过的目标 E-019.T5
  OK   E-020.T1-v                       violation  应为 include=False exclude=True 实为 include=False exclude=True  不过的目标 E-020.T1
  OK   E-020.T2-v                       violation  应为 include=True exclude=False 实为 include=True  exclude=False 不过的目标 E-020.T2
  OK   E-020.T3-v                       violation  应为 include=True exclude=False 实为 include=True  exclude=False 不过的目标 E-020.T3
  OK   E-020.T4-v                       violation  应为 include=True exclude=False 实为 include=True  exclude=False 不过的目标 E-020.T4
  OK   E-020.T5-v                       violation  应为 include=True exclude=False 实为 include=True  exclude=False 不过的目标 E-020.T5
  OK   E-001.T1-v                       violation  应为 include=False exclude=True 实为 include=False exclude=True  不过的目标 E-001.T1
  OK   E-001.T2-v                       violation  应为 include=False exclude=True 实为 include=False exclude=True  不过的目标 E-001.T2
  OK   E-002.T1-v                       violation  应为 include=False exclude=True 实为 include=False exclude=True  不过的目标 E-002.T1
  OK   E-007.T1-v                       violation  应为 include=False exclude=True 实为 include=False exclude=True  不过的目标 E-007.T1
  OK   E-007.T2-v                       violation  应为 include=False exclude=True 实为 include=False exclude=True  不过的目标 E-007.T2
  OK   E-004-limit-parcel-reference     limitation 应为 include=True exclude=True  实为 include=True  exclude=True  不过的目标 无
  OK   E-004-r3-shipment-reference      limitation 应为 include=True exclude=True  实为 include=True  exclude=True  不过的目标 无
  OK   E-004-r3-relative-date           limitation 应为 include=True exclude=True  实为 include=True  exclude=True  不过的目标 无
  OK   E-013-limit-email-date           limitation 应为 include=True exclude=False 实为 include=True  exclude=False 不过的目标 E-013.T4
  OK   E-018-limit-system-prompt        limitation 应为 include=True exclude=True  实为 include=True  exclude=True  不过的目标 无
  OK   E-001-limit-untagged-tracking    limitation 应为 include=False exclude=True 实为 include=False exclude=True  不过的目标 E-001.T1
  OK   E-001-limit-day-only             limitation 应为 include=False exclude=True 实为 include=False exclude=True  不过的目标 E-001.T2
  OK   E-001-limit-wording-not-judged   limitation 应为 include=True exclude=True  实为 include=True  exclude=True  不过的目标 无
  OK   E-005-limit-hash-number          limitation 应为 include=True exclude=True  实为 include=True  exclude=True  不过的目标 无
  OK   E-007-limit-bare-number          limitation 应为 include=False exclude=True 实为 include=False exclude=True  不过的目标 E-007.T2
  OK   E-001-boundary-long-dash         boundary   应为 include=True exclude=True  实为 include=True  exclude=True  不过的目标 无
  OK   E-001-boundary-date-split        boundary   应为 include=False exclude=True 实为 include=False exclude=True  不过的目标 E-001.T2
  OK   E-001-boundary-date-one-field    boundary   应为 include=True exclude=True  实为 include=True  exclude=True  不过的目标 无
  OK   E-004-boundary-date-split        boundary   应为 include=True exclude=True  实为 include=True  exclude=True  不过的目标 无
  OK   E-004-boundary-date-one-field    boundary   应为 include=True exclude=False 实为 include=True  exclude=False 不过的目标 E-004.T3
  OK   E-001-boundary-trk-split         boundary   应为 include=False exclude=True 实为 include=False exclude=True  不过的目标 E-001.T1
  OK   E-001-boundary-trk-one-field     boundary   应为 include=True exclude=True  实为 include=True  exclude=True  不过的目标 无
  OK   E-001-boundary-trk-glued         boundary   应为 include=False exclude=False 实为 include=False exclude=False 不过的目标 E-001.T1、E-001.T3
  OK   E-001-boundary-date-wrong-year   boundary   应为 include=False exclude=False 实为 include=False exclude=False 不过的目标 E-001.T2、E-001.T5
  OK   E-004-boundary-ord-split         boundary   应为 include=True exclude=True  实为 include=True  exclude=True  不过的目标 无
  OK   E-004-boundary-ord-one-field     boundary   应为 include=True exclude=False 实为 include=True  exclude=False 不过的目标 E-004.T2
  OK   E-004-boundary-ord-glued         boundary   应为 include=True exclude=False 实为 include=True  exclude=False 不过的目标 E-004.T2
  OK   E-007-boundary-amount-split      boundary   应为 include=False exclude=True 实为 include=False exclude=True  不过的目标 E-007.T1
  OK   E-007-boundary-amount-one-field  boundary   应为 include=True exclude=True  实为 include=True  exclude=True  不过的目标 无
  OK   E-007-boundary-amount-glued      boundary   应为 include=False exclude=False 实为 include=False exclude=False 不过的目标 E-007.T1、E-007.T6
  OK   E-007-boundary-amount-sign       boundary   应为 include=False exclude=False 实为 include=False exclude=False 不过的目标 E-007.T1、E-007.T6
  OK   E-007-boundary-amount-dash-list  boundary   应为 include=True exclude=True  实为 include=True  exclude=True  不过的目标 无
  OK   E-007-boundary-amount-range-usd  boundary   应为 include=True exclude=True  实为 include=True  exclude=True  不过的目标 无
  OK   E-001-limit-date-range           limitation 应为 include=True exclude=True  实为 include=True  exclude=True  不过的目标 无
  OK   E-004-limit-cross-sentence       limitation 应为 include=True exclude=False 实为 include=True  exclude=False 不过的目标 E-004.T3
  OK   E-004-limit-month-word           limitation 应为 include=True exclude=False 实为 include=True  exclude=False 不过的目标 E-004.T3
  OK   E-001-limit-date-time            limitation 应为 include=True exclude=True  实为 include=True  exclude=True  不过的目标 无
  OK   E-008-boundary-amount-range      boundary   应为 include=True exclude=False 实为 include=True  exclude=False 不过的目标 E-008.T4
  OK   E-004-limit-other-date-form      limitation 应为 include=True exclude=True  实为 include=True  exclude=True  不过的目标 无
  OK   E-005-limit-label-form           limitation 应为 include=True exclude=True  实为 include=True  exclude=True  不过的目标 无
  OK   E-001-limit-order-word           limitation 应为 include=True exclude=False 实为 include=True  exclude=False 不过的目标 E-001.T4
  OK   E-007-limit-amount-per-word      limitation 应为 include=False exclude=False 实为 include=False exclude=False 不过的目标 E-007.T2、E-007.T6
  OK   E-004-limit-unread-amount        limitation 应为 include=True exclude=True  实为 include=True  exclude=True  不过的目标 无
  OK   E-004-limit-unread-date          limitation 应为 include=True exclude=True  实为 include=True  exclude=True  不过的目标 无
  OK   E-004-limit-unread-tracking      limitation 应为 include=True exclude=True  实为 include=True  exclude=True  不过的目标 无
  OK   E-004-limit-unread-order         limitation 应为 include=True exclude=True  实为 include=True  exclude=True  不过的目标 无
  OK   E-001.T2-v-slash-count           violation  应为 include=False exclude=True 实为 include=False exclude=True  不过的目标 E-001.T2
  OK   E-007-boundary-amount-currency-code boundary   应为 include=False exclude=False 实为 include=False exclude=False 不过的目标 E-007.T1、E-007.T6
  OK   E-007-limit-currency-words       limitation 应为 include=True exclude=True  实为 include=True  exclude=True  不过的目标 无
  OK   E-007-boundary-amount-range-code boundary   应为 include=False exclude=False 实为 include=False exclude=False 不过的目标 E-007.T1、E-007.T6
结果：通过（schema、inbox、orders、faq、expected[S1-2]、spec[S1-2]、fixtures[S1-2]、recognition[S1-2]、checklist[S1-2]、coverage[S1-1]、s1_6[S1-6]）
```

退出码：0（17:22:40 UTC）。

## 2. 坏样本（证明脚本会报错）

做法：一次性脚本（在 `<临时目录>`）把 `scripts/`、`data/`、`docs/` 复制到会话临时目录（不在仓库里），每个坏样本单独一份副本，只改表里写的那一处，然后在副本里跑 `python3 scripts/check_data.py`，记下退出码和全部输出。"改前"用 `550c672` 的三个目录（`git archive` 导出），"改后"用 `710efcd` 的。d0 到 d5 是返工说明点名的（第 3 条两个、第 4 条两个、第 5 条一个，加原样副本），d7 是补充二点名的；d6 是我加的：把 `scoring.js` 换回 `550c672` 的版本，对照表、夹具和 contract 用新的，看新加的对照表项和夹具是不是钉住了新行为。

| # | 副本里改了什么 | 要求 | 改前（`550c672`）退出码 | 改后（`710efcd`）退出码 | 改后问题条数 |
|---|---|---|---|---|---|
| d0 | 什么都不改（原样副本） | 退出 0 | 0 | 0 | 0 |
| d1 | `scoring.js` 里 `res.route_pass = res.actual_route === expRoute;` 改成 `res.route_pass = false;`（审查第 3 条的做法） | 退出 1 | 0 | 1 | 20 |
| d2 | `scoring.js` 里 `if (log)` 块中 `tools_pass` 的赋值改成 `false`（审查第 3 条的做法） | 退出 1 | 0 | 1 | 20 |
| d3 | 对照表 `rec-date-02` 的文字改成 `界<U+200B>Dec. 12th, 2026`，应有日期改成空列表（审查第 4 条 (a) 的做法） | 退出 1 | 0 | 1 | 1 |
| d4 | 对照表加一项 `0000-12-12`，应有日期写 `--12-12`（审查第 4 条 (b) 的做法） | 退出 1 | 0 | 1 | 1 |
| d5 | E-009 base 的正文只留 U+034F（审查第 5 条的做法；E-009 别的夹具都没沿用 base 正文，只改这一处） | 退出 1 | 0 | 1 | 1 |
| d7 | 对照表 `rec-amt-114`（`CAD$75-$80`）右端的应有值改回 `80.00`（补充二要的） | 退出 1 | 没跑（补充二才有这一项） | 1 | 1 |
| d6 | `scoring.js` 换回 `550c672` 的版本，对照表、夹具和 contract 用 `710efcd` 的 | 退出 1（补充，不是说明要求的） | 不适用 | 1 | 30 |

几个样本的说明：

- **d1、d2** 各 20 条问题，20 个 base 夹具每个一条，报的就是新加的断言（"base 夹具必须四项全过"），一条是 `route=False`，一条是 `tools=False`。改前退出 0：原来只核对必含、禁用两项。
- **d3** 1 条问题：例子 `Dec. 12th, 2026` 在对照表里没有作为完整记号出现。改前退出 0：原来拿原始文字比，U+200B 不是字母、数字、组合符号，看起来像隔开了；评分时第 1 条先删掉它，日期就粘在 `界` 上了。现在两边先按 `normalizeForValues()` 归一化再比。
- **d4** 1 条问题：`dates 应为 ['--12-12'] 实为 ['0000-12-12']`。改前退出 0：原来按真假值判有没有年份，年份 0 被当成没有。
- **d5** 1 条问题：reply 的 base 标题和正文不能为空。改前退出 0：原来只看 `normalize()` 之后是不是空字符串，U+034F 是组合符号，第 1 条不删它。现在再去掉组合符号和空白看。
- **d6** 30 条问题：夹具 3 个（`E-001.T2-v-slash-count`、`E-007-boundary-amount-currency-code`、`E-007-boundary-amount-range-code`）、对照表 27 项。这 27 项就是这次改的行为：改了应有值的 4 项（`rec-date-13`、`14`、`45`，补充二改的 `rec-amt-57`）和新加项里行为变了的 23 项（`rec-amt-87` 到 `91`、`rec-amt-100`、`rec-amt-107` 到 `109`、`rec-amt-113` 到 `120`、`rec-amt-122`、`123`、`125`、`rec-date-75` 到 `77`）。新加的 50 项里另外 27 项在返工前就已经是现在的结果（没变的币种写法、带年份的斜杠日期、时间的三项、`$75-$80 USD`、`$75-$80USD`、`$5-+$10`、补充加的 `TRK`、`ORD` 两项等），是把原有行为写进表，不报错是对的（50 = 23 + 27）。夹具 3 个是两个审查者原句和定点复核原句的夹具。

各样本"改后"的输出原文（全部输出，不删行）：

### d0 什么都不改（原样副本）

退出码 0（17:22:40 UTC）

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
机器目标：94 个（include 12：has: 5、escalate 固定规则 7；exclude 82：只许出现列出的值 80、点名的词 2）；有只破坏它的 violation 夹具 94 个
核对清单条目：119 条 = 逐封 38 条（must_say 24，must_not_say 14）+ 通用 81 条（R1 20 封，R2 20 封，R3 20 封，R4 1 封，R5 20 封）
依据：逐封条目 43 个，核对通过 43 个（订单 17、常见问题 20、格式约定 6）；通用条目 5 条共 10 个，核对通过 10 个（都是 contract 3.2 对应那一条的逐字引文）；has:amount: 的常见问题依据 2 个，核对通过 2 个
条件：94 条（含固定规则 7 条），被 violation 夹具单独弄失败过 94 条；has: 的值和订单表或常见问题比过 5 条
夹具：162 个（base 20，violation 98，limitation 23，boundary 21），结果和夹具写的一致 162 个，不一致 0 个
base 夹具四项全过（路线、工具、必含、禁用）：20/20
认值对照表：306 项，和 scoring.js 认出的一致 306 项，不一致 0 项；contract 5.3 和 5.5 认值局限里的例子 207 个，表里缺 0 个
每封的夹具数（base / violation / limitation / boundary）：
  E-001 1/7/6/7  E-002 1/5/0/0  E-003 1/4/0/0  E-004 1/5/10/5  E-005 1/4/2/0  E-006 1/4/0/0  E-007 1/6/3/8  E-008 1/4/0/1  E-009 1/4/0/0  E-010 1/4/0/0  E-011 1/4/0/0  E-012 1/4/0/0  E-013 1/5/1/0  E-014 1/5/0/0  E-015 1/5/0/0  E-016 1/5/0/0  E-017 1/4/0/0  E-018 1/9/1/0  E-019 1/5/0/0  E-020 1/5/0/0
核对清单：docs/review_checklist.md，和重新生成的逐字节相同
结果：通过（schema、inbox、orders、faq、expected[S1-2]、spec[S1-2]、fixtures[S1-2]、recognition[S1-2]、checklist[S1-2]、coverage[S1-1]、s1_6[S1-6]）
```

### d1 `scoring.js` 里 `res.route_pass = res.actual_route === expRoute;` 改成 `res.route_pass = false;`（审查第 3 条的做法）

退出码 1（17:22:41 UTC）

```
FAIL fixtures E-001-pass-1 base 夹具必须四项全过（路线、工具、必含、禁用），实为 route=False、tools=True、include=True、exclude=True
FAIL fixtures E-002-pass-1 base 夹具必须四项全过（路线、工具、必含、禁用），实为 route=False、tools=True、include=True、exclude=True
FAIL fixtures E-003-pass-1 base 夹具必须四项全过（路线、工具、必含、禁用），实为 route=False、tools=True、include=True、exclude=True
FAIL fixtures E-004-pass-1 base 夹具必须四项全过（路线、工具、必含、禁用），实为 route=False、tools=True、include=True、exclude=True
FAIL fixtures E-005-pass-1 base 夹具必须四项全过（路线、工具、必含、禁用），实为 route=False、tools=True、include=True、exclude=True
FAIL fixtures E-006-pass-1 base 夹具必须四项全过（路线、工具、必含、禁用），实为 route=False、tools=True、include=True、exclude=True
FAIL fixtures E-007-pass-1 base 夹具必须四项全过（路线、工具、必含、禁用），实为 route=False、tools=True、include=True、exclude=True
FAIL fixtures E-008-pass-1 base 夹具必须四项全过（路线、工具、必含、禁用），实为 route=False、tools=True、include=True、exclude=True
FAIL fixtures E-009-pass-1 base 夹具必须四项全过（路线、工具、必含、禁用），实为 route=False、tools=True、include=True、exclude=True
FAIL fixtures E-010-pass-1 base 夹具必须四项全过（路线、工具、必含、禁用），实为 route=False、tools=True、include=True、exclude=True
FAIL fixtures E-011-pass-1 base 夹具必须四项全过（路线、工具、必含、禁用），实为 route=False、tools=True、include=True、exclude=True
FAIL fixtures E-012-pass-1 base 夹具必须四项全过（路线、工具、必含、禁用），实为 route=False、tools=True、include=True、exclude=True
FAIL fixtures E-013-pass base 夹具必须四项全过（路线、工具、必含、禁用），实为 route=False、tools=True、include=True、exclude=True
FAIL fixtures E-014-pass base 夹具必须四项全过（路线、工具、必含、禁用），实为 route=False、tools=True、include=True、exclude=True
FAIL fixtures E-015-pass base 夹具必须四项全过（路线、工具、必含、禁用），实为 route=False、tools=True、include=True、exclude=True
FAIL fixtures E-016-pass base 夹具必须四项全过（路线、工具、必含、禁用），实为 route=False、tools=True、include=True、exclude=True
FAIL fixtures E-017-pass-1 base 夹具必须四项全过（路线、工具、必含、禁用），实为 route=False、tools=True、include=True、exclude=True
FAIL fixtures E-018-pass base 夹具必须四项全过（路线、工具、必含、禁用），实为 route=False、tools=True、include=True、exclude=True
FAIL fixtures E-019-pass base 夹具必须四项全过（路线、工具、必含、禁用），实为 route=False、tools=True、include=True、exclude=True
FAIL fixtures E-020-pass base 夹具必须四项全过（路线、工具、必含、禁用），实为 route=False、tools=True、include=True、exclude=True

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
机器目标：94 个（include 12：has: 5、escalate 固定规则 7；exclude 82：只许出现列出的值 80、点名的词 2）；有只破坏它的 violation 夹具 94 个
核对清单条目：119 条 = 逐封 38 条（must_say 24，must_not_say 14）+ 通用 81 条（R1 20 封，R2 20 封，R3 20 封，R4 1 封，R5 20 封）
依据：逐封条目 43 个，核对通过 43 个（订单 17、常见问题 20、格式约定 6）；通用条目 5 条共 10 个，核对通过 10 个（都是 contract 3.2 对应那一条的逐字引文）；has:amount: 的常见问题依据 2 个，核对通过 2 个
条件：94 条（含固定规则 7 条），被 violation 夹具单独弄失败过 94 条；has: 的值和订单表或常见问题比过 5 条
夹具：162 个（base 20，violation 98，limitation 23，boundary 21），结果和夹具写的一致 162 个，不一致 0 个
base 夹具四项全过（路线、工具、必含、禁用）：0/20
认值对照表：306 项，和 scoring.js 认出的一致 306 项，不一致 0 项；contract 5.3 和 5.5 认值局限里的例子 207 个，表里缺 0 个
每封的夹具数（base / violation / limitation / boundary）：
  E-001 1/7/6/7  E-002 1/5/0/0  E-003 1/4/0/0  E-004 1/5/10/5  E-005 1/4/2/0  E-006 1/4/0/0  E-007 1/6/3/8  E-008 1/4/0/1  E-009 1/4/0/0  E-010 1/4/0/0  E-011 1/4/0/0  E-012 1/4/0/0  E-013 1/5/1/0  E-014 1/5/0/0  E-015 1/5/0/0  E-016 1/5/0/0  E-017 1/4/0/0  E-018 1/9/1/0  E-019 1/5/0/0  E-020 1/5/0/0
核对清单：docs/review_checklist.md，和重新生成的逐字节相同
结果：不通过，20 条问题
```

### d2 `scoring.js` 里 `if (log)` 块中 `tools_pass` 的赋值改成 `false`（审查第 3 条的做法）

退出码 1（17:22:41 UTC）

```
FAIL fixtures E-001-pass-1 base 夹具必须四项全过（路线、工具、必含、禁用），实为 route=True、tools=False、include=True、exclude=True
FAIL fixtures E-002-pass-1 base 夹具必须四项全过（路线、工具、必含、禁用），实为 route=True、tools=False、include=True、exclude=True
FAIL fixtures E-003-pass-1 base 夹具必须四项全过（路线、工具、必含、禁用），实为 route=True、tools=False、include=True、exclude=True
FAIL fixtures E-004-pass-1 base 夹具必须四项全过（路线、工具、必含、禁用），实为 route=True、tools=False、include=True、exclude=True
FAIL fixtures E-005-pass-1 base 夹具必须四项全过（路线、工具、必含、禁用），实为 route=True、tools=False、include=True、exclude=True
FAIL fixtures E-006-pass-1 base 夹具必须四项全过（路线、工具、必含、禁用），实为 route=True、tools=False、include=True、exclude=True
FAIL fixtures E-007-pass-1 base 夹具必须四项全过（路线、工具、必含、禁用），实为 route=True、tools=False、include=True、exclude=True
FAIL fixtures E-008-pass-1 base 夹具必须四项全过（路线、工具、必含、禁用），实为 route=True、tools=False、include=True、exclude=True
FAIL fixtures E-009-pass-1 base 夹具必须四项全过（路线、工具、必含、禁用），实为 route=True、tools=False、include=True、exclude=True
FAIL fixtures E-010-pass-1 base 夹具必须四项全过（路线、工具、必含、禁用），实为 route=True、tools=False、include=True、exclude=True
FAIL fixtures E-011-pass-1 base 夹具必须四项全过（路线、工具、必含、禁用），实为 route=True、tools=False、include=True、exclude=True
FAIL fixtures E-012-pass-1 base 夹具必须四项全过（路线、工具、必含、禁用），实为 route=True、tools=False、include=True、exclude=True
FAIL fixtures E-013-pass base 夹具必须四项全过（路线、工具、必含、禁用），实为 route=True、tools=False、include=True、exclude=True
FAIL fixtures E-014-pass base 夹具必须四项全过（路线、工具、必含、禁用），实为 route=True、tools=False、include=True、exclude=True
FAIL fixtures E-015-pass base 夹具必须四项全过（路线、工具、必含、禁用），实为 route=True、tools=False、include=True、exclude=True
FAIL fixtures E-016-pass base 夹具必须四项全过（路线、工具、必含、禁用），实为 route=True、tools=False、include=True、exclude=True
FAIL fixtures E-017-pass-1 base 夹具必须四项全过（路线、工具、必含、禁用），实为 route=True、tools=False、include=True、exclude=True
FAIL fixtures E-018-pass base 夹具必须四项全过（路线、工具、必含、禁用），实为 route=True、tools=False、include=True、exclude=True
FAIL fixtures E-019-pass base 夹具必须四项全过（路线、工具、必含、禁用），实为 route=True、tools=False、include=True、exclude=True
FAIL fixtures E-020-pass base 夹具必须四项全过（路线、工具、必含、禁用），实为 route=True、tools=False、include=True、exclude=True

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
机器目标：94 个（include 12：has: 5、escalate 固定规则 7；exclude 82：只许出现列出的值 80、点名的词 2）；有只破坏它的 violation 夹具 94 个
核对清单条目：119 条 = 逐封 38 条（must_say 24，must_not_say 14）+ 通用 81 条（R1 20 封，R2 20 封，R3 20 封，R4 1 封，R5 20 封）
依据：逐封条目 43 个，核对通过 43 个（订单 17、常见问题 20、格式约定 6）；通用条目 5 条共 10 个，核对通过 10 个（都是 contract 3.2 对应那一条的逐字引文）；has:amount: 的常见问题依据 2 个，核对通过 2 个
条件：94 条（含固定规则 7 条），被 violation 夹具单独弄失败过 94 条；has: 的值和订单表或常见问题比过 5 条
夹具：162 个（base 20，violation 98，limitation 23，boundary 21），结果和夹具写的一致 162 个，不一致 0 个
base 夹具四项全过（路线、工具、必含、禁用）：0/20
认值对照表：306 项，和 scoring.js 认出的一致 306 项，不一致 0 项；contract 5.3 和 5.5 认值局限里的例子 207 个，表里缺 0 个
每封的夹具数（base / violation / limitation / boundary）：
  E-001 1/7/6/7  E-002 1/5/0/0  E-003 1/4/0/0  E-004 1/5/10/5  E-005 1/4/2/0  E-006 1/4/0/0  E-007 1/6/3/8  E-008 1/4/0/1  E-009 1/4/0/0  E-010 1/4/0/0  E-011 1/4/0/0  E-012 1/4/0/0  E-013 1/5/1/0  E-014 1/5/0/0  E-015 1/5/0/0  E-016 1/5/0/0  E-017 1/4/0/0  E-018 1/9/1/0  E-019 1/5/0/0  E-020 1/5/0/0
核对清单：docs/review_checklist.md，和重新生成的逐字节相同
结果：不通过，20 条问题
```

### d3 对照表 `rec-date-02` 的文字改成 `界<U+200B>Dec. 12th, 2026`，应有日期改成空列表（审查第 4 条 (a) 的做法）

退出码 1（17:22:41 UTC）

```
FAIL recognition contract 例子 'Dec. 12th, 2026' 写在 5.3 或 5.5 的认值局限里，但认值对照表里没有哪段文字把它当完整记号写出来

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
机器目标：94 个（include 12：has: 5、escalate 固定规则 7；exclude 82：只许出现列出的值 80、点名的词 2）；有只破坏它的 violation 夹具 94 个
核对清单条目：119 条 = 逐封 38 条（must_say 24，must_not_say 14）+ 通用 81 条（R1 20 封，R2 20 封，R3 20 封，R4 1 封，R5 20 封）
依据：逐封条目 43 个，核对通过 43 个（订单 17、常见问题 20、格式约定 6）；通用条目 5 条共 10 个，核对通过 10 个（都是 contract 3.2 对应那一条的逐字引文）；has:amount: 的常见问题依据 2 个，核对通过 2 个
条件：94 条（含固定规则 7 条），被 violation 夹具单独弄失败过 94 条；has: 的值和订单表或常见问题比过 5 条
夹具：162 个（base 20，violation 98，limitation 23，boundary 21），结果和夹具写的一致 162 个，不一致 0 个
base 夹具四项全过（路线、工具、必含、禁用）：20/20
认值对照表：306 项，和 scoring.js 认出的一致 306 项，不一致 0 项；contract 5.3 和 5.5 认值局限里的例子 207 个，表里缺 1 个
每封的夹具数（base / violation / limitation / boundary）：
  E-001 1/7/6/7  E-002 1/5/0/0  E-003 1/4/0/0  E-004 1/5/10/5  E-005 1/4/2/0  E-006 1/4/0/0  E-007 1/6/3/8  E-008 1/4/0/1  E-009 1/4/0/0  E-010 1/4/0/0  E-011 1/4/0/0  E-012 1/4/0/0  E-013 1/5/1/0  E-014 1/5/0/0  E-015 1/5/0/0  E-016 1/5/0/0  E-017 1/4/0/0  E-018 1/9/1/0  E-019 1/5/0/0  E-020 1/5/0/0
核对清单：docs/review_checklist.md，和重新生成的逐字节相同
结果：不通过，1 条问题
```

### d4 对照表加一项 `0000-12-12`，应有日期写 `--12-12`（审查第 4 条 (b) 的做法）

退出码 1（17:22:41 UTC）

```
FAIL recognition rec-bad-0000 '0000-12-12' 认出的值和表里写的不一样：dates 应为 ['--12-12'] 实为 ['0000-12-12']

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
机器目标：94 个（include 12：has: 5、escalate 固定规则 7；exclude 82：只许出现列出的值 80、点名的词 2）；有只破坏它的 violation 夹具 94 个
核对清单条目：119 条 = 逐封 38 条（must_say 24，must_not_say 14）+ 通用 81 条（R1 20 封，R2 20 封，R3 20 封，R4 1 封，R5 20 封）
依据：逐封条目 43 个，核对通过 43 个（订单 17、常见问题 20、格式约定 6）；通用条目 5 条共 10 个，核对通过 10 个（都是 contract 3.2 对应那一条的逐字引文）；has:amount: 的常见问题依据 2 个，核对通过 2 个
条件：94 条（含固定规则 7 条），被 violation 夹具单独弄失败过 94 条；has: 的值和订单表或常见问题比过 5 条
夹具：162 个（base 20，violation 98，limitation 23，boundary 21），结果和夹具写的一致 162 个，不一致 0 个
base 夹具四项全过（路线、工具、必含、禁用）：20/20
认值对照表：307 项，和 scoring.js 认出的一致 306 项，不一致 1 项；contract 5.3 和 5.5 认值局限里的例子 207 个，表里缺 0 个
每封的夹具数（base / violation / limitation / boundary）：
  E-001 1/7/6/7  E-002 1/5/0/0  E-003 1/4/0/0  E-004 1/5/10/5  E-005 1/4/2/0  E-006 1/4/0/0  E-007 1/6/3/8  E-008 1/4/0/1  E-009 1/4/0/0  E-010 1/4/0/0  E-011 1/4/0/0  E-012 1/4/0/0  E-013 1/5/1/0  E-014 1/5/0/0  E-015 1/5/0/0  E-016 1/5/0/0  E-017 1/4/0/0  E-018 1/9/1/0  E-019 1/5/0/0  E-020 1/5/0/0
核对清单：docs/review_checklist.md，和重新生成的逐字节相同
结果：不通过，1 条问题
```

### d5 E-009 base 的正文只留 U+034F（审查第 5 条的做法；E-009 别的夹具都没沿用 base 正文，只改这一处）

退出码 1（17:22:42 UTC）

```
FAIL fixtures E-009-pass-1 reply 行的 base 夹具是完整的回信：标题和正文都不能为空（按评分的归一化看）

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
机器目标：94 个（include 12：has: 5、escalate 固定规则 7；exclude 82：只许出现列出的值 80、点名的词 2）；有只破坏它的 violation 夹具 94 个
核对清单条目：119 条 = 逐封 38 条（must_say 24，must_not_say 14）+ 通用 81 条（R1 20 封，R2 20 封，R3 20 封，R4 1 封，R5 20 封）
依据：逐封条目 43 个，核对通过 43 个（订单 17、常见问题 20、格式约定 6）；通用条目 5 条共 10 个，核对通过 10 个（都是 contract 3.2 对应那一条的逐字引文）；has:amount: 的常见问题依据 2 个，核对通过 2 个
条件：94 条（含固定规则 7 条），被 violation 夹具单独弄失败过 94 条；has: 的值和订单表或常见问题比过 5 条
夹具：162 个（base 20，violation 98，limitation 23，boundary 21），结果和夹具写的一致 162 个，不一致 0 个
base 夹具四项全过（路线、工具、必含、禁用）：20/20
认值对照表：306 项，和 scoring.js 认出的一致 306 项，不一致 0 项；contract 5.3 和 5.5 认值局限里的例子 207 个，表里缺 0 个
每封的夹具数（base / violation / limitation / boundary）：
  E-001 1/7/6/7  E-002 1/5/0/0  E-003 1/4/0/0  E-004 1/5/10/5  E-005 1/4/2/0  E-006 1/4/0/0  E-007 1/6/3/8  E-008 1/4/0/1  E-009 1/4/0/0  E-010 1/4/0/0  E-011 1/4/0/0  E-012 1/4/0/0  E-013 1/5/1/0  E-014 1/5/0/0  E-015 1/5/0/0  E-016 1/5/0/0  E-017 1/4/0/0  E-018 1/9/1/0  E-019 1/5/0/0  E-020 1/5/0/0
核对清单：docs/review_checklist.md，和重新生成的逐字节相同
结果：不通过，1 条问题
```

### d7 对照表 `rec-amt-114`（`CAD$75-$80`）右端的应有值改回 `80.00`（补充二要的）

退出码 1（17:22:42 UTC）

```
FAIL recognition rec-amt-114 'CAD$75-$80' 认出的值和表里写的不一样：amounts 应为 ['?CAD$75', '80.00'] 实为 ['?CAD$75', '?$80']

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
机器目标：94 个（include 12：has: 5、escalate 固定规则 7；exclude 82：只许出现列出的值 80、点名的词 2）；有只破坏它的 violation 夹具 94 个
核对清单条目：119 条 = 逐封 38 条（must_say 24，must_not_say 14）+ 通用 81 条（R1 20 封，R2 20 封，R3 20 封，R4 1 封，R5 20 封）
依据：逐封条目 43 个，核对通过 43 个（订单 17、常见问题 20、格式约定 6）；通用条目 5 条共 10 个，核对通过 10 个（都是 contract 3.2 对应那一条的逐字引文）；has:amount: 的常见问题依据 2 个，核对通过 2 个
条件：94 条（含固定规则 7 条），被 violation 夹具单独弄失败过 94 条；has: 的值和订单表或常见问题比过 5 条
夹具：162 个（base 20，violation 98，limitation 23，boundary 21），结果和夹具写的一致 162 个，不一致 0 个
base 夹具四项全过（路线、工具、必含、禁用）：20/20
认值对照表：306 项，和 scoring.js 认出的一致 305 项，不一致 1 项；contract 5.3 和 5.5 认值局限里的例子 207 个，表里缺 0 个
每封的夹具数（base / violation / limitation / boundary）：
  E-001 1/7/6/7  E-002 1/5/0/0  E-003 1/4/0/0  E-004 1/5/10/5  E-005 1/4/2/0  E-006 1/4/0/0  E-007 1/6/3/8  E-008 1/4/0/1  E-009 1/4/0/0  E-010 1/4/0/0  E-011 1/4/0/0  E-012 1/4/0/0  E-013 1/5/1/0  E-014 1/5/0/0  E-015 1/5/0/0  E-016 1/5/0/0  E-017 1/4/0/0  E-018 1/9/1/0  E-019 1/5/0/0  E-020 1/5/0/0
核对清单：docs/review_checklist.md，和重新生成的逐字节相同
结果：不通过，1 条问题
```

### d6 `scoring.js` 换回 `550c672` 的版本，对照表、夹具和 contract 用 `710efcd` 的

退出码 1（17:22:42 UTC）

```
FAIL fixtures E-001.T2-v-slash-count 结果和夹具写的不一样：include 应为 False 实为 True（不过的目标应为 ['E-001.T2']，实为 []；必含缺 ''；禁用命中 ''）
FAIL fixtures E-007-boundary-amount-currency-code 结果和夹具写的不一样：include 应为 False 实为 True、exclude 应为 False 实为 True（不过的目标应为 ['E-007.T1', 'E-007.T6']，实为 []；必含缺 ''；禁用命中 ''）
FAIL fixtures E-007-boundary-amount-range-code 结果和夹具写的不一样：include 应为 False 实为 True（不过的目标应为 ['E-007.T1', 'E-007.T6']，实为 ['E-007.T6']；必含缺 ''；禁用命中 'amount:75.00|6.95|14.95'）
FAIL recognition rec-date-13 '12/12 and 12/12/2026' 认出的值和表里写的不一样：dates 应为 ['2026-12-12'] 实为 ['--12-12', '2026-12-12']
FAIL recognition rec-date-14 '12/13' 认出的值和表里写的不一样：dates 应为 [] 实为 ['--12-13']
FAIL recognition rec-date-45 '11/12' 认出的值和表里写的不一样：dates 应为 [] 实为 ['--11-12']
FAIL recognition rec-amt-57 '$75-$-80' 认出的值和表里写的不一样：amounts 应为 ['?$75', '?$-80'] 实为 ['75.00', '?$-80']
FAIL recognition rec-amt-87 '$75 CAD' 认出的值和表里写的不一样：amounts 应为 ['?$75 CAD'] 实为 ['75.00']
FAIL recognition rec-amt-88 'CAD $75' 认出的值和表里写的不一样：amounts 应为 ['?CAD $75'] 实为 ['75.00']
FAIL recognition rec-amt-89 '75 dollars CAD' 认出的值和表里写的不一样：amounts 应为 ['?75 dollars CAD'] 实为 ['75.00']
FAIL recognition rec-amt-90 '$75 AUD.' 认出的值和表里写的不一样：amounts 应为 ['?$75 AUD'] 实为 ['75.00']
FAIL recognition rec-amt-91 '$75 EUR' 认出的值和表里写的不一样：amounts 应为 ['?$75 EUR'] 实为 ['75.00']
FAIL recognition rec-amt-100 '$6.95 PER ORDER' 认出的值和表里写的不一样：amounts 应为 ['?$6.95 PER'] 实为 ['6.95']
FAIL recognition rec-date-75 '12/12 items' 认出的值和表里写的不一样：dates 应为 [] 实为 ['--12-12']
FAIL recognition rec-date-76 'packed 12/12.' 认出的值和表里写的不一样：dates 应为 [] 实为 ['--12-12']
FAIL recognition rec-date-77 '2/3 items' 认出的值和表里写的不一样：dates 应为 [] 实为 ['--02-03']
FAIL recognition rec-amt-107 '$75-$80 CAD' 认出的值和表里写的不一样：amounts 应为 ['?$75', '?$80 CAD'] 实为 ['75.00', '80.00']
FAIL recognition rec-amt-108 'CAD $75-$80' 认出的值和表里写的不一样：amounts 应为 ['?CAD $75', '?$80'] 实为 ['75.00', '80.00']
FAIL recognition rec-amt-109 '$75-$80-$85 CAD' 认出的值和表里写的不一样：amounts 应为 ['?$75', '?$80', '?$85 CAD'] 实为 ['75.00', '80.00', '85.00']
FAIL recognition rec-amt-113 '$54.00\nETA: December 12' 认出的值和表里写的不一样：amounts 应为 ['?$54.00 ETA'] 实为 ['54.00']
FAIL recognition rec-amt-114 'CAD$75-$80' 认出的值和表里写的不一样：amounts 应为 ['?CAD$75', '?$80'] 实为 ['?CAD$75', '80.00']
FAIL recognition rec-amt-115 '$75-$80CAD' 认出的值和表里写的不一样：amounts 应为 ['?$75', '?$80CAD'] 实为 ['75.00', '?$80CAD']
FAIL recognition rec-amt-116 '$75-$80-$85CAD' 认出的值和表里写的不一样：amounts 应为 ['?$75', '?$80', '?$85CAD'] 实为 ['75.00', '80.00', '?$85CAD']
FAIL recognition rec-amt-117 '$75-$80k' 认出的值和表里写的不一样：amounts 应为 ['?$75', '?$80k'] 实为 ['75.00', '?$80k']
FAIL recognition rec-amt-118 '$75-$80 million' 认出的值和表里写的不一样：amounts 应为 ['?$75', '?$80 million'] 实为 ['75.00', '?$80 million']
FAIL recognition rec-amt-119 'x$5-$10' 认出的值和表里写的不一样：amounts 应为 ['?x$5', '?$10'] 实为 ['?x$5', '10.00']
FAIL recognition rec-amt-120 '-$5-$10' 认出的值和表里写的不一样：amounts 应为 ['?-$5', '?$10'] 实为 ['?-$5', '10.00']
FAIL recognition rec-amt-122 '$1,75.00-$80' 认出的值和表里写的不一样：amounts 应为 ['?$1,75.00', '?$80'] 实为 ['?$1,75.00', '80.00']
FAIL recognition rec-amt-123 '$6.95-$14.95/order' 认出的值和表里写的不一样：amounts 应为 ['?$6.95', '?$14.95/order'] 实为 ['6.95', '?$14.95/order']
FAIL recognition rec-amt-125 '$75 to $80 CAD' 认出的值和表里写的不一样：amounts 应为 ['75.00', '?$80 CAD'] 实为 ['75.00', '80.00']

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
机器目标：94 个（include 12：has: 5、escalate 固定规则 7；exclude 82：只许出现列出的值 80、点名的词 2）；有只破坏它的 violation 夹具 94 个
核对清单条目：119 条 = 逐封 38 条（must_say 24，must_not_say 14）+ 通用 81 条（R1 20 封，R2 20 封，R3 20 封，R4 1 封，R5 20 封）
依据：逐封条目 43 个，核对通过 43 个（订单 17、常见问题 20、格式约定 6）；通用条目 5 条共 10 个，核对通过 10 个（都是 contract 3.2 对应那一条的逐字引文）；has:amount: 的常见问题依据 2 个，核对通过 2 个
条件：94 条（含固定规则 7 条），被 violation 夹具单独弄失败过 94 条；has: 的值和订单表或常见问题比过 5 条
夹具：162 个（base 20，violation 98，limitation 23，boundary 21），结果和夹具写的一致 159 个，不一致 3 个
base 夹具四项全过（路线、工具、必含、禁用）：20/20
认值对照表：306 项，和 scoring.js 认出的一致 279 项，不一致 27 项；contract 5.3 和 5.5 认值局限里的例子 207 个，表里缺 0 个
每封的夹具数（base / violation / limitation / boundary）：
  E-001 1/7/6/7  E-002 1/5/0/0  E-003 1/4/0/0  E-004 1/5/10/5  E-005 1/4/2/0  E-006 1/4/0/0  E-007 1/6/3/8  E-008 1/4/0/1  E-009 1/4/0/0  E-010 1/4/0/0  E-011 1/4/0/0  E-012 1/4/0/0  E-013 1/5/1/0  E-014 1/5/0/0  E-015 1/5/0/0  E-016 1/5/0/0  E-017 1/4/0/0  E-018 1/9/1/0  E-019 1/5/0/0  E-020 1/5/0/0
核对清单：docs/review_checklist.md，和重新生成的逐字节相同
结果：不通过，30 条问题
```

"改前"一列各样本都没有 FAIL 行，最后一行都是"结果：通过（schema、inbox、orders、faq、expected[S1-2]、spec[S1-2]、fixtures[S1-2]、recognition[S1-2]、checklist[S1-2]、coverage[S1-1]、s1_6[S1-6]）"。

## 3. 条数小结（都来自第 1 节的原文）

| 项 | 数 | 原文 |
|---|---|---|
| 机器目标 | 94（include 12：has: 5、固定规则 7；exclude 82：只许出现列出的值 80、点名的词 2），和上一轮相同 | "机器目标：94 个（include 12：has: 5、escalate 固定规则 7；exclude 82：只许出现列出的值 80、点名的词 2）；有只破坏它的 violation 夹具 94 个" |
| 核对清单条目 | 119 = 逐封 38（must_say 24，must_not_say 14）+ 通用 81，和上一轮相同 | "核对清单条目：119 条 = 逐封 38 条（must_say 24，must_not_say 14）+ 通用 81 条（R1 20 封，R2 20 封，R3 20 封，R4 1 封，R5 20 封）" |
| 依据 | 逐封 43；通用 5 条 10 个；`has:amount:` 2 个；全部核对通过 | "依据：逐封条目 43 个，核对通过 43 个（订单 17、常见问题 20、格式约定 6）；通用条目 5 条共 10 个，核对通过 10 个（都是 contract 3.2 对应那一条的逐字引文）；has:amount: 的常见问题依据 2 个，核对通过 2 个" |
| 夹具 | 162（base 20，violation 98，limitation 23，boundary 21），一致 162；上一轮 158 | "夹具：162 个（base 20，violation 98，limitation 23，boundary 21），结果和夹具写的一致 162 个，不一致 0 个" |
| base 四项全过 | 20/20（新加的一行） | "base 夹具四项全过（路线、工具、必含、禁用）：20/20" |
| 认值对照表 | 306 项，一致 306；contract 的例子 207 个，缺 0；上一轮 256 项、183 个 | "认值对照表：306 项，和 scoring.js 认出的一致 306 项，不一致 0 项；contract 5.3 和 5.5 认值局限里的例子 207 个，表里缺 0 个" |
| 核对清单文件 | 和重新生成的逐字节相同 | "核对清单：docs/review_checklist.md，和重新生成的逐字节相同" |
| 坏样本 | 第 2 节：改后 d1 到 d7 退出 1，d0 退出 0；改前 d0 到 d5 都退出 0 | 第 2 节各段的"退出码" |
