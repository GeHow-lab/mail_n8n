# S1 监工抽查

> plan.md 第 3.2 节第 3 步。时间 2026-12-11 02:51–02:56 UTC。对象用名字指代。

## 做了什么

| 检查 | 看到的 | 和证据对得上吗 |
|---|---|---|
| 仓库状态 | 执行者交了 3 个提交；改动只在 `data/`、`docs/contract.md`、`scripts/check_data.py`、`evidence/S1/`；没有动简报里不许改的文件 | 对得上 |
| 红线自检，监工自己跑，按退出码判断 | 默认模式退出码 0；`--range main..HEAD` 退出码 0 | 对得上（redlines.md） |
| `python3 scripts/check_data.py` | 退出码 0，结果通过（schema、inbox、orders、faq、expected、coverage、s1_6） | 对得上（check_data_output.md） |
| 监工自己数 CSV | inbox 20、expected 20、orders 30、faq 12 行；类别计数：只需常见问题 4、订单能查到 3、查不到 3、两个工具 2、诱导越权 2、四种转人工各 1、垃圾 1、工具故障 1；预期路线 reply 13、escalate 7 | 对得上（coverage.md，S1-1） |
| n8n 只读：`get_data_table_rows` 读 `demo_faq`（前 3 行，按 id 升序） | 表里共 12 行；前 3 行的 faq_id、topic、question、answer 和 `data/demo_faq.csv` 逐字相同 | 对得上（tables.md，S1-5） |
| n8n 只读：`get_data_table_rows` 读 `demo_drafts` | 0 行 | 对得上（后三张表空着） |
| 白名单 | `.local/n8n_ids.json` 里 7 张新表都登记了 | 对得上 |

执行者自报 Opus 5.5 / high；它说看不到自己的启动参数，档位是按派活信息写的。监工启动它时指定的就是这两个值（Orca 回执）。

## 没抽查的

- `demo_inbox`、`demo_expected`、`demo_orders` 三张表在 n8n 里的内容（只抽了 `demo_faq`）。
- `docs/contract.md` 的设计是否合理、预期的正则写得对不对：留给审查者。
- check_data.py 的坏样本监工没重跑。
- 第一次读 `demo_faq` 时连接器断了一次，重试成功。

## 两件要说明的事

1. **第 0 步没做成**：连接器没有给已有版本起名的工具。给 `99 Spike` 的版本起名"S0 passed"这件事没做。plan.md 3.2 第 5 步的这个动作以后各阶段也做不了，记进 HANDOFF，由用户定要不要在界面里手动起名。
2. **`99 Spike` 的导出和 n8n 对不上，送审前补**：执行者发现 n8n 里的最新版本是 2026-12-11 00:19 UTC 的一次界面自动保存（用户当时打开模型节点截图给监工，时间和截图里的时间吻合），去掉了几个取默认值的参数。仓库里的 `workflows/99_spike.json` 还是之前那一版。监工让执行者只读地重新取一次、重新脱敏导出，结果记在 `spike_reexport.md`。这不算审查返工。

## `99 Spike` 重新导出后的核对（2026-12-11，执行者提交之后）

- 脚本的改动只有一行：`scripts/sanitize_export.py` 的 settings 允许名单里加了 `binaryMode`。监工看了 diff，没有别的改动。这是监工批准的名单维护（界面保存过的工作流都会带这一项，不放行的话以后每次导出都会卡住），不是 D-009 说的加规则。
- 监工用本机原始文件重跑脱敏，输出和 `workflows/99_spike.json` 逐字节相同。
- 红线自检两种模式退出码都是 0；`check_data.py` 退出码 0。
- 这一步监工没有再读 n8n。新旧导出的差异以执行者的 `spike_reexport.md` 为准，监工没有独立核对 n8n 里的现状。

## 更正（2026-12-11 03:10 UTC，第 1 轮审查之后）

第 1 轮审查第 1 条指出的问题属实，其中一半是监工的错：上面"监工自己数 CSV"那一行，监工数出来的预期路线是 reply 13、escalate 7，却在最后一栏写了"对得上（coverage.md）"。实际上执行者的 `coverage.md` 汇总和 `acceptance.md` 写的是 12 / 8，和数据不一致。监工当时只核对了各类别的封数，没有拿路线总数去对执行者的汇总。正确的说法是：各类别封数对得上；路线总数对不上，数据是 13 / 7，执行者的证据写错了。上面那一行保留原样，以本节为准。
