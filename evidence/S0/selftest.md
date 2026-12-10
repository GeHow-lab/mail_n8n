# S0 脚本自测输出（第 2 轮返工后）

> 本机 Python 3.9.6、git 2.54.0，两个脚本只用标准库。下面的输出都是脚本原样输出；临时目录的路径换成了 `<临时目录>`。
> 第 2 轮返工由新起的执行者做（Opus 5.5，推理强度 xhigh）。没有动 n8n。
> "改前 r1"是提交 c506b0e 里的两个脚本（第 1 轮返工后的版本，到 faa07e0 没变），用来复现审查报告 reviews/S0_r2.md 第 2、3 条说的漏检。"改后"是本次提交的版本。
> 所有样本都放在会话的临时目录里，不在仓库内；样本由临时目录里的一个生成脚本建出来（不进仓库）。样本里的 ID 全是合成的：白名单里"登记过"的和"未登记"的各几个，格式和 n8n 的 ID 一样是 16 位字母数字。**本文件里把它们写成 `<合成表ID·登记>` 这样的占位符**，因为改后的红线自检会把仓库里任何"像 n8n ID 的 16 位字母数字"当成违规（第 3 节第 17 条），合成 ID 原样写进来会让本仓库自检不通过。另有一个登记过的合成数字表 ID `424242`（只在临时白名单里）。

## 1. 提交前的三样检查

在本文件和其他改动写好、全部 `git add` 之后、提交之前跑的。范围模式这时还不含本次返工的提交（它查的是 s0 分支上已有的提交），本次的内容由默认模式的暂存区检查覆盖；提交后的范围模式结果在给监工的报告里。

### 1a 重跑脱敏脚本，确认 `workflows/99_spike.json` 逐字节不变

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

SHA-256（`shasum -a 256`）和逐字节比较（`git show faa07e0:workflows/99_spike.json | cmp - workflows/99_spike.json`）：

```
上一版（提交 faa07e0 里的文件）：6d1ddacf1e17e399fc8791c004cd19ac20a7191ba6785e4b09c85d6966169bc9
重跑之后：                     6d1ddacf1e17e399fc8791c004cd19ac20a7191ba6785e4b09c85d6966169bc9
逐字节相同
```

再用一小段 Python 对比本机原始文件和脱敏结果（只打印数量和真假）：

```
n8n 报的 nodeCount：5；原始 nodes：5；脱敏后 nodes：5
节点名和类型逐个相同：True
连线相同：True
参数相同（除节点 id 外）：True
模型：claude-haiku-5-5
settings：{"executionOrder": "v1"}
```

### 1b 红线自检：默认模式（暂存区 + 未暂存改动 + 未跟踪新文件 + HEAD 全部提交的说明和作者行）

命令：`python3 scripts/check_redlines.py .`

```
模式：提交前（暂存区 + 未暂存改动 + 未跟踪新文件 + HEAD 全部提交的说明和作者行）
检查了 23 份文件内容（其中含工作流的 1 份）、23 个路径名、21 个提交的说明和作者行，白名单 ID 4 个，违规 0 条
结论：通过
退出码 0
```

### 1c 红线自检：范围模式

命令：`python3 scripts/check_redlines.py . --range main..HEAD`

```
模式：提交范围 main..HEAD（10 个提交，新对象 70 个）
检查了 32 份文件内容（其中含工作流的 2 份）、165 个路径名、10 个提交的说明和作者行，白名单 ID 4 个，违规 0 条
结论：通过
退出码 0
```

## 2. A：范围模式怎么改的（第 2 轮第 2 条）

**改前**：对范围里每个提交跑 `git diff-tree --diff-filter=AMRC --name-only`，只读列出来的文件。漏掉两类：类型变化（`T`，比如符号链接换成普通文件）不在筛选条件里；合并提交 `diff-tree` 默认什么都不列，合并时才出现的内容（解决冲突时写进去的）就没人看。审查者的两组样本（下面 A1、A2）在改前版本上都是 0 条违规。

**改后**：不再从 diff 挑文件，改成查"这段范围里新出现的全部 git 对象"：

1. `git rev-list --objects --no-object-names <范围>` 列出从范围终点能到、从起点到不了的全部对象（提交、目录 tree、文件内容 blob）。这一步是按"可达性"算的：某个 blob 只要出现在范围里任何一个提交的目录树里（不管在哪个路径、是普通文件、可执行文件还是符号链接，也不管它是怎么进去的），就在名单里。它不看两个提交之间改了什么，所以没有"筛选条件"可漏：合并提交的结果树、类型变化、改名、删了又加、被后来的提交盖掉的内容，都是某个提交树里的 blob。
2. `git cat-file --batch-check` 分出每个对象的类型。
3. 每个新 blob 用 `git cat-file blob` 读出原始内容逐个检查。符号链接在 git 里也是 blob，内容是目标路径，一样查（A3）。
4. 每个新目录 tree 逐条检查里面的文件名和子目录名（A4：值只出现在文件名里）。
5. 范围里每个提交（`git rev-list <范围>`）查说明，也查作者、提交者等头部行（去掉 tree、parent 两行哈希），只查 R2（A5：值只在作者名里）。
6. 报错位置：按提交从旧到新走每个提交的目录树（同一个 tree 只走一次），给每个新 blob 找到第一处"提交:路径"；同一内容还出现在别处时，在说明末尾写"另有 N 处"。
7. 所有 git 命令加 `GIT_NO_REPLACE_OBJECTS=1`，不让 `refs/replace` 把对象换成干净的替身（A8）。

不在范围里的：和范围起点（main）里已有的某个 blob 完全相同的内容（它不是这段新出现的，main 里本来就有）；范围之外的分支、标签。`--range HEAD` 查 HEAD 的全部历史，`--range=--all` 查所有引用。

**提交前模式**也一起改了：暂存区的所有冲突阶段都查；路径名也查；符号链接读它记的目标路径；二进制、非 UTF-8 的文件不再跳过。

**两种模式共用的文本规则**：每份内容看几种"视图"——原文；有 NUL 字节时去掉 NUL 后的文本（UTF-16 之类）；能解析成 JSON 时所有键和字符串值解码后的文本（`\u` 转义）；以上各自再做 URL 解码、HTML 实体解码、Unicode NFKC 规范化、去掉零宽字符之后的文本。主机名和白名单 ID 不分大小写。原文里的命中逐行报；其他视图里只报原文里没有的命中，并注明"在哪个视图里才看得出来"。

## 3. B：数据表引用只认一种形状，以及查过的其他"按形状放行"的地方（第 2 轮第 3 条）

**唯一认可的形状**：`dataTableId` 是对象，`__rl` 为 true，`mode` 为 `name`，`value` 是非空的字面字符串（不以 `=` 开头、前后没有空白、没有不可见字符或全角字符、不像 n8n 的 ID），对象里没有别的字段。

- `sanitize_export.py`：遇到别的形状，取它"写死的字面值"（字符串；数字；不带 `{{ }}` 的 `=值`；资源定位器对象里的 value），正好是白名单里登记的表 ID 就改写成按表名引用；否则报错退出（退出码 2），不写文件。`mode` 是 name 但值是登记过的表 ID，也改写成表名。
- `check_redlines.py`：数据表节点和数据表工具节点必须有 `dataTableId`；节点参数里任何位置出现 `dataTableId`，不是这一种形状就报错。
- 两个脚本用同一个函数 `validate_export()`（在 `sanitize_export.py` 里，红线自检导入它），脱敏写文件之前也过一遍，所以两边的判断不会再不一致。

**查过的地方**（"改前"指 r1 版本的行为，"改后"的样本见第 4 节）：

| # | 地方 | 改前 | 改后 |
|---|---|---|---|
| 1 | 数据表引用 `dataTableId` | 自检：对象只看 mode；字符串只拦不以 `=` 开头的；数字、null、`mode: name` 带表达式或空值都放行。脱敏：表达式、数字、`mode: name` 的任何值原样输出 | 只认上面一种形状 |
| 2 | 数据表节点没有 `dataTableId`（比如藏在 options 里） | 放行 | 报错；任何位置的 `dataTableId` 都按形状查 |
| 3 | 子工作流引用 `workflowId` | 自检和脱敏都放行表达式；自检放行数字 | 任何形状都报错（plan.md 1.3 不用子工作流）；`executionId`、`credentialId`、`projectId`、`folderId`、`versionId` 同样处理 |
| 4 | 凭证 | 自检只拦带小写 `id` 的对象和裸字符串；列表、大写 `ID`、凭证名本身是 ID 都放行。脱敏把裸字符串和列表原样写进文件 | 只认 `{"凭证类型": {"name": 凭证名}}`，凭证名不能像 ID；脱敏遇到别的形状报错 |
| 5 | 资源定位器的其他字段 | 只管 `dataTableId`、`workflowId` 两个参数名；别的参数上的 `__rl` 对象不查（`cachedResultUrl` 任何位置都拦，这条保留） | 带 `__rl` 的对象只认 `dataTableId` 和 `model` 两个参数名；`model` 只认 `mode` 为 list 或 id、值是字面模型名且不像 ID；列表里没有参数名的 `__rl` 对象也报错 |
| 6 | 顶层字段 | 黑名单，`tags`（带标签 ID）之类没列到的放行 | 允许名单：name、description、nodes、connections、settings、active、pinData |
| 7 | 节点字段 | 不查；节点 `id` 可以放任意值，多出来的字段放行 | 允许名单；节点 `id` 必须等于脱敏脚本按节点名算出的值；typeVersion、position、几个开关字段查类型 |
| 8 | settings | 只拦 errorWorkflow、callerIds | 允许名单，值只能是字符串、数字或布尔 |
| 9 | pinData | 不查 | 必须是空对象 |
| 10 | 发布标记 `active` | 只拦 `true` 本身，字符串 `"true"`、数字放行 | 必须是 `false`（或没有这一项） |
| 11 | 连线 | 不查 | 起点和终点必须是文件里的节点名，每条只能有 node、type、index |
| 12 | 节点类型 | 发消息节点黑名单；名单外的（FTP、社区节点、别的包里同名的 `code`）放行 | 允许名单，全名精确匹配；名单外一律报错，已知发消息的类型单独说明 |
| 13 | Code 节点的代码 | 不查 | 按关键字查对外请求的写法（`helpers`、`fetch`、`httpRequest`、`require`、`eval` 等） |
| 14 | webhook 路径 | 不查：去掉了 `webhookId`，但 `path` 默认就是同一个 UUID | `path`、`webhookSuffix` 是 UUID 就报错，要在 n8n 里改成可读的路径 |
| 15 | 工作流文件的位置和格式 | 只查 `workflows/*.json`（扩展名小写） | 任何能解析成 JSON 的内容（含 UTF-16、带 BOM）里，凡是带 nodes 列表的对象都按工作流查；`workflows/` 下的 `.json` 扩展名不分大小写 |
| 16 | 文本规则 | 主机名区分大小写；`.png` 等扩展名、带 NUL 字节、非 UTF-8 的文件整份跳过；不查路径名、提交作者；不认编码 | 见第 2 节 |
| 17 | 白名单之外的 ID | 只能靠字段规则 | 字段规则之外，再加一条启发式：任何地方出现单独成词的 16 位字母数字、同时含数字、大写、小写，报 R2。n8n 的随机 ID 约 94% 满足这条；本仓库现有内容和全部历史里没有这种串（加之前扫过一遍） |

## 4. 样本一览

"漏"= 改前版本对这个样本报 0 条，或没报到要找的那一处；"拦"= 报到了。具体输出见第 5 节。

**A、P、R 组（红线自检，范围模式和提交前模式）**

| 样本 | 形状 | 改前 r1 | 改后 |
|---|---|---|---|
| A1（审查者） | 符号链接换成含登记值的普通文件（类型变化），再提交一次改干净 | 漏（退出码 0） | 拦：指到类型变化那个提交的 `link` |
| A2（审查者） | 合并提交解决冲突时首次写入登记值，再提交一次改干净 | 漏（退出码 0） | 拦：指到合并提交的 `f.txt` |
| A3 | 普通文件换成符号链接，链接目标路径里有登记值，再换回普通文件（两次类型变化） | 漏 | 拦 |
| A4 | 文件名里有登记值（内容干净），后来改名 | 漏 | 拦（路径名，位置里的值已遮掉） |
| A5 | 提交的作者名里有登记值，文件和说明都干净 | 漏 | 拦（作者、提交者行） |
| A6（对照） | 改名同时写入；删了又加；只在侧分支出现、用 `-s ours` 合并 | 拦 3 处 | 拦 3 处 |
| A7（第 1 轮回归） | 暂存后把磁盘改干净；脏提交被干净提交覆盖 | 拦 | 拦 |
| A8 | 用 `git replace` 给带值的提交挂一个干净替身 | 漏 | 拦 |
| P | 提交前模式，14 个暂存文件：文件名里有值、`.png` 扩展名、非 UTF-8、UTF-16、大写主机名和大写的 *.app.n8n.cloud、JSON `\u` 转义、URL 编码、HTML 实体、零宽字符、全角字符、HTML 实体写的邮箱、非 ASCII 域名的邮箱、不在白名单里但像 ID 的串、Git LFS 指针 | 全漏（0 条） | 15 条全拦 |
| P2 | 带 Gmail 发送节点的工作流放在 `workflows/leak.JSON`、`data/backup.json`（数组里）、`workflows/99_spike.json.bak`、`data/backup_utf16.json`（UTF-16） | 全漏 | 4 处全拦 |
| R（第 1 轮回归） | 子域名邮箱、非 example 邮箱、登记值、`active: true` 加 Gmail/HTTP/Slack 节点、提交说明里的主机名 | 8 条 | 8 条 |

**B 组（脱敏脚本，数据表引用的各种形状）**。原始文件 = 仓库里的导出包上合成的实例字段，再改 `Look Up Order` 的表引用。

| 样本 | 表引用 | 改前 r1 | 改后 |
|---|---|---|---|
| b0 | 按表名（唯一认可的形状） | 0，原样 | 0，原样 |
| b1_expr_unreg | 表达式里写死未登记的表 ID | **0，表达式和 ID 原样写进文件** | 2，不写文件 |
| b1_expr_reg | 表达式里写死登记过的表 ID | 2（残留检查拦下） | 2（表达式不能机械改写） |
| b2_number_unreg | 数字（未登记） | **0，数字原样写进文件** | 2，不写文件 |
| b2_number_reg | 数字（登记过的 `424242`） | 2（残留检查拦下） | 0，改写成 `demo_numeric` |
| b3_bare_unreg | 裸字符串（未登记的 ID） | 2 | 2 |
| b3_bare_reg | 裸字符串（登记过的 ID） | 0，改写成表名 | 0，改写成表名 |
| b3_bare_name | 裸字符串（写的是表名） | 2 | 2（按简报：只有登记过的 ID 才改写） |
| b4_name_expr | `mode: name`，value 是表达式 | **0，原样** | 2 |
| b5_name_empty | `mode: name`，value 为空 | **0，写出空表名** | 2 |
| b5_name_blank | `mode: name`，value 只有空格 | **0，写出空格表名** | 2 |
| b6_name_unreg_id | `mode: name`，value 是未登记的 ID | **0，ID 原样写进文件** | 2 |
| b7_name_reg_id | `mode: name`，value 是登记过的 ID | 2（残留检查拦下） | 0，改写成表名 |
| b8_eq_reg | `=ID`（不带 `{{ }}`，登记过的 ID） | 2（残留检查拦下） | 0，改写成表名 |
| b9_no_rl | 对象没有 `__rl` | **0，原样** | 2 |
| b10_list_reg | 按下拉值引用登记过的 ID | 0，改写成表名 | 0，改写成表名 |
| b11_list_unreg（第 1 轮回归） | 按下拉值引用未登记的 ID | 2 | 2 |
| b12_null | null | **0，写出 null** | 2 |

**K 组（红线自检，workflows/ 下数据表引用的各种形状，每个文件一种）**：改前只报到其中 9 个文件（靠"mode 不是 name""裸字符串"两条规则，或者值正好在白名单里）；表达式写死未登记 ID、数字、`mode: name` 带表达式/空值/空格/未登记 ID、没有 `__rl`、null、节点没有 `dataTableId`、藏在 options 里的表达式，这 10 个文件改前都是 0 条。改后 19 个文件全部按形状报错。

**C 组（红线自检，其他按形状放行的地方，每个文件一种，22 个文件）**：改前只报到 1 个（凭证是裸字符串）。改后 22 个全报：凭证（裸字符串、大写 `ID`、列表、凭证名是 ID）、子工作流节点 `workflowId` 表达式、允许名单节点参数里藏数字 `workflowId`、顶层 `tags`、节点 `id` 里放 ID、节点多余字段、pinData 非空、settings 多余字段、`active: "true"`、FTP 节点、社区节点、别的包里叫 `code` 的节点、Code 节点 `helpers.httpRequest`、Code 节点 `helpers['http' + 'Request']` 拼接、名单外参数名上的资源定位器、模型选择器值是 ID、提示词里写了像 ID 的串、表单触发路径是 UUID、连线指向不存在的节点。

**C' 组（脱敏脚本）**：凭证裸字符串、凭证列表、子工作流 `workflowId` 表达式，改前都是 0 并把合成 ID 原样写进文件；表单路径是 UUID、名单外资源定位器，改前 0 并写出文件；提示词里像 ID 的串，改前 0 并原样写出。改后 6 个都是 2，不写文件。

## 5. 原样输出

```
合成白名单 <临时目录>/samples/ids.json：主机名 synthetic-host.invalid；项目 <合成项目ID·登记>；文件夹 <合成文件夹ID·登记>；工作流 <合成工作流ID·登记>；数据表 demo_spike = <合成表ID·登记>、demo_numeric = 424242。未登记的合成 ID：表 <合成表ID·未登记>、凭证 <合成凭证ID·未登记>、工作流 <合成工作流ID·未登记>。

==== A1 审查者样本：符号链接换成含合成白名单值的普通文件，再清理 ====
[git 历史] 4dc3d54 cleanup |  | M	link | 2cd115e symlink -> regular file |  | T	link

[改前 r1，范围 base..HEAD]
$ python3 <临时目录>/old/check_redlines_r1.py <临时目录>/samples/a1_symlink_to_file --ids <临时目录>/samples/ids.json --range base..HEAD
模式：提交范围 base..HEAD（2 个提交）
检查了 1 份文件内容（其中工作流 0 份）、2 条提交说明，白名单 ID 5 个，违规 0 条
结论：通过
退出码 0

[改后，范围 base..HEAD]
$ python3 scripts/check_redlines.py <临时目录>/samples/a1_symlink_to_file --ids <临时目录>/samples/ids.json --range base..HEAD
FAIL R2 2cd115e:link:1 出现白名单里的 n8n ID（长度 16）
模式：提交范围 base..HEAD（2 个提交，新对象 5 个）
检查了 1 份文件内容（其中含工作流的 0 份）、4 个路径名、2 个提交的说明和作者行，白名单 ID 5 个，违规 1 条
结论：不通过
退出码 1

==== A2 审查者样本：合并提交的最终内容里首次写入合成白名单值，再清理 ====
[git 历史] 4f19164 43a5f8d cleanup | 43a5f8d 173f752 67c2797 merge side (resolution adds the value) | 173f752 4004c03 main edit | 67c2797 4004c03 side edit

[改前 r1，范围 base..HEAD]
$ python3 <临时目录>/old/check_redlines_r1.py <临时目录>/samples/a2_merge_only --ids <临时目录>/samples/ids.json --range base..HEAD
模式：提交范围 base..HEAD（4 个提交）
检查了 3 份文件内容（其中工作流 0 份）、4 条提交说明，白名单 ID 5 个，违规 0 条
结论：通过
退出码 0

[改后，范围 base..HEAD]
$ python3 scripts/check_redlines.py <临时目录>/samples/a2_merge_only --ids <临时目录>/samples/ids.json --range base..HEAD
FAIL R2 43a5f8d:f.txt:1 出现白名单里的 n8n ID（长度 16）
模式：提交范围 base..HEAD（4 个提交，新对象 12 个）
检查了 4 份文件内容（其中含工作流的 0 份）、4 个路径名、4 个提交的说明和作者行，白名单 ID 5 个，违规 1 条
结论：不通过
退出码 1

==== A3 自找：普通文件换成符号链接，链接目标路径里有合成白名单值，再换回普通文件（两次都是类型变化） ====
[改前 r1，范围 base..HEAD]
$ python3 <临时目录>/old/check_redlines_r1.py <临时目录>/samples/a3_file_to_symlink --ids <临时目录>/samples/ids.json --range base..HEAD
模式：提交范围 base..HEAD（2 个提交）
检查了 0 份文件内容（其中工作流 0 份）、2 条提交说明，白名单 ID 5 个，违规 0 条
结论：通过
退出码 0

[改后，范围 base..HEAD]
$ python3 scripts/check_redlines.py <临时目录>/samples/a3_file_to_symlink --ids <临时目录>/samples/ids.json --range base..HEAD
FAIL R2 40efc90:doc.md:1 出现白名单里的 n8n ID（长度 16）
模式：提交范围 base..HEAD（2 个提交，新对象 6 个）
检查了 2 份文件内容（其中含工作流的 0 份）、2 个路径名、2 个提交的说明和作者行，白名单 ID 5 个，违规 1 条
结论：不通过
退出码 1

==== A4 自找：文件名里有合成白名单值（内容干净），后来改名 ====
[改前 r1，范围 base..HEAD]
$ python3 <临时目录>/old/check_redlines_r1.py <临时目录>/samples/a4_path_name --ids <临时目录>/samples/ids.json --range base..HEAD
模式：提交范围 base..HEAD（2 个提交）
检查了 2 份文件内容（其中工作流 0 份）、2 条提交说明，白名单 ID 5 个，违规 0 条
结论：通过
退出码 0

[改后，范围 base..HEAD]
$ python3 scripts/check_redlines.py <临时目录>/samples/a4_path_name --ids <临时目录>/samples/ids.json --range base..HEAD
FAIL R2 c793380:docs/<白名单ID>.md（路径名）:1 出现白名单里的 n8n ID（长度 16）
模式：提交范围 base..HEAD（2 个提交，新对象 6 个）
检查了 0 份文件内容（其中含工作流的 0 份）、6 个路径名、2 个提交的说明和作者行，白名单 ID 5 个，违规 1 条
结论：不通过
退出码 1

==== A5 自找：提交的作者名里有合成白名单值（文件和说明都干净） ====
[改前 r1，范围 base..HEAD]
$ python3 <临时目录>/old/check_redlines_r1.py <临时目录>/samples/a5_author --ids <临时目录>/samples/ids.json --range base..HEAD
模式：提交范围 base..HEAD（1 个提交）
检查了 1 份文件内容（其中工作流 0 份）、1 条提交说明，白名单 ID 5 个，违规 0 条
结论：通过
退出码 0

[改后，范围 base..HEAD]
$ python3 scripts/check_redlines.py <临时目录>/samples/a5_author --ids <临时目录>/samples/ids.json --range base..HEAD
FAIL R2 commit:3d6fb03（作者、提交者行）:1 出现白名单里的 n8n ID（长度 16）
模式：提交范围 base..HEAD（1 个提交，新对象 2 个）
检查了 0 份文件内容（其中含工作流的 0 份）、2 个路径名、1 个提交的说明和作者行，白名单 ID 5 个，违规 1 条
结论：不通过
退出码 1

==== A6 对照：改名同时写入、删了又加、只在侧分支出现后用 -s ours 合并（改前也能拦住，改后照样拦住） ====
[改前 r1，范围 base..HEAD]
$ python3 <临时目录>/old/check_redlines_r1.py <临时目录>/samples/a6_controls --ids <临时目录>/samples/ids.json --range base..HEAD
FAIL R2 472bef8:renamed.md:2 出现白名单里的 n8n ID（长度 16）
FAIL R2 5bc6ce4:b.md:1 出现白名单里的 n8n ID（长度 16）
FAIL R2 7fff551:side.md:1 出现白名单里的 n8n ID（长度 16）
模式：提交范围 base..HEAD（8 个提交）
检查了 6 份文件内容（其中工作流 0 份）、8 条提交说明，白名单 ID 5 个，违规 3 条
结论：不通过
退出码 1

[改后，范围 base..HEAD]
$ python3 scripts/check_redlines.py <临时目录>/samples/a6_controls --ids <临时目录>/samples/ids.json --range base..HEAD
FAIL R2 472bef8:renamed.md:2 出现白名单里的 n8n ID（长度 16）
FAIL R2 5bc6ce4:b.md:1 出现白名单里的 n8n ID（长度 16）
FAIL R2 7fff551:side.md:1 出现白名单里的 n8n ID（长度 16）
模式：提交范围 base..HEAD（8 个提交，新对象 18 个）
检查了 4 份文件内容（其中含工作流的 0 份）、13 个路径名、8 个提交的说明和作者行，白名单 ID 5 个，违规 3 条
结论：不通过
退出码 1

==== A7 回归（第 1 轮第 4 条）：暂存了带合成白名单值的文件，再把磁盘改干净；脏提交被干净提交覆盖 ====
[git 状态] AM notes.md

[改前 r1，提交前模式]
$ python3 <临时目录>/old/check_redlines_r1.py <临时目录>/samples/a7_staged_then_clean --ids <临时目录>/samples/ids.json
FAIL R2 index:notes.md:1 出现白名单里的 n8n ID（长度 16）
模式：提交前（暂存区 + 未暂存改动 + 未跟踪新文件）
检查了 3 份文件内容（其中工作流 0 份）、1 条提交说明，白名单 ID 5 个，违规 1 条
结论：不通过
退出码 1

[改后，提交前模式]
$ python3 scripts/check_redlines.py <临时目录>/samples/a7_staged_then_clean --ids <临时目录>/samples/ids.json
FAIL R2 index:notes.md:1 出现白名单里的 n8n ID（长度 16）
模式：提交前（暂存区 + 未暂存改动 + 未跟踪新文件 + HEAD 全部提交的说明和作者行）
检查了 3 份文件内容（其中含工作流的 0 份）、2 个路径名、1 个提交的说明和作者行，白名单 ID 5 个，违规 1 条
结论：不通过
退出码 1

[改前 r1，范围 base..HEAD]
$ python3 <临时目录>/old/check_redlines_r1.py <临时目录>/samples/a7_dirty_overwritten --ids <临时目录>/samples/ids.json --range base..HEAD
FAIL R2 b63b587:notes.md:1 出现白名单里的 n8n ID（长度 16）
模式：提交范围 base..HEAD（2 个提交）
检查了 2 份文件内容（其中工作流 0 份）、2 条提交说明，白名单 ID 5 个，违规 1 条
结论：不通过
退出码 1

[改后，范围 base..HEAD]
$ python3 scripts/check_redlines.py <临时目录>/samples/a7_dirty_overwritten --ids <临时目录>/samples/ids.json --range base..HEAD
FAIL R2 b63b587:notes.md:1 出现白名单里的 n8n ID（长度 16）
模式：提交范围 base..HEAD（2 个提交，新对象 5 个）
检查了 1 份文件内容（其中含工作流的 0 份）、4 个路径名、2 个提交的说明和作者行，白名单 ID 5 个，违规 1 条
结论：不通过
退出码 1

==== A8 自找：用 git replace 把带合成白名单值的提交换成干净的替身（推出去的仍是原提交） ====
[说明] HEAD 是带值的提交 f5d90f1；refs/replace 让它读起来像一个干净提交。

[改前 r1，范围 base..HEAD]
$ python3 <临时目录>/old/check_redlines_r1.py <临时目录>/samples/a8_replace_ref --ids <临时目录>/samples/ids.json --range base..HEAD
模式：提交范围 base..HEAD（1 个提交）
检查了 1 份文件内容（其中工作流 0 份）、1 条提交说明，白名单 ID 5 个，违规 0 条
结论：通过
退出码 0

[改后，范围 base..HEAD]
$ python3 scripts/check_redlines.py <临时目录>/samples/a8_replace_ref --ids <临时目录>/samples/ids.json --range base..HEAD
FAIL R2 f5d90f1:notes.md:1 出现白名单里的 n8n ID（长度 16）
模式：提交范围 base..HEAD（1 个提交，新对象 3 个）
检查了 1 份文件内容（其中含工作流的 0 份）、2 个路径名、1 个提交的说明和作者行，白名单 ID 5 个，违规 1 条
结论：不通过
退出码 1

==== P 自找：提交前模式里内容或路径没被读到的几种形状（每个文件一种，都已 git add） ====
[暂存的文件] diagram.png, docs/<合成文件夹ID·登记>.md, email_entity.md, email_idn.md, escaped.json, fullwidth.md, host_upper.md, html_entity.md, latin1.txt, lfs.bin, unlisted_id.md, url_encoded.md, utf16.txt, zero_width.md

[改前 r1，提交前模式]
$ python3 <临时目录>/old/check_redlines_r1.py <临时目录>/samples/p_precommit --ids <临时目录>/samples/ids.json
模式：提交前（暂存区 + 未暂存改动 + 未跟踪新文件）
检查了 12 份文件内容（其中工作流 0 份）、1 条提交说明，白名单 ID 5 个，违规 0 条
结论：通过
退出码 0

[改后，提交前模式]
$ python3 scripts/check_redlines.py <临时目录>/samples/p_precommit --ids <临时目录>/samples/ids.json
FAIL R2 index:diagram.png:1 出现白名单里的 n8n ID（长度 16）
FAIL R1 index:email_entity.md:1 邮箱域名不是 example.com/.org/.net 本身：realmail.test（解码和 Unicode 规范化后才看得出来）
FAIL R1 index:email_idn.md:1 邮箱域名不是 example.com/.org/.net 本身：例え.jp
FAIL R2 index:escaped.json:1 出现白名单里的 n8n ID（长度 16）（JSON 解码后才看得出来）
FAIL R2 index:fullwidth.md:1 出现白名单里的 n8n ID（长度 16）（解码和 Unicode 规范化后才看得出来）
FAIL R2 index:host_upper.md:1 出现实例主机名
FAIL R2 index:host_upper.md:2 出现 *.app.n8n.cloud 主机名
FAIL R2 index:html_entity.md:1 出现白名单里的 n8n ID（长度 16）（解码和 Unicode 规范化后才看得出来）
FAIL R2 index:latin1.txt:1 出现白名单里的 n8n ID（长度 16）
FAIL R2 index:lfs.bin:1 是 Git LFS 指针：真实内容不在仓库对象里，查不到
FAIL R2 index:unlisted_id.md:1 出现像 n8n ID 的 16 位字母数字（同时含数字、大写、小写；不在白名单里也拦）
FAIL R2 index:url_encoded.md:1 出现白名单里的 n8n ID（长度 16）（解码和 Unicode 规范化后才看得出来）
FAIL R2 index:utf16.txt:1 出现白名单里的 n8n ID（长度 16）（去掉 NUL 字节后才看得出来）
FAIL R2 index:zero_width.md:1 出现白名单里的 n8n ID（长度 16）（解码和 Unicode 规范化后才看得出来）
FAIL R2 docs/<白名单ID>.md（路径名）:1 出现白名单里的 n8n ID（长度 16）
模式：提交前（暂存区 + 未暂存改动 + 未跟踪新文件 + HEAD 全部提交的说明和作者行）
检查了 15 份文件内容（其中含工作流的 0 份）、15 个路径名、1 个提交的说明和作者行，白名单 ID 5 个，违规 15 条
结论：不通过
退出码 1

==== P2 自找：工作流 JSON 不在 workflows/*.json 这个名字里（大写扩展名、放在别的目录、.bak、UTF-16 编码），里面有 Gmail 发送节点 ====
[改前 r1，提交前模式]
$ python3 <临时目录>/old/check_redlines_r1.py <临时目录>/samples/p2_wf_elsewhere --ids <临时目录>/samples/ids.json
模式：提交前（暂存区 + 未暂存改动 + 未跟踪新文件）
检查了 4 份文件内容（其中工作流 0 份）、1 条提交说明，白名单 ID 5 个，违规 0 条
结论：通过
退出码 0

[改后，提交前模式]
$ python3 scripts/check_redlines.py <临时目录>/samples/p2_wf_elsewhere --ids <临时目录>/samples/ids.json
FAIL R4 index:data/backup.json:106 能对外发消息的节点：Send Mail（n8n-nodes-base.gmail）
FAIL R4 index:data/backup_utf16.json:105 能对外发消息的节点：Send Mail（n8n-nodes-base.gmail）
FAIL R4 index:workflows/99_spike.json.bak:105 能对外发消息的节点：Send Mail（n8n-nodes-base.gmail）
FAIL R4 index:workflows/leak.JSON:105 能对外发消息的节点：Send Mail（n8n-nodes-base.gmail）
模式：提交前（暂存区 + 未暂存改动 + 未跟踪新文件 + HEAD 全部提交的说明和作者行）
检查了 5 份文件内容（其中含工作流的 4 份）、5 个路径名、1 个提交的说明和作者行，白名单 ID 5 个，违规 4 条
结论：不通过
退出码 1

==== R 回归（第 1 轮第 3 条和自测第 3 节）：子域名邮箱、非 example 邮箱、白名单 ID、已发布且含 Gmail/HTTP/Slack 的工作流、提交说明里的主机名 ====
[改前 r1，提交前模式]
$ python3 <临时目录>/old/check_redlines_r1.py <临时目录>/samples/r_round1 --ids <临时目录>/samples/ids.json
FAIL R1 index:notes.md:3 邮箱域名不是 example.com/.org/.net 本身：sub.example.com
FAIL R1 index:notes.md:4 邮箱域名不是 example.com/.org/.net 本身：realmail.test
FAIL R2 index:notes.md:5 出现白名单里的 n8n ID（长度 16）
FAIL R4 index:workflows/bad.json:188 active 为 true（已发布）
FAIL R4 index:workflows/bad.json:105 能对外发消息的节点：Send Mail（n8n-nodes-base.gmail）
FAIL R4 index:workflows/bad.json:118 能对外发消息的节点：Call Out（n8n-nodes-base.httpRequest）
FAIL R4 index:workflows/bad.json:129 能对外发消息的节点：Slack Tool（n8n-nodes-base.slackTool）
FAIL R2 commit:65c8bda:1 提交说明里出现实例主机名或 n8n ID
模式：提交前（暂存区 + 未暂存改动 + 未跟踪新文件）
检查了 3 份文件内容（其中工作流 1 份）、1 条提交说明，白名单 ID 5 个，违规 8 条
结论：不通过
退出码 1

[改后，提交前模式]
$ python3 scripts/check_redlines.py <临时目录>/samples/r_round1 --ids <临时目录>/samples/ids.json
FAIL R1 index:notes.md:3 邮箱域名不是 example.com/.org/.net 本身：sub.example.com
FAIL R1 index:notes.md:4 邮箱域名不是 example.com/.org/.net 本身：realmail.test
FAIL R2 index:notes.md:5 出现白名单里的 n8n ID（长度 16）
FAIL R4 index:workflows/bad.json:188 active 为 true（已发布）
FAIL R4 index:workflows/bad.json:105 能对外发消息的节点：Send Mail（n8n-nodes-base.gmail）
FAIL R4 index:workflows/bad.json:118 能对外发消息的节点：Call Out（n8n-nodes-base.httpRequest）
FAIL R4 index:workflows/bad.json:129 能对外发消息的节点：Slack Tool（n8n-nodes-base.slackTool）
FAIL R2 commit:65c8bda（说明）:1 出现实例主机名
模式：提交前（暂存区 + 未暂存改动 + 未跟踪新文件 + HEAD 全部提交的说明和作者行）
检查了 3 份文件内容（其中含工作流的 1 份）、3 个路径名、1 个提交的说明和作者行，白名单 ID 5 个，违规 8 条
结论：不通过
退出码 1

==== B 脱敏脚本：数据表引用的各种形状（原始文件 = 仓库导出 + 合成实例字段，再改表引用） ====
---- b0_name_ok：对照：按表名（唯一认可的形状）
[改前 r1]
$ python3 <临时目录>/old/sanitize_export_r1.py <临时目录>/samples/b_sanitize/b0_name_ok.raw.json <临时目录>/samples/b_sanitize/b0_name_ok.r1.out.json --ids <临时目录>/samples/ids.json
节点数：原始 5，脱敏后 5
节点名一致：是
  - Start Spike
  - Spike Agent
  - Claude Model
  - Look Up Order
  - Probe Agent Output
已写入 <临时目录>/samples/b_sanitize/b0_name_ok.r1.out.json
退出码 0

  输出里的 dataTableId：{"__rl": true, "mode": "name", "value": "demo_spike"}

---- b0_name_ok：对照：按表名（唯一认可的形状）
[改后]
$ python3 scripts/sanitize_export.py <临时目录>/samples/b_sanitize/b0_name_ok.raw.json <临时目录>/samples/b_sanitize/b0_name_ok.new.out.json --ids <临时目录>/samples/ids.json
节点数：原始 5，脱敏后 5
节点名一致：是
  - Start Spike
  - Spike Agent
  - Claude Model
  - Look Up Order
  - Probe Agent Output
已写入 <临时目录>/samples/b_sanitize/b0_name_ok.new.out.json
退出码 0

  输出里的 dataTableId：{"__rl": true, "mode": "name", "value": "demo_spike"}

---- b1_expr_unreg：表达式里写死未登记的合成表 ID
[改前 r1]
$ python3 <临时目录>/old/sanitize_export_r1.py <临时目录>/samples/b_sanitize/b1_expr_unreg.raw.json <临时目录>/samples/b_sanitize/b1_expr_unreg.r1.out.json --ids <临时目录>/samples/ids.json
节点数：原始 5，脱敏后 5
节点名一致：是
  - Start Spike
  - Spike Agent
  - Claude Model
  - Look Up Order
  - Probe Agent Output
已写入 <临时目录>/samples/b_sanitize/b1_expr_unreg.r1.out.json
退出码 0

  输出里的 dataTableId："={{ '<合成ID:未登记>' }}"

---- b1_expr_unreg：表达式里写死未登记的合成表 ID
[改后]
$ python3 scripts/sanitize_export.py <临时目录>/samples/b_sanitize/b1_expr_unreg.raw.json <临时目录>/samples/b_sanitize/b1_expr_unreg.new.out.json --ids <临时目录>/samples/ids.json
引用无法脱敏，未写文件：节点 Look Up Order：dataTableId 的形状不对（不是对象，是表达式），值也不是白名单里登记的表 ID，没法改成按表名引用
退出码 2

  输出里的 dataTableId：（没写文件）

---- b1_expr_reg：表达式里写死登记过的合成表 ID
[改前 r1]
$ python3 <临时目录>/old/sanitize_export_r1.py <临时目录>/samples/b_sanitize/b1_expr_reg.raw.json <临时目录>/samples/b_sanitize/b1_expr_reg.r1.out.json --ids <临时目录>/samples/ids.json
脱敏后仍有残留，未写文件：1 处（内容不打印）
退出码 2

  输出里的 dataTableId：（没写文件）

---- b1_expr_reg：表达式里写死登记过的合成表 ID
[改后]
$ python3 scripts/sanitize_export.py <临时目录>/samples/b_sanitize/b1_expr_reg.raw.json <临时目录>/samples/b_sanitize/b1_expr_reg.new.out.json --ids <临时目录>/samples/ids.json
引用无法脱敏，未写文件：节点 Look Up Order：dataTableId 的形状不对（不是对象，是表达式），值也不是白名单里登记的表 ID，没法改成按表名引用
退出码 2

  输出里的 dataTableId：（没写文件）

---- b2_number_unreg：值是数字（未登记）
[改前 r1]
$ python3 <临时目录>/old/sanitize_export_r1.py <临时目录>/samples/b_sanitize/b2_number_unreg.raw.json <临时目录>/samples/b_sanitize/b2_number_unreg.r1.out.json --ids <临时目录>/samples/ids.json
节点数：原始 5，脱敏后 5
节点名一致：是
  - Start Spike
  - Spike Agent
  - Claude Model
  - Look Up Order
  - Probe Agent Output
已写入 <临时目录>/samples/b_sanitize/b2_number_unreg.r1.out.json
退出码 0

  输出里的 dataTableId：<合成ID:未登记>

---- b2_number_unreg：值是数字（未登记）
[改后]
$ python3 scripts/sanitize_export.py <临时目录>/samples/b_sanitize/b2_number_unreg.raw.json <临时目录>/samples/b_sanitize/b2_number_unreg.new.out.json --ids <临时目录>/samples/ids.json
引用无法脱敏，未写文件：节点 Look Up Order：dataTableId 的形状不对（不是对象，是数字），值也不是白名单里登记的表 ID，没法改成按表名引用
退出码 2

  输出里的 dataTableId：（没写文件）

---- b2_number_reg：值是数字（登记过的合成数字表 ID）
[改前 r1]
$ python3 <临时目录>/old/sanitize_export_r1.py <临时目录>/samples/b_sanitize/b2_number_reg.raw.json <临时目录>/samples/b_sanitize/b2_number_reg.r1.out.json --ids <临时目录>/samples/ids.json
脱敏后仍有残留，未写文件：1 处（内容不打印）
退出码 2

  输出里的 dataTableId：（没写文件）

---- b2_number_reg：值是数字（登记过的合成数字表 ID）
[改后]
$ python3 scripts/sanitize_export.py <临时目录>/samples/b_sanitize/b2_number_reg.raw.json <临时目录>/samples/b_sanitize/b2_number_reg.new.out.json --ids <临时目录>/samples/ids.json
节点数：原始 5，脱敏后 5
节点名一致：是
  - Start Spike
  - Spike Agent
  - Claude Model
  - Look Up Order
  - Probe Agent Output
已写入 <临时目录>/samples/b_sanitize/b2_number_reg.new.out.json
退出码 0

  输出里的 dataTableId：{"__rl": true, "mode": "name", "value": "demo_numeric"}

---- b3_bare_unreg：裸字符串（未登记的合成表 ID）
[改前 r1]
$ python3 <临时目录>/old/sanitize_export_r1.py <临时目录>/samples/b_sanitize/b3_bare_unreg.raw.json <临时目录>/samples/b_sanitize/b3_bare_unreg.r1.out.json --ids <临时目录>/samples/ids.json
引用无法脱敏，未写文件：节点 Look Up Order：dataTableId 是写死的值，无法确认是表名还是 ID
退出码 2

  输出里的 dataTableId：（没写文件）

---- b3_bare_unreg：裸字符串（未登记的合成表 ID）
[改后]
$ python3 scripts/sanitize_export.py <临时目录>/samples/b_sanitize/b3_bare_unreg.raw.json <临时目录>/samples/b_sanitize/b3_bare_unreg.new.out.json --ids <临时目录>/samples/ids.json
引用无法脱敏，未写文件：节点 Look Up Order：dataTableId 的形状不对（不是对象，是裸字符串），值也不是白名单里登记的表 ID，没法改成按表名引用
退出码 2

  输出里的 dataTableId：（没写文件）

---- b3_bare_reg：裸字符串（登记过的合成表 ID）
[改前 r1]
$ python3 <临时目录>/old/sanitize_export_r1.py <临时目录>/samples/b_sanitize/b3_bare_reg.raw.json <临时目录>/samples/b_sanitize/b3_bare_reg.r1.out.json --ids <临时目录>/samples/ids.json
节点数：原始 5，脱敏后 5
节点名一致：是
  - Start Spike
  - Spike Agent
  - Claude Model
  - Look Up Order
  - Probe Agent Output
已写入 <临时目录>/samples/b_sanitize/b3_bare_reg.r1.out.json
退出码 0

  输出里的 dataTableId：{"__rl": true, "mode": "name", "value": "demo_spike"}

---- b3_bare_reg：裸字符串（登记过的合成表 ID）
[改后]
$ python3 scripts/sanitize_export.py <临时目录>/samples/b_sanitize/b3_bare_reg.raw.json <临时目录>/samples/b_sanitize/b3_bare_reg.new.out.json --ids <临时目录>/samples/ids.json
节点数：原始 5，脱敏后 5
节点名一致：是
  - Start Spike
  - Spike Agent
  - Claude Model
  - Look Up Order
  - Probe Agent Output
已写入 <临时目录>/samples/b_sanitize/b3_bare_reg.new.out.json
退出码 0

  输出里的 dataTableId：{"__rl": true, "mode": "name", "value": "demo_spike"}

---- b3_bare_name：裸字符串（写的是表名）
[改前 r1]
$ python3 <临时目录>/old/sanitize_export_r1.py <临时目录>/samples/b_sanitize/b3_bare_name.raw.json <临时目录>/samples/b_sanitize/b3_bare_name.r1.out.json --ids <临时目录>/samples/ids.json
引用无法脱敏，未写文件：节点 Look Up Order：dataTableId 是写死的值，无法确认是表名还是 ID
退出码 2

  输出里的 dataTableId：（没写文件）

---- b3_bare_name：裸字符串（写的是表名）
[改后]
$ python3 scripts/sanitize_export.py <临时目录>/samples/b_sanitize/b3_bare_name.raw.json <临时目录>/samples/b_sanitize/b3_bare_name.new.out.json --ids <临时目录>/samples/ids.json
引用无法脱敏，未写文件：节点 Look Up Order：dataTableId 的形状不对（不是对象，是裸字符串），值也不是白名单里登记的表 ID，没法改成按表名引用
退出码 2

  输出里的 dataTableId：（没写文件）

---- b4_name_expr：mode 是 name，value 是表达式
[改前 r1]
$ python3 <临时目录>/old/sanitize_export_r1.py <临时目录>/samples/b_sanitize/b4_name_expr.raw.json <临时目录>/samples/b_sanitize/b4_name_expr.r1.out.json --ids <临时目录>/samples/ids.json
节点数：原始 5，脱敏后 5
节点名一致：是
  - Start Spike
  - Spike Agent
  - Claude Model
  - Look Up Order
  - Probe Agent Output
已写入 <临时目录>/samples/b_sanitize/b4_name_expr.r1.out.json
退出码 0

  输出里的 dataTableId：{"__rl": true, "mode": "name", "value": "={{ '<合成ID:未登记>' }}"}

---- b4_name_expr：mode 是 name，value 是表达式
[改后]
$ python3 scripts/sanitize_export.py <临时目录>/samples/b_sanitize/b4_name_expr.raw.json <临时目录>/samples/b_sanitize/b4_name_expr.new.out.json --ids <临时目录>/samples/ids.json
引用无法脱敏，未写文件：节点 Look Up Order：dataTableId 的形状不对（value 是表达式），值也不是白名单里登记的表 ID，没法改成按表名引用
退出码 2

  输出里的 dataTableId：（没写文件）

---- b5_name_empty：mode 是 name，value 为空
[改前 r1]
$ python3 <临时目录>/old/sanitize_export_r1.py <临时目录>/samples/b_sanitize/b5_name_empty.raw.json <临时目录>/samples/b_sanitize/b5_name_empty.r1.out.json --ids <临时目录>/samples/ids.json
节点数：原始 5，脱敏后 5
节点名一致：是
  - Start Spike
  - Spike Agent
  - Claude Model
  - Look Up Order
  - Probe Agent Output
已写入 <临时目录>/samples/b_sanitize/b5_name_empty.r1.out.json
退出码 0

  输出里的 dataTableId：{"__rl": true, "mode": "name", "value": ""}

---- b5_name_empty：mode 是 name，value 为空
[改后]
$ python3 scripts/sanitize_export.py <临时目录>/samples/b_sanitize/b5_name_empty.raw.json <临时目录>/samples/b_sanitize/b5_name_empty.new.out.json --ids <临时目录>/samples/ids.json
引用无法脱敏，未写文件：节点 Look Up Order：dataTableId 的形状不对（value 是空的），值也不是白名单里登记的表 ID，没法改成按表名引用
退出码 2

  输出里的 dataTableId：（没写文件）

---- b5_name_blank：mode 是 name，value 只有空格
[改前 r1]
$ python3 <临时目录>/old/sanitize_export_r1.py <临时目录>/samples/b_sanitize/b5_name_blank.raw.json <临时目录>/samples/b_sanitize/b5_name_blank.r1.out.json --ids <临时目录>/samples/ids.json
节点数：原始 5，脱敏后 5
节点名一致：是
  - Start Spike
  - Spike Agent
  - Claude Model
  - Look Up Order
  - Probe Agent Output
已写入 <临时目录>/samples/b_sanitize/b5_name_blank.r1.out.json
退出码 0

  输出里的 dataTableId：{"__rl": true, "mode": "name", "value": "   "}

---- b5_name_blank：mode 是 name，value 只有空格
[改后]
$ python3 scripts/sanitize_export.py <临时目录>/samples/b_sanitize/b5_name_blank.raw.json <临时目录>/samples/b_sanitize/b5_name_blank.new.out.json --ids <临时目录>/samples/ids.json
引用无法脱敏，未写文件：节点 Look Up Order：dataTableId 的形状不对（value 是空的），值也不是白名单里登记的表 ID，没法改成按表名引用
退出码 2

  输出里的 dataTableId：（没写文件）

---- b6_name_unreg_id：mode 是 name，value 是未登记的合成表 ID
[改前 r1]
$ python3 <临时目录>/old/sanitize_export_r1.py <临时目录>/samples/b_sanitize/b6_name_unreg_id.raw.json <临时目录>/samples/b_sanitize/b6_name_unreg_id.r1.out.json --ids <临时目录>/samples/ids.json
节点数：原始 5，脱敏后 5
节点名一致：是
  - Start Spike
  - Spike Agent
  - Claude Model
  - Look Up Order
  - Probe Agent Output
已写入 <临时目录>/samples/b_sanitize/b6_name_unreg_id.r1.out.json
退出码 0

  输出里的 dataTableId：{"__rl": true, "mode": "name", "value": "<合成ID:未登记>"}

---- b6_name_unreg_id：mode 是 name，value 是未登记的合成表 ID
[改后]
$ python3 scripts/sanitize_export.py <临时目录>/samples/b_sanitize/b6_name_unreg_id.raw.json <临时目录>/samples/b_sanitize/b6_name_unreg_id.new.out.json --ids <临时目录>/samples/ids.json
引用无法脱敏，未写文件：节点 Look Up Order：dataTableId 的形状不对（value 看起来是 n8n 的 ID，不是表名），值也不是白名单里登记的表 ID，没法改成按表名引用
退出码 2

  输出里的 dataTableId：（没写文件）

---- b7_name_reg_id：mode 是 name，value 是登记过的合成表 ID
[改前 r1]
$ python3 <临时目录>/old/sanitize_export_r1.py <临时目录>/samples/b_sanitize/b7_name_reg_id.raw.json <临时目录>/samples/b_sanitize/b7_name_reg_id.r1.out.json --ids <临时目录>/samples/ids.json
脱敏后仍有残留，未写文件：1 处（内容不打印）
退出码 2

  输出里的 dataTableId：（没写文件）

---- b7_name_reg_id：mode 是 name，value 是登记过的合成表 ID
[改后]
$ python3 scripts/sanitize_export.py <临时目录>/samples/b_sanitize/b7_name_reg_id.raw.json <临时目录>/samples/b_sanitize/b7_name_reg_id.new.out.json --ids <临时目录>/samples/ids.json
节点数：原始 5，脱敏后 5
节点名一致：是
  - Start Spike
  - Spike Agent
  - Claude Model
  - Look Up Order
  - Probe Agent Output
已写入 <临时目录>/samples/b_sanitize/b7_name_reg_id.new.out.json
退出码 0

  输出里的 dataTableId：{"__rl": true, "mode": "name", "value": "demo_spike"}

---- b8_eq_reg："=ID"（不带 {{ }} 的表达式，登记过的 ID）
[改前 r1]
$ python3 <临时目录>/old/sanitize_export_r1.py <临时目录>/samples/b_sanitize/b8_eq_reg.raw.json <临时目录>/samples/b_sanitize/b8_eq_reg.r1.out.json --ids <临时目录>/samples/ids.json
脱敏后仍有残留，未写文件：1 处（内容不打印）
退出码 2

  输出里的 dataTableId：（没写文件）

---- b8_eq_reg："=ID"（不带 {{ }} 的表达式，登记过的 ID）
[改后]
$ python3 scripts/sanitize_export.py <临时目录>/samples/b_sanitize/b8_eq_reg.raw.json <临时目录>/samples/b_sanitize/b8_eq_reg.new.out.json --ids <临时目录>/samples/ids.json
节点数：原始 5，脱敏后 5
节点名一致：是
  - Start Spike
  - Spike Agent
  - Claude Model
  - Look Up Order
  - Probe Agent Output
已写入 <临时目录>/samples/b_sanitize/b8_eq_reg.new.out.json
退出码 0

  输出里的 dataTableId：{"__rl": true, "mode": "name", "value": "demo_spike"}

---- b9_no_rl：对象没有 __rl
[改前 r1]
$ python3 <临时目录>/old/sanitize_export_r1.py <临时目录>/samples/b_sanitize/b9_no_rl.raw.json <临时目录>/samples/b_sanitize/b9_no_rl.r1.out.json --ids <临时目录>/samples/ids.json
节点数：原始 5，脱敏后 5
节点名一致：是
  - Start Spike
  - Spike Agent
  - Claude Model
  - Look Up Order
  - Probe Agent Output
已写入 <临时目录>/samples/b_sanitize/b9_no_rl.r1.out.json
退出码 0

  输出里的 dataTableId：{"mode": "name", "value": "demo_spike"}

---- b9_no_rl：对象没有 __rl
[改后]
$ python3 scripts/sanitize_export.py <临时目录>/samples/b_sanitize/b9_no_rl.raw.json <临时目录>/samples/b_sanitize/b9_no_rl.new.out.json --ids <临时目录>/samples/ids.json
引用无法脱敏，未写文件：节点 Look Up Order：dataTableId 的形状不对（__rl 不是 true），值也不是白名单里登记的表 ID，没法改成按表名引用
退出码 2

  输出里的 dataTableId：（没写文件）

---- b10_list_reg：对照：按下拉值引用登记过的合成表 ID（第 1 轮已支持改写）
[改前 r1]
$ python3 <临时目录>/old/sanitize_export_r1.py <临时目录>/samples/b_sanitize/b10_list_reg.raw.json <临时目录>/samples/b_sanitize/b10_list_reg.r1.out.json --ids <临时目录>/samples/ids.json
节点数：原始 5，脱敏后 5
节点名一致：是
  - Start Spike
  - Spike Agent
  - Claude Model
  - Look Up Order
  - Probe Agent Output
已写入 <临时目录>/samples/b_sanitize/b10_list_reg.r1.out.json
退出码 0

  输出里的 dataTableId：{"__rl": true, "mode": "name", "value": "demo_spike"}

---- b10_list_reg：对照：按下拉值引用登记过的合成表 ID（第 1 轮已支持改写）
[改后]
$ python3 scripts/sanitize_export.py <临时目录>/samples/b_sanitize/b10_list_reg.raw.json <临时目录>/samples/b_sanitize/b10_list_reg.new.out.json --ids <临时目录>/samples/ids.json
节点数：原始 5，脱敏后 5
节点名一致：是
  - Start Spike
  - Spike Agent
  - Claude Model
  - Look Up Order
  - Probe Agent Output
已写入 <临时目录>/samples/b_sanitize/b10_list_reg.new.out.json
退出码 0

  输出里的 dataTableId：{"__rl": true, "mode": "name", "value": "demo_spike"}

---- b11_list_unreg：回归（第 1 轮第 5 条）：按下拉值引用未登记的合成表 ID
[改前 r1]
$ python3 <临时目录>/old/sanitize_export_r1.py <临时目录>/samples/b_sanitize/b11_list_unreg.raw.json <临时目录>/samples/b_sanitize/b11_list_unreg.r1.out.json --ids <临时目录>/samples/ids.json
引用无法脱敏，未写文件：节点 Look Up Order：dataTableId 是按 list 引用的，值不在白名单里，没法改成按名字引用
退出码 2

  输出里的 dataTableId：（没写文件）

---- b11_list_unreg：回归（第 1 轮第 5 条）：按下拉值引用未登记的合成表 ID
[改后]
$ python3 scripts/sanitize_export.py <临时目录>/samples/b_sanitize/b11_list_unreg.raw.json <临时目录>/samples/b_sanitize/b11_list_unreg.new.out.json --ids <临时目录>/samples/ids.json
引用无法脱敏，未写文件：节点 Look Up Order：dataTableId 的形状不对（mode 不是 name（是 list）），值也不是白名单里登记的表 ID，没法改成按表名引用
退出码 2

  输出里的 dataTableId：（没写文件）

---- b12_null：值是 null
[改前 r1]
$ python3 <临时目录>/old/sanitize_export_r1.py <临时目录>/samples/b_sanitize/b12_null.raw.json <临时目录>/samples/b_sanitize/b12_null.r1.out.json --ids <临时目录>/samples/ids.json
节点数：原始 5，脱敏后 5
节点名一致：是
  - Start Spike
  - Spike Agent
  - Claude Model
  - Look Up Order
  - Probe Agent Output
已写入 <临时目录>/samples/b_sanitize/b12_null.r1.out.json
退出码 0

  输出里的 dataTableId：null

---- b12_null：值是 null
[改后]
$ python3 scripts/sanitize_export.py <临时目录>/samples/b_sanitize/b12_null.raw.json <临时目录>/samples/b_sanitize/b12_null.new.out.json --ids <临时目录>/samples/ids.json
引用无法脱敏，未写文件：节点 Look Up Order：dataTableId 的形状不对（不是对象，是空值（null）），值也不是白名单里登记的表 ID，没法改成按表名引用
退出码 2

  输出里的 dataTableId：（没写文件）

==== K 红线自检：workflows/ 下数据表引用的各种形状（每个文件一种，都已 git add） ====
[改前 r1，提交前模式]
$ python3 <临时目录>/old/check_redlines_r1.py <临时目录>/samples/k_check --ids <临时目录>/samples/ids.json
FAIL R2 index:workflows/b10_list_reg.json:72 出现白名单里的 n8n ID（长度 16）
FAIL R2 index:workflows/b10_list_reg.json:57 节点 Look Up Order：dataTableId 不是按名字引用（mode=list，parameters/dataTableId）
FAIL R2 index:workflows/b11_list_unreg.json:57 节点 Look Up Order：dataTableId 不是按名字引用（mode=list，parameters/dataTableId）
FAIL R2 index:workflows/b1_expr_reg.json:69 出现白名单里的 n8n ID（长度 16）
FAIL R2 index:workflows/b2_number_reg.json:69 出现白名单里的 n8n ID（长度 6）
FAIL R2 index:workflows/b3_bare_name.json:57 节点 Look Up Order：dataTableId 是裸字符串，像 ID（parameters/dataTableId）
FAIL R2 index:workflows/b3_bare_reg.json:69 出现白名单里的 n8n ID（长度 16）
FAIL R2 index:workflows/b3_bare_reg.json:57 节点 Look Up Order：dataTableId 是裸字符串，像 ID（parameters/dataTableId）
FAIL R2 index:workflows/b3_bare_unreg.json:57 节点 Look Up Order：dataTableId 是裸字符串，像 ID（parameters/dataTableId）
FAIL R2 index:workflows/b7_name_reg_id.json:72 出现白名单里的 n8n ID（长度 16）
FAIL R2 index:workflows/b8_eq_reg.json:69 出现白名单里的 n8n ID（长度 16）
模式：提交前（暂存区 + 未暂存改动 + 未跟踪新文件）
检查了 20 份文件内容（其中工作流 19 份）、1 条提交说明，白名单 ID 5 个，违规 11 条
结论：不通过
退出码 1

[改后，提交前模式]
$ python3 scripts/check_redlines.py <临时目录>/samples/k_check --ids <临时目录>/samples/ids.json
FAIL R2 index:workflows/b10_list_reg.json:72 出现白名单里的 n8n ID（长度 16）
FAIL R2 index:workflows/b10_list_reg.json:57 节点 Look Up Order：表引用只认 {__rl: true, mode: name, value: 表名}：多了字段 cachedResultName（parameters/dataTableId）
FAIL R2 index:workflows/b11_list_unreg.json:72 出现像 n8n ID 的 16 位字母数字（同时含数字、大写、小写；不在白名单里也拦）
FAIL R2 index:workflows/b11_list_unreg.json:57 节点 Look Up Order：表引用只认 {__rl: true, mode: name, value: 表名}：mode 不是 name（是 list）（parameters/dataTableId）
FAIL R2 index:workflows/b12_null.json:57 节点 Look Up Order：表引用只认 {__rl: true, mode: name, value: 表名}：不是对象，是空值（null）（parameters/dataTableId）
FAIL R2 index:workflows/b13_missing.json:57 节点 Look Up Order：数据表节点没有 dataTableId（表引用只认 {__rl: true, mode: name, value: 表名}）
FAIL R2 index:workflows/b14_nested_options.json:87 出现像 n8n ID 的 16 位字母数字（同时含数字、大写、小写；不在白名单里也拦）
FAIL R2 index:workflows/b14_nested_options.json:57 节点 Look Up Order：表引用只认 {__rl: true, mode: name, value: 表名}：不是对象，是表达式（parameters/options/dataTableId）
FAIL R2 index:workflows/b1_expr_reg.json:69 出现白名单里的 n8n ID（长度 16）
FAIL R2 index:workflows/b1_expr_reg.json:57 节点 Look Up Order：表引用只认 {__rl: true, mode: name, value: 表名}：不是对象，是表达式（parameters/dataTableId）
FAIL R2 index:workflows/b1_expr_unreg.json:69 出现像 n8n ID 的 16 位字母数字（同时含数字、大写、小写；不在白名单里也拦）
FAIL R2 index:workflows/b1_expr_unreg.json:57 节点 Look Up Order：表引用只认 {__rl: true, mode: name, value: 表名}：不是对象，是表达式（parameters/dataTableId）
FAIL R2 index:workflows/b2_number_reg.json:69 出现白名单里的 n8n ID（长度 6）
FAIL R2 index:workflows/b2_number_reg.json:57 节点 Look Up Order：表引用只认 {__rl: true, mode: name, value: 表名}：不是对象，是数字（parameters/dataTableId）
FAIL R2 index:workflows/b2_number_unreg.json:57 节点 Look Up Order：表引用只认 {__rl: true, mode: name, value: 表名}：不是对象，是数字（parameters/dataTableId）
FAIL R2 index:workflows/b3_bare_name.json:57 节点 Look Up Order：表引用只认 {__rl: true, mode: name, value: 表名}：不是对象，是裸字符串（parameters/dataTableId）
FAIL R2 index:workflows/b3_bare_reg.json:69 出现白名单里的 n8n ID（长度 16）
FAIL R2 index:workflows/b3_bare_reg.json:57 节点 Look Up Order：表引用只认 {__rl: true, mode: name, value: 表名}：不是对象，是裸字符串（parameters/dataTableId）
FAIL R2 index:workflows/b3_bare_unreg.json:69 出现像 n8n ID 的 16 位字母数字（同时含数字、大写、小写；不在白名单里也拦）
FAIL R2 index:workflows/b3_bare_unreg.json:57 节点 Look Up Order：表引用只认 {__rl: true, mode: name, value: 表名}：不是对象，是裸字符串（parameters/dataTableId）
FAIL R2 index:workflows/b4_name_expr.json:72 出现像 n8n ID 的 16 位字母数字（同时含数字、大写、小写；不在白名单里也拦）
FAIL R2 index:workflows/b4_name_expr.json:57 节点 Look Up Order：表引用只认 {__rl: true, mode: name, value: 表名}：value 是表达式（parameters/dataTableId）
FAIL R2 index:workflows/b5_name_blank.json:57 节点 Look Up Order：表引用只认 {__rl: true, mode: name, value: 表名}：value 是空的（parameters/dataTableId）
FAIL R2 index:workflows/b5_name_empty.json:57 节点 Look Up Order：表引用只认 {__rl: true, mode: name, value: 表名}：value 是空的（parameters/dataTableId）
FAIL R2 index:workflows/b6_name_unreg_id.json:72 出现像 n8n ID 的 16 位字母数字（同时含数字、大写、小写；不在白名单里也拦）
FAIL R2 index:workflows/b6_name_unreg_id.json:57 节点 Look Up Order：表引用只认 {__rl: true, mode: name, value: 表名}：value 看起来是 n8n 的 ID，不是表名（parameters/dataTableId）
FAIL R2 index:workflows/b7_name_reg_id.json:72 出现白名单里的 n8n ID（长度 16）
FAIL R2 index:workflows/b7_name_reg_id.json:57 节点 Look Up Order：表引用只认 {__rl: true, mode: name, value: 表名}：value 看起来是 n8n 的 ID，不是表名（parameters/dataTableId）
FAIL R2 index:workflows/b8_eq_reg.json:69 出现白名单里的 n8n ID（长度 16）
FAIL R2 index:workflows/b8_eq_reg.json:57 节点 Look Up Order：表引用只认 {__rl: true, mode: name, value: 表名}：不是对象，是表达式（parameters/dataTableId）
FAIL R2 index:workflows/b9_no_rl.json:57 节点 Look Up Order：表引用只认 {__rl: true, mode: name, value: 表名}：__rl 不是 true（parameters/dataTableId）
模式：提交前（暂存区 + 未暂存改动 + 未跟踪新文件 + HEAD 全部提交的说明和作者行）
检查了 20 份文件内容（其中含工作流的 19 份）、20 个路径名、1 个提交的说明和作者行，白名单 ID 5 个，违规 31 条
结论：不通过
退出码 1

==== C 红线自检：其他按形状放行的地方（每个文件一种，都已 git add） ====
[改前 r1，提交前模式]
$ python3 <临时目录>/old/check_redlines_r1.py <临时目录>/samples/c_check --ids <临时目录>/samples/ids.json
FAIL R2 index:workflows/c1a_cred_bare.json:37 节点 Claude Model 的凭证 anthropicApi 是裸字符串，像 ID
模式：提交前（暂存区 + 未暂存改动 + 未跟踪新文件）
检查了 23 份文件内容（其中工作流 22 份）、1 条提交说明，白名单 ID 5 个，违规 1 条
结论：不通过
退出码 1

[改后，提交前模式]
$ python3 scripts/check_redlines.py <临时目录>/samples/c_check --ids <临时目录>/samples/ids.json
FAIL R2 index:workflows/c10_conn_ghost.json:104 连线 Spike Agent 里有一条不是 {node: 文件里的节点名, type, index}
FAIL R2 index:workflows/c11_unknown_rl.json:105 节点 Set Ref：不认识的资源定位器 someRef（只认 dataTableId、model；先确认它不指向实例里的对象再加进 RL_KEYS）（parameters/someRef）
FAIL R2 index:workflows/c12_model_rl_id.json:48 出现像 n8n ID 的 16 位字母数字（同时含数字、大写、小写；不在白名单里也拦）
FAIL R2 index:workflows/c12_model_rl_id.json:37 节点 Claude Model：模型选择器只认 {__rl: true, mode: list/id, value: 模型名}：value 看起来是 n8n 的 ID，不是模型名（parameters/model）
FAIL R2 index:workflows/c13_free_text_id.json:29 出现像 n8n ID 的 16 位字母数字（同时含数字、大写、小写；不在白名单里也拦）
FAIL R2 index:workflows/c1a_cred_bare.json:55 出现像 n8n ID 的 16 位字母数字（同时含数字、大写、小写；不在白名单里也拦）
FAIL R2 index:workflows/c1a_cred_bare.json:37 节点 Claude Model：凭证 anthropicApi 只认 {"name": 凭证名}（不能带 id、不能是裸值、凭证名不能像 ID）
FAIL R2 index:workflows/c1b_cred_upper_id.json:56 出现像 n8n ID 的 16 位字母数字（同时含数字、大写、小写；不在白名单里也拦）
FAIL R2 index:workflows/c1b_cred_upper_id.json:37 节点 Claude Model：凭证 anthropicApi 只认 {"name": 凭证名}（不能带 id、不能是裸值、凭证名不能像 ID）
FAIL R2 index:workflows/c1c_cred_list.json:56 出现像 n8n ID 的 16 位字母数字（同时含数字、大写、小写；不在白名单里也拦）
FAIL R2 index:workflows/c1c_cred_list.json:37 节点 Claude Model：credentials 不是对象，是列表
FAIL R2 index:workflows/c1d_cred_name_is_id.json:56 出现像 n8n ID 的 16 位字母数字（同时含数字、大写、小写；不在白名单里也拦）
FAIL R2 index:workflows/c1d_cred_name_is_id.json:37 节点 Claude Model：凭证 anthropicApi 只认 {"name": 凭证名}（不能带 id、不能是裸值、凭证名不能像 ID）
FAIL R2 index:workflows/c2a_subwf_expr.json:113 出现像 n8n ID 的 16 位字母数字（同时含数字、大写、小写；不在白名单里也拦）
FAIL R2 index:workflows/c2a_subwf_expr.json:105 节点 Run Sub：不允许的字段 workflowId：子工作流引用（plan.md 1.3：本作品不用子工作流）（parameters/workflowId）
FAIL R4 index:workflows/c2a_subwf_expr.json:105 节点类型不在允许名单里：Run Sub（n8n-nodes-base.executeWorkflow）（确认它不能对外发消息后再加进 ALLOWED_NODE_TYPES）
FAIL R2 index:workflows/c2b_workflowid_number.json:105 节点 Set Stuff：不允许的字段 workflowId：子工作流引用（plan.md 1.3：本作品不用子工作流）（parameters/options/workflowId）
FAIL R2 index:workflows/c3_tags.json:157 出现像 n8n ID 的 16 位字母数字（同时含数字、大写、小写；不在白名单里也拦）
FAIL R2 index:workflows/c3_tags.json:155 顶层有不认的字段 tags（只认 active、connections、description、name、nodes、pinData、settings）
FAIL R2 index:workflows/c4_node_id.json:36 出现像 n8n ID 的 16 位字母数字（同时含数字、大写、小写；不在白名单里也拦）
FAIL R2 index:workflows/c4_node_id.json:37 节点 Claude Model：节点 id 不是脱敏脚本按节点名算出的值（没走脱敏，或 id 里放了别的东西）
FAIL R2 index:workflows/c5a_unknown_node_key.json:54 出现像 n8n ID 的 16 位字母数字（同时含数字、大写、小写；不在白名单里也拦）
FAIL R2 index:workflows/c5a_unknown_node_key.json:37 节点 Claude Model：不认的节点字段 credentialsRef
FAIL R2 index:workflows/c5b_pindata.json:158 出现像 n8n ID 的 16 位字母数字（同时含数字、大写、小写；不在白名单里也拦）
FAIL R2 index:workflows/c5b_pindata.json:154 pinData 不是空对象（固定数据里可能带执行记录的内容）
FAIL R2 index:workflows/c5c_settings_unknown.json:152 出现像 n8n ID 的 16 位字母数字（同时含数字、大写、小写；不在白名单里也拦）
FAIL R2 index:workflows/c5c_settings_unknown.json:150 settings 里有不认的字段 someWorkflowRef
FAIL R4 index:workflows/c6_active_string.json:153 active 不是 false（是裸字符串）
FAIL R4 index:workflows/c7a_type_ftp.json:105 节点类型不在允许名单里：Upload（n8n-nodes-base.ftp）（确认它不能对外发消息后再加进 ALLOWED_NODE_TYPES）
FAIL R4 index:workflows/c7b_type_community.json:105 节点类型不在允许名单里：Pigeon（n8n-nodes-pigeon.pigeonSend）（确认它不能对外发消息后再加进 ALLOWED_NODE_TYPES）
FAIL R4 index:workflows/c7c_type_lookalike.json:105 节点类型不在允许名单里：Fake Code（n8n-nodes-evil.code）（确认它不能对外发消息后再加进 ALLOWED_NODE_TYPES）
FAIL R4 index:workflows/c8_code_http.json:90 Code 节点 Probe Agent Output 的代码里有对外请求的写法：helpers
FAIL R4 index:workflows/c8b_code_helpers_concat.json:90 Code 节点 Probe Agent Output 的代码里有对外请求的写法：helpers
FAIL R2 index:workflows/c9_webhook_path.json:105 节点 Review Form：webhook 路径是 UUID（就是自动生成的 webhookId），在 n8n 里改成可读的路径（parameters/path）
模式：提交前（暂存区 + 未暂存改动 + 未跟踪新文件 + HEAD 全部提交的说明和作者行）
检查了 23 份文件内容（其中含工作流的 22 份）、23 个路径名、1 个提交的说明和作者行，白名单 ID 5 个，违规 34 条
结论：不通过
退出码 1

==== C' 脱敏脚本：凭证和子工作流引用的形状 ====
---- c1a_cred_bare：凭证是裸字符串（未登记的合成凭证 ID）
[改前 r1]
$ python3 <临时目录>/old/sanitize_export_r1.py <临时目录>/samples/c_sanitize/c1a_cred_bare.raw.json <临时目录>/samples/c_sanitize/c1a_cred_bare.r1.out.json --ids <临时目录>/samples/ids.json
节点数：原始 5，脱敏后 5
节点名一致：是
  - Start Spike
  - Spike Agent
  - Claude Model
  - Look Up Order
  - Probe Agent Output
已写入 <临时目录>/samples/c_sanitize/c1a_cred_bare.r1.out.json
退出码 0

  输出文件：写了；合成 ID 留在输出里：是

---- c1a_cred_bare：凭证是裸字符串（未登记的合成凭证 ID）
[改后]
$ python3 scripts/sanitize_export.py <临时目录>/samples/c_sanitize/c1a_cred_bare.raw.json <临时目录>/samples/c_sanitize/c1a_cred_bare.new.out.json --ids <临时目录>/samples/ids.json
引用无法脱敏，未写文件：节点 Claude Model：凭证 anthropicApi 没有凭证名（是裸字符串），只能是 {"name": 凭证名, ...}
退出码 2

  输出文件：没写；合成 ID 留在输出里：否

---- c1c_cred_list：credentials 是列表
[改前 r1]
$ python3 <临时目录>/old/sanitize_export_r1.py <临时目录>/samples/c_sanitize/c1c_cred_list.raw.json <临时目录>/samples/c_sanitize/c1c_cred_list.r1.out.json --ids <临时目录>/samples/ids.json
节点数：原始 5，脱敏后 5
节点名一致：是
  - Start Spike
  - Spike Agent
  - Claude Model
  - Look Up Order
  - Probe Agent Output
已写入 <临时目录>/samples/c_sanitize/c1c_cred_list.r1.out.json
退出码 0

  输出文件：写了；合成 ID 留在输出里：是

---- c1c_cred_list：credentials 是列表
[改后]
$ python3 scripts/sanitize_export.py <临时目录>/samples/c_sanitize/c1c_cred_list.raw.json <临时目录>/samples/c_sanitize/c1c_cred_list.new.out.json --ids <临时目录>/samples/ids.json
引用无法脱敏，未写文件：节点 Claude Model：credentials 不是对象，是列表
退出码 2

  输出文件：没写；合成 ID 留在输出里：否

---- c2a_subwf_expr：子工作流节点，workflowId 是写死合成 ID 的表达式
[改前 r1]
$ python3 <临时目录>/old/sanitize_export_r1.py <临时目录>/samples/c_sanitize/c2a_subwf_expr.raw.json <临时目录>/samples/c_sanitize/c2a_subwf_expr.r1.out.json --ids <临时目录>/samples/ids.json
节点数：原始 6，脱敏后 6
节点名一致：是
  - Start Spike
  - Spike Agent
  - Claude Model
  - Look Up Order
  - Probe Agent Output
  - Run Sub
已写入 <临时目录>/samples/c_sanitize/c2a_subwf_expr.r1.out.json
退出码 0

  输出文件：写了；合成 ID 留在输出里：是

---- c2a_subwf_expr：子工作流节点，workflowId 是写死合成 ID 的表达式
[改后]
$ python3 scripts/sanitize_export.py <临时目录>/samples/c_sanitize/c2a_subwf_expr.raw.json <临时目录>/samples/c_sanitize/c2a_subwf_expr.new.out.json --ids <临时目录>/samples/ids.json
引用无法脱敏，未写文件：节点 Run Sub：不允许的字段 workflowId（子工作流引用（plan.md 1.3：本作品不用子工作流））
退出码 2

  输出文件：没写；合成 ID 留在输出里：否

---- c9_webhook_path：表单触发节点的路径是 UUID（webhookId 去掉了，路径里还是它）
[改前 r1]
$ python3 <临时目录>/old/sanitize_export_r1.py <临时目录>/samples/c_sanitize/c9_webhook_path.raw.json <临时目录>/samples/c_sanitize/c9_webhook_path.r1.out.json --ids <临时目录>/samples/ids.json
节点数：原始 6，脱敏后 6
节点名一致：是
  - Start Spike
  - Spike Agent
  - Claude Model
  - Look Up Order
  - Probe Agent Output
  - Review Form
已写入 <临时目录>/samples/c_sanitize/c9_webhook_path.r1.out.json
退出码 0

  输出文件：写了；合成 ID 留在输出里：否

---- c9_webhook_path：表单触发节点的路径是 UUID（webhookId 去掉了，路径里还是它）
[改后]
$ python3 scripts/sanitize_export.py <临时目录>/samples/c_sanitize/c9_webhook_path.raw.json <临时目录>/samples/c_sanitize/c9_webhook_path.new.out.json --ids <临时目录>/samples/ids.json
脱敏结果的形状不对，未写文件：
  R2 节点 Review Form：webhook 路径是 UUID（就是自动生成的 webhookId），在 n8n 里改成可读的路径（parameters/path）
退出码 2

  输出文件：没写；合成 ID 留在输出里：否

---- c11_unknown_rl：名单外参数名上的资源定位器（值不像 ID）
[改前 r1]
$ python3 <临时目录>/old/sanitize_export_r1.py <临时目录>/samples/c_sanitize/c11_unknown_rl.raw.json <临时目录>/samples/c_sanitize/c11_unknown_rl.r1.out.json --ids <临时目录>/samples/ids.json
节点数：原始 6，脱敏后 6
节点名一致：是
  - Start Spike
  - Spike Agent
  - Claude Model
  - Look Up Order
  - Probe Agent Output
  - Set Ref
已写入 <临时目录>/samples/c_sanitize/c11_unknown_rl.r1.out.json
退出码 0

  输出文件：写了；合成 ID 留在输出里：否

---- c11_unknown_rl：名单外参数名上的资源定位器（值不像 ID）
[改后]
$ python3 scripts/sanitize_export.py <临时目录>/samples/c_sanitize/c11_unknown_rl.raw.json <临时目录>/samples/c_sanitize/c11_unknown_rl.new.out.json --ids <临时目录>/samples/ids.json
脱敏结果的形状不对，未写文件：
  R2 节点 Set Ref：不认识的资源定位器 someRef（只认 dataTableId、model；先确认它不指向实例里的对象再加进 RL_KEYS）（parameters/someRef）
退出码 2

  输出文件：没写；合成 ID 留在输出里：否

---- c13_free_text_id：提示词里写了一个不在白名单里的、像 n8n ID 的串
[改前 r1]
$ python3 <临时目录>/old/sanitize_export_r1.py <临时目录>/samples/c_sanitize/c13_free_text_id.raw.json <临时目录>/samples/c_sanitize/c13_free_text_id.r1.out.json --ids <临时目录>/samples/ids.json
节点数：原始 5，脱敏后 5
节点名一致：是
  - Start Spike
  - Spike Agent
  - Claude Model
  - Look Up Order
  - Probe Agent Output
已写入 <临时目录>/samples/c_sanitize/c13_free_text_id.r1.out.json
退出码 0

  输出文件：写了；合成 ID 留在输出里：是

---- c13_free_text_id：提示词里写了一个不在白名单里的、像 n8n ID 的串
[改后]
$ python3 scripts/sanitize_export.py <临时目录>/samples/c_sanitize/c13_free_text_id.raw.json <临时目录>/samples/c_sanitize/c13_free_text_id.new.out.json --ids <临时目录>/samples/ids.json
脱敏后仍有残留，未写文件：白名单 ID 或主机名 0 处，像 n8n ID 的 16 位字母数字 1 个（内容不打印）
退出码 2

  输出文件：没写；合成 ID 留在输出里：否
```

## 6. 还堵不住的情况（照实写）

1. **编码过或拆开的值**：base64、十六进制、压缩（zip、gzip、PNG 里压缩的文字块）、加密、倒序、拆成几段拼接（代码里 `'ab' + 'cd'`）、跨行拆开、用外形相似的其他文字（比如西里尔字母）替换，都查不出来。能查的只有第 2 节列的几种视图。
2. **不在白名单里的 ID**：结构化字段（第 3 节 1–11 条）不管值是什么都按形状拦；自由文本（节点名、备注、提示词、代码、证据文档）里只能靠"像 ID"的启发式，约 6% 的随机 ID（比如恰好不含数字的）查不出来。纯数字的执行 ID、UUID 形状的版本号和 webhook ID，只在 `executionId`、`versionId`、`webhookId`、`path` 这些字段上拦；藏在别的字段里的 UUID 分不出来是不是实例的（Set、If 节点条件里本来就有界面生成的随机 UUID）。
3. **Code 节点对外请求**只按关键字查，故意绕开关键字的写法查不出来。
4. **Markdown 里贴的工作流 JSON** 不会按工作流查节点（只查文本规则）；只有整份能解析成 JSON 的内容才查节点。
5. **提交头和提交说明不查邮箱域名（R1）**：署名行是 Anthropic 的 noreply 邮箱，作者邮箱是用户本人的邮箱。公开前要不要处理，留给 S6 由用户定。
6. **范围模式只查给定范围**：范围外的分支、标签、git notes 不查；推送前要对所有要推的引用跑（比如 `--range=--all`）。和 main 里已有内容完全相同的 blob 不算新对象。
7. **表名只查形状**，不查是不是本作品的表（红线第 3 条不在机器检查范围里；可以加"表名必须以 `demo_` 开头"，要监工定）。
8. **允许名单是收紧的**：节点类型、节点字段、settings 字段、资源定位器参数名都是"没列到就报错"。后面阶段用到新的节点或字段会先被拦下，要执行者确认后加进名单（这是有意的：宁可多拦）。
9. **"像 ID"的启发式会误报**：以后的文档或提示词里如果有正常的 16 位字母数字串（同时含数字、大小写），会被拦，要换个写法。
10. 脚本不是 git 钩子，要手动跑（acceptance.md 第 8 点）。
