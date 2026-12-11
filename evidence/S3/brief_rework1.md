# S3 第 1 次返工说明

> 监工写给执行者，2026-12-11。依据 `reviews/S3_r1.md`（第 1 轮完整审查：P0 1、P1 0、P2 1、P3 1；九条验收的证据审查者逐条复核都成立）。
> 这一轮**不动 n8n**：不改工作流、不执行、不重新导出。`workflows/01_triage_and_draft.json` 一个字节都不变。

先读 `reviews/S3_r1.md` 的"问题"一节。

## 要改的

### 1. P0（红线第 7 条：证据和导出的 JSON 对不上）

事实（监工对着导出核过）：`Write Draft` 和 `Write Log` 的 `run_id`、`draft_id` 直接读 Input 段 `Start Run` 的批次号（`$('Start Run').first().json.run_id`）。`Write Draft` 的其余列从当前项取；`Write Log` 的其余列通过关联项读 `Triage Result`（`$('Triage Result').item`）。`Mark Processed` 也读 `Start Run`，它本来就在 Input 段。所以"Output 和 Log 只读 `Triage Result`"这个说法不对。

改法：

1. `evidence/S3/design.md` 第 40 行的"Output 和 Log 只读它"改成上面的事实。
2. 找同样的说法：在 `evidence/S3/*.md`（`brief.md`、`supervisor_check.md` 除外）和 `docs/contract.md` 里，找所有说"输出段、日志段只读（只消费）Triage result""换输入时别的段不用动"这类意思的句子，逐句对照导出，不准确的都改准。找过哪些关键词、每一处怎么处理的，列在报告里。
3. `docs/contract.md` 第 1 节那一段（现在第 19 行）写清批次号的来源，以及换段时要保留什么：批次号由 Input 段的 `Start Run` 每次执行生成一次，Output 段和 Log 段直接读它；换输入时要保留并接通 `Start Run`；换写草稿的节点时要保持和 `Triage Result` 的项关联，日志节点靠它取这一封的结果。"Swapping the output only has to consume the Triage result"那一句相应改准。
4. `evidence/S3/segments.md`：便签全文的摘录不动（它必须和导出逐字一致）。在摘录旁边加一段说明：哪一张便签的哪句话没有提到 Output、Log 还要读 `Start Run` 的批次号；便签在 n8n 里，这一轮不改（改了，导出就和验收跑的那一版不一样了），留给 S4 第 0 步和别的改动一起改。

### 2. P2（预检的"字符"按什么数）

代码不改。`docs/contract.md` 第 2 节预检那一条写明数法：长度按 JavaScript 字符串的 `length` 数，也就是 UTF-16 编码单元，所以基本多文种平面以外的字符（多数表情符号）一个算两个。`evidence/S3/design.md` 讲预检的那一条（第 38 行）跟着加一句。这是监工这一轮允许的 contract 改动，列进 `design.md` 的 contract 改动清单，注明是第 1 轮审查后改的。

### 3. P3

归监工，监工自己改 `supervisor_check.md`。

## 不许做的

- 不动 n8n。不改 `workflows/`、`prompts/`、`scripts/`、`evidence/S3/rows/`、`evidence/S3/pins/`，不改 `runs.md`、`cost.md` 里的数字。
- 不许改的文件照简报第 8 节第 13 点；`reviews/`、`evidence/S3/brief_rework1.md`、`evidence/S3/supervisor_check.md` 不动。
- 除了上面点到的句子，别的不改，不顺手调整其他证据。

## 交付

- `git add` 具体文件之后跑下面五样，都按退出码判，都要是 0：
  - `python3 scripts/check_data.py ; echo "exit=$?"`
  - `python3 scripts/check_prompt.py ; echo "exit=$?"`
  - `python3 scripts/check_segments.py ; echo "exit=$?"`
  - `python3 scripts/check_redlines.py . ; echo "exit=$?"`
  - `python3 scripts/check_redlines.py . --range main..HEAD ; echo "exit=$?"`
- `git diff --stat HEAD -- workflows prompts scripts` 应当是空的。
- 一个提交，提交到 `s3`。
- 报告只写：提交哈希；每一处改了哪个文件的哪几行；第 1 节第 2 点找过的关键词和结果；五项检查的退出码。
