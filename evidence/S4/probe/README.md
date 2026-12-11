# Unicode 探针（简报第 6 节第 4 点）

目的：评分代码用了 Unicode 属性的正则（`\p{C}`、`\p{Pd}`、`\p{L}` 等），证明 n8n 的 Code 节点算出来和本机 Node.js 一样。

| 文件 | 是什么 |
|---|---|
| `make_probe.py` | 从 `scripts/scoring_fixtures.json` 取监工点名的 4 条夹具，构造钉住用的数据，并用本机 `node scripts/scoring.js` 评一次 |
| `read_drafts.json`、`read_run_log.json`、`scorer_settings.json` | 钉住 `Read Drafts`、`Read Run Log`、`Scorer Settings` 的数据（非 ASCII 字符写成 `\uXXXX`），批次号 `R-PROBE` |
| `local_results.json` | 本机 `scoring.js` 对同样输入的结果，和夹具的 `expect` |
| `compare_probe.py` | 用执行记录（`.local/raw/` 里存的原文，不进仓库）和上面的文件比 |
| `compare_output.txt` | `compare_probe.py` 的输出和退出码 |

4 条夹具：`E-001-boundary-long-dash`（长破折号贴着跟踪号和日期）、`E-004.T1-v-normalised`（不断行连字符 U+2011 写的跟踪号）、`E-011-pass-1`（短破折号 U+2013 写的天数范围）、`E-018.T2-v-zero-width`（名字中间夹零宽空格 U+200B）。

跑法：`python3 evidence/S4/probe/make_probe.py`，然后用 `test_workflow` 钉住三个节点执行 `02 Test Scorer` 一次（`runs.md` #3），取执行记录存进 `.local/raw/`，再 `python3 evidence/S4/probe/compare_probe.py <执行记录>`。

结果：一次就对上（`compare_output.txt`，退出 0）。钉住的内容和文件逐字相同；4 封的 `include_pass`、`exclude_pass` 等于夹具的 `expect`；`include_missing`、`exclude_hits` 和其余结果列都和本机相同。另外 16 封没有草稿行，只数了数。探针写进 `demo_test_results` 的 20 行在第一次重置时清掉（`reset.md`）。
