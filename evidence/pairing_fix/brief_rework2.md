# pairing_fix 返工说明 2（审查第 2 轮）

监工写，2027-01-01。依据：审查第 2 轮的报告 `reviews/pairing_fix_r2.md`（提交 `9f5cf0a`）。先读报告全文，再读这份说明。这份说明和报告不一样的地方，照这份说明做。

## 0. 结论和这一轮的做法

- 审查第 2 轮：不通过，P0 4 个、P1 1 个。第 1 轮的 10 条都关了；PF-1 到 PF-6 满足，PF-7 部分满足。这 5 条监工都接受。
- 5 条都在返工 1 新写的文字和 `RERUN.md` 第 2 块里。工作流的 13 处、比对脚本、R1 到 R7 和演练的证据，审查没有提出问题，这一轮都不动。
- 在这 5 条以外，监工把返工 1 新写的文字逐句又过了一遍，找出同一类的问题（量词说宽了、"现在"这类过了时间就不对的话、没限定是谁做的），这次一起改，下面标"监工自查"：第 2 节的 26 处里有 19 处带这个标记，其中 2 处和审查的条目合在一处。
- 其中两条是监工这边造成的，照实写：P0-2 是监工在你交付以后自己在演练容器里跑了 `n8n --version`，把你那句"没跑过"变成了不对的；P0-1 那一句监工抽查时看出是压缩的说法，放过了。
- 下一轮是第 3 轮，是任务书定的最后一轮。所以这一轮：
  1. 改动越少越好，不顺手整理别的句子。
  2. 每一句新话都由监工在第 2、3 节给定，监工已经逐句对过导出和记录。**整句照抄**，标点也一样，不要换说法。
  3. 你发现给定的某一句和文件、记录对不上，或者旧话找不到、出现不止一次：**停下来用 ask 问监工**，不要自己改写。
  4. 这一轮不碰 Docker 和 n8n：不调 `docker`，不发请求，不重跑任何执行，不建不删任何容器、数据卷、工作流、表。演练实例留着，由监工处理。

## 1. 不许动的

- `workflows/` 下所有文件；`scripts/`、`data/`、`prompts/`、`reviews/`、`docs/review_checklist.md`。
- `evidence/pairing_fix/compare.py`、`pf_n8n.py`、`make_bad_samples.py`、`make_compare_outputs.py`、`rerun_blocks.py`、`fake_model.js`、`scenarios/`、`results/` 下已有的文件（`results/rehearsal/blocks.md` 除外，它按第 2、3 节改）。
- `RERUN.md` 的第 1 块和第 3 到 9 块：一个字节都不动。第 2 块只改 `docker run` 命令后面的几行（第 22 处）。
- `README.md`：只改第 136 行里的一句（第 1 处）。`docs/contract.md`：只改第 19 行里的一句（第 2 处）。
- 监工的文件：`brief.md`、`brief_addendum1.md`、`brief_rework1.md`、`brief_rework1b.md`、`brief_rework2.md`、`supervisor_check.md`。
- `rework1.md` 的正文（只在最上面加一行，见 3.3）。
- 不删任何文件。不合并，不推送，不改 git 设置，不改历史。

## 2. 逐句替换（26 处）

每一处的"旧"在所在文件里正好出现 1 次（监工在 `9f5cf0a` 上逐处数过）。"旧"没有写满整行的，只换写出来的这一段，同一行别的字不动。

### 2.1 审查 P0-1：换掉草稿步骤那一句

**第 1 处。`README.md`**　审查 P0-1。依据：导出里的连线是 `Triage Result` → `Write Draft`（第 986 到 996 行）→ `Write Log`（第 997 到 1007 行）→ `Mark Processed`（第 1008 到 1018 行）；R1 到 R7 里 `Write Draft`、`Write Log` 每次运行各交出 1 项（`results/node_items.md` 第 1 节）。旧句按字面成了两步都直接用草稿步骤交出的项。

旧：

```
The new step must still pass on 1 item for each email, as `Write Draft` does, because `Write Log` and `Mark Processed` run on what it passes on.
```

新：

```
The new step must still pass on 1 item for each email, as `Write Draft` does: that item triggers `Write Log`, and the item `Write Log` passes on triggers `Mark Processed`.
```

**第 2 处。`docs/contract.md`**　审查 P0-1，同上。

旧：

```
has to consume the Triage result and pass on 1 item for each email, as the draft node does, because the log node and the input segment's last step run on what it passes on.
```

新：

```
has to consume the Triage result and pass on 1 item for each email, as the draft node does: that item triggers the log node, and the item the log node passes on triggers the input segment's last step.
```

连带要同步的两个文件：

- `evidence/S6/readme_numbers.md` 第 33 行：换成改完以后的 README 第 136 行整行，一字不差（`scripts/check_readme.py` 查这个）。
- `evidence/pairing_fix/readme_changes.md`：
  - 第 1 节"第 136 行"里"现在的两句"那个代码块，换成改完以后的两句；上面的括号说明后面加一句"〔返工 2，审查第 2 轮 P0-1〕最后一句又改了一次"。
  - 同一节依据里最后一条（以 "The new step must still pass on 1 item for each email" 开头的那条），整条换成下面这条：

    ```
    - "The new step must still pass on 1 item for each email, as `Write Draft` does: that item triggers `Write Log`, and the item `Write Log` passes on triggers `Mark Processed`."〔返工 2，审查第 2 轮 P0-1〕：连线是 `Triage Result` → `Write Draft`（第 986 到 996 行）→ `Write Log`（第 997 到 1007 行）→ `Mark Processed`（第 1008 到 1018 行）→ `Next Email`（第 1019 到 1029 行）。`Write Log` 只从 `Write Draft` 收输入，`Mark Processed` 只从 `Write Log` 收输入。"as `Write Draft` does" 和 "the item `Write Log` passes on"：R1 到 R7 里 `Write Draft`、`Write Log` 每次运行各交出 1 项（`results/node_items.md` 第 1 节）。返工 1 写的是 "because `Write Log` and `Mark Processed` run on what it passes on"，按字面成了两步都直接用草稿步骤交出的项，和连线对不上；这次照连线一步一步写。两步各从哪里读值，前一句和上面几条已经写了，没有变。这是照文件和记录推的；换掉 `Write Draft` 这件事没有做过，也没有测过（同一行原有的 "This swap has not been built or tested."，留着）。
    ```

  - 合同第 19 行那一段（"现在（〔返工 1，审查第 1 轮 P0-2〕）："下面的代码块和依据）：代码块换成改完以后的那一句，标题改成"现在（〔返工 1，审查第 1 轮 P0-2〕；〔返工 2，审查第 2 轮 P0-1〕句尾又改了一次）："；依据的第一句"同第 1 节第 136 行最后一句（…）"留着，在这一段依据的最后加一句："返工 1 写的是 "because the log node and the input segment's last step run on what it passes on"，和 README 那一句同样的问题，这次同样改。"

### 2.2 审查 P0-2：谁跑过版本命令；连带的"现在开着"

演练实例现在还开着，但合并以后监工会删掉它，所以"running now"、"现在开着"这类话改成带时间的说法。

**第 3 处。`evidence/pairing_fix/env.md`**　审查 P0-2。依据：`results/rehearsal/blocks.md` 表里 14:19:46 那一行；`supervisor_check.md` 第 10.4 节。

旧：

```
- n8n version: block 2 printed `Version: 3.6.5` from the start log. `n8n --version` was not run in this container, and the environment variable names were not looked up again in its code (same image as the first instance).
```

新：

```
- n8n version: in the rehearsal, block 2 printed `Version: 3.6.5` from the start log (`results/rehearsal/blocks.md`, 14:19:46); the executor did not run `n8n --version` in this container and did not look up the environment variable names again in its code (same image as the first instance). Afterwards the supervisor ran `docker exec n8n-pairing-test n8n --version` in it during the spot check; it printed 3.6.5 (`supervisor_check.md` section 10.4).
```

**第 4 处。`evidence/pairing_fix/env.md`**　监工自查。旧句 "the judged results match the ones of the first instance" 说得含糊，"Not done again on this instance" 没限定是谁。依据：`results/rehearsal/A/`、`B/`、`C/`、`D/`、`PF4/` 和 `results/R2/` 到 `R5/`、`results/PF4/` 的 `compare_output.txt` 最后一行都是 `exit code: 0`；`supervisor_check.md` 第 10.4 节。

旧：

```
- Not done again on this instance: the cell-by-cell check of `demo_orders`, `demo_faq` and `demo_expected` against the CSV files (line 54 above is about the first instance; here block 4 printed the numbers of rows added, 20, 30 and 12). Each execution does count the rows of `demo_orders` (30), `demo_faq` (12) and `demo_expected` (20) before it starts (`pf_n8n.py run`), and the judged results match the ones of the first instance (`results/rehearsal/*/compare_output.txt`, all exit 0).
```

新：

```
- Not done on this instance by the executor: the cell-by-cell check of `demo_orders`, `demo_faq` and `demo_expected` against the CSV files (line 54 above is about the first instance; here block 4 printed the numbers of rows added, 20, 30 and 12). Each execution does count the rows of `demo_orders` (30), `demo_faq` (12) and `demo_expected` (20) before it starts (`pf_n8n.py run`). `compare.py` ended with exit code 0 for rehearsal A, B, C and D, each against its own scenario, and for before20 against after20, as it did for R2 to R5 and for R6 against R7 (the `compare_output.txt` in `results/rehearsal/A/`, `B/`, `C/`, `D/` and `PF4/`). The supervisor's spot check counted the rows of these 3 tables on this instance (30, 12 and 20) and did not compare them cell by cell (`supervisor_check.md` section 10.4).
```

**第 5 处。`evidence/pairing_fix/env.md`**　监工自查（过了时间就不对）。

旧：

```
## Rehearsal instance (rework 1, running now)
```

新：

```
## Rehearsal instance (rework 1)
```

**第 6 处。`evidence/pairing_fix/env.md`**　监工自查。第 2 块这一轮要改（第 22 处），"run as written" 就不再成立。

旧：

```
by the blocks of `RERUN.md` sections 1 to 5, run as written (`results/rehearsal/blocks.md`)
```

新：

```
by the blocks of `RERUN.md` sections 1 to 5, run as they stood then (`results/rehearsal/blocks.md`; the end of block 2 was changed afterwards, see `RERUN.md`, Rehearsal)
```

**第 7 处。`evidence/pairing_fix/env.md`**　监工自查（过了时间就不对）。

旧：

```
It is left running, as `brief_rework1.md` section 3.2 asks.
```

新：

```
It was left running when rework 1 was delivered, as `brief_rework1.md` section 3.2 asks; removing it is left to the supervisor (`brief.md` section 4, point 5).
```

**第 8 处。`evidence/pairing_fix/acceptance.md`**　审查 P0-2。

旧：

```
- 〔返工 1〕演练实例上没有再逐格核对三张固定数据表和 CSV，也没有在容器里再跑 `n8n --version`（`env.md` 最后一节）。
```

新：

```
- 〔返工 1〕演练实例上，执行者没有再逐格核对三张固定数据表和 CSV，也没有在容器里跑 `n8n --version`（版本是第 2 块从启动日志里读的）。〔返工 2，审查第 2 轮 P0-2〕监工之后抽查时在这个容器里跑过 `n8n --version`，打出 3.6.5，并数过这三张表的行数（30、12、20），没有逐格核对（`supervisor_check.md` 第 10.4 节；`env.md` 最后一节）。
```

**第 9 处。`evidence/pairing_fix/acceptance.md`**　监工自查（过了时间就不对）。

旧：

```
跑了 6 次执行（`runs.md` 最后一节 H1 到 H6），现在开着。
```

新：

```
跑了 6 次执行（`runs.md` 最后一节 H1 到 H6），返工 1 交付时开着（由监工在证据存好以后删，简报第 4 节第 5 点）。
```

**第 10 处。`evidence/pairing_fix/writes.md`**　监工自查（过了时间就不对）。

旧：

```
label `purpose=pairing_fix`)**, running now.
```

新：

```
label `purpose=pairing_fix`)**, left running when rework 1 was delivered.
```

**第 11 处。`evidence/pairing_fix/writes.md`**　监工自查（过了时间就不对）。

旧：

```
The rehearsal instance is left running.
```

新：

```
The rehearsal instance was left running when rework 1 was delivered.
```

### 2.3 审查 P0-3：`RERUN.md` 的导言；连带的几句

**第 12 处。`evidence/pairing_fix/RERUN.md`**　审查 P0-3。依据：设置文件的 8 行里有主机端口、所有者账号和密码、假模型端口、假密钥，第 3 块把 API key 也加进这个文件；`pf_n8n.py` 里这几样都只从环境变量读，没有默认值；`fake_model.js` 的端口从命令行参数来，不给就退出。`127.0.0.1` 写在 `RERUN.md`（`9f5cf0a` 那一版的第 15、45、91 行）和 `pf_n8n.py`、`fake_model.js` 里；5678 在 `RERUN.md` 和这两个脚本里只出现在那一版的第 45 行。〔监工更正，2027-01-01，抽查返工 2 时：这一条依据原来写的是"脚本里这几样都只从环境变量读，没有默认值。`127.0.0.1` 写在本文件第 15、45、91 行和 `pf_n8n.py`、`fake_model.js` 里；5678 只在第 45 行。"，对 `fake_model.js` 说宽了，"本文件"指的是 `RERUN.md`。给执行者照抄的新句没有变。〕

旧：

```
Every address, port, password and key comes from a local settings file (step 1); none is written in the scripts or in this file.
```

新：

```
The host port, the owner account and its password, the fake model's port and the fake key are set in a local settings file (step 1), where step 3 also stores the API key; none of them is written in the scripts or in this file. Two values are fixed and written out: the loopback address `127.0.0.1` (in this file and in the scripts) and the container's own port 5678 (in the `docker run` command of step 2).
```

**第 13 处。`evidence/pairing_fix/RERUN.md`**　审查 P0-3 和监工自查。依据：第 1 到 8 块的第一行都是加载设置文件那一句，第 9 块没有。去掉 "so that it stops at its first failing command"（管道和条件里的失败 `zsh -e` 不会停，字面不成立）和 "exactly"。

旧：

```
Save a block to a file and run it with `zsh -e <file>` from the repository root, so that it stops at its first failing command; the block's exit code is then the one to look at. Every block starts by loading the settings file, so the blocks can run in separate shells. `evidence/pairing_fix/rerun_blocks.py` does exactly this:
```

新：

```
Save a block to a file and run it with `zsh -e <file>` from the repository root; the block's exit code is the one to look at. Blocks 1 to 8 start by loading the settings file, so they can run in separate shells; block 9 (clean up) reads no settings. `evidence/pairing_fix/rerun_blocks.py` does this:
```

**第 14 处。`evidence/pairing_fix/RERUN.md`**　监工自查。依据：`compare.py` 的 `scenario` 模式除了存下来的 4 个文件，还读场景文件（第 187 行）、答案表（第 188 行）、两份 CSV（第 94、103 行）和工作流文件（第 192 行）。新句里的 here 指这一块里的这条命令（`pf4` 模式读的文件不一样）。

旧：

```
`compare.py` needs no n8n: it reads only these files; what it checks is listed at the top of `compare.py`.
```

新：

```
`compare.py` needs no n8n: here it reads these saved files and files of this repository (the scenario file, the answer table `answers_4.json`, `data/demo_orders.csv`, `data/demo_faq.csv` and `workflows/01_triage_and_draft.json`); what it checks is listed at the top of `compare.py`.
```

**第 15 处。`evidence/pairing_fix/RERUN.md`**　监工自查。依据：`make_bad_samples.py` 的对照里 R1 是没动过的记录，预期就是退出 1，所以 "every unbroken run passes" 不成立。

旧：

```
(exit 0: every unbroken run passes and every broken sample fails)
```

新：

```
(exit 0: each of its cases ended with the exit code expected for it)
```

### 2.4 审查 P0-4：`results/rehearsal/blocks.md`

**第 16 处。`evidence/pairing_fix/results/rehearsal/blocks.md`**　监工自查。依据：这份 `blocks.md` 和 5 份 `compare_output.txt` 是块跑完以后另加的（同一文件下面自己写着）；两份测试副本和 `test_copy_check.md` 是第 5、8 块写的。

旧：

```
`PF_OUT` was `evidence/pairing_fix/results/rehearsal`, so the files of this folder are what the blocks wrote.
```

新：

```
`PF_OUT` was `evidence/pairing_fix/results/rehearsal`: the blocks wrote the 6 run folders (`A`, `B`, `C`, `D`, `before20`, `after20`), the 2 test copies and `test_copy_check.md` there. This file and the 5 `compare_output.txt` files were added afterwards (below).
```

**第 17 处。`evidence/pairing_fix/results/rehearsal/blocks.md`**　监工自查。"now waits" 改成过去时，"up to 180 seconds" 改成循环实际做的事。

旧：

```
the wait loop in `RERUN.md` section 2 now waits (up to 180 seconds) until the start log has `Editor is now accessible` and `/healthz` answers. `rerun_blocks.py check`: 9 blocks, `zsh -n` exit 0
```

新：

```
the wait loop in `RERUN.md` section 2 was changed to try up to 180 times, with a 1-second pause after each try that fails, until the start log has `Editor is now accessible` and `/healthz` answers. `rerun_blocks.py check` then: 9 blocks, `zsh -n` exit 0
```

**第 18 处。`evidence/pairing_fix/results/rehearsal/blocks.md`**　审查 P0-4。依据：`before20/`、`after20/` 各只有 4 个文件；`PF4/` 只有 1 份 `compare_output.txt`。

旧：

```
Each folder here has the files `pf_n8n.py run` saved and a `compare_output.txt`; `PF4/compare_output.txt` judges before20 against after20.
```

新：

```
Each of the 6 run folders has the 4 files `pf_n8n.py run` saved (`before.json`, `after.json`, `requests.jsonl`, `run.json`). `A`, `B`, `C` and `D` also have a `compare_output.txt` each; before20 and after20 share 1, `PF4/compare_output.txt`, which judges before20 against after20.
```

### 2.5 监工自查：坏样本那两句，`runs.md` 那一句

**第 19 处。`evidence/pairing_fix/readme_changes.md`**　监工自查。依据：`results/bad_samples/outputs.txt` 里有的样本不止报一项（比如改 `run_id` 的样本除了 `[run-id]` 还报了别的行），"而且只让它" 不成立。

旧：

```
每一项都有让它、而且只让它不通过的坏样本
```

新：

```
每一项都有让它不通过的坏样本（有的样本同时报了别的项，哪份报了哪几项见 `outputs.txt`）
```

**第 20 处。`evidence/pairing_fix/acceptance.md`**　监工自查，同上。

旧：

```
27 个都和预期一样，每份坏样本的问题行是它该抓的那一项。
```

新：

```
27 个都和预期一样：每份坏样本都退出 1，问题行里有它该抓的那一项（有的样本同时报了别的项，见 `results/bad_samples/outputs.txt`）。
```

**第 21 处。`evidence/pairing_fix/runs.md`**　监工自查（没限定是谁）。**注意：`runs.md` 是 `make_runs_md.py` 生成的，这一句要在 `make_runs_md.py` 里改，再重新生成 `runs.md`；`make_runs_md.py --check` 要退出 0。`make_runs_md.py` 只改这一句。**

旧：

```
its `compare_output.txt` is from the earlier `compare.py`, and the current one was not run on it.
```

新：

```
its `compare_output.txt` is from the earlier `compare.py`; the executor did not run the current one on it.
```

### 2.6 审查 P1-1：`RERUN.md` 第 2 块的结尾，和跟着要改的说明

**第 22 处。`evidence/pairing_fix/RERUN.md`**　审查 P1-1。第 2 块只改这几行，`docker run` 命令和它前面的行不动。监工用替身试过这一版（第 4 节的 4 个情况）：退出码 1、1、0、1；现在这一版是 0、0、0、1。

旧：

```
for i in {1..180}; do
  docker logs n8n-pairing-test 2>&1 | grep -q 'Editor is now accessible' && curl -fs "$N8N_URL/healthz" >/dev/null && break
  sleep 1
done
docker logs n8n-pairing-test 2>&1 | grep 'Version: 3.6.5'
```

新：

```
ready=0
for i in {1..180}; do
  if docker logs n8n-pairing-test 2>&1 | grep -q 'Editor is now accessible' && curl -fs "$N8N_URL/healthz" >/dev/null; then
    ready=1; break
  fi
  sleep 1
done
if [[ $ready != 1 ]]; then
  echo "n8n did not become ready: after 180 tries the start log has no 'Editor is now accessible' line or /healthz does not answer" >&2
  exit 1
fi
docker logs n8n-pairing-test 2>&1 | grep 'Version: 3.6.5'
```

**第 23 处。`evidence/pairing_fix/RERUN.md`**　审查 P1-1 和监工自查（"up to 3 minutes" 不是循环实际做的事）。

旧：

```
The last line must print `Version: 3.6.5`. The loop waits up to 3 minutes for the line `Editor is now accessible` in the start log, because `/healthz` already answers while the database is still being set up, before n8n prints its version (seen in the rehearsal, `results/rehearsal/blocks.md`).
```

新：

```
The last line must print `Version: 3.6.5`. The loop tries up to 180 times, with a 1-second pause after each try that fails, until the start log has the line `Editor is now accessible` and `/healthz` answers; if the 180 tries run out first, the block prints a message on the error output and ends with exit code 1. The loop waits for the log line as well because, in the rehearsal, `/healthz` already answered while the database was still being set up, before n8n printed its version (`results/rehearsal/blocks.md`).
```

**第 24 处。`evidence/pairing_fix/RERUN.md`**　监工自查。第 2 块改了以后，"All 9 blocks above were run as written" 和 "(the block as it stands now)" 都不再成立。依据：第 1、3 到 9 块在 `e556491`、`2ffdebc`、`9f5cf0a` 三个提交里逐字节相同；第 2 块演练时跑过两版（`e556491` 那版和 `2ffdebc` 那版），只差 `docker run` 命令后面的几行。

旧：

```
All 9 blocks above were run as written on January 1, 2027 between 14:18 and 14:22 UTC, with a new `PF_STATE` while the old state file `.local/pairing_fix/state.json` stayed in place. In order (`results/rehearsal/blocks.md`): block 9 deleted the instance of the earlier run (exit code 0); block 1 ended with exit code 0; block 2 ended with exit code 1, because `/healthz` answered before n8n had finished setting up its database, so the version line was not in the log yet. Its wait loop was then changed to wait for `Editor is now accessible` as well (the block as it stands now), block 9 removed
```

新：

```
The blocks above were run on January 1, 2027 between 14:18 and 14:22 UTC, with a new `PF_STATE` while the old state file `.local/pairing_fix/state.json` stayed in place. Blocks 1 and 3 to 9 ran as they stand now; block 2 ran in 2 earlier versions, which differ from the block above only in the lines after the `docker run` command. In order (`results/rehearsal/blocks.md`): block 9 deleted the instance of the earlier run (exit code 0); block 1 ended with exit code 0; block 2, in its first version, ended with exit code 1, because `/healthz` answered before n8n had finished setting up its database, so the version line was not in the log yet. Its wait loop was then changed to wait for `Editor is now accessible` as well, block 9 removed
```

**第 25 处。`evidence/pairing_fix/RERUN.md`**　监工自查，同上。

旧：

```
Not rehearsed as written: scenario A on the version before the fix (see step 6); block 1 refusing a port in use; block 9 at the end (the rehearsal instance was left running).
```

新：

```
Not rehearsed as written: scenario A on the version before the fix (see step 6); block 1 refusing a port in use; block 9 at the end (the rehearsal instance was left running); block 2 as it stands now (see above).
```

**第 26 处。`evidence/pairing_fix/results/rehearsal/blocks.md`**　监工自查，同上。

旧：

```
and run as it stands with `zsh -e`, from the repository root,
```

新：

```
and run as it stood at that time with `zsh -e`, from the repository root,
```

## 3. 要加的（不是替换）

### 3.1 `RERUN.md` 演练一节

在第 24 处改完的那一段后面、"Not rehearsed as written" 那一行前面，加一段（前后各空一行）：

```
After the rehearsal, the end of block 2 was changed once more (review round 2): when the 180 tries run out, the block prints a message and ends with exit code 1, where before it went on to the version line. Block 2 as it stands now was not run on a container. It was checked with `python3 evidence/pairing_fix/rerun_blocks.py check` (`zsh -n`) and with `python3 evidence/pairing_fix/test_rerun_wait.py`, which runs the block with stand-ins for `docker`, `curl` and `sleep` (4 cases, `results/rerun_wait_test.txt`).
```

### 3.2 `results/rehearsal/blocks.md`

在 "## Not rehearsed as written" 前面加一节：

```
## After the rehearsal (rework 2)

The end of block 2 was changed once more (review round 2, P1-1): when the 180 tries run out, the block prints a message and ends with exit code 1, where before it went on to the version line. Block 2 in this version was not run on a container. It was checked with `python3 evidence/pairing_fix/rerun_blocks.py check` (9 blocks, `zsh -n` exit 0) and with `python3 evidence/pairing_fix/test_rerun_wait.py` (4 cases with stand-ins for `docker`, `curl` and `sleep`; `results/rerun_wait_test.txt`). Blocks 1 and 3 to 9 were not changed.
```

在 "## Not rehearsed as written" 的列表里，"Block 9 at the end" 那一条后面加一条：

```
- Block 2 as it stands after rework 2: not run on a container (section above).
```

### 3.3 `rework1.md`

标题下面加一行（前后各空一行），正文别的不动：

```
〔返工 2 加的一行〕这是返工 1 交付时的记录，正文没有再改。之后改了的句子和脚本见 `rework2.md`。
```

### 3.4 `acceptance.md`

- PF-7 那一行的最后一格末尾加：

  ```
  〔返工 2，审查第 2 轮〕README 第 136 行和合同第 19 行各改了一句（P0-1）；`RERUN.md` 的导言、第 2 块的结尾和说明、演练一节改了（P0-3、P1-1）：第 2 块试满 180 次还没就绪时，现在打印一句话并退出 1。改完以后的第 2 块没有在容器上跑过，只过了 `zsh -n` 和替身测试（`test_rerun_wait.py`，4 个情况，`results/rerun_wait_test.txt`）。改了哪几句在 `rework2.md`。
  ```

- "没测到"的列表最后加一条：

  ```
  - 〔返工 2〕`RERUN.md` 第 2 块改完以后的版本没有在容器上跑过（演练跑的是它之前的两版）；只过了语法检查和替身测试（`results/rerun_wait_test.txt`）。
  ```

- "对临时 n8n 和 docker 做了什么"一节最后加一句：

  ```
  〔返工 2〕这一轮执行者没有对临时 n8n 和 docker 做任何操作：没有调 `docker`，没有向 n8n 发请求。
  ```

  这一句只有在你确实没做的时候才写。做了任何一次，照实写做了什么，并在汇报里说。

## 4. 新测试：`evidence/pairing_fix/test_rerun_wait.py`

目的：证明第 2 块改完以后，没就绪时退出 1，而且这个测试抓得住旧的毛病。不连 Docker，不发请求。

- 第 2 块的文字用 `rerun_blocks.py` 里的 `blocks()` 从 `RERUN.md` 取，取到的就是文件里现在的那一块，不另抄一份。
- 在块前面放三个 shell 函数当替身：`docker`、`curl`、`sleep`。`docker` 替身要应付块里用到的三种调用（`volume create`、`run`、`logs`），遇到别的子命令就报错并返回非 0。`sleep` 替身立刻返回。用临时目录里的一份假设置文件（`N8N_URL`、`N8N_PORT` 填假值）当 `PF_SETTINGS`，用 `zsh -e` 跑。
- 每个情况跑完，核对替身确实被调用过（比如记调用的文件里 `docker logs` 至少 1 次），防止真的命令被叫到。
- 4 个情况，和各自该有的结果：

  | # | 启动日志 | `/healthz` | 该退出 | 错误输出里有没有 "did not become ready" |
  |---|---|---|---|---|
  | 1 | 从一开始就有版本行和 `Editor is now accessible` | 一直失败 | 1 | 有 |
  | 2 | 有版本行，一直没有 `Editor is now accessible` | 一直成功 | 1 | 有 |
  | 3 | 有版本行；第 5 次看日志起有 `Editor is now accessible` | 一直成功 | 0（标准输出有 `Version: 3.6.5`） | 没有 |
  | 4 | 有 `Editor is now accessible`，没有版本行 | 一直成功 | 1 | 没有 |

- 对照：同样 4 个情况再跑在 `2ffdebc` 那一版的第 2 块上（用 `git show 2ffdebc:evidence/pairing_fix/RERUN.md` 取，同样的取块办法）。该有的退出码是 0、0、0、1，也就是第 1、2 个情况在旧块上退出 0，这就是审查说的毛病。
- 脚本把两组结果写进 `evidence/pairing_fix/results/rerun_wait_test.txt`（每个情况一行：情况、退出码、该有的退出码、有没有那句话；不写时间、临时路径），两组都和上表一样才退出 0，否则退出 1。文件开头写明：这是替身测试，没有启动容器，没有发请求。
- `run_checks.py` 的 self-tests 组加一行 `python3 evidence/pairing_fix/test_rerun_wait.py`，预期 0。

## 5. 新文件 `evidence/pairing_fix/rework2.md`

中文，短。写这些：

- 你的模型和推理强度（取自派活信息），开始、结束时间（`date -u`）。
- 一张表：第 2 节的 26 处和第 3 节加的几处，每处一行：编号、文件、改完以后的行号、照抄了没有。有任何一处没有照抄，写明原因。
- 第 2.1 节连带同步的两个文件各改了什么。
- 第 4 节测试的两组退出码。
- 这一轮没做的：没有碰 Docker 和 n8n，没有重跑执行，没有在容器上跑改完以后的第 2 块。
- 各项检查的退出码见 `checks.md`（这一轮重新生成）。

不要在 `rework2.md` 里另写对工作流、证据的新判断；要写的事实只有上面这些。

## 6. 交付前检查和提交

1. `git diff 9f5cf0a --stat` 里只有这些文件：`README.md`、`docs/contract.md`、`evidence/S6/readme_numbers.md`，和 `evidence/pairing_fix/` 下的 `RERUN.md`、`acceptance.md`、`env.md`、`writes.md`、`runs.md`、`make_runs_md.py`、`readme_changes.md`、`rework1.md`、`rework2.md`（新）、`test_rerun_wait.py`（新）、`run_checks.py`、`checks.md`、`results/rehearsal/blocks.md`、`results/rerun_wait_test.txt`（新）。多了或少了，汇报里说明。
2. `README.md` 和 `docs/contract.md` 各只有 1 行有改动（`git diff 9f5cf0a --numstat`：各 1 增 1 删）。
3. `RERUN.md` 的第 1、3 到 9 块和 `9f5cf0a` 逐字节相同（自己取块比一次，把做法和结果写进 `rework2.md`）。
4. 用 `run_checks.py` 重新生成 `checks.md`。每项都按退出码看，不接管道。要有的项：`scripts/check_readme.py`、`check_data.py`、`check_prompt.py`、`check_segments.py`、`check_scorer.py`、`check_review.py`，`evidence/S6/check_part2_sentences.py`，`evidence/pairing_fix/check_pf5.py`、`make_inputs.py --check`、`make_runs_md.py --check`、`node_items.py --check`、`make_compare_outputs.py --check`、`make_bad_samples.py`、`test_check_part2.py`、`rerun_blocks.py check`、`test_rerun_wait.py`，`git add` 以后的 `scripts/check_redlines.py .` 和 `scripts/check_redlines.py . --range main..HEAD`。全部预期 0。
5. 提交：`TZ=UTC git commit`，在 `fix-pairing` 上，作者身份不改；提交说明里不写账号、地址、端口。提交以后再跑一次 `python3 scripts/check_redlines.py . --range main..HEAD`，要 0。

## 7. 汇报（worker_done）

- 提交号。
- 26 处和加的几处是不是都照抄了；有没有停下来问过。
- 第 4 节两组退出码。
- `checks.md` 里有没有不是预期的项。
- 你在做的过程中又看到的、这份说明没列的、和文件或记录对不上的句子：列出来（文件、行、哪里对不上），**不要自己改**，由监工定。
