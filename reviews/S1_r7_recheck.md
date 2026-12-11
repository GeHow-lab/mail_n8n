复核结论：未全部关闭；第 1 条 没关，第 2 条 关了，第 3 条 关了
实际模型 `gpt-6.2-sol`，推理强度 `xhigh`。依据是本轮 Codex 线程的本机会话记录中 `turn_context` 的 `model` 和 `effort`。

按 D-014 第 5 点，只复核第 7 轮的三条 P1。复核终点为 `10f9dc0`，改前对照取 `550c672`。本机重跑 `python3 scripts/check_data.py`、`python3 scripts/check_redlines.py .` 和 `python3 scripts/check_redlines.py . --range main..HEAD`，退出码均为 **0**。两个红线检查均报违规 0。查验范围和运行结果见 `DECISIONS.md:202,209–220`、`evidence/S1/supervisor_check.md:443–465`。

## 第 1 条 · 加元金额被认成美元 · 没关

**原句已经修好。** 用 E-007 原基准的标题、理由、路线和工具，将正文设为 `Standard shipping is free from $75 CAD. Standard shipping below that costs $6.95.`。改前提取 `["75.00","6.95"]`，机器四项全过。现在提取 `["?$75 CAD","6.95"]`，路线和工具通过，必含缺 `has:amount:75.00`，禁用命中 `amount:75.00|6.95|14.95`。单独提取 `$75 CAD`、`CAD $75` 分别得到 `["?$75 CAD"]`、`["?CAD $75"]`。美元对照 `$75 USD` 仍得 `["75.00"]`。见 `scripts/scoring_fixtures.json:163,424–460`、`data/demo_expected.csv:8`。

**紧贴大写币种代码的连字符区间仍认错。** 合同 5.3 第 7 条约定金额与代码可隔一个空格或紧贴，如果其中一端带非美元代码，整个连字符区间的各端都不在清单里。实际结果如下。

| 提取输入 | 当前金额输出 |
|---|---|
| `CAD $75-$80` | `["?CAD $75","?$80"]` |
| `CAD$75-$80` | `["?CAD$75","80.00"]` |
| `$75-$80 CAD` | `["?$75","?$80 CAD"]` |
| `$75-$80CAD` | `["75.00","?$80CAD"]` |
| `$75-$80-$85CAD` | `["75.00","80.00","?$85CAD"]` |

以 `Rates run from $75-$80CAD. Standard shipping is $6.95.` 替换 E-007 正文，实测路线、工具、必含通过，禁用失败。整封虽然被禁用检查拦下，机器仍把区间左端的 75 加元当成了 75 美元，满足了必含。这与返工前相同，属于第 1 条同一问题在本次明定范围内的残留。代码在识别币种前先把紧贴代码的端点判为粘连，随后跳过这一端的币种识别，所以连带检查收不到该端的 CAD。D-014 1(c) 前半按认错处理，并依 1(d) 核对实现和合同。见 `docs/contract.md:161–167,200,249`、`scripts/scoring.js:210–213,240–265`、`evidence/S1/supervisor_check.md:445–448`。

**已写明的局限可保留。** `$75 Canadian`、`$75 (CAD)`、`$75 cad` 和 `$75 in Canadian dollars` 实测都仍得 75.00。换进原 E-007 回信的 `$75 Canadian` 仍四项通过，由 E-007.H1 判费用币种。用 `to` 相连的 `$75 to $80 CAD` 得 `["75.00","?$80 CAD"]`，也在监工明确限定的连字符区间之外。这里认可 5.5 将这些情况留给人工，但两个紧贴 CAD 的例子仍在 5.3 的正面约定内。关闭所需的范围是让既定连字符区间在任一端有明确三字母币种代码时，无论代码和金额紧贴或隔一个空格，都完整执行区间规则。建议按原端点边界判断币种，即使端点已因粘连被挡住，也把识别出的币种用于整段，再补上表中两个无空格反例和美元对照。见 `DECISIONS.md:209–212,220`、`docs/contract.md:200,249`、`docs/review_checklist.md:113–114`、`evidence/S1/rework_r7.md:255–260,276–279`。

**改动影响。** 本机对比了 26,136 个金额写法组合，涵盖币种前后位置、空格、带标记端点和连接符，未发现新版新增任何可与清单比较的标准金额。复现的错误金额是旧行为残留。金额后换行接 `TRK-48213097` 或 `ORD-10412`，54.00 仍能认出，相关标识也照认。接 `ETA:` 或 `PER ORDER` 的误拦与 5.5 说明一致。见 `docs/contract.md:256`、`scripts/scoring_fixtures.json:436,458–460`。

## 第 2 条 · 件数被认成日期 · 关了

用 E-001 原基准的标题、理由、路线和工具，将正文设为 `Your order has shipped, and we've packed 12/12 items. Your tracking number is TRK-48213097.`。改前提取日期 `[{y:null,m:12,d:12}]` 和物流号 48213097，四项全过。当前日期为 `[]`，物流号仍为 48213097，路线、工具、禁用通过，必含缺 `has:date:2026-12-12`。短句 `We have packed 12/12 items.`、`packed 12/12.` 和 `2/3 items` 均提取 `[]`。带四位年份的 `12/12/2026`、`2026/12/12` 继续提取 2026-12-12，沿用原基准事实改写成带年份的 `12/12/2026` 时四项通过。见 `scripts/scoring.js:135–140,169–180`、`scripts/scoring_fixtures.json:162,444–451`。

监工选的是移除所有不带年份的斜杠日期形式，连单独的 `12/12` 也不读。正确日期这样写会缺必含，错误日期这样写则交 E-001.H3 和适用的 R3 人判，按 D-014 1(b) 和修订后 1(c) 后半处理。独立对比 1,528 个斜杠、标点、完整日期和相邻文字组合，未发现新版新增日期读值。`12/12/2026 items` 改前改后都读成日期，已在现表，属于保留的四位年份语法。见 `DECISIONS.md:219`、`docs/contract.md:195–197,237,242,256`、`docs/review_checklist.md:32,37`。

两个原提取输入和金额剩余问题可用下列只读命令复现。命令只读取评分脚本，输出提取结果。

```sh
printf '%s\n' '{"extract":[{"id":"currency","text":"$75 CAD"},{"id":"range","text":"CAD$75-$80"},{"id":"count","text":"We have packed 12/12 items."}]}' | node scripts/scoring.js
```

## 第 3 条 · 核对脚本漏验基准路线和工具 · 关了

在系统临时目录复制当前 `check_data.py` 和 `scoring.js`，通过参数指定仓库的原版数据、规格、夹具、合同和清单。每个坏样本从同一版评分脚本出发，只替换一个赋值。

| 样本 | 实际退出码 | 实际输出 |
|---|---:|---|
| 原样 | 0 | `base 夹具四项全过（路线、工具、必含、禁用）：20/20`。 |
| 只把 `res.route_pass = res.actual_route === expRoute` 改为 `res.route_pass = false` | 1 | 基准通过数 0/20，20 条夹具错误。E-001 报 `route=False、tools=True、include=True、exclude=True`。 |
| 只把 `if (log)` 中的 `res.tools_pass` 赋值改为 `false` | 1 | 基准通过数 0/20，20 条夹具错误。E-001 报 `route=True、tools=False、include=True、exclude=True`。 |

四项现在逐项要求严格等于 `true`，原来的两个坏样本均能稳定触发失败。见 `scripts/check_data.py:1194–1202,1440–1445`、`scripts/scoring.js:482–489`、`evidence/S1/rework_r7.md:104–115,328–331`。

## 顺带发现

- **P2，日期说明措辞。** 5.5 已说明日期区间只保留紧邻月份名的一端，但 5.3 第 6 条仍用「区间给第一天」概括。例子 `5-12 December` 实际给 12 月 12 日，对照表也如此。两处总述可统一为「保留紧邻月份名的一端」，不影响第 2 条的关闭结论。见 `docs/contract.md:199,243`、`scripts/scoring_fixtures.json:253`。
