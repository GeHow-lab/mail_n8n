# S0 监工抽查

> plan.md 第 3.2 节第 3 步。时间 2026-12-10 约 18:10 UTC。监工对 n8n 只做了下面三次只读调用，都带 `99 Spike` 的 ID（取自本机白名单）。对象用名字指代，执行记录用 runs.md 里的序号。

## 做了什么

| 调用 | 条件 | 看到的 | 和证据对得上吗 |
|---|---|---|---|
| `search_workflow_executions` | 工作流 = `99 Spike` | 共 3 条，都是 manual、success；开始时间 17:55:07、17:55:39、17:55:51 | 对得上（runs.md #1–#3，n8n_writes.md 第 5、7、9 行） |
| `get_workflow_details` | `99 Spike`，完整内容 | 未发布（active 为 false，发布状态 not_published，没有生效版本）；未归档；5 个节点，名字、类型、参数、连线和 `workflows/99_spike.json` 一致（节点 id 不同，脱敏脚本按设计重算）；型号停在 `claude-sonnet-5-5`；表按名字引用，没有表 ID；meta 里有连接器打的 `aiBuilderAssisted`、`builderVariant: mcp` | 对得上（export.md、acceptance.md 第 3、8 点） |
| `get_workflow_execution` | 执行 #3，只取 `Claude Model` 节点的数据 | 两轮模型调用：518 / 58 和 666 / 34；请求的型号 `claude-sonnet-5-5`；第二轮的回答和 runs.md 逐字相同；工具调用 `Look_Up_Order`，参数 SP-1002，返回 processing、2026-12-18。记录里只有请求的型号，没有服务端返回的型号 | 对得上（runs.md #3） |

## 红线自检（监工自己跑）

`python3 scripts/check_redlines.py .` → 检查 20 个文件（工作流 1 个），白名单 ID 4 个，违规 0 条，退出码 0。

## 没抽查的

- 执行 #1、#2 的节点数据（只核对了元数据）。
- 数据表 `demo_spike` 的行（监工没读表；执行 #3 的工具返回里能看到 SP-1002 那一行）。
- 单价表的出处（另行核对，结果记在 DECISIONS）。
- 脚本的故意违规样本（selftest.md 第 4 节），监工没重跑。

## 结论

没发现证据和 n8n 对不上的地方。送审。

## 第 1 轮返工后的抽查（2026-12-10，返工提交之后）

监工对 n8n 做了两次只读调用，都带 `99 Spike` 的 ID。

| 调用 | 看到的 | 和证据对得上吗 |
|---|---|---|
| `search_workflow_executions`，工作流 = `99 Spike` | 仍然只有 3 条，都是返工之前的那三次 | 对得上（返工没有新增执行；累计 3 次执行，每次 2 轮模型调用，共 6 次模型调用） |
| `get_workflow_details`，完整内容 | `Claude Model` 的型号是 `claude-haiku-5-5`；其余节点、参数、连线没变；未发布、未归档；n8n 里的设置仍有 `availableInMCP: true`（只在导出文件里去掉，D-008） | 对得上（n8n_writes.md 第 10 行；`workflows/99_spike.json` 和上一版只差型号和 `availableInMCP` 两处） |

红线自检监工自己跑了两种模式：默认模式 0 条违规；`--range main..HEAD`（6 个提交）0 条违规。退出码都是 0。

没抽查的：selftest.md 里的新样本监工没重跑，留给审查者。

还没补的：S0-1 的 Gateway 可选型号清单、S0-2 的余额核对，都在等用户。

## 第 2 轮返工后的抽查（2026-12-10 18:54 UTC，返工提交之后）

- n8n 只读调用一次：`search_workflow_executions`，工作流 = `99 Spike`。仍然只有返工前的那 3 条执行。和执行者报的"本轮 n8n 操作 0 次"对得上。
- 红线自检监工自己跑了两种模式：默认模式 0 条违规；`--range main..HEAD`（11 个提交，83 个新对象）0 条违规。退出码都是 0。
- 监工用本机原始文件重跑脱敏脚本，输出到临时目录，和 `workflows/99_spike.json` 逐字节相同。
- 执行者自报 Opus 5.5 / xhigh，和监工启动它时指定的一致。

没抽查的：selftest.md 里的样本监工没重跑，留给审查者。脚本本身监工没逐行读（两个脚本各五百多行），留给审查者。

还没补的：S0-1 的 Gateway 可选型号清单、S0-2 的余额核对，都在等用户。清单到手之前不送第 3 轮（同一条再不过会触发熔断）。

## 用户报的余额和花费（2026-12-11 00:19 UTC 前后，用户从 n8n Cloud 后台看的）

| 项 | 用户报的 | cost.md 按公开价算的 | 对得上吗 |
|---|---|---|---|
| 开工前余额 | 2 美元 | — | — |
| 现在的余额 | 1.99 美元 | 2 − 0.0036 = 1.9964 | 量级对得上（推断：后台显示到分并且向下取，没核实） |
| 已用合计 | 0.0036 美元 | 0.003616 | 对得上 |
| 其中 Sonnet 5.5 | 0.0033 美元 | 1 次执行 0.003288 | 对得上 |
| 其中 Haiku 5.5 | 0.0003 美元 | 2 次执行 0.000328 | 对得上 |

- **S0-2 后半句（和余额之差量级对得上）：通过。**
- 后台按型号分成两行计费，金额和按各自公开单价算的一致。这说明 Gateway 是按请求的型号计费的；"实际服务的就是请求的型号"仍是推断，但已有计费这一条旁证。
- 在这三次执行、四位小数的精度上，没有看到 Gateway 在公开价之上加价。样本很小，S4-6 再核一次。

## S0-1 的可选型号清单（还没补齐）

- 用户给了 `99 Spike` 里 `Claude Model` 节点的截图。截图不进仓库（画面里有工作流 ID）。画面上：凭证栏显示"Connect to Anthropic"，没有选中任何凭证；型号栏是"By ID"模式，值是 `claude-haiku-5-5`；没有展开的型号列表。所以这个节点在当前状态下拿不到下拉清单。
- n8n 公开文档（docs.n8n.io/deploy/use-n8n-cloud/gateway-credits）原文："For the current list of supported services and models, check the service pricing page." 那一页是 app.n8n.cloud/service-pricing。监工用抓取工具读它，返回的是空内容（推断：要登录，或内容由脚本渲染）。
- 目前有证据的：
  - 请求过并且后台有计费记录的：`claude-haiku-5-5`、`claude-sonnet-5-5`。
  - 节点定义里的默认值：`claude-sonnet-5`（没跑过）。
- 完整清单：等用户登录后从 service pricing 页抄 Anthropic 那一段（型号和单价）。拿到之前这一条算没完成，不送第 3 轮。

## 截图带出的一个新问题（不属于 S0 的验收，记进 HANDOFF 的未决问题）

界面上模型节点的凭证栏是空的，而连接器执行时走的是 Gateway credits。文档写的做法是在凭证栏选"Use Gateway credits"。所以：在界面里点执行（S5 的表单、S6 的录屏都要在界面里跑）会不会因为没选凭证而报错，没验证；用户在界面里选了以后，导出的文件里会不会多出凭证字段，也没验证。

## 型号清单补齐（2026-12-11）

用户登录后从 service pricing 页整理了 Anthropic 的型号和单价，共 11 个，监工写进了 `gateway_models.md`。其中一行的型号名用户整理时抄错，监工发现后请用户对着截图确认并更正（详见该文件）。S0-1 的清单到此补齐。前面几节里"还没补""等用户"的说法是当时的状态，以本节为准。
