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
