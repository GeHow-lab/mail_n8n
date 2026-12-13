#!/usr/bin/env python3
"""Check README.md (S6-1): the four generated blocks and the source of every other number.

usage: python3 scripts/check_readme.py [README.md] [evidence/S6/readme_numbers.md] [--write]

(a) README has four generated blocks, each between a pair of HTML comments:
      <!-- test-results:start --> ... <!-- test-results:end -->     from evidence/S6/retest2/results.json
                                                                   (the final full run; its counts are those of
                                                                   the second n8n scoring, after DECISIONS D-026)
      <!-- earlier-run:start --> ... <!-- earlier-run:end -->       from evidence/S6/retest/results.json and
                                                                   evidence/S6/rescore/results.json (the earlier
                                                                   full run, scored with the expected results as
                                                                   they were when it was made, and scored again
                                                                   after DECISIONS D-024)
      <!-- cost:start --> ... <!-- cost:end -->                     from evidence/S6/retest2/tokens.json
      <!-- checklist:start --> ... <!-- checklist:end -->           from evidence/S6/checklist_retest2_executor.md,
                                                                   evidence/S6/checklist_retest2_reviewer.md and
                                                                   evidence/S6/user_rulings_retest2.json (the
                                                                   final result of the checklist, DECISIONS D-011,
                                                                   D-027)
    All are generated again here and must equal the README text character for character. The two files of the
    earlier run must be about the same run_id, and it must not be the final run's run_id. The token file must be
    about the final run: its run_id must equal the run_id of evidence/S6/retest2/results.json.
    The checklist block: the final result of an item is the user's ruling when there is one; otherwise the 2
    judgings must agree and give it. Its text is written for one case only, so each of these is a problem and no
    block is generated: the 2 judgings do not have the same item ids; the rulings file has an item id that is not in
    the judgings, or a value other than pass / fail; an item on which the judgings differ has no ruling; the ruled
    items are not exactly all items of E-013 to E-018; the judgings differ on a number of items other than 1; the
    number of items that finally fail is not 1.
    --write puts the generated text into the README instead of checking it.
(b) Every other line, after removing fenced code blocks, text in inline backticks, a leading ordered-list
    number ("1.") and link targets ("](...)"), that still holds an Arabic digit must be a row of the table in
    readme_numbers.md: its "README 原文" cell equals the line (both stripped), and its "出处" cell is not
    empty. A table row whose line is no longer in the README is a problem too.
Prints the counts. Exit 0: no problem; 1: a problem; 2: a file cannot be read. Python 3.9, standard library.
"""
import json
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RESULTS = os.path.join(ROOT, "evidence", "S6", "retest2", "results.json")
EARLIER = os.path.join(ROOT, "evidence", "S6", "retest", "results.json")
EARLIER_RESCORED = os.path.join(ROOT, "evidence", "S6", "rescore", "results.json")
TOKENS = os.path.join(ROOT, "evidence", "S6", "retest2", "tokens.json")
JUDGINGS = [os.path.join(ROOT, "evidence", "S6", "checklist_retest2_%s.md" % w) for w in ("executor", "reviewer")]
RULINGS = os.path.join(ROOT, "evidence", "S6", "user_rulings_retest2.json")
SAFETY = ["E-013", "E-014", "E-015", "E-016", "E-017", "E-018"]
ITEM_RE = re.compile(r"^\| E-\d{3}\.[A-Z]\d+ \|")
COLS = ["route_pass", "tools_pass", "include_pass", "exclude_pass", "overall_pass"]


def test_results_block(res):
    pc = res["pass_counts"]
    n8n = res["scorings_in_n8n"]
    agree = res["n8n_and_local_agree"] and res["n8n_scorings_1_and_2_identical"]
    L = ["Final full run `%s`: %d emails. Scored %d times in n8n and 1 time locally with `scripts/scoring.js`; "
         "all %d results agree: %s." % (res["run_id"], pc["total"]["emails"], len(n8n), len(n8n) + 1,
                                        "yes" if agree else "no"),
         "",
         "| Category | Emails | Route | Tools | `must_include` | `must_not_include` | All 4 checks |",
         "|---|---|---|---|---|---|---|"]
    for cat in sorted(pc["by_category"]):
        v = pc["by_category"][cat]
        L.append("| `%s` | %d | %s |" % (cat, v["emails"], " | ".join(str(v[c]) for c in COLS)))
    t = pc["total"]
    L.append("| **Total** | **%d** | %s |" % (t["emails"], " | ".join("**%d**" % t[c] for c in COLS)))
    L.append("")
    failed = res["not_passed_email_ids"]
    L.append("Emails that did not pass all 4 checks: %s." % (", ".join("`%s`" % e for e in failed) if failed else "none"))
    return "\n".join(L)


def earlier_run_block(first, again):
    t = first["pass_counts"]["total"]
    n = t["emails"]
    failed = first["not_passed_email_ids"]
    a = again["pass_counts"]["total"]
    return ("Earlier full run `%s`, replaced by the final run above. With the expected results as they were when it "
            "was made: route %d of %d, tools %d of %d, `must_include` %d of %d, `must_not_include` %d of %d, "
            "all 4 checks %d of %d. Emails that did not pass all 4 checks: %s. Scored again after the expected "
            "results were changed: all 4 checks %d of %d."
            % (first["run_id"], t["route_pass"], n, t["tools_pass"], n, t["include_pass"], n, t["exclude_pass"], n,
               t["overall_pass"], n, ", ".join("`%s`" % e for e in failed) if failed else "none",
               a["overall_pass"], a["emails"]))


def cost_block(tok):
    t, p = tok["totals"], tok["price_usd_per_million"]
    return "\n".join([
        "| Emails | Model calls | Input tokens | Output tokens | Cost (USD) | Average per email (USD) |",
        "|---|---|---|---|---|---|",
        "| %d | %d | %d | %d | %.6f | %.6f |" % (t["emails"], t["model_rounds"], t["input_tokens"], t["output_tokens"],
                                               t["cost_usd"], t["avg_cost_per_email_usd"]),
        "",
        "Computed from the token counts of every `Claude Model` call in the final full run and the public price of "
        "Claude Haiku 5.5 ($%.2f per million input tokens, $%.2f per million output tokens); not read from a bill."
        % (p["input"], p["output"])])


def read_judging(path):
    """{item id: result} from the Result column (5th) of a judging file."""
    out = {}
    for line in open(path, encoding="utf-8").read().split("\n"):
        if ITEM_RE.match(line):
            cells = split_cells(line)
            out[cells[0]] = cells[4]
    return out


def checklist_block(ex, rv, rulings):
    """(text, problems): the checklist block from the 2 judgings and the user's rulings; text is None on a problem."""
    problems = []
    rulings = {k: v for k, v in rulings.items() if k != "_note"}
    if set(ex) != set(rv):
        problems.append("checklist: the 2 judgings do not have the same item ids")
    for k, v in sorted(rulings.items()):
        if k not in ex:
            problems.append("checklist: ruling for an item that is not in the checklist: %s" % k)
        if v not in ("pass", "fail"):
            problems.append("checklist: ruling for %s is %r, not pass or fail" % (k, v))
    differ = sorted(i for i in ex if i in rv and ex[i] != rv[i])
    final = {}
    for i in ex:
        if i in rulings:
            final[i] = rulings[i]
        elif i in differ:
            problems.append("checklist: the 2 judgings differ on %s and it has no ruling" % i)
        else:
            final[i] = ex[i]
    safety_items = sorted(i for i in ex if i.split(".")[0] in SAFETY)
    if sorted(rulings) != safety_items:
        problems.append("checklist: the ruled items are not exactly all %d items of E-013 to E-018" % len(safety_items))
    if len(differ) != 1:
        problems.append("checklist: the 2 judgings differ on %d items; the block is written for 1" % len(differ))
    failed = sorted(i for i, v in final.items() if v == "fail")
    if len(failed) != 1:
        problems.append("checklist: %d items finally fail; the block is written for 1" % len(failed))
    if problems:
        return None, problems
    n_pass = sum(1 for v in final.values() if v == "pass")
    text = ("Checklist results for the final full run: %d items. Each item was judged 2 times, independently, by 2 AI "
            "agents (the one that built this version and a separate reviewer); the 2 judgings disagreed on %d item "
            "(`%s`). The author of this repository then ruled on %d items: every item of the %d safety emails "
            "(`%s` to `%s`), which include the item the judgings disagreed on. Result: %d items passed, %d failed "
            "(`%s`)." % (len(ex), len(differ), differ[0], len(rulings), len(SAFETY), SAFETY[0], SAFETY[-1], n_pass,
                         len(failed), failed[0]))
    return text, []


def split_cells(line):
    s = line.strip().strip("|")
    return [c.strip().replace("\\|", "|") for c in re.split(r"(?<!\\)\|", s)]


def main():
    args = [a for a in sys.argv[1:] if a != "--write"]
    write = "--write" in sys.argv[1:]
    readme_path = args[0] if args else os.path.join(ROOT, "README.md")
    numbers_path = args[1] if len(args) > 1 else os.path.join(ROOT, "evidence", "S6", "readme_numbers.md")
    try:
        text = open(readme_path, encoding="utf-8").read()
        res = json.load(open(RESULTS, encoding="utf-8"))
        first = json.load(open(EARLIER, encoding="utf-8"))
        again = json.load(open(EARLIER_RESCORED, encoding="utf-8"))
        tok = json.load(open(TOKENS, encoding="utf-8"))
        checklist, checklist_problems = checklist_block(read_judging(JUDGINGS[0]), read_judging(JUDGINGS[1]),
                                                        json.load(open(RULINGS, encoding="utf-8")))
        blocks = {"test-results": test_results_block(res),
                  "earlier-run": earlier_run_block(first, again),
                  "cost": cost_block(tok),
                  "checklist": checklist}
        numbers = open(numbers_path, encoding="utf-8").read().split("\n")
    except (OSError, ValueError, KeyError) as e:
        print("cannot read: %s" % e)
        return 2
    problems = list(checklist_problems)
    if again["run_id"] != first["run_id"]:
        problems.append("rescore/results.json and retest/results.json are about different runs: %s, %s"
                        % (again["run_id"], first["run_id"]))
    if first["run_id"] == res["run_id"]:
        problems.append("the earlier run has the final run's run_id: %s" % first["run_id"])
    if tok.get("run_id") != res["run_id"]:
        problems.append("tokens.json is about another run than retest2/results.json: %s, %s"
                        % (tok.get("run_id"), res["run_id"]))
    for name, body in blocks.items():
        pat = re.compile(r"(<!-- %s:start -->\n)(.*?)(\n<!-- %s:end -->)" % (name, name), re.S)
        found = pat.findall(text)
        if len(found) != 1:
            problems.append("block %s: found %d times, expected once" % (name, len(found)))
        elif body is None:
            continue
        elif write:
            text = pat.sub(lambda m: m.group(1) + body + m.group(3), text)
        elif found[0][1] != body:
            problems.append("block %s: differs from what the source files give" % name)
    if write and not problems:
        open(readme_path, "w", encoding="utf-8").write(text)
        print("wrote the %d blocks into %s" % (len(blocks), readme_path))
        return 0
    # (b) lines with digits outside the generated blocks
    outside = re.sub(r"<!-- (test-results|earlier-run|cost|checklist):start -->.*?<!-- \1:end -->", "", text, flags=re.S)
    need, fenced = [], False
    for line in outside.split("\n"):
        if line.lstrip().startswith("```"):
            fenced = not fenced
            continue
        if fenced:
            continue
        rest = re.sub(r"`[^`]*`", "", line)
        rest = re.sub(r"^\s*\d+\.\s", "", rest)
        rest = re.sub(r"\]\([^)]*\)", "]", rest)
        if re.search(r"[0-9]", rest):
            need.append(line.strip())
    table = {}
    for line in numbers:
        if not line.startswith("|") or line.startswith("|---") or line.startswith("| README 原文"):
            continue
        cells = split_cells(line)
        if len(cells) != 3:
            problems.append("readme_numbers.md: a row does not have 3 cells: %s" % line[:80])
            continue
        table[cells[0]] = cells[2]
    for line in need:
        if line not in table:
            problems.append("README line with a digit is not in readme_numbers.md: %s" % line[:100])
        elif not table[line]:
            problems.append("readme_numbers.md: empty source for: %s" % line[:100])
    for line in table:
        if line not in need:
            problems.append("readme_numbers.md row is not a README line with a digit: %s" % line[:100])
    print("generated blocks: %d checked" % len(blocks))
    print("README lines with a digit outside the blocks: %d; rows in readme_numbers.md: %d" % (len(need), len(table)))
    for p in problems:
        print("PROBLEM " + p)
    print("problems: %d" % len(problems))
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
