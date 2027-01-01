# pairing_fix 返工说明 1 的补充（监工 2027-01-01 14:33 UTC）

返工 1（`e556491`、`2ffdebc`）监工抽查过了：10 条的改法都对得上记录，演练的 6 次执行监工从新实例只读读回过，和 `results/rehearsal/` 一致。送第 2 轮审查之前还有三处小的要改。这一轮不动 docker 和 n8n，演练实例留着不碰，不重跑任何执行。

## 1. README 第 196 行第 4 句：错的编号只在第 3、4 轮

现在的句子：

"`Write Log` read the current round's `Triage Result` in all 4 rounds (each time it wrote the reason of the current email, not the one of the round before) and wrote the wrong id with it."

"in all 4 rounds … and wrote the wrong id with it" 单看这一句，读成四轮都写了错的编号。第 1、2 轮的编号是对的（你在 `readme_changes.md` 5a 的依据里也写了"要和第 4 句连着读"）。改成这一句自己就说清楚：错的编号只在第 3 封、第 4 封那两轮。

同步：`evidence/S6/readme_numbers.md` 那一行、`readme_changes.md` 第 4 节 5a 的句子和依据、`rework1.md` 里引到这一句的地方。

## 2. `RERUN.md` 的 Rehearsal 一段：不是每一块都退出 0

现在写 "Every block ended with exit code 0"，后面又写 "Block 2 failed once (exit code 1)"，两句打架。照 `results/rehearsal/blocks.md` 的顺序写：第 2 块第一次退出 1，改了等待循环，用第 9 块删掉起了一半的容器和数据卷，再从第 1 块重来，这之后第 1 到 8 块都退出 0。

`acceptance.md` PF-7 那一行"各块都退出 0（第 2 步改过一次）"照同样的意思改。

## 3. `compare.py scenario`：草稿行和日志行的列也要正好

监工试的：R2 的一行草稿或一行日志多一列，`scenario` 模式仍退出 0（少一列会被抓到，多一列不会）。收件行已经查了列集合，草稿行和日志行照同样的办法查：每一行的列正好是这张表该有的那些列，不多不少。

- `make_bad_samples.py` 加两份：R2 一行草稿多一列、R2 一行日志多一列，都要退出 1。原有的 25 个情况结果不变。
- `results/bad_samples/outputs.txt`、`results/R*/compare_output.txt`、`results/rehearsal/*/compare_output.txt`、`checks.md` 重出；`acceptance.md`、`rework1.md` 里"25 个情况"这类数字跟着改。
- 合同第 11 节 "The test" 那一段不用为这个加话；`compare.py` 开头的说明加一行。

## 4. 你问的两件，监工定了

- 合同第 19 行最后一句 "each note says which nodes to replace" 对 `Note Core` 说宽了，三张便签里同类的话：这次都不改。那一句不是这次改动带出来的，便签在 `workflows/` 里（PF-5 不许动）。监工汇报时交给用户定。
- `results/bad_samples/` 下 `d06257d` 的 5 个样本文件夹：留着，不删。

## 5. 交付

- 在 `rework1.md` 末尾加一节"补充"：这三处各改了什么、退出码。
- 退出码照返工说明 1 第 5 节第 3 点那一串再报一遍。
- 提交在 `fix-pairing` 上，`TZ=UTC git commit`，不合并、不推送。
