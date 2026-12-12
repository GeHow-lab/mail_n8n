# S5 审批工作流核对（`scripts/check_review.py`）

`scripts/check_review.py`（Python 3.9，只用标准库）在导出 `workflows/03_draft_review.json` 上查 S5-4 和简报补充 1 第 3 点说的几件事：

1. 只有一个触发节点（类型名里带 `trigger` 的节点），类型是 `n8n-nodes-base.formTrigger`。
2. 没有 `@n8n/n8n-nodes-langchain.` 开头的节点类型。
3. 每个数据表节点的表引用是写死的表名（`mode` 是 `name`，值不是表达式）；（表，操作）只能是 `demo_drafts` 取行、`demo_drafts` 改行、`demo_run_log` 加行。
4. 改 `demo_drafts` 的节点：条件要全部满足（`allConditions`），筛选里有 `draft_id` 等于、`status` 等于写死的 `pending_approval`；写的列正好是 `status`、`reviewed_at`、`review_note`。
5. 结束页节点（Form 节点，操作 `completion`）没有出边。
6. `pinData` 是 `{}`，`active` 是 `false`。

退出码：0 全部通过；1 有问题；2 文件读不了。

## 1. 在导出上

命令：`python3 scripts/check_review.py ; echo "exit=$?"`（默认读 `workflows/03_draft_review.json`）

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

## 2. 三个坏样本

生成：`python3 evidence/S5/review_bad_samples.py <tmp>`，`<tmp>` 是 `mktemp -d` 建的系统临时目录（不在仓库里）。每个样本是导出改一处：

| 样本 | 改了什么 |
|---|---|
| `bad1_update_table.json` | `Update Draft` 的表名从 `demo_drafts` 改成 `demo_inbox` |
| `bad2_no_status.json` | 去掉 `Update Draft` 筛选里的 `status` 条件（只剩 `draft_id`） |
| `bad3_model_node.json` | 加一个不连线的 `@n8n/n8n-nodes-langchain.lmChatAnthropic` 节点 `Claude Model` |

### bad1_update_table

命令：`python3 scripts/check_review.py <tmp>/bad1_update_table.json ; echo "exit=$?"`

```
triggers: Review Form (n8n-nodes-base.formTrigger)
model nodes: none
| node | table | operation |
|---|---|---|
| Find Draft | demo_drafts | get |
| Update Draft | demo_inbox | update |
| Write Log | demo_run_log | insert |
form ending Show Result: 0 outgoing connection(s)
pinData: {}; active: false
FAIL Update Draft: demo_inbox update is not allowed
FAILED: 1 problem(s)
exit=1
```

### bad2_no_status

命令：`python3 scripts/check_review.py <tmp>/bad2_no_status.json ; echo "exit=$?"`

```
triggers: Review Form (n8n-nodes-base.formTrigger)
model nodes: none
| node | table | operation |
|---|---|---|
| Find Draft | demo_drafts | get |
| Update Draft | demo_drafts | update |
  Update Draft filter: draft_id eq ={{ $('Count Matches').first().json.found_draft_id }}; writes: review_note, reviewed_at, status
| Write Log | demo_run_log | insert |
form ending Show Result: 0 outgoing connection(s)
pinData: {}; active: false
FAIL Update Draft: the filter needs draft_id eq and status eq pending_approval (literal)
FAILED: 1 problem(s)
exit=1
```

### bad3_model_node

命令：`python3 scripts/check_review.py <tmp>/bad3_model_node.json ; echo "exit=$?"`

```
triggers: Review Form (n8n-nodes-base.formTrigger)
model nodes: Claude Model
| node | table | operation |
|---|---|---|
| Find Draft | demo_drafts | get |
| Update Draft | demo_drafts | update |
  Update Draft filter: draft_id eq ={{ $('Count Matches').first().json.found_draft_id }}; status eq pending_approval; writes: review_note, reviewed_at, status
| Write Log | demo_run_log | insert |
form ending Show Result: 0 outgoing connection(s)
pinData: {}; active: false
FAIL model nodes found: Claude Model
FAILED: 1 problem(s)
exit=1
```

结论：导出退出 0，三个坏样本都退出 1，各自报出改的那一处。
