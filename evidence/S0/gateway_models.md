# Gateway credits 支持的 Claude 型号（S0-1）

> 监工写的。来源：n8n Cloud 的 service pricing 页（n8n 文档 docs.n8n.io/deploy/use-n8n-cloud/gateway-credits 原文："For the current list of supported services and models, check the service pricing page."）。
> 怎么拿到的：用户 2026-12-11 登录后截了 9 张图，整理成一张表交给监工；监工没看到截图原图，只看到整理后的表。表头写的是 OpenAI 43 个、Google 24 个、Anthropic 11 个型号。下面只抄 Anthropic 这一段，11 行，和表头的数对得上。
> 单价单位：美元 / 百万 token。

| 型号 ID | 输入 | 输出 | 备注 |
|---|---|---|---|
| `claude-fable-5-1` | 10.00 | 50.00 | |
| `claude-fable-5-2` | 8.00 | 40.00 | |
| `claude-haiku-4-5-20251001` | 1.00 | 5.00 | |
| `claude-haiku-5-5` | 0.10 | 0.50 | 提示词超过 10 万 token 后 0.50 / 2.50。**本作品定的正式型号**（DECISIONS D-008）。S0 请求过，后台有计费记录 |
| `claude-opus-4-6` | 5.00 | 25.00 | |
| `claude-opus-4-7` | 5.00 | 25.00 | |
| `claude-opus-5` | 5.00 | 25.00 | |
| `claude-opus-5-5` | 4.00 | 20.00 | |
| `claude-sonnet-4-6` | 3.00 | 15.00 | |
| `claude-sonnet-5` | 2.00 | 10.00 | Anthropic 聊天模型节点定义里的默认值，S0 没跑过 |
| `claude-sonnet-5-5` | 2.00 | 10.00 | S0 请求过，后台有计费记录 |

## 一处更正

用户整理的表里，第四行的型号写成了 `claude-haiku-4-5`。监工发现它的价格和长上下文档位正好是 Haiku 5.5 的，而表里又没有 `claude-haiku-5-5`（后台却有 Haiku 5.5 的计费），就请用户回去看截图。用户 2026-12-11 确认：截图上写的是 `claude-haiku-5-5`，整理时抄错了。上表按更正后的写。其余 10 行监工没有逐行对截图。

## 和别的证据对照

- `claude-haiku-5-5`、`claude-sonnet-5-5` 这两行的单价，和 cost.md 用的 `claude-api` 技能价格表一致（0.10 / 0.50 和 2.00 / 10.00）。也就是说，这两个型号在 Gateway 上的标价等于 Anthropic 的公开价。
- 后台的实际扣费也对得上：见 supervisor_check.md"用户报的余额和花费"一节。
- 节点里拿不到这份清单：`Claude Model` 节点的型号栏是"By ID"模式，手填型号（用户的截图，见 supervisor_check.md）。

## 各型号在本作品里的状态

| 状态 | 型号 |
|---|---|
| 请求过，查表作答正确，后台按该型号计费 | `claude-haiku-5-5`（2 次执行）、`claude-sonnet-5-5`（1 次执行） |
| 清单里有，没跑过 | 其余 9 个 |

执行记录里只有请求的型号，没有服务端返回的型号（runs.md）。"实际服务的就是请求的型号"是推断，旁证是后台按型号分开计费且金额和各自的单价一致。
