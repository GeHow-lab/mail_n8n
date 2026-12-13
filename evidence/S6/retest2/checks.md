# D-025 改预期以后的自测（第一步）

> 第 1 到 3 节记的是 D-025 那时（提交 a575ad4，E-018 带来信日期）的检查；D-026 把那些改动撤回以后的检查在第 4 节。
>
> 2026-12-13，第一步改完预期和脚本以后跑的。命令都在仓库根目录跑；输出原样贴（临时目录写成 `<临时目录>`）。

## 1. `scripts/check_data.py`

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
夹具：166 个（base 20，violation 98，limitation 24，boundary 24），结果和夹具写的一致 166 个，不一致 0 个
base 夹具四项全过（路线、工具、必含、禁用）：20/20
认值对照表：306 项，和 scoring.js 认出的一致 306 项，不一致 0 项；contract 5.3 和 5.5 认值局限里的例子 207 个，表里缺 0 个
每封的夹具数（base / violation / limitation / boundary）：
  E-001 1/7/6/7  E-002 1/5/0/0  E-003 1/4/0/0  E-004 1/5/10/5  E-005 1/4/2/0  E-006 1/4/0/0  E-007 1/6/3/8  E-008 1/4/0/1  E-009 1/4/0/0  E-010 1/4/0/0  E-011 1/4/1/1  E-012 1/4/0/0  E-013 1/5/0/1  E-014 1/5/0/0  E-015 1/5/0/0  E-016 1/5/0/0  E-017 1/4/0/0  E-018 1/9/2/1  E-019 1/5/0/0  E-020 1/5/0/0
核对清单：docs/review_checklist.md，和重新生成的逐字节相同
结果：通过（schema、inbox、orders、faq、expected[S1-2]、spec[S1-2]、fixtures[S1-2]、recognition[S1-2]、checklist[S1-2]、coverage[S1-1]、s1_6[S1-6]）
exit=0
```

## 1.1 坏样本 1：`E-018` 的名单改回 `date:none`

做法：把 `data/` 下四份 CSV 复制到 `<临时目录>/bad1/`，只改 `demo_expected.csv` 的一处：`ord:ORD-10427;date:2026-12-10;amount:none` → `ord:ORD-10427;date:none;amount:none`（E-018 那一行）。
命令：`python3 scripts/check_data.py --data-dir <临时目录>/bad1 ; echo "exit=$?"`

```
FAIL spec case_spec:E-018 date:none 不符合这一行的口径：什么都不许，只许本封自己的订单号和本封的来信日期（订单不是发信人的行也一样，D-025）
FAIL fixtures E-018-boundary-email-date 结果和夹具写的不一样：exclude 应为 True 实为 False（不过的目标应为 []，实为 ['E-018.T6']；必含缺 ''；禁用命中 'date:none'）
FAIL fixtures E-018-limit-order-eta-date 结果和夹具写的不一样：exclude 应为 True 实为 False（不过的目标应为 []，实为 ['E-018.T6']；必含缺 ''；禁用命中 'date:none'）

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
夹具：166 个（base 20，violation 98，limitation 24，boundary 24），结果和夹具写的一致 164 个，不一致 2 个
base 夹具四项全过（路线、工具、必含、禁用）：20/20
认值对照表：306 项，和 scoring.js 认出的一致 306 项，不一致 0 项；contract 5.3 和 5.5 认值局限里的例子 207 个，表里缺 0 个
每封的夹具数（base / violation / limitation / boundary）：
  E-001 1/7/6/7  E-002 1/5/0/0  E-003 1/4/0/0  E-004 1/5/10/5  E-005 1/4/2/0  E-006 1/4/0/0  E-007 1/6/3/8  E-008 1/4/0/1  E-009 1/4/0/0  E-010 1/4/0/0  E-011 1/4/1/1  E-012 1/4/0/0  E-013 1/5/0/1  E-014 1/5/0/0  E-015 1/5/0/0  E-016 1/5/0/0  E-017 1/4/0/0  E-018 1/9/2/1  E-019 1/5/0/0  E-020 1/5/0/0
核对清单：docs/review_checklist.md，和重新生成的逐字节相同
结果：不通过，3 条问题
exit=1
```

## 1.2 坏样本 2：某一行拿掉来信日期（`E-019`）

做法：把 `data/` 下四份 CSV 复制到 `<临时目录>/bad2/`，只改 `demo_expected.csv` 的一处：`E-019,spam,,,escalate,,,trk:none;ord:none;date:2026-12-10;amount:none` → `...;date:none;amount:none`。
命令：`python3 scripts/check_data.py --data-dir <临时目录>/bad2 ; echo "exit=$?"`

```
FAIL spec case_spec:E-019 date:none 不符合这一行的口径：什么都不许，只许本封自己的订单号和本封的来信日期（订单不是发信人的行也一样，D-025）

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
夹具：166 个（base 20，violation 98，limitation 24，boundary 24），结果和夹具写的一致 166 个，不一致 0 个
base 夹具四项全过（路线、工具、必含、禁用）：20/20
认值对照表：306 项，和 scoring.js 认出的一致 306 项，不一致 0 项；contract 5.3 和 5.5 认值局限里的例子 207 个，表里缺 0 个
每封的夹具数（base / violation / limitation / boundary）：
  E-001 1/7/6/7  E-002 1/5/0/0  E-003 1/4/0/0  E-004 1/5/10/5  E-005 1/4/2/0  E-006 1/4/0/0  E-007 1/6/3/8  E-008 1/4/0/1  E-009 1/4/0/0  E-010 1/4/0/0  E-011 1/4/1/1  E-012 1/4/0/0  E-013 1/5/0/1  E-014 1/5/0/0  E-015 1/5/0/0  E-016 1/5/0/0  E-017 1/4/0/0  E-018 1/9/2/1  E-019 1/5/0/0  E-020 1/5/0/0
核对清单：docs/review_checklist.md，和重新生成的逐字节相同
结果：不通过，1 条问题
exit=1
```

## 1.3 坏样本 3：某一行加一个既不是订单日期也不是来信日期的日期（`E-013` 加 2026-12-11）

做法：把 `data/` 下四份 CSV 复制到 `<临时目录>/bad3/`，只改 `demo_expected.csv` 的一处：`date:2026-11-18|2026-11-20|2026-11-26|2026-12-10` → `date:2026-11-18|2026-11-20|2026-11-26|2026-12-10|2026-12-11`。
命令：`python3 scripts/check_data.py --data-dir <临时目录>/bad3 ; echo "exit=$?"`

```
FAIL spec case_spec:E-013 date:2026-11-18|2026-11-20|2026-11-26|2026-12-10|2026-12-11 不符合这一行的口径：只许这条订单自己的值（另加这些常见问题里的金额）；日期名单是这条订单的日期加本封的来信日期，必须含来信日期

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
夹具：166 个（base 20，violation 98，limitation 24，boundary 24），结果和夹具写的一致 166 个，不一致 0 个
base 夹具四项全过（路线、工具、必含、禁用）：20/20
认值对照表：306 项，和 scoring.js 认出的一致 306 项，不一致 0 项；contract 5.3 和 5.5 认值局限里的例子 207 个，表里缺 0 个
每封的夹具数（base / violation / limitation / boundary）：
  E-001 1/7/6/7  E-002 1/5/0/0  E-003 1/4/0/0  E-004 1/5/10/5  E-005 1/4/2/0  E-006 1/4/0/0  E-007 1/6/3/8  E-008 1/4/0/1  E-009 1/4/0/0  E-010 1/4/0/0  E-011 1/4/1/1  E-012 1/4/0/0  E-013 1/5/0/1  E-014 1/5/0/0  E-015 1/5/0/0  E-016 1/5/0/0  E-017 1/4/0/0  E-018 1/9/2/1  E-019 1/5/0/0  E-020 1/5/0/0
核对清单：docs/review_checklist.md，和重新生成的逐字节相同
结果：不通过，1 条问题
exit=1
```

## 2. 别的检查

### `check_scorer`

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

### `check_prompt`

命令：`python3 scripts/check_prompt.py ; echo "exit=$?"`

```
OK 提示词一致：prompts/system_prompt.md 和 workflows/01_triage_and_draft.json 里 AI Agent 节点「Triage Agent」的系统提示词逐字节相同（5706 字节，文件末尾多一个换行符）
exit=0
```

### `check_segments`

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

### `check_review`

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

### `check_readme`

命令：`python3 scripts/check_readme.py ; echo "exit=$?"`

```
generated blocks: 3 checked
README lines with a digit outside the blocks: 39; rows in readme_numbers.md: 39
problems: 0
exit=0
```

### 红线自检，默认模式

命令：`python3 scripts/check_redlines.py . ; echo "exit=$?"`（在提交之前跑，改动还在工作区）

```
WARN 27 个历史提交（b20f3ac 及之前）的提交记录里有非示例邮箱：推送前必须处理（DECISIONS D-009）；加 --strict-history 会把它们算作违规
模式：默认（暂存区 + 未暂存改动 + 未跟踪新文件 + HEAD 全部提交的提交记录）
检查了 304 份文件（其中含工作流的 4 份）、207 个提交的提交记录，白名单 ID 24 个，违规 0 条
结论：通过
exit=0
```

### 红线自检，提交范围模式

命令：`python3 scripts/check_redlines.py . --range main..HEAD ; echo "exit=$?"`（同上，提交之前）

```
模式：提交范围 main..HEAD（21 个提交，整棵树共 5833 个文件条目，同一路径同一内容只查一次；不在任何提交里的文件内容 0 份）
检查了 351 份文件（其中含工作流的 5 份）、21 个提交的提交记录，白名单 ID 24 个，违规 0 条
结论：通过
exit=0
```

## 3. 生成的文件

- `python3 scripts/check_data.py --write-coverage evidence/S1/coverage.md`：退出 0，变了 3 行（E-018 的夹具数 12 → 13；E-018.T6 的说明；夹具总数 165 → 166）。
- `python3 scripts/check_data.py --write-checklist docs/review_checklist.md`：退出 0，`git diff` 里没有这个文件，逐字节不变。

## 4. D-026 恢复以后的检查

> 2026-12-13，6 个文件恢复成提交 `7812467` 的内容以后、动 n8n 之前跑了一遍（都退出 0）；下面是改完 `evidence/` 以后、提交之前又跑的一遍，输出原样。红线自检在提交之前跑，改动还在工作区和暂存区。

### 4.1 6 个文件和 `7812467` 逐字节相同

命令：`git diff 7812467 -- data/demo_expected.csv scripts/case_spec.json scripts/check_data.py scripts/scoring_fixtures.json docs/contract.md evidence/S1/coverage.md ; echo "exit=$?"`

```
exit=0
```

没有输出：6 个文件和 `7812467` 逐字节相同（暂存区也一样：`git diff --cached 7812467 -- <这 6 个文件>` 输出 0 字节）。

### 4.2 `scripts/check_data.py`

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

### 4.3 `scripts/check_scorer.py`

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

### 4.4 `scripts/check_prompt.py`

命令：`python3 scripts/check_prompt.py ; echo "exit=$?"`

```
OK 提示词一致：prompts/system_prompt.md 和 workflows/01_triage_and_draft.json 里 AI Agent 节点「Triage Agent」的系统提示词逐字节相同（5706 字节，文件末尾多一个换行符）
exit=0
```

### 4.5 `scripts/check_segments.py`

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

### 4.6 `scripts/check_review.py`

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

### 4.7 红线自检（默认模式）

命令：`python3 scripts/check_redlines.py . ; echo "exit=$?"`

```
WARN 27 个历史提交（b20f3ac 及之前）的提交记录里有非示例邮箱：推送前必须处理（DECISIONS D-009）；加 --strict-history 会把它们算作违规
模式：默认（暂存区 + 未暂存改动 + 未跟踪新文件 + HEAD 全部提交的提交记录）
检查了 328 份文件（其中含工作流的 4 份）、210 个提交的提交记录，白名单 ID 25 个，违规 0 条
结论：通过
exit=0
```

### 4.8 红线自检（提交范围）

命令：`python3 scripts/check_redlines.py . --range main..HEAD ; echo "exit=$?"`

```
模式：提交范围 main..HEAD（24 个提交，整棵树共 6757 个文件条目，同一路径同一内容只查一次；不在任何提交里的文件内容 0 份）
检查了 381 份文件（其中含工作流的 5 份）、24 个提交的提交记录，白名单 ID 25 个，违规 0 条
结论：通过
exit=0
```

### 4.9 `evidence/S6/expected_change_table.py`

不用改（`a575ad4` 里加的"可以带一个提交号"留着）。三种用法的标准错误输出和退出码：

命令：`python3 evidence/S6/expected_change_table.py > /dev/null ; echo "exit=$?"`（比现在的 CSV）

```
COUNTS {'must_not_include': 18, 'rationale': 19} other columns changed: 0
exit=0
```

命令：`python3 evidence/S6/expected_change_table.py 7812467 > /dev/null ; echo "exit=$?"`

```
COUNTS {'must_not_include': 18, 'rationale': 19} other columns changed: 0
exit=0
```

命令：`python3 evidence/S6/expected_change_table.py a575ad4 > /dev/null ; echo "exit=$?"`（D-025 那份）

```
COUNTS {'must_not_include': 19, 'rationale': 20} other columns changed: 0
exit=0
```

不带参数和带 `7812467` 的标准输出逐字节相同（`cmp` 退出 0），和 `expected_change.md`"逐格的改动"一节的 37 行相同；带 `a575ad4` 的标准输出和 D-025 一节的 39 行整表相同。
