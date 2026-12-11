# S2-3 的温度：为什么节点里不设

结论：`claude-haiku-5-5` 不接受非默认温度，模型节点里不设温度，导出的 JSON 里也没有这一项。S2-3 的温度条件按 plan.md 括号里"节点不提供这个选项时在证据里注明"的情况处理：这是监工 2026-12-11 的裁定（DECISIONS D-016，`evidence/S2/supervisor_check.md`），已告知用户，用户可以改。**这里不写"温度不高于 0.2 已满足"。**

经过：执行 #1 时节点里设了 0.2，发现请求里没有带温度，执行者停下来问监工（简报第 7 节的停手条件"模型或接口不接受温度参数"）。监工选了"去掉温度、thinking 照旧关"，#1 计入调试次数。

## (a) 执行 #1：节点里设了 0.2，请求里没有温度

- 当时节点的设置（第 1 次写操作建工作流时写进去的，建好后用 `get_workflow_details` 取回核对过）：`Claude Model` 的 `options` 是 `maxTokensToSample: 1024`、`temperature: 0.2`、`thinkingMode: "disabled"`。
- 执行 #1 的记录里，`Claude Model` 节点发给模型的请求参数（`inputOverride` 里的 `options`）有这些键，**没有 `temperature`**：

  | 键 | 值 |
  |---|---|
  | `anthropic_api_key` | 密钥占位（凭证引用，不是密钥本身） |
  | `model` | `claude-haiku-5-5` |
  | `anthropic_api_url` | Gateway 的地址（带实例信息，不贴） |
  | `max_tokens` | `1024` |
  | `invocation_kwargs` | `{"thinking": {"type": "disabled"}}` |
  | `client_options` | 连接设置（不贴） |
  | `streaming` | `false` |
  | `api_key` | 密钥占位 |

- 这是节选，不是执行记录原文（原文带实例信息，D-008）。执行成功，模型没有报错。

## (b) 节点自己对这个字段的说明

连接器的 `get_node_types` 工具返回的 `@n8n/n8n-nodes-langchain.lmChatAnthropic` 1.6 版节点定义里，`temperature` 字段的说明原文：

> Controls randomness: Lowering results in less random completions. As the temperature approaches zero, the model will become deterministic and repetitive. Not supported on newer Anthropic models (Claude Opus 4.7+, Claude Sonnet 5+) — ignored there.

同一份定义里这个字段的默认值是 0.7。说明里点名的是 Opus 4.7 以上和 Sonnet 5 以上，**没有点名 Haiku 5.5**；Haiku 5.5 也被忽略，是 (a) 里实际看到的（已核实），节点按什么规则判断的没查（推断：按型号是不是较新的一代）。

## (c) 接口文档怎么说

出处：Claude Code 自带的 `claude-api` 技能里的两份文档（监工核对时记的型号表缓存日期是 2026-11-03）。

- `shared/model-migration.md` 的"Migrating to Claude Haiku 5.5"一节：

  > Claude Haiku 4.5 accepts `temperature`, `top_p`, and `top_k`. On Claude Haiku 5.5, omit all three and guide the model's behavior from the prompt instead. On API version `2023-06-01` the accepted values are narrow: `temperature` must be `1`, and `top_p` must be `0.99`, its default; any other value of either returns a 400 (a `top_p` of `1` included), and so does any `top_k` value, and so does a request that sends both `temperature` and `top_p`. This holds on every request, whether or not thinking is used. On API version `2026-10-21`, any value of any of the three returns a 400.

- `shared/models.md` 的 Haiku 5.5 一条里也写了：non-default sampling parameters (on API version `2026-10-21`, any value is rejected) ... return a 400。

没核实的：n8n 的 Gateway 用的是哪个接口版本（没查）。不管哪个版本，0.2 都不是接受的值。

## (d) 去掉温度以后：验收执行 #9 的请求

第 2 次写操作把 `Claude Model` 的 `options` 改成只有 `maxTokensToSample: 1024`、`thinkingMode: "disabled"`。验收第 1 次（执行 #9，E-004）的请求参数节选：

| 键 | 值 |
|---|---|
| `anthropic_api_key` | 密钥占位 |
| `model` | `claude-haiku-5-5` |
| `anthropic_api_url` | Gateway 的地址（不贴） |
| `max_tokens` | `1024` |
| `invocation_kwargs` | `{"thinking": {"type": "disabled"}}` |
| `client_options` | 连接设置（不贴） |
| `streaming` | `false` |
| `api_key` | 密钥占位 |

和 (a) 的键完全一样，同样没有 `temperature`。#2 到 #13 每次取 token 数时都看了这一段，都没有 `temperature`，`invocation_kwargs` 都是 thinking 关。导出的 `workflows/01_triage_and_draft.json` 里 `Claude Model` 的 `options` 也只有这两项。

## 影响

- 这个型号压不了随机性：同一封邮件跑两次，结果可能不一样。本阶段就看得到：同一版提示词（v3）、同一封邮件，#7 和 #10（E-007）的回信措辞不同，#8 和 #12（E-017）的理由和正文也不同；#6 还交出过一次不合格式的答案。
- S4 要求两轮都达标，会直接受影响；S6 的 README 要照实写"没有用温度压随机性"（D-016）。
