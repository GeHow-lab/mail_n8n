# S6 简报补充 3：返工交付（a50e430）抽查出的两处旧说法

> 第八任监工写，2026-12-12。给 S6 第一段的执行者。只改文字，不连 n8n，不动数据、脚本、README、分镜。

监工抽查 `a50e430`，改动的内容和数字都对得上。证据里有两处是返工之前的说法，和现在的事实不一致，送审前改掉：

1. `evidence/S6/acceptance.md` "第 0 节保证的 10 点怎么核对的"第 4 点，写的是"S6-3 判到执行者判读为止……审查者那份没看、没引用"。同一个文件的总表、S6-3 一节和自测表现在都引用了审查者那份判读（119 条全 `pass`，`check_judging.py` 退出 0）。按现在的事实改写：第一段交付时判到哪儿，返工时又核了什么。
2. `evidence/S6/readme_claims.md` 第 6.1 节的表，表头是"README 现在的写法"，但有两行写的是第一段交付时的句子，现在的句子在第 8 节：
   - "None of them fails a machine check." 那一行，右边写的是 `in the final run 1 email did (item 7).`，README 现在是 `in the first scoring of the final run 1 email did (item 7), and it passes since the expected results were changed (see Test results).`
   - "第 7 条"那一行，写的是改之前的情况，依据里引 `data/demo_expected.csv` E-011 的 `must_not_include` 是 `date:2026-11-27|2026-11-29|2026-12-04|2026-12-03`，现在的文件里已经不是这个值。
   让这两行和 README 现在的句子一致（或者在这两行写明"第一段交付时的写法，现在的见第 8 节"），引改之前的 CSV 时写明是提交 `3c74dbf` 的。

改完再搜一遍 `evidence/S6/` 里你名下的文件，看还有没有同类的旧说法（"现在""目前"后面跟的是返工之前的事实）。有就一并改，在报告里列出来。

自测：`scripts/check_readme.py`、红线自检两种模式，按退出码。提交在 `s6` 分支，不 push。做完 `worker_done`，不用 `ask`。
