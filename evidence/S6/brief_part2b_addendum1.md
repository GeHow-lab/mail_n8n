# S6 第二段（下）补充 1：只有 `01` 被界面保存过

> 监工写，2026-12-14。回答执行者的提问（读回的结果和 `brief_part2b.md` 第 1 节、第 2 节第 5 点对不上）。这份补充和 `brief_part2b.md` 冲突的地方，以这份为准。

## 0. 哪里错了

执行者读回的事实：

- `01 Triage & Draft`：更新时间 2026-12-14T01:38:17Z（用户试表单之后、录屏镜头 8 之前），和仓库里的导出有 52 处差异，都在说明第 2 节的三类里（`binaryMode` 1 处、坐标 32 处、去掉的参数 19 处）。
- `02 Test Scorer`：更新时间还是 2026-12-12T11:07:11Z；`03 Draft Review`：还是 2026-12-12T01:46:20Z。两个都和仓库里的导出逐字节相同，`settings` 里没有 `binaryMode`。
- `99 Spike`：逐字节相同。
- 四个都未发布，`active` 是 `false`。2026-12-13T13:33Z 之后的执行：`03` 3 次，其余 0 次。

`brief_part2b.md` 第 1 节那张表是监工拿**用户从界面下载的文件**比出来的，这张表本身没错；错的是监工由它推断"n8n 里存的 `01`、`02`、`03` 都被保存过"。实际上界面下载的文件是编辑器载入以后的样子（省略默认参数、坐标对齐网格、带 `binaryMode`），`02`、`03` 这个样子没有存回 n8n。执行者停下来问是对的。

## 1. 三个问题的答复

**A. 只重新导出 `01`。**`02`、`03`、`99` 的导出不动。`reexport.md` 照实写：四个各读回一次的结果；`02`、`03`、`99` 和导出逐字节相同、更新时间是哪天；`01` 的 52 处差异。

**B. 两个检查脚本不改。**`brief_part2b.md` 第 3 节整节作废，那一节的自测不做。`scripts/` 下的文件这一次一个都不动。在 `reexport.md` 里留一段话交代这件事，照这个意思写：

> 用户从界面下载的 `02`、`03`（监工比的，`evidence/S6/supervisor_check.md` 第 24 节）省略了取默认值的参数，其中有数据表节点的 `operation: "insert"`。`scripts/check_scorer.py`、`scripts/check_review.py` 按字面读 `operation`，监工在临时副本里预跑过：在那样的文件上这两条检查退出 1。仓库里的 `02`、`03` 是连接器取回的样子，`operation` 写着，两条检查退出 0。脚本没有改。

**C. README (B) 换成下面这一段**（照抄，加在 "**The review form**" 那一条后面，单独一条；`brief_part2b.md` 5.2 的那一段和它的"最后一句二选一"作废）：

```
- **`workflows/01_triage_and_draft.json` is the version the n8n editor saved, not byte for byte the version that was tested.** The final full run ran on December 13, 2026. On December 14, 2026 `01 Triage & Draft` was opened in the n8n editor and the editor saved it again; the file in `workflows/` was exported after that. Compared with the tested version it differs in 3 ways only: parameters whose value is the node's default are left out, node positions are moved onto the canvas grid, and the workflow setting `binaryMode` is added. The nodes, the connections, the prompt, the code and every other parameter value are the same; `evidence/S6/reexport.md` lists every difference. At the time of the export, `01 Triage & Draft` had not been executed since the editor saved it. `02 Test Scorer` and `03 Draft Review` were not saved again: the n8n connector still returns them byte for byte as the files in `workflows/`, last changed on December 12, 2026, before the final full run.
```

每一句仍然要在你自己的证据里站得住，站不住不要照抄，停下来 ask：

- "differs in 3 ways only"、"every other parameter value are the same"：`reexport.md` 里 `01` 的 52 处都在那三类里。
- "whose value is the node's default"：下面第 2 节的默认值表里，`01` 被去掉的每一种参数都查到了出处。
- "was opened in the n8n editor and the editor saved it again"：`01` 读回的更新时间在 12 月 14 日；这期间你没有写过它（`n8n_writes.md`）；那段时间用户在界面里录屏（监工的记录，`supervisor_check.md` 第 24 节）。
- "had not been executed since"：`01` 在 2026-12-13T13:33Z 之后 0 次执行。
- "byte for byte"、"last changed on December 12, 2026"：`02`、`03` 读回脱敏后和导出 `cmp` 相同；两个的更新时间都在 12 月 12 日。

README (A)（"The review form" 那一条里加的一段）、分镜三处、表的读回（第 4 节）、`runs.md` 都照 `brief_part2b.md` 原样做，不变。

## 2. 默认值表的范围

`brief_part2b.md` 第 2 节第 3 点的默认值表，范围改成 `brief_part2b.md` 第 1 节列的**全部**种类（不只 `01` 的 19 处用到的那几种），因为监工判断 S6-5（下载的文件和导出比）要用它。每一种写：节点类型、`typeVersion`（从仓库里的导出看）、参数名、被省略的值、节点定义里的默认值、出处。表里标出哪几种出现在 `01` 的 52 处里。

- `01` 用到的种类查不到出处：停下来 ask（README 那句要靠它）。
- 只在用户下载的 `02`、`03` 里出现的种类（`matchType: "anyCondition"`、`Review Form` 的 `authentication: "none"`、字段的 `fieldType: "text"` 和 `requiredField: false`、`Show Result` 的 `respondWith: "text"`，以及 `Show Result` 多出来的空 `options`）：查得到就写出处，查不到照实写"没查到"，不用 ask，在报告里点出来。你不用读用户下载的文件，种类以 `brief_part2b.md` 第 1 节的列表为准。

## 3. 其余跟着变的地方

- `brief_part2b.md` 第 2 节第 5 点："`01`、`02` 的更新时间应当晚于 2026-12-13T13:33:00Z" 改成只对 `01`；`03` 的更新时间不再用来选句子。
- `acceptance.md`（`brief_part2b.md` 第 7 节）：S6-5 写"只有 `01` 被界面保存过，重新导出了 `01`；`02`、`03`、`99` 读回和导出逐字节相同，没有动"；最后一条改成"仓库里 `01` 的导出是界面保存之后的版本，最终复测跑在保存之前的版本上，差异只有 `reexport.md` 里那三类；保存之后 `01` 没有执行过"。检查脚本那张表不用注明"脚本改过"。
- `check_part2_sentences.py`：(B) 从这份补充第 1 节 C 的代码块里取，没有二选一。
- 自测（`brief_part2b.md` 第 8 节）：11 条命令照跑，都要退出 0。`git diff fc77acc -- workflows/` 里应当只有 `workflows/01_triage_and_draft.json` 变了，变的只有那三类；`git diff --stat fc77acc -- scripts/` 应当是空的。
- 护栏不变：n8n 只读，不执行，不读 `.local/ui_downloads/`。
