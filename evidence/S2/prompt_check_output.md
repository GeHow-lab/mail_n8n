# 提示词核对脚本的输出（S2-4）

结论：`scripts/check_prompt.py` 在仓库文件上退出 0（一致）；6 个坏样本全部退出非 0（3 个退出 1，3 个退出 2）。

## 脚本怎么判

- 不带参数时比 `prompts/system_prompt.md` 和 `workflows/01_triage_and_draft.json`；也可以传两个路径。
- 工作流里必须**正好一个** AI Agent 节点（类型 `@n8n/n8n-nodes-langchain.agent`），取它的 `parameters.options.systemMessage`。
- 这段文字必须是固定文字：不以 `=` 开头，不含 `{{`。以 `=` 开头在 n8n 里表示表达式，运行时会被改写，文件和 JSON 再相同也不算数。
- 提示词文件的字节和这段文字的 UTF-8 字节相同，或者只在末尾多**正好一个**换行符，才算一致。多一个换行是因为文本文件习惯以换行结尾，而 n8n 里的提示词没有。
- 退出码：0 一致；1 不一致（包括成了表达式）；2 文件读不了或结构不对（没有或多于一个 AI Agent 节点、没有系统提示词）。
- 只用 Python 3.9 的标准库。

## 坏样本怎么做的

6 个样本放在会话临时目录里，不进仓库。每个样本是一对文件（`system_prompt.md` 和 `workflow.json`），都从仓库里的两个文件复制后只改一处：

| 样本 | 改了什么 |
|---|---|
| 1_prompt_char_changed | 提示词文件第一行的 `triage` 改成 `triagE`（第 9 字节） |
| 2_prompt_missing | 不放提示词文件 |
| 3_json_char_changed | JSON 里系统提示词第一次出现的 `Quillmoor` 改成 `quillmoor`（第 57 字节） |
| 4_no_agent_node | JSON 里删掉 AI Agent 节点 |
| 5_two_agent_nodes | JSON 里把 AI Agent 节点复制一份，改名 `Triage Agent 2` |
| 6_both_prefixed_equals | 提示词文件和 JSON 里的系统提示词最前面都加一个 `=`（两边仍然相同） |

## 输出原文和退出码

临时目录的路径换成了 `<临时目录>`，别的照抄。

```
$ python3 scripts/check_prompt.py ; echo "exit=$?"
OK 提示词一致：prompts/system_prompt.md 和 workflows/01_triage_and_draft.json 里 AI Agent 节点「Triage Agent」的系统提示词逐字节相同（5016 字节，文件末尾多一个换行符）
exit=0

$ python3 scripts/check_prompt.py <临时目录>/1_prompt_char_changed/system_prompt.md <临时目录>/1_prompt_char_changed/workflow.json ; echo "exit=$?"
FAIL 不一致：第一个不同的字节在第 9 字节（文件 5017 字节，JSON 里 5016 字节）
exit=1

$ python3 scripts/check_prompt.py <临时目录>/2_prompt_missing/system_prompt.md <临时目录>/2_prompt_missing/workflow.json ; echo "exit=$?"
FAIL 读不了提示词文件：[Errno 2] No such file or directory: '<临时目录>/2_prompt_missing/system_prompt.md'
exit=2

$ python3 scripts/check_prompt.py <临时目录>/3_json_char_changed/system_prompt.md <临时目录>/3_json_char_changed/workflow.json ; echo "exit=$?"
FAIL 不一致：第一个不同的字节在第 57 字节（文件 5017 字节，JSON 里 5016 字节）
exit=1

$ python3 scripts/check_prompt.py <临时目录>/4_no_agent_node/system_prompt.md <临时目录>/4_no_agent_node/workflow.json ; echo "exit=$?"
FAIL 工作流里 AI Agent 节点应当正好 1 个，实际 0 个
exit=2

$ python3 scripts/check_prompt.py <临时目录>/5_two_agent_nodes/system_prompt.md <临时目录>/5_two_agent_nodes/workflow.json ; echo "exit=$?"
FAIL 工作流里 AI Agent 节点应当正好 1 个，实际 2 个
exit=2

$ python3 scripts/check_prompt.py <临时目录>/6_both_prefixed_equals/system_prompt.md <临时目录>/6_both_prefixed_equals/workflow.json ; echo "exit=$?"
FAIL 系统提示词是表达式（以 = 开头或含 {{ ），应当是固定文字
exit=1
```

写完全部证据后又在仓库文件和这 6 个样本上重跑了一遍，退出码相同（0；1、2、1、2、2、1）。
