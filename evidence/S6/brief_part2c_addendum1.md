# S6 第二段最后一份说明的补充 1：README 里监工定的 4 句话说宽了，换掉

> 监工写，2026-12-14。接 `evidence/S6/brief_part2c.md`（你交付的 `91a85de`）。护栏和那份说明第 4 节一样：不碰 n8n，不调模型，只改字。

## 0. 结论先说

你交付的没有问题，照抄得对。问题在监工定的句子：抽查时对着记录又过了一遍，有 4 句比事实说得宽。这是监工的错。趁最后的复核还没派，换掉这 4 句。

只改 `README.md` 这 4 句和你自己跟着它们的证据。分镜不改。

## 1. 哪 4 句、为什么

1. **"The other data table nodes were not opened."** 监工只有一张数据表节点的截图，用户有没有打开别的节点，记录里没有。能说的是别的没有核过。
2. **"its 4 columns were strings"** 界面里这张表还有 `id`、`createdAt`、`updatedAt` 三个系统列。是字符串的是文件带来的那 4 列。
3. **"Not tried: ..." 那一段**。两处：
   - 列出来的几样读起来像是全部，其实没做的不止这些（比如第 4 步里"表名不同就改节点"也没做）。前面加一句"这次演练只做了上面这些"，并把第 4 步那一样补上。
   - 最后一句 "running them would have changed the demo data" 不准：现在收件表 20 行都是 `processed`，直接执行 `01` 的副本找不到待处理的邮件，什么也不写；`02` 的副本按导出的默认值会停在 `Check Run Id`，也不写表。会动数据的是照 Part B 走：它的第 1 步是重置，会删掉最终复测的行。
4. **"the form opened by itself in a new browser tab"**（Part B 第 4 步）。作者一共点了 3 次：试表单的 2 次，表单是在一个单独的小浏览器窗口里打开的（截图是带自己标题栏的小窗口）；录屏那 1 次才是同一个窗口里的新标签页。出处：`evidence/S6/supervisor_check.md` 第 26.3 节（"用户试表单时的截图里是一个单独的小窗口，两次不一样"）、第 23 节、第 29 节。3 次都是自己打开的：前 2 次是用户说的，第 3 次监工在录屏里看到的。

## 2. 换成什么（照抄）

每一处的旧句子现在都只出现一次。找不到或者不止一次，停下来 ask。

### 2.1 `## Import` 开头的列表，Step 4 那一条的第二句

旧：

```
The other data table nodes were not opened.
```

新：

```
The other data table nodes were not checked.
```

### 2.2 同一个列表，Step 1 那一条的第二句

旧：

```
The table got 12 rows, and its 4 columns were strings.
```

新：

```
The table got 12 rows, and the 4 columns from the file were strings.
```

### 2.3 列表后面那一段，整段换

旧：

```
Not tried: creating the 7 tables as steps 1 and 2 describe (they already existed in that project), a CSV file with a number column, step 6, running the imported copies (part B), and an Anthropic API key as the credential (this demo ran on Gateway credits). The copies find the demo tables by name, so running them would have changed the demo data.
```

新：

```
That is all that was tried in this trial. Not tried in particular: creating the 7 tables as steps 1 and 2 describe (they already existed in that project), a CSV file with a number column, changing the table in a data table node (step 4), step 6, running the imported copies (part B), and an Anthropic API key as the credential (this demo ran on Gateway credits). The copies find the demo tables by name, so part B run with the copies would have started by deleting the rows of the final test run (the reset in its step 1).
```

### 2.4 Part B 第 4 步

旧：

```
When the author did this, the form opened by itself in a new browser tab.
```

新：

```
When the author did this (3 times, see Known limitations), the form opened by itself: 2 times in a separate small browser window and 1 time in a new browser tab.
```

## 3. 跟着改的

- `evidence/S6/check_part2_sentences.py`：README 2.1、2.4 的新句子要套上这份补充的替换再比（像以前 (a)、(c) 套上后来定的替换那样，从这份补充的代码块里取）；这 4 处旧句子不在 README 里也查一下。
- `readme_claims.md` 第 14 节：这 4 句对应的行换成新句子，依据照第 1 节写（第 4 句的依据加上第 23 节、第 26.3 节）。
- `readme_numbers.md`：新句子里的数（3 times、2 times、1 time、step 4、12、4、7）。
- `acceptance.md`、`readme_check.md`、`redlines.md`、`part2c.md`：有提到这几句或者这一次检查结果的地方跟着改；`part2c.md` 加一小节记这次补充。

## 4. 自测和交付

和 `brief_part2c.md` 第 6 节一样的 11 条，都要退出 0。再自己核：`git diff 91a85de -- README.md` 里只有这 4 处；`git diff --stat 91a85de` 里只有 `README.md` 和 `evidence/S6/` 下你自己的文件。

提交到 `s6`，`worker_done`，报告里给提交号。旧句子对不上、`check_readme.py` 过不去，停下来 ask。
