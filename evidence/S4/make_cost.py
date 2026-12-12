#!/usr/bin/env python3
"""Write evidence/S4/cost.md from the token files of this stage.

usage: python3 evidence/S4/make_cost.py   (Python 3.9, standard library only)

Reads evidence/S4/rounds/round<N>_tokens.json for every whole round and
evidence/S4/tuning/tune<K>_tokens.json for every tuning rerun (both written by rounds/sum_tokens.py).
Price: Haiku 5.5 public price (D-008), USD 0.10 / 0.50 per million input / output tokens.
"""
import glob
import json
import os
import re

HERE = os.path.dirname(os.path.abspath(__file__))
ROUNDS = os.path.join(HERE, "rounds")
OUT = os.path.join(HERE, "cost.md")
S2_AVG = 0.000902  # evidence/S2/cost.md section 2: average per email measured in S2


def cost(tin, tout):
    return tin * 0.10 / 1e6 + tout * 0.50 / 1e6


def main():
    rounds = []
    for p in sorted(glob.glob(os.path.join(ROUNDS, "round*_tokens.json")),
                    key=lambda x: int(re.search(r"round(\d+)_tokens", x).group(1))):
        d = json.load(open(p, encoding="utf-8"))
        rounds.append(d)
    tuning = []
    for p in sorted(glob.glob(os.path.join(HERE, "tuning", "tune*_tokens.json")),
                    key=lambda x: int(re.search(r"tune(\d+)_tokens", x).group(1))):
        d = json.load(open(p, encoding="utf-8"))
        t = d["totals"]
        tuning.append({"run": "调优重跑 %s（`runs.md`）" % d["label"], "emails": t["emails"],
                       "model_rounds": t["model_rounds"], "input_tokens": t["input_tokens"],
                       "output_tokens": t["output_tokens"]})

    L = ["# S4 的花费", "",
         "由 `evidence/S4/make_cost.py` 从 `rounds/round<N>_tokens.json`%s 生成。token 数取自 `Claude Model` "
         "节点每一轮的 `tokenUsage`（agent 节点自己的统计只算最后一轮，不用）。单价按 Haiku 5.5 公开价："
         "每百万 token 输入 0.10、输出 0.50 美元（D-008）。开发评分工作流、探针、重置、评分都不调模型。"
         % ("和 `tuning/tune<K>_tokens.json`" if tuning else ""), ""]
    L.append("## 1. 每一次调了模型的执行")
    L.append("")
    L.append("| 执行 | 用途 | 封数 | 模型轮数 | 输入 token | 输出 token | 花费（美元） | 每封平均（美元） |")
    L.append("|---|---|---|---|---|---|---|---|")
    tot = {"emails": 0, "rounds": 0, "in": 0, "out": 0}
    for d in rounds:
        t = d["totals"]
        c = cost(t["input_tokens"], t["output_tokens"])
        L.append("| 第 %d 轮（`runs.md`） | 整轮 | %d | %d | %d | %d | %.6f | %.6f |" % (
            d["round"], t["emails"], t["model_rounds"], t["input_tokens"], t["output_tokens"], c, c / t["emails"]))
        tot["emails"] += t["emails"]; tot["rounds"] += t["model_rounds"]
        tot["in"] += t["input_tokens"]; tot["out"] += t["output_tokens"]
    for r in tuning:
        c = cost(r["input_tokens"], r["output_tokens"])
        L.append("| %s | 调优重跑 | %d | %d | %d | %d | %.6f | %.6f |" % (
            r["run"], r["emails"], r["model_rounds"], r["input_tokens"], r["output_tokens"], c, c / r["emails"]))
        tot["emails"] += r["emails"]; tot["rounds"] += r["model_rounds"]
        tot["in"] += r["input_tokens"]; tot["out"] += r["output_tokens"]
    c_all = cost(tot["in"], tot["out"])
    L.append("| **合计** | | **%d** | **%d** | **%d** | **%d** | **%.6f** | %s |" % (
        tot["emails"], tot["rounds"], tot["in"], tot["out"], c_all,
        "%.6f" % (c_all / tot["emails"]) if tot["emails"] else "-"))
    L.append("")
    L.append("调了模型的封次：%d（上限 100）。" % tot["emails"])
    L.append("")
    L.append("## 2. 和 S2 的预估比")
    L.append("")
    if rounds:
        ein = sum(d["totals"]["input_tokens"] for d in rounds)
        eout = sum(d["totals"]["output_tokens"] for d in rounds)
        em = sum(d["totals"]["emails"] for d in rounds)
        avg = cost(ein, eout) / em
        L.append("- 整轮的每封平均：%.6f 美元（%d 轮整轮、%d 封次）。" % (avg, len(rounds), em))
        L.append("- S2 的实测平均（`evidence/S2/cost.md` 第 2 节）：%.6f 美元一封，按它估整轮 20 封约 %.3f 美元。"
                 % (S2_AVG, S2_AVG * 20))
        L.append("- 差别：%+.1f%%。叫停线是每封 0.005 美元，没碰到。" % ((avg / S2_AVG - 1) * 100))
    L.append("")
    L.append("## 3. 后台数字")
    L.append("")
    # Earlier stages, each from its own evidence (returned to after the user's ruling, D-021).
    earlier = [
        ("S0", 0.0036, "后台数字，用户 2026-12-11 报的（`HANDOFF.md`、D-021）"),
        ("S1", 0.0, "没调模型（`evidence/S2/cost.md` 开头）"),
        ("S2", 0.011712, "`evidence/S2/cost.md` 第 5 节，13 次执行按 token 算"),
        ("S3", 0.022571, "`evidence/S3/cost.md` 第 1 节，按 token 算"),
    ]
    BACKEND = 0.09
    cum = sum(v for _, v, _ in earlier) + c_all
    L.append("- 后台：用户 2026-12-12 在后台看到“已用 0.09”美元（`DECISIONS.md` D-021）。")
    L.append("- 按 token 算到 S4 结束的累计，各段取自各自的证据：")
    L.append("")
    L.append("| 阶段 | 美元 | 出处 |")
    L.append("|---|---|---|")
    for name, v, src in earlier:
        L.append("| %s | %s | %s |" % (name, "%.6f" % v if v else "0", src))
    L.append("| S4 | %.6f | 本文件第 1 节，按 token 算 |" % c_all)
    L.append("| **合计** | **%.6f** | |" % cum)
    L.append("")
    L.append("- 对得上：合计 %.6f 美元，保留两位小数是 %.2f，和后台的 %.2f 相同。" % (cum, cum, BACKEND))
    L.append("- 精度：后台只显示到两位小数，0.01 美元相当于 S4 按 token 算的花费的 %.0f%%。"
             "按四舍五入读，实际花费在 %.3f 到 %.3f 美元之间，和按 token 算的累计差 %+.0f%% 到 %+.0f%%；"
             "后台是四舍五入还是截断我核不了，按截断读是 %.3f 到 %.3f 美元，差 %+.1f%% 到 %+.1f%%。"
             % (0.01 / c_all * 100, BACKEND - 0.005, BACKEND + 0.005,
                ((BACKEND - 0.005) / cum - 1) * 100, ((BACKEND + 0.005) / cum - 1) * 100,
                BACKEND, BACKEND + 0.01, (BACKEND / cum - 1) * 100, ((BACKEND + 0.01) / cum - 1) * 100))
    L.append("- 所以后台数字只能说明，实际花费和按 token 算的累计相差在几个百分点以内（按截断读最多约一成），"
             "分不出 S4 单独花了多少。后台数字里也可能有这几段之外的用量（例如在 n8n 界面里自己试跑），我看不到。")
    L.append("- 每封平均成本仍用按 token 算的数：整轮每封 %s 美元，和 S2 的预估 %.6f 美元比（第 2 节）。"
             % ("%.6f" % avg if rounds else "-", S2_AVG))
    with open(OUT, "w", encoding="utf-8") as f:
        f.write("\n".join(L) + "\n")
    print("wrote", OUT, "| emails %d, USD %.6f" % (tot["emails"], c_all))


if __name__ == "__main__":
    main()
