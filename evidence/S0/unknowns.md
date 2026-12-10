# S0-5 五个未知

> 供监工写 DECISIONS。每条：结论、怎么试的、证据在哪。

## 1. agent 的输出里拿不拿得到"调了哪些工具"

- **结论：拿得到。** 打开"返回中间步骤"（`returnIntermediateSteps: true`）后，AI Agent 节点的输出有两个字段：`output`（回答）和 `intermediateSteps`。每一步里 `action.tool` 是工具名，`action.toolInput` 是参数，`observation` 是工具返回的内容。下游节点用 `$json.intermediateSteps` 就能取。
- 注意：工具名是模型看到的名字，空格换成了下划线（节点名 `Look Up Order` → `Look_Up_Order`）。日志里记工具名时按这个形式比对，或者节点名干脆不带空格。
- 怎么试的：执行 #2、#3 里，agent 后面接了一个 Code 节点 `Probe Agent Output`，从 `intermediateSteps` 里取出 `toolsUsed: ["Look_Up_Order"]`、`toolInputs: [{"order_id": "SP-1002"}]`。
- 证据：runs.md #2；`workflows/99_spike.json` 里 `Probe Agent Output` 的代码。

## 2. token 数能不能在流程里取到并记进日志

- **结论：流程里取不到；事后从执行记录取得到。**
  - 流程里：agent 的输出只有 `output` 和 `intermediateSteps`，没有 token 数。下游 Code 节点用 `$('Claude Model')` 去读模型子节点，报错 `No data found from main input`（工具子节点同样）。所以 S3-8 的日志一行里没法由流程自己写 token 数（推断：除非在流程里调 n8n 自己的 API 读本次执行，但那要建 n8n API 凭证，护栏第 5 条不允许，没试）。
  - 事后：用连接器 `get_workflow_execution`（includeData，nodeNames 选模型节点）能取到每一轮的 `tokenUsage`（promptTokens、completionTokens），也有 tracing 里的 `gen_ai.usage.input_tokens / output_tokens` 和 `gen_ai.request.model`。
- 注意：agent 节点自己的 tracing 只记最后一轮的 token（会少算），要把模型节点每一轮加起来。
- 怎么试的：执行 #2、#3 的 `Probe Agent Output`；三次执行都用 `get_workflow_execution` 取了模型节点数据。
- 证据：runs.md #2 的 Probe 输出摘录、三次的 token 数。

## 3. 数据表按表名引用时，导出的 JSON 里有没有表的 ID

- **结论：没有。** 建工作流时数据表工具用 `{"__rl": true, "mode": "name", "value": "demo_spike"}`，连接器取回的完整内容里还是这个样子，没有表 ID，也没有 `cachedResultUrl`。执行时按名字找到了表（三次都查到了行）。
- 补充：如果以后在界面里从下拉框重新选表，n8n 会改成 `mode: "list"` 并带上表 ID 和 `cachedResultUrl`（推断，没实测）。脱敏脚本对这种情况会把白名单里的表 ID 改回按表名引用（用合成样本测过，见 selftest.md）。
- 怎么试的：`get_workflow_details` 取完整内容，原样存在本机 `.local/raw/`（不进仓库），用红线自检核对。
- 证据：`workflows/99_spike.json` 里 `Look Up Order` 的 `dataTableId`；selftest.md。

## 4. 手动执行有没有执行记录可查

- **结论：有。** 用连接器 `search_workflow_executions` 按本工作流的 ID 查，返回 3 条，mode 都是 manual，状态 success，时间和执行 #1–#3 对得上。`get_workflow_execution` 能取到每个节点的输入输出。
- 说明：工作流设置里 `saveManualExecutions` 没改，用的是实例默认值；本次实测是会保存的。
- 怎么试的：执行完后查一次，只带本工作流的 ID 过滤。
- 证据：n8n_writes.md 只读调用表；runs.md。

## 5. 数据表能不能从文件导入

- **连接器：不能直接导入文件。** 连接器里和数据表有关的工具只有建表（`create_data_table`，列名和类型）、加行（`add_data_table_rows`，一次最多 1000 行，每行是"列名 → 值"的 JSON 对象）、读行、改列名、删列、改表名。没有"上传文件"这一项。实测：建 `demo_spike` 再加 3 行，成功。
- **界面：能导入 CSV（没实测，只查了文档）。** n8n 公开文档《Data tables》（docs.n8n.io/data/data-tables/）原文："Import CSV: Upload a CSV file to automatically create the table structure and populate it with data from the file."；也能往已有的表里导 CSV；还能"Download CSV"导出。文档没提别的格式，也没写单个文件的大小或行数上限，只写了整个实例所有数据表合计默认 200 MiB。
- **对 `data/` 格式的建议（推断，监工定）：** 用 CSV，列名就是表的列名（字母开头，只含字母、数字、下划线）。这样客户在界面里一步导入建表；我们这边用连接器灌数据时，由执行者把 CSV 逐行转成 JSON 交给 `add_data_table_rows`，S1-5 的行数核对也好做。
- 证据：本文件；n8n_writes.md 里建表和加行两条。
