# S0 脚本自测输出（第 3 轮返工后）

> **第 3 轮返工**由又一个新起的执行者做（Opus 5.5，推理强度 max）。没有动 n8n。本轮的改动、新样本、第 1、2 轮样本的重跑对照和原样输出都在**第 7 节**。第 1 节换成了本轮提交前的四样检查；第 2、3 节在受影响的地方加了"第 3 轮"的说明；第 4、5 节是第 2 轮的记录，原样保留；第 6 节按现状更新。
> 第 3 轮的"改前 r2"是提交 856167a 里的两个脚本（第 2 轮返工后的版本，a5dede4 之后没变）。样本照旧放在会话的临时目录里，由临时目录里的生成脚本建出来（不进仓库），值都是合成的。输出里仓库所在的目录写成 `<仓库根目录>`。
> 本文件不写 Anthropic 的 noreply 地址（写了默认模式就会报 R1）：脚本里用 `"@".join(("noreply", "anthropic.com"))` 拼出来，这种写法 `@` 两边不是字母，不会被当成邮箱；第 7 节的输出里写成「Anthropic 的 noreply 地址」。
>
> 以下是第 2 轮写的：
> 本机 Python 3.9.6、git 2.54.0，两个脚本只用标准库。下面的输出都是脚本原样输出；临时目录的路径换成了 `<临时目录>`。
> 第 2 轮返工由新起的执行者做（Opus 5.5，推理强度 xhigh）。没有动 n8n。
> "改前 r1"是提交 c506b0e 里的两个脚本（第 1 轮返工后的版本，到 faa07e0 没变），用来复现审查报告 reviews/S0_r2.md 第 2、3 条说的漏检。"改后"是本次提交的版本。
> 所有样本都放在会话的临时目录里，不在仓库内；样本由临时目录里的一个生成脚本建出来（不进仓库）。样本里的 ID 全是合成的：白名单里"登记过"的和"未登记"的各几个，格式和 n8n 的 ID 一样是 16 位字母数字。**本文件里把它们写成 `<合成表ID·登记>` 这样的占位符**，因为改后的红线自检会把仓库里任何"像 n8n ID 的 16 位字母数字"当成违规（第 3 节第 17 条），合成 ID 原样写进来会让本仓库自检不通过。另有一个登记过的合成数字表 ID `424242`（只在临时白名单里）。（第 3 轮起这条启发式只管 `workflows/*.json` 里的 id 字段，占位符照旧用；第 7 节的合成订单号 `Ord2026121800042` 是故意原样写的，它就是第 3 轮审查第 3 条说的那种合规假订单号。）

## 1. 提交前的四样检查（第 3 轮）

在本文件和其他改动写好、全部 `git add` 之后、提交之前跑的。范围模式这时还不含本次返工的提交（它查的是 s0 分支上已有的提交），本次的内容由默认模式的暂存区检查覆盖；提交后的两种模式的结果在给监工的报告里。退出码是用 shell 的 `$?` 直接取的，没有经过管道。

### 1a 重跑脱敏脚本，确认 `workflows/99_spike.json` 逐字节不变

输出写到会话的临时目录（不覆盖仓库里的文件），再和仓库里的逐字节比较。

命令：`python3 scripts/sanitize_export.py .local/raw/99_spike.get_workflow_details.json <临时目录>/99_spike.rerun.json`

```
节点数：原始 5，脱敏后 5
节点名一致：是
  - Start Spike
  - Spike Agent
  - Claude Model
  - Look Up Order
  - Probe Agent Output
已写入 <临时目录>/99_spike.rerun.json
退出码 0
```

SHA-256（`shasum -a 256`）和逐字节比较（`cmp <临时目录>/99_spike.rerun.json workflows/99_spike.json`）：

```
仓库里的 workflows/99_spike.json（和提交 856167a 里的一样）：6d1ddacf1e17e399fc8791c004cd19ac20a7191ba6785e4b09c85d6966169bc9
重跑之后：                                             6d1ddacf1e17e399fc8791c004cd19ac20a7191ba6785e4b09c85d6966169bc9
cmp 没有输出，退出码 0：逐字节相同
```

### 1b 红线自检：默认模式

命令：`python3 scripts/check_redlines.py .`

```
WARN 27 个历史提交（b20f3ac 及之前）的提交记录里有非示例邮箱：推送前必须处理（DECISIONS D-009）；加 --strict-history 会把它们算作违规
模式：默认（暂存区 + 未暂存改动 + 未跟踪新文件 + HEAD 全部提交的提交记录）
检查了 25 份文件（其中含工作流的 1 份）、29 个提交的提交记录，白名单 ID 4 个，违规 0 条
结论：通过
退出码 0
```

### 1c 红线自检：范围模式

命令：`python3 scripts/check_redlines.py . --range main..HEAD`

```
WARN 16 个历史提交（b20f3ac 及之前）的提交记录里有非示例邮箱：推送前必须处理（DECISIONS D-009）；加 --strict-history 会把它们算作违规
模式：提交范围 main..HEAD（18 个提交，整棵树共 401 个文件条目，同一路径同一内容只查一次；不在任何提交里的文件内容 0 份）
检查了 62 份文件（其中含工作流的 2 份）、18 个提交的提交记录，白名单 ID 4 个，违规 0 条
结论：通过
退出码 0
```

### 1d 红线自检：范围模式加严格开关（推送前的用法；预期报出历史提交）

命令：`python3 scripts/check_redlines.py . --range main..HEAD --strict-history`

预期：s0 上 b20f3ac 及之前的 16 个历史提交，作者行和提交者行都是用户本人的邮箱，每个提交 2 条，共 32 条，退出码 1。实际一致：32 条都是 R1，16 个提交各 2 条（行号 1 是作者行，2 是提交者行），都是同一个域名；这些提交说明末尾的署名行都是放行的那个地址，没有报。下面的输出里把这个域名换成了 `<用户本人邮箱的域名>`，其余原样。

```
FAIL R1 commit:5a1c38d（作者、提交者行）:1 邮箱域名不是 example.com/.org/.net 本身：<用户本人邮箱的域名>
FAIL R1 commit:5a1c38d（作者、提交者行）:2 邮箱域名不是 example.com/.org/.net 本身：<用户本人邮箱的域名>
FAIL R1 commit:1349ad0（作者、提交者行）:1 邮箱域名不是 example.com/.org/.net 本身：<用户本人邮箱的域名>
FAIL R1 commit:1349ad0（作者、提交者行）:2 邮箱域名不是 example.com/.org/.net 本身：<用户本人邮箱的域名>
FAIL R1 commit:520f457（作者、提交者行）:1 邮箱域名不是 example.com/.org/.net 本身：<用户本人邮箱的域名>
FAIL R1 commit:520f457（作者、提交者行）:2 邮箱域名不是 example.com/.org/.net 本身：<用户本人邮箱的域名>
FAIL R1 commit:6ce378d（作者、提交者行）:1 邮箱域名不是 example.com/.org/.net 本身：<用户本人邮箱的域名>
FAIL R1 commit:6ce378d（作者、提交者行）:2 邮箱域名不是 example.com/.org/.net 本身：<用户本人邮箱的域名>
FAIL R1 commit:fda3c73（作者、提交者行）:1 邮箱域名不是 example.com/.org/.net 本身：<用户本人邮箱的域名>
FAIL R1 commit:fda3c73（作者、提交者行）:2 邮箱域名不是 example.com/.org/.net 本身：<用户本人邮箱的域名>
FAIL R1 commit:c506b0e（作者、提交者行）:1 邮箱域名不是 example.com/.org/.net 本身：<用户本人邮箱的域名>
FAIL R1 commit:c506b0e（作者、提交者行）:2 邮箱域名不是 example.com/.org/.net 本身：<用户本人邮箱的域名>
FAIL R1 commit:4182fb2（作者、提交者行）:1 邮箱域名不是 example.com/.org/.net 本身：<用户本人邮箱的域名>
FAIL R1 commit:4182fb2（作者、提交者行）:2 邮箱域名不是 example.com/.org/.net 本身：<用户本人邮箱的域名>
FAIL R1 commit:2b156e7（作者、提交者行）:1 邮箱域名不是 example.com/.org/.net 本身：<用户本人邮箱的域名>
FAIL R1 commit:2b156e7（作者、提交者行）:2 邮箱域名不是 example.com/.org/.net 本身：<用户本人邮箱的域名>
FAIL R1 commit:8b73253（作者、提交者行）:1 邮箱域名不是 example.com/.org/.net 本身：<用户本人邮箱的域名>
FAIL R1 commit:8b73253（作者、提交者行）:2 邮箱域名不是 example.com/.org/.net 本身：<用户本人邮箱的域名>
FAIL R1 commit:faa07e0（作者、提交者行）:1 邮箱域名不是 example.com/.org/.net 本身：<用户本人邮箱的域名>
FAIL R1 commit:faa07e0（作者、提交者行）:2 邮箱域名不是 example.com/.org/.net 本身：<用户本人邮箱的域名>
FAIL R1 commit:a5dede4（作者、提交者行）:1 邮箱域名不是 example.com/.org/.net 本身：<用户本人邮箱的域名>
FAIL R1 commit:a5dede4（作者、提交者行）:2 邮箱域名不是 example.com/.org/.net 本身：<用户本人邮箱的域名>
FAIL R1 commit:1429eb1（作者、提交者行）:1 邮箱域名不是 example.com/.org/.net 本身：<用户本人邮箱的域名>
FAIL R1 commit:1429eb1（作者、提交者行）:2 邮箱域名不是 example.com/.org/.net 本身：<用户本人邮箱的域名>
FAIL R1 commit:a840891（作者、提交者行）:1 邮箱域名不是 example.com/.org/.net 本身：<用户本人邮箱的域名>
FAIL R1 commit:a840891（作者、提交者行）:2 邮箱域名不是 example.com/.org/.net 本身：<用户本人邮箱的域名>
FAIL R1 commit:7e649dc（作者、提交者行）:1 邮箱域名不是 example.com/.org/.net 本身：<用户本人邮箱的域名>
FAIL R1 commit:7e649dc（作者、提交者行）:2 邮箱域名不是 example.com/.org/.net 本身：<用户本人邮箱的域名>
FAIL R1 commit:f4df429（作者、提交者行）:1 邮箱域名不是 example.com/.org/.net 本身：<用户本人邮箱的域名>
FAIL R1 commit:f4df429（作者、提交者行）:2 邮箱域名不是 example.com/.org/.net 本身：<用户本人邮箱的域名>
FAIL R1 commit:b20f3ac（作者、提交者行）:1 邮箱域名不是 example.com/.org/.net 本身：<用户本人邮箱的域名>
FAIL R1 commit:b20f3ac（作者、提交者行）:2 邮箱域名不是 example.com/.org/.net 本身：<用户本人邮箱的域名>
模式：提交范围 main..HEAD（18 个提交，整棵树共 401 个文件条目，同一路径同一内容只查一次；不在任何提交里的文件内容 0 份），--strict-history
检查了 62 份文件（其中含工作流的 2 份）、18 个提交的提交记录，白名单 ID 4 个，违规 32 条
结论：不通过
退出码 1
```

## 2. A：范围模式怎么改的（第 2 轮第 2 条；第 3 轮又换了做法）

**第 3 轮（现在的做法，D-009 定的）**：第 2 轮的"改后"（扫描全部新对象，见下面）已经换掉。现在是：

1. 对范围里的每个提交（`git rev-list --reverse <范围>`，合并提交也算），用 `git ls-tree -r -z --full-tree <提交>` 列出整棵文件树。每个文件条目按它的路径调用 `check_file(位置, 路径, 内容)`。默认模式查暂存区、未暂存改动、未跟踪新文件时调的也是这一个函数，查一个文件的规则只有这一份代码。
2. 是不是"工作流文件"（必须是合法 JSON、顶层要有 nodes 列表、id 字段要过"像 ID"的启发式）只看路径：`workflows/` 下的 `.json`（扩展名不分大小写），两个模式用同一个判断 `is_workflow_path`。另有一条从第 2 轮起就有的规则：任何能解析成 JSON 的内容里，凡是带 nodes 列表的对象都按工作流的规则查（节点类型、形状、Code）。这一条看内容、不看路径，两个模式也一样，和上一句不矛盾。
3. 不按内容去重，不按差异筛选，不跳过范围起点已有的内容。为了快，同一个（内容哈希, 路径）只查一次：内容相同、路径不同的，按新路径再查一遍（第 7 节 N1、N2）。
4. 文件名本身照查。符号链接在树里是一份内容为目标路径的 blob，照查。子模块（gitlink）只查路径名。
5. 所有 git 命令照旧带 `GIT_NO_REPLACE_OBJECTS=1`（A8）。
6. 第 2 轮的做法只留一小段：`git rev-list --objects <范围>` 列出的对象里，不在任何已查提交树里的文件内容（blob），按内容再查一遍，没有路径。这种内容只有标签直接指向文件内容或目录时才有（比如 `--range=--all`），第 7 节 T 样本就是这种：整树检查漏掉、第 2 轮的做法查得到。除此之外没找到别的这类情形：第 2 轮逐个查的目录里的名字，现在作为完整路径的一部分查；提交记录两边都查。
7. 提交记录：范围里的每个提交（默认模式是 HEAD 能到的全部提交）查作者、提交者等头部行和说明，R1、R2 都查，规则见第 7 节。

以下是第 2 轮写的。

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

**两种模式共用的文本规则**：每份内容看几种"视图"——原文；有 NUL 字节时去掉 NUL 后的文本（UTF-16 之类）；能解析成 JSON 时所有键和字符串值解码后的文本（`\u` 转义）；以上各自再做 URL 解码、HTML 实体解码、Unicode NFKC 规范化、去掉零宽字符之后的文本。主机名和白名单 ID 不分大小写。原文里的命中逐行报；其他视图里只报原文里没有的命中，并注明"在哪个视图里才看得出来"。（第 3 轮：这些视图和规则没变，只是从里面去掉了"像 n8n ID"的启发式，见第 3 节第 17 条；提交记录的头部行和说明也用这同一套视图查。）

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
| 13 | Code 节点的代码 | 不查 | 按关键字查对外请求的写法（`helpers`、`fetch`、`httpRequest`、`require`、`eval` 等）。**第 3 轮**：先去掉字符串字面量和注释再找关键字（JS：`//`、`/* */`、单双引号、模板字符串的文字部分，`${...}` 里的是代码要留着；Python：`#`、单双引号、三引号，语言看参数 `language`），见第 7 节 K' 组 |
| 14 | webhook 路径 | 不查：去掉了 `webhookId`，但 `path` 默认就是同一个 UUID | `path`、`webhookSuffix` 是 UUID 就报错，要在 n8n 里改成可读的路径 |
| 15 | 工作流文件的位置和格式 | 只查 `workflows/*.json`（扩展名小写） | 任何能解析成 JSON 的内容（含 UTF-16、带 BOM）里，凡是带 nodes 列表的对象都按工作流查；`workflows/` 下的 `.json` 扩展名不分大小写 |
| 16 | 文本规则 | 主机名区分大小写；`.png` 等扩展名、带 NUL 字节、非 UTF-8 的文件整份跳过；不查路径名、提交作者；不认编码 | 见第 2 节。**第 3 轮**：提交记录（作者、提交者、说明）也查 R1 了，第 2 轮只查 R2，见第 7 节 G 组 |
| 17 | 白名单之外的 ID | 只能靠字段规则 | 字段规则之外，再加一条启发式：任何地方出现单独成词的 16 位字母数字、同时含数字、大写、小写，报 R2。n8n 的随机 ID 约 94% 满足这条；本仓库现有内容和全部历史里没有这种串（加之前扫过一遍）。**第 3 轮收窄**：只查 `workflows/*.json` 里键名是 `id` 或以 `Id` 结尾的字段的值（脱敏的残留检查同样只查这些字段，两个脚本共用 `id_field_tokens`），别处的 16 位假订单号不再误拦，见第 7 节 H 组 |

## 4. 样本一览

（第 2 轮的记录，原样保留。第 3 轮用改后的脚本把这些样本全部重跑了一遍，和第 2 轮版本的对照在第 7 节。）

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

（第 2 轮返工时的原样输出，原样保留。第 3 轮的输出在第 7 节。）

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

## 6. 还堵不住的情况（照实写；第 3 轮按现状更新）

DECISIONS D-009 把这一节列的情况算作"这个脚本不保证的"已知局限。条目编号沿用第 2 轮的，第 11、12 条是第 3 轮加的。

1. **编码过或拆开的值**：base64、十六进制、压缩（zip、gzip、PNG 里压缩的文字块）、加密、倒序、拆成几段拼接（代码里 `'ab' + 'cd'`）、跨行拆开、用外形相似的其他文字（比如西里尔字母）替换，都查不出来。能查的只有第 2 节列的几种视图。
2. **不在白名单里的 ID**：结构化字段（第 3 节 1–11 条）不管值是什么都按形状拦；`workflows/*.json` 里键名是 `id` 或以 `Id` 结尾的字段再用"像 ID"的启发式（约 6% 的随机 ID，比如恰好不含数字的，查不出来）。**第 3 轮起别处一律不用这条启发式**：自由文本（节点名、备注、提示词、代码、证据文档、CSV）和别的字段里误贴的陌生 ID 查不出来；白名单里的 ID 和实例主机名仍然全仓库都查。这是为了不误拦 16 位的假订单号（第 3 轮审查第 3 条）付的代价。纯数字的执行 ID、UUID 形状的版本号和 webhook ID，只在 `executionId`、`versionId`、`webhookId`、`path` 这些字段上拦；藏在别的字段里的 UUID 分不出来是不是实例的（Set、If 节点条件里本来就有界面生成的随机 UUID）。
3. **Code 节点对外请求**只按关键字查，故意绕开关键字的写法查不出来。第 3 轮先去掉字符串和注释再查，随之多了几种查不出来的写法：关键字只出现在字符串里（`this['helpers']['httpRequest'](…)`、Python 的 `__import__('urllib.request')`）；Python f 字符串 `{…}` 里的表达式（整段当字符串去掉了）；JS 的正则字面量里有引号或 `//` 时，扫描会把同一行后面的部分当成字符串或注释（比如 `/"/.test(s); fetch(u)` 这一行的 fetch 会被去掉）。Python 里 `import` 不在行首的写法（比如 `x = 1; import os`）第 2 轮起就查不出来。
4. **Markdown 里贴的工作流 JSON** 不会按工作流查节点（只查文本规则）；只有整份能解析成 JSON 的内容才查节点。
5. **提交记录**：第 2 轮这一条是"提交头和提交说明不查 R1"，**第 3 轮已经查了**（第 7 节 G 组）。现在还剩：
   - 历史提交（脚本常量 `HISTORY_BASELINE`，即 b20f3ac 和它之前的提交）里的非示例邮箱只给一行警告，不影响退出码。推送前要按 D-009 改历史，改完更新或删掉这个常量，再加 `--strict-history` 跑。常量忘了改也不会变松：改历史后新提交都不在旧基线的祖先里，全部按新提交查。
   - 只查邮箱（R1）和白名单 ID、主机名（R2），不查名字本身：作者名写的是真名还是代号，机器分不出来。
   - 署名行的放行只认大小写完全一致的 `Co-Authored-By:` 开头和完全一致的地址；小写 `co-authored-by:` 开头的同一地址会报错（宁可多拦，第 7 节 G5）。
   - 头部行除了 tree、parent 两行哈希都查（包括签名 `gpgsig`、`mergetag`），签名里碰巧有像邮箱的串也会报。现在仓库里没有签名提交。
6. **范围模式只查给定范围**：范围外的分支、标签、git notes 不查；推送前要对所有要推的引用跑（比如 `--range=--all --strict-history`）。第 3 轮起范围里每个提交的整棵树都查，第 2 轮的"和 main 里已有内容完全相同的 blob 不算新对象"不再成立：起点已有的内容换到新路径，按新路径查（N1、N2）。
7. **表名只查形状**，不查是不是本作品的表（红线第 3 条不在机器检查范围里；可以加"表名必须以 `demo_` 开头"，要监工定）。
8. **允许名单是收紧的**：节点类型、节点字段、settings 字段、资源定位器参数名都是"没列到就报错"。后面阶段用到新的节点或字段会先被拦下，要执行者确认后加进名单（这是有意的：宁可多拦）。
9. **"像 ID"的启发式还会误报的地方**：第 3 轮起只剩 `workflows/*.json` 里键名是 `id` 或以 `Id` 结尾的字段（比如节点参数里自己起名叫 `orderId` 的字段放了 16 位的假订单号，第 7 节 H4）。假订单号用带连字符的格式（比如 `SP-1002`）就碰不上。另外第 2 轮的形状规则 `looks_like_n8n_id`（表名、模型值、凭证名不能是"16 位字母数字、含数字或大写"）还在；这三处是结构字段，正常内容碰不上，要不要去掉见 acceptance.md 第 14 点。
10. 脚本不是 git 钩子，要手动跑（acceptance.md 第 8 点）。
11. **标签对象**：附注标签的说明、打标签人的邮箱不查（第 2 轮也不查，第 7 节 T 样本里的 msg-tag）。标签直接指向的文件内容会查（T 样本），但没有路径，只按文本规则查，不按工作流路径的规则查；标签直接指向目录（tree）时，里面文件的内容查、文件名不查。现在仓库没有标签。
12. **git 的特殊情形**：`git replace` 已经挡住（A8）；grafts（`.git/info/grafts`，git 已不推荐）和浅克隆会改变 `rev-list` 看到的历史，脚本没处理。子模块只查路径名，不进子模块查内容。

## 7. 第 3 轮返工（第 3 轮审查第 1–5 条；DECISIONS D-009）

### 7.1 改了什么

**行数**（`wc -l`）：`check_redlines.py` 564 → 551（少 13 行）；`sanitize_export.py` 579 → 590（多 11 行：新增两个脚本共用的 `id_field_tokens`，脱敏的残留检查改用它，再加说明文字）。

**A 范围模式换成整树检查（第 2 条，P1）**：做法见第 2 节开头。代码上删掉了第 2 轮按对象扫描的整段、默认模式和范围模式各自的内容检查和路径检查，合成一个 `check_file`；`run_range` 只剩"每个提交列整棵树、逐个文件调 `check_file`"，外加查"不在任何提交树里的文件内容"的几行（T 样本）。白名单不再自己读一份，直接用 `sanitize_export.load_ids`。

**B 提交记录（第 1 条，P0；D-009 第 5 点）**：
- `check_commit` 读 `git cat-file commit` 的原始内容：头部行去掉 tree、parent 两行哈希，其余的（author、committer，有的话还有 gpgsig、mergetag 等）一组，说明一组，用和文件同一套视图和规则查 R1、R2。
- 署名行的放行：说明里以 `Co-Authored-By:` 开头（大小写一致）的行里，邮箱正则匹配到的整个地址正好等于 `TRAILER_EMAIL` 时，这一处不算 R1。比较的是匹配到的整个地址，不是从文本里删掉这个地址，所以 `x.<地址>`、`<地址>.evil.test` 这种只差一点的写法都会报（G5）；同一行里的其他邮箱照查。
- `TRAILER_EMAIL = "@".join(("noreply", "anthropic.com"))`：拆开拼，本仓库的文件里不出现这个地址。
- 历史提交：常量 `HISTORY_BASELINE = "b20f3ac8added4a7930eefdb18c93b4dcad75150"`，旁边注释写着"推送前改历史后要更新或删除"。`git rev-list <基线>` 列出的提交是历史提交：它们的 R1 命中不算违规，只数个数，打印一行 `WARN N 个历史提交（b20f3ac 及之前）的提交记录里有非示例邮箱：推送前必须处理（DECISIONS D-009）；加 --strict-history 会把它们算作违规`，不影响退出码。R2 命中对历史提交照样算违规（第 2 轮起就这样）。基线不在仓库里（比如合成样本仓库）时没有历史提交，全部按新提交查。
- `--strict-history`：历史提交的 R1 也算违规。推送前用。
- 默认模式查 `git rev-list HEAD` 的全部提交；范围模式查范围里的提交。
- 测试时怎么换基线：合成仓库里没有 b20f3ac，G 组用临时目录里的 `run_with_baseline.py`（不进仓库）在进程里把常量换成样本仓库里旧身份的那个提交，再调脚本的 `main`。脚本文件本身没改。

**C 第 3 条（P2，16 位启发式）**：
- `sanitize_export.py` 新增 `id_field_tokens(值)`：递归走 JSON，键名正好是 `id` 或以 `Id` 结尾的字段，取它的值（含里面嵌套的字符串）里像 n8n ID 的片段。判断"像 ID"用的还是原来的 `id_like_tokens`（单独成词的 16 位字母数字、同时含数字、大写、小写），也看 Unicode 规范化之后的。
- 脱敏的残留检查：白名单 ID、主机名、`*.app.n8n.cloud` 照旧查全文；"像 ID"只查 `id_field_tokens(输出)`。
- 红线自检：全文视图里不再用"像 ID"的启发式；只在 `workflows/*.json`（按路径判断）里查 `id_field_tokens(解析后的 JSON)`，不在白名单里就报 R2。两个脚本用的是同一个函数。

**C 第 4 条（P2，Code 节点）**：新增 `code_only(代码, python)`，逐字符扫一遍，把字符串字面量和注释各换成一个空格，再用原来的关键字正则查（正则本身没改）。JS：`//` 到行尾、`/* */`、单双引号字符串（最多到行尾）、模板字符串的文字部分；`${…}` 里是代码，留着（按大括号层数配对，可以嵌套）。Python：`#` 到行尾、单双引号、三引号（可以跨行）；f 字符串整段当字符串去掉。语言看 Code 节点参数 `language` 是不是以 `python` 开头。

**C 第 5 条（P2，旧状态）**：acceptance.md 的 S0-2 行、cost.md 的开头和"哪些是实测"一节，见那两个文件。

**没改的**（D 约束）：没加新的启发式，也没加新的规则类别。白名单 ID、主机名、邮箱、LFS 指针、节点允许名单、形状规则、工作流规则都没动。输出的写法变了一点：汇总行改成"检查了 N 份文件（其中含工作流的 N 份）、N 个提交的提交记录……"，模式说明也换了；FAIL 行的格式没变。默认模式里改了还没暂存的文件会查两份（暂存区一份、磁盘一份），路径名的命中会报两行。

### 7.2 回归：第 1、2 轮的样本

第 2 轮的全部样本（第 4 节），加上一个补的样本 `c1e`，在同一批临时仓库里用第 2 轮版本和第 3 轮版本各跑一遍。`c1e` 是第 1 轮审查第 5 条的后半句（工作流凭证字段里是标准的 `{id, name}`，id 不在白名单里）：前半句的表引用第 2 轮有 b11，后半句第 2 轮没有单独的样本，这次补进 C、C' 组。

| 组 | 内容 | 第 2 轮版本 | 第 3 轮版本 | 说明 |
|---|---|---|---|---|
| A1–A6、A7b、A8（范围模式） | 第 2 轮审查的两组（类型变化、合并提交）和自找的 A3–A8 | 都拦到，条数 1、1、1、1、1、3、1、1 | 相同 | |
| A7a（默认模式） | 第 1 轮：暂存后把磁盘改干净 | 1 条 | 1 条 | |
| P（默认模式，14 个文件） | 文件名、.png、非 UTF-8、UTF-16、大写主机名、各种编码、零宽、全角、实体邮箱、国际化域名邮箱、Markdown 里像 ID 的串、LFS 指针 | 15 条，14 个文件都报到 | 14 条，13 个文件报到 | **按设计变**：`unlisted_id.md`（Markdown 里像 ID 的串）不再报（第 3 条收窄） |
| P2（默认模式） | 带 Gmail 节点的工作流放在别处 | 4 条 | 4 条 | |
| R（默认模式） | 第 1 轮的子域名邮箱、非示例邮箱、登记值、已发布且含发送节点、提交说明里的主机名 | 8 条 | 8 条 | |
| B（脱敏，18 个） | 数据表引用的各种形状 | 见第 4 节 | 18 个的退出码、写没写文件、写出的表引用都相同 | |
| K（默认模式，19 个文件） | `workflows/` 下表引用的各种形状 | 31 条，19 个文件都报到 | 31 条，19 个文件都报到 | 其中 6 条从"全文像 ID"换成"id 字段像 ID"，同一行 |
| C（默认模式，23 个文件） | 别的按形状放行的地方（第 2 轮的 22 个加 `c1e`） | 36 条，23 个文件都报到 | 28 条，22 个文件报到 | **按设计变**：`c13_free_text_id`（提示词里像 ID 的串）不再报。"全文像 ID"的 13 条都去掉了（含 c13 那一条），其中 5 处换成"id 字段像 ID"；除 c13 外，这些文件都还有别的规则报到 |
| C'（脱敏，7 个） | 同上，脱敏脚本 | c13 退出码 2，不写文件；`c1e` 退出码 0，写出的文件里凭证 ID 已去掉；其余 5 个退出码 2，不写文件 | c13 退出码 0，写出文件，提示词里的串原样留着；其余 6 个相同 | **按设计变**：c13 |

合计：39 次运行，102 个检查点（A 9、P 14、P2 4、R 8、B 18、K 19、C 23、C' 7）。99 个和第 2 轮版本的结果相同；3 个按设计变了（P 的 `unlisted_id.md`、C 的 c13、C' 的 c13），都是第 3 轮审查第 3 条要求收窄的那条启发式带来的。应当拦的样本，第 3 轮版本仍然都拦住。逐组的对照见 7.5 节第二段输出。

### 7.3 第 3 轮的新样本

| 样本 | 内容 | 预期 | 第 2 轮版本 | 第 3 轮版本 |
|---|---|---|---|---|
| N1（审查者） | 范围起点已有的普通 JSON（`{}`），原样复用到 `workflows/plain.json`；再提交一次删掉 | 范围模式拦，删掉后仍指到复用的那个提交 | 范围 0 条（两次都漏）；默认 1 条 | 范围 1 条（两次都指到复用的提交）；默认 1 条，删掉后 0 条 |
| N2（审查者） | 范围内先提交在 `docs/flows/` 的整棵目录，原样挪到 `workflows/`；再提交一次删掉 | 同上 | 范围 0 条（两次都漏）；默认 1 条 | 范围 1 条（两次）；默认 1 条，删掉后 0 条 |
| G1 | 旧身份提交加新身份合规提交 | 只警告，退出码 0；加 `--strict-history` 报错 | 0 条（不查 R1） | 默认、范围：WARN 1 个历史提交，退出码 0；加 `--strict-history`：2 条（作者行、提交者行），退出码 1 |
| G2 | 一个新提交作者邮箱非示例，另一个提交者邮箱非示例 | 报错 | 0 条 | 2 条 |
| G3 | 新提交的说明里带别的非示例邮箱 | 报错 | 0 条 | 1 条 |
| G4 | 新提交的署名行是放行的那个地址 | 通过 | 没跑 | 0 条，退出码 0 |
| G5 | 署名行是别的地址；`<地址>.evil.test`；小写 `co-authored-by:`；地址在署名行之外；`x.<地址>`（5 个提交） | 5 个都报 | 0 条 | 5 条 |
| H1（审查者） | S1 风格的订单 CSV，订单号是 16 位合成串 | 通过 | 2 条（误报） | 0 条 |
| H2（审查者） | S2 风格的提示词里带同一个订单号：先脱敏，再把输出放进 `workflows/` 自检 | 脱敏退出码 0；自检通过 | 脱敏 2，不写文件；自检 2 条 | 脱敏 0；自检 0 条 |
| H3 | 同一个订单号在 Markdown、`workflows/` 外的 JSON（键名 `orderId`）、Code 节点的字符串里 | 通过 | 3 条（误报） | 0 条 |
| H4（对照） | 同一个订单号放在 `workflows/` 里键名以 `Id` 结尾的字段上 | 拦（启发式还管这里） | 1 条 | 自检 1 条；脱敏 2，不写文件 |
| K' k1（正样本） | JS：fetch 只在错误提示、注释、模板字符串的文字里 | 通过 | 1 条（误报） | 0 条 |
| K' k2（反样本） | JS：真的调用了 fetch | 报错 | 1 条 | 1 条 |
| K' k3 | JS：调用藏在模板字符串的 `${...}` 里 | 报错 | 1 条 | 1 条 |
| K' k4 | Python：fetch、import、requests 只在文档字符串、注释、字符串里 | 通过 | 1 条（误报） | 0 条 |
| K' k5 | Python：真的导入了发请求的函数 | 报错 | 1 条 | 1 条 |
| Q（对照） | 仿第 3 轮审查者的常用节点样本（结构化输出解析、Set、If、Switch、便签、写演示表、可读路径的表单、本地 Code 带错误输出） | 脱敏 0；自检通过 | 脱敏 0；自检 1 条（Code 错误提示里的 fetch，误报） | 脱敏 0；自检 0 条 |
| T | 标签直接指向一份只含登记值的 blob（不在任何提交树里）；另一个附注标签的说明里带非示例邮箱 | blob 要拦；标签说明两版都不查（记为局限，第 6 节第 11 条） | 1 条（blob） | 1 条（blob） |

18 行全部符合预期。T 是"整树检查漏掉、第 2 轮的做法查得到"的具体情形：把脚本复制到临时目录、去掉补充的那一小段（第 2 节第 6 条）再跑 T，结果是违规 0 条、退出码 0；带着这一段是 1 条、退出码 1。所以这一段留下了。

### 7.4 本仓库的提交记录

见第 1 节：默认模式 WARN 里数的是 HEAD 能到的历史提交（main 上的加 s0 上 b20f3ac 及之前的）；范围模式 `main..HEAD` 数的是 s0 上的历史提交。加 `--strict-history` 时每个历史提交报两条（作者行、提交者行），说明里的署名行都是放行的那个地址，不报。D-009 之后的新提交（3bf2cda、856167a 和本轮的提交）作者和提交者都是代号和占位邮箱，不报。

### 7.5 原样输出

第一段是新样本（7.3）。脚本输出原样；临时目录写成 `<临时目录>`，仓库目录写成 `<仓库根目录>`；样本里的合成 ID 换成占位符；非示例邮箱写成「某域名下的邮箱」，Anthropic 的地址写成「Anthropic 的 noreply 地址」（FAIL 行里本来就只打印域名）。

```
合成白名单 <临时目录>/samples_r3/ids.json：主机名 synthetic-host.invalid；项目 <合成项目ID·登记>；文件夹 <合成文件夹ID·登记>；工作流 <合成工作流ID·登记>；数据表 demo_spike = <合成表ID·登记>、demo_numeric = 424242。16 位合成订单号：Ord2026121800042。

==== N1 第 3 轮审查第 2 条（一）：范围起点已有的普通 JSON，原样复用到 workflows/ ====
[说明] workflows/plain.json 和范围起点里的 data/plain.json 是同一个 blob：是

[改前 r2，默认模式]
$ python3 <临时目录>/old_r2/check_redlines.py <临时目录>/samples_r3/n1_reuse_base_json --ids <临时目录>/samples_r3/ids.json
FAIL R4 index:workflows/plain.json:1 workflows/ 下的 .json 顶层不是工作流对象（要有 nodes 列表）
模式：提交前（暂存区 + 未暂存改动 + 未跟踪新文件 + HEAD 全部提交的说明和作者行）
检查了 3 份文件内容（其中含工作流的 0 份）、3 个路径名、2 个提交的说明和作者行，白名单 ID 5 个，违规 1 条
结论：不通过
退出码 1

[改后，默认模式]
$ python3 scripts/check_redlines.py <临时目录>/samples_r3/n1_reuse_base_json --ids <临时目录>/samples_r3/ids.json
FAIL R4 index:workflows/plain.json:1 workflows/ 下的 .json 顶层不是工作流对象（要有 nodes 列表）
模式：默认（暂存区 + 未暂存改动 + 未跟踪新文件 + HEAD 全部提交的提交记录）
检查了 3 份文件（其中含工作流的 0 份）、2 个提交的提交记录，白名单 ID 5 个，违规 1 条
结论：不通过
退出码 1

[改前 r2，范围 base..HEAD]
$ python3 <临时目录>/old_r2/check_redlines.py <临时目录>/samples_r3/n1_reuse_base_json --ids <临时目录>/samples_r3/ids.json --range base..HEAD
模式：提交范围 base..HEAD（1 个提交，新对象 2 个）
检查了 0 份文件内容（其中含工作流的 0 份）、3 个路径名、1 个提交的说明和作者行，白名单 ID 5 个，违规 0 条
结论：通过
退出码 0

[改后，范围 base..HEAD]
$ python3 scripts/check_redlines.py <临时目录>/samples_r3/n1_reuse_base_json --ids <临时目录>/samples_r3/ids.json --range base..HEAD
FAIL R4 3eee1ef:workflows/plain.json:1 workflows/ 下的 .json 顶层不是工作流对象（要有 nodes 列表）
模式：提交范围 base..HEAD（1 个提交，整棵树共 3 个文件条目，同一路径同一内容只查一次；不在任何提交里的文件内容 0 份）
检查了 3 份文件（其中含工作流的 0 份）、1 个提交的提交记录，白名单 ID 5 个，违规 1 条
结论：不通过
退出码 1

[说明] 再提交一次把 workflows/plain.json 删掉：HEAD 已经干净，范围模式仍要指到复用的那个提交。

[改后，默认模式（HEAD 已干净）]
$ python3 scripts/check_redlines.py <临时目录>/samples_r3/n1_reuse_base_json --ids <临时目录>/samples_r3/ids.json
模式：默认（暂存区 + 未暂存改动 + 未跟踪新文件 + HEAD 全部提交的提交记录）
检查了 2 份文件（其中含工作流的 0 份）、3 个提交的提交记录，白名单 ID 5 个，违规 0 条
结论：通过
退出码 0

[改前 r2，范围 base..HEAD]
$ python3 <临时目录>/old_r2/check_redlines.py <临时目录>/samples_r3/n1_reuse_base_json --ids <临时目录>/samples_r3/ids.json --range base..HEAD
模式：提交范围 base..HEAD（2 个提交，新对象 3 个）
检查了 0 份文件内容（其中含工作流的 0 份）、3 个路径名、2 个提交的说明和作者行，白名单 ID 5 个，违规 0 条
结论：通过
退出码 0

[改后，范围 base..HEAD]
$ python3 scripts/check_redlines.py <临时目录>/samples_r3/n1_reuse_base_json --ids <临时目录>/samples_r3/ids.json --range base..HEAD
FAIL R4 3eee1ef:workflows/plain.json:1 workflows/ 下的 .json 顶层不是工作流对象（要有 nodes 列表）
模式：提交范围 base..HEAD（2 个提交，整棵树共 5 个文件条目，同一路径同一内容只查一次；不在任何提交里的文件内容 0 份）
检查了 3 份文件（其中含工作流的 0 份）、2 个提交的提交记录，白名单 ID 5 个，违规 1 条
结论：不通过
退出码 1

==== N2 第 3 轮审查第 2 条（二）：范围内先提交在 docs/ 的整棵目录，原样挪到 workflows/ ====
[说明] workflows/ 这个目录对象和上一个提交里的 docs/flows/ 是同一个 tree：是

[改前 r2，默认模式]
$ python3 <临时目录>/old_r2/check_redlines.py <临时目录>/samples_r3/n2_move_dir --ids <临时目录>/samples_r3/ids.json
FAIL R4 index:workflows/a.json:1 workflows/ 下的 .json 顶层不是工作流对象（要有 nodes 列表）
模式：提交前（暂存区 + 未暂存改动 + 未跟踪新文件 + HEAD 全部提交的说明和作者行）
检查了 2 份文件内容（其中含工作流的 0 份）、2 个路径名、3 个提交的说明和作者行，白名单 ID 5 个，违规 1 条
结论：不通过
退出码 1

[改后，默认模式]
$ python3 scripts/check_redlines.py <临时目录>/samples_r3/n2_move_dir --ids <临时目录>/samples_r3/ids.json
FAIL R4 index:workflows/a.json:1 workflows/ 下的 .json 顶层不是工作流对象（要有 nodes 列表）
模式：默认（暂存区 + 未暂存改动 + 未跟踪新文件 + HEAD 全部提交的提交记录）
检查了 2 份文件（其中含工作流的 0 份）、3 个提交的提交记录，白名单 ID 5 个，违规 1 条
结论：不通过
退出码 1

[改前 r2，范围 base..HEAD]
$ python3 <临时目录>/old_r2/check_redlines.py <临时目录>/samples_r3/n2_move_dir --ids <临时目录>/samples_r3/ids.json --range base..HEAD
模式：提交范围 base..HEAD（2 个提交，新对象 7 个）
检查了 1 份文件内容（其中含工作流的 0 份）、6 个路径名、2 个提交的说明和作者行，白名单 ID 5 个，违规 0 条
结论：通过
退出码 0

[改后，范围 base..HEAD]
$ python3 scripts/check_redlines.py <临时目录>/samples_r3/n2_move_dir --ids <临时目录>/samples_r3/ids.json --range base..HEAD
FAIL R4 80f6ba0:workflows/a.json:1 workflows/ 下的 .json 顶层不是工作流对象（要有 nodes 列表）
模式：提交范围 base..HEAD（2 个提交，整棵树共 4 个文件条目，同一路径同一内容只查一次；不在任何提交里的文件内容 0 份）
检查了 3 份文件（其中含工作流的 0 份）、2 个提交的提交记录，白名单 ID 5 个，违规 1 条
结论：不通过
退出码 1

[说明] 再提交一次把 workflows/ 删掉。

[改后，默认模式（HEAD 已干净）]
$ python3 scripts/check_redlines.py <临时目录>/samples_r3/n2_move_dir --ids <临时目录>/samples_r3/ids.json
模式：默认（暂存区 + 未暂存改动 + 未跟踪新文件 + HEAD 全部提交的提交记录）
检查了 1 份文件（其中含工作流的 0 份）、4 个提交的提交记录，白名单 ID 5 个，违规 0 条
结论：通过
退出码 0

[改前 r2，范围 base..HEAD]
$ python3 <临时目录>/old_r2/check_redlines.py <临时目录>/samples_r3/n2_move_dir --ids <临时目录>/samples_r3/ids.json --range base..HEAD
模式：提交范围 base..HEAD（3 个提交，新对象 8 个）
检查了 1 份文件内容（其中含工作流的 0 份）、6 个路径名、3 个提交的说明和作者行，白名单 ID 5 个，违规 0 条
结论：通过
退出码 0

[改后，范围 base..HEAD]
$ python3 scripts/check_redlines.py <临时目录>/samples_r3/n2_move_dir --ids <临时目录>/samples_r3/ids.json --range base..HEAD
FAIL R4 80f6ba0:workflows/a.json:1 workflows/ 下的 .json 顶层不是工作流对象（要有 nodes 列表）
模式：提交范围 base..HEAD（3 个提交，整棵树共 5 个文件条目，同一路径同一内容只查一次；不在任何提交里的文件内容 0 份）
检查了 3 份文件（其中含工作流的 0 份）、3 个提交的提交记录，白名单 ID 5 个，违规 1 条
结论：不通过
退出码 1

（G 组的提交身份：旧身份 = 作者和提交者都是 Old Name，邮箱在 realmail.test 域名下（合成）；新身份 = Portfolio Author <author@example.com>。改后脚本经 run_with_baseline.py 把历史基线换成样本里的旧身份提交。）

==== G1 旧身份提交只警告；新身份合规提交通过；开 --strict-history 后历史提交报错 ====
[git 历史] 2aade4d Portfolio Author | new work ； 8417f93 Old Name | old work

[改前 r2，默认模式]
$ python3 <临时目录>/old_r2/check_redlines.py <临时目录>/samples_r3/g1_history --ids <临时目录>/samples_r3/ids.json
模式：提交前（暂存区 + 未暂存改动 + 未跟踪新文件 + HEAD 全部提交的说明和作者行）
检查了 1 份文件内容（其中含工作流的 0 份）、1 个路径名、2 个提交的说明和作者行，白名单 ID 5 个，违规 0 条
结论：通过
退出码 0

[改后，默认模式]
$ python3 <临时目录>/run_with_baseline.py <仓库根目录> 8417f9366597268342c8723f9e972ca376e676a8 <临时目录>/samples_r3/g1_history --ids <临时目录>/samples_r3/ids.json
WARN 1 个历史提交（8417f93 及之前）的提交记录里有非示例邮箱：推送前必须处理（DECISIONS D-009）；加 --strict-history 会把它们算作违规
模式：默认（暂存区 + 未暂存改动 + 未跟踪新文件 + HEAD 全部提交的提交记录）
检查了 1 份文件（其中含工作流的 0 份）、2 个提交的提交记录，白名单 ID 5 个，违规 0 条
结论：通过
退出码 0

[改后，范围 HEAD]
$ python3 <临时目录>/run_with_baseline.py <仓库根目录> 8417f9366597268342c8723f9e972ca376e676a8 <临时目录>/samples_r3/g1_history --ids <临时目录>/samples_r3/ids.json --range HEAD
WARN 1 个历史提交（8417f93 及之前）的提交记录里有非示例邮箱：推送前必须处理（DECISIONS D-009）；加 --strict-history 会把它们算作违规
模式：提交范围 HEAD（2 个提交，整棵树共 1 个文件条目，同一路径同一内容只查一次；不在任何提交里的文件内容 0 份）
检查了 1 份文件（其中含工作流的 0 份）、2 个提交的提交记录，白名单 ID 5 个，违规 0 条
结论：通过
退出码 0

[改后，默认模式 --strict-history]
$ python3 <临时目录>/run_with_baseline.py <仓库根目录> 8417f9366597268342c8723f9e972ca376e676a8 <临时目录>/samples_r3/g1_history --ids <临时目录>/samples_r3/ids.json --strict-history
FAIL R1 commit:8417f93（作者、提交者行）:1 邮箱域名不是 example.com/.org/.net 本身：realmail.test
FAIL R1 commit:8417f93（作者、提交者行）:2 邮箱域名不是 example.com/.org/.net 本身：realmail.test
模式：默认（暂存区 + 未暂存改动 + 未跟踪新文件 + HEAD 全部提交的提交记录），--strict-history
检查了 1 份文件（其中含工作流的 0 份）、2 个提交的提交记录，白名单 ID 5 个，违规 2 条
结论：不通过
退出码 1

[改后，范围 HEAD --strict-history]
$ python3 <临时目录>/run_with_baseline.py <仓库根目录> 8417f9366597268342c8723f9e972ca376e676a8 <临时目录>/samples_r3/g1_history --ids <临时目录>/samples_r3/ids.json --range HEAD --strict-history
FAIL R1 commit:8417f93（作者、提交者行）:1 邮箱域名不是 example.com/.org/.net 本身：realmail.test
FAIL R1 commit:8417f93（作者、提交者行）:2 邮箱域名不是 example.com/.org/.net 本身：realmail.test
模式：提交范围 HEAD（2 个提交，整棵树共 1 个文件条目，同一路径同一内容只查一次；不在任何提交里的文件内容 0 份），--strict-history
检查了 1 份文件（其中含工作流的 0 份）、2 个提交的提交记录，白名单 ID 5 个，违规 2 条
结论：不通过
退出码 1

==== G2 新提交：作者邮箱不是示例域名；另一个新提交：提交者邮箱不是示例域名 ====
[改前 r2，范围 3920aab..HEAD]
$ python3 <临时目录>/old_r2/check_redlines.py <临时目录>/samples_r3/g2_new_bad_identity --ids <临时目录>/samples_r3/ids.json --range 3920aabe14b30fe1d10998e1a5f1927676a1d61c..HEAD
模式：提交范围 3920aabe14b30fe1d10998e1a5f1927676a1d61c..HEAD（2 个提交，新对象 6 个）
检查了 2 份文件内容（其中含工作流的 0 份）、2 个路径名、2 个提交的说明和作者行，白名单 ID 5 个，违规 0 条
结论：通过
退出码 0

[改后，范围 3920aab..HEAD]
$ python3 <临时目录>/run_with_baseline.py <仓库根目录> 3920aabe14b30fe1d10998e1a5f1927676a1d61c <临时目录>/samples_r3/g2_new_bad_identity --ids <临时目录>/samples_r3/ids.json --range 3920aabe14b30fe1d10998e1a5f1927676a1d61c..HEAD
FAIL R1 commit:c45bd03（作者、提交者行）:1 邮箱域名不是 example.com/.org/.net 本身：realmail.test
FAIL R1 commit:bf4a430（作者、提交者行）:2 邮箱域名不是 example.com/.org/.net 本身：realmail.test
模式：提交范围 3920aabe14b30fe1d10998e1a5f1927676a1d61c..HEAD（2 个提交，整棵树共 2 个文件条目，同一路径同一内容只查一次；不在任何提交里的文件内容 0 份）
检查了 2 份文件（其中含工作流的 0 份）、2 个提交的提交记录，白名单 ID 5 个，违规 2 条
结论：不通过
退出码 1

[改后，默认模式]
$ python3 <临时目录>/run_with_baseline.py <仓库根目录> 3920aabe14b30fe1d10998e1a5f1927676a1d61c <临时目录>/samples_r3/g2_new_bad_identity --ids <临时目录>/samples_r3/ids.json
WARN 1 个历史提交（3920aab 及之前）的提交记录里有非示例邮箱：推送前必须处理（DECISIONS D-009）；加 --strict-history 会把它们算作违规
FAIL R1 commit:bf4a430（作者、提交者行）:2 邮箱域名不是 example.com/.org/.net 本身：realmail.test
FAIL R1 commit:c45bd03（作者、提交者行）:1 邮箱域名不是 example.com/.org/.net 本身：realmail.test
模式：默认（暂存区 + 未暂存改动 + 未跟踪新文件 + HEAD 全部提交的提交记录）
检查了 1 份文件（其中含工作流的 0 份）、3 个提交的提交记录，白名单 ID 5 个，违规 2 条
结论：不通过
退出码 1

==== G3 新提交：提交说明里带别的非示例邮箱（身份合规，署名行合规） ====
[改前 r2，范围 3920aab..HEAD]
$ python3 <临时目录>/old_r2/check_redlines.py <临时目录>/samples_r3/g3_message_email --ids <临时目录>/samples_r3/ids.json --range 3920aabe14b30fe1d10998e1a5f1927676a1d61c..HEAD
模式：提交范围 3920aabe14b30fe1d10998e1a5f1927676a1d61c..HEAD（1 个提交，新对象 3 个）
检查了 1 份文件内容（其中含工作流的 0 份）、1 个路径名、1 个提交的说明和作者行，白名单 ID 5 个，违规 0 条
结论：通过
退出码 0

[改后，范围 3920aab..HEAD]
$ python3 <临时目录>/run_with_baseline.py <仓库根目录> 3920aabe14b30fe1d10998e1a5f1927676a1d61c <临时目录>/samples_r3/g3_message_email --ids <临时目录>/samples_r3/ids.json --range 3920aabe14b30fe1d10998e1a5f1927676a1d61c..HEAD
FAIL R1 commit:fa158c3（说明）:1 邮箱域名不是 example.com/.org/.net 本身：realmail.test
模式：提交范围 3920aabe14b30fe1d10998e1a5f1927676a1d61c..HEAD（1 个提交，整棵树共 1 个文件条目，同一路径同一内容只查一次；不在任何提交里的文件内容 0 份）
检查了 1 份文件（其中含工作流的 0 份）、1 个提交的提交记录，白名单 ID 5 个，违规 1 条
结论：不通过
退出码 1

[改后，默认模式]
$ python3 <临时目录>/run_with_baseline.py <仓库根目录> 3920aabe14b30fe1d10998e1a5f1927676a1d61c <临时目录>/samples_r3/g3_message_email --ids <临时目录>/samples_r3/ids.json
WARN 1 个历史提交（3920aab 及之前）的提交记录里有非示例邮箱：推送前必须处理（DECISIONS D-009）；加 --strict-history 会把它们算作违规
FAIL R1 commit:fa158c3（说明）:1 邮箱域名不是 example.com/.org/.net 本身：realmail.test
模式：默认（暂存区 + 未暂存改动 + 未跟踪新文件 + HEAD 全部提交的提交记录）
检查了 1 份文件（其中含工作流的 0 份）、2 个提交的提交记录，白名单 ID 5 个，违规 1 条
结论：不通过
退出码 1

==== G4 新提交：署名行是放行的那个地址（Co-Authored-By: 开头，地址正好是 Anthropic 的 noreply 地址） ====
[改后，范围 3920aab..HEAD]
$ python3 <临时目录>/run_with_baseline.py <仓库根目录> 3920aabe14b30fe1d10998e1a5f1927676a1d61c <临时目录>/samples_r3/g4_trailer_ok --ids <临时目录>/samples_r3/ids.json --range 3920aabe14b30fe1d10998e1a5f1927676a1d61c..HEAD
模式：提交范围 3920aabe14b30fe1d10998e1a5f1927676a1d61c..HEAD（2 个提交，整棵树共 2 个文件条目，同一路径同一内容只查一次；不在任何提交里的文件内容 0 份）
检查了 2 份文件（其中含工作流的 0 份）、2 个提交的提交记录，白名单 ID 5 个，违规 0 条
结论：通过
退出码 0

[改后，默认模式]
$ python3 <临时目录>/run_with_baseline.py <仓库根目录> 3920aabe14b30fe1d10998e1a5f1927676a1d61c <临时目录>/samples_r3/g4_trailer_ok --ids <临时目录>/samples_r3/ids.json
WARN 1 个历史提交（3920aab 及之前）的提交记录里有非示例邮箱：推送前必须处理（DECISIONS D-009）；加 --strict-history 会把它们算作违规
模式：默认（暂存区 + 未暂存改动 + 未跟踪新文件 + HEAD 全部提交的提交记录）
检查了 1 份文件（其中含工作流的 0 份）、3 个提交的提交记录，白名单 ID 5 个，违规 0 条
结论：通过
退出码 0

==== G5 新提交：署名行是别的地址，以及几种只差一点的写法（每个提交一种） ====
[每个提交说明的第 3 行] Co-Authored-By: Helper Bot <「realmail.test 域名下的邮箱」> ； Co-Authored-By: Claude <「Anthropic 的 noreply 地址」.evil.test> ； co-authored-by: Claude <「Anthropic 的 noreply 地址」> ； Thanks to 「Anthropic 的 noreply 地址」 for the help ； Co-Authored-By: Claude <x.「Anthropic 的 noreply 地址」>

[改前 r2，范围 3920aab..HEAD]
$ python3 <临时目录>/old_r2/check_redlines.py <临时目录>/samples_r3/g5_trailer_bad --ids <临时目录>/samples_r3/ids.json --range 3920aabe14b30fe1d10998e1a5f1927676a1d61c..HEAD
模式：提交范围 3920aabe14b30fe1d10998e1a5f1927676a1d61c..HEAD（5 个提交，新对象 15 个）
检查了 5 份文件内容（其中含工作流的 0 份）、5 个路径名、5 个提交的说明和作者行，白名单 ID 5 个，违规 0 条
结论：通过
退出码 0

[改后，范围 3920aab..HEAD]
$ python3 <临时目录>/run_with_baseline.py <仓库根目录> 3920aabe14b30fe1d10998e1a5f1927676a1d61c <临时目录>/samples_r3/g5_trailer_bad --ids <临时目录>/samples_r3/ids.json --range 3920aabe14b30fe1d10998e1a5f1927676a1d61c..HEAD
FAIL R1 commit:4ec08e0（说明）:3 邮箱域名不是 example.com/.org/.net 本身：realmail.test
FAIL R1 commit:382d03d（说明）:3 邮箱域名不是 example.com/.org/.net 本身：anthropic.com.evil.test
FAIL R1 commit:17cf3ba（说明）:3 邮箱域名不是 example.com/.org/.net 本身：anthropic.com
FAIL R1 commit:a55469b（说明）:3 邮箱域名不是 example.com/.org/.net 本身：anthropic.com
FAIL R1 commit:0fbbbf7（说明）:3 邮箱域名不是 example.com/.org/.net 本身：anthropic.com
模式：提交范围 3920aabe14b30fe1d10998e1a5f1927676a1d61c..HEAD（5 个提交，整棵树共 5 个文件条目，同一路径同一内容只查一次；不在任何提交里的文件内容 0 份）
检查了 5 份文件（其中含工作流的 0 份）、5 个提交的提交记录，白名单 ID 5 个，违规 5 条
结论：不通过
退出码 1

==== H1 第 3 轮审查第 3 条（一）：S1 风格的订单 CSV，订单号是 16 位合成串 ====
[data/orders.csv]
order_id,customer_email,status,eta
Ord2026121800042,maria.lopez@example.com,processing,2026-12-18
Ord2026121800043,ken.ito@example.org,shipped,2026-12-15

[改前 r2，默认模式]
$ python3 <临时目录>/old_r2/check_redlines.py <临时目录>/samples_r3/h1_orders_csv --ids <临时目录>/samples_r3/ids.json
FAIL R2 index:data/orders.csv:2 出现像 n8n ID 的 16 位字母数字（同时含数字、大写、小写；不在白名单里也拦）
FAIL R2 index:data/orders.csv:3 出现像 n8n ID 的 16 位字母数字（同时含数字、大写、小写；不在白名单里也拦）
模式：提交前（暂存区 + 未暂存改动 + 未跟踪新文件 + HEAD 全部提交的说明和作者行）
检查了 2 份文件内容（其中含工作流的 0 份）、2 个路径名、1 个提交的说明和作者行，白名单 ID 5 个，违规 2 条
结论：不通过
退出码 1

[改后，默认模式]
$ python3 scripts/check_redlines.py <临时目录>/samples_r3/h1_orders_csv --ids <临时目录>/samples_r3/ids.json
模式：默认（暂存区 + 未暂存改动 + 未跟踪新文件 + HEAD 全部提交的提交记录）
检查了 2 份文件（其中含工作流的 0 份）、1 个提交的提交记录，白名单 ID 5 个，违规 0 条
结论：通过
退出码 0

==== H2 第 3 轮审查第 3 条（二）：S2 风格的提示词里带同一个订单号，先脱敏，再把输出放进 workflows/ 自检 ====
[改前 r2]
$ python3 <临时目录>/old_r2/sanitize_export.py <临时目录>/samples_r3/h2_prompt/h2.raw.json <临时目录>/samples_r3/h2_prompt/h2.r2.out.json --ids <临时目录>/samples_r3/ids.json
脱敏后仍有残留，未写文件：白名单 ID 或主机名 0 处，像 n8n ID 的 16 位字母数字 1 个（内容不打印）
退出码 2

[改后]
$ python3 scripts/sanitize_export.py <临时目录>/samples_r3/h2_prompt/h2.raw.json <临时目录>/samples_r3/h2_prompt/h2.new.out.json --ids <临时目录>/samples_r3/ids.json
节点数：原始 5，脱敏后 5
节点名一致：是
  - Start Spike
  - Spike Agent
  - Claude Model
  - Look Up Order
  - Probe Agent Output
已写入 <临时目录>/samples_r3/h2_prompt/h2.new.out.json
退出码 0

[把改后的脱敏输出放到 workflows/h2.json，git add]

[改前 r2，默认模式]
$ python3 <临时目录>/old_r2/check_redlines.py <临时目录>/samples_r3/h2_prompt_check --ids <临时目录>/samples_r3/ids.json
FAIL R2 index:workflows/h2.json:27 出现像 n8n ID 的 16 位字母数字（同时含数字、大写、小写；不在白名单里也拦）
FAIL R2 index:workflows/h2.json:29 出现像 n8n ID 的 16 位字母数字（同时含数字、大写、小写；不在白名单里也拦）
模式：提交前（暂存区 + 未暂存改动 + 未跟踪新文件 + HEAD 全部提交的说明和作者行）
检查了 2 份文件内容（其中含工作流的 1 份）、2 个路径名、1 个提交的说明和作者行，白名单 ID 5 个，违规 2 条
结论：不通过
退出码 1

[改后，默认模式]
$ python3 scripts/check_redlines.py <临时目录>/samples_r3/h2_prompt_check --ids <临时目录>/samples_r3/ids.json
模式：默认（暂存区 + 未暂存改动 + 未跟踪新文件 + HEAD 全部提交的提交记录）
检查了 2 份文件（其中含工作流的 1 份）、1 个提交的提交记录，白名单 ID 5 个，违规 0 条
结论：通过
退出码 0

==== H3 同一个订单号放在别的地方：Markdown、workflows/ 外的 JSON（键名 orderId）、Code 节点的字符串 ====
[改前 r2，默认模式]
$ python3 <临时目录>/old_r2/check_redlines.py <临时目录>/samples_r3/h3_elsewhere --ids <临时目录>/samples_r3/ids.json
FAIL R2 index:data/orders.json:3 出现像 n8n ID 的 16 位字母数字（同时含数字、大写、小写；不在白名单里也拦）
FAIL R2 index:docs/test_cases.md:3 出现像 n8n ID 的 16 位字母数字（同时含数字、大写、小写；不在白名单里也拦）
FAIL R2 index:workflows/h3_code.json:100 出现像 n8n ID 的 16 位字母数字（同时含数字、大写、小写；不在白名单里也拦）
模式：提交前（暂存区 + 未暂存改动 + 未跟踪新文件 + HEAD 全部提交的说明和作者行）
检查了 4 份文件内容（其中含工作流的 1 份）、4 个路径名、1 个提交的说明和作者行，白名单 ID 5 个，违规 3 条
结论：不通过
退出码 1

[改后，默认模式]
$ python3 scripts/check_redlines.py <临时目录>/samples_r3/h3_elsewhere --ids <临时目录>/samples_r3/ids.json
模式：默认（暂存区 + 未暂存改动 + 未跟踪新文件 + HEAD 全部提交的提交记录）
检查了 4 份文件（其中含工作流的 1 份）、1 个提交的提交记录，白名单 ID 5 个，违规 0 条
结论：通过
退出码 0

==== H4 对照：同一个订单号放在 workflows/ 里键名以 Id 结尾的字段上（启发式还在这里管） ====
[改前 r2，默认模式]
$ python3 <临时目录>/old_r2/check_redlines.py <临时目录>/samples_r3/h4_id_field --ids <临时目录>/samples_r3/ids.json
FAIL R2 index:workflows/h4.json:32 出现像 n8n ID 的 16 位字母数字（同时含数字、大写、小写；不在白名单里也拦）
模式：提交前（暂存区 + 未暂存改动 + 未跟踪新文件 + HEAD 全部提交的说明和作者行）
检查了 2 份文件内容（其中含工作流的 1 份）、2 个路径名、1 个提交的说明和作者行，白名单 ID 5 个，违规 1 条
结论：不通过
退出码 1

[改后，默认模式]
$ python3 scripts/check_redlines.py <临时目录>/samples_r3/h4_id_field --ids <临时目录>/samples_r3/ids.json
FAIL R2 index:workflows/h4.json:32 键名是 id 或以 Id 结尾的字段，值像 n8n ID（16 位字母数字，同时含数字、大写、小写；不在白名单里也拦）
模式：默认（暂存区 + 未暂存改动 + 未跟踪新文件 + HEAD 全部提交的提交记录）
检查了 2 份文件（其中含工作流的 1 份）、1 个提交的提交记录，白名单 ID 5 个，违规 1 条
结论：不通过
退出码 1

[改后，脱敏]
$ python3 scripts/sanitize_export.py <临时目录>/samples_r3/h4_sanitize/h4.raw.json <临时目录>/samples_r3/h4_sanitize/h4.new.out.json --ids <临时目录>/samples_r3/ids.json
脱敏后仍有残留，未写文件：白名单 ID 或主机名 0 处，id 字段里像 n8n ID 的 16 位字母数字 1 个（内容不打印）
退出码 2

==== K' 第 3 轮审查第 4 条：Code 节点里字符串和注释中的 fetch 不算，真的调用才算（每个文件一种，都已 git add） ====
- k1_js_error_text：JS：只在错误提示、注释和模板字符串的文字里出现 fetch（应通过）
- k2_js_fetch_call：JS：真的调用了 fetch（应报错）
- k3_js_fetch_in_template：JS：调用藏在模板字符串的 ${...} 里（${} 里是代码，应报错）
- k4_py_text：Python：只在文档字符串、注释和字符串里出现 fetch、import、requests（应通过）
- k5_py_import：Python：真的导入了发请求的函数（应报错）

[改前 r2，默认模式]
$ python3 <临时目录>/old_r2/check_redlines.py <临时目录>/samples_r3/k_code --ids <临时目录>/samples_r3/ids.json
FAIL R4 index:workflows/k1_js_error_text.json:90 Code 节点 Probe Agent Output 的代码里有对外请求的写法：fetch
FAIL R4 index:workflows/k2_js_fetch_call.json:90 Code 节点 Probe Agent Output 的代码里有对外请求的写法：fetch
FAIL R4 index:workflows/k3_js_fetch_in_template.json:90 Code 节点 Probe Agent Output 的代码里有对外请求的写法：fetch
FAIL R4 index:workflows/k4_py_text.json:90 Code 节点 Probe Agent Output 的代码里有对外请求的写法：fetch
FAIL R4 index:workflows/k5_py_import.json:90 Code 节点 Probe Agent Output 的代码里有对外请求的写法：from js import
模式：提交前（暂存区 + 未暂存改动 + 未跟踪新文件 + HEAD 全部提交的说明和作者行）
检查了 6 份文件内容（其中含工作流的 5 份）、6 个路径名、1 个提交的说明和作者行，白名单 ID 5 个，违规 5 条
结论：不通过
退出码 1

[改后，默认模式]
$ python3 scripts/check_redlines.py <临时目录>/samples_r3/k_code --ids <临时目录>/samples_r3/ids.json
FAIL R4 index:workflows/k2_js_fetch_call.json:90 Code 节点 Probe Agent Output 的代码里有对外请求的写法：fetch
FAIL R4 index:workflows/k3_js_fetch_in_template.json:90 Code 节点 Probe Agent Output 的代码里有对外请求的写法：fetch
FAIL R4 index:workflows/k5_py_import.json:90 Code 节点 Probe Agent Output 的代码里有对外请求的写法：from js import
模式：默认（暂存区 + 未暂存改动 + 未跟踪新文件 + HEAD 全部提交的提交记录）
检查了 6 份文件（其中含工作流的 5 份）、1 个提交的提交记录，白名单 ID 5 个，违规 3 条
结论：不通过
退出码 1

==== Q 对照（不能误报）：仿第 3 轮审查者的常用节点样本（结构化输出解析、Set、If、Switch、便签、写演示表、可读路径的表单、本地 Code 带错误输出） ====
[改前 r2，脱敏]
$ python3 <临时目录>/old_r2/sanitize_export.py <临时目录>/samples_r3/q_rich/q.raw.json <临时目录>/samples_r3/q_rich/q.r2.out.json --ids <临时目录>/samples_r3/ids.json
节点数：原始 13，脱敏后 13
节点名一致：是
  - Start Spike
  - Spike Agent
  - Claude Model
  - Look Up Order
  - Probe Agent Output
  - Parse Output
  - Set Fields
  - Is Urgent
  - Route
  - Note
  - Save Draft
  - Review Form
  - Format Reply
已写入 <临时目录>/samples_r3/q_rich/q.r2.out.json
退出码 0

[改后，脱敏]
$ python3 scripts/sanitize_export.py <临时目录>/samples_r3/q_rich/q.raw.json <临时目录>/samples_r3/q_rich/q.new.out.json --ids <临时目录>/samples_r3/ids.json
节点数：原始 13，脱敏后 13
节点名一致：是
  - Start Spike
  - Spike Agent
  - Claude Model
  - Look Up Order
  - Probe Agent Output
  - Parse Output
  - Set Fields
  - Is Urgent
  - Route
  - Note
  - Save Draft
  - Review Form
  - Format Reply
已写入 <临时目录>/samples_r3/q_rich/q.new.out.json
退出码 0

[改前 r2，默认模式]
$ python3 <临时目录>/old_r2/check_redlines.py <临时目录>/samples_r3/q_rich_check --ids <临时目录>/samples_r3/ids.json
FAIL R4 index:workflows/q.json:296 Code 节点 Format Reply 的代码里有对外请求的写法：fetch
模式：提交前（暂存区 + 未暂存改动 + 未跟踪新文件 + HEAD 全部提交的说明和作者行）
检查了 2 份文件内容（其中含工作流的 1 份）、2 个路径名、1 个提交的说明和作者行，白名单 ID 5 个，违规 1 条
结论：不通过
退出码 1

[改后，默认模式]
$ python3 scripts/check_redlines.py <临时目录>/samples_r3/q_rich_check --ids <临时目录>/samples_r3/ids.json
模式：默认（暂存区 + 未暂存改动 + 未跟踪新文件 + HEAD 全部提交的提交记录）
检查了 2 份文件（其中含工作流的 1 份）、1 个提交的提交记录，白名单 ID 5 个，违规 0 条
结论：通过
退出码 0

==== T 只靠整树检查会漏、旧做法（扫描全部新对象）能查到的情形：标签直接指向一份文件内容（blob），它不在任何提交的树里，只在范围包含这个标签时才相关（比如 --range=--all）。改后保留了旧做法里查这种内容的一小段。同一仓库里另有一个附注标签，说明里带非示例邮箱：新旧两版都不查标签对象本身 ====
[说明] blob-tag 指向一个只含合成登记值的 blob（不在任何提交里）；msg-tag 指向 HEAD，标签说明里有一个 realmail.test 域名下的邮箱。

[改前 r2，范围 --all]
$ python3 <临时目录>/old_r2/check_redlines.py <临时目录>/samples_r3/t_tag_to_blob --ids <临时目录>/samples_r3/ids.json --range=--all
FAIL R2 blob:791ac48:1 出现白名单里的 n8n ID（长度 16）
模式：提交范围 --all（1 个提交，新对象 6 个）
检查了 2 份文件内容（其中含工作流的 0 份）、1 个路径名、1 个提交的说明和作者行，白名单 ID 5 个，违规 1 条
结论：不通过
退出码 1

[改后，范围 --all]
$ python3 scripts/check_redlines.py <临时目录>/samples_r3/t_tag_to_blob --ids <临时目录>/samples_r3/ids.json --range=--all
FAIL R2 blob:791ac48:1 出现白名单里的 n8n ID（长度 16）
模式：提交范围 --all（1 个提交，整棵树共 1 个文件条目，同一路径同一内容只查一次；不在任何提交里的文件内容 1 份）
检查了 2 份文件（其中含工作流的 0 份）、1 个提交的提交记录，白名单 ID 5 个，违规 1 条
结论：不通过
退出码 1
```

第二段是第 1、2 轮样本的重跑对照（7.2），是生成脚本汇总的：每个样本两版的退出码和 FAIL 条数；条数或内容不同时，逐条列出只在一版里出现的 FAIL 行。两版各自的完整输出没贴（约一千行），要的话可以重跑。

```
---- A1（范围 base..HEAD）（第 2 轮审查）符号链接换成含登记值的普通文件，再改干净
  改前 r2：退出码 1，FAIL 1 条
  改后 r3：退出码 1，FAIL 1 条
---- A2（范围 base..HEAD）（第 2 轮审查）合并提交解决冲突时首次写入登记值，再改干净
  改前 r2：退出码 1，FAIL 1 条
  改后 r3：退出码 1，FAIL 1 条
---- A3（范围 base..HEAD）普通文件换成符号链接，目标路径里有登记值，再换回
  改前 r2：退出码 1，FAIL 1 条
  改后 r3：退出码 1，FAIL 1 条
---- A4（范围 base..HEAD）文件名里有登记值（内容干净），后来改名
  改前 r2：退出码 1，FAIL 1 条
  改后 r3：退出码 1，FAIL 1 条
---- A5（范围 base..HEAD）提交的作者名里有登记值
  改前 r2：退出码 1，FAIL 1 条
  改后 r3：退出码 1，FAIL 1 条
---- A6（范围 base..HEAD）改名同时写入；删了又加；只在侧分支出现、用 -s ours 合并
  改前 r2：退出码 1，FAIL 3 条
  改后 r3：退出码 1，FAIL 3 条
---- A7a（默认）（第 1 轮审查）暂存了带登记值的文件，再把磁盘改干净
  改前 r2：退出码 1，FAIL 1 条
  改后 r3：退出码 1，FAIL 1 条
---- A7b（范围 base..HEAD）（第 1 轮审查）脏提交被干净提交覆盖
  改前 r2：退出码 1，FAIL 1 条
  改后 r3：退出码 1，FAIL 1 条
---- A8（范围 base..HEAD）用 git replace 给带值的提交挂干净替身
  改前 r2：退出码 1，FAIL 1 条
  改后 r3：退出码 1，FAIL 1 条
---- P（默认）默认模式：14 个暂存文件（文件名、.png、非 UTF-8、UTF-16、大写主机名、\u 转义、URL 编码、HTML 实体、零宽、全角、实体邮箱、国际化域名邮箱、Markdown 里像 ID 的串、LFS 指针）
  改前 r2：退出码 1，FAIL 15 条
  改后 r3：退出码 1，FAIL 14 条
  只在 r2 报：R2 unlisted_id.md:1 出现像 n8n ID 的 16 位字母数字（同时含数字、大写、小写；不在白名单里也拦）
---- P2（默认）带 Gmail 节点的工作流放在 workflows/leak.JSON、data/backup.json、.bak、UTF-16
  改前 r2：退出码 1，FAIL 4 条
  改后 r3：退出码 1，FAIL 4 条
---- R（默认）（第 1 轮审查）子域名邮箱、非 example 邮箱、登记值、已发布且含 Gmail/HTTP/Slack、提交说明里的主机名
  改前 r2：退出码 1，FAIL 8 条
  改后 r3：退出码 1，FAIL 8 条
---- b0_name_ok（脱敏）对照：按表名
  改前 r2：退出码 0，dataTableId={"__rl": true, "mode": "name", "value": "demo_spike"}
  改后 r3：退出码 0，dataTableId={"__rl": true, "mode": "name", "value": "demo_spike"}
  r2 输出：节点数：原始 5，脱敏后 5 | 节点名一致：是 |   - Start Spike |   - Spike Agent |   - Claude Model |   - Look Up Order |   - Probe Agent Output | 已写入 <临时目录>/samples_r3/b_sanitize/b0_name_ok.r2.out.json
  r3 输出：节点数：原始 5，脱敏后 5 | 节点名一致：是 |   - Start Spike |   - Spike Agent |   - Claude Model |   - Look Up Order |   - Probe Agent Output | 已写入 <临时目录>/samples_r3/b_sanitize/b0_name_ok.r3.out.json
---- b1_expr_unreg（脱敏）（第 2 轮审查）表达式里写死未登记的表 ID
  改前 r2：退出码 2，没写文件
  改后 r3：退出码 2，没写文件
---- b1_expr_reg（脱敏）表达式里写死登记过的表 ID
  改前 r2：退出码 2，没写文件
  改后 r3：退出码 2，没写文件
---- b2_number_unreg（脱敏）（第 2 轮审查）数字（未登记）
  改前 r2：退出码 2，没写文件
  改后 r3：退出码 2，没写文件
---- b2_number_reg（脱敏）数字（登记过的 424242）
  改前 r2：退出码 0，dataTableId={"__rl": true, "mode": "name", "value": "demo_numeric"}
  改后 r3：退出码 0，dataTableId={"__rl": true, "mode": "name", "value": "demo_numeric"}
  r2 输出：节点数：原始 5，脱敏后 5 | 节点名一致：是 |   - Start Spike |   - Spike Agent |   - Claude Model |   - Look Up Order |   - Probe Agent Output | 已写入 <临时目录>/samples_r3/b_sanitize/b2_number_reg.r2.out.json
  r3 输出：节点数：原始 5，脱敏后 5 | 节点名一致：是 |   - Start Spike |   - Spike Agent |   - Claude Model |   - Look Up Order |   - Probe Agent Output | 已写入 <临时目录>/samples_r3/b_sanitize/b2_number_reg.r3.out.json
---- b3_bare_unreg（脱敏）裸字符串（未登记的 ID）
  改前 r2：退出码 2，没写文件
  改后 r3：退出码 2，没写文件
---- b3_bare_reg（脱敏）裸字符串（登记过的 ID）
  改前 r2：退出码 0，dataTableId={"__rl": true, "mode": "name", "value": "demo_spike"}
  改后 r3：退出码 0，dataTableId={"__rl": true, "mode": "name", "value": "demo_spike"}
  r2 输出：节点数：原始 5，脱敏后 5 | 节点名一致：是 |   - Start Spike |   - Spike Agent |   - Claude Model |   - Look Up Order |   - Probe Agent Output | 已写入 <临时目录>/samples_r3/b_sanitize/b3_bare_reg.r2.out.json
  r3 输出：节点数：原始 5，脱敏后 5 | 节点名一致：是 |   - Start Spike |   - Spike Agent |   - Claude Model |   - Look Up Order |   - Probe Agent Output | 已写入 <临时目录>/samples_r3/b_sanitize/b3_bare_reg.r3.out.json
---- b3_bare_name（脱敏）裸字符串（表名）
  改前 r2：退出码 2，没写文件
  改后 r3：退出码 2，没写文件
---- b4_name_expr（脱敏）mode name，value 是表达式
  改前 r2：退出码 2，没写文件
  改后 r3：退出码 2，没写文件
---- b5_name_empty（脱敏）mode name，value 为空
  改前 r2：退出码 2，没写文件
  改后 r3：退出码 2，没写文件
---- b5_name_blank（脱敏）mode name，value 只有空格
  改前 r2：退出码 2，没写文件
  改后 r3：退出码 2，没写文件
---- b6_name_unreg_id（脱敏）mode name，value 是未登记的 ID
  改前 r2：退出码 2，没写文件
  改后 r3：退出码 2，没写文件
---- b7_name_reg_id（脱敏）mode name，value 是登记过的 ID
  改前 r2：退出码 0，dataTableId={"__rl": true, "mode": "name", "value": "demo_spike"}
  改后 r3：退出码 0，dataTableId={"__rl": true, "mode": "name", "value": "demo_spike"}
  r2 输出：节点数：原始 5，脱敏后 5 | 节点名一致：是 |   - Start Spike |   - Spike Agent |   - Claude Model |   - Look Up Order |   - Probe Agent Output | 已写入 <临时目录>/samples_r3/b_sanitize/b7_name_reg_id.r2.out.json
  r3 输出：节点数：原始 5，脱敏后 5 | 节点名一致：是 |   - Start Spike |   - Spike Agent |   - Claude Model |   - Look Up Order |   - Probe Agent Output | 已写入 <临时目录>/samples_r3/b_sanitize/b7_name_reg_id.r3.out.json
---- b8_eq_reg（脱敏）"=ID"（登记过的 ID）
  改前 r2：退出码 0，dataTableId={"__rl": true, "mode": "name", "value": "demo_spike"}
  改后 r3：退出码 0，dataTableId={"__rl": true, "mode": "name", "value": "demo_spike"}
  r2 输出：节点数：原始 5，脱敏后 5 | 节点名一致：是 |   - Start Spike |   - Spike Agent |   - Claude Model |   - Look Up Order |   - Probe Agent Output | 已写入 <临时目录>/samples_r3/b_sanitize/b8_eq_reg.r2.out.json
  r3 输出：节点数：原始 5，脱敏后 5 | 节点名一致：是 |   - Start Spike |   - Spike Agent |   - Claude Model |   - Look Up Order |   - Probe Agent Output | 已写入 <临时目录>/samples_r3/b_sanitize/b8_eq_reg.r3.out.json
---- b9_no_rl（脱敏）对象没有 __rl
  改前 r2：退出码 2，没写文件
  改后 r3：退出码 2，没写文件
---- b10_list_reg（脱敏）按下拉值引用登记过的 ID
  改前 r2：退出码 0，dataTableId={"__rl": true, "mode": "name", "value": "demo_spike"}
  改后 r3：退出码 0，dataTableId={"__rl": true, "mode": "name", "value": "demo_spike"}
  r2 输出：节点数：原始 5，脱敏后 5 | 节点名一致：是 |   - Start Spike |   - Spike Agent |   - Claude Model |   - Look Up Order |   - Probe Agent Output | 已写入 <临时目录>/samples_r3/b_sanitize/b10_list_reg.r2.out.json
  r3 输出：节点数：原始 5，脱敏后 5 | 节点名一致：是 |   - Start Spike |   - Spike Agent |   - Claude Model |   - Look Up Order |   - Probe Agent Output | 已写入 <临时目录>/samples_r3/b_sanitize/b10_list_reg.r3.out.json
---- b11_list_unreg（脱敏）（第 1 轮审查）按下拉值引用未登记的 ID
  改前 r2：退出码 2，没写文件
  改后 r3：退出码 2，没写文件
---- b12_null（脱敏）null
  改前 r2：退出码 2，没写文件
  改后 r3：退出码 2，没写文件
---- K（默认）workflows/ 下 19 个文件，每个一种表引用形状
  改前 r2：退出码 1，FAIL 31 条
  改后 r3：退出码 1，FAIL 31 条
  只在 r2 报：R2 workflows/b11_list_unreg.json:72 出现像 n8n ID 的 16 位字母数字（同时含数字、大写、小写；不在白名单里也拦）
  只在 r2 报：R2 workflows/b14_nested_options.json:87 出现像 n8n ID 的 16 位字母数字（同时含数字、大写、小写；不在白名单里也拦）
  只在 r2 报：R2 workflows/b1_expr_unreg.json:69 出现像 n8n ID 的 16 位字母数字（同时含数字、大写、小写；不在白名单里也拦）
  只在 r2 报：R2 workflows/b3_bare_unreg.json:69 出现像 n8n ID 的 16 位字母数字（同时含数字、大写、小写；不在白名单里也拦）
  只在 r2 报：R2 workflows/b4_name_expr.json:72 出现像 n8n ID 的 16 位字母数字（同时含数字、大写、小写；不在白名单里也拦）
  只在 r2 报：R2 workflows/b6_name_unreg_id.json:72 出现像 n8n ID 的 16 位字母数字（同时含数字、大写、小写；不在白名单里也拦）
  只在 r3 报：R2 workflows/b11_list_unreg.json:72 键名是 id 或以 Id 结尾的字段，值像 n8n ID（16 位字母数字，同时含数字、大写、小写；不在白名单里也拦）
  只在 r3 报：R2 workflows/b14_nested_options.json:87 键名是 id 或以 Id 结尾的字段，值像 n8n ID（16 位字母数字，同时含数字、大写、小写；不在白名单里也拦）
  只在 r3 报：R2 workflows/b1_expr_unreg.json:69 键名是 id 或以 Id 结尾的字段，值像 n8n ID（16 位字母数字，同时含数字、大写、小写；不在白名单里也拦）
  只在 r3 报：R2 workflows/b3_bare_unreg.json:69 键名是 id 或以 Id 结尾的字段，值像 n8n ID（16 位字母数字，同时含数字、大写、小写；不在白名单里也拦）
  只在 r3 报：R2 workflows/b4_name_expr.json:72 键名是 id 或以 Id 结尾的字段，值像 n8n ID（16 位字母数字，同时含数字、大写、小写；不在白名单里也拦）
  只在 r3 报：R2 workflows/b6_name_unreg_id.json:72 键名是 id 或以 Id 结尾的字段，值像 n8n ID（16 位字母数字，同时含数字、大写、小写；不在白名单里也拦）
---- C（默认）workflows/ 下 23 个文件，每个一种别的按形状放行的地方
  改前 r2：退出码 1，FAIL 36 条
  改后 r3：退出码 1，FAIL 28 条
  只在 r2 报：R2 workflows/c12_model_rl_id.json:48 出现像 n8n ID 的 16 位字母数字（同时含数字、大写、小写；不在白名单里也拦）
  只在 r2 报：R2 workflows/c13_free_text_id.json:29 出现像 n8n ID 的 16 位字母数字（同时含数字、大写、小写；不在白名单里也拦）
  只在 r2 报：R2 workflows/c1a_cred_bare.json:55 出现像 n8n ID 的 16 位字母数字（同时含数字、大写、小写；不在白名单里也拦）
  只在 r2 报：R2 workflows/c1b_cred_upper_id.json:56 出现像 n8n ID 的 16 位字母数字（同时含数字、大写、小写；不在白名单里也拦）
  只在 r2 报：R2 workflows/c1c_cred_list.json:56 出现像 n8n ID 的 16 位字母数字（同时含数字、大写、小写；不在白名单里也拦）
  只在 r2 报：R2 workflows/c1d_cred_name_is_id.json:56 出现像 n8n ID 的 16 位字母数字（同时含数字、大写、小写；不在白名单里也拦）
  只在 r2 报：R2 workflows/c1e_cred_std_id.json:56 出现像 n8n ID 的 16 位字母数字（同时含数字、大写、小写；不在白名单里也拦）
  只在 r2 报：R2 workflows/c2a_subwf_expr.json:113 出现像 n8n ID 的 16 位字母数字（同时含数字、大写、小写；不在白名单里也拦）
  只在 r2 报：R2 workflows/c3_tags.json:157 出现像 n8n ID 的 16 位字母数字（同时含数字、大写、小写；不在白名单里也拦）
  只在 r2 报：R2 workflows/c4_node_id.json:36 出现像 n8n ID 的 16 位字母数字（同时含数字、大写、小写；不在白名单里也拦）
  只在 r2 报：R2 workflows/c5a_unknown_node_key.json:54 出现像 n8n ID 的 16 位字母数字（同时含数字、大写、小写；不在白名单里也拦）
  只在 r2 报：R2 workflows/c5b_pindata.json:158 出现像 n8n ID 的 16 位字母数字（同时含数字、大写、小写；不在白名单里也拦）
  只在 r2 报：R2 workflows/c5c_settings_unknown.json:152 出现像 n8n ID 的 16 位字母数字（同时含数字、大写、小写；不在白名单里也拦）
  只在 r3 报：R2 workflows/c1c_cred_list.json:56 键名是 id 或以 Id 结尾的字段，值像 n8n ID（16 位字母数字，同时含数字、大写、小写；不在白名单里也拦）
  只在 r3 报：R2 workflows/c1e_cred_std_id.json:56 键名是 id 或以 Id 结尾的字段，值像 n8n ID（16 位字母数字，同时含数字、大写、小写；不在白名单里也拦）
  只在 r3 报：R2 workflows/c2a_subwf_expr.json:113 键名是 id 或以 Id 结尾的字段，值像 n8n ID（16 位字母数字，同时含数字、大写、小写；不在白名单里也拦）
  只在 r3 报：R2 workflows/c3_tags.json:157 键名是 id 或以 Id 结尾的字段，值像 n8n ID（16 位字母数字，同时含数字、大写、小写；不在白名单里也拦）
  只在 r3 报：R2 workflows/c4_node_id.json:36 键名是 id 或以 Id 结尾的字段，值像 n8n ID（16 位字母数字，同时含数字、大写、小写；不在白名单里也拦）
---- c1a_cred_bare（脱敏）凭证是裸字符串
  改前 r2：退出码 2，没写文件
  改后 r3：退出码 2，没写文件
---- c1c_cred_list（脱敏）credentials 是列表
  改前 r2：退出码 2，没写文件
  改后 r3：退出码 2，没写文件
---- c1e_cred_std_id（脱敏）（第 1 轮审查）标准凭证对象带未登记的凭证 ID
  改前 r2：退出码 0，写了文件；合成 ID 留在输出里：否
  改后 r3：退出码 0，写了文件；合成 ID 留在输出里：否
  r2 输出：节点数：原始 5，脱敏后 5 | 节点名一致：是 |   - Start Spike |   - Spike Agent |   - Claude Model |   - Look Up Order |   - Probe Agent Output | 已写入 <临时目录>/samples_r3/c_sanitize/c1e_cred_std_id.r2.out.json
  r3 输出：节点数：原始 5，脱敏后 5 | 节点名一致：是 |   - Start Spike |   - Spike Agent |   - Claude Model |   - Look Up Order |   - Probe Agent Output | 已写入 <临时目录>/samples_r3/c_sanitize/c1e_cred_std_id.r3.out.json
---- c2a_subwf_expr（脱敏）子工作流 workflowId 表达式
  改前 r2：退出码 2，没写文件
  改后 r3：退出码 2，没写文件
---- c9_webhook_path（脱敏）表单路径是 UUID
  改前 r2：退出码 2，没写文件
  改后 r3：退出码 2，没写文件
---- c11_unknown_rl（脱敏）名单外参数名上的资源定位器
  改前 r2：退出码 2，没写文件
  改后 r3：退出码 2，没写文件
---- c13_free_text_id（脱敏）提示词里像 ID 的串
  改前 r2：退出码 2，没写文件
  改后 r3：退出码 0，写了文件；合成 ID 留在输出里：是
  r2 输出：脱敏后仍有残留，未写文件：白名单 ID 或主机名 0 处，像 n8n ID 的 16 位字母数字 1 个（内容不打印）
  r3 输出：节点数：原始 5，脱敏后 5 | 节点名一致：是 |   - Start Spike |   - Spike Agent |   - Claude Model |   - Look Up Order |   - Probe Agent Output | 已写入 <临时目录>/samples_r3/c_sanitize/c13_free_text_id.r3.out.json
```
