# S0 脚本自测输出

> 本机 Python 3.9.6，只用标准库。下面都是脚本的原样输出。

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
```

## 2. 脱敏脚本：合成样本（临时目录，不进仓库）

在原始内容的副本里人为加上：数据表工具改成按 ID 引用（`mode: list`，带指向实例的 `cachedResultUrl`）、模型节点加一个假的凭证 ID、触发节点加 webhookId、meta 加 instanceId。脚本输出：表改回按表名引用 `{"__rl": true, "mode": "name", "value": "demo_spike"}`；凭证只剩 `{"name": "Gateway credits"}`；webhookId、meta 都没了；假凭证 ID 不在输出里。

再在一个节点的备注里塞进作品文件夹的 ID（脚本不认识的位置）：脚本输出 `脱敏后仍有残留，未写文件：1 处（内容不打印）`，退出码 2，没有写出文件。

## 3. 红线自检：整个仓库

命令：`python3 scripts/check_redlines.py .`（提交前在本文件写好之后又跑了一次，结果见 acceptance.md）

```
检查了 18 个文件（其中工作流 1 个），白名单 ID 4 个，违规 0 条
结论：通过
退出码 0
```

## 4. 红线自检：故意造的违规样本（临时目录，不进仓库）

样本是一个临时 git 仓库，里面放了：一个非 example 域名的邮箱、一行作品文件夹的 ID、一个 `active: true` 且含 Gmail（操作 send）、HTTP Request、Slack Tool 节点的工作流，外加一个提交说明里写了实例地址。另有两个合规邮箱（example.com、example.org 的子域名）和一个只读数据表节点，用来确认不误报。

命令：`python3 scripts/check_redlines.py <临时目录> --ids .local/n8n_ids.json`

```
FAIL R1 notes.md:1 邮箱域名不在 example.com/.org/.net：realmail.test
FAIL R2 notes.md:3 出现白名单里的 n8n ID（长度 16）
FAIL R4 workflows/bad.json:3 active 为 true（已发布）
FAIL R4 workflows/bad.json:5 能对外发消息的节点：Send Mail（n8n-nodes-base.gmail）
FAIL R4 workflows/bad.json:6 能对外发消息的节点：Call Out（n8n-nodes-base.httpRequest）
FAIL R4 workflows/bad.json:7 能对外发消息的节点：Slack Tool（n8n-nodes-base.slackTool）
FAIL R2 commit:d9fefd9:1 提交说明里出现实例主机名或 n8n ID
检查了 2 个文件（其中工作流 1 个），白名单 ID 4 个，违规 7 条
结论：不通过
exit=1
```

7 条全部报出，合规的几行没有误报，退出码 1。
