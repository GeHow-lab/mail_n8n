# S1 表：名字、列、行数、读回比对（第 5 次返工后）

> 本文件按第 5 次返工重写。第 4 次返工时的版本在提交 `b9a940b` 里（`git show b9a940b:evidence/S1/tables.md`），`rework_r4.md` 和 `n8n_writes.md` 第 4 次返工那一节引用的节号指那一版。
> 时间按 UTC，2026-12-11。所有表都在个人项目下，名字以 `demo_` 开头。ID 只记在本机白名单 `.local/n8n_ids.json`，这里不写。
> 这次只有 `data/demo_expected.csv` 变了（20 格 `rationale`），所以只换了 `demo_expected` 一张表：旧表改名留着，按原名新建，再灌入 CSV（过程见 `n8n_writes.md` 第 49–54 次写操作）。`demo_inbox`、`demo_orders`、`demo_faq` 和三张空表没动。
> "读回"是用连接器的只读工具取回的结果：
> - 列和类型来自 `search_data_tables`（query = `demo_`，13:47:19 读）；
> - 行来自 `get_data_table_rows`（13:47:11 到 13:47:17 读七张表，13:47:18 读新留的旧表一行）。
>
> 读回的原文存在本机 `.local/raw/`（文件名以 `s1r5_` 开头），不进 git。

## 1. 现在实例里的 `demo_` 表

`search_data_tables` 返回 17 张，全部在白名单里。13:47:28 用脚本核对过：17 个名字和 ID 与白名单一一对上，白名单里没有多的，实例里也没有多的。

| 表 | 用途 | 建表时间 | 现在的行数 |
|---|---|---|---|
| `demo_expected` | 预期（本次新建） | 13:46 | 20 |
| `demo_inbox` | 测试邮件（第 2 次返工建的，本次没动） | 09:05 | 20 |
| `demo_orders` | 订单（S1 首轮建的，没动） | 02:41 | 30 |
| `demo_faq` | 常见问题（第 1 次返工建的，没动） | 03:41 | 12 |
| `demo_drafts` | 待审草稿（S1 首轮建的，没动） | 02:42 | 0 |
| `demo_run_log` | 运行日志（S1 首轮建的，没动） | 02:42 | 0 |
| `demo_test_results` | 评分结果（S1 首轮建的，没动） | 02:43 | 0 |
| `demo_retired_s1r5_expected` | 第 4 次返工版的预期表，本次改名留着 | 12:28（改名 13:43） | 20 |
| `demo_retired_s1r4_expected` | 第 3 次返工版的预期表（本次没动） | 11:05（改名 12:28） | 本次没读（上次读回 20） |
| `demo_retired_s1r3_typo_expected` | 第 3 次返工第一次建、抄错一格的那张（本次没动） | 10:59（改名 11:05） | 本次没读（之前读回 20） |
| `demo_retired_s1r3_expected` | 第 2 次返工版的预期表（本次没动） | 08:57（改名 10:59） | 本次没读（之前读回 20） |
| `demo_retired_s1r2_inbox` | 第 1 次返工版的测试邮件表（本次没动） | 03:40（改名 09:04） | 本次没读（之前读回 20） |
| `demo_retired_s1r2_expected` | 第 1 次返工版的预期表（本次没动） | 03:37（改名 08:57） | 本次没读（之前读回 20） |
| `demo_retired_s1r1_inbox` | 首轮的测试邮件表（本次没动） | 02:41（改名 03:39） | 本次没读（之前读回 20） |
| `demo_retired_s1r1_expected` | 首轮的预期表（本次没动） | 02:41（改名 03:36） | 本次没读（之前读回 20） |
| `demo_retired_s1r1_faq` | 首轮的常见问题表（本次没动） | 02:42（改名 03:40） | 本次没读（之前读回 12） |
| `demo_spike` | S0 的试验表 | 2026-12-10 17:53 | 没读（S1 不碰它） |

**哪些表本次没动，怎么看出来的。** 每张表的 `updatedAt` 在改名或加行时会变。新 `demo_expected` 的 `updatedAt` 是 13:47:01，正是第 54 次加行的时间；`demo_retired_s1r5_expected` 的 `updatedAt` 是 13:43:58，正是第 49 次改名的时间。

13:47:35 用脚本把改表后的 `search_data_tables` 读回和改表前的（`.local/raw/s1r5_search_data_tables.before.json`，13:43:50 读）逐张比。只有两处不同：新 `demo_expected` 是新增的；原 `demo_expected` 改名成 `demo_retired_s1r5_expected`，ID 不变。其余 15 张的名字、ID、列和 `updatedAt` 都相同。13:57:53 又用脚本和上一轮的读回（`.local/raw/s1r4_search_data_tables.json`）比，这 15 张的 `updatedAt` 也和上一轮相同：
- `demo_inbox` 09:05:40，`demo_faq` 03:41:25，`demo_orders` 02:44:38，三张空表还是各自的建表时间；
- 前四次留下的八张旧表还是各自当时改名的时间：03:36:47、03:39:35、03:40:50、08:57:34、09:04:48、10:59:32、11:05:15、12:28:23。

**新留的旧表，读了一行确认。** `demo_retired_s1r5_expected` 读第一行（limit 1），`count` 20。读到的是 E-001，九列和 `b9a940b` 那一版的 `data/demo_expected.csv` 逐列相同（13:48:04 用脚本比过）。它的 `rationale` 末尾还是 "E-001.H1, E-001.H2, E-001.H3, E-001.H4, E-001.H5"，没有通用条目。只读一行，是为了不再取回整张表的长文本。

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
| `demo_retired_s1r5_expected`、`demo_retired_s1r4_expected`、`demo_retired_s1r3_expected`、`demo_retired_s1r3_typo_expected`、`demo_retired_s1r2_expected` | 和新的 `demo_expected` 相同（名字、顺序、类型） |
| `demo_retired_s1r2_inbox`、`demo_retired_s1r1_inbox` | 和 `demo_inbox` 相同 |
| `demo_retired_s1r1_faq` | 和 `demo_faq` 相同 |
| `demo_retired_s1r1_expected` | 8 列：比现在的 `demo_expected` 少 `order_fact_columns`（首轮还没有这一列），其余相同 |

13:57:53 用脚本对 `search_data_tables` 的读回原文核对过。脚本在 `<临时目录>`，读回原文在本机 `.local/raw/s1r5_search_data_tables.json`。结果：

- **对 CSV。** 四张有数据的表，列名和顺序与对应 CSV 的表头完全相同。
- **对上一轮。** 名字和 ID 都没变的 15 张表，列名、顺序、类型和上一轮的读回逐张相同。上一轮已核对过它们和 `docs/contract.md` 一致；这次 contract 第 6 节的列也没改（只改了 6.2 里 `has:amount:` 依据的说明），所以仍然一致。
- **对新表。** 新 `demo_expected` 的列和 `demo_retired_s1r5_expected` 完全相同，`demo_retired_s1r5_expected` 的 ID 和列也和上一轮的 `demo_expected` 相同。这次没有改列。
- **顺序号。** 17 张表的顺序号都是从 0 起连续的。

## 3. 逐格比对（S1-5）

**脚本。** `scripts/compare_readback.py`，第 1 次返工时加的，这次没改。它的做法：
- 读 `.local/raw/s1r5_*.get_data_table_rows.json`。这些是连接器 `get_data_table_rows` 的返回原文，limit 100，一次取完，没有分页。
- 按编号把每一行和 CSV 对上，逐格比较：
  - 系统列不比；
  - `total_usd` 按数值比，CSV 的 `72.00` 和读回的 `72` 算相同；
  - 其余每一格必须是一模一样的字符串，包括正文里的换行。
- 另查行数、`count`、列的集合、编号有没有重复；三张空表查 0 行。

命令：`python3 scripts/compare_readback.py --prefix s1r5_`（`--raw-dir` 用默认的 `.local/raw`），13:47:28，退出码 0。输出原文：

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

**反证：比对确实在比新内容。** 拿第 4 次返工的读回文件（`s1r4_` 开头，那时 n8n 里是旧的预期）对现在的 CSV 跑同一个比对（`--prefix s1r4_`），13:47:58，退出码 1，报 20 处不一致：
- 全在 `demo_expected`，`demo_inbox`、`demo_faq`、`demo_orders` 都是 0 处；
- 同一次用一次性脚本把这 20 格和"`b9a940b` 的 CSV 对现在的 CSV"逐格比出的不同之处对过，两组格子完全相同（`same set: True`）：20 行的 `rationale`，其余列 0 格（`rework_r5.md` 第 6 节）。

输出的汇总行原文（脚本还逐格打印了不一致的内容，这里不抄）：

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

**读回原文怎么存的。** 和前几次一样，没有手抄。连接器每次的返回会原样记在本机 Claude Code 的会话记录（jsonl）里。13:47:28 我用一次性脚本（在 `<临时目录>`）按工具名、表 ID 和调用时间找到那几次调用，把返回的文字原样写进 `.local/raw/` 下以 `s1r5_` 开头的文件：
- 七张表取 13:47:11 到 13:47:17 那几次；
- 旧表一行取 13:47:18 那次，改表后的 `search_data_tables` 取 13:47:19 那次；
- 改表前的 `search_data_tables`（13:43:50）在 13:45:51 另存，文件名 `s1r5_search_data_tables.before.json`。

脚本写之前先把每段文字按 JSON 解析一遍，行数和 `count` 都对得上。表名从白名单按 ID 反查，不是手写的。这次的返回都没有超过本机单次结果的上限（新 `demo_expected` 的返回 13,392 个字符），没有被另存成文件。没有连接被重置。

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

- **`demo_expected`。** 列没变。和第 4 次返工版（`b9a940b`）比，只改了 20 行的 `rationale`：机器部分逐字没变，最后那句话里的人判条目编号加上了通用条目（R1、R2、R3、R5，E-018 是 R1 到 R5），删掉的逐封条目编号去掉了。每一行的新旧编号见 `rework_r5.md` 第 6 节。其余八列 20 行都没变。
- **其余六张表没变。** `demo_inbox`、`demo_orders`、`demo_faq` 对应的 CSV 这次没改，表也没动，读回和 CSV 逐格相同；三张空表仍是 0 行。
- **证据提交里改的仓库文件不影响 n8n。** 证据提交又改了对照表、夹具、清单说明（`rework_r5.md` 第 1 节最后一段），`data/` 下的四份 CSV 都没变（`git diff --stat b9a940b -- data/` 只有 `demo_expected.csv`，就是这 20 格），所以 n8n 里的表仍和仓库一致。
