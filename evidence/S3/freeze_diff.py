#!/usr/bin/env python3
"""Compare two workflow JSON files (sanitized or raw) node by node by name; list every differing path."""
import json
import sys


def load(p):
    d = json.load(open(p, encoding="utf-8"))
    return d.get("workflow", d)


def walk(a, b, path, out):
    if type(a) != type(b):
        out.append((path, a, b))
    elif isinstance(a, dict):
        for k in sorted(set(a) | set(b)):
            if k not in a or k not in b:
                out.append((path + "/" + k, a.get(k, "<missing>"), b.get(k, "<missing>")))
            else:
                walk(a[k], b[k], path + "/" + k, out)
    elif isinstance(a, list):
        if len(a) != len(b):
            out.append((path, "len %d" % len(a), "len %d" % len(b)))
        else:
            for i, (x, y) in enumerate(zip(a, b)):
                walk(x, y, "%s/%d" % (path, i), out)
    elif a != b:
        out.append((path, a, b))


a, b = load(sys.argv[1]), load(sys.argv[2])
na, nb = {n["name"]: n for n in a["nodes"]}, {n["name"]: n for n in b["nodes"]}
out = []
for k in sorted(set(a) | set(b)):
    if k == "nodes":
        continue
    if k in a and k in b:
        walk(a[k], b[k], "/" + k, out)
    else:
        out.append(("/" + k, "<present>" if k in a else "<missing>", "<present>" if k in b else "<missing>"))
for name in sorted(set(na) | set(nb)):
    if name not in na or name not in nb:
        out.append(("/nodes/" + name, "present" if name in na else "missing", "present" if name in nb else "missing"))
    else:
        walk(na[name], nb[name], "/nodes/" + name, out)
print("differing paths: %d" % len(out))
for p, x, y in out:
    print("  %s\n    A: %s\n    B: %s" % (p, json.dumps(x)[:80], json.dumps(y)[:80]))
outside = [p for p, _, _ in out if not p.startswith("/nodes/Test Settings/parameters/assignments/assignments/")]
print("paths outside Test Settings parameters:", ", ".join(outside) if outside else "none")
