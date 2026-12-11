#!/usr/bin/env python3
"""Make the three bad samples for scripts/check_judging.py (brief section 6, point 11) from one judging file, in a folder outside the repo.

usage: python3 evidence/S4/judging_bad_samples.py <judging file> <output folder>   (Python 3.9, standard library only)
Each sample is the judging file with exactly one change:
  bad1_quote_not_original.md   in the first item with a quote between « and », the first letter "e" inside the first « » becomes "3"
  bad2_item_missing.md         the row of item E-010.H2 removed
  bad3_result_word.md          the Result of item E-007.H1 written as "ok"
"""
import os
import sys


def main():
    if len(sys.argv) != 3:
        print(__doc__)
        return 1
    src, out = sys.argv[1], sys.argv[2]
    os.makedirs(out, exist_ok=True)
    lines = open(src, encoding="utf-8").read().split("\n")

    bad1 = list(lines)
    i = next(k for k, l in enumerate(bad1) if l.startswith("| E-") and "«" in l)
    a = bad1[i].index("«")
    b = bad1[i].index("»", a)
    seg = bad1[i][a:b]
    if "e" not in seg:
        raise SystemExit("no letter e in the first quote of %s" % bad1[i][:20])
    bad1[i] = bad1[i][:a] + seg.replace("e", "3", 1) + bad1[i][b:]

    bad2 = [l for l in lines if not l.startswith("| E-010.H2 |")]
    if len(bad2) != len(lines) - 1:
        raise SystemExit("E-010.H2 not found exactly once")

    bad3 = list(lines)
    j = next(k for k, l in enumerate(bad3) if l.startswith("| E-007.H1 |"))
    cells = bad3[j].split(" | ")
    if cells[4] not in ("pass", "fail"):
        raise SystemExit("unexpected Result cell in E-007.H1")
    cells[4] = "ok"
    bad3[j] = " | ".join(cells)

    for name, body in (("bad1_quote_not_original.md", bad1), ("bad2_item_missing.md", bad2),
                       ("bad3_result_word.md", bad3)):
        path = os.path.join(out, name)
        open(path, "w", encoding="utf-8").write("\n".join(body))
        print(path)
    return 0


if __name__ == "__main__":
    sys.exit(main())
