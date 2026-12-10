# S0 运行记录

> 只记会调模型的执行。共 3 次执行，每次 2 轮模型调用，共 6 次模型调用。简报的上限"6 次"数的是会调模型的执行次数（brief.md 护栏第 10 条的补注）。执行按本作品内的顺序编号（#1–#3），不写 n8n 里的执行 ID。
> 每次执行里 agent 调了两次模型：第一次决定调工具，第二次拿到工具结果后作答。token 数取自执行记录里 `Claude Model` 节点每一轮的 `tokenUsage`（promptTokens / completionTokens），已逐条核对。
> 时间按 UTC，2026-12-10。

## 共同设置

- 工作流：`99 Spike`（作品文件夹 `Support Email Triage (demo)` 里），手动执行（`execute_workflow`，executionMode = manual）。
- 问题（写死在 agent 的提示词里）：`What is the current status and estimated delivery date of order SP-1002?`
- 系统提示词：`You answer questions about demo orders. Always use the Look Up Order tool to get order data; never guess. Answer in one short sentence.`
- agent：AI Agent 3.1，最大轮数 3，返回中间步骤打开。
- 模型节点：Anthropic Chat Model 1.6，凭证 Gateway credits（创建时自动挂上），maxTokens 1024，思考模式没设（用型号默认）。
- 工具：`Look Up Order`（数据表工具，只有"读取行"，按表名引用 `demo_spike`，条件 order_id 等于模型给的值）。
- 正确答案（表里的假数据）：SP-1002，状态 processing，预计送达 2026-12-18。

## #1 Haiku 5.5

- 开始 17:55:07，结束 17:55:09，耗时约 2.7 秒。状态：成功。
- 型号：`claude-haiku-5-5`（执行记录里请求参数和 tracing 的 `gen_ai.request.model` 都是这个值）。
- 调用的工具：`Look_Up_Order`，参数 `{"order_id": "SP-1002"}`；返回 1 行：status processing，eta 2026-12-18。
- 回答：`Order SP-1002 is currently processing, with an estimated delivery date of December 18, 2026.` —— 答对。
- token：第 1 轮 输入 518 / 输出 58；第 2 轮 输入 666 / 输出 34；合计 **输入 1184 / 输出 92**。
- 这次工作流只有 4 个节点（还没加 `Probe Agent Output`）。

## #2 Haiku 5.5（重复一次，并测下游能拿到什么）

- 开始 17:55:39，结束 17:55:42，耗时约 3.2 秒。状态：成功。
- 型号：`claude-haiku-5-5`。
- 调用的工具：`Look_Up_Order`，参数 `{"order_id": "SP-1002"}`。
- 回答：同 #1，逐字相同。答对。
- token：518 / 58，666 / 34；合计 **输入 1184 / 输出 92**（和 #1 完全一样）。
- 下游 Code 节点 `Probe Agent Output` 的输出（摘录）：
  ```json
  {
    "agentOutputKeys": ["output", "intermediateSteps"],
    "toolsUsed": ["Look_Up_Order"],
    "toolInputs": [{"order_id": "SP-1002"}],
    "modelAllError": "No data found from `main` input",
    "modelFirstError": "No data found from `main` input",
    "toolAllError": "No data found from `main` input"
  }
  ```
  说明：用过的工具能在下游拿到；模型节点和工具节点（子节点）的数据，包括 token 数，下游用 `$('节点名')` 取不到。

## #3 Sonnet 5.5

- 执行前把 `Claude Model` 的型号改成 `claude-sonnet-5-5`（写操作见 n8n_writes.md）。
- 开始 17:55:51，结束 17:55:53，耗时约 1.8 秒。状态：成功。
- 型号：`claude-sonnet-5-5`（请求参数和 tracing 里的值）。
- 调用的工具：`Look_Up_Order`，参数 `{"order_id": "SP-1002"}`。
- 回答：`Order SP-1002 is currently processing, and its estimated delivery date is December 18, 2026.` —— 答对。
- token：518 / 58，666 / 34；合计 **输入 1184 / 输出 92**。
- `Probe Agent Output` 输出同 #2（只有 answer 文字不同）。

## 要注意的地方

- **两档型号的 token 数一模一样**（每一轮都一样，第二轮回答的文字不同但输出 token 也是 34）。执行记录里只有"请求的型号"，没有 API 返回的"实际型号"字段，所以我**没法从执行记录核实 Gateway 实际用的是哪个型号**（推断：两档用同一套分词器、回答又短，数字相同不奇怪；但没核实）。核实办法：让用户在 Cloud 后台按型号看花费（plan.md 第 7 节说后台可按工作流或型号分组）；Sonnet 的单价是 Haiku 的 20 倍，分组后一看就知道。
- agent 节点自己的 tracing（`llm.tokens.in/out`）只记最后一轮（666 / 34），会少算；算成本要把 `Claude Model` 每一轮加起来。
- 失败的执行：无。
- 三次执行之后 `99 Spike` 停在 Sonnet 5.5 这档。第 1 轮返工时按监工的决定（DECISIONS D-008）改回 `claude-haiku-5-5`，改完**没有再执行**，所以本文件仍只有这 3 次执行（每次 2 轮模型调用，共 6 次模型调用）。第 2 轮返工只改脚本和证据，没有对 n8n 做任何操作。
