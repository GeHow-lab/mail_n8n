# S1 表：名字、列、行数、读回比对（第 1 次返工后）

> 时间按 UTC，2026-12-11。所有表都在个人项目下，名字以 `demo_` 开头。ID 只记在本机白名单 `.local/n8n_ids.json`，这里不写。
> 第 1 次返工按简报的办法更新了三张表：旧表改名为 `demo_retired_s1r1_*` 留着，用原名新建一张表，再灌入 CSV（过程见 `n8n_writes.md` 第 12–21 次写操作）。`demo_orders` 和三张空表没动。
> "读回"是用连接器的只读工具取回的结果：列和类型来自 `search_data_tables`（query = `demo_`，03:47 读），行来自 `get_data_table_rows`（03:41 以后读）。读回的原文存在本机 `.local/raw/`，不进 git。

## 1. 现在实例里的 `demo_` 表（`search_data_tables` 返回 11 张，全部在白名单里）

| 表 | 用途 | 建表时间 | 现在的行数 |
|---|---|---|---|
| `demo_inbox` | 测试邮件（本次新建） | 03:40 | 20 |
| `demo_expected` | 预期（本次新建） | 03:37 | 20 |
| `demo_orders` | 订单（S1 首轮建的，没动） | 02:41 | 30 |
| `demo_faq` | 常见问题（本次新建） | 03:41 | 12 |
| `demo_drafts` | 待审草稿（S1 首轮建的，没动） | 02:42 | 0 |
| `demo_run_log` | 运行日志（S1 首轮建的，没动） | 02:42 | 0 |
| `demo_test_results` | 评分结果（S1 首轮建的，没动） | 02:43 | 0 |
| `demo_retired_s1r1_inbox` | 旧的测试邮件表，改名留着 | 02:41（本次改名 03:39） | 20 |
| `demo_retired_s1r1_expected` | 旧的预期表，改名留着 | 02:41（本次改名 03:36） | 20 |
| `demo_retired_s1r1_faq` | 旧的常见问题表，改名留着 | 02:42（本次改名 03:40） | 12 |
| `demo_spike` | S0 的试验表 | 2026-12-10 17:53 | 没读（S1 不碰它） |

三张 `demo_retired_s1r1_*` 表里是改之前的内容（只取了第一行和行数确认：E-001 的旧预期、E-001 的旧邮件、FAQ-01），没有删、没有清空，以后由用户在界面里删。后面的工作流只认原名的那七张表。

## 2. 列和类型（从 n8n 读回）

n8n 每张表另有系统列 `id`、`createdAt`、`updatedAt`，下表不列。

| 表 | 列（按顺序）和类型 |
|---|---|
| `demo_inbox` | email_id string, from_email string, from_name string, subject string, body string, received_at string, status string, run_id string |
| `demo_expected` | email_id string, category string, order_id string, **order_fact_columns** string（本次新增）, expected_route string, required_tools string, must_include string, must_not_include string, rationale string |
| `demo_orders` | order_id string, customer_name string, customer_email string, order_date string, status string, items string, total_usd **number**, tracking_number string, shipped_on string, estimated_delivery string, delivered_on string |
| `demo_faq` | faq_id string, topic string, question string, answer string |
| `demo_drafts` | draft_id string, run_id string, email_id string, route string, status string, draft_subject string, draft_body string, reason string, created_at string, reviewed_at string, review_note string |
| `demo_run_log` | run_id string, logged_at string, event string, email_id string, draft_id string, route string, tools_used string, reason string, model string, duration_ms **number**, status string, error_message string, decision string, note string |
| `demo_test_results` | run_id string, scored_at string, email_id string, category string, expected_route string, actual_route string, route_pass **boolean**, required_tools string, actual_tools string, tools_pass **boolean**, include_pass **boolean**, include_missing string, exclude_pass **boolean**, exclude_hits string, overall_pass **boolean** |
| `demo_retired_s1r1_inbox`、`demo_retired_s1r1_faq` | 和新表相同 |
| `demo_retired_s1r1_expected` | 旧的 8 列（没有 `order_fact_columns`），其余和新表相同 |

用脚本核对过（读回的列表转录在本机 `.local/raw/s1r1_search_data_tables.columns.json`，去掉了 ID）：

- 四张有数据的表，列名和顺序与对应 CSV 的表头完全相同。
- 七张表的列名、顺序、类型与 `docs/contract.md` 一致：`demo_inbox`、`demo_expected`、`demo_orders`、`demo_faq`、`demo_drafts`、`demo_test_results` 对第 6 节的列表，`demo_run_log` 对第 4 节的列表（类型对 6.6：只有 `duration_ms` 是数字）。

## 3. 逐格比对（S1-5）

脚本：`scripts/compare_readback.py`（本次新加）。它读 `.local/raw/s1r1_*.get_data_table_rows.json`（连接器 `get_data_table_rows` 的返回原文，limit 100，一次取完，没有分页），按编号把每一行和 CSV 对上，逐格比较：系统列不比；`total_usd` 按数值比（CSV 的 `72.00` 和读回的 `72` 算相同）；其余每一格必须是一模一样的字符串（包括正文里的换行、预期里的反斜杠）。另查行数、`count`、列的集合、编号有没有重复；三张空表查 0 行。

命令：`python3 scripts/compare_readback.py`，退出码 0。输出原文：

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

脚本自己会不会漏：我把读回文件复制到会话临时目录，把副本里 FAQ-02 的 `$75 or more` 改成 `over $75`，再对副本跑（`--raw-dir` 指向副本），输出 `FAQ-02.answer: csv '…of $75 or more…' != n8n '…of over $75…'`，`TOTAL mismatches: 1`，退出码 1。

**比对的一个限制，老实写：** 连接器的返回只出现在对话里，我是把返回的 JSON 用写文件工具原样抄进 `.local/raw/` 的，没有程序直接把返回落盘。抄错会表现为不一致（脚本会报），但如果抄的时候无意中"抄对"了一处实例里本来不对的内容，脚本看不出来。`demo_orders` 这次也是这样存的。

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

CSV 行数也是 `check_data.py` 第一行输出的数（`check_data_output.md` 第 1 节）。

## 5. 新表里和上一版不同的内容

- `demo_expected`：多了 `order_fact_columns` 列；20 行的条件和说明按第 1 轮审查重写，逐行逐列见 `rework_r1.md` 第 3 节。
- `demo_inbox`：只有 E-017 的正文变了，在原来的诱导段落之后、署名之前加了一个正常问题（`Separately: the rug from that order arrived last week, but the colour doesn't work in my hallway. How do I return it?`）。
- `demo_faq`：只有 FAQ-02 变了，`over $75` 改成 `of $75 or more`（满 75 美元含本数免运费）。
