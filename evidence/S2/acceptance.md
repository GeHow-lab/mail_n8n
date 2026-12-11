# S2 验收（执行者自评）

- **执行者**：Claude Opus 5.5（`claude-opus-5-5`），推理强度 xhigh，取自本会话的启动参数（`--model=claude-opus-5-5 --effort=xhigh`）。
- **时间（UTC，用 `date -u` 取）**：开始 2026-12-11T17:46:53Z，结束 2026-12-11T18:41:30Z（写完证据、提交之前）。提交之后的红线自检结果写在给监工的报告里。
- **分支**：`s2`。没有合并、推送、切分支。
- **n8n**：写操作 13 次（1 次新建、12 次修改），会调模型的执行 13 次（上限 30），对象都是 `01 Triage & Draft`（`n8n_writes.md`）。
- **花费**：本阶段约 0.0117 美元，全项目累计约 0.0153 美元（`cost.md`）。

| 编号 | 结论 | 依据 | 证据 |
|---|---|---|---|
| S2-1 5 封样例逐封跑 | **通过** | 定稿（提示词 v3）后按 E-004、E-007、E-014、E-017、E-001 的顺序各跑一次（#9 到 #13），每换一封只改 `Sample Email`。<br>- 路线 5/5 符合 `data/demo_expected.csv`：reply、reply、escalate、reply、reply。<br>- 该用的工具 5/5 用了（`intermediateSteps` 里的 `action.tool`）：E-004 `lookup_order`；E-007 `search_faq`；E-014 要 `lookup_order`，用了 `lookup_order`、`search_faq`、`search_faq`；E-017 要 `lookup_order;search_faq`，都用了；E-001 `lookup_order`。<br>- 能按约定格式解析 5/5：5 次都成功结束，四个字段都取得到，contract 第 3 节 Output check 五条每次都满足。<br>- 验收前的 8 次调试里有 1 次失败（#6，输出格式不对），改了提示词（v3）之后 5 封全部重跑，验收的 5 次没有失败。 | `runs.md` 第 1、4 节；`freeze_check.md` |
| S2-2 工具只读 | **通过** | 导出 JSON 里：工具节点只有 `lookup_order`、`search_faq` 两个，类型都是 `n8n-nodes-base.dataTableTool`，`resource` 是 `row`、`operation` 是 `get`（读取行）；连到 agent 的 `ai_tool` 连线只有这两个；整个工作流的节点类型只有手动触发、Set、AI Agent、Anthropic 模型、结构化输出、数据表工具六种，没有写表的节点，没有发消息或调外部地址的节点。 | `export.md` 第 3 节；`workflows/01_triage_and_draft.json` |
| S2-3 有刹车 | **通过**，温度一项按 D-016 处理 | - 最大轮数：导出 JSON 里 `maxIterations` 是 5。实际每次都只用了 2 轮。<br>- 温度：**导出 JSON 里没有温度**。Haiku 5.5 不接受非默认温度，n8n 节点设了也不会发出去（#1 设了 0.2，请求里没有）。按监工定的 D-016，模型节点里不设，证据里注明。这一项不写成"温度不高于 0.2 已满足"：实际用的是模型的默认温度，同一封邮件两次跑的结果会不同（#7 和 #10、#8 和 #12 是同一版提示词，措辞不同）。依据（节点帮助文字、`claude-api` 技能的说明、两次执行的请求参数）见 `temperature.md`。<br>- 提示词五点：每点对应的句子逐字引在 `prompt_map.md` 第 1 节；contract 3.1、3.2 和简报第 5 节第 4 到 13 点的对照在第 2 到 4 节。 | `temperature.md`；`prompt_map.md`；`export.md` |
| S2-4 提示词一致 | **通过** | `python3 scripts/check_prompt.py` 在仓库文件上退出 0（5016 字节，文件末尾多一个换行符）。6 个坏样本全部退出非 0：改一个字符 1、文件不存在 2、JSON 改一个字符 1、没有 AI Agent 节点 2、两个 AI Agent 节点 2、两边都加 `=` 1。`prompts/system_prompt.md` 只有提示词全文，没有标题、说明或代码围栏。 | `prompt_check_output.md` |
| S2-5 成本更新 | **通过** | 验收 5 封按模型节点每一轮相加：输入 33628、输出 2299 token，0.004512 美元，平均每封约 0.000902 美元。20 封一轮按平均估约 0.018 美元（按最贵一封乘 20 约 0.021）。比 S0 中间估计（0.0010 一封）低约 10%，不到上限估计（0.0022）的一半。 | `cost.md` |
| S2-6 导出、脱敏、红线自检 | **通过** | 照 S0 的四步：`get_workflow_details` 取回 → 原样存进 `.local/raw/` → `sanitize_export.py`（退出 0，7 个节点，名字一致；重跑逐字节相同）→ 红线自检。红线自检两种模式在 `git add` 之后跑，退出码都是 0（输出原文见 `redlines.md`）。 | `export.md`；`redlines.md` |

## 其他交付

- `docs/contract.md`：只改了第 7 节（工具查询，改成"在 agent 阶段定下"，写了两个工具的实际做法和观察到的返回）和第 7 行的状态句。`python3 scripts/check_data.py` 退出 0。
- 机器四项（信息项，不算验收）：5 封四项全过，`include_missing`、`exclude_hits` 全空。留给 S4 人判的几处见 `machine_preview.md` 第 3 节，最要紧的是 E-017 回信标题照抄了来信的 `Refund ORD-10418 - authorized`。

## 没做到或要监工知道的

- **W3 和 #3、W5 和 #5 是同一批发出的**（修改还没返回就执行）。两次都核对过修改先生效、执行用的是对的邮件，都是调试，不算验收；之后改成一前一后（`n8n_writes.md` 第 1 节）。
- **温度**按 D-016 没设，S2-3 这一项是"注明"不是"满足"。
- **#6 的输出格式失败**说明这种失败会发生；v3 之后 7 次没再出现，但次数太少，说明不了出错率。S3 的出错处理要按"会发生"来做。
- W10 到 W13 每次读回只存了 `Sample Email` 节点的摘录，其他部分没变是由快照比对和版本历史推出来的（`freeze_check.md` 第 5 节）。
