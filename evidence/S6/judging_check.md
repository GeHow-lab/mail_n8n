# S6 判读文件核对（`scripts/check_judging.py`）

`scripts/check_judging.py` 核对执行者那份判读（`checklist_retest_executor.md`）：119 条齐全、前四列和 `docs/review_checklist.md` 相同；`Result` 只有 `pass`、`fail`；每一段 `«»` 在那一封这一轮的标题、正文、理由或 `tool_calls` 里找得到；`must_say` 判 `pass`、`must_not_say` 判 `fail` 的条目至少有一段 `«»`。规格见 `evidence/S4/judging_check.md`。

`Judged by` 一列写的是 `executor claude-opus-5-5 high`（执行者实际的模型和档位）。

命令：`python3 scripts/check_judging.py evidence/S6/checklist_retest_executor.md evidence/S6/retest/rows.json ; echo "exit=$?"`

输出原样：

```
file: evidence/S6/checklist_retest_executor.md
rows: evidence/S6/retest/rows.json (run_id R-20261212T110840Z-aa75da75)
items: 119; pass: 119; fail: 0
fail items: none
problems: 0
exit=0
```
