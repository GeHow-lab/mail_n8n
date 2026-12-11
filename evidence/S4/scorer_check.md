# S4 评分工作流核对（`scripts/check_scorer.py`）

`scripts/check_scorer.py`（Python 3.9，只用标准库）在导出 `workflows/02_test_scorer.json` 上查 S4-1、S4-7 说的几件事：

1. 没有模型节点（类型以 `@n8n/n8n-nodes-langchain.` 开头，或类型名里有 `anthropic`、`openai`）。
2. `Score Batch` 的代码里，`scripts/scoring.js` 的 PURE FUNCTIONS 部分（从带 `PURE FUNCTIONS (start)` 的那一行到带 `PURE FUNCTIONS (end)` 的那一行，两行都算）逐字出现恰好 1 次；不一致时打印第一处不同的行。
3. 每个数据表节点的表引用都是写死的表名（`mode` 是 `name`，值不是表达式），都在五张之内：`demo_inbox`、`demo_expected`、`demo_drafts`、`demo_run_log`、`demo_test_results`；列出每个节点的表名、操作、从重置入口走不走得到。
4. 从 `Reset Demo Data?` 的 true 输出走得到的数据表节点：表名都以 `demo_` 开头，（表，操作）正好是 `demo_inbox` 改行、`demo_drafts`、`demo_run_log`、`demo_test_results` 删行这四件；从 false 输出（评分）走得到的数据表节点只读行或加行。
5. `Scorer Settings` 导出时的值：`run_id` 空，`reset_demo_data` 是 `false`。

退出码：0 全部通过；1 有问题；2 参数或文件错误。

## 1. 在导出上

命令：`python3 scripts/check_scorer.py ; echo "exit=$?"`（默认读 `workflows/02_test_scorer.json` 和 `scripts/scoring.js`）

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

## 2. 三个坏样本

生成：`python3 evidence/S4/scorer_bad_samples.py <临时目录>`，从 `workflows/02_test_scorer.json` 各改一处，写到系统临时目录（本机是本会话的 scratchpad，在 `/private/tmp` 下），不进仓库。

```
wrote <临时目录>/bad1_model_node.json
wrote <临时目录>/bad2_reset_table.json
wrote <临时目录>/bad3_code_char.json
```

### bad1_model_node：加一个模型节点（Anthropic 聊天模型，不接线）

命令：`python3 scripts/check_scorer.py <临时目录>/bad1_model_node.json ; echo "exit=$?"`

```
model nodes: Claude Model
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
FAIL model node: Claude Model
FAILED: 1 problem(s)
exit=1
```

### bad2_reset_table：重置节点 `Delete All Drafts` 的表名 `demo_drafts` 改成 `drafts`

命令：`python3 scripts/check_scorer.py <临时目录>/bad2_reset_table.json ; echo "exit=$?"`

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
| Delete All Drafts | drafts | deleteRows | yes |
| Delete All Run Log Rows | demo_run_log | deleteRows | yes |
| Delete All Test Results | demo_test_results | deleteRows | yes |
defaults in Scorer Settings: run_id='' reset_demo_data=False
FAIL Delete All Drafts: table drafts is not one of the five allowed tables
FAIL Delete All Drafts: reset touches drafts, which does not start with demo_
FAIL reset entry does [('demo_inbox', 'update'), ('demo_run_log', 'deleteRows'), ('demo_test_results', 'deleteRows'), ('drafts', 'deleteRows')], expected [('demo_drafts', 'deleteRows'), ('demo_inbox', 'update'), ('demo_run_log', 'deleteRows'), ('demo_test_results', 'deleteRows')]
FAILED: 3 problem(s)
exit=1
```

### bad3_code_char：`Score Batch` 的评分代码改一个字符（第一处 `u2212` 改成 `u2213`）

命令：`python3 scripts/check_scorer.py <临时目录>/bad3_code_char.json ; echo "exit=$?"`

```
model nodes: none
scoring code: PURE FUNCTIONS part of scripts/scoring.js (26612 characters) found 0 time(s) in Score Batch
  first difference at line 12 of the block:
    scoring.js: 'var SCORING_DASH_RE = /[\\p{Pd}\\u2212]/gu;'
    workflow:   'var SCORING_DASH_RE = /[\\p{Pd}\\u2213]/gu;'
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
FAIL scoring code in Score Batch differs from scripts/scoring.js
FAILED: 1 problem(s)
exit=1
```

## 3. 评分代码写进 n8n 的经过（每次写完都取回核对）

写操作编号见 `n8n_writes.md`。核对的办法：取回工作流，`Score Batch` 的代码和本机拼好的代码（PURE FUNCTIONS 部分加外壳）逐字比，再脱敏成临时导出跑 `check_scorer.py`。

| 写操作 | 发了什么 | 取回核对 |
|---|---|---|
| W4 | 评分代码，照 JSON 的规矩转义 | **不一致**：存下来的比该有的短 240 个字符。原因：代码里有 48 处 `\uXXXX` 写法（正则和字符表里的 Unicode 字符，例如 `\u2212`），n8n 存的时候把它们换成了字符本身（`\u2212` 变成了减号 `−`）。不是抄错：调用参数里发出去的是对的 |
| W5 | 试写法：`Score Batch` 临时放 6 行注释，每行一种写法 | `\u2212` 被换成字符；`\\u2212`（两个反斜杠）原样存下两个反斜杠；`\u005Cu2212` 存成 `\u2212`（服务器只换一遍，`\u005C` 是反斜杠）；`\u{2212}`、`\u0009`（控制字符）、`\x41` 原样存下 |
| W6 | 只把 `Summary` 的位置、`Check Run Id` 的 mode 设成原值 | `Score Batch` 存的文字没变：改别的节点不会再换一遍 |
| W7 | 评分代码，48 处（控制字符 `\u0009`、`\u000A` 到 `\u000D`、`\u0085` 之外的 `\uXXXX`）改用 `\u005CuXXXX` 发 | **一致**：取回的代码和本机拼好的 27927 个字符逐字相同；`check_scorer.py` 找到 PURE FUNCTIONS 部分 1 次 |

W8（加重置入口和便签）之后、定稿导出上都又跑了一次 `check_scorer.py`，PURE FUNCTIONS 部分都是 1 次（第 1 节）。

这件事对以后改评分代码的人有用：通过连接器写含 `\uXXXX` 的代码，写完一定要取回比一次。在 n8n 界面里粘贴代码不经过这一步，不受影响。

## 4. 交付前重跑

第 3 轮之后，用最后一次取回的原始内容重新脱敏出 `workflows/02_test_scorer.json`（和仓库里的逐字节相同，`export.md`），再跑一遍第 1、2 节的命令：在导出上 `exit=0`，三个坏样本（重新生成）各 `exit=1`，四份输出和上面第 1、2 节记的逐行相同（只差 `exit=` 那一行是我加的），所以不再重抄。
