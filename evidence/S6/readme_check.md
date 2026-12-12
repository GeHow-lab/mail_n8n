# S6 check_readme.py 的结果

规格见 `evidence/S6/brief.md` 第 6 节第 5 点。脚本 `scripts/check_readme.py`，只用 Python 标准库，本机 Python 3.9。不带参数时读 `README.md` 和 `evidence/S6/readme_numbers.md`；带两个参数时依次是 README 和出处表的路径。`--write` 只在写 README 时用来填两个生成块，检查时不带。

## 在交付的 README 上

命令：`python3 scripts/check_readme.py ; echo "exit=$?"`

```
generated blocks: 2 checked
README lines with a digit outside the blocks: 34; rows in readme_numbers.md: 34
problems: 0
exit=0
```

## 3 个坏样本

放在系统临时目录（本会话的 scratchpad 下的 `readme_bad/`），不进仓库。都是把交付的文件复制一份，用 Python 做一处字符串替换生成的；生成时断言了被替换的原文在文件里恰好出现 1 次。

| 坏样本 | 怎么生成的 | 命令 | 输出 | 退出码 |
|---|---|---|---|---|
| 1 `bad1_README.md` | 复制 `README.md`，把每封成本生成块表格里的输入 token 数 `133727` 改成 `133728` | `python3 scripts/check_readme.py <临时目录>/readme_bad/bad1_README.md evidence/S6/readme_numbers.md` | 见下 | 1 |
| 2 `bad2_README.md` | 复制 `README.md`，在生成块之外、`` `02 Test Scorer` and `03 Draft Review` do not call a model. `` 这一行后面加一行 `Each run takes about 60 seconds.`；出处表不动 | `python3 scripts/check_readme.py <临时目录>/readme_bad/bad2_README.md evidence/S6/readme_numbers.md` | 见下 | 1 |
| 3 `bad3_readme_numbers.md` | 复制 `evidence/S6/readme_numbers.md`，把 README 原文以 `- It has 2 tools` 开头的那一行的"出处"一格清空 | `python3 scripts/check_readme.py README.md <临时目录>/readme_bad/bad3_readme_numbers.md` | 见下 | 1 |

坏样本 1 的输出：

```
generated blocks: 2 checked
README lines with a digit outside the blocks: 34; rows in readme_numbers.md: 34
PROBLEM block cost: differs from what results.json / tokens.json give
problems: 1
exit=1
```

坏样本 2 的输出：

```
generated blocks: 2 checked
README lines with a digit outside the blocks: 35; rows in readme_numbers.md: 34
PROBLEM README line with a digit is not in readme_numbers.md: Each run takes about 60 seconds.
problems: 1
exit=1
```

坏样本 3 的输出（脚本把过长的行截到 100 个字符后再打印）：

```
generated blocks: 2 checked
README lines with a digit outside the blocks: 34; rows in readme_numbers.md: 34
PROBLEM readme_numbers.md: empty source for: - It has 2 tools, and both only read rows: `lookup_order` finds 1 order in `demo_orders` by its orde
problems: 1
exit=1
```

3 个坏样本都退出 1，交付的 README 退出 0。别的输入不保证（简报第 0 节第 5 点）。
