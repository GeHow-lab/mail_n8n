#!/usr/bin/env python3
"""核对 S2-4：提示词文件和导出工作流里的系统提示词逐字节相同。

用法：python3 scripts/check_prompt.py [提示词文件 工作流JSON]
不带参数时用 prompts/system_prompt.md 和 workflows/01_triage_and_draft.json。
规则：工作流里必须正好一个 AI Agent 节点（@n8n/n8n-nodes-langchain.agent），
取它的 parameters.options.systemMessage；它必须是固定文字（不以 = 开头，不含 {{ ）。
提示词文件的字节和这段文字的 UTF-8 字节相同，或者只在末尾多正好一个换行符，才算一致。
退出码：0 一致；1 不一致；2 文件读不了或结构不对。只用标准库（Python 3.9）。
"""
import json
import os
import sys

AGENT_TYPE = "@n8n/n8n-nodes-langchain.agent"


def fail(code, msg):
    print("FAIL " + msg)
    sys.exit(code)


def main(argv):
    root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    if len(argv) == 2:
        prompt_path, wf_path = argv
    elif not argv:
        prompt_path = os.path.join(root, "prompts", "system_prompt.md")
        wf_path = os.path.join(root, "workflows", "01_triage_and_draft.json")
    else:
        fail(2, "用法：check_prompt.py [提示词文件 工作流JSON]")
    try:
        with open(prompt_path, "rb") as f:
            prompt = f.read()
    except OSError as e:
        fail(2, "读不了提示词文件：%s" % e)
    try:
        with open(wf_path, encoding="utf-8") as f:
            wf = json.load(f)
    except (OSError, ValueError) as e:
        fail(2, "读不了工作流 JSON：%s" % e)
    nodes = wf.get("nodes") if isinstance(wf, dict) else None
    agents = [n for n in nodes or [] if isinstance(n, dict) and n.get("type") == AGENT_TYPE]
    if len(agents) != 1:
        fail(2, "工作流里 AI Agent 节点应当正好 1 个，实际 %d 个" % len(agents))
    sm = ((agents[0].get("parameters") or {}).get("options") or {}).get("systemMessage")
    if not isinstance(sm, str) or not sm:
        fail(2, "AI Agent 节点没有 parameters.options.systemMessage 文字")
    if sm.startswith("=") or "{{" in sm:
        fail(1, "系统提示词是表达式（以 = 开头或含 {{ ），应当是固定文字")
    want = sm.encode("utf-8")
    if prompt not in (want, want + b"\n"):
        i = next((k for k in range(min(len(prompt), len(want))) if prompt[k] != want[k]),
                 min(len(prompt), len(want)))
        fail(1, "不一致：第一个不同的字节在第 %d 字节（文件 %d 字节，JSON 里 %d 字节）"
             % (i, len(prompt), len(want)))
    print("OK 提示词一致：%s 和 %s 里 AI Agent 节点「%s」的系统提示词逐字节相同（%d 字节%s）"
          % (os.path.relpath(prompt_path, root), os.path.relpath(wf_path, root), agents[0].get("name"),
             len(want), "，文件末尾多一个换行符" if len(prompt) == len(want) + 1 else ""))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
