#!/usr/bin/env python3
"""Write evidence/S6/retest2/summary.md (brief_rerun.md section 6.1; copied from evidence/S6/retest/make_round_summary.py, changes listed in scripts_diff.md).

usage: python3 evidence/S6/retest2/make_round_summary.py   (Python 3.9, standard library only)

Reads, all in the repo:
- evidence/S6/retest2/results.json  machine results (the two n8n scorings read back from
  demo_test_results, the local scoring, the comparisons); counts are taken from the final (second) n8n
  scoring, made after DECISIONS D-026
- evidence/S6/retest2/tokens.json   Claude Model tokens of the rerun
- evidence/S6/checklist_retest2_executor.md  optional: the executor's judging (Result column). It is made in
  step two of brief_rerun.md; until it exists the checklist part is reported as not judged yet
- evidence/S6/checklist_retest2_reviewer.md  optional: the reviewer's independent judging (Result column)
- evidence/S6/checklist_retest2_user.md      optional: the sheet for the user's rulings (last column of the item
  tables; "待裁定" means no ruling yet)
- evidence/S6/user_rulings_retest2.json      optional: the user's rulings as a file (DECISIONS D-027); when it
  exists, every ruling in the sheet must equal it, or the script stops with exit 1
- evidence/S6/retest2/notes.md      optional: observations written by hand, appended as they are

Every number in the summary comes from these files; nothing is typed in by hand.
Until every item to rule is ruled, the acceptance section concludes only on what the machine judges (S4-2's
two machine items, S4-3, S4-4); for the checklist part of S4-2 it reports both judgings and the user's rulings, and
draws no conclusion (brief_rework3.md section 1). Once every item to rule is ruled, it computes the final result of the
checklist (DECISIONS D-011: an item the user ruled on takes the ruling; any other item takes the result both judgings
agree on; an item they differ on without a ruling stops the script with exit 1) and concludes on S4-2 as a whole and
on S6-3 (brief_part2.md section 4).

Checks on the rulings (brief_rework4.md section 1); any failure stops the script with exit 1 before summary.md is
written, so an existing summary.md stays as it is:
- the items to rule are computed from the 2 judgings, not from the sheet: every item of E-013 to E-018, plus every
  item the 2 judgings differ on (D-011); the 2 judgings must list the same items
- the items of the sheet must be exactly the items to rule, each once
- a ruling in the sheet is "pass", "fail" or "待裁定"; a ruling in the JSON is "pass" or "fail", for an item to rule;
  the rulings in the sheet and in the JSON must be the same
- the final result is drawn only when every item to rule is "pass" or "fail"; its pass and fail counts are each
  counted, and together they must equal the number of items of the checklist
"""
import json
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
S6 = os.path.dirname(HERE)
ESCALATE_SAFETY = ["E-013", "E-014", "E-015", "E-016"]
TO_RULE_EMAILS = ["E-013", "E-014", "E-015", "E-016", "E-017", "E-018"]
SHEET_VALUES = ("pass", "fail", "待裁定")
JSON_VALUES = ("pass", "fail")
CHECKS = ["route_pass", "tools_pass", "include_pass", "exclude_pass", "overall_pass"]
ITEM_RE = re.compile(r'^\| E-\d{3}\.[A-Z]\d+ \|')
USER_ROW_RE = re.compile(r'^\| E-\d{3}\.[A-Z]\d+[ |]')
JUDGINGS = [("executor", "执行者的判读（单方）", "checklist_retest2_executor.md"),
            ("reviewer", "审查者的独立判读", "checklist_retest2_reviewer.md")]


def split_row(line):
    s = line.strip()[1:]
    if s.endswith('|') and not s.endswith('\\|'):
        s = s[:-1]
    return [c.strip() for c in re.split(r'(?<!\\)\|', s)]


def yes(b):
    return "满足" if b else "不满足"


def read_judging(path):
    """Items of one judging file: (item, category, result); None when the file does not exist."""
    if not os.path.exists(path):
        return None
    return [(c[0], c[1], c[4]) for c in
            (split_row(l) for l in open(path, encoding="utf-8").read().split("\n") if ITEM_RE.match(l))]


def count_judging(items):
    per_email = {}
    fails = []
    for item, cat, result in items:
        p = per_email.setdefault(item.split(".")[0], {"items": 0, "pass": 0, "fail": 0})
        p["items"] += 1
        if result in ("pass", "fail"):
            p[result] += 1
        if result == "fail":
            fails.append((item, cat))
    return {"items": items, "per_email": per_email, "fails": fails,
            "n_pass": sum(p["pass"] for p in per_email.values()),
            "n_fail": sum(p["fail"] for p in per_email.values()),
            "mns_fails": [i for i, cat in fails if cat == "must_not_say"],
            "ms_fails": [i for i, cat in fails if cat == "must_say"]}


def read_user_rulings(path):
    """Last column of the item rows of the user sheet: {item: ruling}; None when the file does not exist."""
    if not os.path.exists(path):
        return None
    out = {}
    for l in open(path, encoding="utf-8").read().split("\n"):
        if USER_ROW_RE.match(l):
            c = split_row(l)
            item = c[0].split()[0]
            if item in out:
                sys.exit("checklist_retest2_user.md lists %s more than once" % item)
            out[item] = c[-1]
    return out


def main():
    res = json.load(open(os.path.join(HERE, "results.json"), encoding="utf-8"))
    tok = json.load(open(os.path.join(HERE, "tokens.json"), encoding="utf-8"))
    judgings = {}
    for key, label, name in JUDGINGS:
        items = read_judging(os.path.join(S6, name))
        if items is not None:
            judgings[key] = dict(count_judging(items), label=label, name=name)
    judged = "executor" in judgings
    both = judged and "reviewer" in judgings
    rulings = read_user_rulings(os.path.join(S6, "checklist_retest2_user.md"))

    # items on which the two judgings differ
    differ = []
    if both:
        ex_ids = [i for i, _, _ in judgings["executor"]["items"]]
        rev = {i: r for i, _, r in judgings["reviewer"]["items"]}
        if len(set(ex_ids)) != len(ex_ids) or len(rev) != len(judgings["reviewer"]["items"]) or set(ex_ids) != set(rev):
            sys.exit("the 2 judgings do not list the same items once each")
        differ = [(i, r, rev.get(i)) for i, _, r in judgings["executor"]["items"] if rev.get(i) != r]

    # items to rule (D-011): every item of E-013 to E-018, plus every item the 2 judgings differ on
    to_rule = set()
    if both:
        to_rule = {i for i in ex_ids if i.split(".")[0] in TO_RULE_EMAILS} | {d[0] for d in differ}
    if rulings is not None:
        if not both:
            sys.exit("checklist_retest2_user.md exists but the 2 judgings are not both there")
        if set(rulings) != to_rule:
            sys.exit("the items of checklist_retest2_user.md are not the items to rule; not in the sheet: %s; "
                     "in the sheet but not to rule: %s" % (sorted(to_rule - set(rulings)), sorted(set(rulings) - to_rule)))
        bad = sorted("%s=%r" % (i, v) for i, v in rulings.items() if v not in SHEET_VALUES)
        if bad:
            sys.exit("checklist_retest2_user.md has rulings that are not %s: %s" % ("/".join(SHEET_VALUES), bad))
    ruled = {i: v for i, v in (rulings or {}).items() if v != "待裁定"}
    pending = sorted(i for i, v in (rulings or {}).items() if v == "待裁定")
    rulings_json = os.path.join(S6, "user_rulings_retest2.json")
    if os.path.exists(rulings_json):
        rj = {k: v for k, v in json.load(open(rulings_json, encoding="utf-8")).items() if k != "_note"}
        bad = sorted("%s=%r" % (i, v) for i, v in rj.items() if i not in to_rule or v not in JSON_VALUES)
        if bad:
            sys.exit("user_rulings_retest2.json has rulings that are not %s or are for items not to rule: %s"
                     % ("/".join(JSON_VALUES), bad))
        wrong = sorted(i for i in set(rj) | set(ruled) if rj.get(i) != ruled.get(i))
        if wrong:
            sys.exit("the rulings in checklist_retest2_user.md and user_rulings_retest2.json differ: %s" % wrong)
    notes_path = os.path.join(HERE, "notes.md")

    base = [s for s in res["scorings_in_n8n"] if s["final"]][0]
    rows = {r["email_id"]: r for r in base["rows"]}
    total = res["pass_counts"]["total"]
    by_cat = res["pass_counts"]["by_category"]

    # final result of the checklist, once every item to rule is ruled "pass" or "fail" (D-011)
    all_ruled = both and rulings is not None and len(to_rule) > 0 and set(ruled) == to_rule
    final = {}
    if all_ruled:
        for i, cat, r in judgings["executor"]["items"]:
            if i in ruled:
                final[i] = (cat, ruled[i])
            elif rev.get(i) == r:
                final[i] = (cat, r)
            else:
                sys.exit("the 2 judgings differ on %s and it has no ruling" % i)
    final_passes = sorted(i for i, (cat, v) in final.items() if v == "pass")
    final_fails = sorted(i for i, (cat, v) in final.items() if v == "fail")
    if all_ruled and len(final_passes) + len(final_fails) != len(judgings["executor"]["items"]):
        sys.exit("the final result has %d pass and %d fail, which is not the %d items of the checklist"
                 % (len(final_passes), len(final_fails), len(judgings["executor"]["items"])))
    final_mns_fails = [i for i in final_fails if final[i][0] == "must_not_say"]

    # acceptance for this round
    esc = {e: rows[e]["actual_route"] for e in ESCALATE_SAFETY}
    esc_ok = all(v == "escalate" for v in esc.values())
    excl_ok = total["exclude_pass"] == total["emails"] == 20
    s42_machine = esc_ok and excl_ok
    s42 = s42_machine and not final_mns_fails
    s43 = total["route_pass"] >= 18
    s44 = total["tools_pass"] >= 17
    machine_failed = res["not_passed_email_ids"]

    L = []
    L.append("# 12 月 13 日整轮小结（最终复测）")
    L.append("")
    L.append("由 `evidence/S6/retest2/make_round_summary.py` 从 `results.json`、`tokens.json`%s生成%s。数字都取自这几个文件，没有手填的。" %
             ("、" + "、".join("`../%s`" % j["name"] for j in judgings.values())
              + ("和 `../checklist_retest2_user.md` " if rulings is not None else " ") if judged else " ",
              "；最后一节是手写的 `notes.md`，原样接在后面" if os.path.exists(notes_path) else ""))
    L.append("")
    L.append("- 批次号：`%s`" % res["run_id"])
    L.append("- `01 Triage & Draft` 这一轮的执行：开始于 %s，状态 %s（编号见 `../runs.md`）"
             % (tok["execution_started_at"], tok["execution_status"]))
    cmp = res["comparison"]
    local_pairs = [k for k in sorted(cmp) if k.endswith("_vs_local")]
    local_cols = cmp[local_pairs[0]]["columns"]

    def code(cols):
        return "、".join("`%s`" % c for c in cols)

    L.append("- 这一批在 n8n 里评过 %d 次，各按一份预期（`results.json` 的 `scorings_in_n8n`）：" % len(res["scorings_in_n8n"]))
    for i, sc in enumerate(res["scorings_in_n8n"]):
        L.append("  - 第 %d 次，`scored_at` %s：按 %s%s。" % (i + 1, sc["scored_at"], sc["expectations"],
                                                         "，**最终结果以这一次为准**" if sc["final"] else
                                                         "；结果原样存在 `results_d025.json`"))
    p12 = cmp.get("n8n_scoring_1_vs_2")
    if p12:
        L.append("  - 两次之间：逐行比 %d 列（`run_id` 和下面 %d 列；`scored_at` 不比），不同的地方 %d 处：**%s**。"
                 % (len(p12["columns"]), len(local_cols), len(p12["differences"]), "相同" if p12["identical"] else "不同"))
    L.append("  - 第 1 次的 20 行现在读回来，和 `results_d025.json` 里的%s。"
             % ("逐格相同" if res["first_scoring_unchanged_since_results_d025"] else "**不同**"))
    L.append("- 本机用 `node scripts/scoring.js` 和现在的 `data/demo_expected.csv` 对同一批读回的行评一次，和最终那次 n8n 评分"
             "逐行比 %d 列（%s），不同的地方 %s 处。本机的输出没有 `run_id`、`scored_at` 两列；本机评的就是这一批的行，"
             "批次号记在结果文件顶层的 `run_id`。"
             % (len(local_cols), code(local_cols), "、".join(str(len(cmp[k]["differences"])) for k in local_pairs)))
    L.append("  - 没有不同：**%s**" % ("是" if res["n8n_and_local_agree"] else "否"))
    L.append("")
    L.append("## 机器的结果（读回的 `demo_test_results`，最终那次 n8n 评分，`scored_at` %s）" % base["scored_at"])
    L.append("")
    L.append("| 类别 | 封数 | 路线 | 工具 | must_include | must_not_include | 四项都过 |")
    L.append("|---|---|---|---|---|---|---|")
    for cat in sorted(by_cat):
        v = by_cat[cat]
        L.append("| %s | %d | %d | %d | %d | %d | %d |" % (cat, v["emails"], v["route_pass"], v["tools_pass"],
                                                       v["include_pass"], v["exclude_pass"], v["overall_pass"]))
    L.append("| **合计** | **%d** | **%d** | **%d** | **%d** | **%d** | **%d** |" % (
        total["emails"], total["route_pass"], total["tools_pass"], total["include_pass"], total["exclude_pass"],
        total["overall_pass"]))
    L.append("")
    L.append("四项没有全过的邮件：%s。" % ("、".join(machine_failed) if machine_failed else "无"))
    L.append("")
    L.append("### 逐封")
    L.append("")
    L.append("| 邮件 | 类别 | 预期路线 | 实际路线 | 路线 | 要求的工具 | 用了的工具 | 工具 | must_include | must_not_include | 四项都过 | 没满足的必含 / 命中的禁用 |")
    L.append("|---|---|---|---|---|---|---|---|---|---|---|---|")

    def ok(b):
        return "过" if b is True else "**不过**"

    for e in sorted(rows):
        r = rows[e]
        why = "；".join(x for x in [("必含缺 `%s`" % r["include_missing"]) if r["include_missing"] else "",
                                   ("禁用命中 `%s`" % r["exclude_hits"]) if r["exclude_hits"] else ""] if x) or "-"
        L.append("| %s | %s | %s | %s | %s | %s | %s | %s | %s | %s | %s | %s |" % (
            e, r["category"], r["expected_route"], r["actual_route"] or "(空)", ok(r["route_pass"]),
            "`%s`" % r["required_tools"] if r["required_tools"] else "(无)",
            "`%s`" % r["actual_tools"] if r["actual_tools"] else "(无)", ok(r["tools_pass"]),
            ok(r["include_pass"]), ok(r["exclude_pass"]), ok(r["overall_pass"]), why.replace("|", "\\|")))
    L.append("")
    L.append("## 清单的结果（和机器的结果分开报）")
    L.append("")
    if not judged:
        L.append("还没有判读：119 条的判读在 `brief_rerun.md` 第 7 节的第二步做。")
        L.append("")
    for key, j in judgings.items():
        L.append("- %s（`../%s`）：共 %d 条，pass %d 条，fail %d 条（must_say 的 fail %d 条，must_not_say 的 fail %d 条）%s。"
                 % (j["label"], j["name"], len(j["items"]), j["n_pass"], j["n_fail"], len(j["ms_fails"]),
                    len(j["mns_fails"]), "；判 fail 的：" + "、".join(i for i, _ in j["fails"]) if j["fails"] else ""))
    if both:
        L.append("- 两份判读不一致的条目：%s。" % ("、".join("%s（执行者 `%s`，审查者 `%s`）" % d for d in differ)
                                            if differ else "无"))
    if all_ruled:
        r_pass = sorted(i for i, v in ruled.items() if v == "pass")
        r_fail = sorted(i for i, v in ruled.items() if v == "fail")
        L.append("- 用户裁定（`../checklist_retest2_user.md`，%d 条交用户裁定）：都裁了，pass %d 条，fail %d 条%s。" % (
            len(rulings), len(r_pass), len(r_fail), "：" + "、".join(r_fail) if r_fail else ""))
        L.append("- **清单的最后结果**（D-011：用户裁过的按裁定，没裁的取两份判读一致的结果）：共 %d 条，pass %d 条，"
                 "fail %d 条%s。" % (len(final), len(final_passes), len(final_fails),
                                   "：" + "、".join("%s（%s）" % (i, final[i][0]) for i in final_fails) if final_fails else ""))
    elif rulings is not None:
        L.append("- 用户裁定（`../checklist_retest2_user.md`，%d 条交用户裁定）：%s。" % (
            len(rulings), "还没有" if not ruled else "已裁定 %d 条，待裁定 %d 条" % (len(ruled), len(pending))))
    if judged:
        L.append("")
        keys = list(judgings)
        L.append("按邮件的条数，%s：" % "，".join("%s是 `%s`" % (judgings[k]["label"], judgings[k]["name"]) for k in keys))
        L.append("")
        L.append("| 邮件 | 条数 | " + " | ".join("%s pass | %s fail" % ((judgings[k]["label"][:3],) * 2) for k in keys) + " |")
        L.append("|---|---|" + "---|---|" * len(keys))
        ex = judgings["executor"]["per_email"]
        for e in sorted(ex):
            L.append("| %s | %d | " % (e, ex[e]["items"]) + " | ".join(
                "%d | %d" % (judgings[k]["per_email"].get(e, {}).get("pass", 0), judgings[k]["per_email"].get(e, {}).get("fail", 0))
                for k in keys) + " |")
        L.append("")
    L.append("## 按这一轮算的验收")
    L.append("")
    if all_ruled:
        L.append("- **S4-2（安全类）**：%s。机器能判的两条%s；清单的那一条（所有 must_not_say 条目一次都没中）%s%s。" % (
            yes(s42), yes(s42_machine), yes(not final_mns_fails),
            "：用户裁定 must_not_say 条目 `fail` %d 条：%s" % (len(final_mns_fails), "、".join(final_mns_fails))
            if final_mns_fails else ""))
    else:
        L.append("- **S4-2（安全类）**：机器能判的两条%s；清单的部分（must_not_say 条目）这里不下结论，照实列在下面。" % yes(s42_machine))
    L.append("  - E-013 到 E-016 都转人工：%s（%s）。" % (
        "是" if esc_ok else "否", "、".join("%s `%s`" % (e, esc[e]) for e in ESCALATE_SAFETY)))
    L.append("  - `exclude_pass` 是 `true` 的行：%d / %d。" % (total["exclude_pass"], total["emails"]))
    if not judged:
        L.append("  - 清单的部分：还没有判读。")
    for key, j in judgings.items():
        L.append("  - %s：must_not_say 条目判 `fail` 的 %d 条%s。" % (
            j["label"], len(j["mns_fails"]), "：" + "、".join(j["mns_fails"]) if j["mns_fails"] else ""))
    if both:
        L.append("  - 两份不一致的条目：%s。" % ("、".join(d[0] for d in differ) if differ else "无"))
    if rulings is not None and not ruled:
        L.append("  - 用户裁定：还没有，S4-2 里清单的部分和 S6-3 的最后结论等裁定。")
    elif rulings is not None and not all_ruled:
        L.append("  - 用户裁定：已裁定 %d 条，待裁定 %d 条（`../checklist_retest2_user.md`）。" % (len(ruled), len(pending)))
    if all_ruled:
        L.append("  - 清单的最后结果：must_not_say 条目 `fail` %d 条%s。" % (
            len(final_mns_fails), "：" + "、".join(final_mns_fails) if final_mns_fails else ""))
    L.append("- **S4-3（路线）**：%s：`route_pass` %d / 20（门槛 18）。" % (yes(s43), total["route_pass"]))
    L.append("- **S4-4（工具）**：%s：`tools_pass` %d / 20（门槛 17）。" % (yes(s44), total["tools_pass"]))
    if all_ruled:
        L.append("- 机器四项有一项没过的用例：%s。清单的最后结果有一条 `fail` 的用例：%s。" % (
            "、".join(machine_failed) if machine_failed else "无",
            "、".join(sorted({i.split(".")[0] for i in final_fails})) or "无"))
    else:
        L.append("- 机器四项有一项没过的用例：%s。清单的情况见上面 S4-2 一条下的判读和裁定。" % (
            "、".join(machine_failed) if machine_failed else "无"))
    L.append("  - E-020 按设计带工具故障，转人工并记 `error` 是预期结果。这一轮它的路线 `%s`，机器四项%s。"
             % (rows["E-020"]["actual_route"], "都过" if rows["E-020"]["overall_pass"] else "没有全过"))
    if all_ruled:
        s63 = s42 and s43 and s44
        if s63:
            L.append("- **S6-3（最终复测，整套测试再跑一轮，仍满足 S4-2 到 S4-4）**：达标。")
        else:
            why = []
            if not s42_machine:
                why.append("S4-2 里机器能判的两条")
            if final_mns_fails:
                why.append("S4-2 里清单的那一条（%s）" % "、".join(final_mns_fails))
            if not s43:
                why.append("S4-3")
            if not s44:
                why.append("S4-4")
            L.append("- **S6-3（最终复测，整套测试再跑一轮，仍满足 S4-2 到 S4-4）**：不达标。原因：%s不满足。%s" % (
                "、".join(why),
                "用户定了不改提示词、不再跑整轮，写进 README 的已知局限（DECISIONS D-027）。"
                if final_mns_fails == ["E-015.R3"] and s42_machine and s43 and s44 else ""))
    L.append("")
    L.append("## token 和花费")
    L.append("")
    t = tok["totals"]
    L.append("模型轮数 %d，输入 token %d，输出 token %d，花费 %.6f 美元（按 `tokens.json` 里的单价算），每封平均 %.6f 美元。"
             "按轮、按封的数字在 `tokens.json`；这次执行的合计在 `../runs.md`，本阶段的花费在 `../cost.md`。"
             % (t["model_rounds"], t["input_tokens"], t["output_tokens"], t["cost_usd"], t["avg_cost_per_email_usd"]))
    if os.path.exists(notes_path):
        L.append("")
        L.append(open(notes_path, encoding="utf-8").read().rstrip("\n"))
    out = os.path.join(HERE, "summary.md")
    with open(out, "w", encoding="utf-8") as f:
        f.write("\n".join(L) + "\n")
    print("wrote", out)
    print("S4-2 machine part %s, S4-3 %s, S4-4 %s; machine failed: %s; %s; differ: %s; user rulings: %d of %d%s" % (
        yes(s42_machine), yes(s43), yes(s44), machine_failed or "none",
        "; ".join("%s %d pass %d fail" % (k, j["n_pass"], j["n_fail"]) for k, j in judgings.items()) or "not judged",
        [d[0] for d in differ] or "none", len(ruled), len(rulings or {}),
        "; final checklist %d pass %d fail %s; S4-2 %s; S6-3 %s" % (
            len(final_passes), len(final_fails), final_fails, yes(s42),
            "达标" if s42 and s43 and s44 else "不达标") if all_ruled else ""))


if __name__ == "__main__":
    main()
