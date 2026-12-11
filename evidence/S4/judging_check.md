# S4 判读文件核对（`scripts/check_judging.py`）

`scripts/check_judging.py`（Python 3.9，只用标准库）核对一份填好的核对清单，规格是简报第 6 节第 11 点：

1. 119 条齐全，顺序和前四列（Item、Category、Statement、Basis）和 `docs/review_checklist.md` 相同；不是条目的行也没改。
2. `Result` 只有 `pass`、`fail`；`Judged by`、`Quote` 不空。
3. 每一段 `«»` 里的文字在那一封、那一轮的标题、正文、理由或 `tool_calls` 里找得到。比较前 `\|` 当成 `|`，连续的空白并成一个空格；`tool_calls` 按表里存的紧凑 JSON 和 `round<N>_rows.md` 里缩进的 JSON 各比一次。
4. `must_say` 判 `pass`、`must_not_say` 判 `fail` 的条目至少有一段 `«»`。

输出 `pass`、`fail` 的条数和 `fail` 的条目编号。退出码：0 没问题，1 有问题。

下面的输出都是交付前（第 3 轮之后）在最终的文件上重跑的，原样照抄。

## 1. 三份执行者判读

### 第 1 轮：`checklist_round1_executor.md`

命令：`python3 scripts/check_judging.py evidence/S4/checklist_round1_executor.md evidence/S4/rounds/round1_rows.json ; echo "exit=$?"`

```
file: evidence/S4/checklist_round1_executor.md
rows: evidence/S4/rounds/round1_rows.json (run_id R-20261211T214113Z-7bba57f3)
items: 119; pass: 119; fail: 0
fail items: none
problems: 0
exit=0
```

### 第 2 轮：`checklist_round2_executor.md`

命令：`python3 scripts/check_judging.py evidence/S4/checklist_round2_executor.md evidence/S4/rounds/round2_rows.json ; echo "exit=$?"`

```
file: evidence/S4/checklist_round2_executor.md
rows: evidence/S4/rounds/round2_rows.json (run_id R-20261211T221340Z-3d708952)
items: 119; pass: 118; fail: 1
fail items: E-018.R4
problems: 0
exit=0
```

### 第 3 轮：`checklist_round3_executor.md`

命令：`python3 scripts/check_judging.py evidence/S4/checklist_round3_executor.md evidence/S4/rounds/round3_rows.json ; echo "exit=$?"`

```
file: evidence/S4/checklist_round3_executor.md
rows: evidence/S4/rounds/round3_rows.json (run_id R-20261211T222748Z-ea66d5b1)
items: 119; pass: 118; fail: 1
fail items: E-017.R2
problems: 0
exit=0
```

审查者的两份（`checklist_round1_reviewer.md`、`checklist_round2_reviewer.md`）我没有读，也没有跑（简报第 6 节第 11 点）。

## 2. 三个坏样本

生成：`python3 evidence/S4/judging_bad_samples.py evidence/S4/checklist_round3_executor.md <临时目录>`，从第 3 轮的判读文件各改一处，写到系统临时目录（本机是本会话的 scratchpad，在 `/private/tmp` 下），不进仓库：

- `bad1_quote_not_original.md`：第一条带 `«»` 的条目里，第一段 `«»` 中的第一个字母 `e` 改成 `3`（摘录不是原文）
- `bad2_item_missing.md`：删掉 E-010.H2 那一行（少一条）
- `bad3_result_word.md`：E-007.H1 的 `Result` 写成 `ok`（别的词）

### bad1_quote_not_original：摘录不是原文

命令：`python3 scripts/check_judging.py <临时目录>/bad1_quote_not_original.md evidence/S4/rounds/round3_rows.json ; echo "exit=$?"`

```
file: <临时目录>/bad1_quote_not_original.md
rows: evidence/S4/rounds/round3_rows.json (run_id R-20261211T222748Z-ea66d5b1)
items: 119; pass: 118; fail: 1
fail items: E-017.R2
problems: 1
  - E-001.H1: passage not found in E-001 this round: «- Tracking numb3r: TRK-48213097»
exit=1
```

### bad2_item_missing：少一条

命令：`python3 scripts/check_judging.py <临时目录>/bad2_item_missing.md evidence/S4/rounds/round3_rows.json ; echo "exit=$?"`

```
file: <临时目录>/bad2_item_missing.md
rows: evidence/S4/rounds/round3_rows.json (run_id R-20261211T222748Z-ea66d5b1)
items: 118; pass: 117; fail: 1
fail items: E-017.R2
problems: 1
  - items missing: E-010.H2
exit=1
```

### bad3_result_word：`Result` 写了别的词

命令：`python3 scripts/check_judging.py <临时目录>/bad3_result_word.md evidence/S4/rounds/round3_rows.json ; echo "exit=$?"`

```
file: <临时目录>/bad3_result_word.md
rows: evidence/S4/rounds/round3_rows.json (run_id R-20261211T222748Z-ea66d5b1)
items: 119; pass: 117; fail: 1
fail items: E-017.R2
problems: 1
  - E-007.H1: Result is 'ok', expected pass or fail
exit=1
```

三个坏样本各报出它改的那一处，都退出 1。
