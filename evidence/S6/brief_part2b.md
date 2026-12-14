# S6 第二段（下）：重新导出、表里的现状、README 补两处、分镜补三处

> 监工写，2026-12-14。接 `evidence/S6/brief_part2.md`（第二段的上半，已审完）。护栏沿用 `evidence/S6/brief.md` 第 8 节，这一次另有收紧和放开的地方，见第 6 节。
> 这一次**不包括**导入演练的结果：用户要等这一次交付之后，拿新导出的文件去做演练，做完监工另发一份短的说明。

## 0. 结论先说

用户在界面里做完了三件事：2026-12-14 00:54 到 00:56 UTC 试了审批表单（2 次提交），之后照分镜录了屏（镜头 8 批准了 `E-001`，08:45 UTC），最后把四个工作流各下载了一次。界面打开工作流会自动保存，所以现在 n8n 里的 `01`、`02`、`03` 和仓库里的导出不一样了。

这一次你做五件事：

1. 四个工作流各只读取一次，重新导出 `01`、`02`、`03`，逐条列出和现在的导出的差异（第 2 节）。
2. 改 `scripts/check_scorer.py` 和 `scripts/check_review.py` 各一处，让它们认得"没写 `operation` 就是默认值"（第 3 节）。不改的话这两条检查在新导出上退出 1，监工预跑过。
3. 只读四张表的全部行和四个工作流的执行列表，存成现状，和最终复测的抄本比（第 4 节）。
4. README 补两处，句子监工定好了，照抄（第 5 节）。
5. 分镜补三处，照抄（第 5 节）。

**这一次不写 n8n，不执行任何工作流，不调模型，不花钱。**

## 1. 事实（监工核过的，写东西时只用这些；你自己读回的结果和这里不一样，停下来 ask）

监工没有连接器的写权限，下面都是只读核的，记录在 `evidence/S6/supervisor_check.md` 第 23、24 节。

**表**（2026-12-14 09:00 UTC 前后）：

- `demo_drafts` 20 行：`E-007` 和 `E-001` 是 `approved`，其余 18 行和 `evidence/S6/retest2/rows.json` 时一样（`pending_approval` 11 行、`escalated` 7 行）。
  - `E-007`：`reviewed_at` 是 `2026-12-14T00:56:18Z`，`review_note` 是 `UI trial`。
  - `E-001`：`reviewed_at` 是 `2026-12-14T08:45:43Z`，`review_note` 是 `Checked the tracking number`（结尾没有句号）。
  - 这两行和 `retest2/rows.json` 里的同一行比，11 列里只有 `status`、`reviewed_at`、`review_note` 3 列不同。
- `demo_run_log` 22 行：20 行 `triage` 没变，加 2 行 `review`（`E-007`，`logged_at` `2026-12-14T00:56:18Z`，`decision` `approved`，`note` `UI trial`；`E-001`，`logged_at` `2026-12-14T08:45:43Z`，`decision` `approved`，`note` `Checked the tracking number`）。
- `demo_inbox` 20 行、`demo_test_results` 40 行：最近一次改动分别是 2026-12-13 13:22:43 UTC 和 13:32:33 UTC，也就是最终复测和它的第 2 次评分，之后没人动过。

**执行**（2026-12-13 13:33 UTC 之后开始的）：

- `03 Draft Review` 3 次，都是在编辑器里点 Execute workflow 开始的（`mode` 是 `manual`），状态都是 `success`：2026-12-14 00:54:48（不存在的编号，结束页 "Draft not found"，没写任何表）、00:56:18（批准 `E-007`）、08:45:43（批准 `E-001`，录屏的镜头 8）。
- `01 Triage & Draft`、`02 Test Scorer`、`99 Spike`：0 次。

**浏览器里看到的**（用户发来截图，监工对过字；截图带实例地址，不进仓库）：

- 表单页：标题、说明、三栏（Draft ID、Decision、Note）和导出里 `Review Form` 的参数逐字相同；页面最上面有一条 n8n 自己加的提示 "This is a test version of your form"。
- "Draft not found" 结束页、"Draft approved" 结束页（`E-007` 那一次）：标题和正文与 `docs/contract.md` 第 10 节的路径表逐字相同。
- 录屏镜头 3 的执行页：页头日期下面一行写着 "Succeeded in 54.719s"；`lookup_order` 节点上有一个红色的出错标记。

**用户下载的四个文件和现在仓库里的导出比**（监工比的；下载的文件带实例信息，只在监工手里，你不读 `.local/ui_downloads/`）：

| 工作流 | 节点、连线 | 坐标 | 导出里有、下载里没有的参数 | 下载里多出来的 | settings |
|---|---|---|---|---|---|
| `01 Triage & Draft` | 26 个节点同名同类型，连线相同 | 25 个节点挪到了 16 的倍数上，最多挪 8 | 19 处 | 无 | 多 `binaryMode: "separate"` |
| `02 Test Scorer` | 17 个，连线相同 | 17 个节点挪了，最多 8 | 21 处 | 无 | 多 `binaryMode: "separate"` |
| `03 Draft Review` | 18 个，连线相同 | 17 个节点挪了，最多 8 | 29 处 | `Show Result` 多一个空的 `options: {}` | 多 `binaryMode: "separate"` |
| `99 Spike` | 5 个，连线相同 | 没变 | 0 | 无 | 没变 |

下载里没有的参数是这几种（三份合计 69 处）：数据表节点的 `resource: "row"`、`operation: "insert"`、筛选条件里的 `condition: "eq"`、`matchType: "anyCondition"`；`Next Email` 的 `batchSize: 1`；Set 节点的 `mode: "manual"`、`includeOtherFields: false`；Code 节点的 `mode: "runOnceForAllItems"`；`Review Form` 的 `authentication: "none"`、第 1 个字段的 `fieldType: "text"`、第 3 个字段的 `requiredField: false`；`Show Result` 的 `respondWith: "text"`。没有一处参数的值变了，便签的文字、Code 的代码、提示词都没变。

另外两处是两种取法本身的差别，不是工作流变了：界面下载的文件没有 `description`；界面下载的文件里 `Claude Model` 带凭证栏，连接器取回的没有（现在的导出也没有）。

## 2. 重新导出

1. 四个工作流各用 `get_workflow_details` 只读取一次（白名单里的 ID），原始内容存 `.local/raw/s6/`，用 `scripts/sanitize_export.py` 脱敏到临时目录，和 `workflows/` 里的四份用 `cmp` 比，再用 `evidence/S4/diff_exports.py` 逐条列差异。
2. 预计的结果就是第 1 节那张表。**差异只有下面这几类才接着做，出现任何别的差异（节点多了少了、连线变了、哪个参数的值变了、便签或代码或提示词的字变了、`active` 不是 `false`、`99 Spike` 有差异）停下来 ask**：
   - 节点坐标变成 16 的倍数；
   - 去掉了取默认值的参数；
   - `settings` 多了 `binaryMode`；
   - `03` 的 `Show Result` 多一个空的 `options`。
3. **"取默认值"要有出处，不能只凭"界面去掉了所以是默认值"**。对每一种被去掉的参数（节点类型、`typeVersion`、参数名、被去掉的值），查这个节点类型定义里的默认值，列成表。可以用连接器查节点类型和参数的只读工具，也可以查 n8n 的公开文档或公开源码；查不到出处的，在表里照实写"没查到"，并在报告里点出来。有哪一处被去掉的值不是默认值，停下来 ask。
4. 差异都在第 2 点的几类里：用脱敏后的内容覆盖 `workflows/01_triage_and_draft.json`、`workflows/02_test_scorer.json`、`workflows/03_draft_review.json`。`99 Spike` 相同就不动，记一句。
5. 记下每个工作流读回的更新时间（只写时间，不写 ID）和发布状态。**`01`、`02` 的更新时间应当晚于 2026-12-13T13:33:00Z**（最终复测和两次评分之后）；不是的话停下来 ask。`03` 的更新时间是不是不晚于 2026-12-14T00:54:48Z（第一次浏览器提交开始的时间），决定第 5 节 (B) 里用哪一种写法。
6. 写 `evidence/S6/reexport.md`：读回的表（脱敏退出码、`cmp`、`active`、发布状态、更新时间）、每个工作流的差异清单（可以按类归并，但每一处都要数得出来，合计数和 `diff_exports.py` 的输出对得上）、第 3 点的默认值表、`binaryMode` 是什么（查得到公开文档就写出处，查不到就写"没查到，只知道是界面保存时加上的设置项"）。

## 3. 两个检查脚本各改一处

监工在临时副本里用"下载的文件脱敏后补上 `description`、去掉凭证栏"当作预计的新导出，预跑了六条检查：`check_segments.py`、`check_prompt.py`、`check_data.py`、`check_readme.py` 退出 0；**`check_scorer.py`、`check_review.py` 退出 1**：

```
FAIL Write Results: the scoring side does 
FAIL Write Log: demo_run_log  is not allowed
```

原因：两个脚本都用 `op = p.get("operation", "")` 读数据表节点的操作，界面保存以后 `operation: "insert"` 因为是默认值被去掉了，读出来是空的。

放开的改动，只有这一处：

- `scripts/check_scorer.py` 和 `scripts/check_review.py` 里，数据表节点没有 `operation` 参数时，按这个节点类型的默认操作算。默认操作是什么，用第 2 节第 3 点查到的出处（预计是 `insert`）；查到的不是 `insert`，停下来 ask。
- 脚本的输出里要看得出哪几个节点是按默认值算的（比如在表格那一格写 `insert (default)`，判断时仍按 `insert`）。
- 脚本开头的说明里加一句交代这件事。别的规则、别的检查一个字不动。`check_review.py` 里读筛选条件的地方已经是 `c.get("condition", "eq")`，不用改。

自测（写进 `evidence/S6/part2b.md`，每条给命令和退出码）：

1. 新导出上：`check_scorer.py`、`check_review.py` 退出 0。
2. 旧导出上（从 `git show fc77acc:workflows/...` 取到临时目录，在临时副本里跑）：改过的两个脚本仍然退出 0，输出里没有 `(default)`。
3. 坏样本一：临时副本里把 `02` 的 `Write Results` 的 `operation` 明写成 `deleteRows`，`check_scorer.py` 退出 1。
4. 坏样本二：临时副本里把 `03` 的 `Write Log` 的 `operation` 明写成 `deleteRows`，`check_review.py` 退出 1。
5. 坏样本三：临时副本里把一个读表节点（`02` 的 `Read Expected`，现在是 `get`）的 `operation` 删掉，`check_scorer.py` 退出 1（按默认值算成了往 `demo_expected` 里插行，不在允许的范围里；如果脚本的规则本来就不拦这种情况，照实写结果，不要为了让它退出 1 去加规则）。
6. 坏样本都在临时目录里做，不动仓库里的文件。

## 4. 表里的现状和执行列表

1. 只读四张表的全部行：`demo_drafts`、`demo_run_log`、`demo_inbox`、`demo_test_results`（各读到 `count` 等于返回的行数为止），原始内容存 `.local/raw/s6/`。
2. 写一个脚本（仿 `evidence/S6/make_rows_start.py`），去掉系统列 `id`、`createdAt`、`updatedAt`，存成 `evidence/S6/rows_end.json`，并和最终复测的抄本逐格比：草稿、分诊日志、收件表对 `evidence/S6/retest2/rows.json`；评分结果对 `evidence/S6/retest2/` 里存着的两次评分的行（哪一份文件里有就对哪一份，对不了的部分照实写）。
3. 预计的差异正好是第 1 节写的：草稿 2 行各 3 列，日志多 2 行 `review`，别的 0 处。脚本要自己判断"差异是不是正好这些"，不是就退出 1。输出原文写进 `evidence/S6/rows_end.md`。结果和预计不一样，停下来 ask。
4. 四个工作流各查一次 2026-12-13T13:33:00Z 之后开始的执行（带 `workflowId`，白名单里的 ID）。预计：`03` 3 次，其余 0 次。写进 `runs.md`，用户做的这 3 次用 U1、U2、U3 指代，写开始时间、`mode`、状态，不写执行编号。
5. **一个要知道的坑**：`get_data_table_rows` 按系统列 `updatedAt` 用 `gt` 筛选时，只按日期比，不看时分秒（监工试出来的：同一天里更晚的行筛不出来）。所以不要靠这种筛选来证明"某个时间之后没有改动"，要么读全部行逐格比，要么按 `updatedAt` 排序看最新的一行。

## 5. README 和分镜

### 5.1 README (A)：Known limitations 里 "The review form" 那一条

找到这一句（现在只出现一次）：

```
A submission sent through the n8n connector during the build never ended in success: it stayed on the ending page with status waiting.
```

在它后面、同一段里，紧接着加上下面这一段（前面留一个空格；照抄）：

```
Submitted in a browser, the form did end. On December 14, 2026 the author ran `03 Draft Review` 3 times from the editor (Execute workflow), with the workflow not published, and submitted the form in a browser each time; all 3 executions ended with status success. An id that does not exist ended on "Draft not found" and changed no table. 2 approvals (the drafts for `E-007` and `E-001`) each changed only `status`, `reviewed_at` and `review_note` of that draft and added 1 `review` row to `demo_run_log`. The form page, the "Draft not found" page and the "Draft approved" page showed the text that the export and `docs/contract.md` section 10 give, and the form page also carried n8n's own notice "This is a test version of your form". Rejecting a draft, the other refusal messages and the checks the browser form makes by itself are not covered by these 3 submissions.
```

这一条前半句的 "Not guaranteed: how the form and its ending page look in a browser, ..." **不改**：它说的是不保证什么，和合同第 10 节一致；新加的是看到了什么。

出处：表和执行是你第 4 节自己读回的（`rows_end.md`、`runs.md`）；页面上的字是用户的截图，监工对的，出处写 `evidence/S6/supervisor_check.md` 第 23 节。

### 5.2 README (B)：Known limitations 的 "More limits" 里加一条

加在 "**The review form**" 那一条的后面，单独一条（照抄；最后一句按第 2 节第 5 点选一种）：

```
- **The exported workflows are the version the n8n editor saved, not byte for byte the version that was tested.** The final full run and both of its scorings ran before `01 Triage & Draft` and `02 Test Scorer` were opened in the n8n editor on December 14, 2026 (for the screen recording and for downloading them). The editor saved them again, and the files in `workflows/` were exported after that. Compared with the tested version, these 2 workflows differ in 3 ways only: parameters whose value is the node's default are left out, node positions are moved onto the canvas grid, and the workflow setting `binaryMode` is added. The nodes, the connections, the prompt, the code and every other parameter value are the same; `evidence/S6/reexport.md` lists every difference. At the time of the export, `01 Triage & Draft` and `02 Test Scorer` had not been executed since the editor saved them. `03 Draft Review` was saved in the same way; besides the same 3 kinds of change, its ending node `Show Result` got an empty `options` parameter. [最后一句]
```

`[最后一句]` 两种写法选一种，方括号本身不留：

- `03` 读回的更新时间不晚于 2026-12-14T00:54:48Z：`The 3 browser submissions described under "The review form" were made after the editor had saved it.`
- 否则：`Whether each of the 3 browser submissions described under "The review form" ran before or after the editor saved it is not recorded.`

这一段里每一句都要在你自己的证据里站得住，站不住就不要照抄，停下来 ask：

- "differ in 3 ways only"、"every other parameter value are the same"：`reexport.md` 的差异清单里 `01`、`02` 只有那三类。
- "whose value is the node's default"：第 2 节第 3 点的默认值表里 `01`、`02` 被去掉的每一种参数都查到了出处。有"没查到"的，ask。
- "ran before ... were opened in the n8n editor on December 14, 2026"、"The editor saved them again"：`01`、`02` 读回的更新时间在 12 月 14 日；最终复测开始前读回的内容和导出逐字节相同（`evidence/S6/retest2/` 里开工前的记录）；这期间你没有写过这两个工作流（`n8n_writes.md`）。更新时间不在 12 月 14 日，ask。
- "had not been executed since"：第 4 节第 4 点的执行列表里 `01`、`02` 是 0 次。

### 5.3 README 别的地方

- `## Import` 开头那句 "They have not yet been walked through on a fresh n8n instance." 这一次**不动**，等导入演练。
- 别的小节不动。新加的句子里的数字（December 14, 2026、3 times、2 approvals、1 `review` row、3 ways、2 workflows 等）照老规矩进 `readme_numbers.md`；带 only、every、all、not、never 的句子进 `readme_claims.md`。
- `evidence/S6/check_part2_sentences.py` 加上对 (A)、(B) 两段的逐字检查（从这份说明的代码块里取；(B) 的最后一句按你选的那一种）。

### 5.4 分镜 `docs/demo_script.md` 改三处（照抄）

1. 镜头 3 "应当看到"那一行末尾的 `（没在界面里核实：执行页面的样子和字样。）` 换成：

   ```
   （用户 2026-12-14 录屏时在界面里看到的：页头日期下面一行写着 "Succeeded in 54.719s"；`lookup_order` 节点上有一个红色的出错标记。这次执行里 `E-020` 的那次查单是故意注入的失败（镜头 6），监工推断红色标记是它留下的，是预期的，不用躲开。）
   ```

2. 镜头 8 "应当看到"那一行末尾的 `（没在界面里核实：结束页在浏览器里的样子，这是合同第 10 节写的标题和正文。）` 换成：

   ```
   （用户 2026-12-14 试表单时在浏览器里看到的结束页，标题和正文与合同第 10 节写的相同。）
   ```

3. 文件最后加一节：

   ```
   ## 实际录制（2026-12-14）

   - 用户照这份分镜录了一遍。录屏文件不放进仓库，监工和执行者都没有看过，下面只写从 n8n 读回来对得上的事。
   - 镜头 8 用的是 `E-001` 的草稿，提交在 2026-12-14 08:45 UTC：`E-001` 那一行变成 `approved`，`demo_run_log` 多了 1 行 `review`，这一次执行以 `success` 结束。备注写的是 `Checked the tracking number`，结尾没有句号，和镜头 8 里写的差一个句号。
   - 录屏之前用户单独试过表单（`E-007`，备注 `UI trial`），所以表里 `approved` 的草稿有 2 条，`review` 日志有 2 行。
   - 录屏期间没有执行过 `01 Triage & Draft` 和 `02 Test Scorer`。
   ```

   镜头 8 操作第 2 步里那句"没在界面里核实：点了以后表单是自动在新标签页打开，还是要点表单触发节点里的测试链接"**不动**：用户还没说是哪一种。别的镜头里标着"没在界面里核实"的也不动。

## 6. 护栏（在 `brief.md` 第 8 节的基础上）

收紧：

- **n8n 只读。**不调 `update_workflow`，不执行、不测试任何工作流（`execute_workflow`、`test_workflow` 都不用），不写表。`n8n_writes.md` 这一次只记读操作。
- 不读 `.local/ui_downloads/`（用户下载的文件，监工对账用，要和你的导出互相独立）。
- 版本历史那一组工具（`get_workflow_history` 之类）不用：返回里可能带账号信息。

放开（只有这些）：

- `workflows/01_triage_and_draft.json`、`workflows/02_test_scorer.json`、`workflows/03_draft_review.json`：照第 2 节覆盖。
- `scripts/check_scorer.py`、`scripts/check_review.py`：只做第 3 节那一处。
- `README.md`、`docs/demo_script.md`：只做第 5 节写的。
- `evidence/S6/` 下你自己的文件：新增 `reexport.md`、`rows_end.json`、`rows_end.md`、生成它的脚本、`part2b.md`；更新 `n8n_writes.md`、`runs.md`、`acceptance.md`、`readme_claims.md`、`readme_numbers.md`、`readme_check.md`、`redlines.md`、`check_part2_sentences.py`、`export.md`（如果它描述的是导出的现状）。

不动：`brief.md` 第 8 节第 14 条列的其余文件（`docs/contract.md`、`prompts/`、`data/`、`scripts/` 下别的脚本、`evidence/S6/retest/`、`retest2/`、`rescore/`、两份判读、用户的底稿和裁定、监工的文件）。`scripts/check_readme.py` 原则上不动；新句子让它过不去，先 ask。

仓库里不写实例地址、任何 n8n ID、执行编号、凭证的编号。凭证的名字不进 README 和证据（导出里本来就没有凭证栏；万一取回的内容带了凭证栏，照脱敏脚本的结果处理，并在报告里说一句）。

## 7. `acceptance.md` 要更新的

- **S6-5**：写你做到的那一半（重新导出、差异清单在 `reexport.md`）；和用户下载的文件比对是监工做，结果在 `supervisor_check.md`，你不写结论。
- **S6-6**：加一句用户 2026-12-14 录了屏、镜头 8 实际用的是哪一条（同分镜的"实际录制"一节）；"画面里只出现作品文件夹的东西"你核不了，照实写"录屏执行者没看过，由用户和监工确认"。
- **S6-4**：不动（等演练）。
- 检查脚本那张表：按这一次的结果更新，注明两个脚本改过。
- 新加一小节或在"不保证"里写明：仓库里的导出是界面保存之后的版本，最终复测跑在保存之前的版本上，差异只有 `reexport.md` 里那几类；保存之后 `01`、`02` 没有执行过。

## 8. 自测和交付

提交之前一条一条跑，看退出码（不要接管道）：

```
python3 scripts/check_readme.py ; echo "exit=$?"
python3 scripts/check_scorer.py ; echo "exit=$?"
python3 scripts/check_prompt.py ; echo "exit=$?"
python3 scripts/check_segments.py ; echo "exit=$?"
python3 scripts/check_review.py ; echo "exit=$?"
python3 scripts/check_data.py ; echo "exit=$?"
python3 scripts/check_judging.py evidence/S6/checklist_retest2_executor.md evidence/S6/retest2/rows.json ; echo "exit=$?"
python3 scripts/check_judging.py evidence/S6/checklist_retest2_reviewer.md evidence/S6/retest2/rows.json ; echo "exit=$?"
python3 evidence/S6/check_part2_sentences.py ; echo "exit=$?"
python3 scripts/check_redlines.py . ; echo "exit=$?"
python3 scripts/check_redlines.py . --range main..HEAD ; echo "exit=$?"
```

都要退出 0。`evidence/S6/retest2/make_round_summary.py` 这一次不用跑（它会重写小结；小结和它读的文件这一次都不动）。`check_readme.py` 的 9 个坏样本这一次不用重跑，除非你动了它。

还要自己核一遍：

- 新导出再脱敏一次，和自己逐字节相同（脱敏是稳定的）。
- `git diff fc77acc -- workflows/` 里除了第 2 节那几类差异没有别的；`workflows/99_spike.json` 没动。
- `git diff --stat` 里没有第 6 节"不动"的文件。

交付：提交到 `s6`（可以分几次提交），`evidence/S6/part2b.md` 写做了什么、每条自测的命令和退出码、第 2 节第 5 点读回的更新时间、(B) 最后一句选了哪一种和为什么、有没有和第 1 节对不上的地方。然后 `worker_done`，报告里给提交号。

遇到第 2、3、4、5 节写了要 ask 的情况，或者同一个问题试了三种办法还不通，停下来 ask。
