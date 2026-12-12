#!/usr/bin/env python3
"""Make evidence/S5/runs.md from the raw execution records of 03 Draft Review (kept under .local/raw/s5/, not in git).

usage: python3 evidence/S5/make_runs.py .local/raw/s5 > evidence/S5/runs.md   (Python 3.9, standard library only)
Reads 03.exec1.json ... 03.exec16.json (the connector's get_workflow_execution reply with includeData).
Writes only: the start time, the submitted form fields, the status of the execution, the node it stopped at,
the nodes that ran in order with their status, whether Update Draft and Write Log ran, and the title and message
the ending page got (the output of the node before Show Result). No execution id, address or other instance data.
For V1 to V8 it also compares the path with the expected one (brief section 5). Exit 1 when one differs.
"""
import json
import os
import sys

N = 16
PURPOSE = {1: "探路（骨架：表单 → Build Message → 结束页）", 2: "调试：不存在的编号", 3: "调试：已转人工 E-019",
           4: "调试：空编号", 5: "调试：表单外的决定（E-020）", 6: "调试：批准 E-009（写表）",
           7: "调试：退回 E-010，不带 note 键（写表）", 8: "调试：E-009 再提交（已批准）"}
for i, v in enumerate(("V1", "V2", "V3", "V4", "V5", "V6", "V7", "V8")):
    PURPOSE[9 + i] = "验收 " + v
# expected message node and whether the two writing nodes run (brief section 5)
EXPECT = {9: ("Message Done", True), 10: ("Message Done", True), 11: ("Message Not Found", False),
          12: ("Message Not Pending", False), 13: ("Message Not Pending", False), 14: ("Message Not Pending", False),
          15: ("Message Missing Id", False), 16: ("Message Unknown Decision", False)}
WRITERS = ("Update Draft", "Write Log")


def cell(v):
    return json.dumps(v, ensure_ascii=False).replace("|", "\\|")


def main():
    if len(sys.argv) != 2:
        print(__doc__)
        return 2
    raw = sys.argv[1]
    bad = []
    rows, details = [], []
    for i in range(1, N + 1):
        d = json.load(open(os.path.join(raw, "03.exec%d.json" % i), encoding="utf-8"))
        ex, rd = d["execution"], d["data"]["resultData"]
        run = rd["runData"]
        order = sorted(run, key=lambda n: run[n][0]["executionIndex"])
        form = dict(run["Review Form"][0]["data"]["main"][0][0]["json"])
        form.pop("submittedAt", None)
        form.pop("formMode", None)
        fields = "; ".join("`%s`=%s" % (k, cell(v)) for k, v in form.items())
        if "note" not in form:
            fields += "（没有 `note` 键）"
        last = rd.get("lastNodeExecuted")
        statuses = {n: run[n][0].get("executionStatus") for n in order}
        before_ok = all(s == "success" for n, s in statuses.items() if n != "Show Result")
        wrote = [w for w in WRITERS if w in run]
        msg_node = order[-2] if len(order) >= 2 else ""
        out = run[msg_node][0]["data"]["main"][0][0]["json"] if msg_node else {}
        rows.append("| #%d | %s | %s | %s | %s | %s | %s | %s |" % (
            i, ex["startedAt"][11:19], PURPOSE[i], fields, ex["status"], last,
            "是（%s）" % "、".join(wrote) if wrote else "否", "是" if before_ok else "否"))
        details.append("### #%d %s\n\n- 运行的节点（按顺序）：%s\n- 显示的标题：%s\n- 显示的正文：%s\n" % (
            i, PURPOSE[i], " → ".join("%s（%s）" % (n, statuses[n]) for n in order),
            cell(out.get("title")), cell(out.get("message"))))
        if i in EXPECT:
            node, writes = EXPECT[i]
            ok = (msg_node == node and bool(wrote) == writes and (not writes or wrote == list(WRITERS))
                  and ex["status"] == "waiting" and last == "Show Result" and before_ok)
            details[-1] += "- 和简报第 5 节的应有结果比：%s（应走 %s，%s）\n" % (
                "一致" if ok else "不一致", node, "改草稿和写日志都运行" if writes else "改草稿和写日志都不运行")
            if not ok:
                bad.append(i)
    print("# S5 `03 Draft Review` 的执行（脚本生成：`python3 evidence/S5/make_runs.py .local/raw/s5 > evidence/S5/runs.md`）")
    print()
    print("每次执行都是经 n8n 连接器提交表单数据（`execute_workflow`，`executionMode` 是 `manual`，`triggerNodeName` 是 `Review Form`，带 `inputs.formData`）。"
          "序号按时间排；时间是执行开始的 UTC 时间（2026-12-12）。执行记录原文在本机 `.local/raw/s5/`（不进 git）。")
    print()
    print("结束状态：经连接器提交的执行都停在结束页 `Show Result`，状态 `waiting`（简报补充 1）。这些执行没有处理，留在 n8n 里。"
          "\"之前的节点都成功\"一栏查的是 `Show Result` 之前运行过的每个节点的状态都是 `success`。")
    print()
    print("| 序号 | 时间 | 用途 | 提交的字段 | 结束状态 | 停在哪个节点 | 改草稿、写日志的节点运行了吗 | 之前的节点都成功 |")
    print("|---|---|---|---|---|---|---|---|")
    for r in rows:
        print(r)
    print()
    print("## 每次执行走的路径和显示的文字（照抄执行记录里结束页之前那个节点的输出）")
    print()
    for d in details:
        print(d)
    print("结果：验收 V1 到 V8 %s" % ("和简报第 5 节的应有结果全部一致" if not bad else "有不一致：" + ", ".join("#%d" % b for b in bad)))
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
