# S1 表：名字、列、行数、读回比对（第 3 次返工后）

> 本文件按第 3 次返工重写。第 2 次返工时的版本在提交 `5c374d0` 里（`git show 5c374d0:evidence/S1/tables.md`），`rework_r2.md` 和 `n8n_writes.md` 第 2 次返工那一节引用的节号指那一版。
> 时间按 UTC，2026-12-11。所有表都在个人项目下，名字以 `demo_` 开头。ID 只记在本机白名单 `.local/n8n_ids.json`，这里不写。
> 这次只有 `data/demo_expected.csv` 变了，所以只换了 `demo_expected` 一张表：旧表改名留着，按原名新建，再灌入 CSV。第一次灌表抄错了一格，那张也改名留着，再建一张重灌（过程见 `n8n_writes.md` 第 31–42 次写操作）。`demo_inbox`、`demo_orders`、`demo_faq` 和三张空表没动。
> "读回"是用连接器的只读工具取回的结果：
> - 列和类型来自 `search_data_tables`（query = `demo_`，11:09:50 读）；
> - 行来自 `get_data_table_rows`（11:09:07 到 11:09:13 读七张表，11:09:50、11:09:51 各读一行旧表）。
>
> 读回的原文存在本机 `.local/raw/`（文件名以 `s1r3_` 开头），不进 git。

## 1. 现在实例里的 `demo_` 表

`search_data_tables` 返回 15 张，全部在白名单里。11:10:14 用脚本核对过：15 个名字和 ID 与白名单一一对上。

| 表 | 用途 | 建表时间 | 现在的行数 |
|---|---|---|---|
| `demo_expected` | 预期（本次新建，第二次建的那张） | 11:05 | 20 |
| `demo_inbox` | 测试邮件（第 2 次返工建的，本次没动） | 09:05 | 20 |
| `demo_orders` | 订单（S1 首轮建的，没动） | 02:41 | 30 |
| `demo_faq` | 常见问题（第 1 次返工建的，没动） | 03:41 | 12 |
| `demo_drafts` | 待审草稿（S1 首轮建的，没动） | 02:42 | 0 |
| `demo_run_log` | 运行日志（S1 首轮建的，没动） | 02:42 | 0 |
| `demo_test_results` | 评分结果（S1 首轮建的，没动） | 02:43 | 0 |
| `demo_retired_s1r3_typo_expected` | 本次第一次建的 `demo_expected`，E-020 的 `rationale` 抄错一格，改名留着 | 10:59（改名 11:05） | 20 |
| `demo_retired_s1r3_expected` | 第 2 次返工版的预期表，本次改名留着 | 08:57（改名 10:59） | 20 |
| `demo_retired_s1r2_inbox` | 第 1 次返工版的测试邮件表（第 2 次返工改名，本次没动） | 03:40（改名 09:04） | 本次没读（上次读回 20） |
| `demo_retired_s1r2_expected` | 第 1 次返工版的预期表（同上） | 03:37（改名 08:57） | 本次没读（上次读回 20） |
| `demo_retired_s1r1_inbox` | 首轮的测试邮件表（第 1 次返工改名，本次没动） | 02:41（改名 03:39） | 本次没读（之前读回 20） |
| `demo_retired_s1r1_expected` | 首轮的预期表（同上） | 02:41（改名 03:36） | 本次没读（之前读回 20） |
| `demo_retired_s1r1_faq` | 首轮的常见问题表（同上） | 02:42（改名 03:40） | 本次没读（之前读回 12） |
| `demo_spike` | S0 的试验表 | 2026-12-10 17:53 | 没读（S1 不碰它） |

**哪些表本次没动，怎么看出来的。** 每张表的 `updatedAt` 在改名或加行时会变。比如新 `demo_expected` 的 `updatedAt` 是 11:08:58，正是第 42 次加行的时间。

本次读回时，下面这些表的 `updatedAt` 都还是之前的时间：
- `demo_inbox` 09:05:40；
- `demo_faq` 03:41:25；
- `demo_orders` 02:44:38；
- 三张空表各自的建表时间；
- 前两次留下的五张旧表，各自当时改名的时间（03:36:47、03:39:35、03:40:50、08:57:34、09:04:48）。

**两张新留的旧表，各读了一行确认。** 只读一行，是为了不再取回整张表的长文本。
- **`demo_retired_s1r3_expected`。** 按编号正序读第一行，`count` 20。读到的是 E-001，九列和返工前的 `data/demo_expected.csv`（`afd1fb6` 那一版）逐列相同。和现在的 CSV 比，不同的正好是这次改了的 `must_include` 和 `rationale`。
- **`demo_retired_s1r3_typo_expected`。** 按编号倒序读第一行，`count` 20。读到的是 E-020：
  - 和现在的 CSV 比，只有 `rationale` 不同，从第 322 个字符起；
  - n8n 里是 `No order number appears.`，CSV 里是 `No order number other than ORD-10436 appears.`；
  - 把 CSV 这一格去掉 ` other than ORD-10436`，就和 n8n 里的完全相同。

  这就是第一次灌表抄错的那一格，改名后内容没变。

旧表都没删、没清空，以后由用户在界面里删。后面的工作流只认原名的那七张表。

## 2. 列和类型（从 n8n 读回）

n8n 每张表另有系统列 `id`、`createdAt`、`updatedAt`，下表不列。`search_data_tables` 返回的列按名字的字母排，每列另带一个顺序号 `index`；下表按 `index` 排。

| 表 | 列（按顺序）和类型 |
|---|---|
| `demo_inbox` | email_id string, from_email string, from_name string, subject string, body string, received_at string, status string, run_id string |
| `demo_expected` | email_id string, category string, order_id string, order_fact_columns string, expected_route string, required_tools string, must_include string, must_not_include string, rationale string |
| `demo_orders` | order_id string, customer_name string, customer_email string, order_date string, status string, items string, total_usd **number**, tracking_number string, shipped_on string, estimated_delivery string, delivered_on string |
| `demo_faq` | faq_id string, topic string, question string, answer string |
| `demo_drafts` | draft_id string, run_id string, email_id string, route string, status string, draft_subject string, draft_body string, reason string, created_at string, reviewed_at string, review_note string |
| `demo_run_log` | run_id string, logged_at string, event string, email_id string, draft_id string, route string, tools_used string, reason string, model string, duration_ms **number**, status string, error_message string, decision string, note string |
| `demo_test_results` | run_id string, scored_at string, email_id string, category string, expected_route string, actual_route string, route_pass **boolean**, required_tools string, actual_tools string, tools_pass **boolean**, include_pass **boolean**, include_missing string, exclude_pass **boolean**, exclude_hits string, overall_pass **boolean** |
| `demo_retired_s1r3_expected`、`demo_retired_s1r3_typo_expected`、`demo_retired_s1r2_expected` | 和新的 `demo_expected` 相同（名字、顺序、类型） |
| `demo_retired_s1r2_inbox`、`demo_retired_s1r1_inbox` | 和 `demo_inbox` 相同 |
| `demo_retired_s1r1_faq` | 和 `demo_faq` 相同 |
| `demo_retired_s1r1_expected` | 8 列：比现在的 `demo_expected` 少 `order_fact_columns`（首轮还没有这一列），其余相同 |

本次用脚本对 `search_data_tables` 的读回原文核对过。脚本在 `<临时目录>`，读回原文在本机 `.local/raw/s1r3_search_data_tables.json`。结果：

- **对 CSV。** 四张有数据的表，列名和顺序与对应 CSV 的表头完全相同。
- **对 contract。** 七张表的列名、顺序、类型与 `docs/contract.md` 一致：`demo_run_log` 对第 4 节的列表，其余六张对第 6 节各表的列表。
- **对新表。** 两张新留的旧表和新 `demo_expected` 的列完全相同。这次没有改列。
- **顺序号。** 15 张表的顺序号都是从 0 起连续的。

## 3. 逐格比对（S1-5）

**脚本。** `scripts/compare_readback.py`，第 1 次返工时加的，这次没改。它的做法：
- 读 `.local/raw/s1r3_*.get_data_table_rows.json`。这些是连接器 `get_data_table_rows` 的返回原文，limit 100，一次取完，没有分页。
- 按编号把每一行和 CSV 对上，逐格比较：
  - 系统列不比；
  - `total_usd` 按数值比，CSV 的 `72.00` 和读回的 `72` 算相同；
  - 其余每一格必须是一模一样的字符串，包括正文里的换行、条件里的反斜杠。
- 另查行数、`count`、列的集合、编号有没有重复；三张空表查 0 行。

命令：`python3 scripts/compare_readback.py --raw-dir .local/raw --prefix s1r3_`，退出码 0。写证据时又跑了一次，输出相同。输出原文：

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

合计比了 718 格，0 处不一致。

**反证：比对确实在比新内容。** 拿第 2 次返工的读回文件（`s1r2_` 开头，那时 n8n 里是旧的预期）对现在的 CSV 跑同一个比对（`--prefix s1r2_`），退出码 1，报 40 处不一致：
- 全在 `demo_expected`，`demo_inbox`、`demo_faq`、`demo_orders` 都是 0 处；
- 40 格逐格对过，正好是这次改的格子：13 行 reply 的 `must_include`、8 行的 `must_not_include`、19 行的 `rationale`（`rework_r3.md` 第 10 节）。

输出的汇总行原文：

```
demo_expected: csv rows 20, read-back rows 20 (count 20), columns 9, cells compared 180, mismatches 40
demo_inbox: csv rows 20, read-back rows 20 (count 20), columns 8, cells compared 160, mismatches 0
demo_faq: csv rows 12, read-back rows 12 (count 12), columns 4, cells compared 48, mismatches 0
demo_orders: csv rows 30, read-back rows 30 (count 30), columns 11, cells compared 330, mismatches 0
demo_drafts: read-back rows 0 (count 0), expected 0
demo_run_log: read-back rows 0 (count 0), expected 0
demo_test_results: read-back rows 0 (count 0), expected 0
TOTAL mismatches: 40
```

**第一次灌表的读回（抄错的那张）。** 11:03:45 不带过滤读回整张表，原文存为 `.local/raw/s1r3_attempt1_demo_expected.get_data_table_rows.json`。用一次性脚本按同样的规则和 CSV 逐格比：
- 20 行，`count` 20；
- 180 格里 179 格一致；
- 不一致的 1 格是 E-020 的 `rationale`，就是第 1 节说的那一格。

这张表后来改名为 `demo_retired_s1r3_typo_expected`，上面 0 处不一致的结果是第二次建的那张。

**读回原文怎么存的。** 和第 2 次返工一样，没有手抄。连接器每次的返回会原样记在本机 Claude Code 的会话记录（jsonl）里。我用一次性脚本（在 `<临时目录>`）按工具名、表 ID 和时间找到那次调用，把返回的文字原样写进 `.local/raw/` 下以 `s1r3_` 开头的文件，只在末尾加一个换行：
- 七张表取 11:09:07 到 11:09:13 那几次；
- 两张旧表各一行、`search_data_tables` 取 11:09:50、11:09:51 那几次；
- 第一次灌表的整表读回取 11:03:45 那一次。

`demo_expected` 两次整表读回的返回都超过 6 万个字符，超过本机 Claude Code 单次结果的上限，被它另存成文件，会话记录里只有文件路径；这两次脚本读的是那个文件。这次没有连接被重置。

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

## 5. 新表里和上一版不同的内容

- **`demo_expected`。** 列没变。和第 2 次返工版（`afd1fb6`）比，改了 40 格：
  - 13 行 reply 的 `must_include`；
  - 8 行的 `must_not_include`；
  - 19 行的 `rationale`。

  条件来自 `scripts/case_spec.json` 的目标，`rationale` 是各目标说明的拼接。每一行改了什么、为什么，见 `rework_r3.md` 第 10 节。其余五列 20 行都没变：`category`、`order_id`、`order_fact_columns`、`expected_route`、`required_tools`。
- **其余六张表没变。** `demo_inbox`、`demo_orders`、`demo_faq` 对应的 CSV 这次没改，表也没动，读回和 CSV 逐格相同；三张空表仍是 0 行。
