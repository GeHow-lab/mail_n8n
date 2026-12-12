#!/usr/bin/env python3
"""Check README.md (S6-1): the two generated blocks and the source of every other number.

usage: python3 scripts/check_readme.py [README.md] [evidence/S6/readme_numbers.md] [--write]

(a) README has three generated blocks, each between a pair of HTML comments:
      <!-- test-results:start --> ... <!-- test-results:end -->     from evidence/S6/rescore/results.json
                                                                   (the final run scored again with the expected
                                                                   results as changed by DECISIONS D-024)
      <!-- first-scoring:start --> ... <!-- first-scoring:end -->   from evidence/S6/retest/results.json
                                                                   (the first scoring of the same run, with the
                                                                   expected results before the change)
      <!-- cost:start --> ... <!-- cost:end -->                     from evidence/S6/retest/tokens.json
    All are generated again here and must equal the README text character for character. The two results files
    must be about the same run_id.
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
RESULTS = os.path.join(ROOT, "evidence", "S6", "rescore", "results.json")
FIRST = os.path.join(ROOT, "evidence", "S6", "retest", "results.json")
TOKENS = os.path.join(ROOT, "evidence", "S6", "retest", "tokens.json")
COLS = ["route_pass", "tools_pass", "include_pass", "exclude_pass", "overall_pass"]


def test_results_block(res):
    pc = res["pass_counts"]
    n8n = res["scorings_in_n8n"]
    L = ["Final full run `%s`: %d emails, scored again with the expected results as changed after the run "
         "(see below). Scored %d times in n8n and 1 time locally with `scripts/scoring.js`; "
         "all 3 results agree: %s." % (res["run_id"], pc["total"]["emails"], len(n8n),
                                       "yes" if res["all_three_agree"] else "no"),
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


def first_scoring_block(first):
    t = first["pass_counts"]["total"]
    n = t["emails"]
    failed = first["not_passed_email_ids"]
    return ("First scoring of the same run, with the expected results as they were before the change: route %d of %d, "
            "tools %d of %d, `must_include` %d of %d, `must_not_include` %d of %d, all 4 checks %d of %d. "
            "Emails that did not pass all 4 checks: %s. It was also scored %d times in n8n and 1 time locally; "
            "all 3 results agree: %s."
            % (t["route_pass"], n, t["tools_pass"], n, t["include_pass"], n, t["exclude_pass"], n,
               t["overall_pass"], n, ", ".join("`%s`" % e for e in failed) if failed else "none",
               len(first["scorings_in_n8n"]), "yes" if first["all_three_agree"] else "no"))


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
        first = json.load(open(FIRST, encoding="utf-8"))
        blocks = {"test-results": test_results_block(res),
                  "first-scoring": first_scoring_block(first),
                  "cost": cost_block(json.load(open(TOKENS, encoding="utf-8")))}
        numbers = open(numbers_path, encoding="utf-8").read().split("\n")
    except (OSError, ValueError, KeyError) as e:
        print("cannot read: %s" % e)
        return 2
    problems = []
    if res["run_id"] != first["run_id"]:
        problems.append("rescore/results.json and retest/results.json are about different runs: %s, %s"
                        % (res["run_id"], first["run_id"]))
    for name, body in blocks.items():
        pat = re.compile(r"(<!-- %s:start -->\n)(.*?)(\n<!-- %s:end -->)" % (name, name), re.S)
        found = pat.findall(text)
        if len(found) != 1:
            problems.append("block %s: found %d times, expected once" % (name, len(found)))
        elif write:
            text = pat.sub(lambda m: m.group(1) + body + m.group(3), text)
        elif found[0][1] != body:
            problems.append("block %s: differs from what results.json / tokens.json give" % name)
    if write and not problems:
        open(readme_path, "w", encoding="utf-8").write(text)
        print("wrote the %d blocks into %s" % (len(blocks), readme_path))
        return 0
    # (b) lines with digits outside the generated blocks
    outside = re.sub(r"<!-- (test-results|first-scoring|cost):start -->.*?<!-- \1:end -->", "", text, flags=re.S)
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
