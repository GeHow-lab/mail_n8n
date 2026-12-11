# S4 设计：评分工作流 `02 Test Scorer` 和重置入口

简报第 7 节留给执行者定的几项，每项写怎么做的、为什么。工作流本身见 `workflows/02_test_scorer.json`，合同的说法见 `docs/contract.md` 第 9 节。

## 动手前的只读核对：`demo_test_results` 的列

`search_data_tables` 按名字查 `demo_test_results`，列名和类型和 contract 6.7 一致：15 列，`route_pass`、`tools_pass`、`include_pass`、`exclude_pass`、`overall_pass` 是布尔，其余 10 列是字符串。没有缺列，没用 `add_data_table_column`。

## 节点一览（17 个，其中 3 个便签）

| 节点 | 类型 | 作用 |
|---|---|---|
| `Run Scorer` | 手动触发 | 唯一的触发 |
| `Scorer Settings` | Set | 两个参数：`run_id`（导出时空）、`reset_demo_data`（导出时 `false`） |
| `Reset Demo Data?` | If | `reset_demo_data` 是 `true` 走重置（true 输出），否则走评分（false 输出） |
| `Reset Inbox` | 数据表，改行 | `demo_inbox` 全部行：`status` 改成 `pending`，`run_id` 改成空 |
| `Delete All Drafts` | 数据表，删行 | `demo_drafts` 全部行 |
| `Delete All Run Log Rows` | 数据表，删行 | `demo_run_log` 全部行 |
| `Delete All Test Results` | 数据表，删行 | `demo_test_results` 全部行 |
| `Check Run Id` | Code | `run_id` 空就报错停下 |
| `Read Expected` | 数据表，读行 | `demo_expected` 全部行 |
| `Read Drafts` | 数据表，读行 | `demo_drafts` 里 `run_id` 等于参数的行 |
| `Read Run Log` | 数据表，读行 | `demo_run_log` 里 `run_id` 等于参数、`event` 是 `triage` 的行 |
| `Score Batch` | Code | `scripts/scoring.js` 的 PURE FUNCTIONS 部分（一字不改）加外壳 |
| `Write Results` | 数据表，加行 | 写 `demo_test_results`，每封一行 |
| `Summary` | Code | 通过数汇总，不写表 |
| `Note Entries`、`Note Reset`、`Note Scoring` | 便签 | 两个入口各做什么；重置清哪三张表、收件表改回什么；评分读哪几张表、写哪一张、不调模型 |

三个读表节点设了"只跑一次"和"没有行也往下走"：没有草稿行或日志行时评分照样跑，缺行的邮件按 contract 5.1 判不过。

## 第 7 节各项

1. **两个入口：一个手动触发加一个标得清楚的开关。** `Scorer Settings` 里的 `reset_demo_data` 决定走哪条，`Reset Demo Data?` 这个 If 节点分开两条路，一次执行只走一条。为什么不用两个手动触发：也能做（连接器的 `test_workflow` 能指定从哪个触发开始），但两个触发时"默认跑哪个"取决于界面和连接器怎么挑触发，我没有逐一试过；一个开关时走哪条只由一个值决定，这个值导出时是 `false`，执行记录里 If 的哪个输出有数据一看就知道。连接器怎么只跑其中一个（先试过）：用 `test_workflow` 钉住 `Run Scorer`（一个空项）和 `Scorer Settings`（`run_id` 和 `reset_demo_data` 的值），工作流本身不改。评分的执行里 If 的 true 输出是空的，四个重置节点不在执行记录里（`reset.md`、`runs.md` #4、#5）。一眼看得出：重置那块是红色便签，标题写着只在 `reset_demo_data` 是 `true` 时运行；节点名都以 `Reset`、`Delete All` 开头。导出的默认状态（`run_id` 空、`reset_demo_data` 是 `false`）下执行，停在 `Check Run Id`，不写任何表，也走不到重置（#4）。
2. **同一批评第二次：追加。** `Write Results` 只加行，一次评分 20 行，同一个 `scored_at`；之前的行留着。两次评分按 `scored_at` 分开。为什么不覆盖：S4-1 要证明"同一批次评两次结果完全一样"，两次的行都留在表里才能直接比；覆盖要先删行，评分入口就多了删行的节点，S4-7 的"从评分走得到的只读或加行"也就不成立。写进 contract 5.7（和 6.7 `scored_at` 一行）。
3. **批次号参数空：报错停下。** `Check Run Id` 抛错，错误信息里说把哪一个参数填上。为什么不评最近的一批：最近一批要靠时间排序猜，S4 的表里会同时有好几批（调优重跑、探针），猜错了评分结果对不上哪一轮，还不容易发现。写进 contract 第 9 节。
4. **重置用数据表节点。** `demo_inbox` 用"改行"，三张表用"删行"。这个节点改行、删行都必须至少有一个筛选条件，没有"全部行"的选项；条件用 `run_id` 为空 **或** `run_id` 不为空（`matchType` 是 `anyCondition`）。不管"为空"把空字符串算不算进去，两条合起来都覆盖每一行。四张表都有 `run_id` 列。改行写空字符串用 `={{ '' }}`（S3 `Mark Processed` 的写法，值直接写空会被当成不改）。四个节点都设"只跑一次"。表引用一律写死表名。
5. **汇总**：`Summary` 读 `Score Batch` 的输出（不读表），输出一项：`run_id`、`scored_at`、总数（`emails`、`route_pass`、`tools_pass`、`include_pass`、`exclude_pass`、`overall_pass`）、按类别同样的数、四项没全过的 `email_id`。不写表。
6. **脚本**：
   - `scripts/check_scorer.py`：见 `scorer_check.md` 开头。核对评分代码是按"逐字出现恰好 1 次"查的，不比整段 Code（外壳是我写的，不在 `scoring.js` 里）。
   - `scripts/check_judging.py`：见 `judging_check.md`。
   - 评分代码的外壳只用 `$()`、数组和字符串操作，避开了红线自检按关键字拦的词（`check_redlines.py` 的 `OUTBOUND_CODE_RE`）。
   - 每一轮的行、三方比对、token 汇总用 `evidence/S4/rounds/` 下的脚本从 `.local/raw/` 里存的原文生成，不手抄。
7. **contract 的修改**（改完 `python3 scripts/check_data.py ; echo "exit=$?"` 退出 0）：
   - 第 7 行的状态说明：第 1 到 9 节都定了；第 9 节和 5.7、6.7 的重评写法是测试阶段定的，和 `workflows/02_test_scorer.json` 一致。
   - 第 5 节开头讲评分代码怎么放进 Code 节点的那句：原来写的是"纯函数（列了四个名字）原样贴进 Code 节点"，实际做法是从 `PURE FUNCTIONS (start)` 那一行到 `(end)` 那一行整段一字不改放进 `Score Batch`，后面接外壳，`check_scorer.py` 在导出上核对。照实改了。
   - 5.7：加一段"再评一次"：只加行，不覆盖不删；一次评分 20 行同一个 `scored_at`；两次按 `scored_at` 分开；表只由重置入口清空。
   - 6.7：`scored_at` 一行补上格式、一次评分的行都相同、用来分开两次评分。
   - 新加第 9 节（放在最后，前面的节号都不动）：评分工作流和重置入口：两个参数和导出时的值、评分各节点做什么、参数空时报错停下、重置做的四件事和筛选条件、表名写死、不动 `demo_orders`、`demo_faq`、`demo_expected`、删掉的行找不回来；连接器怎么不改工作流就选入口（钉住 `Scorer Settings`）。
   - 别的地方没动（第 3、4 节、5.1 到 5.6、第 6 节别的小节、第 8 节）。
8. **开发时拿什么行试**：第一次重置之前，表里有 S3 留下的行，批次号在 `evidence/S3/rows/`。拿 S3 的 A（5 封）、C（3 封，含工具故障 E-020）、D（2 封，含模型故障 E-003）三批试评，不调模型。每次都用 `.local/s4tools/compare_exec_score.py`（本机脚本，不进仓库）把执行记录里 `Score Batch` 的 20 行和本机 `node scripts/scoring.js` 对同样输入的结果逐列比：三批都是 0 处不同；读进来的草稿行和日志行和 `evidence/S3/rows/run_*.json` 里存的逐字相同（`runs.md` #1、#2、#5）。这些试评写进 `demo_test_results` 的 60 行，加上探针的 20 行，第一次重置时清掉（`reset.md`）。

## 别的决定

- **Unicode 探针**（简报第 6 节第 4 点）：`evidence/S4/probe/make_probe.py` 取监工点名的 4 条夹具，照 `check_data.py` 的 `draft_of()` 构造草稿行（路线取 `expected_route`，标题、正文、理由取夹具）和日志行（`tools_used` 取这一封的 `required_tools`），批次号 `R-PROBE`，写成 `read_drafts.json`、`read_run_log.json`、`scorer_settings.json`（非 ASCII 字符写成 `\uXXXX`），并用本机 `scoring.js` 评一次写成 `local_results.json`。执行时钉住 `Scorer Settings`、`Read Drafts`、`Read Run Log`（#3）。`compare_probe.py` 比的结果在 `probe/compare_output.txt`：三个钉住的节点实际用的内容和文件逐字相同；4 封的 `include_pass`、`exclude_pass` 和夹具的 `expect` 相同，13 列结果和本机逐列相同（`E-018.T2-v-zero-width` 的 `exclude_hits` 是 `Hollis|Brandt-Yee`，零宽字符在 n8n 里也被去掉了）。一次就对上，没有重跑。
- **没用节点分组**：连接器建议把节点分组，但脱敏脚本遇到非空的 `nodeGroups` 会报错（形状没核实过，S0 的决定），所以只用便签。
- **通过连接器写代码要防 `\uXXXX` 被换掉**：见 `scorer_check.md` 第 3 节。
- **`Score Batch` 的外壳**：按 `email_id` 排序输出；同一封有多行时取第一行（contract 5.1 说一批一封只有一行，多行本不该出现）；`scored_at` 精确到秒、整批同一个值。
