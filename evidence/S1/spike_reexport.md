# S1 补充：`99 Spike` 重新导出

> 时间按 UTC，2026-12-11。监工派的补充任务，不算返工。对象用名字指代，不写 ID。
> 起因：`99 Spike` 在 n8n 里的最新版本是 2026-12-11 00:19:15 的一次**界面自动保存**（版本历史里标为 autosaved，不是经连接器改的）。用户当时在界面里打开节点截图，没有有意改动。仓库里的 `workflows/99_spike.json` 还是 2026-12-10 18:11 那一版（经连接器把型号改回 Haiku 5.5 的那次）。事实源规定运行态以 n8n 为准，所以重新导出。

## 1. 做了什么

1. 只读调用 `get_workflow_details`（`99 Spike` 的 ID，在白名单里；detailLevel = full）一次，返回原样覆盖本机 `.local/raw/99_spike.get_workflow_details.json`（不进 git）。没有改 n8n，没有执行工作流。
2. 第一次跑 `scripts/sanitize_export.py`：**报错，没写文件**，退出码 2。原文：
   ```
   脱敏结果的形状不对，未写文件：
     R2 settings 里有不认的字段 binaryMode
   ```
   按任务要求停下报监工。监工批准方案 A：只在 settings 允许名单里加 `binaryMode` 这一项，原样保留到导出里。理由是监工给的：这是往允许名单里加一个正常的工作流设置项，属于 HANDOFF 待办里预先写明的名单维护，不是 D-009 说的加规则。
3. 改脚本（见第 3 节），重跑脱敏，覆盖 `workflows/99_spike.json`，退出码 0。
4. 红线自检两种模式（先 `git add` 再跑），见第 5 节。

## 2. 新旧两版导出的差异

旧版：`s1` 上一个提交里的 `workflows/99_spike.json`（18:11 版本）。新版：本次导出（00:19 自动保存版本）。用脚本逐键比较两份脱敏后的文件，差异全部列在这里：

| # | 位置 | 旧 | 新 | 说明 |
|---|---|---|---|---|
| 1 | `settings.binaryMode` | 没有 | `"separate"` | 界面保存时写入的工作流设置（二进制数据的存放方式）。脚本原来不认，这次加进允许名单，原样保留 |
| 2 | `Look Up Order` 的 `parameters.resource` | `"row"` | 去掉 | 默认值，界面保存时省略 |
| 3 | `Look Up Order` 的 `parameters.returnAll` | `false` | 去掉 | 默认值 |
| 4 | `Look Up Order` 的 `parameters.filters.conditions[0].condition` | `"eq"` | 去掉 | 默认值（等于） |
| 5 | `Probe Agent Output` 的 `parameters.mode` | `"runOnceForAllItems"` | 去掉 | 默认值 |
| 6 | `Probe Agent Output` 的 `parameters.language` | `"javaScript"` | 去掉 | 默认值 |
| 7 | 节点坐标 `position` | Start Spike `[240,300]`；Spike Agent `[520,300]`；Claude Model `[420,520]`；Look Up Order `[640,520]`；Probe Agent Output `[800,300]` | `[240,304]`；`[528,304]`；`[416,528]`；`[640,528]`；`[800,304]` | 界面把节点吸附到网格，只影响画布位置 |

`Look Up Order` 的 `operation` 仍是 `"get"`（读取行），去掉 `resource` 只是省略了默认值，工具仍然只读。

原始内容里另有 `versionId` 和 `updatedAt`（2026-12-11T00:19:15.817Z）变了，这两项脱敏时本来就去掉，不进导出。

不变的：

| 项 | 结果 |
|---|---|
| 节点数 | 5 → 5（脚本输出"节点数：原始 5，脱敏后 5"；连接器返回 nodeCount = 5） |
| 节点名和顺序 | 相同：Start Spike、Spike Agent、Claude Model、Look Up Order、Probe Agent Output |
| 节点 id（由节点名算出的 UUID） | 相同 |
| 连线 `connections` | 完全相同 |
| 提示词、型号（`claude-haiku-5-5`）、最大轮数、数据表引用（按表名 `demo_spike`）、Code 节点代码 | 相同 |
| 未发布 | 是。取回的 `active` 为 false，`publicationStatus.status` 为 `not_published`，`activeVersionId` 为空；导出里 `active: false` |

## 3. 脚本改了哪一行

`scripts/sanitize_export.py` 的 `SETTINGS_KEYS`（settings 允许名单）里加了一行：

```
    "binaryMode",  # 2026-12-11 S1 加：界面保存时写入的二进制数据存放方式，是工作流自己的设置，原样保留
```

只改这一处。`DROP_SETTINGS`（脱敏时去掉的 settings）没变，所以 `binaryMode` 会原样留在导出里。`scripts/check_redlines.py` 没改：它对工作流文件的形状检查调用的就是 `sanitize_export.validate_export`（`import sanitize_export as rules`），用的是同一份 `SETTINGS_KEYS`，没有另一份名单。别的规则都没动。

## 4. 样本：`binaryMode` 现在能过，别的不认的字段仍然被拒

样本放在会话临时目录，不进仓库。

| # | 样本 | 命令 | 结果 |
|---|---|---|---|
| 1 | 本次取回的真实原始内容（带 `binaryMode`） | `sanitize_export.py` | 退出码 0，写出文件 |
| 2 | 同一份原始内容，settings 里再加一个不认的字段 `fooMode` | `sanitize_export.py` | 退出码 2，没写文件。原文：`脱敏结果的形状不对，未写文件：` / `R2 settings 里有不认的字段 fooMode` |
| 3 | 临时 git 仓库里放两份工作流文件：`workflows/ok.json`（样本 1 的输出）和 `workflows/bad.json`（同一份加 `fooMode`），`git add` 后跑红线自检默认模式 | `check_redlines.py . --ids <本机白名单>` | 退出码 1，只报一条：`FAIL R2 index:workflows/bad.json:145 settings 里有不认的字段 fooMode` |
| 4 | 同一个临时仓库删掉 `bad.json`、`git add` 后再跑 | 同上 | 退出码 0，违规 0 条 |

## 5. 红线自检

先 `git add` 本次全部改动，再跑两种模式，按退出码判断。运行时这几份改动已暂存、未提交，所以默认模式查到了它们；范围模式查的是 `main..HEAD` 里已提交的内容。提交之后又跑了一次两种模式，退出码写在给监工的报告里。

默认模式（`python3 scripts/check_redlines.py`）：

```
WARN 27 个历史提交（b20f3ac 及之前）的提交记录里有非示例邮箱：推送前必须处理（DECISIONS D-009）；加 --strict-history 会把它们算作违规
模式：默认（暂存区 + 未暂存改动 + 未跟踪新文件 + HEAD 全部提交的提交记录）
检查了 42 份文件（其中含工作流的 1 份）、39 个提交的提交记录，白名单 ID 11 个，违规 0 条
结论：通过
退出码 0
```

范围模式（`python3 scripts/check_redlines.py --range main..HEAD`）：

```
模式：提交范围 main..HEAD（6 个提交，整棵树共 210 个文件条目，同一路径同一内容只查一次；不在任何提交里的文件内容 0 份）
检查了 43 份文件（其中含工作流的 1 份）、6 个提交的提交记录，白名单 ID 11 个，违规 0 条
结论：通过
退出码 0
```

WARN 那一行是 S0 之前历史提交的身份信息，按 D-009 推送前处理，不影响退出码。

## 6. 对 n8n 的操作

写操作 0 次，执行 0 次。只读调用 1 次（`get_workflow_details`），已加进 `n8n_writes.md` 的只读调用表。
