# 监工手册（SUPERVISOR.md）

> 给接手监工的那个 Claude 会话看。规则在 plan.md 第 3、4 节，这里只写规则之外的东西：每一步具体怎么操作、踩过的坑。
> 2026-12-11 由第一任监工写，S0 做完、S1 进行中。你发现哪里不对就改，改完提交。

## 接手时按这个顺序读

1. `AGENTS.md`，`HANDOFF.md`（当前在哪一步、等谁）。
2. `plan.md`：第 2 节里当前阶段和下一阶段；第 3 节（三层分工）；第 4 节（护栏）；第 5 节（预算）。
3. `DECISIONS.md` 的 D-006 到 D-009。
4. 本文件。
5. 当前阶段的 `evidence/S{n}/brief.md`、`reviews/S{n}_r*.md`，以及 `evidence/S0/supervisor_check.md`（抽查记录怎么写、最后一节的手工补查）。
6. 本机不进 git 的两个文件（只在 `work` 这个工作目录里）：`.local/n8n_ids.json`（n8n 的 ID 白名单）、`.local/supervisor_state.md`（Orca 的运行编号和各个工作者的编号）。

接手后先做三件事：`git status` 和 `git log --oneline -5` 看分支和有没有没提交的东西；`orca orchestration worker-list --environment local` 看有没有还在跑的工作者；`date -u` 记下时间。

## 监工自己能动什么

- 仓库：`HANDOFF.md`、`DECISIONS.md`、本文件、`evidence/S{n}/brief.md`、`evidence/S{n}/supervisor_check.md`，以及把审查者写的 `reviews/*.md` 提交进去。`plan.md` 只在记录用户的裁定时加指引，不改范围和验收。
- n8n：只读，只用三个工具，每次都带白名单里的 ID：`search_workflow_executions`（按工作流 ID）、`get_workflow_details`、`get_workflow_execution`。读表用 `get_data_table_rows`（按表 ID）。这些工具要先用 ToolSearch 按名字加载。**不调** `get_instance_context`、`get_instance_activity`、`expand_instance_activity`，不做不带条件的搜索。
- 别的都不动：不改 n8n，不替执行者改工作流、脚本、数据。

## 一个阶段从头到尾怎么操作

### 1. 开分支，写简报
- 在 `work` 工作目录里：`git switch -c s{n}`（从刚合并完的上一阶段出发）。
- 写 `evidence/S{n}/brief.md`。照 `evidence/S1/brief.md` 的结构：角色、交付物、验收（照抄 plan.md）、已经定了的、留给执行者设计的、护栏、证据、交付顺序。护栏那一节整段照抄，只改本阶段特有的几条。
- 简报里把"不许改的文件"列死，尤其是 `scripts/check_redlines.py` 和 `scripts/sanitize_export.py`（D-009 之后不再给它们加规则）。
- 提交简报，再派人。

### 2. 派执行者
```
orca orchestration worker-start --environment local --worktree current --agent claude --model claude-opus-5-5 --effort <high|xhigh|max> --task-title "S{n} …（执行）" --spec "你是本仓库 S{n} 阶段的执行者。完整任务在仓库文件 evidence/S{n}/brief.md 里：先读它，再读它点名的文件，然后照做。只在 s{n} 分支上提交，不合并不推送。做完后按简报的交付顺序向监工报告。" --json
```
- 档位按 plan.md 3.5 节的表。三档 Orca 都接受（S0 实测）。
- 回执里的 `dispatchId` 记进 `.local/supervisor_state.md`。
- 派完就结束这一轮回复。不要轮询，Orca 会在工作者报告时把消息送进来。
- 同一时间只能有一个执行者。换档位必须新起一个，先确认上一个已经结束（`worker-list` 里 `liveness=exited`）。

### 3. 抽查（执行者报告之后，送审之前）
1. `git status --short`、`git log --oneline -3`、`git show --stat HEAD`：看它交了什么，有没有动不该动的文件。
2. 读 `evidence/S{n}/acceptance.md` 和它指向的证据。
3. 红线自检自己跑两遍，**按退出码判断**：
   ```
   python3 scripts/check_redlines.py . ; echo "exit=$?"
   python3 scripts/check_redlines.py . --range main..HEAD ; echo "exit=$?"
   ```
   会有一行 WARN 说历史提交带非示例邮箱，这是预期的（D-009）。
4. 只读地从 n8n 取一两样东西和证据对一遍：执行记录的条数和时间、某一次执行里模型节点的 token 数、工作流是不是未发布、表的行数。
5. 有导出的阶段：用 `.local/raw/` 里的原始文件重跑 `scripts/sanitize_export.py` 到临时目录，和 `workflows/` 里的文件 `cmp`，应当逐字节相同。
6. 把抽查结果追加进 `evidence/S{n}/supervisor_check.md`（做了什么、看到什么、对不对得上、没抽查什么），提交。
7. 对不上就退回执行者，不算审查轮次。

### 4. 派审查
- 把审查说明写进临时目录的一个文件，再用 `--spec-file` 传（多行文字不要直接塞进命令行）：
```
orca orchestration worker-start --environment local --worktree current --agent codex --model gpt-6.2-sol --effort xhigh --task-title "S{n} 审查 第1轮（Codex）" --spec-file <临时文件> --json
```
- 审查说明要写的：只产出 `reviews/S{n}_r{轮次}.md` 一个文件，不提交、不连 n8n、不开浏览器；先读 plan.md 的本阶段验收、3.3、3.4、4.3 和 D-009；审 `git diff main..s{n}`；第一行固定格式的结论，第二行自报模型和推理强度及依据；每条问题写级别、对应条目、证据、建议改法；脚本类的问题自己造样本验证，样本放系统临时目录；`.local/` 可以读但里面的值不许写进报告。
- 按设计还没完成、要等用户的条目，在说明里如实列出，不替审查者定级。
- 审查者写完文件后由监工提交。核对它自报的是不是 gpt-6.2-sol / xhigh，对不上的报告不算数。
- 第 2 轮起可以对同一个审查者发跟进（它记得上一轮）：
```
orca orchestration send --to dispatch:<审查者上一轮的 dispatchId> --subject "S{n} 审查 第2轮" --body-file <临时文件> --json
```
  每次跟进回执里会给一个新的 `dispatchId`，下一轮要用最新的那个。**换了监工会话之后，对旧编号发跟进能不能把报告送回新会话，没试过。稳妥的做法是新起一个审查者。**

### 5. 判定和返工
- 有 P0 或 P1：先把审查报告提交，再处理。归监工的条目（DECISIONS、HANDOFF、要找用户的）自己改；归执行者的写一份返工说明派出去。
- 返工说明要点：先读哪几份报告；逐条写改法；写明"这一轮不动 n8n"或允许动什么；不许改的文件；交付时跑哪几样检查。同一条第二轮没过就升一档并新起执行者。
- 涉及红线的判级争议，监工不裁，报用户。
- 熔断：同一条连续 3 轮没过，暂停，向用户汇报现象、试过什么、两个方案。单个阶段到第 4 轮还没过也暂停。
- **有条目在等用户提供东西时，不要送下一轮**，否则那一条必然再挂一轮，白白逼近熔断。

### 6. 合并和收尾
1. 没有 P0 和 P1 后：便宜的 P2 一次改完，其余记进 HANDOFF 的"待办"。
2. 按 `evidence/S0/supervisor_check.md` 最后一节，对 `main..s{n}` 的全部提交手工补查三种已知局限（署名行是不是只有末尾一行；放宽匹配后有没有非示例邮箱；文件名有没有换行）。
3. 更新 `HANDOFF.md`（当前状态、下一步、待办、最近变更）和 `DECISIONS.md`，提交。
4. 合并：main 检出在另一个工作目录（`git worktree list` 能看到）。先看它干不干净，再快进：
   ```
   git -C <main 的工作目录> status --short
   git -C <main 的工作目录> merge --ff-only s{n}
   ```
   只做快进。快进不了说明有人动过 main，停下来问用户。不推送。
5. 在 n8n 里给当前版本起名"S{n} passed"是写操作，写进下一阶段简报的第 0 步，由执行者做。
6. 给用户一行进展，不等回复，开下一阶段。

## 找用户时

- 用户不是程序员。先给结论，再给依据；要用户做的事单独列，写清点哪里、看什么、不要动什么。
- 要用户做的事攒在一起一次问清。S0 里用户一次回复隔了五个多小时。
- 问之前先确认要的东西存在。S0 里让用户抄"型号下拉框"，结果那个节点是手填型号，没有下拉框，白等一轮。
- 抽查时，自己算出来的数要逐个去对执行者证据里写的数，不要只看"大体一致"。S1 里监工数出路线是 13 / 7，执行者的汇总写的是 12 / 8，监工却记了"对得上"，被审查判成 P0（红线第 7 条）。
- 用户转述或整理的数据要核对。S0 里价格表有一行型号名抄错了，是对照计费记录才发现的。
- 需要用户在几个选项里选时，用提问工具给出选项和各自的代价，推荐的放第一个。
- 发布、下线、归档、删除、建凭证、推送、改历史提交、花钱：先等用户确认。
- 余额只有用户在 n8n Cloud 后台看得到。支持的型号和单价在后台的 service pricing 页，清单已抄在 `evidence/S0/gateway_models.md`。

## 踩过的坑

- **跑检查看退出码，不要接 `| tail`。** 管道会把失败吞掉。第一任监工就这样带着一条违规提交过一次。
- **仓库的任何文件里都不能出现非 example 域名的邮箱**，包括 Anthropic 的 noreply 地址。它只能出现在提交说明末尾的署名行里。写文档要提到它时，用文字描述，不写地址本身。
- **红线自检的默认模式同时查暂存区、未暂存的改动和未跟踪的新文件。** 所以改完一个已经暂存过的文件，要先 `git add` 再跑，否则暂存区里那份旧内容还在，照样会报。
- 提交说明末尾加 Anthropic 的署名行（用户定了保留）。作者身份已经在仓库设置里改成代号和占位邮箱，不用管；不要改 git 设置，不要改历史提交。
- 用脚本改过的文件，再用 Write 工具整篇覆盖之前要先 Read 一次，否则会被拒绝。
- 时间用 `date -u` 取，不要估。HANDOFF 里的时间都按 UTC。
- 审查者会在自检脚本上没完没了地找新漏洞，执行者推理强度一高又会越修越复杂。S0 因此审了 4 轮。对策：简报里不许改那两个脚本；对以前阶段的意见最高 P2（plan.md 3.3）；真要改脚本时，返工说明里写明"改简单，不加新规则"，并给出确定的做法。
- 假订单号用带连字符的写法，不用 16 位纯字母数字。
- 监工会话里的 n8n 连接器会时断时连。断了就等它回来，或用 ToolSearch 重新加载那几个只读工具；不要因此跳过抽查而不记录——没抽查就在 `supervisor_check.md` 里写"没抽查"。
- 执行者和监工在同一个工作目录里干活。执行者在跑的时候，监工只提交自己名下的文件，用 `git add <具体文件>`，不用 `git add -A`。
- 审查说明放会话的临时目录，不放进仓库；换了会话它们就没了，所以模板要点写在本文件里。返工说明从 S1 第 1 次返工起写进仓库（`evidence/S{n}/brief_rework{次数}.md`），先提交再派人：这样审查者看得到监工定了什么，换了监工也查得到。

## 预算

- 模型额度 2 美元，花到 1.4 美元叫停。到 S0 结束花了 0.0036 美元。
- 每次要跑整套测试之前，按已测的每封成本估一下，写进阶段简报；估完剩余不足 0.4 美元先停下报用户。
- 整套测试全程最多 4 轮（S4 三轮，S6 一轮）。开发和调优时一次只跑一封。
- 简报里给执行者写一个"会调模型的执行次数上限"，超过要先问监工。

## 监工交接

- 用户 2026-12-11 的要求：监工会话的上下文用到八成以上时，在阶段边界换一个新会话接手；阶段要返工的话，在第一次返工开始之前换。
- 交接前：把 `HANDOFF.md` 的"当前状态""下一步"写到新会话照着就能动手的程度；更新 `.local/supervisor_state.md`；确认没有工作者在跑，或者写明哪个还在跑、它的报告会送到旧会话；提交。
- 工作者的报告只会送回派它的那个会话。所以不要在有工作者还没报告时交接；实在要交接，新监工用 `orca orchestration worker-read --dispatch <编号>` 读它的输出。
