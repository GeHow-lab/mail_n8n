# S6 第二段（最后一份）：README 和分镜照导入演练、录屏的实际情况补字

> 监工写，2026-12-14。接 `evidence/S6/brief_part2b.md` 和它的补充 1（第二段的下半，提交 `3647bec`）。护栏沿用 `evidence/S6/brief.md` 第 8 节，这一次收紧和放开的地方见第 4 节。

## 0. 结论先说

用户做完了导入演练（S6-4），监工看过录屏并替用户剪了一版。这一次你只改字：README 4 处、分镜 4 处，句子监工定好了，照抄；再把你自己的几份证据跟着改。

**这一次不碰 n8n：不读、不写、不执行。不调模型，不花钱。不动 `workflows/`、`scripts/`。**

演练时还看到一件事（四张便签的字被节点挡住，`evidence/S6/supervisor_check.md` 第 28.4 节）。这件事等用户定，**这一次不处理，README 里也不写**。

## 1. 事实（监工核过的，写东西时只用这些）

出处都是 `evidence/S6/supervisor_check.md`：演练在第 28 节，录屏在第 26.3、27 节。你没有看过截图和录屏，证据里照实写"用户做的、监工看截图和录屏核的，执行者没看过"，出处写到节号。

**导入演练（2026-12-14）**

- 用户在做这个作品的同一个 n8n 项目里新建了一个文件夹，把 `workflows/` 下的文件导入成副本（三个要交付的，另外把 `99_spike.json` 也导入了）。实例是 n8n Cloud，版本 3.5.8（设置页上写的）。演示用的表在这个项目里本来就有。
- 四个副本都打开了。监工在画布截图上按名字数过节点：`01` 21 个节点加 5 张便签，`02` 14 加 3，`03` 17 加 1，`99` 5 个，和导出一样；没有节点显示成缺失。
- 副本 `01` 的 `Read Pending Emails`：表一栏是 By Name、`demo_inbox`，条件里的列显示成 `status (string)`。只打开了这一个数据表节点。
- 副本 `01` 的 `Claude Model`：导入后画布上带红色警告标记；打开以后凭证一栏已经显示这个实例的 Gateway credits，不用选；关上以后标记没有了（最后这半句是用户说的）。
- 导入菜单：画布页头里工作流名字旁边的 "..." 按钮。
- 执行按钮：画布正下方的按钮写着 Execute（四张截图都是）；有一张截图里触发节点旁边另有一个按钮，写着 Execute workflow。
- CSV：用户用 `data/demo_faq.csv` 建了一张别的名字的表，12 行，四列都是字符串。
- 没做的：第 1、2 步照原样建 7 张表（同名的表已经在）；带数字列的 CSV；第 6 步；执行副本（Part B）；全新的实例；用 Anthropic API key 当凭证（这个作品一直用的是 Gateway credits）。
- 用户没点 Execute，没点 Publish。监工只读核过：四个原件从录屏以后没有执行过、没有改过、没有发布；五张表的行数和最后改动时间没变。

**录屏（2026-12-14）**

- 表单：用户点了执行以后，表单自己在同一个浏览器窗口的新标签页里打开，没有去点测试链接（用户说的，监工在录屏里也看到了）。
- 原片不能公开：浏览器的竖排标签栏滑进画面 11 次，上面有不属于这个作品的标签页标题，悬停提示里读得到实例地址；左下角出现过一次完整链接；还录进了浏览器的翻译提示、macOS 输入法的标记、结尾的截屏工具条。
- 监工从原片剪出一个成片：203.87 秒，无声，剪掉 15 段。逐帧和抽帧查过，在查到的范围里没有上面这些东西。成片和原片都不进仓库。
- 9 个镜头都录到了，顺序和分镜一样。
- 和分镜不一样的地方、留在成片里没剪的东西：见第 3 节要你照抄的那几条，每一条都在第 26.3、27.4、27.5 节有记录。

## 2. README 改 4 处（照抄）

每一处的旧句子现在都只出现一次。旧句子找不到或者出现不止一次，停下来 ask。

### 2.1 `## Import` 开头

旧：

```
These steps follow the n8n documentation and this project's contract. They have not yet been walked through on a fresh n8n instance.
```

新（一段、四条列表、再一段；段和列表之间各空一行）：

```
These steps follow the n8n documentation and this project's contract. They have not been walked through on a fresh n8n instance. On December 14, 2026 the author tried part of part A in the n8n project this demo was built in (n8n Cloud, version 3.5.8), where the demo tables already existed:

- Step 3: the 3 workflow files were imported as copies into a separate folder. Each copy opened with all of its nodes and notes (26, 17 and 18, notes included), and no node was shown as missing.
- Step 4: in the copy of `01 Triage & Draft`, `Read Pending Emails` showed the table `demo_inbox`, chosen by name, and its condition column as `status (string)`. The other data table nodes were not opened.
- Step 5: after the import, `Claude Model` had a red warning mark on the canvas. When the node was opened, its credential field already showed the Gateway credits of that instance, and after the node was closed the mark was gone. On an instance with other credentials, check which credential the field shows.
- Step 1: 1 CSV import was tried, `data/demo_faq.csv` into a table with a different name. The table got 12 rows, and its 4 columns were strings.

Not tried: creating the 7 tables as steps 1 and 2 describe (they already existed in that project), a CSV file with a number column, step 6, running the imported copies (part B), and an Anthropic API key as the credential (this demo ran on Gateway credits). The copies find the demo tables by name, so running them would have changed the demo data.
```

### 2.2 Part A 第 3 步

旧：

```
in a new workflow, open the Workflow menu in the canvas header and choose Import from File;
```

新：

```
in a new workflow, open the Workflow menu in the canvas header (in version 3.5.8, the "..." button next to the workflow name) and choose Import from File;
```

这一步前后的字不动。

### 2.3 Part A 第 7 步

旧：

```
7. The workflows do not need to be published. Run them from the editor with Execute workflow.
```

新：

```
7. The workflows do not need to be published. Run them from the editor with Execute workflow. In version 3.5.8 the button at the bottom of the canvas is labelled "Execute"; a button labelled "Execute workflow" was also seen next to a trigger node.
```

README 别处的 "Execute workflow" 不改。

### 2.4 Part B 第 4 步

旧：

```
Open `03 Draft Review`, click Execute workflow, open the form, paste the id, choose Approve or Reject, add a note if you like and submit.
```

新：

```
Open `03 Draft Review` and click Execute workflow. When the author did this, the form opened by itself in a new browser tab. In the form, paste the id, choose Approve or Reject, add a note if you like and submit.
```

这一步前后的字不动。

### 2.5 README 别的地方

不动。特别是：Known limitations 一节一个字不改；Part A 第 5 步不改（实际看到的写在开头的列表里了）。

`scripts/check_readme.py` 不许改。新句子让它过不去，先 ask，不要自己绕。

## 3. 分镜 `docs/demo_script.md` 改 4 处（照抄）

### 3.1 镜头 8 操作第 1、2 步

旧：

```
  1. 点 Execute workflow。
  2. 打开表单（没在界面里核实：点了以后表单是自动在新标签页打开，还是要点表单触发节点里的测试链接）。
```

新：

```
  1. 点画布正下方的执行按钮（用户的界面里这个按钮上写的是 Execute；这份分镜和 README 里写的 Execute workflow 指的就是它）。
  2. 等表单打开（用户 2026-12-14 录屏时看到的：点了以后表单自己在同一个浏览器窗口的新标签页里打开，没有去点表单触发节点里的测试链接）。
```

### 3.2 "录之前的准备"加第 7 条

加在第 6 条后面：

```
7. 别让浏览器和系统自己的东西入镜（2026-12-14 那次的原片里都录进去了）：浏览器用竖排标签栏并且设了自动隐藏的，鼠标不要碰屏幕左边缘，标签栏会滑出来，上面有别的标签页的标题，悬停提示里有实例地址，切标签页用键盘；鼠标不要停在链接上，左下角会显示完整链接；先关掉浏览器的翻译提示；先切到英文输入法，切换的时候屏幕上会出现输入法的标记；结尾停止录制时出现的截屏工具条要剪掉。
```

### 3.3 "录完以后"加第 4 条

加在第 3 条后面：

```
4. 公开之前把录屏从头到尾按正常速度看一遍。原片不要直接公开，也不要发给别人：2026-12-14 那次的原片里读得到实例地址，剪过才能用（见"实际录制"一节）。
```

### 3.4 "实际录制（2026-12-14）"一节

第 1 条，旧：

```
- 用户照这份分镜录了一遍。录屏文件不放进仓库，监工和执行者都没有看过，下面只写从 n8n 读回来对得上的事。
```

新：

```
- 用户照这份分镜录了一遍。录屏文件不放进仓库。执行者没有看过；监工看过原片和剪过的成片，记录在 `evidence/S6/supervisor_check.md` 第 26.3 节和第 27 节。下面第 2 到 4 条是从 n8n 读回来对得上的事，第 5 条起是监工看录屏记下的。
```

第 2、3、4 条不动。在第 4 条后面加 5 条：

```
- 原片不能公开：浏览器的竖排标签栏滑进画面 11 次，上面有不属于这个作品的标签页标题，悬停提示里读得到实例地址；左下角出现过一次完整链接；还录进了浏览器的翻译提示、macOS 输入法的标记和结尾的截屏工具条。监工从原片剪出一个成片（203.87 秒，无声，剪掉 15 段），逐帧和抽帧查过，在查到的范围里没有这些东西。成片和原片都不进仓库。
- 9 个镜头都录到了，顺序和分镜一样。成片 203.87 秒，分镜写的是 117 秒。
- 和分镜不一样的地方：画布正下方的执行按钮上写的是 Execute；镜头 8 点了以后表单自己在新标签页里打开；表单页最上面 n8n 自己加的 "This is a test version of your form" 只录到下半行；结束页在成片里只有 1.5 秒（原片里它前后被标签栏盖着）；镜头 6 没有滚到 `tool_calls` 那一列；长文本是双击进单元格看的，n8n 读回没有改动；镜头 9 要刷新页面才看到 `approved`，刷新的等待剪掉了。
- 留在成片里没有剪的：执行页页头的执行编号和工作流版本的名字、执行列表里以前各次执行的本地时间、数据表系统列里的时区偏移、一处不到 1 秒的 n8n 悬停提示。遮不遮由用户定。
- 写这一节的时候，还没有人把成片按正常速度从头到尾看过一遍。
```

分镜别的地方不动。别的镜头里标着"没在界面里核实"的也不动。

## 4. 护栏（在 `brief.md` 第 8 节的基础上）

收紧：

- **不碰 n8n**：连接器的工具一个都不调，读也不读。`n8n_writes.md` 加一句"这一次没有调用连接器"。
- 不读 `.local/ui_downloads/`、`.local/recording_cut/`，不读用户桌面上的录屏。
- 不动 `workflows/`、`scripts/`、`data/`、`prompts/`、`docs/contract.md`、`docs/review_checklist.md`、`evidence/S6/retest/`、`retest2/`、`rescore/`、两份判读、用户的底稿和裁定、监工的文件。

放开（只有这些）：

- `README.md`：只做第 2 节。
- `docs/demo_script.md`：只做第 3 节。
- `evidence/S6/` 下你自己的文件：新增 `part2c.md`；更新 `acceptance.md`、`readme_claims.md`、`readme_numbers.md`、`readme_check.md`、`redlines.md`、`check_part2_sentences.py`、`n8n_writes.md`。

仓库里不写实例地址、任何 n8n ID、执行编号、时区的偏移值、别的标签页的标题、本机路径。

## 5. 你自己的证据要跟着改的

- `readme_claims.md` 第 5 节那张表："开头"、甲 1、甲 3、甲 4、甲 5、甲 7、乙 4 这几行的"界面里核实过没有"一栏，照第 1 节的事实改写，出处写 `evidence/S6/supervisor_check.md` 的节号。甲 2、甲 6、乙 1、乙 2、乙 3 没有新的核实，照实留着。新句子里带 not、no、all、only、already 的，照老规矩进这份文件。
- `readme_numbers.md`：新句子里的数（December 14, 2026、3、26、17、18、1、12、4、7、步骤号、版本号 3.5.8）。版本号不是数量，照"别的"一类写。
- `acceptance.md`：
  - **S6-4**：写演练做了什么、没做什么，照第 1 节；结论不由你下，写"监工记为满足，范围见 `supervisor_check.md` 第 28.5 节，最后的复核再看"。
  - **S6-6**：加上监工看过录屏、剪了一版、结论和局限在第 27 节；"画面里只出现作品文件夹的东西"仍然不由你下结论。
  - 总表里这两行跟着改。
- `check_part2_sentences.py`：这份脚本现在只查 README。加上对第 2 节 4 处新句子的逐字检查（像以前一样从这份说明的代码块里取），并检查第 2.1、2.2、2.4 节的旧句子已经不在 README 里（第 2.3 节的新句子以旧句子开头，这一处按整行相等来查）。原有的检查不动。分镜的 4 处要不要也加进去由你定，加的话同样从代码块里取。
- `redlines.md`：这一次的两条红线检查的结果。

## 6. 自测和交付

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

- `git diff --stat` 里只有第 4 节放开的文件。
- `git diff -- README.md` 里除了第 2 节的 4 处没有别的改动；`git diff -- docs/demo_script.md` 里除了第 3 节的 4 处没有别的改动。

交付：提交到 `s6`，`evidence/S6/part2c.md` 写做了什么、每条自测的命令和退出码、有没有和第 1 节对不上的地方。然后 `worker_done`，报告里给提交号。

旧句子对不上、`check_readme.py` 过不去、第 1 节的事实和你手里的证据有矛盾，或者同一个问题试了三种办法还不通，停下来 ask。
