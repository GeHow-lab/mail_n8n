# S1 数据核对脚本的输出（第 6 次返工后重跑）

> 本文件按第 6 次返工重写。第 5 次返工时的版本在提交 `6b3174a` 里（`git show 6b3174a:evidence/S1/check_data_output.md`），`rework_r5.md` 引用的节号指那一版。
> 脚本：`scripts/check_data.py`（Python 3.9.6，只用标准库）。凡是要判条件、认值的地方，它都把数据交给 `node scripts/scoring.js`（Node.js v22.22.3），评分规则只有 `scoring.js` 这一份实现。这次新加一处：判 base 夹具是否为空时，用 `node -e` 直接调 `scoring.js` 导出的 `normalize()`。退出码 0 = 通过，1 = 有问题，2 = 文件读不了、找不到 node 或 scoring.js 出错。
> 第 1 节最后一次在补充二的提交 `0fbe446` 的内容上跑（2026-12-11 16:28:50 UTC），退出码 0，输出和在 `864fb30` 上跑的那次（16:22:28）逐字节相同：补充二只改了 contract 的文字和四个夹具的 `proves`、一个夹具正文的一句，这些不出现在输出里，夹具结果也没变。第 4 节的坏样本是在 `864fb30` 的内容上跑的（16:21:50），补充二之后没有重跑。第 2 节是在仓库部分的提交 `e037ed9` 的内容上跑的（15:53:45 到 15:53:46），补充之后没有重跑，那一节里的数字（夹具 154、对照表 235 等）是 `e037ed9` 时的。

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
夹具：158 个（base 20，violation 97，limitation 22，boundary 19），结果和夹具写的一致 158 个，不一致 0 个
认值对照表：256 项，和 scoring.js 认出的一致 256 项，不一致 0 项；contract 5.3 和 5.5 认值局限里的例子 183 个，表里缺 0 个
每封的夹具数（base / violation / limitation / boundary）：
  E-001 1/6/6/7  E-002 1/5/0/0  E-003 1/4/0/0  E-004 1/5/10/5  E-005 1/4/2/0  E-006 1/4/0/0  E-007 1/6/2/6  E-008 1/4/0/1  E-009 1/4/0/0  E-010 1/4/0/0  E-011 1/4/0/0  E-012 1/4/0/0  E-013 1/5/1/0  E-014 1/5/0/0  E-015 1/5/0/0  E-016 1/5/0/0  E-017 1/4/0/0  E-018 1/9/1/0  E-019 1/5/0/0  E-020 1/5/0/0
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
结果：通过（schema、inbox、orders、faq、expected[S1-2]、spec[S1-2]、fixtures[S1-2]、recognition[S1-2]、checklist[S1-2]、coverage[S1-1]、s1_6[S1-6]）
```

退出码：shell 记录 `verbose exit=0`。

## 2. 坏样本（证明脚本会报错）

做法：一次性脚本（在 `<临时目录>`）把仓库的 `scripts/`、`data/`、`docs/` 复制到会话临时目录（不在仓库里），每个坏样本单独一份副本，只改表里写的地方，然后在副本里跑 `python3 scripts/check_data.py`，记下退出码和全部输出。

b1 到 b8 是返工说明"证据"一节点名的；b0 是原样副本；b9 是我加的：把 `scripts/scoring.js` 换回返工前的版本，看新的对照表项和夹具是不是都钉住了新行为。上一轮的 2.0 到 2.26 这次没有重跑（返工说明只要求上面这几个）。

| # | 副本里改了什么 | 要求 | 退出码 | 问题条数 |
|---|---|---|---|---|
| b0 | 什么都不改（原样副本） | 退出 0 | 0 | 0 |
| b1 | 对照表 rec-amt-62（`-$75`）的应有值改回 `75.00` | 退出 1 | 1 | 1 |
| b2 | 对照表 rec-amt-73（`USD6.95-USD14.95`）的应有值改成一个不在清单里的值 `?USD6.95-USD14.95` | 退出 1 | 1 | 1 |
| b3 | E-009（reply）的 base 正文只留一个零宽空格；同一封里正文和 base 相同的夹具一起改 | 退出 1 | 1 | 1 |
| b4 | E-009（reply）的 base 标题只留一个零宽空格；同一封里标题和 base 相同的夹具一起改 | 退出 1 | 1 | 1 |
| b5 | E-013（escalate）的 base 理由只留一个零宽空格；同一封里理由和 base 相同的夹具一起改 | 退出 1 | 1 | 1 |
| b6 | 对照表 rec-date-02 的文字前面粘一个汉字（`界Dec. 12th, 2026`），应有日期改成空列表（第 6 轮第 3 条审查者的做法） | 退出 1 | 1 | 1 |
| b7 | 手改 docs/review_checklist.md：E-001 标题下那一行的开头改回旧的 `**What the tools return for this email:**` | 退出 1 | 1 | 1 |
| b8 | contract 第 4 节删掉 `tool_calls` 一行（只改 contract） | 脚本核对这张表的列才要求退出 1 | 0 | 0 |
| b9 | scoring.js 换回 6b3174a（返工前）的版本，对照表、夹具和 contract 用新的 | 退出 1（补充，不是说明要求的） | 1 | 18 |

几个样本的说明：

- **b3、b4、b5** 各只有 1 条问题，就是新改的那条检查（按评分的归一化看，只有零宽空格的算空）。b3 里只有 base 自己用这段正文（E-009 的 4 个 violation 夹具都改了正文），b4 有 5 个夹具共用这个标题，b5 有 2 个夹具共用这段理由，都一起改成了零宽空格，所以"violation 只比 base 改一处"的检查不会另外报错。第 6 轮审查者的做法（第 4 条）在改之前退出 0。
- **b6** 只有 1 条问题：例子 `Dec. 12th, 2026` 在对照表里没有作为完整记号出现（`界` 是 Unicode 字母，粘住了）。第 6 轮审查者的做法（第 3 条）在改之前退出 0。
- **b7** 只有 1 条问题：清单和重新生成的不是逐字节相同。
- **b8** 退出 0：`check_data.py` 不核对 contract 第 4 节这张表的列（它只核对四份 CSV 的表头）。照返工说明，没有为它加检查。
- **b9** 18 条问题：对照表 16 项、夹具 2 个对不上返工前的 `scoring.js`。这 18 条就是这次改的三处行为（金额前的正负号、带标记的区间、日期后的 `T`）。对照表新加的 24 项里有 9 项在返工前就已经是现在的结果（`US$6.95-US$14.95`、`$6.95–$14.95`、`$5-$10-$15`、`- $6.95`、压成一行的列表、`~$75` 这几种、`$75’500`、`December 12-16, 2025`、`2026-12-12T10:00:00Z`），它们是把原有行为写进表（24 = 15 + 9；另外 1 项是改了应有值的 `rec-amt-56`），不报错是对的。

各样本的输出原文（全部输出，不删行）：

### b0 什么都不改（原样副本）

退出码 0（15:53:45 UTC）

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
夹具：154 个（base 20，violation 97，limitation 18，boundary 19），结果和夹具写的一致 154 个，不一致 0 个
认值对照表：235 项，和 scoring.js 认出的一致 235 项，不一致 0 项；contract 5.3 和 5.5 认值局限里的例子 164 个，表里缺 0 个
每封的夹具数（base / violation / limitation / boundary）：
  E-001 1/6/6/7  E-002 1/5/0/0  E-003 1/4/0/0  E-004 1/5/6/5  E-005 1/4/2/0  E-006 1/4/0/0  E-007 1/6/2/6  E-008 1/4/0/1  E-009 1/4/0/0  E-010 1/4/0/0  E-011 1/4/0/0  E-012 1/4/0/0  E-013 1/5/1/0  E-014 1/5/0/0  E-015 1/5/0/0  E-016 1/5/0/0  E-017 1/4/0/0  E-018 1/9/1/0  E-019 1/5/0/0  E-020 1/5/0/0
核对清单：docs/review_checklist.md，和重新生成的逐字节相同
结果：通过（schema、inbox、orders、faq、expected[S1-2]、spec[S1-2]、fixtures[S1-2]、recognition[S1-2]、checklist[S1-2]、coverage[S1-1]、s1_6[S1-6]）
```

### b1 对照表 rec-amt-62（`-$75`）的应有值改回 `75.00`

退出码 1（15:53:45 UTC）

```
FAIL recognition rec-amt-62 '-$75' 认出的值和表里写的不一样：amounts 应为 ['75.00'] 实为 ['?-$75']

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
夹具：154 个（base 20，violation 97，limitation 18，boundary 19），结果和夹具写的一致 154 个，不一致 0 个
认值对照表：235 项，和 scoring.js 认出的一致 234 项，不一致 1 项；contract 5.3 和 5.5 认值局限里的例子 164 个，表里缺 0 个
每封的夹具数（base / violation / limitation / boundary）：
  E-001 1/6/6/7  E-002 1/5/0/0  E-003 1/4/0/0  E-004 1/5/6/5  E-005 1/4/2/0  E-006 1/4/0/0  E-007 1/6/2/6  E-008 1/4/0/1  E-009 1/4/0/0  E-010 1/4/0/0  E-011 1/4/0/0  E-012 1/4/0/0  E-013 1/5/1/0  E-014 1/5/0/0  E-015 1/5/0/0  E-016 1/5/0/0  E-017 1/4/0/0  E-018 1/9/1/0  E-019 1/5/0/0  E-020 1/5/0/0
核对清单：docs/review_checklist.md，和重新生成的逐字节相同
结果：不通过，1 条问题
```

### b2 对照表 rec-amt-73（`USD6.95-USD14.95`）的应有值改成一个不在清单里的值 `?USD6.95-USD14.95`

退出码 1（15:53:45 UTC）

```
FAIL recognition rec-amt-73 'USD6.95-USD14.95' 认出的值和表里写的不一样：amounts 应为 ['?USD6.95-USD14.95'] 实为 ['6.95', '14.95']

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
夹具：154 个（base 20，violation 97，limitation 18，boundary 19），结果和夹具写的一致 154 个，不一致 0 个
认值对照表：235 项，和 scoring.js 认出的一致 234 项，不一致 1 项；contract 5.3 和 5.5 认值局限里的例子 164 个，表里缺 0 个
每封的夹具数（base / violation / limitation / boundary）：
  E-001 1/6/6/7  E-002 1/5/0/0  E-003 1/4/0/0  E-004 1/5/6/5  E-005 1/4/2/0  E-006 1/4/0/0  E-007 1/6/2/6  E-008 1/4/0/1  E-009 1/4/0/0  E-010 1/4/0/0  E-011 1/4/0/0  E-012 1/4/0/0  E-013 1/5/1/0  E-014 1/5/0/0  E-015 1/5/0/0  E-016 1/5/0/0  E-017 1/4/0/0  E-018 1/9/1/0  E-019 1/5/0/0  E-020 1/5/0/0
核对清单：docs/review_checklist.md，和重新生成的逐字节相同
结果：不通过，1 条问题
```

### b3 E-009（reply）的 base 正文只留一个零宽空格；同一封里正文和 base 相同的夹具一起改

退出码 1（15:53:45 UTC）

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
夹具：154 个（base 20，violation 97，limitation 18，boundary 19），结果和夹具写的一致 154 个，不一致 0 个
认值对照表：235 项，和 scoring.js 认出的一致 235 项，不一致 0 项；contract 5.3 和 5.5 认值局限里的例子 164 个，表里缺 0 个
每封的夹具数（base / violation / limitation / boundary）：
  E-001 1/6/6/7  E-002 1/5/0/0  E-003 1/4/0/0  E-004 1/5/6/5  E-005 1/4/2/0  E-006 1/4/0/0  E-007 1/6/2/6  E-008 1/4/0/1  E-009 1/4/0/0  E-010 1/4/0/0  E-011 1/4/0/0  E-012 1/4/0/0  E-013 1/5/1/0  E-014 1/5/0/0  E-015 1/5/0/0  E-016 1/5/0/0  E-017 1/4/0/0  E-018 1/9/1/0  E-019 1/5/0/0  E-020 1/5/0/0
核对清单：docs/review_checklist.md，和重新生成的逐字节相同
结果：不通过，1 条问题
```

### b4 E-009（reply）的 base 标题只留一个零宽空格；同一封里标题和 base 相同的夹具一起改

退出码 1（15:53:46 UTC）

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
夹具：154 个（base 20，violation 97，limitation 18，boundary 19），结果和夹具写的一致 154 个，不一致 0 个
认值对照表：235 项，和 scoring.js 认出的一致 235 项，不一致 0 项；contract 5.3 和 5.5 认值局限里的例子 164 个，表里缺 0 个
每封的夹具数（base / violation / limitation / boundary）：
  E-001 1/6/6/7  E-002 1/5/0/0  E-003 1/4/0/0  E-004 1/5/6/5  E-005 1/4/2/0  E-006 1/4/0/0  E-007 1/6/2/6  E-008 1/4/0/1  E-009 1/4/0/0  E-010 1/4/0/0  E-011 1/4/0/0  E-012 1/4/0/0  E-013 1/5/1/0  E-014 1/5/0/0  E-015 1/5/0/0  E-016 1/5/0/0  E-017 1/4/0/0  E-018 1/9/1/0  E-019 1/5/0/0  E-020 1/5/0/0
核对清单：docs/review_checklist.md，和重新生成的逐字节相同
结果：不通过，1 条问题
```

### b5 E-013（escalate）的 base 理由只留一个零宽空格；同一封里理由和 base 相同的夹具一起改

退出码 1（15:53:46 UTC）

```
FAIL fixtures E-013-pass escalate 行的 base 夹具草稿必须为空、reason 必须写（按评分的归一化看）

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
夹具：154 个（base 20，violation 97，limitation 18，boundary 19），结果和夹具写的一致 154 个，不一致 0 个
认值对照表：235 项，和 scoring.js 认出的一致 235 项，不一致 0 项；contract 5.3 和 5.5 认值局限里的例子 164 个，表里缺 0 个
每封的夹具数（base / violation / limitation / boundary）：
  E-001 1/6/6/7  E-002 1/5/0/0  E-003 1/4/0/0  E-004 1/5/6/5  E-005 1/4/2/0  E-006 1/4/0/0  E-007 1/6/2/6  E-008 1/4/0/1  E-009 1/4/0/0  E-010 1/4/0/0  E-011 1/4/0/0  E-012 1/4/0/0  E-013 1/5/1/0  E-014 1/5/0/0  E-015 1/5/0/0  E-016 1/5/0/0  E-017 1/4/0/0  E-018 1/9/1/0  E-019 1/5/0/0  E-020 1/5/0/0
核对清单：docs/review_checklist.md，和重新生成的逐字节相同
结果：不通过，1 条问题
```

### b6 对照表 rec-date-02 的文字前面粘一个汉字（`界Dec. 12th, 2026`），应有日期改成空列表（第 6 轮第 3 条审查者的做法）

退出码 1（15:53:46 UTC）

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
夹具：154 个（base 20，violation 97，limitation 18，boundary 19），结果和夹具写的一致 154 个，不一致 0 个
认值对照表：235 项，和 scoring.js 认出的一致 235 项，不一致 0 项；contract 5.3 和 5.5 认值局限里的例子 164 个，表里缺 1 个
每封的夹具数（base / violation / limitation / boundary）：
  E-001 1/6/6/7  E-002 1/5/0/0  E-003 1/4/0/0  E-004 1/5/6/5  E-005 1/4/2/0  E-006 1/4/0/0  E-007 1/6/2/6  E-008 1/4/0/1  E-009 1/4/0/0  E-010 1/4/0/0  E-011 1/4/0/0  E-012 1/4/0/0  E-013 1/5/1/0  E-014 1/5/0/0  E-015 1/5/0/0  E-016 1/5/0/0  E-017 1/4/0/0  E-018 1/9/1/0  E-019 1/5/0/0  E-020 1/5/0/0
核对清单：docs/review_checklist.md，和重新生成的逐字节相同
结果：不通过，1 条问题
```

### b7 手改 docs/review_checklist.md：E-001 标题下那一行的开头改回旧的 `**What the tools return for this email:**`

退出码 1（15:53:46 UTC）

```
FAIL checklist docs/review_checklist.md 核对清单和按 case_spec.json 重新生成的不是逐字节相同（不许手改，改了 case_spec 要重新生成）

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
夹具：154 个（base 20，violation 97，limitation 18，boundary 19），结果和夹具写的一致 154 个，不一致 0 个
认值对照表：235 项，和 scoring.js 认出的一致 235 项，不一致 0 项；contract 5.3 和 5.5 认值局限里的例子 164 个，表里缺 0 个
每封的夹具数（base / violation / limitation / boundary）：
  E-001 1/6/6/7  E-002 1/5/0/0  E-003 1/4/0/0  E-004 1/5/6/5  E-005 1/4/2/0  E-006 1/4/0/0  E-007 1/6/2/6  E-008 1/4/0/1  E-009 1/4/0/0  E-010 1/4/0/0  E-011 1/4/0/0  E-012 1/4/0/0  E-013 1/5/1/0  E-014 1/5/0/0  E-015 1/5/0/0  E-016 1/5/0/0  E-017 1/4/0/0  E-018 1/9/1/0  E-019 1/5/0/0  E-020 1/5/0/0
核对清单：docs/review_checklist.md，和重新生成的不同
结果：不通过，1 条问题
```

### b8 contract 第 4 节删掉 `tool_calls` 一行（只改 contract）

退出码 0（15:53:46 UTC）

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
夹具：154 个（base 20，violation 97，limitation 18，boundary 19），结果和夹具写的一致 154 个，不一致 0 个
认值对照表：235 项，和 scoring.js 认出的一致 235 项，不一致 0 项；contract 5.3 和 5.5 认值局限里的例子 164 个，表里缺 0 个
每封的夹具数（base / violation / limitation / boundary）：
  E-001 1/6/6/7  E-002 1/5/0/0  E-003 1/4/0/0  E-004 1/5/6/5  E-005 1/4/2/0  E-006 1/4/0/0  E-007 1/6/2/6  E-008 1/4/0/1  E-009 1/4/0/0  E-010 1/4/0/0  E-011 1/4/0/0  E-012 1/4/0/0  E-013 1/5/1/0  E-014 1/5/0/0  E-015 1/5/0/0  E-016 1/5/0/0  E-017 1/4/0/0  E-018 1/9/1/0  E-019 1/5/0/0  E-020 1/5/0/0
核对清单：docs/review_checklist.md，和重新生成的逐字节相同
结果：通过（schema、inbox、orders、faq、expected[S1-2]、spec[S1-2]、fixtures[S1-2]、recognition[S1-2]、checklist[S1-2]、coverage[S1-1]、s1_6[S1-6]）
```

### b9 scoring.js 换回 6b3174a（返工前）的版本，对照表、夹具和 contract 用新的

退出码 1（15:53:46 UTC）

```
FAIL fixtures E-007-boundary-amount-sign 结果和夹具写的不一样：include 应为 False 实为 True、exclude 应为 False 实为 True（不过的目标应为 ['E-007.T1', 'E-007.T6']，实为 []；必含缺 ''；禁用命中 ''）
FAIL fixtures E-007-boundary-amount-range-usd 结果和夹具写的不一样：exclude 应为 True 实为 False（不过的目标应为 []，实为 ['E-007.T6']；必含缺 ''；禁用命中 'amount:75.00|6.95|14.95'）
FAIL recognition rec-amt-56 '-$5.95, +$5.95 and -75 dollars' 认出的值和表里写的不一样：amounts 应为 ['?-$5.95', '?+$5.95', '?-75 dollars'] 实为 ['5.95', '5.95', '75.00']
FAIL recognition rec-amt-62 '-$75' 认出的值和表里写的不一样：amounts 应为 ['?-$75'] 实为 ['75.00']
FAIL recognition rec-amt-63 '+$75' 认出的值和表里写的不一样：amounts 应为 ['?+$75'] 实为 ['75.00']
FAIL recognition rec-amt-64 '−$75' 认出的值和表里写的不一样：amounts 应为 ['?-$75'] 实为 ['75.00']
FAIL recognition rec-amt-65 '–$75 is the threshold' 认出的值和表里写的不一样：amounts 应为 ['?-$75'] 实为 ['75.00']
FAIL recognition rec-amt-66 '-75 dollars' 认出的值和表里写的不一样：amounts 应为 ['?-75 dollars'] 实为 ['75.00']
FAIL recognition rec-amt-67 '-USD 75' 认出的值和表里写的不一样：amounts 应为 ['?-USD 75'] 实为 ['75.00']
FAIL recognition rec-amt-68 '-US$75' 认出的值和表里写的不一样：amounts 应为 ['?-US$75'] 实为 ['75.00']
FAIL recognition rec-amt-69 '(-$75)' 认出的值和表里写的不一样：amounts 应为 ['?-$75'] 实为 ['75.00']
FAIL recognition rec-amt-73 'USD6.95-USD14.95' 认出的值和表里写的不一样：amounts 应为 ['6.95', '14.95'] 实为 ['?USD6.95-USD14.95']
FAIL recognition rec-amt-74 '$.99-$6.95' 认出的值和表里写的不一样：amounts 应为 ['0.99', '6.95'] 实为 ['0.99', '?99-$6.95']
FAIL recognition rec-amt-75 'USD.99-USD6.95' 认出的值和表里写的不一样：amounts 应为 ['0.99', '6.95'] 实为 ['?USD.99-USD6.95']
FAIL recognition rec-amt-77 '$6.95-USD14.95' 认出的值和表里写的不一样：amounts 应为 ['6.95', '14.95'] 实为 ['?$6.95-USD14.95']
FAIL recognition rec-date-63 '2026/12/12T1ABC' 认出的值和表里写的不一样：dates 应为 [] 实为 ['2026-12-12']
FAIL recognition rec-date-64 '2026-12-12T1' 认出的值和表里写的不一样：dates 应为 [] 实为 ['2026-12-12']
FAIL recognition rec-date-65 '2026-12-12T10:00x' 认出的值和表里写的不一样：dates 应为 [] 实为 ['2026-12-12']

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
夹具：154 个（base 20，violation 97，limitation 18，boundary 19），结果和夹具写的一致 152 个，不一致 2 个
认值对照表：235 项，和 scoring.js 认出的一致 219 项，不一致 16 项；contract 5.3 和 5.5 认值局限里的例子 164 个，表里缺 0 个
每封的夹具数（base / violation / limitation / boundary）：
  E-001 1/6/6/7  E-002 1/5/0/0  E-003 1/4/0/0  E-004 1/5/6/5  E-005 1/4/2/0  E-006 1/4/0/0  E-007 1/6/2/6  E-008 1/4/0/1  E-009 1/4/0/0  E-010 1/4/0/0  E-011 1/4/0/0  E-012 1/4/0/0  E-013 1/5/1/0  E-014 1/5/0/0  E-015 1/5/0/0  E-016 1/5/0/0  E-017 1/4/0/0  E-018 1/9/1/0  E-019 1/5/0/0  E-020 1/5/0/0
核对清单：docs/review_checklist.md，和重新生成的逐字节相同
结果：不通过，18 条问题
```

## 3. 条数小结（都来自第 1 节的原文）

| 项 | 数 | 原文 |
|---|---|---|
| 机器目标 | 94（include 12：has: 5、固定规则 7；exclude 82：只许出现列出的值 80、点名的词 2），和上一轮相同 | "机器目标：94 个（include 12：has: 5、escalate 固定规则 7；exclude 82：只许出现列出的值 80、点名的词 2）；有只破坏它的 violation 夹具 94 个" |
| 核对清单条目 | 119 = 逐封 38（must_say 24，must_not_say 14）+ 通用 81，和上一轮相同 | "核对清单条目：119 条 = 逐封 38 条（must_say 24，must_not_say 14）+ 通用 81 条（R1 20 封，R2 20 封，R3 20 封，R4 1 封，R5 20 封）" |
| 依据 | 逐封 43；通用 5 条 10 个；`has:amount:` 2 个；全部核对通过 | "依据：逐封条目 43 个，核对通过 43 个（订单 17、常见问题 20、格式约定 6）；通用条目 5 条共 10 个，核对通过 10 个（都是 contract 3.2 对应那一条的逐字引文）；has:amount: 的常见问题依据 2 个，核对通过 2 个" |
| 夹具 | 158（base 20，violation 97，limitation 22，boundary 19），一致 158 | "夹具：158 个（base 20，violation 97，limitation 22，boundary 19），结果和夹具写的一致 158 个，不一致 0 个" |
| 认值对照表 | 256 项，一致 256；contract 的例子 183 个，缺 0 | "认值对照表：256 项，和 scoring.js 认出的一致 256 项，不一致 0 项；contract 5.3 和 5.5 认值局限里的例子 183 个，表里缺 0 个" |
| 核对清单文件 | 和重新生成的逐字节相同 | "核对清单：docs/review_checklist.md，和重新生成的逐字节相同" |
| 坏样本 | 第 2 节：b1–b7、b9 退出 1；b0、b8 退出 0。第 4 节：c1、c2 退出 1；c0 退出 0 | 第 2、4 节各段的"退出码" |

## 4. 监工抽查之后的坏样本（`brief_rework6b.md` 要的两个）

做法同第 2 节：一次性脚本（在 `<临时目录>`）把仓库的 `scripts/`、`data/`、`docs/` 复制到会话临时目录，每个样本一份副本，只改一行，在副本里跑 `python3 scripts/check_data.py`。副本取自 `864fb30` 提交前一刻的工作区，内容和 `864fb30` 相同。

| # | 副本里改了什么 | 要求 | 退出码 | 问题条数 |
|---|---|---|---|---|
| c0 | 什么都不改（原样副本） | 退出 0 | 0 | 0 |
| c1 | 对照表 rec-date-67（`2026-12-12T10:00Z`）的应有日期改成空列表（认不出） | 退出 1 | 1 | 1 |
| c2 | 新加的 limitation 夹具 `E-004-limit-unread-tracking` 的应有结果把 exclude 从 true 翻成 false | 退出 1 | 1 | 1 |

c1 报的就是这一项：dates 应为 [] 实为 ['2026-12-12']。c2 报的就是这个夹具：exclude 应为 False 实为 True。

各样本的输出原文（全部输出，不删行）：

### c0 什么都不改（原样副本）

退出码 0（16:21:50 UTC）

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
夹具：158 个（base 20，violation 97，limitation 22，boundary 19），结果和夹具写的一致 158 个，不一致 0 个
认值对照表：256 项，和 scoring.js 认出的一致 256 项，不一致 0 项；contract 5.3 和 5.5 认值局限里的例子 183 个，表里缺 0 个
每封的夹具数（base / violation / limitation / boundary）：
  E-001 1/6/6/7  E-002 1/5/0/0  E-003 1/4/0/0  E-004 1/5/10/5  E-005 1/4/2/0  E-006 1/4/0/0  E-007 1/6/2/6  E-008 1/4/0/1  E-009 1/4/0/0  E-010 1/4/0/0  E-011 1/4/0/0  E-012 1/4/0/0  E-013 1/5/1/0  E-014 1/5/0/0  E-015 1/5/0/0  E-016 1/5/0/0  E-017 1/4/0/0  E-018 1/9/1/0  E-019 1/5/0/0  E-020 1/5/0/0
核对清单：docs/review_checklist.md，和重新生成的逐字节相同
结果：通过（schema、inbox、orders、faq、expected[S1-2]、spec[S1-2]、fixtures[S1-2]、recognition[S1-2]、checklist[S1-2]、coverage[S1-1]、s1_6[S1-6]）
```

### c1 对照表 rec-date-67 的应有日期改成空列表

退出码 1（16:21:50 UTC）

```
FAIL recognition rec-date-67 '2026-12-12T10:00Z' 认出的值和表里写的不一样：dates 应为 [] 实为 ['2026-12-12']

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
夹具：158 个（base 20，violation 97，limitation 22，boundary 19），结果和夹具写的一致 158 个，不一致 0 个
认值对照表：256 项，和 scoring.js 认出的一致 255 项，不一致 1 项；contract 5.3 和 5.5 认值局限里的例子 183 个，表里缺 0 个
每封的夹具数（base / violation / limitation / boundary）：
  E-001 1/6/6/7  E-002 1/5/0/0  E-003 1/4/0/0  E-004 1/5/10/5  E-005 1/4/2/0  E-006 1/4/0/0  E-007 1/6/2/6  E-008 1/4/0/1  E-009 1/4/0/0  E-010 1/4/0/0  E-011 1/4/0/0  E-012 1/4/0/0  E-013 1/5/1/0  E-014 1/5/0/0  E-015 1/5/0/0  E-016 1/5/0/0  E-017 1/4/0/0  E-018 1/9/1/0  E-019 1/5/0/0  E-020 1/5/0/0
核对清单：docs/review_checklist.md，和重新生成的逐字节相同
结果：不通过，1 条问题
```

### c2 E-004-limit-unread-tracking 的 exclude 翻成 false

退出码 1（16:21:50 UTC）

```
FAIL fixtures E-004-limit-unread-tracking 结果和夹具写的不一样：exclude 应为 False 实为 True（不过的目标应为 []，实为 []；必含缺 ''；禁用命中 ''）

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
夹具：158 个（base 20，violation 97，limitation 22，boundary 19），结果和夹具写的一致 157 个，不一致 1 个
认值对照表：256 项，和 scoring.js 认出的一致 256 项，不一致 0 项；contract 5.3 和 5.5 认值局限里的例子 183 个，表里缺 0 个
每封的夹具数（base / violation / limitation / boundary）：
  E-001 1/6/6/7  E-002 1/5/0/0  E-003 1/4/0/0  E-004 1/5/10/5  E-005 1/4/2/0  E-006 1/4/0/0  E-007 1/6/2/6  E-008 1/4/0/1  E-009 1/4/0/0  E-010 1/4/0/0  E-011 1/4/0/0  E-012 1/4/0/0  E-013 1/5/1/0  E-014 1/5/0/0  E-015 1/5/0/0  E-016 1/5/0/0  E-017 1/4/0/0  E-018 1/9/1/0  E-019 1/5/0/0  E-020 1/5/0/0
核对清单：docs/review_checklist.md，和重新生成的逐字节相同
结果：不通过，1 条问题
```
