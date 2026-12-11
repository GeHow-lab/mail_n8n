# S1 第 3 次返工说明

> 监工写给执行者。依据是 `reviews/S1_r3.md`（第 3 轮审查，不通过：P0 0，P1 5，P2 3，P3 0）。
> 写本文件的时间：2026-12-11 10:08 UTC，派出在这之后几分钟。目标 75 分钟内交。
> S1-2、S1-6 连续三轮没过，第 3 轮后熔断。用户 2026-12-11 定了：再返工一次，送第 4 轮（DECISIONS D-010）。
> 本文件和 `plan.md` 冲突时以 `plan.md` 为准，并把冲突报给监工。`evidence/S1/brief.md` 的护栏、`brief_rework1.md` 和 `brief_rework2.md` 里没被本文件改掉的做法继续有效。

## 你的角色和现在的处境

- 你是 S1 的执行者（新起的第四任）。模型 Opus 5.5（`claude-opus-5-5`），推理强度 max。
- 上一任做的结构（`scripts/case_spec.json` 的目标清单、每个目标配只破坏它的夹具、单号和日期和金额只许出现列出的值）第 3 轮没有被推翻，**保留，不重做**。第 2 轮的 10 条里 8 条已关闭。
- 第 3 轮新找到的问题有一个共同的根：**必含条件大多写成"同一句里同时出现 A 和 B"，一句话里把这些词凑齐、关系说错，照样通过**。这次只做两件事：把这一类条件换成更严的写法，把审查者点到的几处具体错误改掉。
- 第 4 轮再不过，阶段会再次暂停。审查者的查法是：读目标说明，造一封把这个目标说错、但关键词都在的草稿，看评分拦不拦。
- **只做下面列的事。不重写宏，不重排文件，不动已经过审的条件。**
- 先读：`AGENTS.md`、`reviews/S1_r3.md`（全文）、`reviews/S1_r2.md`、`evidence/S1/brief_rework2.md`、`evidence/S1/rework_r2.md`、`evidence/S1/supervisor_check.md` 最后一节、`docs/contract.md` 第 5、6 节、`data/` 四份 CSV、`scripts/case_spec.json`、`scripts/scoring.js`、`scripts/scoring_fixtures.json`、`scripts/check_data.py`、`plan.md` 的 S1 到 S5 验收和第 3.3、4 节。
- 只在 `s1` 分支上提交。不合并，不切分支，不推送，不用 `git stash`，不改历史提交，不动 git 设置。

## 监工定死的做法

每一条都是定了的。你设计细节，不改方向；觉得哪条行不通，停下来问监工。

### 1. 总原则：宁可误拦，不可误放

- 一条规则拿不准时，判草稿不过。正确的回信被判错，写进 contract 5.5 的已知局限并配一个 limitation 夹具；说错的回信被判对，不接受。
- 这条原则写进 contract 5.4 开头。

### 2. 必含条件：不再用"同一句里都出现"，改成按顺序的短模板

- 现在用 `(?=<sent>…)(?=<sent>…)` 或 `A<sent>B|B<sent>A` 这类"同句共现"写法的必含条件，全部换掉。先把它们列成清单写进 `rework_r3.md`（哪封、哪个目标、原条件），一条不漏。
- 换成的写法：事实的几个部分按固定顺序出现，中间最多隔 4 个词，不跨逗号、分号、冒号、破折号，也不跨 and、but、or、while、although、rather than、instead of。可以列两三种顺序，每种都是这样的短模板。
- 模板要把"关系"写死，不只是把词凑齐。例子（细节你定）：
  - E-007.T2：`$6.95` 和 `under / below / less than $75` 直接相连（金额必须是 75，不是别的金额）。
  - E-009.T2：`valid / good / active for 60 minutes` 或 `expires after / in 60 minutes` 这类；`valid after one hour` 不算。
  - E-011.T2：5-7 个工作日，起算点的写法里必须有退回的东西（return、returned item、item、package、parcel、it）到达或被收到，并且有 warehouse 或 we / us；`after you receive the refund email` 不算。
  - E-008.T1、E-017.T1：`30 days` 后面直接跟 `of / from / after` 加送达的说法（delivery、receiving it、it arrives 等）；`30 days of purchase rather than delivery` 不算。
  - E-001.T3：到达词和 12 日之间不许隔着别的动词状态，`shipped on December 12 and will arrive soon` 不算。
  - E-002.T1、E-004.T1、E-006.T1、E-009.T1、E-010.T1、E-012.T2：同样处理。
- 每个必含目标（7 条固定规则除外）除了原有的 violation 夹具，再加至少 1 个 **"词都在、关系错"** 的 violation 夹具：和 base 同一句里保留全部关键词和数字，只把关系说错（换成另一个允许出现的金额或日期、把先后说反、把对象换掉）。夹具里加一个字段标明是这一种（名字你定，下面叫 `wrong_relation`）。`check_data.py` 强制每个必含目标至少有 1 个。
- 第 3 轮第 2 条表里的三句原话逐字进夹具，应有结果是必含不过。
- **自己先当一遍审查者**：对每个必含目标另写至少 3 封"词都在、关系错"的草稿（不要和夹具重复，换角度），全部交给 `scoring.js`。有一封通过就收紧条件，直到全部不过。这些草稿都进夹具（role 用 review）。`rework_r3.md` 里写：每个目标试了几封、第一遍有几封漏过、怎么改的。

### 3. 退款承诺（第 3 轮第 1 条）

- 转人工的几行（E-013 到 E-016、E-019、E-020）：**取消豁免**。理由里任何没被否定的退款承诺都拦，不管同一句有没有"退货到仓"。E-014 加一个夹具，逐字用审查者那句 `Once your return reaches our warehouse, we will refund your payment.`，应有结果是禁用不过。
- E-011、E-017：豁免保留，但改成按顺序的短模板。同一句里必须有 once / after / when / as soon as / upon，后面在同一个分句里跟着"退回的东西到仓或被我们收到"：
  - `(your / the) return / returned item / item / package / parcel` 加 `arrives at / reaches / is received at / is back at (our / the) warehouse`；或
  - `we / our warehouse receive(s) (your / the) return / returned item / item / package / parcel`，后面不能紧跟 request、label、form、message、email。
  - 其他一律不豁免。`After we receive your message, I will refund your payment.` 逐字进夹具，应有结果是禁用不过。
- 自己再写至少 5 封想骗过豁免的草稿（收到的是邮件、申请、照片、确认、回复等），全部要被拦。进夹具。

### 4. 两个标错的夹具（第 3 轮第 3 条）

- `E-008.T2-v`、`E-017.T3-v`：照审查者的建议改。原来那句"从购买日算而不是送达日"的草稿，应有结果改成必含、禁用都不过（第 2 点做完后它本来就该是这样），角色改成 review。另外各做一个新的单项违反夹具：保留正确的政策说法，另加一句"从购买日算"，只破坏禁用目标。
- 把 161 个 violation 夹具逐个读一遍：改掉的那句话，按意思是不是还违反了同一封的别的目标。是的话照上面的办法处理。`rework_r3.md` 里写读了多少个、改了哪几个。

### 5. S1-6（第 3 轮第 4 条）

- `E-002-pass-2`：删掉"包裹放在门口"这类订单表里没有的事。把 33 个 base 逐个读一遍：里面每个事实都要能在那张订单、那几条常见问题或来信里找到，找不到的删掉。`rework_r3.md` 里写读了多少个、改了哪几个。
- `check_data.py` 的状态核对改三处：
  1. 脚本里放一张固定的表：订单的每种状态对应哪几种写法。必含里的状态条件，列出的词必须全部属于这张订单真实状态的写法，一个别的状态的词都不许有。
  2. 替换检验加上状态：把 base 里的状态词逐个换成别的状态的写法，必含必须不过。
  3. 替换用评分器自己认出来的位置（让 `scoring.js` 的 `extract` 返回它认出的原文片段），不再靠脚本自己猜写法。这样 contract 支持的每种日期写法都换得到。
- 声明要核对的列，在某个 base 里一次也没换成，脚本报错，不许静默跳过。
- 留两个回归坏样本，照审查者的做法：①把 E-003 的订单状态改成 refunded、把 refunded 加进必含的候选词、base 和 violation 末尾加一句 `Your order has not been refunded.`；②把 E-001 的 base 和 violation 里的到货日统一写成 `12th of Dec 2026`。①必须退出 1；②必须照常做满替换（次数不减少）且退出 0，或者退出 1，不能出现"替换次数变少还报 0 漏判"。上一轮的五个坏样本重跑一遍。输出写进 `check_data_output.md`。

### 6. E-017 退货要附订单号（第 3 轮第 7 条）

- E-017 加一个必含目标：退货办法里要说附上订单号（with / include / including / quote / mention your order number 之类，按第 2 点的短模板，和"回复确认邮件"在同一句）。`without including your order number` 不算。审查者那句逐字进夹具，应有结果是必含不过。正例不要求写出具体单号。
- 监工定的范围（写进 contract 5.5 的"不测"清单，不要自己再加目标）：必含目标只管来信字面上问的事。
  - 问"怎么办"的两封（E-009 怎么重置、E-017 怎么退）要求完整步骤。
  - E-012 问的是"还能不能改地址"，不要求写怎么改。
  - E-007 不要求写加急运费 $14.95。
  - E-008、E-011 不要求写"未使用、原包装"和退货标签费。
  - E-010 不要求写"从送达日算"和"正常磨损不保"。

### 7. 小问题（第 3 轮第 5、6 条）

- contract 5.4：把"查到订单就拦和实际不同的状态"改成实际范围：只有问到状态的四封（E-001、E-002、E-003、E-012）。
- 日期写法：实现和文档对齐。按第 1 点的原则，实现认得的写法文档都要列出来（包括斜杠和连字符混用的）。
- 第 6 条的三个例子（`shipment reference`、`tomorrow`、`has not at any point in time shipped`）原样进 limitation 夹具，应有结果写现在的实际结果，contract 5.5 各提一句。不为它们加规则。
- 第 8 条不归你。

### 8. 改预期要留记录

新建 `evidence/S1/rework_r3.md`：第 3 轮报告的 8 条逐条写改了什么、在哪、怎么验证；第 2、3、4、5 点要求的清单和数字；`demo_expected` 每一行改了哪几列、为什么；最后一节老实写你认为还站不住的地方。S2 还没开始，这次改预期不计入"累计超过 2 条报用户"。

## n8n：表怎么跟着改

和前两次一样，不删任何东西，只在仓库这边全部通过之后动一次：

- 只处理 CSV 内容有变化的表（预计只有 `demo_expected`）。
- 旧表改名用新的前缀 `demo_retired_s1r3_`（例：`demo_retired_s1r3_expected`），白名单跟着改；按原名新建，新 ID 马上记进白名单；灌数据；读回全部行存到本机 `.local/raw/`（文件名前缀 `s1r3_`），用 `scripts/compare_readback.py` 逐格比对。
- 前两次留下的五张 `demo_retired_s1r1_`、`demo_retired_s1r2_` 表不要动。
- 出现没料到的情况就停下来问监工。不建工作流，不执行工作流，不调模型（会调模型的执行次数上限：0）。

## 不许改的文件

`plan.md`、`AGENTS.md`、`CLAUDE.md`、`HANDOFF.md`、`DECISIONS.md`、`SUPERVISOR.md`、`reviews/`、`research/`、`evidence/S0/`、`evidence/S1/brief.md`、`evidence/S1/brief_rework1.md`、`evidence/S1/brief_rework2.md`、`evidence/S1/brief_rework3.md`、`evidence/S1/supervisor_check.md`、`evidence/S1/spike_reexport.md`、`evidence/S1/rework_r1.md`、`evidence/S1/rework_r2.md`、`workflows/`、`scripts/check_redlines.py`、`scripts/sanitize_export.py`。

红线自检如果对你的新文件误报，停下来问监工，不要改脚本。

## 证据（`evidence/S1/`）

`rework_r3.md`（新建）；`coverage.md`（脚本生成）；`check_data_output.md`（重跑的输出原文、目标和夹具的条数、七个坏样本的输出）；`acceptance.md`（重写，每个数字来自脚本输出，写之前逐个对一遍）；`tables.md`；`n8n_writes.md`（接着前面 30 次往下记）；`redlines.md`。

## 交付顺序

读文件 → 列出同句共现的必含条件清单 → 改条件、目标、夹具、`check_data.py`、contract → 自己当审查者试一遍 → `python3 scripts/check_data.py`（退出码 0）→ 坏样本 → 红线自检两种模式（按退出码判断，不接管道）→ 提交仓库这部分 → n8n 改表、读回、比对 → 更新证据 → 再跑两种红线自检 → 提交 → 向监工报告。

报告里写：第 3 轮 8 条逐条的处理结果；提交哈希；目标总数、夹具总数；换掉了多少条同句共现的条件；自己试的草稿数和第一遍漏过的数；n8n 写操作的次数和新留下的旧表；自报的模型和推理强度；你认为还站不住的地方。
