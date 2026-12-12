# S6 第 1 次返工：完整审查第 1 轮的 P0、P1 和点名的 P2

> 第八任监工写，2026-12-12。给 S6 第一段的执行者（Opus 5.5 / high）。先读 `reviews/S6_r1.md`，再读本文件。
> 只改文字和一行注释。不连 n8n，不改数据、工作流、提示词、`scripts/scoring.js`、`evidence/S6/retest/`、`evidence/S6/rescore/results.json`。

## 0. 结论和范围

审查第 1 轮：不通过；P0 3，P1 1，P2 6，P3 2。四条阻塞项监工都对着导出核过，属实。它们是同一类：README 的一句话比导出里实际的行为说得宽，或者说得不准。红线第 7 条按字面判。

这次要改：第 1 到 10 条，加第 12 条里的一行旧注释。第 11 条（`check_readme.py` 的两种边缘写法）不改脚本，不加规则。

每条怎样算关了，以 `reviews/S6_r1.md` 里那一条的"改法与关项"为准。下面是监工核到的事实和定的写法。句子可以自己组织，事实不能比下面写的宽。

## 1. P0：工具错误、输出检查、日志记什么（README 第 63、76 行）

监工读 `workflows/01_triage_and_draft.json` 里 `Agent Result`、`Agent Error Result`、`Pre-check Result` 的代码核到的：

- 先看有没有工具调用出错。有：直接定成 `escalate`、`status` 是 `error`，**不再做输出检查**。没有：才做 5 项输出检查；有一项不过也是 `escalate`、`error`。
- `tool_calls` 每条记 `tool` 和 `input`，另外：
  - `lookup_order` 成功：`result` 是返回的行，只留订单的 11 列；没查到是空列表。
  - `search_faq` 成功：`result` 只记条目的编号（`faq_id`），不记答案原文。
  - 出错的调用：记 `error`（错误文字），没有 `result`。
- 整个 Agent 步骤出错（`Agent Error Result`）：`tool_calls` 是空列表，`tools_used` 也是空的。预检拦下的（`Pre-check Result`）同样是空的。

要改成：

- 第 63 行写清先后：工具出错优先，没有工具出错才做 5 项检查。
- 第 76 行不能再说"every tool call with its input and result"。写清成功和失败各记什么、FAQ 只记编号、Agent 整步出错和预检拦下时 `tool_calls` 是空的。
- `readme_claims.md` 第 30、49 行那两句的依据跟着改。
- 复核时审查者会对成功、工具出错、Agent 出错三条路径和 E-020 原行，你自己先对一遍。

## 2. P0：表单的拒绝消息会显示匹配到的草稿编号（README 第 74 行）

监工读 `workflows/03_draft_review.json` 的 7 个 `Message` 节点核到的：

- 固定文字、不带任何输入的：`Message Missing Id`、`Message Unknown Decision`、`Message Not Found`、`Message More Than One`。
- 带编号的：`Message Not Pending` 显示匹配到的那条草稿的编号和状态；`Message Not Updated` 和 `Message Done` 也显示编号。编号取自表里匹配到的行，匹配是按填写的编号精确相等做的，所以它和填写的编号相同。
- 填写的备注（Note）和决定（Decision）不会出现在任何拒绝消息里。

要改成：

- 去掉"The message never repeats the text typed into the form"。照上面三点写。
- `readme_claims.md` 第 46 行跟着改，并注明"编号不唯一"那条拒绝路径没有实际跑过（S5 的证据里有哪几条跑过，照 `evidence/S5/runs.md` 写）。
- "前置的拒绝分支不写表"这个事实保留。

## 3. P0：同一秒才会撞上同一个 `scored_at`（README 第 166 行）

`Score Batch` 取的是 `new Date().toISOString().slice(0, 19) + 'Z'`：时间截到秒。两次评分落在同一个整秒里才会相同；相差不到 1 秒但跨了秒，就不同。

要改成：

- 把"scored 2 times within 1 second"改成"同一个精确到秒的 `scored_at`"的说法，和便签 `Note Scoring`、合同 5.7 一致。
- "两次之间至少隔 1 秒"的操作建议保留（隔满 1 秒一定跨秒）。
- `readme_claims.md` 第 113 到 116 行、`readme_numbers.md` 里对应的原句跟着改。

## 4. P1：提示词的规则不是工作流的硬判断（README 第 60、61、77 行）

要改成：

- 第 60、61 行用"The prompt asks the agent to …"这类说法，读的人分得清这是给模型的指令。
- 7 条规则照 `prompts/system_prompt.md` 第 14 到 22 行补齐限定，不能比原文宽：
  - 第 3 条：账号访问问题要是"FAQ 解决不了的"；
  - 第 4 条：strong anger or distress；
  - 第 5 条：比邮箱时忽略大小写。
- 另外写清工作流自己硬性转人工的只有哪几种：预检拦下、工具调用出错、输出检查不过、Agent 步骤出错。
- 第 77 行"The tests below check them on 20 fictional emails"收窄到实际观察到的：这 20 封和对应的人工清单条目。写明覆盖的缺口：复测里 E-018 没有查单就转了人工（README 已知局限第 1 条、`retest/notes.md`），"查到订单、发现不是发信人的"这条路径在复测里没有走到。以前三轮里走没走到，照 `evidence/S4/` 的证据写，没有证据就不提。
- `readme_claims.md` 第 27 行"逐条压缩没有加宽"按改后的句子重新对一遍。

## 5. P2 逐条

5. **换真实收件入口**（README 第 126 到 129 行）。`Start Run` 和 `Test Settings` 都是 `includeOtherFields: false`，触发器给的字段过了 `Start Run` 就没了。写清：新的取件步骤要按节点名从原触发器取数据，在 `Next Email` 之前形成那 6 个字段；`Test Settings` 是演示用的，怎么处理要交代。顺带可以说：换掉 `Write Draft` 以后，`03 Draft Review` 和 `02 Test Scorer` 仍然读 `demo_drafts`。这一段没有搭过也没有测过，照实写。你先在导出上静态走一遍再写。
6. **预检和日期局限的口径**。
   - README 第 64 行：预检是"去掉首尾空白后为空"，或者"长度超过 4000"；长度按 JavaScript 字符串的长度算（UTF-16 单元），一个 emoji 算 2。
   - README 第 170 行和 `docs/contract.md` 第 257 行：把"passes""a person catches it"改成"日期名单发现不了这种误用；订单日期由人按清单 R3 对照当轮查单的结果"。E-011 的例子和 E-018 的例外保留。E-011 那个夹具证明的是日期名单这一关不拦，别的检查仍然可能不过，别写成整封通过。
7. **合同两处旧句**（`docs/contract.md` 第 155、306 行）："同一批的两次评分只有 `scored_at` 不同"加上条件：预期、草稿、日志都相同时。
8. **分镜的备选草稿**（`docs/demo_script.md` 第 30、62、63、101、102 行）。准备步骤让录的人记下实际用的是哪一条草稿；镜头 8、9 从头到尾指同一条；E-001 已经批过、改用 E-002 的情况下，镜头 4 怎么拍要写清（只展示 E-001 草稿的内容，不说它"待批准"）。写完按"E-001 已批准、改用 E-002"在纸上走一遍，每个画面和字幕都照做得了才算。
9. **返工后的几处旧口径**。
   - `evidence/S6/export.md` 第 124 到 139 行：快照、"最后一次"、"阶段内没再读 `03`、`99`"按现在的事实改，标明各自属于哪个阶段。
   - `evidence/S6/acceptance.md` 第 4、15、67 到 69、143 行：时间标注属于哪一次交付；总表的 S6-3 分开写三样：机器的结果、两份判读的结果、用户裁定还没做。不要在总表里直接写 S4-2 满足。
   - `evidence/S6/rescore/notes.md` 第 6 行：改成两种重现办法各自成立的说法。审查者试过：提交 `3c74dbf` 的 CSV 配 `retest/` 的脚本，退出 0，生成的和原件逐字节相同；现在的 CSV 配 `retest/` 的脚本，退出 1；现在的 CSV 配 `rescore/` 的脚本，退出 0。
10. **导入说明的界限**（README 第 136 到 153 行）。在 A、B 两部分交界处写清：B 的重置会删掉同名表里的行；如果导入的项目里已经有这些名字的表（比如在已有一套演示的项目里演练导入），做到 A 就停，不要做 B。
12. `scripts/check_data.py` 第 126 行的旧注释（说 `NOTHING_CATEGORIES` 不许出现任何日期）按 D-024 改。**只改注释，不加"拒绝重复值"的规则。**

## 6. 一并要做的

- README 里带数字的行变了，`readme_numbers.md` 跟着改；`readme_claims.md` 逐句对；`readme_check.md` 里的命令重跑。
- 改完把 README 的"How the agent decides""Safety design"两节从头到尾再对一遍导出：凡是"every""never""always""only"这类词，逐个确认导出里真是这样。审查者这轮点了四处，同类的自己先找出来改掉，在报告里列出来。
- 自测按退出码：`check_readme.py`、`check_data.py`、`check_scorer.py`、`check_review.py`、`check_prompt.py`、`check_segments.py`、两份 `check_judging.py`、红线自检两种模式。
- 提交在 `s6` 分支，不 push。报告开头给结论：每条改了哪几行、怎么改的；自己另外找出来的同类句子；没做的和拿不准的。做完 `worker_done`。除非发现本文件写的事实和导出对不上，否则不用 `ask`。
