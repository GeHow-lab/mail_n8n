# pairing_fix 简报（给执行者）

> 监工 2027-01-01 12:31 UTC 写。这不是 `plan.md` 里的阶段，是制作做完以后的一次修复，用户 2027-01-01 给的任务书定了范围和验收（PF-1 到 PF-7，第 6 节照抄）。三层分工照 `plan.md` 第 3 节：你改文件、跑测试、留证据；监工抽查；Codex 审查。

## 0. 这次保证什么、不保证什么

保证（都只在下面这个条件里成立：本机 Docker 里一个临时的 n8n 3.6.5、假模型、假数据）：

1. 修之前的 `01 Triage & Draft` 按场景 A 跑，看得到配错（PF-1）。
2. 修之后，场景 A、B、C、D 各跑一次，每封邮件的结果、草稿、日志、"已处理"标记都在自己名下，不重复、不遗漏（PF-2、PF-3）。
3. 原来的 20 封在修之前、修之后各跑一次，写进表的内容除了编号、时间、耗时逐行相同（PF-4）。
4. `workflows/01_triage_and_draft.json` 和 `3f8fbcb` 的差别只有第 3 节的 13 处；另外三份导出没有改动（PF-5）。
5. README 和合同里讲到这件事的每一句话，修完以后都成立，每一句有出处（PF-7，第 7 节）。

不保证（照实写进 `acceptance.md` 的"没测到"）：真模型下的表现；别的 n8n 版本（最终复测跑在 n8n Cloud 3.5.8 上）〔监工更正，2027-01-01，审查第 1 轮 P0-5：括号里这句没有出处。有记录的只是 2026-12-14 在设置页上看到的版本是 3.5.8（`evidence/S6/brief_part2c.md`）；2026-12-13 最终复测那天跑的是哪个版本，没有记录。原句留着不删，以这条更正为准。〕；第 5 节四个场景以外的顺序和组合（比如连着两封不经过 AI 的、模型出错的邮件夹在中间）；`02`、`03`、`99` 三个工作流；用户现有 n8n 里的那份 `01`（这次不动它）。

## 1. 你的角色

- 你是"执行"。模型 Opus 5.5（`claude-opus-5-5`），推理强度 xhigh（理由：要自己写一个能让 agent 节点真的调工具的假模型，还要改 README 里逐字被检查的句子，想不全后面要返工）。报告里自报你实际的模型和推理强度，取自启动你的命令行参数或派活信息。
- 开工先读：`AGENTS.md`；`HANDOFF.md` 的"本机 n8n"一节和未关问题表里的 Q8、Q20；`plan.md` 的 3.3、3.4、4.3；`DECISIONS.md` 的 D-009；`docs/contract.md` 的第 1、2、3、4、6、7、8 节；`README.md` 的 Adapting it to your setup、Import、Known limitations 三节；`scripts/check_readme.py` 和 `evidence/S6/check_part2_sentences.py` 开头的说明；`evidence/S6/readme_numbers.md` 开头。别的用到再查，不要通读以前阶段的证据和审查报告。
- 工作目录就是当前仓库，分支 `fix-pairing` 已建好并已切到（从 main `3f8fbcb` 开出）。只在这个分支上提交。不合并，不切分支，不推送，不用 `git stash`，不改历史提交，不动 git 设置。提交用 `git add <具体文件>`，不用 `git add -A`。**每次提交前面加 `TZ=UTC`**（`TZ=UTC git commit …`，D-030：提交时间写成 UTC）。提交说明末尾照以前的做法加 Anthropic 的署名行；那个地址不写进任何文件。
- 不进仓库的东西（临时 n8n 的账号、密码、API key、各种 ID、原始执行记录）放 `.local/pairing_fix/`。

## 2. 问题，先重现再改

`01 Triage & Draft` 在循环里用 `$('Pre-check').item` 和 `$('Triage Result').item` 取"当前这封"。另一个对话 2027-01-01 报告：同一批里，前面有一封没经过 AI（正文为空，或超过 4,000 字符），后面有邮件用过工具时，会取到更早的某一封；结果是回复记到别的客户名下，真正的那封没有草稿，也没标成已处理。那个对话用的是假模型、假数据、n8n 3.6.5。这段话是别的对话的报告，监工没有核过。

**先自己重现（PF-1），再改文件。重现不出来就停下来报监工，不要照改**：`workflows/01_triage_and_draft.json` 保持原样，把做过什么、每封的实际结果照实交上来。判断"重现不出来"之前先确认三件事：假模型那一轮真的让工具节点跑了；容器里的版本是 3.6.5；邮件是按场景 A 的顺序处理的。

原来的 20 封测试邮件里没有这类邮件（`data/demo_inbox.csv`：正文 76 到 362 个字符，没有空的；监工用脚本数过）。

## 3. 改什么

只改 `workflows/01_triage_and_draft.json`，两种写法，按 `3f8fbcb` 数共 13 处（监工数过，对得上）：

| 节点 | 原来 | 改成 | 处数 |
|---|---|---|---|
| `Agent Result`、`Agent Error Result` | `$('Pre-check').item.json` | `$('Pre-check').first().json` | 各 1 |
| `Write Log` | `$('Triage Result').item.json` | `$('Triage Result').first().json` | 10 |
| `Mark Processed` | `$('Triage Result').item.json` | `$('Triage Result').first().json` | 1 |

- 直接改这个文件的文字（两种字符串的整体替换），不经过任何 n8n 导出，不重新排版，文件别的字节不变。
- 两个代码节点里的 `try / catch` 保留，不顺手整理（改完以后两个分支一样，就让它一样）。提示词、路由、计分、布局、**便签的文字**都不动。
- 便签里有几句话讲"through the item link"（`Note Core`、`Note Output`、`Note Log`），修完以后和做法对不上。**这次不改便签**（PF-5 只许 13 处），在 README 的新条目里照实写（第 7 节）。
- 照这 13 处改完以后 PF-2 或 PF-3 不过：停下来报监工，不要自己换别的改法。

## 4. 临时 n8n

1. 用本机已有的镜像 `n8nio/n8n:3.6.5`，**不下载任何镜像**（`docker run` 加 `--pull=never`），不装 npm 包，不装社区节点。
2. 新开一个容器和一个新数据卷，**名字都叫 `n8n-pairing-test`**，都打上标签 `purpose=pairing_fix`。端口只绑 `127.0.0.1`，选一个没人用的（`5678`、`5679` 已经被占；先 `lsof -nP -iTCP:<端口> -sTCP:LISTEN` 看）。不加 `--restart`。关掉对外的请求（诊断、版本提醒、模板之类的环境变量）。
3. **现有的容器 `n8n`、`n8n-rehearsal` 和数据卷 `n8n_data`、`n8n_rehearsal`：不停、不改、不进去读**（不 `exec`、不 `cp`、不 `logs`、不 `inspect`、不挂载，不访问 `5678`、`5679` 端口）。本机别的容器和数据卷（几个数据库）也不碰。
4. docker 只许做这些：对 `n8n-pairing-test` 这一个容器 `run`、`exec`、`cp`、`logs`、`inspect`、`stop`、`start`；对同名数据卷 `volume create`、`volume inspect`；只读的 `docker ps -a`、`docker images`、`docker volume ls`。**不用任何 `prune`，不 `pull`，不 `build`，不建网络。**`rm` 和 `volume rm` 只在第 5 点那一种情况里用。
5. **你不删容器和数据卷**，交付时让它留着、开着：监工要从里面读执行记录，证据存好以后由监工删。中途确实要推倒重来（只限 `n8n-pairing-test` 这一个容器和同名数据卷），先核对名字和标签，做完记进 `writes.md`；算数的 7 次执行（第 5 节）必须都留在交付时的那个实例里。
6. 在临时 n8n 里照 `docs/contract.md` 第 6 节和第 4 节建 7 张演示表（列名和类型照合同）。`demo_orders`、`demo_faq`、`demo_expected` 的行来自 `data/` 下的 CSV。用什么办法建表、装行、导入工作流、触发执行由你定（容器里的命令行、它自己的接口都行），每一步记进 `writes.md`。所有者账号用 `example.com` 的假邮箱和一个随手的密码，只记在 `.local/pairing_fix/`。
7. 模型节点连你写的本机假模型（第 5 节）。凭证是临时 n8n 里新建的一个 Anthropic 凭证：密钥填一个一看就是假的字符串（不要长得像真密钥），地址填假模型的地址。用户在任务书里写明了这一步不用他来填。**不连真模型**：假密钥加上假地址，万一配错也只会报错，不会花钱。
8. 假模型跑在哪里由你定：放进这一个容器里跑，或者在 Mac 上起一个只听 `127.0.0.1` 的进程。不新开容器。只用 Node 或 Python 的标准库。交付时它可以停掉。
9. 不调任何 n8n 连接器的工具（`n8n-local` 和 claude.ai 的 n8n 连接器连的都是用户的实例），不用 n8n 自带的 AI，不开浏览器。
10. 给监工留一个只读办法：在 `.local/pairing_fix/supervisor_read.md` 写清怎样只读地取到某一次执行的完整记录（命令原文、要用的地址和 key 放在哪个文件、7 次算数的执行各自的编号）。

## 5. 测试怎么跑（监工在任何一次执行之前定的，不换）

### 5.1 被测的工作流

- **修之前**：`git show 3f8fbcb:workflows/01_triage_and_draft.json`。**修之后**：`fix-pairing` 上改完的那份，交付时提交的文件必须和跑测试时用的逐字节相同（记 sha256）。
- 测试副本 = 仓库里的文件 + 只为测试加的东西。**只许加一样：`Claude Model` 节点上的凭证引用**（假地址、假密钥在凭证里，不在节点参数里），外加 n8n 导入时必须有或自己加的工作流级元数据（编号、名字、`active: false` 之类）。`Test Settings` 不改。节点参数、代码、连线、位置一个字都不动。还需要别的改动才能跑，先停下来问监工。
- 用脚本从仓库文件生成测试副本（存进 `evidence/pairing_fix/`），并留下两样核对：脚本生成的副本和仓库文件比，只多了上面许的东西；从临时 n8n 读回来的那份和副本比，各节点的名字、类型、版本、参数、位置和全部连线相同。**这些测试用的改动不写回 `workflows/`。**

### 5.2 假模型

- 固定输入给固定回答：按用户消息里的 `email_id` 查一张写死的回答表（存成文件）。表里没有的 `email_id` 直接回错误，不给默认回答。
- 该查订单、查 FAQ 的邮件，第一轮回的是工具调用，**由 n8n 真的去跑 `lookup_order` 或 `search_faq` 节点**，拿到工具结果以后再回最后的答案。不许在假模型里伪造工具结果。
- 每收到一个请求记一行（时间、`email_id`、回的是工具调用还是最后答案、工具名和参数），整份请求记录存进证据。它用来证明：哪几封到过模型、哪几封没到过、各调了什么工具。
- 每封最后答案的正文里带上这封客户的名字和一句只属于这封的话，配错时读表就看得出来。

### 5.3 邮件和场景

四封测试邮件（都是假数据；发件地址一律 `example.com`）：

| 编号 | 发件人 | 内容 | 假模型怎么答 | 应该的结果 |
|---|---|---|---|---|
| Z-1 | `Nora Quill`，`nora.quill@example.com` | 正文为空（场景 D 里换成超过 4,000 字符的正文，用脚本生成） | 不该收到这封 | 不经过 AI，转人工（`escalate`，`status` 是 `preflight_escalated`），有日志 |
| Z-2 | `Hattie Lorne`，`hattie.lorne@example.com` | 问运费（主题和正文照 `E-007`） | 先调 `search_faq`（`topic` 是 `shipping`），再答 | 草稿在 Z-2 名下 |
| Z-3 | `Mara Velloway`，`mara.velloway@example.com` | 问订单 `ORD-10412`（主题和正文照 `E-001`） | 先调 `lookup_order`（`ORD-10412`），再答 | 草稿在 Z-3 名下 |
| Z-4 | `Omar Treadwell`，`omar.treadwell@example.com` | 问退货政策（主题和正文照 `E-008`） | 先调 `search_faq`（`topic` 是 `returns`），再答 | 草稿在 Z-4 名下 |

处理顺序由 `received_at` 定（`Select Emails` 按它从早到晚排），各场景里每封隔一分钟：

| 场景 | 顺序 |
|---|---|
| A | Z-1（空）、Z-2、Z-3、Z-4 |
| B | Z-2、Z-1（空）、Z-3、Z-4 |
| C | Z-2、Z-3、Z-4、Z-1（空） |
| D | Z-1（超过 4,000 字符）、Z-2、Z-3、Z-4 |

### 5.4 算数的 7 次执行

| 次 | 版本 | 邮件 | 对应 |
|---|---|---|---|
| R1 | 修之前 | 场景 A | PF-1 |
| R2 | 修之后 | 场景 A | PF-2 |
| R3 | 修之后 | 场景 B | PF-3 |
| R4 | 修之后 | 场景 C | PF-3 |
| R5 | 修之后 | 场景 D | PF-3 |
| R6 | 修之前 | `data/demo_inbox.csv` 的 20 封 | PF-4 |
| R7 | 修之后 | 同上 20 封 | PF-4 |

- 每次执行之前的状态：`demo_drafts`、`demo_run_log` 是空的；`demo_inbox` 里正好是这次的邮件，`status` 都是 `pending`、`run_id` 为空；`demo_orders` 30 行、`demo_faq` 12 行不变。执行前后各把三张会被写的表读出来存成文件（不带系统列 `id`、`createdAt`、`updatedAt` 的值也行，但行的先后顺序要留着）。
- R1、R6 在改 `workflows/01_triage_and_draft.json` 之前跑。
- 调试可以多跑，每一次都记进 `runs.md`（没成的也记），不许从几次里挑好看的：算数的就是上表这 7 次各自的第一次成功跑完的执行；哪一次因为环境的毛病要重来，两次都留着并写明原因。
- R6、R7 的 20 封回答表由你定。建议照 `evidence/S6/retest2/` 里最终复测的记录给（哪封调了哪个工具、最后答了什么），让调工具的分布和真的那一轮一样；不要求和那一轮的行相同。`Test Settings` 里 `tool_fault_email_ids` 是 `E-020`，照原样留着，`E-020` 出来是什么就记什么。

### 5.5 怎么判

写一个比对脚本（存进 `evidence/pairing_fix/`，只用标准库，吃的是存下来的表和请求记录，不连 n8n，审查者能离线重跑），退出 0 是过，1 是不过：

- **PF-2、PF-3（每个场景）**：四封每封正好 1 行草稿、1 行日志；`demo_inbox` 里四封都是 `processed`、`run_id` 是这一次的；每封的草稿行和日志行里 `email_id`、`draft_id` 的后半截、`route`、`status`、草稿主题和正文、`reason`、`tools_used`、`tool_calls`（调了哪个工具、参数是什么、工具真的返回了行）都是这一封自己的那一份；请求记录里 Z-1 一次都没出现，另外三封各自的工具调用对得上；三张表里没有多出来的行。
- **PF-1**：同一个脚本吃 R1 的结果，应当退出 1，并逐封打印实际是什么（哪封的回复记到了谁名下、哪封没有草稿、哪封还是 `pending`）。
- **PF-4**：R6、R7 的 `demo_drafts`、`demo_run_log` 按写入的先后一行对一行比，`demo_inbox` 按 `email_id` 比。不比的只有：系统列 `id`、`createdAt`、`updatedAt`；`run_id`（`draft_id` 里的 `run_id` 换成占位以后照比）；`created_at`、`logged_at`；`duration_ms`。别的列都比。两次的请求记录里每封的工具调用也要相同。**有一处不同就停下来报监工，不要改比对的口径。**
- 比对脚本自己要验过：拿 R2 的结果造坏样本（把一行草稿的 `email_id` 换成别的、删掉一行日志、把一封的 `status` 留成 `pending`、多塞一行），每个都应当退出 1；输出和退出码存进证据。

## 6. 验收（照抄任务书，编号不改）

1. PF-1 修之前的版本按上面顺序跑，能看到配错，留下每封的实际结果。
2. PF-2 修之后同样的顺序跑：四封的结果、草稿、日志、"已处理"标记都在自己名下，不重复、不遗漏。
3. PF-3 修之后，把空邮件放在中间、放在最后，再把空邮件换成超过 4,000 字符的放在最前，各跑一次，都满足 PF-2。
4. PF-4 原来的 20 封用假模型在修之前、修之后各跑一次，除了编号、时间、耗时，两次写进表的内容逐行相同。
5. PF-5 01 和 main 的差别只有第二节那 13 处，文件里不再有 .item.json；02、03、99 没有改动。
6. PF-6 scripts/check_redlines.py 和 scripts/check_readme.py 都通过。
7. PF-7 README 的 Known limitations 加一条英文说明：原来有什么问题、什么时候会出现、哪天修的，并写明修复用假模型测过，最终 20 封的真模型测试是修之前跑的、没有重跑。原来的测试数字不改。docs/review_checklist.md 或合适的文档里写明：以后改 01 都要重跑 PF-2。

监工定的读法（不加新要求，只把上面的话落到具体东西上）：

- PF-1 到 PF-4 对应第 5.4 节的 R1 到 R7，判法是第 5.5 节。PF-3 的"放在中间"是场景 B。
- PF-5 里的 "main" 是 `3f8fbcb`，"第二节那 13 处"是本简报第 3 节的表。写一个脚本核对：把 `3f8fbcb` 那份文件里的两种字符串整体替换以后，和改完的文件逐字节相同；替换数是 2 和 11，分到四个节点是 1、1、10、1；改完的文件里 `.item` 出现 0 次；`workflows/` 下另外三份和 `3f8fbcb` 逐字节相同。
- PF-6 是 `python3 scripts/check_redlines.py .` 和 `python3 scripts/check_redlines.py . --range main..HEAD`（都在 `git add` 之后跑）、`python3 scripts/check_readme.py`，都按退出码判，都要 0。
- PF-7 里 `docs/review_checklist.md` 是 `scripts/check_data.py` 生成的，不能手改，所以"以后改 01 都要重跑 PF-2"写进 `docs/contract.md`（第 7 节第 4 点）。

## 7. README、合同和连带的文件

红线第 7 条按字面判：README 里一句话和导出对不上就是 P0。以前几个阶段的 P0 大多出在带数量的句子、"只、都、不"这类一概而论的句子和指代上。每个动词、数量词、范围词都要有一条记录撑着；只写你这次亲眼看到的。**下面是要写进去的事实和要改的地方，句子你来写；哪一条事实和你手里的记录对不上，停下来问监工，不要照写。**

1. **Known limitations 加一条**（英文，放在 "More limits" 的最后）。要有：
   - 原来的问题：循环里这四个节点靠 item link（`.item`）找"当前这封"，在下面的情况里会拿到同一批里更早的一封；后果照 R1 实际看到的写，没看到的不写。
   - 什么时候出现：同一批里前面有一封被预检拦下（正文为空，或超过 4,000 字符），后面有一封用过工具。写明是在哪里重现的（自托管的 n8n 3.6.5、假模型、假数据、哪一天）；在跑最终复测的那个版本（3.5.8）上有没有这个问题没有试过，照实写。〔监工更正，2027-01-01，审查第 1 轮 P0-5："跑最终复测的那个版本（3.5.8）"没有出处，见第 0 节同一条更正。该写的是：3.5.8 是 2026-12-14 在这个 n8n Cloud 项目的设置页上看到的版本，这次没有在 3.5.8 上试过。〕20 封测试邮件里没有这类邮件，所以以前的测试没有碰到。
   - 哪天修的、改了什么（13 处，现在读的是 `Pre-check`、`Triage Result` 最近一次运行的第一项；靠的是循环每轮只处理一封）。
   - 修复是用假模型测的（一个回固定答案、固定工具调用的本机脚本，临时的本机 n8n 3.6.5），测了什么、结果怎样、文件在哪。
   - 最终那一轮 20 封的真模型测试（2026-12-13）是修之前跑的，没有重跑；README 里的测试数字没有改，是修之前那个版本的。
   - `workflows/` 里 `01` 的这份文件现在是 2026-12-14 的导出加上直接在文件里改的这 13 处，不是从 n8n 里导出来的版本，也没有用真模型跑过。
   - 三张便签（点名）里还写着 item link，这次没有改。
   - 指向合同新加的那一节（第 4 点）。
2. **Known limitations 现在的最后一条**（"The files of `01 Triage & Draft` and `02 Test Scorer` in `workflows/` are not byte for byte the versions that were tested."）里，修完以后不成立或者会让人读错的句子做**最小改动**，别的字不动。监工看到的至少有这四句，你自己再逐句过一遍：
   - "2 kinds of change came after it."
   - "Apart from the changes named in this item, the nodes, the connections, the prompt, the code, the text of the notes and every parameter value are the same as in the tested versions."
   - "The files of these 2 workflows in `workflows/` were exported after the layout change."
   - "… so neither the editor's save nor the layout change has been tested by a run."（这次在临时 n8n 里用假模型跑过由这份文件做的测试副本；`02 Test Scorer` 没有跑。）
3. **Adapting it to your setup** 里两句讲 item link 的话（"It must keep the item link back to `Triage Result`, because `Write Log` and `Mark Processed` look up each email's result through it." 和 "With `Start Run` kept and the item link kept, the Core and Log segments stay as they are."）修完以后不成立，做最小改动。"This swap has not been built or tested." 仍然成立，留着。
4. **`docs/contract.md` 末尾新加一节**（英文）：这个测试是什么；规矩是"以后每次改 `01 Triage & Draft`，都要在改过的工作流上重跑场景 A（PF-2），通过了才能合并"；脚本和重跑步骤在哪。合同别的地方不动。
5. `evidence/pairing_fix/RERUN.md`（英文）：从零重跑的步骤，照着能做（起临时 n8n、建表、导入、起假模型、跑、比对、收拾）。地址、端口、key 从环境变量或命令行参数读，不写死。
6. README 里除了上面三处，再搜一遍讲 `workflows/` 里文件来历的句子和讲 item link 的句子（`export`、`byte for byte`、`tested`、`item link`），逐句看修完以后还成不成立。还有不成立的，报监工以后再改。**Import 一节不改**；你在临时 n8n 里建表和导入用的不是那一节写的界面步骤，证据里写清实际用的办法。原来的测试数字、四个生成块不改。
7. `evidence/pairing_fix/readme_changes.md`：README 和合同里每一句改过的和新加的，列原句、新句、每个说法的依据（哪个文件、哪一次执行、哪一行）。
8. `evidence/S6/readme_numbers.md`：README 里改过的行和新加的行，凡是带数字的，在这张表里补上或换成新的一行（`check_readme.py` 的 (b) 项要求原文一字不差、出处不空）。
9. `evidence/S6/check_part2_sentences.py` 逐字盯着第 2 点那一条（它的 (B) 项）。照这个脚本以前的做法加一步：从 `evidence/pairing_fix/readme_changes.md` 里读这一条的新旧句子，替换以后再找；别的 18 项不动，不放松任何一项。改完要退出 0；再在临时副本里把新句子改一个词，它要退出 1。脚本改了什么，单独写进报告（用户要求改检查脚本要单独报）。

## 8. 护栏（违反任何一条都是 P0）

1. 第 4 节的第 1、3、4、5、7、9 点。
2. 只用假数据。邮箱只用 `example.com`（这次的四封）和 `data/` 里已有的假数据。
3. 仓库按"公开的"写（它已经公开了）：临时 n8n 的账号、密码、API key、各种 ID 不进仓库，也不进证据；证据里用名字指代对象，执行用 R1 到 R7 和 #1、#2 这样的序号指代，不贴执行记录原文。本机路径里的用户名不进仓库。
4. 不发布任何工作流，不加任何节点，不对外发任何消息，不调 Upwork 连接器，不调 Gmail 连接器。
5. 不动别的仓库（Gmail 版在另一个仓库，有同样的问题，这次不改）。
6. **只许改这些文件**：`workflows/01_triage_and_draft.json`（第 3 节的 13 处）；`README.md`（第 7 节第 1、2、3 点）；`docs/contract.md`（末尾新加一节）；`evidence/S6/readme_numbers.md`；`evidence/S6/check_part2_sentences.py`（第 7 节第 9 点）；`evidence/pairing_fix/` 下新建的文件（`brief*.md` 是监工的，不改）。别的都不改，尤其是 `scripts/` 下的全部文件（`check_redlines.py`、`sanitize_export.py` 按 D-009 不再加规则）、`workflows/` 下另外三份、`data/`、`prompts/`、`docs/review_checklist.md`、`docs/demo_script.md`、`plan.md`、`AGENTS.md`、`CLAUDE.md`、`HANDOFF.md`、`DECISIONS.md`、`SUPERVISOR.md`、`reviews/`、以前各阶段的证据。
7. 红线自检拒了一个正常的东西：停下来问监工，不要改脚本。Code 节点和脚本里避开 `constructor.name` 这个词（Q8）。
8. 不删东西。例外只有三样：临时 n8n 里演示表的行（每次执行之前清表要用）；第 4 节第 5 点说的那一种情况；你自己这次新建、还没提交的草稿文件。

遇到下面的情况停手问监工（用 Orca 的 ask，然后结束这一轮）：PF-1 重现不出来；照 13 处改完 PF-2、PF-3 不过；PF-4 有不同；测试副本需要凭证以外的改动；要动第 6 点名单以外的文件；要做护栏里不许的事；第 7 节写了要报监工的情况；同一个问题试了三种办法还不通。

## 9. 证据（`evidence/pairing_fix/`，全部脱敏）

同一个数字只写在一个文件里，别处指过去。表里的行用脚本从读回的内容生成，不手抄。

- `acceptance.md`：开头写你自报的模型、推理强度、开始和结束时间（用 `date -u` 取，不要估）。PF-1 到 PF-7 逐条：结论（满足、部分满足、没做到）和指向的文件。第 0 节保证的 5 点各自怎么核对的。最后一节"没测到"：哪些是假模型测的、哪些没测（第 0 节"不保证"的几条照抄，加上你自己知道的）。
- `env.md`：镜像、容器和数据卷的名字与标签、端口怎么绑的、设了哪些环境变量、n8n 版本怎么确认的、假模型跑在哪、表和工作流各是用什么办法建和导入的。
- 假模型脚本、两张回答表（四封的、20 封的）、四个场景的邮件文件、生成测试副本的脚本、装表和跑的脚本、比对脚本、PF-5 的核对脚本。
- `runs.md`：每一次执行按时间编号列全（时间、哪个版本、哪个场景、用途、结果、各节点跑了几次），调试的和没成的也列，标出算数的 7 次。
- `results/`：R1 到 R7 各自执行前后的三张表、请求记录、比对脚本的输出和退出码；R1 每封的实际结果；坏样本的输出和退出码。
- `test_copy_check.md`：第 5.1 节的两样核对。
- `diff_check.md`：PF-5 核对脚本的输出和退出码。
- `checks.md`：交付前各项检查的输出最后几行和退出码（第 10 节）。
- `readme_changes.md`、`RERUN.md`：第 7 节。
- `writes.md`：按时间顺序列出你对临时 n8n 和 docker 做过的每一个写操作（建了什么、导入了什么、执行了几次、删过什么行）。

## 10. 交付顺序和报告

读文件 → 起临时 n8n、建表、假模型 → R1（看得到配错才往下）→ R6 → **提交一次**（重现的证据和脚本，`01` 还没改）→ 改 13 处 → R2 到 R5、R7 → README、合同、`readme_numbers.md`、`check_part2_sentences.py`、`RERUN.md` → 一条一条跑检查，各自看退出码：`check_readme.py`、`check_data.py`、`check_prompt.py`、`check_segments.py`、`check_scorer.py`、`check_review.py`、`evidence/S6/check_part2_sentences.py`、PF-5 的核对脚本（改之前这几个脚本在 `3f8fbcb` 上不带参数跑都退出 0；哪个变了，停下来问）→ 写证据 → `git add` 之后跑红线自检两种模式 → 提交到 `fix-pairing` → 向监工报告。容器和数据卷留着。

报告里写：PF-1 到 PF-7 各自的结论和证据文件；R1 每封实际是什么；提交哈希；对临时 n8n 的写操作和执行次数；你自报的模型和推理强度；README 和合同每一处改动一句话；`check_part2_sentences.py` 改了什么；没测到什么；监工只读取执行记录的办法放在哪；你觉得监工和审查者最该看的三处。
