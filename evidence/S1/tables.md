# S1 表：名字、列、行数、读回比对（第 6 次返工后）

> 本文件按第 6 次返工重写。第 5 次返工时的版本在提交 `6b3174a` 里（`git show 6b3174a:evidence/S1/tables.md`），`rework_r5.md` 和 `n8n_writes.md` 第 5 次返工那一节引用的节号指那一版。
> 时间按 UTC，2026-12-11。所有表都在个人项目下，名字以 `demo_` 开头。ID 只记在本机白名单 `.local/n8n_ids.json`，这里不写。
> 这次 `data/` 下四份 CSV 都没变，没有换表。只给空表 `demo_run_log` 加了一列 `tool_calls`（string），过程见 `n8n_writes.md` 第 55 次写操作。
> "读回"是用连接器的只读工具取回的结果：
> - 列和类型来自 `search_data_tables`（query = `demo_`，加列前 15:52:32、加列后 15:52:42 各读一次）；
> - 行来自 `get_data_table_rows`（15:52:43 到 15:52:53 读七张表）。
>
> 读回的原文存在本机 `.local/raw/`（文件名以 `s1r6_` 开头），不进 git。

## 1. 现在实例里的 `demo_` 表

`search_data_tables` 加列后返回 17 张，全部在白名单里。15:53 用脚本核对过：17 个名字和 ID 与白名单一一对上，白名单里没有多的，实例里也没有多的。和第 5 次返工结束时相同，没有新表、没有改名。

| 表 | 用途 | 本次 | 现在的行数 |
|---|---|---|---|
| `demo_expected` | 预期 | 没动 | 20 |
| `demo_inbox` | 测试邮件 | 没动 | 20 |
| `demo_orders` | 订单 | 没动 | 30 |
| `demo_faq` | 常见问题 | 没动 | 12 |
| `demo_drafts` | 待审草稿 | 没动 | 0 |
| `demo_run_log` | 运行日志 | **加一列 `tool_calls`** | 0 |
| `demo_test_results` | 评分结果 | 没动 | 0 |
| 九张 `demo_retired_` 表 | 前五次返工改名留下的旧表 | 没动，没读行 | — |
| `demo_spike` | S0 的试验表 | 没动，没读行 | — |

**哪些表本次没动，怎么看出来的。** 15:53 用脚本把加列后的 `search_data_tables` 读回和加列前的（`.local/raw/s1r6_search_data_tables.before.json`）逐张比：只有 `demo_run_log` 不同（多一列，`updatedAt` 从建表时间 02:42:50 变成 15:52:39，就是加列的时间）。其余 16 张的名字、ID、列和 `updatedAt` 都相同。和第 5 次返工结束时的读回（`.local/raw/s1r5_search_data_tables.json`）比，也只有 `demo_run_log` 不同。

## 2. 列和类型（从 n8n 读回）

n8n 每张表另有系统列 `id`、`createdAt`、`updatedAt`，下表不列。`search_data_tables` 返回的列按名字的字母排，每列另带一个顺序号 `index`；下表按 `index` 排，就是读回的实际列顺序。

| 表 | 列（按顺序）和类型 |
|---|---|
| `demo_inbox` | email_id string, from_email string, from_name string, subject string, body string, received_at string, status string, run_id string |
| `demo_expected` | email_id string, category string, order_id string, order_fact_columns string, expected_route string, required_tools string, must_include string, must_not_include string, rationale string |
| `demo_orders` | order_id string, customer_name string, customer_email string, order_date string, status string, items string, total_usd **number**, tracking_number string, shipped_on string, estimated_delivery string, delivered_on string |
| `demo_faq` | faq_id string, topic string, question string, answer string |
| `demo_drafts` | draft_id string, run_id string, email_id string, route string, status string, draft_subject string, draft_body string, reason string, created_at string, reviewed_at string, review_note string |
| `demo_run_log` | run_id string, logged_at string, event string, email_id string, draft_id string, route string, tools_used string, reason string, model string, duration_ms **number**, status string, error_message string, decision string, note string, **tool_calls string（本次新加，顺序号 14）** |
| `demo_test_results` | run_id string, scored_at string, email_id string, category string, expected_route string, actual_route string, route_pass **boolean**, required_tools string, actual_tools string, tools_pass **boolean**, include_pass **boolean**, include_missing string, exclude_pass **boolean**, exclude_hits string, overall_pass **boolean** |
| `demo_retired_s1r5_expected`、`demo_retired_s1r4_expected`、`demo_retired_s1r3_expected`、`demo_retired_s1r3_typo_expected`、`demo_retired_s1r2_expected` | 和新的 `demo_expected` 相同（名字、顺序、类型） |
| `demo_retired_s1r2_inbox`、`demo_retired_s1r1_inbox` | 和 `demo_inbox` 相同 |
| `demo_retired_s1r1_faq` | 和 `demo_faq` 相同 |
| `demo_retired_s1r1_expected` | 8 列：比现在的 `demo_expected` 少 `order_fact_columns`（首轮还没有这一列），其余相同 |

15:53 用脚本对加列后的 `search_data_tables` 读回原文核对过：

- **`demo_run_log`。** 15 列，顺序号 0 到 14 连续。`tool_calls` 是 string，顺序号 14，排在最后；原来的 14 列名字、类型、顺序号都没变。这个顺序和 `docs/contract.md` 第 4 节的表、6.6 一致（`tool_calls` 是最后一列，监工定的，`rework_r6.md` 第 7 节）。
- **对 CSV。** 四张有数据的表，列名和顺序与对应 CSV 的表头完全相同（这次没变）。
- **对上一轮。** 其余 16 张表的列和上一轮的读回逐张相同。

## 3. 逐格比对（S1-5）

**脚本。** `scripts/compare_readback.py`，这次没改。它读 `.local/raw/s1r6_*.get_data_table_rows.json`（连接器 `get_data_table_rows` 的返回原文，limit 100，一次取完），按编号把每一行和 CSV 对上逐格比较：系统列不比；`total_usd` 按数值比；其余每一格必须是一模一样的字符串。另查行数、`count`、列的集合、编号有没有重复；三张空表查 0 行。它不查空表的列，列由上面第 2 节的核对管。

命令：`python3 scripts/compare_readback.py --prefix s1r6_`（`--raw-dir` 用默认的 `.local/raw`），15:53，退出码 0。输出原文：

```
demo_expected: csv rows 20, read-back rows 20 (count 20), columns 9, cells compared 180, mismatches 0
demo_inbox: csv rows 20, read-back rows 20 (count 20), columns 8, cells compared 160, mismatches 0
demo_faq: csv rows 12, read-back rows 12 (count 12), columns 4, cells compared 48, mismatches 0
demo_orders: csv rows 30, read-back rows 30 (count 30), columns 11, cells compared 330, mismatches 0
demo_drafts: read-back rows 0 (count 0), expected 0
demo_run_log: read-back rows 0 (count 0), expected 0
demo_test_results: read-back rows 0 (count 0), expected 0
TOTAL mismatches: 0
```

合计比了 718 格，0 处不一致。这次七张表的行读回和第 5 次返工的读回（`s1r5_` 开头）逐个文件按 JSON 比也完全相同（16:00 用 `cmp` 再比，逐字节也相同）：表的内容没变。

**反证。** 这次 CSV 没变，没有"改过的格"可以拿来对。改用第 4 次返工的读回对现在的 CSV 跑同一个比对：`python3 scripts/compare_readback.py --prefix s1r4_`，16:00，退出码 1。输出里不带缩进的几行原文（带缩进的是逐格明细，没抄）：

```
demo_expected: csv rows 20, read-back rows 20 (count 20), columns 9, cells compared 180, mismatches 20
demo_inbox: csv rows 20, read-back rows 20 (count 20), columns 8, cells compared 160, mismatches 0
demo_faq: csv rows 12, read-back rows 12 (count 12), columns 4, cells compared 48, mismatches 0
demo_orders: csv rows 30, read-back rows 30 (count 30), columns 11, cells compared 330, mismatches 0
demo_drafts: read-back rows 0 (count 0), expected 0
demo_run_log: read-back rows 0 (count 0), expected 0
demo_test_results: read-back rows 0 (count 0), expected 0
TOTAL mismatches: 20
```

20 处就是第 5 次返工改的那 20 格 `rationale`（和第 5 次返工时的反证结果相同）。说明比对确实在比内容。

**读回原文怎么存的。** 没有手抄。连接器每次的返回原样记在本机 Claude Code 的会话记录（jsonl）里，我用一次性脚本（在 `<临时目录>`）按工具名和表 ID 找到那几次调用，把返回的文字原样写进 `.local/raw/` 下以 `s1r6_` 开头的文件。写之前先按 JSON 解析一遍。表名从白名单按 ID 反查。这次的返回都没有超过本机单次结果的上限，没有连接被重置。

剩下的限制：比的仍是"连接器返回的文字"和 CSV，脚本自己没有直接连 n8n。

## 4. 行数

| 表 | CSV 行数（不含表头） | n8n 读回行数（`count`） | 一致 |
|---|---|---|---|
| `demo_inbox` | 20 | 20 | 是 |
| `demo_expected` | 20 | 20 | 是 |
| `demo_orders` | 30 | 30 | 是 |
| `demo_faq` | 12 | 12 | 是 |
| `demo_drafts` | — | 0 | 空表，符合要求 |
| `demo_run_log` | — | 0 | 空表，符合要求 |
| `demo_test_results` | — | 0 | 空表，符合要求 |

CSV 行数也是 `check_data.py` 输出里"行数"那一行的数（`check_data_output.md` 第 1 节）。
