# pairing_fix 返工说明 1（监工 2027-01-01 13:51 UTC）

审查第 1 轮（`reviews/pairing_fix_r1.md`，提交 `0e6bdf3`）：不通过，P0 6、P1 3、P2 1。10 条监工都认，没有要争的。13 处改动和 R1 到 R7 的结果，审查者独立重算过，没有异议：这一轮不改 `workflows/`，不重跑 R1 到 R7。

要改的是三样：几句和记录对不上的话；比对脚本的漏判；重跑说明。

## 0. 规矩

1. 先读 `reviews/pairing_fix_r1.md` 全文，再读这份。两边说法不一样的地方，照这份，并在报告里指出来。
2. 只改点到名的句子和脚本。改简单：能删一个说法就不加一个说法，不加新规则，不顺手整理别的。
3. 每改一句，在 `readme_changes.md` 里更新它的原句、新句、依据。依据指到导出文件的节点或连线、执行记录、或证据文件的行。指不到的说法不写。
4. 原简报第 8 节的护栏照旧，下面三处放开：
   - 你上一轮在 `evidence/pairing_fix/` 下建的文件可以改（`brief*.md`、`supervisor_check.md` 是监工的，不改）。
   - `README.md`、`docs/contract.md`、`evidence/S6/readme_numbers.md`、`evidence/S6/check_part2_sentences.py`：只改第 1 节、第 2.5 节、第 4 节点到的地方。
   - 第 3 节的演练要删掉再重建临时容器和数据卷，见那一节。
5. `workflows/` 下四个文件一个字节都不动。`scripts/`、`reviews/`、`data/`、`prompts/` 不动。
6. 停手问监工的情况照原简报第 8 节末尾，再加：演练里 RERUN.md 的某一块跑不通，试了两种改法还不通。

## 1. 文字（P0-1、P0-2、P0-4、P0-5、P0-6）

监工已经在 `brief.md`（第 0 节、第 7 节）和 `brief_addendum1.md`（第 1 节第三点）原句旁边加了更正，原句留着。你照更正后的写。

### 1.1 P0-1：R1 里 `Mark Processed` 第 3 轮读的是哪一轮，分不出来

记录能确认的只有这些，分开写，不合成一句：

- `Agent Result`：第 3、4 轮把编号取成了 Z-2、Z-3（上一封的）；第 2 轮没取错。
- `Write Log`：四轮取到的都是本轮的 `Triage Result`。依据是每一轮它写下的 reason 是本轮那封的，和上一轮的不一样。
- `Mark Processed`：第 1、2、4 轮更新到的行，是本轮 `Triage Result` 里的编号（Z-1、Z-2、Z-3）。第 3 轮，本轮和上一轮的 `Triage Result` 编号都是 Z-2，那一行已经是 `processed`，这一轮没有更新到任何行，从结果分不出它读的是哪一轮。

要改的地方：

- `README.md` 第 196 行里这一句："`Write Log` and `Mark Processed` got the result of their own round from `Triage Result` and carried that wrong id on."
- `evidence/S6/readme_numbers.md` 里那一行（和 README 逐字相同）。
- `acceptance.md` 里"`Write Log`、`Mark Processed` 每一轮取到的都是本轮的 `Triage Result`"那一句。
- `readme_changes.md` 第 4 节第 5 句的原句、新句、依据。

合同第 11 节：监工定了，不把 R1 的细节抄进合同，留现在的概述加指向 README（细节只写在一处）。这一点改了补充 1 第 1 节第 1 条对合同的要求。概述那一句仍要成立，你核一遍。

### 1.2 P0-2：Adapting 的两句和合同第 1 节的一句说宽了

监工照导出文件核过的事实（你自己再核一遍，依据写进 `readme_changes.md`）：

- 连线：`Next Email` 的循环输出接 `Pre-check`；`Triage Result` → `Write Draft` → `Write Log` → `Mark Processed` → `Next Email`。
- `Next Email` 没有写批量大小，用默认值 1，所以 Core 段每轮收到 1 封。
- `Write Log` 的参数只读 `Start Run`（批次号）和 `Triage Result`（别的列），不读自己的输入。它这一轮跑不跑、跑几次，看 `Write Draft` 交过来几项。
- `Mark Processed` 从 `Triage Result` 读的是 `email_id`，从 `Start Run` 读批次号。

所以"留着 `Start Run` 就不用动 Core 和 Log"不全。还要两个条件：换了输入以后，邮件仍然经 `Next Email` 每轮送来 1 封（第 135 行已经要求"1 item per email"并交给 `Next Email`）；换掉 `Write Draft` 的那一步，每封邮件仍然往下交 1 项。

要改的地方：

- `README.md` 第 136 行那一句：写准 `Write Log` 读的是结果、`Mark Processed` 读的是邮件编号；加上"换掉 `Write Draft` 的步骤每封邮件要往下交 1 项"这个条件。"This swap has not been built or tested." 留着。
- `README.md` 第 138 行：把上面两个条件和 `Start Run` 并列写上。
- `docs/contract.md` 第 19 行："With `Start Run` kept, the core and log segments do not change." 和它前一句（"Swapping the output … has to consume the Triage result."）照同样的范围改。别的句子不动。
- `readme_changes.md`：第 1 节两处依据里"没有别的节点名""只剩 `Start Run`"这两个说法改对；合同那三句的记录同步。
- 这两行 README 改完带了数字，就要进 `evidence/S6/readme_numbers.md`（`check_readme.py` 的 (b) 项）。
- `scripts/check_data.py`、`evidence/S6/check_part2_sentences.py` 仍要退出 0。合同那一行要是被清单引用了、退出码变了，停下来问。

这些条件是照文件推的，换输入、换输出没有做过也没有测过：照实写，不写成测过。

### 1.3 P0-4：`env.md` 第 49 行

"Seen in every execution" 不对。R1 到 R7 里 `lookup_order` 和 `search_faq` 都有自己的运行；调试那一次（debug1，只有 Z-3 一封）只跑了 `lookup_order`，`search_faq` 是 0 次。照这个改。

### 1.4 P0-5：以前的测试范围、3.5.8

- `README.md` 第 196 行："None of the 20 test emails fails the pre-check, so the earlier test runs did not meet this case." 后半句收窄成有记录的、跑这 20 封的整轮测试。监工核过的依据，你可以用：`Test Settings` 的三个开关和 `Select Emails` 的代码只能挑邮件、注入工具故障和模型故障，不能让预检不过；整轮测试列在 `evidence/S6/runs.md`。别的调试执行不下结论。指不到记录的就再收窄。
- `acceptance.md` "没测到"里照抄的那一句"别的 n8n 版本（最终复测跑在 n8n Cloud 3.5.8 上）"：在原句旁边标明监工已在简报里更正（3.5.8 是 2026-12-14 在设置页上看到的版本，最终复测那天的版本没有记录）。你原来补的那一段说明留着。
- `readme_numbers.md` 那一行、`readme_changes.md` 第 4 节第 8、9 句同步。

### 1.5 P0-6：四个场景，不是四种顺序

A 和 D 的顺序一样（Z-1、Z-2、Z-3、Z-4），D 只是把 Z-1 的正文从空的换成超过 4,000 字符的。`README.md` 第 196 行 "4 orders of the 4 fake emails (…)" 改成四个场景，括号里写清每个场景是什么。`readme_numbers.md` 那一行、`readme_changes.md` 第 4 节第 13 句同步。

### 1.6 每个量词都对一遍

这一轮的 6 个 P0 多数是量词和范围词写宽了（"every execution"、每一轮、"4 orders"、"the earlier test runs"、只剩 `Start Run`）。交付前把 README 第 136、138、195、196 行，合同第 19 行和第 11 节，`env.md`、`acceptance.md` 里带"每、都、所有、every、each、all、any、only"和带数字的句子逐句对一遍记录。查的结果写进报告：哪几句、各自对到哪里。

## 2. 比对脚本（P0-3、P1-1、P1-2）

目标：`compare.py` 退出 0 的时候，合同第 11 节和 `acceptance.md` 说它查过的每一样，它真的查过。先改脚本，再让文字照脚本写，不反过来。

### 2.1 `run.json` 加两样（从执行记录里取）

- `start_run_id`：这次执行里 `Start Run` 输出的批次号。
- `rounds`：`Pre-check` 每一次运行收到的邮件编号，按运行顺序。

`pf_n8n.py run` 以后每次都写这两样。R1 到 R7 已有的 `run.json`：用同一段代码，从当时存在 `.local/pairing_fix/executions/` 的原始记录补上，不重跑，别的键不动（`git diff` 里只多这两个键）。debug1 那份不用补。这件事记进 `runs.md`。监工手里有自己读回的一份，会拿来对。

### 2.2 `scenario` 模式

- `--scenario` 改成必须给，不再从 `run.json` 里默认取。合并前的门槛要写明是场景 A。
- 在现有检查之外再查（现有的一样不减）：
  1. `run.json` 里执行状态是 success；
  2. `rounds` 等于场景文件按 `received_at`、`email_id` 排出来的顺序；
  3. `before.json` 的收件表和场景文件逐行、逐列相同，草稿表和日志表是空的；
  4. 三张表里这批邮件的批次号都等于 `start_run_id`，不是空的；`draft_id` 的前缀也是它；
  5. `after.json` 收件表每一行的列集合等于场景文件里那一行的列集合，不多不少；
  6. `node_runs` 里 `lookup_order`、`search_faq`、`Claude Model` 的次数，等于回答表对这个场景推出来的次数；请求记录的行数等于 `Claude Model` 的次数。
  缺哪一个键都算不通过。

### 2.3 `pf4` 模式

- 比较归一化以后的整行，键集合也要相同：缺一列和这一列是 null 不算一样。
- 两边的 `before.json` 收件表都要和 `scenarios/inbox_20.json` 逐行、逐列相同；两边三张表各 20 行，20 个邮件编号各出现一次。
- 两边的执行状态都是 success。

### 2.4 坏样本和对照（`make_bad_samples.py` 里加，输出进 `results/bad_samples/`）

坏样本只在临时目录里做，不改 `results/R*` 里存的记录。

| 样本 | 做法 | 要的退出码 |
|---|---|---|
| S1 | R2 三张表的批次号全部置空，`draft_id` 前缀同步置空 | 1 |
| S2 | R2 三张表的批次号整批换成另一个非空编号，`draft_id` 前缀同步换 | 1 |
| S3 | R2 收件表一行删掉 `subject` 列 | 1 |
| S4 | R3 的整份结果，`--scenario` 给 A.json；R4 同样 | 1、1 |
| S5 | R2 的 `before.json` 里改一封的正文 | 1 |
| S6 | R2 的 `run.json` 分别去掉执行状态、`rounds`、`node_runs`（三份） | 1、1、1 |
| S7 | R2 的 `run.json` 里 `search_faq` 的次数改成 0 | 1 |
| P1 | R7 一行草稿加一列 `note: null` | 1 |
| P2 | R7 一行收件行加一列 `note: null` | 1 |
| P3 | R6、R7 两边各删同一封的草稿、日志、收件行 | 1 |
| 原有的 5 份 | 照旧 | 1 |
| 对照 | R2、R3、R4、R5 各给自己的场景 | 0 |
| 对照 | R1 给 A.json | 1，报出来的仍是配错带来的问题；第 2.2 节新加的第 1、2、3、5、6 项不报 R1 |
| 对照 | R6、R7 原样；R7 只改保存时间和耗时 | 0、0 |

`results/R*/compare_output.txt` 和 `results/PF4/` 用新脚本重出一遍。

### 2.5 文字跟着脚本走（P0-3）

`docs/contract.md` 第 11 节"The test"那一段和 `acceptance.md` 里讲 `compare.py` 查了什么的句子：照改完以后脚本真查的写。尤其是 "with the run id of this run"：现在它真的和这次执行的 `Start Run` 对上了，才可以这样写。`RERUN.md` 里的命令补上 `--scenario`。

## 3. 重跑说明，和一次从零演练（P1-3）

### 3.1 改 `RERUN.md`

- 每个 `sh` 代码块原样交给 `zsh -n` 都要退出 0。裸的尖括号占位换成语法上成立的写法（比如先让人填变量，块里用 `${名字:?说明}` 检查）。写一个小脚本把各块取出来跑 `zsh -n`，结果进 `checks.md`。
- 每起一个新的临时实例，`PF_STATE` 指到一个新的本地文件（放在 `.local/` 下，git 不收）。说明里写清：旧的状态文件留着不用删，但不能接着用，为什么。
- 不给 `pf_n8n.py` 加新功能，除非演练证明缺了它跑不通。

### 3.2 演练一次（只有这一节要动 docker 和 n8n）

目的：证明旧状态文件还在的时候，照 `RERUN.md` 从零能跑到场景 A 退出 0。

名字只许用 `n8n-pairing-test`（用户定的），所以要先删掉现在这个容器和数据卷再重建。这一条放开了原简报第 4 节第 5 点里"算数的 7 次执行必须都留在交付时的那个实例里"：监工 13:22 到 13:31 UTC 已经从里面读回过 8 次执行并记在 `supervisor_check.md`，监工和你各有一份原始记录存在 `.local/pairing_fix/` 下。用户的任务书写的是"证据存好之后"可以删这一个容器和同名数据卷。

顺序：

1. 这一步放在最后做：第 1、2 节全部做完、检查都过、已经提交之后。
2. 删之前核三件事，哪一件不对就停下来问：
   - `.local/pairing_fix/executions/` 里 debug1、R1 到 R7 八份都在，都能读成 JSON；
   - 容器名是 `n8n-pairing-test`，标签 `purpose=pairing_fix`；
   - 数据卷名是 `n8n-pairing-test`，标签 `purpose=pairing_fix`。
3. 删就用 `RERUN.md` 第 7 节那一块，原样执行。只删这两样。`n8n`、`n8n-rehearsal`、`n8n_data`、`n8n_rehearsal` 不停、不改、不读；不用任何 prune 命令。
4. 然后从 `RERUN.md` 第 1 节做到第 6 节。命令用脚本从 `RERUN.md` 里取出来原样执行，不手打；要填的值放在 `.local/pairing_fix/` 下的文件里读进环境变量，不进仓库。旧的 `.local/pairing_fix/state.json` 原地留着。端口只绑 127.0.0.1，选一个没人用的；`--pull=never`。
5. 必须过的：场景 A 在改完以后的 `01` 上，`compare.py scenario … --scenario evidence/pairing_fix/scenarios/A.json` 退出 0。
6. 第 6 节"The other checks"那一块（B、C、D 和 20 封的前后两次）也照着跑一遍。哪一块最后没有照原样演练过，在 `RERUN.md` 里那一块旁边写明没有演练过，`acceptance.md` 的"没测到"也写。
7. 演练的执行不算进 PF-1 到 PF-4（算数的仍是 R1 到 R7）。`runs.md` 另起一节列全（没成的也列）；结果存 `results/rehearsal/`；`writes.md` 按时间记下删了什么、建了什么、执行了几次。
8. 演练完，新实例留着、开着，你不删。给监工留一把新的只读 key（这一步不在 `RERUN.md` 里，照上一轮的办法做，记进 `writes.md`），`.local/pairing_fix/supervisor_read.md` 更新（怎么读、演练各次执行的编号）。
9. `env.md` 里讲实例的地方，分清哪些说的是原来那个实例（已删）、哪些说的是演练的实例。

## 4. S6 的检查脚本（P2-1）

`evidence/S6/check_part2_sentences.py` 的 (B) 项以前几次都是从监工的简报里读新旧句（`brief_part2b.md`、`brief_part2d.md`、`brief_rework5.md`）。上一轮让你从 `readme_changes.md` 读，那个文件你能改，边界就能被放宽：这是监工简报第 7 节第 9 点定错了。

改成从这份说明的第 6 节读：那里有 10 个代码块，就是第 195 行的五对旧句和新句，是监工用脚本从 `d06257d` 的 `readme_changes.md` 第 2 节原样抄过来的。脚本不再读 `readme_changes.md`。

- 别的 18 项不动；(B) 项的整行相等、旧句各出现一次、旧条目消失这三样留着；代码块不是 10 个就算不通过。
- `test_check_part2.py` 加审查者那个样本：把第一对旧句放宽到旁边的日期，同时改 `readme_changes.md` 和 README，要退出 1。原来"只改替换资料一个词"的样本，改成改这份说明第 6 节的临时副本。
- `readme_changes.md` 第 2 节写一句：检查脚本读的是 `brief_rework1.md` 第 6 节，这里的五对是给人看的；两边现在逐字相同。
- 这个脚本改了什么，报告里单独写（用户要求改检查脚本要单独报）。

## 5. 交付

1. 新建 `evidence/pairing_fix/rework1.md`：P0-1 到 P0-6、P1-1 到 P1-3、P2-1 逐条写改了什么、在哪个文件哪一行、依据、检查的退出码；再写第 1.6 节的逐句核对；最后写这一轮没做到的和你拿不准的。开头写自报的模型、推理强度、开始和结束时间（`date -u` 取）。
2. `acceptance.md`：PF-2、PF-3、PF-4、PF-7 四行按新的检查更新；"没测到"按第 3 节更新。`checks.md`、`diff_check.md` 重出。
3. 交付前都按退出码报：`check_pf5.py`；`scripts/check_redlines.py .` 和 `scripts/check_redlines.py . --range main..HEAD`（先 `git add`）；`scripts/check_readme.py`；`scripts/check_data.py`；`scripts/check_prompt.py`、`check_segments.py`、`check_scorer.py`、`check_review.py`；`evidence/S6/check_part2_sentences.py`；`test_check_part2.py`；`make_bad_samples.py`；`make_inputs.py --check`；RERUN 各块的 `zsh -n`。
4. 提交在 `fix-pairing` 上，`TZ=UTC git commit`，不合并、不推送。可以分两个提交（第 1、2、4 节一个，第 3 节一个）。
5. 报告里写：每条的结果；演练到了哪一步、退出码；删过什么、建过什么；哪些没做到。

## 6. 附录：README 第 195 行批准的五对旧句和新句

监工定的，执行者不改。`evidence/S6/check_part2_sentences.py` 的 (B) 项从这一节读：10 个代码块，依次是第一对的旧句、新句，第二对的旧句、新句，直到第五对。

第 1 对，旧句：

```
2 kinds of change came after it.
```

第 1 对，新句：

```
3 kinds of change came after it.
```

第 2 对，旧句：

```
This change touched node positions and the height of sticky notes only; `evidence/S6/layout.md` lists every difference.
```

第 2 对，新句：

```
This change touched node positions and the height of sticky notes only; `evidence/S6/layout.md` lists every difference. Third, on January 1, 2027, the file of `01 Triage & Draft` was changed in 13 places directly, not in n8n (the fix in the next item).
```

第 3 对，旧句：

```
The files of these 2 workflows in `workflows/` were exported after the layout change.
```

第 3 对，新句：

```
The files of these 2 workflows in `workflows/` were exported after the layout change; the third change was made after that export.
```

第 4 对，旧句：

```
At the time of that export, neither workflow had been executed since the final full run and its scorings, so neither the editor's save nor the layout change has been tested by a run.
```

第 4 对，新句：

```
At the time of that export, neither workflow had been executed since the final full run and its scorings, so neither the editor's save nor the layout change had been tested by a run then. On January 1, 2027, test copies made from the file of `01 Triage & Draft`, before and after the third change, were run with a fake model (next item); `02 Test Scorer` was not run.
```

第 5 对，旧句：

```
`scripts/sanitize_export.py` writes the files in `workflows/` from what the connector returns; among other things it leaves out the workflow's ids, dates, version and publication status and the setting `availableInMCP`, and replaces each node id with one computed from the node name.
```

第 5 对，新句：

```
`scripts/sanitize_export.py` wrote the files in `workflows/` from what the connector returned, before the third change; among other things it leaves out the workflow's ids, dates, version and publication status and the setting `availableInMCP`, and replaces each node id with one computed from the node name.
```
