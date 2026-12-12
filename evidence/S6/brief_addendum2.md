# S6 简报补充 2：照 D-024 改日期名单、重新评分；抽查出的几处措辞

> 第八任监工写，2026-12-12。给 S6 第一段的执行者（Opus 5.5 / high）。先读 `DECISIONS.md` 的 D-024，再读本文件。
> 本文件和 `brief.md`、`brief_addendum1.md` 有出入的地方以本文件为准；没提到的护栏照旧。

## 0. 一句话

用户定了：`demo_expected` 的日期名单加上每封的来信日期（E-018 除外），提示词和评分逻辑不动，复测那一批草稿**不重跑模型**，用改后的预期**重新评分**，README 两个数都照实写。另外，监工抽查第一段交付时看到几处措辞要改，一并在这里。

补充 1 里"不改预期、不重新评分"两句，只对本文件列出的范围放开。"不改提示词、不重跑模型、不重置"不变。

## 1. 最要紧的三条

1. **不许重置。**`02 Test Scorer` 的重置入口会清空草稿表、日志表、评分结果表。复测那一批草稿（`R-20261212T110840Z-aa75da75`）清掉就没了，整套测试的名额已经用完，补不回来。每次执行 `02` 之前先只读确认这次走的是评分、不是重置；拿不准就停下来 `ask`。
2. **不执行 `01 Triage & Draft`，不调模型。**这次的花费应当是 0。
3. **`evidence/S6/retest/` 下的文件一个字节都不动。**它们是按原来的预期评的那一次的记录。重评的东西全放新目录 `evidence/S6/rescore/`。

## 2. 预期要改成什么样

来信日期 = `data/demo_inbox.csv` 里这一封 `received_at` 的日期部分。本套 20 封都是 2026-12-10，但**脚本里按每封自己的 `received_at` 取，不写死**。

### 2.1 `data/demo_expected.csv`

- `must_not_include` 里的 `date:` 条件：
  - 原来是 `date:none` 的行改成 `date:2026-12-10`。
  - 原来有名单的行，在名单末尾加 `|2026-12-10`。
  - **E-018 不动**，保持 `date:none`（D-024 第 5 点；原因见 D-024"监工补的三条事实"第 2 条）。
  - E-015 的名单里已经有 2026-12-10（那一单的预计送达日），不重复加。
- `rationale` 里对应的那一句跟着改（见 2.2）。
- 别的条件（`trk:`、`ord:`、`amount:`、点名的词）和别的列一格不动。
- 监工在临时副本里试出来的数：`must_not_include` 改 18 格，`rationale` 改 19 格（E-015 只改句子）。你做出来不是这两个数，先查原因再往下。

### 2.2 `scripts/case_spec.json`

只改日期那个机器目标的 `text`，`id`、`kind`、`cond`、别的目标都不动。建议的写法：

- 原来是 `No date other than this order's dates (…) appears.` 的：
  `No date other than this order's dates (…) and the day the email was received (2026-12-10) appears.`
- 原来是 `No date appears.` 的（E-018 除外）：
  `No date other than the day the email was received (2026-12-10) appears.`
- E-018.T6 不动。

### 2.3 `scripts/check_data.py`

现在的口径检查会把加了来信日期的 18 行都判成不符合（监工试过：`FAIL spec … 不符合这一行的口径`）。改成下面的口径，改动尽量小：

| 这一行的情况 | `date:` 名单必须是 |
|---|---|
| 提到的订单不是发信人的（现在只有 E-018） | `none`；出现来信日期也算不符合 |
| 别的"什么都不许"的行（`order_not_found`、`spam`、`tool_fault`、没给订单号的） | 恰好是这一封的来信日期 |
| `faq_only` | 恰好是这一封的来信日期 |
| 订单是发信人自己的 | 必须含来信日期；其余每个值都得是这条订单自己的日期（这一半照现在的写法） |

- `trk`、`ord`、`amount` 三种的口径不动。
- 口径的说明文字（`policy` 那几句、文件头的说明）跟着改。
- 加 3 个坏样本，输出原文记进证据，各自应当退出 1：
  1. 某一行拿掉来信日期；
  2. E-018 的名单加上 2026-12-10；
  3. 某一行加一个既不是订单日期也不是来信日期的日期。

### 2.4 `scripts/scoring_fixtures.json`

监工试出来会坏 3 个夹具，另外要补 3 个。夹具怎么分类、怎么起名你按现有的规矩定，证据里逐个说明。

- `E-004.T3-v`、`E-006.T3-v`：正文里拿 December 10 当"不该出现的日期"，现在它在名单上了。换成一个不在任何名单上的日期，仍然只弄坏这一个目标。
- `E-013-limit-email-date`：它演示的局限（理由里写来信日期会被拦）不存在了。改成现在的事实（这句话现在通过），类别和名字跟着改，`docs/contract.md` 里引用它的地方跟着改。
- 新加：
  1. 用复测里 E-011 那一行的 `draft_subject`、`draft_body`、`reason` 原文（`evidence/S6/retest/rows.json`），预期必含、禁用都过。这是这次改动要解决的那个情况。
  2. E-018 的理由或正文里出现 `December 10, 2026`，预期禁用不过。这是 E-018 例外的凭据。
  3. 一个 limitation 夹具，把 D-024 的代价写成例子：回信把来信日期当成别的日期写出来（比如说成退货截止日），机器的 `must_not_include` 不拦。
- 夹具总数和各类的数量会变。仓库里引用这些数的地方都要跟着改，改完用 `grep` 再找一遍旧的数。

### 2.5 `docs/contract.md`

- 5.5 那一条（现在的第 256 行）改写：来信日期在名单上，E-018 除外并写明原因；算出来的日期（比如退货的最后一天）仍然会被拦；新加一条局限，就是 2.4 新加的第 3 个夹具演示的那件事，这种错靠人工清单把关。
- 别处说到 `date:` 名单里放的是什么的句子（5.2 的说明、讲 `demo_expected` 各列的地方）跟着改。改完 `grep` 一遍 `order's dates`、`date:none`、`E-013-limit-email-date`。
- contract 别的内容不动。

### 2.6 脚本生成的文件

- `evidence/S1/coverage.md`：照文件头写的命令重新生成（它跟着数据走，以前每次返工都重新生成过）。
- `docs/review_checklist.md`：监工试过，重新生成后逐字节不变。**你做出来要是变了，停下来 `ask`**，因为两份判读是按它做的。

### 2.7 不动的

`prompts/`、`workflows/`、`scripts/scoring.js`、`evidence/S6/retest/`、`evidence/S6/checklist_retest_reviewer.md`、`evidence/S6/checklist_retest_executor.md`、各份简报、`HANDOFF.md`、`DECISIONS.md`、`SUPERVISOR.md`。

## 3. n8n 里换 `demo_expected` 表

四个工作流都是按表名找表的（导出里 `dataTableId` 的 `mode` 是 `name`），换表不用改工作流。**不改任何工作流。**

1. 做法和 S1 第 5 次返工一样（`evidence/S1/rework_r5.md`）：旧表改名成 `demo_retired_s6_expected`，按原名 `demo_expected` 新建，列和类型同旧表，把改后的 20 行加进去。
2. 读回新表，用 `scripts/compare_readback.py` 逐格比，退出 0。读回的原文放 `.local/raw/s6/`，不进仓库。
3. `.local/n8n_ids.json`：新表的编号记在 `demo_expected` 下，旧表的编号挪到 `demo_retired_s6_expected` 下。编号不打印，不进仓库，不进报告。
4. 只碰 `demo_expected` 这一张表。别的演示表不写；线索台的工作流和表不读、不改、不执行。
5. 换完只读比对四个工作流和导出，应当逐字节相同；`01`、`03`、`99 Spike` 没有新的执行。

旧表不删，留给用户（这是第 10 张等用户删的旧表，监工会告诉用户）。

## 4. 重新评分

1. 评之前只读 `demo_drafts`、`demo_run_log`，和 `evidence/S6/retest/rows.json` 逐格比，应当一格不差。有差就停下来 `ask`（说明有人动过，重评就不是评的同一批）。
2. 在 n8n 里用 `02 Test Scorer` 对批次 `R-20261212T110840Z-aa75da75` 评 2 次，两次之间至少隔 1 秒。入口和传参同复测那次。**不许为此改工作流；要改才能评的话，停下来 `ask`。**
3. 读回 `demo_test_results`。应当是 80 行、4 个 `scored_at`：前 2 个是复测时评的，和 `evidence/S6/retest/results.json` 里的一格不差；后 2 个是这次的。
4. 本机用 `node scripts/scoring.js` 加改后的 `data/demo_expected.csv` 再评一次，三份逐行比，比的列同复测。
5. 结果放 `evidence/S6/rescore/`：`results.json`、`summary.md`、`notes.md`，脚本从 `evidence/S6/retest/` 复制过来改。脚本这次不只改路径：原来要求结果表里恰好 2 次评分，现在要按 `scored_at` 取后 2 次。改了哪些，照 `scripts_diff.md` 的做法逐条列在 `evidence/S6/rescore/scripts_diff.md`。
6. `notes.md` 里写一句：`evidence/S6/retest/` 的文件是按提交 `3c74dbf` 那时的 `data/demo_expected.csv` 生成的，预期改了以后不能用现在的 CSV 重新生成出来。
7. 监工在临时副本里试的结果是五项都是 20/20。这是给你对数用的，不是证据；**以你在 n8n 里评出来、读回来的为准，评出来是多少写多少**。和 20/20 不一样的话照实写，在报告里说明，不要为了凑数再改任何东西。
8. 两份判读不重做：草稿没变，清单没变。交付前对两份判读各跑一遍 `scripts/check_judging.py`，应当退出 0。

## 5. `evidence/S6/expected_change.md`（新建）

计划 S1-4 要求改预期在证据里写理由。写：

- 谁定的、依据（D-024），原因用 D-024 里的话，不另外发挥。
- 逐格的改动表：邮件、列、改前、改后。应当是 18 + 19 格。E-018 一行写明没改和原因。
- 没改的：提示词、评分逻辑、别的条件。
- D-024 写明的代价。
- 不要写"误报""误拦"。合同 5.5 改之前就把这种情况记成已知局限，这次是用户改了口径。

## 6. README、分镜和证据跟着改

### 6.1 测试结果怎么写

- 生成的测试结果块用重评的数（`evidence/S6/rescore/results.json`）。
- 紧挨着写明第一次评分的结果，数从 `evidence/S6/retest/results.json` 来：最后一轮复测按当时的预期评，`must_not_include` 19/20、四项都过 19/20，没过的是 E-011；之后预期改了什么、为什么（一两句，指向 `evidence/S6/expected_change.md`）；同一批草稿没有重跑模型，重新评分。
- 这两处的数都由 `scripts/check_readme.py` 从文件核对，不手填。
- 不许只写重评后的数。不许把第一次的 19/20 说成工具出错或者误判。
- 模型在 E-011 的理由里写了日期，提示词要求理由里不写日期：这件事照实留在已知局限里（现在的第 7 条）。
- "已知局限"里讲机器检查的那一条（现在说"来信日期会被拦，E-011 就是这样"）按新的事实改：来信日期在名单上（E-018 除外），算出来的日期仍然会被拦，把来信日期错当成别的日期机器不拦。
- 每封成本不变（没有调模型）。

### 6.2 验收文件

`evidence/S6/acceptance.md` 的 S6-3 重写，两个数都写：按原来的预期，S4-2 机器那条不满足（19/20）；用户定了改预期（D-024），按改后的预期重评是多少。满足不满足照重评的数判，写明是"按 D-024 改后的预期"。S4-3、S4-4 不受影响，照原样。

### 6.3 抽查出的措辞（第一段交付 `a858337`）

1. README 第 5、25、57 行的 `one email at a time`、`one at a time`：简报要求数量用阿拉伯数字。
2. `docs/demo_script.md` 第 70 行的字幕 `A threat of legal action is never answered by the AI` 说的是没有证据的保证。只说这一封，比如 `This legal threat was not answered by the AI: the email went to a person with a short reason.`
3. README 第 76 行：
   - 小标题 `Everything is logged` 说得过宽：表单提交被拒的时候不写日志。
   - 句子说每一行都带 `model`：预检拦下的行这一列是空的。照导出和证据改窄。
4. `evidence/S6/readme_claims.md` 第 114 行说第 6 条局限"照抄原文"，实际少了 `(not in the FAQ)`。补上原文，或者不说照抄。
5. 分镜的镜头 7（第 16、83、84 行）现在写的是 19/20。重评以后最近一次 `02` 的评分结果变了，照重评后的实际输出改。字幕不许只说重评后的数，要带上第一次是 19/20、之后改过一处名单，可以指向 README。

### 6.4 其余证据

`readme_numbers.md`、`readme_claims.md`、`readme_check.md`（坏样本重做）、`n8n_writes.md`（接着往下记：这次写了几次、执行了几次、读了几次）、`export.md`、`redlines.md`、`cost.md`（没有新花费，写明）都跟着更新。

## 7. 交付前自测，都按退出码看

`scripts/check_data.py`、`scripts/check_readme.py`、`scripts/check_scorer.py`、`scripts/check_review.py`、第一段交付时跑过的其余检查、`scripts/compare_readback.py`、两份判读各跑一遍 `scripts/check_judging.py`、红线自检两种模式。命令和退出码写进证据，不接 `tail`。

## 8. 交付

- 提交在 `s6` 分支上，可以分几次；提交说明照以前的写法。不 push。
- 报告写在你的草稿目录里，开头给结论，包括：重评的五个数；`demo_expected` 实际改了几格；夹具现在的总数和各类的数；n8n 这次写了几次、执行了几次；哪些没做、哪些拿不准。
- 做完 `worker_done`。中途只有三种情况 `ask`：第 1 节第 1 条拿不准；2.6 清单变了；第 4 节第 1 条草稿对不上、或者第 2 条要改工作流才能评。别的问题自己照简报的意图定，写进报告。
