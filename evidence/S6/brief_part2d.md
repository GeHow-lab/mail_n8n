# S6 第二段（再补一份）：挪便签和节点的位置，重新导出 `01`、`02`

> 监工写，2026-12-14。接 `evidence/S6/brief_part2c.md` 和它的补充 1（都交付了，抽查过）。护栏沿用 `evidence/S6/brief.md` 第 8 节，这一次收紧和放开的地方见第 6 节。
> 起因是 HANDOFF 的 Q36：用户 2026-12-14 回了"改"（记成 D-028）。

## 0. 结论先说

导入演练的截图里看到 4 张便签的字被同一张便签里的节点挡住一部分（`01 Triage & Draft` 的 `Note Output`、`Note Log`；`02 Test Scorer` 的 `Note Entries`、`Note Scoring`）。原件的坐标和副本一样，录屏里 `02` 也是这样。用户定了改。

这一次你做四件事：

1. 经连接器改 `01`、`02` 的布局：**只动位置和便签的高度**，每个工作流一次 `update_workflow`，操作监工定好了（第 2 节）。
2. 读回、逐条列差异、重新导出 `workflows/01_triage_and_draft.json` 和 `workflows/02_test_scorer.json`（第 3 节）。
3. README 换 1 条、分镜加 1 条，句子监工定好了，照抄（第 4 节）。
4. 你自己的证据跟着改（第 5 节）。

**不执行任何工作流，不调模型，不写表，不花钱。**对 n8n 的写操作只有这 2 次 `update_workflow`。

README 的 `## Import` 这一次不动：改完以后用户还要把这两个文件再导入一次，之后监工另发一份短的说明。

## 1. 事实（监工核过的；你读回的和这里不一样，停下来 ask）

记录在 `evidence/S6/supervisor_check.md` 第 28.3、28.4 节和第 31 节。

**现在的坐标**（仓库里的导出；监工 2026-12-14 15:45 UTC 前后只读核过，`01` 的更新时间是 `2026-12-14T01:38:17Z`，`02` 的是 `2026-12-12T11:07:11Z`，都没有发布；2026-12-14T08:46:00Z 之后 `01`、`02` 都没有被执行过）：

`01 Triage & Draft`：5 张便签的顶边都在 y=80。功能节点最上面的一个是 `Agent Result`（y=208），主线在 y=320。

| 便签 | 位置 | 宽 | 高 |
|---|---|---|---|
| `Note Input 1` | [0, 80] | 1260 | 600 |
| `Note Core` | [1296, 80] | 1360 | 900 |
| `Note Output` | [2704, 80] | 360 | 600 |
| `Note Log` | [3104, 80] | 360 | 600 |
| `Note Input 2` | [3504, 80] | 360 | 600 |

`02 Test Scorer`：最下面一排 10 个节点都在 y=300；`Note Entries` 在 [-60, 120]，宽 660、高 440；`Note Scoring` 在 [620, 220]，宽 1760、高 360；`Note Reset` 在 [620, -760]，高 960，里面 4 个重置节点在 y=-400 到 80。

**挡住了什么**（监工从截图量的，按画布坐标折算，误差约 10）：

- `01` 的 `Note Output`、`Note Log`：字要占到顶边下面约 270，节点 `Write Draft`、`Write Log` 的上沿在顶边下面 240，最后一两行被挡住几个词。`Note Input 1`、`Note Input 2`（字到约 170）、`Note Core`（字到约 130，`Agent Result` 在它右边、顶边下面 128，没挡住）没有被挡。
- `02` 的 `Note Scoring`：字要占到顶边下面约 200，7 个节点的上沿在顶边下面 80，五条说明几乎读不出来。`Note Entries`：字到约 206，3 个节点的上沿在顶边下面 180，最后两行被挡。`Note Reset` 没有被挡。

**连线**（和怎么挪有关）：`02` 里要挪的 10 个节点是一条直线（`Run Scorer` → `Scorer Settings` → `Reset Demo Data?` → `Check Run Id` → `Read Expected` → `Read Drafts` → `Read Run Log` → `Score Batch` → `Write Results` → `Summary`）；唯一一处一个输出连多个节点的，是 `Reset Demo Data?` 的 true 输出连 4 个重置节点，这 4 个不挪。`01` 只挪便签，功能节点一个不动。

**监工预跑过**：在临时副本里把第 2 节的改动直接套到现在的两份导出上，`check_readme.py`、`check_scorer.py`、`check_prompt.py`、`check_segments.py`、`check_review.py`、`check_data.py` 都退出 0；`evidence/S4/diff_exports.py` 比出来 `01` 差 10 处、`02` 差 12 处，就是第 2 节那两张表。

## 2. 改什么（一个字不多、一个字不少）

### 2.1 `01 Triage & Draft`：5 张便签顶边上移 96、高度加 96（底边不变），功能节点不动

| 便签 | 位置改成 | `height` 改成 |
|---|---|---|
| `Note Input 1` | [0, -16] | 696 |
| `Note Core` | [1296, -16] | 996 |
| `Note Output` | [2704, -16] | 696 |
| `Note Log` | [3104, -16] | 696 |
| `Note Input 2` | [3504, -16] | 696 |

一次 `update_workflow`，10 个操作：每张便签 1 个 `setNodePosition`（`nodeName`、`position`）和 1 个 `setNodeParameter`（`nodeName`、`path` 是 `/height`、`value` 是上表的数，数字类型）。

### 2.2 `02 Test Scorer`：最下面一排 10 个节点下移 180，2 张便签高度加 180（便签的位置不变）

| 节点 | 位置改成 |
|---|---|
| `Run Scorer` | [0, 480] |
| `Scorer Settings` | [220, 480] |
| `Reset Demo Data?` | [440, 480] |
| `Check Run Id` | [660, 480] |
| `Read Expected` | [880, 480] |
| `Read Drafts` | [1100, 480] |
| `Read Run Log` | [1320, 480] |
| `Score Batch` | [1540, 480] |
| `Write Results` | [1980, 480] |
| `Summary` | [2200, 480] |

| 便签 | `height` 改成 |
|---|---|
| `Note Entries` | 620 |
| `Note Scoring` | 540 |

一次 `update_workflow`，12 个操作：10 个 `setNodePosition`、2 个 `setNodeParameter`（`/height`）。`Note Reset`、4 个重置节点、3 张便签的位置和宽度都不动。

### 2.3 怎么做

1. 动手之前：`01`、`02`、`03` 各用 `get_workflow_details` 只读取一次（白名单里的 ID），原始内容存 `.local/raw/s6/`，脱敏到临时目录，和 `workflows/` 里的三份用 `cmp` 比。**三份都要逐字节相同**，`active` 都是 `false`，都没有发布；记下更新时间（预计就是第 1 节的两个，`03` 是 `2026-12-12T01:46:20Z`）。有一份不同，停下来 ask（界面可能又保存过）。
2. 查 `01`、`02` 在 2026-12-13T13:33:00Z 之后开始的执行（带 `workflowId`）：预计各 0 次。不是 0，停下来 ask。
3. 先改 `01`，读回核对无误再改 `02`。`versionName`、`versionDescription` 不填（和第 0 步的 W1 一样，HANDOFF 的 Q4 还在等用户定）。连接器自带的说明要求改东西之前先调 `get_user_preferences`，可以调；它返回的偏好和这份说明冲突时按这份说明，并在报告里写一句。
4. `setNodeParameter` 写 `/height` 报错的话，可以改用 `updateNodeParameters`（`parameters` 只带 `height`，`replace` 是 `false`）。除了这两种和 `setNodePosition`，别的操作类型一个都不用。两种都不行，停下来 ask。`update_workflow` 是整批生效或整批不生效的：报错以后先读回确认没有存进去，再决定下一步。
5. 不许做的：加节点、删节点、改名、改连线、改任何别的参数（包括便签的 `content`、`width`、`color`）、改工作流的设置、名字、描述、标签、分组；发布、归档；执行、测试。

## 3. 读回和重新导出

1. 每次 `update_workflow` 之后读回 1 次（`get_workflow_details`），脱敏到临时目录，用 `evidence/S4/diff_exports.py` 和改之前的导出比。**差异必须正好是下面这些，多一处少一处都停下来 ask，不要自己再写一次去"修"**：
   - `01`：10 处。5 张便签各 1 处 `/position/1`（80 → -16）和 1 处 `/parameters/height`（600 → 696；`Note Core` 是 900 → 996）。
   - `02`：12 处。10 个节点各 1 处 `/position/1`（300 → 480）；`Note Entries` 的 `/parameters/height`（440 → 620）、`Note Scoring` 的 `/parameters/height`（360 → 540）。
   - 特别留意这几样有没有被连带改掉：被省略的默认参数有没有被补回来或者别的参数有没有被去掉；`settings`（`02` 现在没有 `binaryMode`）；节点的 `id`、`typeVersion`；便签的文字；`active`。
2. 差异对得上：用脱敏后的内容覆盖 `workflows/01_triage_and_draft.json`、`workflows/02_test_scorer.json`。`workflows/03_draft_review.json`、`workflows/99_spike.json` 不动。
3. 新导出再脱敏一次，和自己逐字节相同。
4. 记下读回的更新时间（只写时间，不写 ID）、`active`、发布状态。**两次 `update_workflow` 的 UTC 日期就是第 4 节 README 里 `[DATE]` 要填的日期**；两次不在同一个 UTC 日期，停下来 ask。
5. 导出之后再查一次 `01`、`02` 在 2026-12-13T13:33:00Z 之后开始的执行：预计仍是各 0 次（README 的一句话靠它）。
6. 写 `evidence/S6/layout.md`：为什么改（引第 1 节）；2 次 `update_workflow` 各带了哪些操作（照抄操作的类型、节点名、数值，不写 ID）；改之前和改之后读回的表（`cmp`、`active`、发布状态、更新时间）；`diff_exports.py` 的输出原文（`01` 10 处、`02` 12 处）；第 5 点的执行查询结果；`03` 读回和导出逐字节相同。**不要写"便签的字不再被挡"之类的话**：改完以后的样子要等用户在界面里看，你和监工都还没看到。

## 4. README 和分镜（照抄）

### 4.1 README：Known limitations 的 "More limits" 最后一条，整条换掉

现在这一条以 `` - **`workflows/01_triage_and_draft.json` is the version the n8n editor saved, not byte for byte the version that was tested.** `` 开头，以 `before the final full run.` 结尾（`brief_part2b_addendum1.md` 第 1 节 C 定的那一段）。整条换成下面这一条（一行；`[DATE]` 按第 3 节第 4 点填，写法同 `December 14, 2026`，方括号不留）：

```
- **The files of `01 Triage & Draft` and `02 Test Scorer` in `workflows/` are not byte for byte the versions that were tested.** The final full run ran on December 13, 2026. 2 kinds of change came after it. First, on December 14, 2026 `01 Triage & Draft` was opened in the n8n editor and the editor saved it again. After that save it differed from the tested version in 3 ways only: parameters whose value is the node's default are left out, node positions are moved onto the canvas grid, and the workflow setting `binaryMode` is added; `evidence/S6/reexport.md` lists every difference. Second, on [DATE] the layout of `01 Triage & Draft` and `02 Test Scorer` was changed through the n8n connector, because nodes covered part of the text of 4 sticky notes. In `01 Triage & Draft` the 5 sticky notes were moved up by 96 and made 96 taller (in canvas coordinates); no other node was moved. In `02 Test Scorer` the 10 nodes of the bottom row were moved down by 180 and the 2 sticky notes around them were made 180 taller; the 4 reset nodes and their note were not moved. This change touched node positions and the height of sticky notes only; `evidence/S6/layout.md` lists every difference. Apart from the changes named in this item, the nodes, the connections, the prompt, the code, the text of the notes and every parameter value are the same as in the tested versions. The files of these 2 workflows in `workflows/` were exported after the layout change. At the time of that export, neither workflow had been executed since the final full run and its scorings, so neither the editor's save nor the layout change has been tested by a run. `03 Draft Review` was not saved again: the n8n connector still returns it byte for byte as the file in `workflows/`, last changed on December 12, 2026, before the final full run.
```

这一条里每一句都要在你自己的证据里站得住，站不住就不要照抄，停下来 ask：

- "differed from the tested version in 3 ways only"：`reexport.md`（没变）。
- "moved up by 96 and made 96 taller"、"no other node was moved"、"moved down by 180"、"made 180 taller"、"the 4 reset nodes and their note were not moved"、"touched node positions and the height of sticky notes only"：`layout.md` 的差异清单正好是第 3 节第 1 点的 22 处。
- "Apart from the changes named in this item ... are the same as in the tested versions"：`01` 靠 `reexport.md` 加 `layout.md`；`02` 靠"改之前读回和导出逐字节相同"（第 2.3 节第 1 点）、"那份导出从最终复测之前起没变过"（`reexport.md` 第 1 节、`retest2/` 里开工前的记录）加 `layout.md`。
- "neither workflow had been executed since the final full run and its scorings"：第 3 节第 5 点。
- "`03 Draft Review` was not saved again ... byte for byte"：第 2.3 节第 1 点这一次的读回。

### 4.2 README 别的地方

不动。`## Import` 开头说的导入演练用的是改布局之前的文件，这句话等用户再导入一次以后由监工另定，这一次不要加。README 别处如果还有和新的这一条矛盾的话（比如说 `02` 的导出和测试的版本逐字节相同），不要自己改，ask。

### 4.3 分镜 `docs/demo_script.md`："实际录制（2026-12-14）"一节加 1 条

加在以 `- 留在成片里没有剪的` 开头的那一条后面、最后一条（`- 写这一节的时候`）前面：

```
- 录屏是在调整画布布局之前录的。录屏之后，`01 Triage & Draft` 的 5 张便签上移并加高，`02 Test Scorer` 最下面一排 10 个节点下移、2 张便签加高（只动位置和便签的高度，见 README 的 Known limitations 最后一条）。成片里这两个工作流的画布是调整之前的样子：约第 113 秒 `02 Test Scorer` 的画布上，蓝色便签的说明被节点挡住一部分。
```

分镜别的地方不动。

## 5. 你自己的证据要跟着改的

- 新增 `evidence/S6/layout.md`（第 3 节第 6 点）、`evidence/S6/part2d.md`（交付说明）。
- `n8n_writes.md`：加一节，2 次写操作接着编号（W10、W11），每一次连接器调用都列出来（读、查执行、`get_user_preferences`）；全阶段的写操作总数跟着改。
- `reexport.md`、`export.md`：正文不改，各在开头加一句带日期的话，说明之后又改过一次布局、`01` 和 `02` 现在的导出见 `layout.md`。
- `runs.md`：加上这一次查到的执行次数（预计 `01`、`02` 仍是 0 次）。
- `acceptance.md`：
  - **S6-5**：写 `01`、`02` 改了布局、重新导出了；用户下载的那两份是改之前的，要重新下载，对账由监工重做，你不写结论。
  - "仓库里的导出是哪个版本"那一处：照 README 新的这一条改。
  - **S6-4**：加一句"导入演练用的是改布局之前的文件；改过的两个文件等用户再导入一次"，结论不由你下。
  - 检查脚本那张表：按这一次的结果更新。
- `readme_numbers.md`：新的这一条里的数（December 13、14、12，2 kinds，3 ways，4、5、96、10、180、2 sticky notes，4 reset nodes，`[DATE]` 填的日期）。`readme_claims.md`：带 only、no、not、every、neither 的句子，出处写到文件和节号。`readme_check.md`、`redlines.md` 照老规矩。
- `check_part2_sentences.py`：原来对 `brief_part2b_addendum1.md` 那一段（"More limits" 最后一条）的逐字检查，改成对第 4.1 节代码块的检查（`[DATE]` 换成你填的日期以后整行相等），并检查旧的那一条的开头 `` **`workflows/01_triage_and_draft.json` is the version the n8n editor saved `` 已经不在 README 里。别的检查不动。分镜的 1 条要不要加进去由你定。

## 6. 护栏（在 `brief.md` 第 8 节的基础上）

放开（只有这些）：

- 对 n8n 的写操作：第 2 节的 2 次 `update_workflow`，对象只有 `01 Triage & Draft` 和 `02 Test Scorer`（动手前确认 ID 在白名单里）。因为报错重试的，每一次都记进 `n8n_writes.md`。
- 只读：`get_workflow_details`（`01`、`02`、`03`）、`search_workflow_executions`（带 `workflowId`，`01`、`02`）、`get_user_preferences`。
- 文件：`workflows/01_triage_and_draft.json`、`workflows/02_test_scorer.json`（照第 3 节覆盖）；`README.md`（只做第 4.1 节）；`docs/demo_script.md`（只做第 4.3 节）；`evidence/S6/` 下第 5 节列的你自己的文件。

收紧：

- 不执行、不测试任何工作流（`execute_workflow`、`test_workflow` 都不用），不调模型。不读表、不写表。`03 Draft Review`、`99 Spike` 不改。演练留下的副本（`DRILL` 开头的工作流、`demo_drill_faq` 表、`S6 import drill` 文件夹）不在白名单里，不读、不改、不删。
- 版本历史那一组工具不用。不开浏览器，不用 `curl` 之类的办法访问实例。
- 不读 `.local/ui_downloads/`、`.local/recording_cut/`、`.local/tmp_drill/`，不读用户桌面上的录屏。
- 不动 `scripts/`、`data/`、`prompts/`、`docs/contract.md`、`docs/review_checklist.md`、`workflows/03_draft_review.json`、`workflows/99_spike.json`、`evidence/S6/retest/`、`retest2/`、`rescore/`、两份判读、用户的底稿和裁定、监工的文件。检查脚本过不去，不要改脚本，ask。

仓库里不写实例地址、任何 n8n ID、执行编号、凭证的名字和编号、时区的偏移值、本机路径。

## 7. 自测和交付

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

都要退出 0。`evidence/S6/retest2/make_round_summary.py` 这一次不用跑。

还要自己核一遍：

- `git diff HEAD -- workflows/`（提交之前）里只有第 3 节第 1 点的 22 处：`01` 的 5 个 `position` 的第 2 个数和 5 个 `height`，`02` 的 10 个 `position` 的第 2 个数和 2 个 `height`。
- `git diff --stat` 里只有第 6 节放开的文件。
- `git diff -- README.md` 只有第 4.1 节那一条；`git diff -- docs/demo_script.md` 只多第 4.3 节那一条。

交付：提交到 `s6`，`evidence/S6/part2d.md` 写做了什么、2 次 `update_workflow` 的时间（UTC）、读回的更新时间、每条自测的命令和退出码、`[DATE]` 填的是哪一天、有没有和第 1 节对不上的地方。然后 `worker_done`，报告里给提交号。

遇到第 2、3、4 节写了要 ask 的情况，或者同一个问题试了三种办法还不通，停下来 ask。
