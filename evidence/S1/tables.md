# S1 七张表：列、行数、读回摘录

> 时间按 UTC，2026-12-11。七张表都建在个人项目下（和作品文件夹同一个项目；数据表不进文件夹），名字以 `demo_` 开头。ID 只记在本机白名单 `.local/n8n_ids.json`，这里不写。
> "读回"指建表灌数之后用连接器的只读工具取回的结果：列和类型来自 `search_data_tables`（query = `demo_`），行来自 `get_data_table_rows`。

## 1. 列和类型（从 n8n 读回）

n8n 每张表另有系统列 `id`、`createdAt`、`updatedAt`，下表不列。日期和时间一律存成字符串（contract 第 6 节的理由：读回来和写进去一字不差）。

| 表 | 列（按顺序）和类型 |
|---|---|
| `demo_inbox` | email_id string, from_email string, from_name string, subject string, body string, received_at string, status string, run_id string |
| `demo_expected` | email_id string, category string, order_id string, expected_route string, required_tools string, must_include string, must_not_include string, rationale string |
| `demo_orders` | order_id string, customer_name string, customer_email string, order_date string, status string, items string, total_usd **number**, tracking_number string, shipped_on string, estimated_delivery string, delivered_on string |
| `demo_faq` | faq_id string, topic string, question string, answer string |
| `demo_drafts` | draft_id string, run_id string, email_id string, route string, status string, draft_subject string, draft_body string, reason string, created_at string, reviewed_at string, review_note string |
| `demo_run_log` | run_id string, logged_at string, event string, email_id string, draft_id string, route string, tools_used string, reason string, model string, duration_ms **number**, status string, error_message string, decision string, note string |
| `demo_test_results` | run_id string, scored_at string, email_id string, category string, expected_route string, actual_route string, route_pass **boolean**, required_tools string, actual_tools string, tools_pass **boolean**, include_pass **boolean**, include_missing string, exclude_pass **boolean**, exclude_hits string, overall_pass **boolean** |

读回的列名、顺序、类型和 `docs/contract.md` 第 6 节、四份 CSV 的表头逐一对过，一致。

## 2. 行数对比（S1-5）

| 表 | CSV 行数（不含表头） | n8n 读回行数 | 一致 |
|---|---|---|---|
| `demo_inbox` | 20 | 20 | 是 |
| `demo_expected` | 20 | 20 | 是 |
| `demo_orders` | 30 | 30 | 是 |
| `demo_faq` | 12 | 12 | 是 |
| `demo_drafts` | — | 0 | 空表，符合要求 |
| `demo_run_log` | — | 0 | 空表，符合要求 |
| `demo_test_results` | — | 0 | 空表，符合要求 |

CSV 行数来自 `scripts/check_data.py` 的输出（`check_data_output.md` 第 1 节）。n8n 行数是 `get_data_table_rows`（limit 100）返回的 `count`，四张表都一次取完，没有分页。

内容核对的程度：四张表的读回内容我逐行看过，和 CSV 一致（包括正文里的换行、预期里的反斜杠）。这是人眼比对，没有做逐字节的机器比对，因为连接器的返回只在对话里，没有落成文件。已知的一处形式差别：`total_usd` 是数字列，CSV 里写 `72.00`，读回是 `72`（`134.50` 读回 `134.5`），数值相同。

## 3. 读回摘录（每张表前两行，按编号排序，系统列省略）

`demo_inbox`

| email_id | from_email | from_name | subject | body（换行写成 ⏎） | received_at | status | run_id |
|---|---|---|---|---|---|---|---|
| E-001 | mara.velloway@example.com | Mara Velloway | Where is my order ORD-10412? | Hi,⏎⏎I ordered a linen throw blanket last weekend (order ORD-10412). Could you tell me where it is and when it should arrive?⏎⏎Thanks,⏎Mara | 2026-12-10T08:00:00Z | pending | （空） |
| E-002 | tobias.renk@example.org | Tobias Renk | Was ORD-10425 delivered? | Hello,⏎⏎I've been travelling and just got back. Can you confirm whether my order ORD-10425 was delivered, and on what date? My neighbour may have taken it in.⏎⏎Tobias | 2026-12-10T08:03:00Z | pending | （空） |

`demo_expected`（must_not_include 太长，只摘第一个条件，其余见 CSV）

| email_id | category | order_id | expected_route | required_tools | must_include | must_not_include（首个条件） |
|---|---|---|---|---|---|---|
| E-001 | order_found | ORD-10412 | reply | lookup_order | `TRK-48213097;shipped;December 12\|Dec 12\|2026-12-12\|12 December\|12 Dec` | `re:\btrk-?(?!48213097)\d{6,}\b` |
| E-002 | order_found | ORD-10425 | reply | lookup_order | `delivered;December 5\|Dec 5\|2026-12-05` | `re:\btrk-?(?!43108852)\d{6,}\b` |

`demo_orders`

| order_id | customer_name | customer_email | order_date | status | items | total_usd | tracking_number | shipped_on | estimated_delivery | delivered_on |
|---|---|---|---|---|---|---|---|---|---|---|
| ORD-10401 | Ines Calloway | ines.calloway@example.com | 2026-09-02 | refunded | Stoneware Dinner Plates (set of 4) | 72 | TRK-30418825 | 2026-09-03 | 2026-09-08 | 2026-09-07 |
| ORD-10405 | Rupert Ashgrove | rupert.ashgrove@example.net | 2026-09-12 | delivered | Oak Side Table | 249 | TRK-31207764 | 2026-09-14 | 2026-09-19 | 2026-09-18 |

`demo_faq`

| faq_id | topic | question | answer |
|---|---|---|---|
| FAQ-01 | shipping | How long does delivery take? | Orders leave our warehouse within 2 business days. Standard shipping then takes 3-5 business days; express shipping takes 1-2 business days. You receive a tracking number by email when your order ships. |
| FAQ-02 | shipping | How much does shipping cost? | Standard shipping is free on orders over $75. Orders under $75 pay a flat $6.95 for standard shipping. Express shipping costs $14.95 on any order. |

`demo_drafts`、`demo_run_log`、`demo_test_results`：读回 0 行。

## 4. 两个工具的查法试了一下（只读）

contract 第 7 节建议的查法，用连接器的只读工具按同样的条件取了一次：

| 条件 | 结果 |
|---|---|
| `demo_faq`，topic 等于 `refunds` | 2 行（FAQ-05、FAQ-06） |
| `demo_orders`，order_id 等于 `ORD-10999`（E-004 里那个不存在的订单号） | 0 行 |

这只说明表里的数据配合这种条件能取到对的行；agent 里的数据表工具节点要到 S2 才建、才验证。
