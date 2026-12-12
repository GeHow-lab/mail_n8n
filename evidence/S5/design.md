# S5 设计记录：`03 Draft Review`

执行记录用 #1、#2 这样的序号指代，和 `runs.md` 一致；写操作用 W1 到 W3，和 `n8n_writes.md` 一致。

## 1. 探路弄清的四件事（简报第 6 节第 3 点，执行 #1）

骨架是 `Review Form`（表单触发，三个字段）→ `Build Message`（Set，把收到的键名列成提示文字）→ `Show Result`（Form 节点，操作 `completion`），没有数据表节点。经连接器提交一次，`formData` 里除了 `draft_id`、`decision`、`note` 之外，还故意多放一个按标签写的键 `Draft ID`。

1. **`formData` 的键怎么对应字段**：键就是字段的 `fieldName`（`draft_id`、`decision`、`note`），值原样出现在触发节点的输出里，另外多两个键 `submittedAt`、`formMode`（值是 `mcp`）。按标签写的键 `Draft ID` 不会对上字段，也不报错，只是原样多出一个键。证据：`runs.md` #1，提示文字是 `Keys received: submittedAt, formMode, draft_id, Draft ID, decision, note`。
2. **必填和下拉选项在连接器提交时有没有校验**：没有。空编号（#4、V7 #15）和表单外的决定（`Hold` #5、`Delete` V8 #16）都送进了工作流，触发节点的输出里就是送进去的值；少一个键也行（#7 没有 `note` 键）。所以工作流自己判空编号和决定（第 2 节第 1 点），连接器提交和浏览器提交都靠这一层拦。浏览器里的表单自己会不会拦，执行者没开浏览器，不知道（`acceptance.md` 的"不保证"）。
3. **执行以什么状态结束**：停在结束页 `Show Result`，执行状态 `waiting`，等到 3000-01-01（无限期），`Show Result` 之前的节点都是 `success`。结束页要等浏览器来取。我停手问了监工，监工选了方案 A（`brief_addendum1.md`）：结束页照留，判据改成"停在 `Show Result`、之前的节点都成功"。16 次执行都是这样（`runs.md`）。
4. **执行记录里看不看得到提示文字**：看得到。结束页之前那个节点的输出里有 `title`、`message` 两个字段（#1 里是 `Build Message`，定稿后是 7 个 `Message` 节点之一），`Show Result` 的输入也是这两个字段。`runs.md` 里的标题和正文就是从执行记录里照抄的。

## 2. 设计决定（简报第 7 节）

1. **节点怎么排、怎么判"正好一行"**：按"先判输入、再查表、再判查到的、再改、再确认、再写日志"排成一条主线，见 `export.md` 第 3 节的节点表。
   - `Read Input`（Set）把三个字段收成字符串（缺键或 `null` 当空字符串，所以 #7 没有 `note` 键也能走），算出 `new_status`（`Approve` → `approved`，`Reject` → `rejected`，别的 → 空）、`run_id`、`reviewed_at`。`run_id` 的表达式照抄 `01 Triage & Draft` 的 `Start Run`；`reviewed_at` 在这里只算一次，后面改草稿和写日志都引用它，所以 `logged_at` 和 `reviewed_at` 一定相同。
   - `Check Input`（Switch，没有开"送到所有满足的口"这个选项，按我对 n8n 的理解只走第一个满足的口；两个条件都满足的输入没有实际跑过）：编号去掉首尾空白后为空 → `Message Missing Id`；`new_status` 为空 → `Message Unknown Decision`；其余 → `Find Draft`。先判空再查表，空编号不会退化成不带条件取全部行。
   - `Find Draft`（数据表取行，`draft_id` 等于提交的编号，取全部匹配行，没有行也往下走）。
   - `Count Matches`（Set，只跑一次）：在取回的行里再用 JavaScript 的 `===` 数一遍 `draft_id` 和提交的编号完全相同的行，取出第一行的 `draft_id`、`email_id`、`status`。没有行时数据表节点会吐出一个空的项（#2、V3 #11 的执行记录），靠这一步数成 0；数据表那一侧的等于比较是否区分大小写，我没查，这一步不依赖它。
   - `Check Draft`（Switch）：0 行 → `Message Not Found`；多于 1 行 → `Message More Than One`；状态不是 `pending_approval` → `Message Not Pending`；其余 → `Update Draft`。
   - 用 Set、Switch、If，没有 Code 节点（简报 6.12）。
   - **拒绝的路径汇到一个结束页**：7 个 `Message` 节点各算 `title`、`message`，全部接到同一个 `Show Result`。结束页只显示这两个字段（`completionTitle`、`completionMessage` 是 `{{ $json.title }}`、`{{ $json.message }}`），`respondWith` 是 `text`，不跳转。只有一个结束页，`check_review.py` 查"结束页没有出边"也简单。
   - 拒绝的提示不把表单原文显示回去：`Message Not Found`、`Message Missing Id`、`Message Unknown Decision`、`Message More Than One` 是固定文字；`Message Not Pending` 里的编号和状态、`Message Done` 和 `Message Not Updated` 里的编号，都取自 `Count Matches`（表里查到的那一行）；`Message Done` 里的状态是本次写进去的 `approved` 或 `rejected`。
2. **表单的标题、说明和键**：标题 `Review a draft reply`；说明一句话讲清"只有 `pending_approval` 的能批、不发送、只记录"。字段名 `draft_id`、`decision`、`note`，和表的列名、`formData` 的键一致，少一层对应。`Draft ID` 的占位文字用 contract 6.5 的示例编号。路径 `draft-review`，不加 n8n 的署名。
3. **怎么确认"确实改了一行"再写日志**：探路之后查了数据表节点改行的参数；调试时看清了，改行之后节点返回改过的行（改之后的值，带系统列 `id`、`createdAt`、`updatedAt`，#6 的执行记录）。`Update Draft` 设了"没有行也往下走"，所以改了 0 行时也会吐出一个空的项。`Updated One Row?`（If，只跑一次）要求：返回正好 1 项，且这一项的 `draft_id` 等于查到的编号、`status` 等于 `new_status`、`reviewed_at` 等于本次算出的时间。满足才走 `Write Log` → `Message Done`；不满足走 `Message Not Updated`，不写日志。
4. **`Update Draft` 的写法**：照 `01 Triage & Draft` 的 `Mark Processed`：条件要全部满足，筛选是 `draft_id` 等于 `Count Matches` 查到的值（不取表单原文）且 `status` 等于写死的 `pending_approval`；只写 `status`、`reviewed_at`、`review_note` 三列。`status` 条件让"查到时是待批准、改的那一刻已经不是"的情况改 0 行，走 `Message Not Updated`。
5. **`Write Log`**：照 contract 第 4 节 "Review row" 逐列写；空的几列写成表达式 `{{ '' }}`，`duration_ms` 写 `{{ 0 }}`（数字），`event` 写死 `review`，`status` 写死 `ok`。T0 到 T1 的比对逐列核过（`rows/compare.md` 第 3 节）。
6. **`check_review.py` 和证据脚本**：
   - `scripts/check_review.py`：只读导出，查简报 S5-4 列的几件事加"结束页没有出边"（`review_check.md`）。表名必须写死、（表，操作）只认三对，所以表名改错、筛选少了 `status`、加了模型节点都会报。
   - `evidence/S5/review_bad_samples.py`：从导出改一处生成 3 个坏样本到临时目录。
   - `evidence/S5/make_rows.py`：把读表的原始回复去掉系统列，存成 `rows/*.json`。
   - `evidence/S5/compare_rows.py`：四组比对和 S5-1 的逐列判定，生成 `rows/compare.md`，有一处不对就退出 1。
   - `evidence/S5/make_runs.py`：从执行记录原文生成 `runs.md`，只抄时间、提交的字段、状态、运行的节点、提示文字，V1 到 V8 和简报第 5 节的应有结果比。
   - `evidence/S5/node_table.py`：导出的节点表（`export.md`）。
   - 冻结比对沿用 `evidence/S4/freeze_compare.py`。
7. **调试试了哪些输入**：先用不写表的输入把拒绝路径走一遍：不存在的编号 E-998（#2）、已转人工的 E-019（#3）、空编号（#4）、决定 `Hold`（E-020，#5）。都对了，再用调试用的待批准草稿试接受的路径：批准 E-009（#6）、退回 E-010 并且不带 `note` 键（#7，看缺键时备注写成空）。最后把 E-009 再提交一次（#8），看已批准的被拒。已转人工的 E-019（#3）、E-020（#5）各用了一次，都没写表；调试用的待批准草稿只用了 E-009、E-010，E-011、E-012 没碰过。

结构定稿以后（W3）没有再改工作流：调试的 7 次都在 W3 之后，结果都符合预期，所以 W3 的版本就是定稿。

## 3. 没测到的两条路径

- `Message More Than One`（同一个编号查到不止一行）：`demo_drafts` 里每个编号只有一行，不能为了测它往表里加行（简报护栏 11），所以没测。这条路径的判法只有 `Check Draft` 第 2 个口的一个比较，读导出可以核对。
- `Message Not Updated`：走这条路径的条件是 `Updated One Row?` 不成立，即 `Update Draft` 返回的不是正好 1 项，或者这一项的 `draft_id`、`status`、`reviewed_at` 有一个和预期不同（返回行的 `review_note` 不看）。一个会触发它的例子是两次提交同时进行：查到时是待批准，改的那一刻已经不是，`Update Draft` 改 0 行、只吐出一个空的项。这条路径没有实际跑过。

## 4. contract 的修改（简报第 7 节第 6 点）

改了两处，`python3 scripts/check_data.py ; echo "exit=$?"` 退出 0（`acceptance.md`）。

1. **第 7 行的状态说明**：`sections 1–9 are decided` 改成 `sections 1–10 are decided`，句末加一句：第 10 节（审批表单）是在人工批准这一阶段定的，和 `workflows/03_draft_review.json` 一致。理由：新加了第 10 节。
2. **新加第 10 节 "Review form"**：三个字段的表；7 种情况各自的标题和正文（照抄导出里 7 个 `Message` 节点的文字，可变部分写成 `<draft_id>` 这样的占位）、各写哪张表；接受时 `Update Draft` 改哪一行、写哪三列，`Write Log` 什么时候写（`Updated One Row?` 的条件逐项写：返回正好 1 行，且 `draft_id`、`status`、`reviewed_at` 和预期相同，返回行的 `review_note` 不核对；不成立走 `Message Not Updated`）、`logged_at` 和 `reviewed_at` 相同；未发布时怎么用；"不保证"7 条：简报第 0 节的 6 条照写，加上简报补充 1 要求的一句（经连接器提交的执行不会以 `success` 结束，会停在结束页）。理由：简报第 7 节第 6 点要求的内容。第 4 节和 6.5 原来就写了审批行和状态的规定，这次照它做，没有改。

## 5. 已知局限

- 经连接器提交的执行都停在 `Show Result`（`waiting`），本阶段留下 16 条这样的执行，连接器停不掉也删不掉，清不清由用户在界面里定（简报补充 1 第 4 点）。写表都在结束页之前，这些执行以后被浏览器取走或被人停掉，也不会再写表。
- 改草稿和写日志是两步：改完草稿、写日志之前出错，会留下"草稿已改、没有日志行"。不保证（contract 第 10 节）。
- 编号不归一化：前后带空白、大小写不同按查不到处理（`Check Input` 判空时去掉空白，但查表用原文）。
- 备注不检查内容和长度。
- `Message More Than One`、`Message Not Updated` 两条路径没有实际跑过（第 3 节）。
- 浏览器里表单页和结束页的样子、浏览器自己的必填和选项校验，执行者没看过。
