#!/usr/bin/env python3
"""Compare two sanitized workflow exports and list every difference by path.

usage: python3 evidence/S4/diff_exports.py <before.json> <after.json>
Prints one line per differing leaf (path, and for strings the old and new text).
Standard library only (Python 3.9). Exit 0 always (it only reports).
"""
import json
import sys


def walk(a, b, path, out):
    if type(a) is not type(b):
        out.append((path, a, b))
    elif isinstance(a, dict):
        for k in sorted(set(a) | set(b)):
            walk(a.get(k, "<missing>"), b.get(k, "<missing>"), path + "/" + str(k), out)
    elif isinstance(a, list):
        for i in range(max(len(a), len(b))):
            walk(a[i] if i < len(a) else "<missing>", b[i] if i < len(b) else "<missing>", path + "/" + str(i), out)
    elif a != b:
        out.append((path, a, b))


def main(p1, p2):
    a = json.load(open(p1, encoding="utf-8"))
    b = json.load(open(p2, encoding="utf-8"))
    # nodes are compared by name, not by position in the list
    na = {n["name"]: n for n in a.pop("nodes")}
    nb = {n["name"]: n for n in b.pop("nodes")}
    out = []
    walk(a, b, "", out)
    walk(na, nb, "/nodes", out)
    print("differences: %d" % len(out))
    for path, x, y in out:
        print("- %s" % path)
        print("  before: %s" % json.dumps(x, ensure_ascii=False))
        print("  after:  %s" % json.dumps(y, ensure_ascii=False))


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
