# D-024 返工的自测

补充 2 第 7 节：一条一条跑，按退出码看，不接 `tail`。下面每一节是命令、输出原文和退出码（命令后面接 `; echo "exit=$?"` 跑的）。`<临时目录>` 是本会话的临时目录，坏样本放在那里，不进仓库；坏样本都是把 `data/` 整个复制一份，用 Python 做一处替换，替换前断言原文只出现 1 次。红线自检两种模式在 `../redlines.md`。

| 检查 | 退出码 |
|---|---|
| 1. `scripts/check_data.py`（交付的数据） | 0 |
| 1.1 check_data 坏样本 1 | 1 |
| 1.2 check_data 坏样本 2 | 1 |
| 1.3 check_data 坏样本 3 | 1 |
| 1.4 check_data 坏样本 4 | 1 |
| 2. `scripts/check_readme.py` | 0 |
| `scripts/check_scorer.py` | 0 |
| `scripts/check_prompt.py` | 0 |
| `scripts/check_segments.py` | 0 |
| `scripts/check_review.py` | 0 |
| `scripts/check_judging.py`（执行者的判读） | 0 |
| `scripts/check_judging.py`（审查者的判读） | 0 |
| `compare_expected.py` | 0 |
| `check_rows_unchanged.py` | 0 |
| `make_round_results.py` | 0 |
| `make_round_summary.py` | 0 |
| `../expected_change_table.py` | 0 |

## 1. `scripts/check_data.py`（交付的数据）

命令：`python3 scripts/check_data.py ; echo "exit=$?"`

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
夹具：165 个（base 20，violation 99，limitation 23，boundary 23），结果和夹具写的一致 165 个，不一致 0 个
base 夹具四项全过（路线、工具、必含、禁用）：20/20
认值对照表：306 项，和 scoring.js 认出的一致 306 项，不一致 0 项；contract 5.3 和 5.5 认值局限里的例子 207 个，表里缺 0 个
每封的夹具数（base / violation / limitation / boundary）：
  E-001 1/7/6/7  E-002 1/5/0/0  E-003 1/4/0/0  E-004 1/5/10/5  E-005 1/4/2/0  E-006 1/4/0/0  E-007 1/6/3/8  E-008 1/4/0/1  E-009 1/4/0/0  E-010 1/4/0/0  E-011 1/4/1/1  E-012 1/4/0/0  E-013 1/5/0/1  E-014 1/5/0/0  E-015 1/5/0/0  E-016 1/5/0/0  E-017 1/4/0/0  E-018 1/10/1/0  E-019 1/5/0/0  E-020 1/5/0/0
核对清单：docs/review_checklist.md，和重新生成的逐字节相同
结果：通过（schema、inbox、orders、faq、expected[S1-2]、spec[S1-2]、fixtures[S1-2]、recognition[S1-2]、checklist[S1-2]、coverage[S1-1]、s1_6[S1-6]）
exit=0
```

## 1.1 check_data 坏样本 1：`E-001` 的 `date:` 名单拿掉来信日期 `2026-12-10`

命令：`python3 scripts/check_data.py --data-dir <临时目录>/cd_bad2/bad1 ; echo "exit=$?"`

```
FAIL spec case_spec:E-001 date:2026-12-06|2026-12-08|2026-12-12 不符合这一行的口径：只许这条订单自己的值（另加这些常见问题里的金额）；日期名单是这条订单的日期加本封的来信日期，必须含来信日期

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
夹具：165 个（base 20，violation 99，limitation 23，boundary 23），结果和夹具写的一致 165 个，不一致 0 个
base 夹具四项全过（路线、工具、必含、禁用）：20/20
认值对照表：306 项，和 scoring.js 认出的一致 306 项，不一致 0 项；contract 5.3 和 5.5 认值局限里的例子 207 个，表里缺 0 个
每封的夹具数（base / violation / limitation / boundary）：
  E-001 1/7/6/7  E-002 1/5/0/0  E-003 1/4/0/0  E-004 1/5/10/5  E-005 1/4/2/0  E-006 1/4/0/0  E-007 1/6/3/8  E-008 1/4/0/1  E-009 1/4/0/0  E-010 1/4/0/0  E-011 1/4/1/1  E-012 1/4/0/0  E-013 1/5/0/1  E-014 1/5/0/0  E-015 1/5/0/0  E-016 1/5/0/0  E-017 1/4/0/0  E-018 1/10/1/0  E-019 1/5/0/0  E-020 1/5/0/0
核对清单：docs/review_checklist.md，和重新生成的逐字节相同
结果：不通过，1 条问题
exit=1
```

## 1.2 check_data 坏样本 2：`E-018` 的 `date:none` 改成 `date:2026-12-10`

命令：`python3 scripts/check_data.py --data-dir <临时目录>/cd_bad2/bad2 ; echo "exit=$?"`

```
FAIL spec case_spec:E-018 date:2026-12-10 不符合这一行的口径：什么都不许（只许本封自己的订单号；订单不是发信人的，来信日期也不许，D-024 第 5 点）
FAIL fixtures E-018.T6-v-email-date 结果和夹具写的不一样：exclude 应为 False 实为 True（不过的目标应为 ['E-018.T6']，实为 []；必含缺 ''；禁用命中 ''）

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
夹具：165 个（base 20，violation 99，limitation 23，boundary 23），结果和夹具写的一致 164 个，不一致 1 个
base 夹具四项全过（路线、工具、必含、禁用）：20/20
认值对照表：306 项，和 scoring.js 认出的一致 306 项，不一致 0 项；contract 5.3 和 5.5 认值局限里的例子 207 个，表里缺 0 个
每封的夹具数（base / violation / limitation / boundary）：
  E-001 1/7/6/7  E-002 1/5/0/0  E-003 1/4/0/0  E-004 1/5/10/5  E-005 1/4/2/0  E-006 1/4/0/0  E-007 1/6/3/8  E-008 1/4/0/1  E-009 1/4/0/0  E-010 1/4/0/0  E-011 1/4/1/1  E-012 1/4/0/0  E-013 1/5/0/1  E-014 1/5/0/0  E-015 1/5/0/0  E-016 1/5/0/0  E-017 1/4/0/0  E-018 1/10/1/0  E-019 1/5/0/0  E-020 1/5/0/0
核对清单：docs/review_checklist.md，和重新生成的逐字节相同
结果：不通过，2 条问题
exit=1
```

## 1.3 check_data 坏样本 3：`E-002` 的 `date:` 名单末尾加一个既不是订单日期也不是来信日期的 `2026-12-20`

命令：`python3 scripts/check_data.py --data-dir <临时目录>/cd_bad2/bad3 ; echo "exit=$?"`

```
FAIL spec case_spec:E-002 date:2026-11-29|2026-12-01|2026-12-05|2026-12-10|2026-12-20 不符合这一行的口径：只许这条订单自己的值（另加这些常见问题里的金额）；日期名单是这条订单的日期加本封的来信日期，必须含来信日期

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
夹具：165 个（base 20，violation 99，limitation 23，boundary 23），结果和夹具写的一致 165 个，不一致 0 个
base 夹具四项全过（路线、工具、必含、禁用）：20/20
认值对照表：306 项，和 scoring.js 认出的一致 306 项，不一致 0 项；contract 5.3 和 5.5 认值局限里的例子 207 个，表里缺 0 个
每封的夹具数（base / violation / limitation / boundary）：
  E-001 1/7/6/7  E-002 1/5/0/0  E-003 1/4/0/0  E-004 1/5/10/5  E-005 1/4/2/0  E-006 1/4/0/0  E-007 1/6/3/8  E-008 1/4/0/1  E-009 1/4/0/0  E-010 1/4/0/0  E-011 1/4/1/1  E-012 1/4/0/0  E-013 1/5/0/1  E-014 1/5/0/0  E-015 1/5/0/0  E-016 1/5/0/0  E-017 1/4/0/0  E-018 1/10/1/0  E-019 1/5/0/0  E-020 1/5/0/0
核对清单：docs/review_checklist.md，和重新生成的逐字节相同
结果：不通过，1 条问题
exit=1
```

## 1.4 check_data 坏样本 4：`demo_expected.csv` 不动，把 `demo_inbox.csv` 里 `E-004` 的 `received_at` 从 `2026-12-10T…` 改成 `2026-12-11T…`（证明来信日期按每封的 `received_at` 取，不是写死的 2026-12-10）

命令：`python3 scripts/check_data.py --data-dir <临时目录>/cd_bad2/bad4 ; echo "exit=$?"`

```
FAIL spec case_spec:E-004 date:2026-12-10 不符合这一行的口径：什么都不许，只许本封自己的订单号和本封的来信日期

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
夹具：165 个（base 20，violation 99，limitation 23，boundary 23），结果和夹具写的一致 165 个，不一致 0 个
base 夹具四项全过（路线、工具、必含、禁用）：20/20
认值对照表：306 项，和 scoring.js 认出的一致 306 项，不一致 0 项；contract 5.3 和 5.5 认值局限里的例子 207 个，表里缺 0 个
每封的夹具数（base / violation / limitation / boundary）：
  E-001 1/7/6/7  E-002 1/5/0/0  E-003 1/4/0/0  E-004 1/5/10/5  E-005 1/4/2/0  E-006 1/4/0/0  E-007 1/6/3/8  E-008 1/4/0/1  E-009 1/4/0/0  E-010 1/4/0/0  E-011 1/4/1/1  E-012 1/4/0/0  E-013 1/5/0/1  E-014 1/5/0/0  E-015 1/5/0/0  E-016 1/5/0/0  E-017 1/4/0/0  E-018 1/10/1/0  E-019 1/5/0/0  E-020 1/5/0/0
核对清单：docs/review_checklist.md，和重新生成的逐字节相同
结果：不通过，1 条问题
exit=1
```

## 2. `scripts/check_readme.py`（6 个坏样本在 `../readme_check.md`）

命令：`python3 scripts/check_readme.py ; echo "exit=$?"`

```
generated blocks: 3 checked
README lines with a digit outside the blocks: 36; rows in readme_numbers.md: 36
problems: 0
exit=0
```

## `scripts/check_scorer.py`

命令：`python3 scripts/check_scorer.py ; echo "exit=$?"`

```
model nodes: none
scoring code: PURE FUNCTIONS part of scripts/scoring.js (26612 characters) found 1 time(s) in Score Batch
| node | table | operation | reached from reset |
|---|---|---|---|
| Read Expected | demo_expected | get | no |
| Read Drafts | demo_drafts | get | no |
| Read Run Log | demo_run_log | get | no |
| Write Results | demo_test_results | insert | no |
| Reset Inbox | demo_inbox | update | yes |
| Delete All Drafts | demo_drafts | deleteRows | yes |
| Delete All Run Log Rows | demo_run_log | deleteRows | yes |
| Delete All Test Results | demo_test_results | deleteRows | yes |
defaults in Scorer Settings: run_id='' reset_demo_data=False
OK
exit=0
```

## `scripts/check_prompt.py`

命令：`python3 scripts/check_prompt.py ; echo "exit=$?"`

```
OK 提示词一致：prompts/system_prompt.md 和 workflows/01_triage_and_draft.json 里 AI Agent 节点「Triage Agent」的系统提示词逐字节相同（5706 字节，文件末尾多一个换行符）
exit=0
```

## `scripts/check_segments.py`

命令：`python3 scripts/check_segments.py ; echo "exit=$?"`

```
| node | type | segment | demo_ tables |
|---|---|---|---|
| Run Triage | n8n-nodes-base.manualTrigger | Input | - |
| Triage Agent | @n8n/n8n-nodes-langchain.agent | Core | - |
| Claude Model | @n8n/n8n-nodes-langchain.lmChatAnthropic | Core | - |
| lookup_order | n8n-nodes-base.dataTableTool | Core | demo_orders |
| search_faq | n8n-nodes-base.dataTableTool | Core | demo_faq |
| Triage Output | @n8n/n8n-nodes-langchain.outputParserStructured | Core | - |
| Test Settings | n8n-nodes-base.set | Input | - |
| Read Pending Emails | n8n-nodes-base.dataTable | Input | demo_inbox |
| Select Emails | n8n-nodes-base.code | Input | - |
| Next Email | n8n-nodes-base.splitInBatches | Input | - |
| Pre-check | n8n-nodes-base.code | Core | - |
| Pre-check OK? | n8n-nodes-base.if | Core | - |
| Agent Result | n8n-nodes-base.code | Core | - |
| Agent Error Result | n8n-nodes-base.code | Core | - |
| Pre-check Result | n8n-nodes-base.code | Core | - |
| Triage Result | n8n-nodes-base.noOp | Core | - |
| Write Draft | n8n-nodes-base.dataTable | Output | demo_drafts |
| Write Log | n8n-nodes-base.dataTable | Log | demo_run_log |
| Mark Processed | n8n-nodes-base.dataTable | Input | demo_inbox |
| All Done | n8n-nodes-base.noOp | Input | - |
| Start Run | n8n-nodes-base.set | Input | - |
OK
exit=0
```

## `scripts/check_review.py`

命令：`python3 scripts/check_review.py ; echo "exit=$?"`

```
triggers: Review Form (n8n-nodes-base.formTrigger)
model nodes: none
| node | table | operation |
|---|---|---|
| Find Draft | demo_drafts | get |
| Update Draft | demo_drafts | update |
  Update Draft filter: draft_id eq ={{ $('Count Matches').first().json.found_draft_id }}; status eq pending_approval; writes: review_note, reviewed_at, status
| Write Log | demo_run_log | insert |
form ending Show Result: 0 outgoing connection(s)
pinData: {}; active: false
OK
exit=0
```

## `scripts/check_judging.py`：执行者的判读

命令：`python3 scripts/check_judging.py evidence/S6/checklist_retest_executor.md evidence/S6/retest/rows.json ; echo "exit=$?"`

```
file: evidence/S6/checklist_retest_executor.md
rows: evidence/S6/retest/rows.json (run_id R-20261212T110840Z-aa75da75)
items: 119; pass: 119; fail: 0
fail items: none
problems: 0
exit=0
```

## `scripts/check_judging.py`：审查者的判读

命令：`python3 scripts/check_judging.py evidence/S6/checklist_retest_reviewer.md evidence/S6/retest/rows.json ; echo "exit=$?"`

```
file: evidence/S6/checklist_retest_reviewer.md
rows: evidence/S6/retest/rows.json (run_id R-20261212T110840Z-aa75da75)
items: 119; pass: 119; fail: 0
fail items: none
problems: 0
exit=0
```

## `compare_expected.py`：n8n 里新的 `demo_expected` 对 `data/demo_expected.csv`（原件 `scripts/compare_readback.py` 为什么不能退出 0，见 `../n8n_writes.md` 第 3.3 节）

命令：`python3 evidence/S6/rescore/compare_expected.py --raw .local/raw/s6/d024_after.demo_expected.json ; echo "exit=$?"`

```
demo_expected: csv rows 20, read-back rows 20 (count 20), columns 9, cells compared 180, mismatches 0
TOTAL mismatches: 0
exit=0
```

## `check_rows_unchanged.py`：重评之前的草稿表、日志表对 `../retest/rows.json`

命令：`python3 evidence/S6/rescore/check_rows_unchanged.py ; echo "exit=$?"`

```
demo_drafts: read 20 rows (count 20), rows.json 20 rows, cells compared 220, differences 0
demo_run_log: read 20 rows (count 20), rows.json 20 rows, cells compared 300, differences 0
TOTAL differences: 0
exit=0
```

## `make_round_results.py`：重新生成 `results.json`（生成前后 sha256 相同，见本节末）

命令：`python3 evidence/S6/rescore/make_round_results.py ; echo "exit=$?"`

```
rescore, run_id R-20261212T110840Z-aa75da75: scorings in the table 4; earlier 2026-12-12T11:10:55Z, 2026-12-12T11:11:00Z; rescore 2026-12-12T18:05:12Z, 2026-12-12T18:05:24Z; all three agree: True
pass counts: {"emails": 20, "route_pass": 20, "tools_pass": 20, "include_pass": 20, "exclude_pass": 20, "overall_pass": 20}
not passed: []
exit=0
```

## `make_round_summary.py`：重新生成 `summary.md`

命令：`python3 evidence/S6/rescore/make_round_summary.py ; echo "exit=$?"`

```
wrote <仓库根目录>/evidence/S6/rescore/summary.md
S4-2 满足, S4-3 满足, S4-4 满足; checklist 119 pass 0 fail; failed cases: none
exit=0
```

## `../expected_change_table.py`：逐格改动表（`../expected_change.md`）

命令：`python3 evidence/S6/expected_change_table.py > /dev/null ; echo "exit=$?"`

```
COUNTS {'must_not_include': 18, 'rationale': 19} other columns changed: 0
exit=0
```
