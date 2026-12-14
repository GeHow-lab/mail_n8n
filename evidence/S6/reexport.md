# S6 第二段（下）：重新导出

> 2026-12-14 补记：这份写完以后，`01 Triage & Draft` 和 `02 Test Scorer` 又经连接器改过一次布局（只动节点位置和便签的高度，D-028），两份都重新导出了；`01`、`02` 现在的导出见 `layout.md`（改布局前后的差异逐条在那里）。下面的正文没改，说的是改布局之前。

> 执行者写，2026-12-14。按 `brief_part2b.md` 第 2 节和 `brief_part2b_addendum1.md`（两者冲突处以补充 1 为准）。n8n 只读：没有写工作流、没有执行、没有测试、没有写表、没有调模型。

## 结论

- **只有 `01 Triage & Draft` 被界面保存过**，已重新导出（`workflows/01_triage_and_draft.json`）。
  - 和上一份导出（`fc77acc` 里的那份，也就是最终复测跑的版本）比有 52 处差异，都属于三类：
    - `settings` 多了 `binaryMode`，1 处；
    - 节点坐标挪到 16 的倍数上，32 个坐标值，涉及 25 个节点；
    - 去掉了取默认值的参数，19 处。
  - 节点、连线、便签文字、Code 的代码、提示词、`description`，以及别的每一个参数的值都没变。
- **`02 Test Scorer`、`03 Draft Review`、`99 Spike` 没动。**
  - 读回脱敏后和仓库里的导出逐字节相同。
  - 更新时间都在 12 月 12 日（`99 Spike` 是 2026-12-12T01:11:50Z），早于 12 月 13 日的最终复测。
- 四个工作流都未发布，`active` 都是 `false`。
- 被去掉的每一种参数都查到了默认值的出处（第 3 节）。范围按补充 1 第 2 节扩大到 `brief_part2b.md` 第 1 节列的全部种类，只在用户下载的 `02`、`03` 里出现的也查到了。

## 1. 读回（2026-12-14 09:08:44 到 09:08:46 UTC，各一次）

命令：

```
python3 scripts/sanitize_export.py .local/raw/s6/<nn>.part2b.get_workflow_details.json <临时目录>/<导出文件名> ; echo "exit=$?"
cmp <临时目录>/<导出文件名> workflows/<导出文件名>
```

原始内容存在本机 `.local/raw/s6/<nn>.part2b.get_workflow_details.json`，不进 git。

| 工作流 | 脱敏退出码 | 节点数（原始 / 脱敏后） | 和仓库里的导出 `cmp` | `active` | 发布状态 | 读回的更新时间 | `settings`（读回） |
|---|---|---|---|---|---|---|---|
| `01 Triage & Draft` | 0 | 26 / 26 | 不同（第 6 行第 301 个字符起） | `false` | `not_published` | 2026-12-14T01:38:17.293Z | `executionOrder` v1、`binaryMode` separate（另有 `availableInMCP`，脱敏时去掉） |
| `02 Test Scorer` | 0 | 17 / 17 | 相同 | `false` | `not_published` | 2026-12-12T11:07:11.306Z | `executionOrder` v1（另有 `availableInMCP`） |
| `03 Draft Review` | 0 | 18 / 18 | 相同 | `false` | `not_published` | 2026-12-12T01:46:20.004Z | `executionOrder` v1（另有 `availableInMCP`） |
| `99 Spike` | 0 | 5 / 5 | 相同 | `false` | `not_published` | 2026-12-12T01:11:50.830Z | `executionOrder` v1、`binaryMode` separate（仓库里的导出本来就有这一项） |

**更新时间核对**（`brief_part2b.md` 第 2 节第 5 点，补充 1 第 3 节改成只看 `01`）：

- `01` 的 2026-12-14T01:38:17Z 晚于 2026-12-13T13:33:00Z。时间上，它在用户试表单之后（00:54 到 00:56），在录屏镜头 8（08:45）之前。
- 本阶段执行者对 `01` 没有做过写操作。S6 唯一的 `update_workflow` 是 W1（`02` 的便签），见 `n8n_writes.md`。监工没有连接器的写权限（`brief_part2b.md` 第 1 节）。
- 最终复测跑的是旧导出那个版本。`retest2/freeze_check.md` 记了三次快照，都和当时的导出逐字节相同：执行之前（13:21:38）、评分之后（13:23:54）、D-026 做完之后（13:32:40）。

**重新导出**：`workflows/01_triage_and_draft.json` 用上表 `01` 那一行的脱敏结果覆盖。

- 同一份原始内容再脱敏一次，输出和第一次逐字节相同。
- 新的 sha256 是 `8d550c85c1e845fe21311f6c203e4977376bfb2ed5e0607f2e5153dfa5ecf2b4`。
- `02`、`03`、`99` 三份没动，`git diff fc77acc -- workflows/02_test_scorer.json workflows/03_draft_review.json workflows/99_spike.json` 是空的。

## 2. `01` 的差异清单（52 处）

命令：`python3 evidence/S4/diff_exports.py <临时目录>/01_before.json workflows/01_triage_and_draft.json`。`01_before.json` 是重新导出之前的仓库文件，和 `git show fc77acc:workflows/01_triage_and_draft.json` 逐字节相同。输出第一行 `differences: 52`，退出 0。

另外用脚本核过：

- 节点 26 个，名字、类型、`typeVersion` 都相同；`connections` 完全相同；`description` 相同；`active` 是 `false`。
- 没有挪的节点只有 `Note Input 1`，它的坐标 `[0, 80]` 本来就在 16 的倍数上。挪了的 25 个，每个坐标最多挪 8，挪完全部在 16 的倍数上。

### 2.1 `settings`：1 处

| 路径 | 之前 | 之后 |
|---|---|---|
| `/settings/binaryMode` | （没有） | `"separate"` |

### 2.2 节点坐标：32 处（25 个节点）

| 节点 | 之前 | 之后 | 处数 |
|---|---|---|---|
| `Agent Error Result` | [2200, 420] | [2208, 416] | 2 |
| `Agent Result` | [2200, 200] | [2208, 208] | 2 |
| `All Done` | [1100, 520] | [1104, 528] | 2 |
| `Claude Model` | [1660, 600] | [1664, 608] | 2 |
| `Mark Processed` | x 3620 | x 3616 | 1 |
| `Next Email` | x 1100 | x 1104 | 1 |
| `Note Core` | x 1300 | x 1296 | 1 |
| `Note Input 2` | x 3500 | x 3504 | 1 |
| `Note Log` | x 3100 | x 3104 | 1 |
| `Note Output` | x 2700 | x 2704 | 1 |
| `Pre-check` | x 1340 | x 1344 | 1 |
| `Pre-check OK?` | x 1540 | x 1536 | 1 |
| `Pre-check Result` | x 1780 | x 1776 | 1 |
| `Read Pending Emails` | x 680 | x 688 | 1 |
| `Run Triage` | x 60 | x 64 | 1 |
| `Select Emails` | x 900 | x 896 | 1 |
| `Start Run` | x 260 | x 256 | 1 |
| `Test Settings` | x 460 | x 464 | 1 |
| `Triage Agent` | x 1780 | x 1776 | 1 |
| `Triage Output` | [2140, 600] | [2144, 608] | 2 |
| `Triage Result` | x 2500 | x 2496 | 1 |
| `Write Draft` | x 2820 | x 2816 | 1 |
| `Write Log` | x 3220 | x 3216 | 1 |
| `lookup_order` | [1820, 600] | [1824, 608] | 2 |
| `search_faq` | [1980, 600] | [1984, 608] | 2 |
| **合计** | | | **32** |

### 2.3 去掉的参数：19 处

| 种类（第 3 节的编号） | 节点 | 路径 | 去掉的值 | 处数 |
|---|---|---|---|---|
| 1 `resource` | `Read Pending Emails`、`Write Draft`、`Write Log`、`Mark Processed`（`dataTable`）；`lookup_order`、`search_faq`（`dataTableTool`） | `parameters/resource` | `"row"` | 6 |
| 2 `operation` | `Write Draft`、`Write Log` | `parameters/operation` | `"insert"` | 2 |
| 3 `condition` | `Mark Processed`（2 条条件）、`Read Pending Emails`、`lookup_order`、`search_faq` | `parameters/filters/conditions/<i>/condition` | `"eq"` | 5 |
| 5 `batchSize` | `Next Email` | `parameters/batchSize` | `1` | 1 |
| 6 Set `mode` | `Start Run`、`Test Settings` | `parameters/mode` | `"manual"` | 2 |
| 7 Set `includeOtherFields` | `Start Run`、`Test Settings` | `parameters/includeOtherFields` | `false` | 2 |
| 8 Code `mode` | `Select Emails` | `parameters/mode` | `"runOnceForAllItems"` | 1 |
| **合计** | | | | **19** |

1 + 32 + 19 = 52，和 `diff_exports.py` 的 `differences: 52` 对得上。

**没有一处参数的值变了。** 52 处里没有"之前和之后都有、值不同"的参数，也没有"之后多出来"的参数。便签的文字、Code 的代码、`Triage Agent` 的提示词都不在差异里。`check_prompt.py` 在新导出上退出 0，提示词仍和 `prompts/system_prompt.md` 逐字节相同（`part2b.md` 第 4 节）。

## 3. 默认值表

出处有两种：

- **连接器**：用连接器的只读工具 `get_node_types` 查这个 n8n 实例给出的节点类型定义（TypeScript 类型定义里的 `@default`）。查了两次：
  - 2026-12-14 09:13:20：`dataTable` 1.1（`row` / `insert`）、`splitInBatches` 3、`set` 3.4（`manual`）、`code` 2。
  - 09:19:49：`dataTableTool` 1.1（`row` / `get`）。
- **源码**：n8n 的公开源码 `github.com/n8n-io/n8n`。master 分支在提交 `cdb81d04e6ba0f6924c9ad92ed248f8f800539d8`（2026-12-14T09:04:25Z），路径都在 `packages/nodes-base/nodes/` 下，行号是那一版的行号。**这是 master 的源码，不一定是这个实例跑的版本**，实例的版本号没查。所以凡是连接器也给了默认值的，两个都列上。

`typeVersion` 从仓库里的导出看：

| 编号 | 节点类型 / `typeVersion` | 参数 | 被省略的值 | 定义里的默认值 | 出处 | 在 `01` 的 52 处里 |
|---|---|---|---|---|---|---|
| 1 | `dataTable` 1.1；`dataTableTool` 1.1 | `resource` | `"row"` | `'row'` | 源码 `DataTable/DataTable.node.ts` 第 77–90 行（`name: 'resource'` … `default: 'row'`），同一文件第 21 行 `version: [1, 1.1]`、第 27 行 `usableAsTool: true`。连接器给的 `dataTableTool` 1.1 定义，标题就是 "Data table Node - Version 1.1"，参数和 `dataTable` 一样 | 6 处 |
| 2 | `dataTable` 1.1 | `operation`（`resource` 是 `row` 时） | `"insert"` | `'insert'` | 源码 `DataTable/actions/row/Row.resource.ts` 第 77 行 `default: 'insert'`（`row` 的操作列表） | 2 处 |
| 3 | `dataTable` 1.1；`dataTableTool` 1.1 | 筛选条件里的 `condition` | `"eq"` | `'eq'` | 源码 `DataTable/common/selectMany.ts` 第 100–107 行（`name: 'condition'` … `default: 'eq'`）；连接器的 `dataTableTool` 1.1 定义 `condition` 写着 `@default eq` | 5 处 |
| 4 | `dataTable` 1.1 | `matchType` | `"anyCondition"` | `ANY_CONDITION` = `'anyCondition'` | 源码 `DataTable/common/selectMany.ts` 第 52–65 行（`name: 'matchType'` … `default: ANY_CONDITION`），`DataTable/common/constants.ts` 第 3 行 `export const ANY_CONDITION = 'anyCondition'`；连接器的 `dataTableTool` 1.1 定义 `matchType` 写着 `@default anyCondition` | 不在（`01` 用的都是 `allConditions`，没被去掉）；只在用户下载的 `02` 里 |
| 5 | `splitInBatches` 3 | `batchSize` | `1` | `1` | 连接器：`splitInBatches` 3 的 `batchSize` 写着 `@default 1`；源码 `SplitInBatches/v3/SplitInBatchesV3.node.ts` 第 60–65 行（`name: 'batchSize'` … `default: 1`） | 1 处 |
| 6 | `set` 3.4 | `mode` | `"manual"` | `'manual'` | 源码 `Set/v2/SetV2.node.ts` 第 35–52 行（`name: 'mode'` … `default: 'manual'`），同一文件第 23 行 `version: [3, 3.1, 3.2, 3.3, 3.4, 3.5]` | 2 处 |
| 7 | `set` 3.4 | `includeOtherFields` | `false` | `false` | 连接器：`set` 3.4（`manual`）的 `includeOtherFields` 写着 `@default false`；源码 `Set/v2/SetV2.node.ts` 第 129–131 行（`default: false`，只对 3、3.1、3.2 隐藏，3.4 显示） | 2 处 |
| 8 | `code` 2 | `mode` | `"runOnceForAllItems"` | `'runOnceForAllItems'` | 源码 `Code/Code.node.ts` 第 133–148 行（`name: 'mode'` … `default: 'runOnceForAllItems'`），同一文件第 37–38 行 `version: [1, 2]`、`defaultVersion: 2` | 1 处 |
| 9 | `formTrigger` 2.8 | `authentication` | `"none"` | `'none'` | 源码 `Form/v2/FormTriggerV2.node.ts` 第 143–144 行（`default: 'none'`，对 2.6 及以上显示），同一文件第 48 行 `version` 含 2.8 | 不在；只在用户下载的 `03` 里 |
| 10 | `formTrigger` 2.8，表单字段 | `fieldType` | `"text"` | `'text'` | 源码 `Form/common.descriptions.ts` 第 178–180 行（`name: 'fieldType'` … `default: 'text'`），在 `formOptions` 里；2.5 及以上用的 `formFieldsDynamic`（第 584 行起）的 `options: formOptions` | 不在；只在用户下载的 `03` 里 |
| 11 | `formTrigger` 2.8，表单字段 | `requiredField` | `false` | `false` | 源码 `Form/common.descriptions.ts` 第 552–554 行（`name: 'requiredField'` … `default: false`），同在 `formOptions` 里 | 不在；只在用户下载的 `03` 里 |
| 12 | `form` 2.6（`operation` 是 `completion`） | `respondWith` | `"text"` | `'text'` | 源码 `Form/Form.node.ts` 第 148–160 行（`completionProperties`，只在 `operation: ['completion']` 时显示；`name: 'respondWith'` … `default: 'text'`），同一文件第 300 行 `version: [1, 2.3, 2.4, 2.5, 2.6]` | 不在；只在用户下载的 `03` 里 |
| 13 | `form` 2.6（`completion`） | `options`（下载里**多出来**一个空的 `{}`，不是被去掉） | （多出 `{}`） | `{}` | 源码 `Form/Form.node.ts` 第 257–260 行（`completionProperties` 里的 `name: 'options'` … `default: {}`） | 不在；只在用户下载的 `03` 里 |

**`01` 用到的种类是 1、2、3、5、6、7、8，每一种都查到了出处。** 其中 3、5、7 另有连接器给的同样默认值，1 的 `dataTableTool` 也由连接器的定义佐证。只在下载的 `02`、`03` 里出现的种类是 4 和 9 到 13，也都查到了源码出处。全表没有"没查到"的。

### 3.1 `binaryMode`

查到的（源码，同一提交）：

- 它是工作流设置的一项，取值 `separate` 或 `combined`：
  - `packages/workflow/src/interfaces.ts` 第 4353 行 `WorkflowSettingsBinaryMode`、第 4369 行 `IWorkflowSettings` 里的 `binaryMode?`；
  - `packages/workflow/src/constants.ts` 第 210–211 行 `BINARY_MODE_SEPARATE = 'separate'`、`BINARY_MODE_COMBINED = 'combined'`。
- 编辑器的工作流设置面板 `packages/frontend/editor-ui/src/features/workflows/components/WorkflowSettings/WorkflowSettings.vue`：
  - 第 1351–1352 行：设置里没有 `binaryMode` 时，面板把它当成 `separate`。
  - 第 1236–1247 行：执行逻辑选 v0、v1 时写 `separate`，选 v2 时写 `combined` 并把 `executionOrder` 设成 `v1`。
  - 第 268 行：`combined` 显示成执行逻辑 v2。

所以 `separate` 对应的是 v0 / v1 那一种执行逻辑，`01` 的 `executionOrder` 一直是 `v1`。

**没查到的**：运行时设置里没有 `binaryMode` 的工作流按什么跑。这个只查了编辑器那一边，没有找到运行时的那一行。

**推断，没核实**：`01` 没有一个节点读写二进制数据（导出里没有 `binary` 相关的参数），所以这一项对 `01` 的行为应当没有影响。

`99 Spike` 读回和仓库里的导出都带这一项，`02`、`03` 读回都没有。

## 4. 两个检查脚本（补充 1 第 1 节 B）

用户从界面下载的 `02`、`03`，监工比过（`evidence/S6/supervisor_check.md` 第 24 节）。它们省略了取默认值的参数，其中有数据表节点的 `operation: "insert"`。

`scripts/check_scorer.py`、`scripts/check_review.py` 按字面读 `operation`。监工在临时副本里预跑过：在那样的文件上，这两条检查退出 1。

仓库里的 `02`、`03` 是连接器取回的样子，`operation` 写着，两条检查退出 0。`01` 的新导出虽然也去掉了 `Write Draft`、`Write Log` 的 `operation`，但这两条检查不读 `01` 的这两个节点：执行者在仓库副本里只换上新的 `01`，`check_scorer`、`check_review` 都退出 0（`part2b.md` 第 4 节）。

脚本没有改。`brief_part2b.md` 第 3 节整节作废，`scripts/` 下这一次一个文件都没动。
