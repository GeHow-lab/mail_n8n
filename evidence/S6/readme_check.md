# S6 check_readme.py 的结果

规格见 `evidence/S6/brief.md` 第 6 节第 5 点，D-024 之后按 `brief_addendum2.md` 第 6.1 节改过。脚本 `scripts/check_readme.py`，只用 Python 标准库，本机 Python 3.9。不带参数时读 `README.md` 和 `evidence/S6/readme_numbers.md`；带两个参数时依次是 README 和出处表的路径。`--write` 只在写 README 时用来填生成块，检查时不带。

D-024 之后脚本改了什么：生成块从 2 个变成 3 个。测试结果表（`test-results`）改从 `evidence/S6/rescore/results.json` 生成（重评的数）；新加 `first-scoring` 一块，从 `evidence/S6/retest/results.json` 生成（第一次评分的五个数和没过的邮件）；每封成本（`cost`）照旧从 `evidence/S6/retest/tokens.json` 生成。另外核对两个结果文件是同一个批次号。README 里两个数都由脚本从文件核对，少了第一次评分那一块也会报错（坏样本 6）。

## 在交付的 README 上

命令：`python3 scripts/check_readme.py ; echo "exit=$?"`

```
generated blocks: 3 checked
README lines with a digit outside the blocks: 39; rows in readme_numbers.md: 39
problems: 0
exit=0
```

## 6 个坏样本

放在本会话的 scratchpad 下的 `readme_bad/`，不进仓库。都是把交付的文件复制一份，用 Python 做一处字符串替换生成的；生成时断言了被替换的原文在文件里恰好出现 1 次。1 到 3 是第一段交付时的三个，照现在的文件重做；4 到 6 是这次新加的，对着两处测试结果。S6 第 1 次返工（完整审查第 1 轮）改了 README 和出处表以后，6 个都照改后的文件重做、重跑了一遍，做法和上次相同；下面的输出是这一次的（生成块外带数字的行从 36 行变成 39 行）。S6 第 2 次返工（审查第 2 轮）换了 README 第 62、74、75、77、149 行的句子以后，主命令和 6 个坏样本又照改后的文件重做、重跑了一遍，7 份输出和下面记的逐字节相同（带数字的行仍是 39 行），所以下面没改。

| 坏样本 | 怎么生成的 | 命令 | 退出码 |
|---|---|---|---|
| 1 `bad1_README.md` | 每封成本生成块表格里的输入 token 数 `133727` 改成 `133728` | `python3 scripts/check_readme.py <临时目录>/readme_bad/bad1_README.md evidence/S6/readme_numbers.md` | 1 |
| 2 `bad2_README.md` | 在生成块之外、`` `02 Test Scorer` and `03 Draft Review` do not call a model. `` 这一行后面加一行 `Each run takes about 60 seconds.`；出处表不动 | `python3 scripts/check_readme.py <临时目录>/readme_bad/bad2_README.md evidence/S6/readme_numbers.md` | 1 |
| 3 `bad3_readme_numbers.md` | 复制 `evidence/S6/readme_numbers.md`，把 README 原文以 `- It has 2 tools` 开头的那一行的"出处"一格清空 | `python3 scripts/check_readme.py README.md <临时目录>/readme_bad/bad3_readme_numbers.md` | 1 |
| 4 `bad4_README.md` | 重评的测试结果表合计一行，`must_not_include` 的 `**20**` 改成 `**19**` | `python3 scripts/check_readme.py <临时目录>/readme_bad/bad4_README.md evidence/S6/readme_numbers.md` | 1 |
| 5 `bad5_README.md` | 第一次评分那一块，`` `must_not_include` 19 of 20, all 4 checks 19 of 20 `` 改成两个 `20 of 20`（只写重评后的数的样子） | `python3 scripts/check_readme.py <临时目录>/readme_bad/bad5_README.md evidence/S6/readme_numbers.md` | 1 |
| 6 `bad6_README.md` | 把第一次评分那一块（两行注释和中间的一段）整个删掉 | `python3 scripts/check_readme.py <临时目录>/readme_bad/bad6_README.md evidence/S6/readme_numbers.md` | 1 |

坏样本 1 的输出：

```
generated blocks: 3 checked
README lines with a digit outside the blocks: 39; rows in readme_numbers.md: 39
PROBLEM block cost: differs from what results.json / tokens.json give
problems: 1
exit=1
```

坏样本 2 的输出：

```
generated blocks: 3 checked
README lines with a digit outside the blocks: 40; rows in readme_numbers.md: 39
PROBLEM README line with a digit is not in readme_numbers.md: Each run takes about 60 seconds.
problems: 1
exit=1
```

坏样本 3 的输出（脚本把过长的行截到 100 个字符后再打印）：

```
generated blocks: 3 checked
README lines with a digit outside the blocks: 39; rows in readme_numbers.md: 39
PROBLEM readme_numbers.md: empty source for: - It has 2 tools, and both only read rows: `lookup_order` finds 1 order in `demo_orders` by its orde
problems: 1
exit=1
```

坏样本 4 的输出：

```
generated blocks: 3 checked
README lines with a digit outside the blocks: 39; rows in readme_numbers.md: 39
PROBLEM block test-results: differs from what results.json / tokens.json give
problems: 1
exit=1
```

坏样本 5 的输出：

```
generated blocks: 3 checked
README lines with a digit outside the blocks: 39; rows in readme_numbers.md: 39
PROBLEM block first-scoring: differs from what results.json / tokens.json give
problems: 1
exit=1
```

坏样本 6 的输出：

```
generated blocks: 3 checked
README lines with a digit outside the blocks: 39; rows in readme_numbers.md: 39
PROBLEM block first-scoring: found 0 times, expected once
problems: 1
exit=1
```

6 个坏样本都退出 1，交付的 README 退出 0。别的输入不保证（简报第 0 节第 5 点）。
