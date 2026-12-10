# S0 脚本自测输出（第 1 轮返工后）

> 本机 Python 3.9.6，只用标准库。下面都是脚本的原样输出；临时目录的路径换成了 `<临时目录>`。
> 所有违规样本都放在会话的临时目录里，不在仓库内；第 4 节的 ID 全是合成的（以 SYNTH 开头），不是 n8n 里的真实 ID。
> "旧版脚本 r0"是提交 1349ad0 里的版本，用来复现审查报告 reviews/S0_r1.md 第 3、4、5 条说的漏检。

## 1. 脱敏脚本：节点数和节点名对比

命令：`python3 scripts/sanitize_export.py .local/raw/99_spike.get_workflow_details.json workflows/99_spike.json`

```
节点数：原始 5，脱敏后 5
节点名一致：是
  - Start Spike
  - Spike Agent
  - Claude Model
  - Look Up Order
  - Probe Agent Output
已写入 workflows/99_spike.json
退出码 0
```

再用一小段 Python 对比原始文件和脱敏结果：

```
n8n 报的 nodeCount：5；原始 nodes：5；脱敏后 nodes：5
节点名和类型逐个相同：True
连线相同：True
参数相同（除节点 id 外）：True
模型：claude-haiku-5-5
settings：{"executionOrder": "v1"}
```

## 2. 红线自检：整个仓库（提交前跑两遍）

默认模式（提交前：暂存区 + 未暂存改动 + 未跟踪新文件）。命令：`python3 scripts/check_redlines.py .`

```
模式：提交前（暂存区 + 未暂存改动 + 未跟踪新文件）
检查了 22 份文件内容（其中工作流 1 份）、16 条提交说明，白名单 ID 4 个，违规 0 条
结论：通过
退出码 0
```

提交范围模式。命令：`python3 scripts/check_redlines.py . --range main..HEAD`

```
模式：提交范围 main..HEAD（5 个提交）
检查了 16 份文件内容（其中工作流 1 份）、5 条提交说明，白名单 ID 4 个，违规 0 条
结论：通过
退出码 0
```

这两遍是在本文件写好、所有改动暂存之后、提交之前跑的；范围模式这时还不含本次返工的提交（它查的是 s0 分支上已有的提交），本次的内容由默认模式的暂存区检查覆盖。

## 3. 红线自检：第一次的违规样本，用新脚本再跑

样本同第一次：一个非 example 域名的邮箱、一个 example.org 子域名的邮箱（第一次被当成合规，现在按计划算违规）、一行真实作品文件夹 ID、一个 `active: true` 且含 Gmail（操作 send）、HTTP Request、Slack Tool 节点的工作流，外加一个提交说明里写了实例地址。另有一个 example.com 本身的邮箱和一个只读数据表节点，用来确认不误报。

命令：`python3 scripts/check_redlines.py <临时目录> --ids .local/n8n_ids.json`

```
FAIL R1 index:notes.md:1 邮箱域名不是 example.com/.org/.net 本身：realmail.test
FAIL R1 index:notes.md:2 邮箱域名不是 example.com/.org/.net 本身：b.example.org
FAIL R2 index:notes.md:3 出现白名单里的 n8n ID（长度 16）
FAIL R4 index:workflows/bad.json:3 active 为 true（已发布）
FAIL R4 index:workflows/bad.json:5 能对外发消息的节点：Send Mail（n8n-nodes-base.gmail）
FAIL R4 index:workflows/bad.json:6 能对外发消息的节点：Call Out（n8n-nodes-base.httpRequest）
FAIL R4 index:workflows/bad.json:7 能对外发消息的节点：Slack Tool（n8n-nodes-base.slackTool）
FAIL R2 commit:d9fefd9:1 提交说明里出现实例主机名或 n8n ID
模式：提交前（暂存区 + 未暂存改动 + 未跟踪新文件）
检查了 2 份文件内容（其中工作流 1 份）、1 条提交说明，白名单 ID 4 个，违规 8 条
结论：不通过
退出码 1
```

## 4. 返工新增的样本

合成白名单 `<临时目录>/ids.json` 里登记：主机名 synthetic-host.invalid，项目、文件夹、工作流、数据表各一个 SYNTH 开头的 ID。

- A（报告第 3 条）：一个文件里四个邮箱，域名分别是 example.com、example.org（这两个合规）、sub.example.com、realmail.test。旧版只报 realmail.test；新版两个都报。
- B（报告第 4 条）：把含合成文件夹 ID 的文件加进暂存区，再把磁盘上的同名文件改干净。旧版通过；新版从暂存区读出这个 ID，报错。
- C（报告第 4 条）：先提交含合成表 ID 的文件，再用干净内容提交覆盖。旧版和新版默认模式都通过（当前内容确实干净）；新版范围模式 `--range base..HEAD` 报出历史提交里的残留。
- D（报告第 5 条）：在原始导出的副本里把数据表工具改成按下拉值（mode=list）或按 ID（mode=id）引用一个白名单之外的合成表 ID，并给模型节点加一个白名单之外的合成凭证 ID。旧版脱敏照常输出、表 ID 原样留着；新版报错退出（退出码 2），不写文件。对照样本（表按名字引用）新版正常输出，凭证 id 去掉、只留 name，settings 里没有 availableInMCP。
- E（报告第 5 条）：在 workflows/ 下放一个"漏网"导出：顶层有 id、versionId、meta，数据表按下拉值引用白名单之外的合成表 ID 并带 cachedResultUrl，节点带 webhookId，模型节点凭证带白名单之外的合成凭证 ID，settings 里有 errorWorkflow，另有一个 Gmail 发送节点。旧版只报 Gmail；新版按 JSON 字段逐项报出，不依赖白名单。

```
=== A 邮箱子域名 ===
[旧版脚本 r0]
$ python3 <临时目录>/check_redlines_r0.py <临时目录>/a --ids <临时目录>/ids.json
FAIL R1 notes.md:4 邮箱域名不在 example.com/.org/.net：realmail.test
检查了 1 个文件（其中工作流 0 个），白名单 ID 4 个，违规 1 条
结论：不通过
退出码 1

[新版脚本]
$ python3 scripts/check_redlines.py <临时目录>/a --ids <临时目录>/ids.json
FAIL R1 index:notes.md:3 邮箱域名不是 example.com/.org/.net 本身：sub.example.com
FAIL R1 index:notes.md:4 邮箱域名不是 example.com/.org/.net 本身：realmail.test
模式：提交前（暂存区 + 未暂存改动 + 未跟踪新文件）
检查了 1 份文件内容（其中工作流 0 份）、0 条提交说明，白名单 ID 4 个，违规 2 条
结论：不通过
退出码 1

=== B 暂存了带白名单值的文件，再把磁盘改干净 ===
[git 状态]
AM notes.md

[旧版脚本 r0]
$ python3 <临时目录>/check_redlines_r0.py <临时目录>/b --ids <临时目录>/ids.json
检查了 2 个文件（其中工作流 0 个），白名单 ID 4 个，违规 0 条
结论：通过
退出码 0

[新版脚本，提交前模式]
$ python3 scripts/check_redlines.py <临时目录>/b --ids <临时目录>/ids.json
FAIL R2 index:notes.md:1 出现白名单里的 n8n ID（长度 16）
模式：提交前（暂存区 + 未暂存改动 + 未跟踪新文件）
检查了 3 份文件内容（其中工作流 0 份）、1 条提交说明，白名单 ID 4 个，违规 1 条
结论：不通过
退出码 1

=== C 脏提交之后用干净提交覆盖 ===
[旧版脚本 r0]
$ python3 <临时目录>/check_redlines_r0.py <临时目录>/c --ids <临时目录>/ids.json
检查了 2 个文件（其中工作流 0 个），白名单 ID 4 个，违规 0 条
结论：通过
退出码 0

[新版脚本，提交前模式]
$ python3 scripts/check_redlines.py <临时目录>/c --ids <临时目录>/ids.json
模式：提交前（暂存区 + 未暂存改动 + 未跟踪新文件）
检查了 2 份文件内容（其中工作流 0 份）、3 条提交说明，白名单 ID 4 个，违规 0 条
结论：通过
退出码 0

[新版脚本，范围模式 base..HEAD]
$ python3 scripts/check_redlines.py <临时目录>/c --ids <临时目录>/ids.json --range base..HEAD
FAIL R2 7faf255:notes.md:1 出现白名单里的 n8n ID（长度 16）
模式：提交范围 base..HEAD（2 个提交）
检查了 2 份文件内容（其中工作流 0 份）、2 条提交说明，白名单 ID 4 个，违规 1 条
结论：不通过
退出码 1
```

```
=== D 脱敏：白名单之外的合成表 ID ===
[旧版脚本 r0，mode=list]
$ python3 <临时目录>/sanitize_export_r0.py <临时目录>/d_list.json <临时目录>/d_list_r0_out.json --ids <临时目录>/ids.json
节点数：原始 5，脱敏后 5
节点名一致：是
  - Start Spike
  - Spike Agent
  - Claude Model
  - Look Up Order
  - Probe Agent Output
已写入 <临时目录>/d_list_r0_out.json
退出码 0

旧版输出里的 dataTableId： {'__rl': True, 'mode': 'list', 'value': 'SYNTHtblNOTLISTED', 'cachedResultName': 'demo_x'}

[新版脚本，mode=list]
$ python3 scripts/sanitize_export.py <临时目录>/d_list.json <临时目录>/d_list_out.json --ids <临时目录>/ids.json
引用无法脱敏，未写文件：节点 Look Up Order：dataTableId 是按 list 引用的，值不在白名单里，没法改成按名字引用
退出码 2

[新版脚本，mode=id]
$ python3 scripts/sanitize_export.py <临时目录>/d_id.json <临时目录>/d_id_out.json --ids <临时目录>/ids.json
引用无法脱敏，未写文件：节点 Look Up Order：dataTableId 是按 id 引用的，值不在白名单里，没法改成按名字引用
退出码 2

ls: <临时目录>/d_id_out.json: No such file or directory
ls: <临时目录>/d_list_out.json: No such file or directory

[新版脚本，按表名引用的对照样本]
$ python3 scripts/sanitize_export.py <临时目录>/d_ok.json <临时目录>/d_ok_out.json --ids <临时目录>/ids.json
节点数：原始 5，脱敏后 5
节点名一致：是
  - Start Spike
  - Spike Agent
  - Claude Model
  - Look Up Order
  - Probe Agent Output
已写入 <临时目录>/d_ok_out.json
退出码 0

凭证： {'anthropicApi': {'name': 'Some Anthropic'}}
settings： {'executionOrder': 'v1'}
合成凭证 ID 还在不在输出里： False

=== E 红线自检：workflows/ 里的漏网导出（合成表 ID、合成凭证 ID 都不在白名单里）===
[旧版脚本 r0]
$ python3 <临时目录>/check_redlines_r0.py <临时目录>/e --ids <临时目录>/ids.json
FAIL R4 workflows/leaky.json:56 能对外发消息的节点：Send Mail（n8n-nodes-base.gmail）
检查了 1 个文件（其中工作流 1 个），白名单 ID 4 个，违规 1 条
结论：不通过
退出码 1

[新版脚本]
$ python3 scripts/check_redlines.py <临时目录>/e --ids <临时目录>/ids.json
FAIL R2 index:workflows/leaky.json:2 顶层有实例字段 id
FAIL R2 index:workflows/leaky.json:4 顶层有实例字段 meta
FAIL R2 index:workflows/leaky.json:3 顶层有实例字段 versionId
FAIL R2 index:workflows/leaky.json:71 settings 里有 errorWorkflow（指向别的工作流的 ID）
FAIL R2 index:workflows/leaky.json:12 节点 Look Up Order：字段 webhookId 不该出现（webhookId）
FAIL R2 index:workflows/leaky.json:12 节点 Look Up Order：dataTableId 不是按名字引用（mode=list，parameters/dataTableId）
FAIL R2 index:workflows/leaky.json:12 节点 Look Up Order：字段 cachedResultUrl 不该出现（parameters/dataTableId/cachedResultUrl）
FAIL R2 index:workflows/leaky.json:33 节点 Claude Model 的凭证 anthropicApi 带 id
FAIL R4 index:workflows/leaky.json:56 能对外发消息的节点：Send Mail（n8n-nodes-base.gmail）
模式：提交前（暂存区 + 未暂存改动 + 未跟踪新文件）
检查了 1 份文件内容（其中工作流 1 份）、0 条提交说明，白名单 ID 4 个，违规 9 条
结论：不通过
退出码 1
```
