# S6 第二段（再补一份）：改 `01`、`02` 的画布布局，重新导出

> 执行者写，2026-12-14。按 `brief_part2d.md`（D-028）。对 n8n 写了 2 次（`update_workflow`，`01`、`02` 各 1 次），只动节点位置和便签的高度；没有执行、没有测试、没有读表写表、没有调模型。每一次连接器调用在 `n8n_writes.md` 第 9 节。

## 结论

- `01 Triage & Draft`：5 张便签上移 96、加高 96（底边不变），功能节点没动。读回和改之前的导出比，差 10 处，就是这 10 个值。
- `02 Test Scorer`：最下面一排 10 个节点下移 180，`Note Entries`、`Note Scoring` 加高 180（位置不变）；`Note Reset` 和 4 个重置节点没动。读回和改之前的导出比，差 12 处，就是这 12 个值。
- 两份导出已经用读回的内容覆盖（`workflows/01_triage_and_draft.json`、`workflows/02_test_scorer.json`），再脱敏一次和自己逐字节相同。
- `03 Draft Review` 改之前读回，脱敏后和 `workflows/03_draft_review.json` 逐字节相同，没有动。`99 Spike` 没读、没动。
- 改完以后 `01`、`02` 都没有被执行过（2026-12-13T13:33:00Z 之后开始的执行，改之前、导出之后各查一次，都是 0 次）。
- **改完以后画布上便签的字还挡不挡，执行者没看过**：执行者不开浏览器，只核了数。要等用户在界面里看。

## 1. 为什么改

`brief_part2d.md` 第 0、1 节（监工从导入演练的截图量的，记录在 `supervisor_check.md` 第 28.3、28.4 节和第 31 节）：4 张便签的字被同一张便签里的节点挡住一部分，`01` 的 `Note Output`、`Note Log`，`02` 的 `Note Entries`、`Note Scoring`。用户 2026-12-14 定了改（D-028）。执行者没看过截图，量的数照说明第 1 节，没有自己再量。

## 2. 改之前读回（2026-12-14 22:20:17 到 22:20:19 UTC）

`01`、`02`、`03` 各用 `get_workflow_details` 读一次，原始内容存在本机 `.local/raw/s6/`（`*.part2d_before.get_workflow_details.json`，不进 git），用 `scripts/sanitize_export.py` 脱敏到本机的临时目录，和仓库里的导出（当时的 `HEAD`，提交 `c36926a`）用 `cmp` 比：

| 工作流 | `cmp` 和导出 | `active` | 发布状态 | 更新时间（UTC） | 节点数 |
|---|---|---|---|---|---|
| `01 Triage & Draft` | 逐字节相同 | `false` | `not_published` | 2026-12-14T01:38:17.293Z | 26 |
| `02 Test Scorer` | 逐字节相同 | `false` | `not_published` | 2026-12-12T11:07:11.306Z | 17 |
| `03 Draft Review` | 逐字节相同 | `false` | `not_published` | 2026-12-12T01:46:20.004Z | 18 |

三个更新时间和说明第 1 节、第 2.3 节第 1 点写的一样。`02` 的设置里没有 `binaryMode`，`01` 的有（界面保存时加的，`reexport.md`）。

执行查询（22:20:41 到 22:20:43）：`search_workflow_executions` 带工作流 ID 和 `startedAfter` 2026-12-13T13:33:00Z，`01` 0 次、`02` 0 次。

`get_user_preferences`（22:20:43，按项目查）：返回没有偏好（`hasPreferences` 是 `false`），和说明不冲突。

## 3. 两次 `update_workflow`

`versionName`、`versionDescription` 都没填。只用了说明第 2.3 节第 4 点允许的两种操作：`setNodePosition`、`setNodeParameter`（`path` 是 `/height`，值是数字）。两次都一次成功，没有重试；连接器的返回是 `appliedOperations` 10 和 12，另带一条 `TOP_LEVEL_ITEMS_OVER_CEILING` 的校验提示，标着 `preExisting: true`（改之前就有，不是这一次带来的）。

### W10：`01 Triage & Draft`（2026-12-14 22:20:50 发出，22:20:51 返回）

| # | 操作 | 节点 | 值 |
|---|---|---|---|
| 1 | `setNodePosition` | `Note Input 1` | [0, -16] |
| 2 | `setNodeParameter` `/height` | `Note Input 1` | 696 |
| 3 | `setNodePosition` | `Note Core` | [1296, -16] |
| 4 | `setNodeParameter` `/height` | `Note Core` | 996 |
| 5 | `setNodePosition` | `Note Output` | [2704, -16] |
| 6 | `setNodeParameter` `/height` | `Note Output` | 696 |
| 7 | `setNodePosition` | `Note Log` | [3104, -16] |
| 8 | `setNodeParameter` `/height` | `Note Log` | 696 |
| 9 | `setNodePosition` | `Note Input 2` | [3504, -16] |
| 10 | `setNodeParameter` `/height` | `Note Input 2` | 696 |

### W11：`02 Test Scorer`（2026-12-14 22:21:04 发出，22:21:05 返回）

`01` 读回、比完、差异对得上（第 4 节）之后才发的。

| # | 操作 | 节点 | 值 |
|---|---|---|---|
| 1 | `setNodePosition` | `Run Scorer` | [0, 480] |
| 2 | `setNodePosition` | `Scorer Settings` | [220, 480] |
| 3 | `setNodePosition` | `Reset Demo Data?` | [440, 480] |
| 4 | `setNodePosition` | `Check Run Id` | [660, 480] |
| 5 | `setNodePosition` | `Read Expected` | [880, 480] |
| 6 | `setNodePosition` | `Read Drafts` | [1100, 480] |
| 7 | `setNodePosition` | `Read Run Log` | [1320, 480] |
| 8 | `setNodePosition` | `Score Batch` | [1540, 480] |
| 9 | `setNodePosition` | `Write Results` | [1980, 480] |
| 10 | `setNodePosition` | `Summary` | [2200, 480] |
| 11 | `setNodeParameter` `/height` | `Note Entries` | 620 |
| 12 | `setNodeParameter` `/height` | `Note Scoring` | 540 |

## 4. 改之后读回和差异

每次 `update_workflow` 之后读回一次（`get_workflow_details`：`01` 在 22:20:54，`02` 在 22:21:08），原始内容存成 `.local/raw/s6/*.part2d_after.get_workflow_details.json`（本机），脱敏后用 `evidence/S4/diff_exports.py` 和改之前的导出（`c36926a` 里的那两份）比。脱敏脚本的记录：`01` 原始 26 个节点、脱敏后 26 个，`02` 17、17，节点名一致。

| 工作流 | `active` | 发布状态 | 更新时间（UTC） | 节点数 | 设置 |
|---|---|---|---|---|---|
| `01 Triage & Draft` | `false` | `not_published` | 2026-12-14T22:20:51.346Z | 26 | 和改之前一样（`executionOrder`、`availableInMCP`、`binaryMode`） |
| `02 Test Scorer` | `false` | `not_published` | 2026-12-14T22:21:05.227Z | 17 | 和改之前一样（`executionOrder`、`availableInMCP`，没有 `binaryMode`） |

`diff_exports.py` 的输出原文，`01`（改之前的导出 → 改之后的读回）：

```
differences: 10
- /nodes/Note Core/parameters/height
  before: 900
  after:  996
- /nodes/Note Core/position/1
  before: 80
  after:  -16
- /nodes/Note Input 1/parameters/height
  before: 600
  after:  696
- /nodes/Note Input 1/position/1
  before: 80
  after:  -16
- /nodes/Note Input 2/parameters/height
  before: 600
  after:  696
- /nodes/Note Input 2/position/1
  before: 80
  after:  -16
- /nodes/Note Log/parameters/height
  before: 600
  after:  696
- /nodes/Note Log/position/1
  before: 80
  after:  -16
- /nodes/Note Output/parameters/height
  before: 600
  after:  696
- /nodes/Note Output/position/1
  before: 80
  after:  -16
```

`02`：

```
differences: 12
- /nodes/Check Run Id/position/1
  before: 300
  after:  480
- /nodes/Note Entries/parameters/height
  before: 440
  after:  620
- /nodes/Note Scoring/parameters/height
  before: 360
  after:  540
- /nodes/Read Drafts/position/1
  before: 300
  after:  480
- /nodes/Read Expected/position/1
  before: 300
  after:  480
- /nodes/Read Run Log/position/1
  before: 300
  after:  480
- /nodes/Reset Demo Data?/position/1
  before: 300
  after:  480
- /nodes/Run Scorer/position/1
  before: 300
  after:  480
- /nodes/Score Batch/position/1
  before: 300
  after:  480
- /nodes/Scorer Settings/position/1
  before: 300
  after:  480
- /nodes/Summary/position/1
  before: 300
  after:  480
- /nodes/Write Results/position/1
  before: 300
  after:  480
```

和说明第 3 节第 1 点的清单一处不多、一处不少（`01` 10 处，`02` 12 处，一共 22 处）。`diff_exports.py` 按节点名比每个节点的全部字段（`id`、`type`、`typeVersion`、`parameters`、`position` 等）和导出的其余部分（名字、说明、连线、设置；导出里的 `pinData` 脱敏时一律写成 `{}`），所以说明第 3 节第 1 点要留意的那几样里，被省略的默认参数、`settings`、节点的 `id` 和 `typeVersion`、便签的文字都没有变，否则会多出差异；`active` 两次读回都是 `false`（上表）。另外拿改之前、改之后两份原始内容（脱敏之前）直接比了一次：除了 `updatedAt` 和版本号 `versionId`，顶层字段（含连线、`active`、设置、名字、说明；读回里没有 `pinData`）都一样；节点里有不同的只有上面这 22 个值所在的 `position` 和 `parameters`。

## 5. 重新导出

1. 脱敏后的两份覆盖了 `workflows/01_triage_and_draft.json`、`workflows/02_test_scorer.json`（22:21:18）。`workflows/03_draft_review.json`、`workflows/99_spike.json` 没动。
2. 用读回的原始内容再脱敏一次，和新导出逐字节相同（`01`、`02` 都是）。
3. `git diff HEAD -- workflows/`：`01` 改了 10 行（5 个高度、5 个 y 值），`02` 改了 12 行（10 个 y 值、2 个高度），没有别的行。
4. 导出之后（22:21:21 到 22:21:22）又查了一次 `01`、`02` 在 2026-12-13T13:33:00Z 之后开始的执行：都是 0 次。所以 12 月 14 日界面的那次保存和这一次改布局，都没有被执行过。
5. 两次 `update_workflow` 都在 2026-12-14（UTC），README 新的那一条里的日期填的是 December 14, 2026。

## 6. 这份记录不说的

- 改完以后画布上的样子（便签的字还被不被挡）执行者没看过，也不下结论。监工量的是截图，改的数是说明定的。
- 用户之前从界面下载到本机的 `01`、`02` 是改布局之前的，要重新下载；和重新下载的文件比对由监工做。导入演练用的也是改布局之前的文件。
