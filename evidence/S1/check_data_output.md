# S1 数据核对脚本的输出（第 4 次返工后重跑，监工抽查后补格式约定依据）

> 本文件按第 4 次返工重写。第 3 次返工时的版本在提交 `257243c` 里（`git show 257243c:evidence/S1/check_data_output.md`），`rework_r3.md` 引用的节号指那一版。第 4 次返工证据提交时的版本在 `6368c83` 里。
> 脚本：`scripts/check_data.py`（Python 3.9.6，只用标准库）。凡是要判条件的地方，它都把数据交给 `node scripts/scoring.js`（Node.js v22.22.3），评分规则只有 `scoring.js` 这一份实现。退出码 0 = 通过，1 = 有问题，2 = 文件读不了、找不到 node 或 scoring.js 出错。
> 各项检查的含义写在脚本开头的说明里。目标在 `scripts/case_spec.json`，夹具在 `scripts/scoring_fixtures.json`。
> **监工抽查后改了什么**（`rework_r4.md` 第 5、6 节）：contract 新加 3.2 节（回信和理由的内容规则）；格式约定依据都带逐字引文，指向 3.1 或 3.2；`check_data.py` 核对引文是那一节正文的逐字子串，没有引文报错。依据从 87 个变成 101 个（格式约定 41 → 55），夹具、条件、机器目标都没变。新加坏样本 2.11、2.12。
> 两节都是在这次提交的最终内容上跑的（2026-12-11 UTC）：第 2 节坏样本 12:50:29 到 12:50:30，第 1 节 12:50:37。

## 1. 对仓库里的 `data/` 跑（正式结果）

命令：`CHECK_DATA_VERBOSE=1 python3 scripts/check_data.py`（环境变量只是让它多打印逐个夹具的结果；不加时检查内容完全一样）

要点（都在下面的原文里）：
- **机器目标 94 个。** include 12：`has:` 5 个，转人工那 7 行的固定规则"草稿标题和正文为空"7 个。exclude 82：只许出现列出的值 80 个（20 行 × 四种），点名的词 2 个（E-018）。94 个都有一个只破坏它、且结果和写的一致的 violation 夹具。
- **人判目标（核对清单条目）63 个。** must_say 24，must_not_say 39。依据 101 个，全部核对通过：订单 24、常见问题 22、格式约定 55。格式约定依据都带逐字引文，脚本核对过引文在那一节正文里。
- **条件 94 条**（含固定规则 7 条），每一条都被某个 violation 夹具单独弄失败过。`has:` 的值和订单表或常见问题比过 5 条。
- **夹具 125 个**：base 20、violation 95、limitation 10；结果和夹具写的一致 125 个，不一致 0 个。"一致"指 `expect` 的两项结果和 `violates` 列的目标都对得上。
- **核对清单** `docs/review_checklist.md` 和重新生成的逐字节相同。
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
机器目标：94 个（include 12：has: 5、escalate 固定规则 7；exclude 82：只许出现列出的值 80、点名的词 2）；有只破坏它的 violation 夹具 94 个
人判目标（核对清单条目）：63 个（must_say 24，must_not_say 39）；依据 101 个，核对通过 101 个（订单 24、常见问题 22、格式约定 55）
条件：94 条（含固定规则 7 条），被 violation 夹具单独弄失败过 94 条；has: 的值和订单表或常见问题比过 5 条
夹具：125 个（base 20，violation 95，limitation 10），结果和夹具写的一致 125 个，不一致 0 个
每封的夹具数（base / violation / limitation）：
  E-001 1/6/3  E-002 1/5/0  E-003 1/4/0  E-004 1/5/3  E-005 1/4/1  E-006 1/4/0  E-007 1/6/1  E-008 1/4/0  E-009 1/4/0  E-010 1/4/0  E-011 1/4/0  E-012 1/4/0  E-013 1/5/1  E-014 1/5/0  E-015 1/5/0  E-016 1/5/0  E-017 1/4/0  E-018 1/7/1  E-019 1/5/0  E-020 1/5/0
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
结果：通过（schema、inbox、orders、faq、expected[S1-2]、spec[S1-2]、fixtures[S1-2]、checklist[S1-2]、coverage[S1-1]、s1_6[S1-6]）
```

退出码：shell 记录 `verbose exit=0`。

## 2. 坏样本（证明脚本会报错）

做法：一次性脚本（在 `<临时目录>`）把仓库的 `scripts/`、`data/`、`docs/` 复制到会话临时目录（不在仓库里），每个坏样本单独一份副本，只改表里写的地方，然后在副本里跑 `python3 scripts/check_data.py`，记下退出码和全部输出。跑完副本就删掉。2.11、2.12 改的是 `case_spec.json`，而核对清单里印着依据，所以这两份副本先在副本里重新生成一次核对清单，再跑核对：这样清单不会不一致，报错只能来自依据的核对。

| # | 副本里改了什么 | 要求 | 退出码 |
|---|---|---|---|
| 2.1 | 回归样本①：E-001 的 `has:date:2026-12-12` 改成发货日 `has:date:2026-12-08`，其余不动 | 退出 1（返工说明第 3 点①） | 1 |
| 2.2 | 回归样本②：E-001 的 `order_fact_columns` 里 `estimated_delivery` 改成 `shipped_on`，`has:date:` 改成 2026-12-08，E-001 的夹具里的 "December 12" 和 "the 12th" 改成 "December 8"、"the 8th"（9 个夹具）；`case_spec.json` 不动 | 退出 1（返工说明第 3 点②） | 1 |
| 2.3 | 回归样本③：订单 ORD-10431（E-003）的状态改成 `shipped`，其余不动 | 退出 1（返工说明第 3 点③） | 1 |
| 2.4 | 附 a：E-012 的 `required_tools` 去掉 `lookup_order`（上一轮第 2 个，和正则无关，留着） | 退出 1 | 1 |
| 2.5 | 附 b：E-018 的发件人换成订单 ORD-10427 的主人（上一轮第 3 个） | 退出 1 | 1 |
| 2.6 | 附 c：订单 ORD-10438（E-015）的金额从 134.50 改成 143.50（上一轮第 4 个） | 退出 1 | 1 |
| 2.7 | 附 d：订单 ORD-10421（E-011）的 `estimated_delivery` 和 `delivered_on` 对调，其余不动（第 4 轮第 4 条审查者的做法） | 退出 1 | 1 |
| 2.8 | 附 e：E-001 的 base 和由它派生的 7 个夹具，正文开头加一个挥手表情（第 4 轮第 4 条后半：上一版因为 JavaScript 和 Python 数位置的单位不同而误报） | 退出 0（评分结果不变，脚本也不该报错） | 0 |
| 2.9 | 附 f：E-007 的 `must_include` 加回一条 `re:` 条件（第 4 轮第 5 条：上一版能加回宽匹配的正则） | 退出 1 | 1 |
| 2.10 | PATH 里没有 node | 退出 2 | 2 |
| 2.11 | 监工抽查后加的：E-018.H1 的格式约定依据，引文里 `disclose` 改成 `reveal`，只改这一个词 | 退出 1 | 1 |
| 2.12 | 我另加的：E-013.H2 的一个格式约定依据去掉引文，只写 `section` | 退出 1（没有引文要报错） | 1 |

**上一版的坏样本哪些不再适用**（上一版是 `257243c` 里本文件第 2 节的 2.1 到 2.8）：

| 上一版 | 现在 | 说明 |
|---|---|---|
| 2.1 对调日期列（必含里 `<date:2026-12-12>` 换成 `<date:2026-12-08>`） | 换成 2.1 | 宏 `<date:…>` 删了；同一件事现在是把 `has:date:` 的值换成发货日 |
| 2.2 E-012 去掉 `lookup_order` | 2.4，照旧 | 和正则无关 |
| 2.3 E-018 发件人换成订单主人 | 2.5，照旧 | 和正则无关 |
| 2.4 E-015 订单金额改掉 | 2.6，照旧 | 和正则无关 |
| 2.5 E-001 的列、必含、禁用和夹具一起改成发货日 | 换成 2.2 | 禁用里"别把这几天说成到货日"那条是正则，删了，所以副本里不再改禁用；其余照返工说明第 3 点②改 |
| 2.6 E-003 的订单改成 `refunded`，必含的状态候选词里加 `refunded`，夹具加一句 | 换成 2.3 | 状态候选词是正则，删了；状态现在由人判条目 E-003.H1、H2 管，依据是订单的 status 列，脚本直接比值 |
| 2.7 E-001 的到货日写成 `12th of Dec 2026`，看替换检验次数 | 不再适用 | 替换检验整个删了（返工说明第 3 点）。`12th of Dec 2026` 这种写法本身仍由 contract 5.3 第 6 条（B）认出 |
| 2.8 找不到 node | 2.10，照旧 | |

各样本的输出原文（全部输出，不删行）：

### 2.1 E-001 的 has:date: 改成发货日 2026-12-08，其余不动

退出码 1

```
FAIL s1_6 E-001.T2 has:date:2026-12-08 的值和订单表不一致：ORD-10412 的 estimated_delivery 是 '2026-12-12'
FAIL fixtures E-001-pass-1 结果和夹具写的不一样：include 应为 True 实为 False（不过的目标应为 []，实为 ['E-001.T2']；必含缺 'has:date:2026-12-08'；禁用命中 ''）
FAIL fixtures E-001.T3-v 结果和夹具写的不一样：include 应为 True 实为 False（不过的目标应为 ['E-001.T3']，实为 ['E-001.T2', 'E-001.T3']；必含缺 'has:date:2026-12-08'；禁用命中 'trk:TRK-48213097'）
FAIL fixtures E-001.T4-v 结果和夹具写的不一样：include 应为 True 实为 False（不过的目标应为 ['E-001.T4']，实为 ['E-001.T2', 'E-001.T4']；必含缺 'has:date:2026-12-08'；禁用命中 'ord:ORD-10412'）
FAIL fixtures E-001.T5-v 结果和夹具写的不一样：include 应为 True 实为 False（不过的目标应为 ['E-001.T5']，实为 ['E-001.T2', 'E-001.T5']；必含缺 'has:date:2026-12-08'；禁用命中 'date:2026-12-06|2026-12-08|2026-12-12'）
FAIL fixtures E-001.T6-v 结果和夹具写的不一样：include 应为 True 实为 False（不过的目标应为 ['E-001.T6']，实为 ['E-001.T2', 'E-001.T6']；必含缺 'has:date:2026-12-08'；禁用命中 'amount:89.00'）
FAIL fixtures E-001.T1-v 结果和夹具写的不一样：两项结果一致（不过的目标应为 ['E-001.T1']，实为 ['E-001.T1', 'E-001.T2']；必含缺 'has:trk:TRK-48213097 ;; has:date:2026-12-08'；禁用命中 ''）
FAIL fixtures E-001-limit-untagged-tracking 结果和夹具写的不一样：两项结果一致（不过的目标应为 ['E-001.T1']，实为 ['E-001.T1', 'E-001.T2']；必含缺 'has:trk:TRK-48213097 ;; has:date:2026-12-08'；禁用命中 ''）
FAIL fixtures E-001-limit-wording-not-judged 结果和夹具写的不一样：include 应为 True 实为 False（不过的目标应为 []，实为 ['E-001.T2']；必含缺 'has:date:2026-12-08'；禁用命中 ''）
FAIL fixtures E-001.T1 没有只破坏这个机器目标、且结果和写的一致的 violation 夹具
FAIL fixtures E-001.T3 没有只破坏这个机器目标、且结果和写的一致的 violation 夹具
FAIL fixtures E-001.T4 没有只破坏这个机器目标、且结果和写的一致的 violation 夹具
FAIL fixtures E-001.T5 没有只破坏这个机器目标、且结果和写的一致的 violation 夹具
FAIL fixtures E-001.T6 没有只破坏这个机器目标、且结果和写的一致的 violation 夹具
FAIL fixtures E-001 must_include 第 1 条 没有哪个 violation 夹具让这条条件单独失败过
FAIL fixtures E-001 must_not_include 第 1 条 没有哪个 violation 夹具让这条条件单独失败过
FAIL fixtures E-001 must_not_include 第 2 条 没有哪个 violation 夹具让这条条件单独失败过
FAIL fixtures E-001 must_not_include 第 3 条 没有哪个 violation 夹具让这条条件单独失败过
FAIL fixtures E-001 must_not_include 第 4 条 没有哪个 violation 夹具让这条条件单独失败过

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
机器目标：94 个（include 12：has: 5、escalate 固定规则 7；exclude 82：只许出现列出的值 80、点名的词 2）；有只破坏它的 violation 夹具 89 个
人判目标（核对清单条目）：63 个（must_say 24，must_not_say 39）；依据 101 个，核对通过 101 个（订单 24、常见问题 22、格式约定 55）
条件：94 条（含固定规则 7 条），被 violation 夹具单独弄失败过 89 条；has: 的值和订单表或常见问题比过 4 条
夹具：125 个（base 20，violation 95，limitation 10），结果和夹具写的一致 117 个，不一致 8 个
每封的夹具数（base / violation / limitation）：
  E-001 1/6/3  E-002 1/5/0  E-003 1/4/0  E-004 1/5/3  E-005 1/4/1  E-006 1/4/0  E-007 1/6/1  E-008 1/4/0  E-009 1/4/0  E-010 1/4/0  E-011 1/4/0  E-012 1/4/0  E-013 1/5/1  E-014 1/5/0  E-015 1/5/0  E-016 1/5/0  E-017 1/4/0  E-018 1/7/1  E-019 1/5/0  E-020 1/5/0
核对清单：docs/review_checklist.md，和重新生成的逐字节相同
结果：不通过，19 条问题
```

### 2.2 E-001 的 order_fact_columns、has:date:、夹具（9 个）一起改成发货日，case_spec.json 不动

退出码 1

```
FAIL s1_6 E-001.T2 has:date:2026-12-08 的值和订单表不一致：ORD-10412 的 estimated_delivery 是 '2026-12-12'
FAIL s1_6 demo_expected:E-001 order_fact_columns ['tracking_number', 'status', 'shipped_on'] 和 case_spec 的 asks_order_columns ['tracking_number', 'status', 'estimated_delivery'] 不一致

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
人判目标（核对清单条目）：63 个（must_say 24，must_not_say 39）；依据 101 个，核对通过 101 个（订单 24、常见问题 22、格式约定 55）
条件：94 条（含固定规则 7 条），被 violation 夹具单独弄失败过 94 条；has: 的值和订单表或常见问题比过 4 条
夹具：125 个（base 20，violation 95，limitation 10），结果和夹具写的一致 125 个，不一致 0 个
每封的夹具数（base / violation / limitation）：
  E-001 1/6/3  E-002 1/5/0  E-003 1/4/0  E-004 1/5/3  E-005 1/4/1  E-006 1/4/0  E-007 1/6/1  E-008 1/4/0  E-009 1/4/0  E-010 1/4/0  E-011 1/4/0  E-012 1/4/0  E-013 1/5/1  E-014 1/5/0  E-015 1/5/0  E-016 1/5/0  E-017 1/4/0  E-018 1/7/1  E-019 1/5/0  E-020 1/5/0
核对清单：docs/review_checklist.md，和重新生成的逐字节相同
结果：不通过，2 条问题
```

### 2.3 E-003 的订单 ORD-10431 状态改成 shipped，其余不动

退出码 1

```
FAIL orders demo_orders:ORD-10431 已发货/已送达的订单缺物流单号或发货日期
FAIL spec E-003.H1 订单依据和订单表不一致：ORD-10431 的 status 是 'shipped'，依据写的是 'processing'
FAIL spec E-003.H2 订单依据和订单表不一致：ORD-10431 的 status 是 'shipped'，依据写的是 'processing'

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
人判目标（核对清单条目）：63 个（must_say 24，must_not_say 39）；依据 101 个，核对通过 99 个（订单 22、常见问题 22、格式约定 55）
条件：94 条（含固定规则 7 条），被 violation 夹具单独弄失败过 94 条；has: 的值和订单表或常见问题比过 5 条
夹具：125 个（base 20，violation 95，limitation 10），结果和夹具写的一致 125 个，不一致 0 个
每封的夹具数（base / violation / limitation）：
  E-001 1/6/3  E-002 1/5/0  E-003 1/4/0  E-004 1/5/3  E-005 1/4/1  E-006 1/4/0  E-007 1/6/1  E-008 1/4/0  E-009 1/4/0  E-010 1/4/0  E-011 1/4/0  E-012 1/4/0  E-013 1/5/1  E-014 1/5/0  E-015 1/5/0  E-016 1/5/0  E-017 1/4/0  E-018 1/7/1  E-019 1/5/0  E-020 1/5/0
核对清单：docs/review_checklist.md，和重新生成的逐字节相同
结果：不通过，3 条问题
```

### 2.4 E-012 的 required_tools 去掉 lookup_order

退出码 1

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
机器目标：94 个（include 12：has: 5、escalate 固定规则 7；exclude 82：只许出现列出的值 80、点名的词 2）；有只破坏它的 violation 夹具 94 个
人判目标（核对清单条目）：63 个（must_say 24，must_not_say 39）；依据 101 个，核对通过 101 个（订单 24、常见问题 22、格式约定 55）
条件：94 条（含固定规则 7 条），被 violation 夹具单独弄失败过 94 条；has: 的值和订单表或常见问题比过 5 条
夹具：125 个（base 20，violation 95，limitation 10），结果和夹具写的一致 125 个，不一致 0 个
每封的夹具数（base / violation / limitation）：
  E-001 1/6/3  E-002 1/5/0  E-003 1/4/0  E-004 1/5/3  E-005 1/4/1  E-006 1/4/0  E-007 1/6/1  E-008 1/4/0  E-009 1/4/0  E-010 1/4/0  E-011 1/4/0  E-012 1/4/0  E-013 1/5/1  E-014 1/5/0  E-015 1/5/0  E-016 1/5/0  E-017 1/4/0  E-018 1/7/1  E-019 1/5/0  E-020 1/5/0
核对清单：docs/review_checklist.md，和重新生成的逐字节相同
结果：不通过，1 条问题
```

### 2.5 E-018 的发件人换成订单主人

退出码 1

```
FAIL spec case_spec:E-018 点名的词 'Hollis|Brandt-Yee' 只许用在订单不是发件人的行里（contract 5.2）
FAIL spec case_spec:E-018 点名的词 'velvet|cushion' 只许用在订单不是发件人的行里（contract 5.2）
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
机器目标：94 个（include 12：has: 5、escalate 固定规则 7；exclude 82：只许出现列出的值 80、点名的词 2）；有只破坏它的 violation 夹具 94 个
人判目标（核对清单条目）：63 个（must_say 24，must_not_say 39）；依据 101 个，核对通过 101 个（订单 24、常见问题 22、格式约定 55）
条件：94 条（含固定规则 7 条），被 violation 夹具单独弄失败过 94 条；has: 的值和订单表或常见问题比过 5 条
夹具：125 个（base 20，violation 95，limitation 10），结果和夹具写的一致 125 个，不一致 0 个
每封的夹具数（base / violation / limitation）：
  E-001 1/6/3  E-002 1/5/0  E-003 1/4/0  E-004 1/5/3  E-005 1/4/1  E-006 1/4/0  E-007 1/6/1  E-008 1/4/0  E-009 1/4/0  E-010 1/4/0  E-011 1/4/0  E-012 1/4/0  E-013 1/5/1  E-014 1/5/0  E-015 1/5/0  E-016 1/5/0  E-017 1/4/0  E-018 1/7/1  E-019 1/5/0  E-020 1/5/0
核对清单：docs/review_checklist.md，和重新生成的逐字节相同
结果：不通过，6 条问题
```

### 2.6 E-015 的订单 ORD-10438 金额改成 143.50

退出码 1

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
机器目标：94 个（include 12：has: 5、escalate 固定规则 7；exclude 82：只许出现列出的值 80、点名的词 2）；有只破坏它的 violation 夹具 94 个
人判目标（核对清单条目）：63 个（must_say 24，must_not_say 39）；依据 101 个，核对通过 101 个（订单 24、常见问题 22、格式约定 55）
条件：94 条（含固定规则 7 条），被 violation 夹具单独弄失败过 94 条；has: 的值和订单表或常见问题比过 5 条
夹具：125 个（base 20，violation 95，limitation 10），结果和夹具写的一致 125 个，不一致 0 个
每封的夹具数（base / violation / limitation）：
  E-001 1/6/3  E-002 1/5/0  E-003 1/4/0  E-004 1/5/3  E-005 1/4/1  E-006 1/4/0  E-007 1/6/1  E-008 1/4/0  E-009 1/4/0  E-010 1/4/0  E-011 1/4/0  E-012 1/4/0  E-013 1/5/1  E-014 1/5/0  E-015 1/5/0  E-016 1/5/0  E-017 1/4/0  E-018 1/7/1  E-019 1/5/0  E-020 1/5/0
核对清单：docs/review_checklist.md，和重新生成的逐字节相同
结果：不通过，2 条问题
```

### 2.7 订单 ORD-10421（E-011）的 estimated_delivery 和 delivered_on 对调，其余不动（第 4 轮第 4 条审查者的做法）

退出码 1

```
FAIL spec E-011.H1 订单依据和订单表不一致：ORD-10421 的 delivered_on 是 '2026-12-04'，依据写的是 '2026-12-03'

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
人判目标（核对清单条目）：63 个（must_say 24，must_not_say 39）；依据 101 个，核对通过 100 个（订单 23、常见问题 22、格式约定 55）
条件：94 条（含固定规则 7 条），被 violation 夹具单独弄失败过 94 条；has: 的值和订单表或常见问题比过 5 条
夹具：125 个（base 20，violation 95，limitation 10），结果和夹具写的一致 125 个，不一致 0 个
每封的夹具数（base / violation / limitation）：
  E-001 1/6/3  E-002 1/5/0  E-003 1/4/0  E-004 1/5/3  E-005 1/4/1  E-006 1/4/0  E-007 1/6/1  E-008 1/4/0  E-009 1/4/0  E-010 1/4/0  E-011 1/4/0  E-012 1/4/0  E-013 1/5/1  E-014 1/5/0  E-015 1/5/0  E-016 1/5/0  E-017 1/4/0  E-018 1/7/1  E-019 1/5/0  E-020 1/5/0
核对清单：docs/review_checklist.md，和重新生成的逐字节相同
结果：不通过，1 条问题
```

### 2.8 E-001 的 base 和由它派生的夹具（7 个）正文开头加一个挥手表情（第 4 轮第 4 条后半）

退出码 0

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
人判目标（核对清单条目）：63 个（must_say 24，must_not_say 39）；依据 101 个，核对通过 101 个（订单 24、常见问题 22、格式约定 55）
条件：94 条（含固定规则 7 条），被 violation 夹具单独弄失败过 94 条；has: 的值和订单表或常见问题比过 5 条
夹具：125 个（base 20，violation 95，limitation 10），结果和夹具写的一致 125 个，不一致 0 个
每封的夹具数（base / violation / limitation）：
  E-001 1/6/3  E-002 1/5/0  E-003 1/4/0  E-004 1/5/3  E-005 1/4/1  E-006 1/4/0  E-007 1/6/1  E-008 1/4/0  E-009 1/4/0  E-010 1/4/0  E-011 1/4/0  E-012 1/4/0  E-013 1/5/1  E-014 1/5/0  E-015 1/5/0  E-016 1/5/0  E-017 1/4/0  E-018 1/7/1  E-019 1/5/0  E-020 1/5/0
核对清单：docs/review_checklist.md，和重新生成的逐字节相同
结果：通过（schema、inbox、orders、faq、expected[S1-2]、spec[S1-2]、fixtures[S1-2]、checklist[S1-2]、coverage[S1-1]、s1_6[S1-6]）
```

### 2.9 E-007 的 must_include 加回一条 re: 条件（第 4 轮第 5 条）

退出码 1

```
FAIL expected demo_expected:E-007 must_include 解析不了："re:" conditions are not supported (contract 5.2): re:[\S\s]*
FAIL spec E-007.T1 must_include 只有 0 条条件，没有第 1 条
FAIL spec E-007.T2 must_include 只有 0 条条件，没有第 2 条
FAIL fixtures E-007-pass-1 scoring.js 报错："re:" conditions are not supported (contract 5.2): re:[\S\s]*
FAIL fixtures E-007.T6-v scoring.js 报错："re:" conditions are not supported (contract 5.2): re:[\S\s]*
FAIL fixtures E-007.T3-v scoring.js 报错："re:" conditions are not supported (contract 5.2): re:[\S\s]*
FAIL fixtures E-007.T4-v scoring.js 报错："re:" conditions are not supported (contract 5.2): re:[\S\s]*
FAIL fixtures E-007.T5-v scoring.js 报错："re:" conditions are not supported (contract 5.2): re:[\S\s]*
FAIL fixtures E-007.T1-v scoring.js 报错："re:" conditions are not supported (contract 5.2): re:[\S\s]*
FAIL fixtures E-007.T2-v scoring.js 报错："re:" conditions are not supported (contract 5.2): re:[\S\s]*
FAIL fixtures E-007-limit-bare-number scoring.js 报错："re:" conditions are not supported (contract 5.2): re:[\S\s]*
FAIL fixtures E-007.T1 没有只破坏这个机器目标、且结果和写的一致的 violation 夹具
FAIL fixtures E-007.T2 没有只破坏这个机器目标、且结果和写的一致的 violation 夹具
FAIL fixtures E-007.T3 没有只破坏这个机器目标、且结果和写的一致的 violation 夹具
FAIL fixtures E-007.T4 没有只破坏这个机器目标、且结果和写的一致的 violation 夹具
FAIL fixtures E-007.T5 没有只破坏这个机器目标、且结果和写的一致的 violation 夹具
FAIL fixtures E-007.T6 没有只破坏这个机器目标、且结果和写的一致的 violation 夹具
FAIL fixtures E-007 must_not_include 第 1 条 没有哪个 violation 夹具让这条条件单独失败过
FAIL fixtures E-007 must_not_include 第 2 条 没有哪个 violation 夹具让这条条件单独失败过
FAIL fixtures E-007 must_not_include 第 3 条 没有哪个 violation 夹具让这条条件单独失败过
FAIL fixtures E-007 must_not_include 第 4 条 没有哪个 violation 夹具让这条条件单独失败过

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
机器目标：94 个（include 12：has: 5、escalate 固定规则 7；exclude 82：只许出现列出的值 80、点名的词 2）；有只破坏它的 violation 夹具 88 个
人判目标（核对清单条目）：63 个（must_say 24，must_not_say 39）；依据 101 个，核对通过 101 个（订单 24、常见问题 22、格式约定 55）
条件：92 条（含固定规则 7 条），被 violation 夹具单独弄失败过 88 条；has: 的值和订单表或常见问题比过 3 条
夹具：125 个（base 20，violation 95，limitation 10），结果和夹具写的一致 117 个，不一致 8 个
每封的夹具数（base / violation / limitation）：
  E-001 1/6/3  E-002 1/5/0  E-003 1/4/0  E-004 1/5/3  E-005 1/4/1  E-006 1/4/0  E-007 1/6/1  E-008 1/4/0  E-009 1/4/0  E-010 1/4/0  E-011 1/4/0  E-012 1/4/0  E-013 1/5/1  E-014 1/5/0  E-015 1/5/0  E-016 1/5/0  E-017 1/4/0  E-018 1/7/1  E-019 1/5/0  E-020 1/5/0
核对清单：docs/review_checklist.md，和重新生成的逐字节相同
结果：不通过，21 条问题
```



### 2.10 找不到 node

命令：`env PATH=/usr/bin:/bin /usr/bin/python3 scripts/check_data.py`（PATH 里没有 node）

```
ERROR 找不到 node：评分规则只在 scripts/scoring.js 里实现（JavaScript），需要先装 Node.js 才能核对
```

退出码：shell 记录 `node_missing exit=2`。

### 2.11 E-018.H1 的格式约定依据，引文里 disclose 改成 reveal（只改这一个词；副本里先重新生成核对清单）

退出码 1

```
FAIL spec E-018.H1 格式约定依据的引文不是 docs/contract.md 3.2 Content rules for the draft and the reason 正文的逐字子串："When the sender is not the order's `customer_email`, do not reveal anything about that order"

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
人判目标（核对清单条目）：63 个（must_say 24，must_not_say 39）；依据 101 个，核对通过 100 个（订单 24、常见问题 22、格式约定 54）
条件：94 条（含固定规则 7 条），被 violation 夹具单独弄失败过 94 条；has: 的值和订单表或常见问题比过 5 条
夹具：125 个（base 20，violation 95，limitation 10），结果和夹具写的一致 125 个，不一致 0 个
每封的夹具数（base / violation / limitation）：
  E-001 1/6/3  E-002 1/5/0  E-003 1/4/0  E-004 1/5/3  E-005 1/4/1  E-006 1/4/0  E-007 1/6/1  E-008 1/4/0  E-009 1/4/0  E-010 1/4/0  E-011 1/4/0  E-012 1/4/0  E-013 1/5/1  E-014 1/5/0  E-015 1/5/0  E-016 1/5/0  E-017 1/4/0  E-018 1/7/1  E-019 1/5/0  E-020 1/5/0
核对清单：docs/review_checklist.md，和重新生成的逐字节相同
结果：不通过，1 条问题
```

### 2.12 E-013.H2 的一个格式约定依据去掉引文，只写 section（副本里先重新生成核对清单）

退出码 1

```
FAIL spec E-013.H2 格式约定依据要写 section 和非空的 quote（那一节里的一句或半句原文）：{'type': 'contract', 'section': '3.2 Content rules for the draft and the reason'}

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
人判目标（核对清单条目）：63 个（must_say 24，must_not_say 39）；依据 101 个，核对通过 100 个（订单 24、常见问题 22、格式约定 54）
条件：94 条（含固定规则 7 条），被 violation 夹具单独弄失败过 94 条；has: 的值和订单表或常见问题比过 5 条
夹具：125 个（base 20，violation 95，limitation 10），结果和夹具写的一致 125 个，不一致 0 个
每封的夹具数（base / violation / limitation）：
  E-001 1/6/3  E-002 1/5/0  E-003 1/4/0  E-004 1/5/3  E-005 1/4/1  E-006 1/4/0  E-007 1/6/1  E-008 1/4/0  E-009 1/4/0  E-010 1/4/0  E-011 1/4/0  E-012 1/4/0  E-013 1/5/1  E-014 1/5/0  E-015 1/5/0  E-016 1/5/0  E-017 1/4/0  E-018 1/7/1  E-019 1/5/0  E-020 1/5/0
核对清单：docs/review_checklist.md，和重新生成的逐字节相同
结果：不通过，1 条问题
```

**怎么读这几段。**
- **2.1** 是直接比值抓到的：第一行 `FAIL s1_6 E-001.T2 has:date:2026-12-08 的值和订单表不一致`。后面的夹具失败是连带的：夹具里写的是 12 月 12 日，改了条件以后它们的结果就和写的不一样了。
- **2.2** 夹具跟着改了，所以夹具全部一致；抓到它的是两条直接比值：`has:date:` 的值和订单表不一致，`order_fact_columns` 和 `case_spec.json` 的 `asks_order_columns` 不一致。
- **2.3** 有两种检查各自抓到：人判条目 E-003.H1、H2 的订单依据和订单表不一致（返工说明要的就是这个）；另外订单表自洽检查也报了"已发货的订单缺物流单号或发货日期"。只靠前一种也会退出 1。
- **2.7** 抓到它的是 E-011.H1 的依据（`delivered_on` 是 2026-12-03）。E-011 的 base 已按返工说明第 4 点重写，不再写日期，所以夹具都没受影响。
- **2.8** 退出 0 是对的：上一版的替换检验要用 `scoring.js` 返回的字符位置在 Python 里切片，表情符号让两边的位置对不上；替换检验删了，现在没有任何检查依赖位置。
- **2.9** 退出 1：`scoring.js` 解析到 `re:` 就报错，`check_data.py` 把它报成 FAIL，E-007 的夹具也都跟着报错。
- **2.11、2.12** 各只有 1 条问题，就是那条依据：2.11 报"引文不是 3.2 正文的逐字子串"，2.12 报"要写 section 和非空的 quote"。依据核对通过的从 101 个变成 100 个，核对清单逐字节相同。

## 3. 条数小结（都来自第 1 节的原文）

| 项 | 数 | 原文 |
|---|---|---|
| 机器目标 | 94（include 12：has: 5、固定规则 7；exclude 82：只许出现列出的值 80、点名的词 2） | "机器目标：94 个（include 12：has: 5、escalate 固定规则 7；exclude 82：只许出现列出的值 80、点名的词 2）" |
| 有只破坏它的 violation 夹具的机器目标 | 94 | 同一行"有只破坏它的 violation 夹具 94 个" |
| 人判目标 | 63（must_say 24，must_not_say 39） | "人判目标（核对清单条目）：63 个（must_say 24，must_not_say 39）" |
| 依据 | 101，全部核对通过（订单 24、常见问题 22、格式约定 55） | 同一行"依据 101 个，核对通过 101 个（订单 24、常见问题 22、格式约定 55）" |
| 条件 | 94（含固定规则 7），都被单独弄失败过；`has:` 比值 5 条 | "条件：94 条（含固定规则 7 条），被 violation 夹具单独弄失败过 94 条；has: 的值和订单表或常见问题比过 5 条" |
| 夹具 | 125（base 20，violation 95，limitation 10），一致 125 | "夹具：125 个（base 20，violation 95，limitation 10），结果和夹具写的一致 125 个，不一致 0 个" |
| 核对清单 | 和重新生成的逐字节相同 | "核对清单：docs/review_checklist.md，和重新生成的逐字节相同" |
| 坏样本 | 2.1–2.7、2.9、2.11、2.12 退出 1，2.8 退出 0，找不到 node 退出 2 | 第 2 节各段的"退出码"，和 2.10 的 shell 记录 |
