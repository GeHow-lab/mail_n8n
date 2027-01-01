#!/usr/bin/env python3
"""Make the test copy of 01 Triage & Draft (evidence/pairing_fix/brief.md section 5.1) and check it.

usage (from the repo root; Python 3.9, standard library):
  python3 evidence/pairing_fix/make_test_copy.py --label before --git-rev 3f8fbcb --out <copy.json> --report <md>
  python3 evidence/pairing_fix/make_test_copy.py --label after --file workflows/01_triage_and_draft.json --out <copy.json> --report <md>

Test copy = the repository file + the only things allowed for the test:
  - on the node `Claude Model`: "credentials": {"anthropicApi": {"name": "Fake Anthropic (pairing test)"}}
    (no id: when the workflow is saved, n8n puts in the id of the one Anthropic credential of the instance, found by
    type and then by name; scripts/check_redlines.py accepts only this form, {"name": ...}; the fake address and the
    fake key are in the credential, not in the node)
  - workflow level: "name" gets a suffix telling the 2 versions apart; "active" stays false.
Nothing else is touched: node parameters, code, connections, positions, Test Settings, pinData, settings.

The check (appended to --report) compares the copy with the source file key by key: it must differ only in the
workflow name and in the credentials key of `Claude Model`. It also prints the sha256 of the source bytes.
Exit 0: the copy differs only in the allowed places; 1 otherwise.
"""
import argparse
import copy as copymod
import hashlib
import json
import os
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
REPO_PATH = "workflows/01_triage_and_draft.json"
CRED = {"anthropicApi": {"name": "Fake Anthropic (pairing test)"}}
SUFFIX = {"before": " [pairing test: before fix, 3f8fbcb]", "after": " [pairing test: after fix]"}


def diff(a, b, path="$"):
    out = []
    if type(a) != type(b):
        return ["%s: type %s -> %s" % (path, type(a).__name__, type(b).__name__)]
    if isinstance(a, dict):
        for k in sorted(set(a) | set(b)):
            if k not in a:
                out.append("%s.%s: added" % (path, k))
            elif k not in b:
                out.append("%s.%s: removed" % (path, k))
            else:
                out += diff(a[k], b[k], "%s.%s" % (path, k))
    elif isinstance(a, list):
        if len(a) != len(b):
            return ["%s: list length %d -> %d" % (path, len(a), len(b))]
        for i, (x, y) in enumerate(zip(a, b)):
            label = x.get("name", i) if isinstance(x, dict) and path == "$.nodes" else i
            out += diff(x, y, "%s[%s]" % (path, label))
    elif a != b:
        out.append("%s: value changed" % path)
    return out


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--label", required=True, choices=["before", "after"])
    g = p.add_mutually_exclusive_group(required=True)
    g.add_argument("--git-rev")
    g.add_argument("--file")
    p.add_argument("--out", required=True)
    p.add_argument("--report", required=True)
    a = p.parse_args()
    if a.git_rev:
        raw = subprocess.run(["git", "show", "%s:%s" % (a.git_rev, REPO_PATH)], cwd=ROOT, capture_output=True,
                             check=True).stdout
        source = "`git show %s:%s`" % (a.git_rev, REPO_PATH)
    else:
        raw = open(os.path.join(ROOT, a.file), "rb").read()
        source = "`%s` (working tree)" % a.file
    src = json.loads(raw.decode("utf-8"))
    cp = copymod.deepcopy(src)
    cp["name"] = src["name"] + SUFFIX[a.label]
    cp["active"] = False
    models = [nd for nd in cp["nodes"] if nd["name"] == "Claude Model"]
    if len(models) != 1 or "credentials" in models[0]:
        sys.exit("expected exactly 1 node Claude Model without credentials in the source")
    models[0]["credentials"] = copymod.deepcopy(CRED)
    with open(os.path.join(ROOT, a.out), "w", encoding="utf-8") as f:
        f.write(json.dumps(cp, indent=2, ensure_ascii=False) + "\n")
    changes = diff(src, cp)
    allowed = {"$.name: value changed", "$.nodes[Claude Model].credentials: added"}
    if src.get("active") is not False:
        allowed.add("$.active: value changed")
    extra = [c for c in changes if c not in allowed]
    lines = ["### Test copy: %s" % a.label, "",
             "- source: %s, %d bytes, sha256 `%s`" % (source, len(raw), hashlib.sha256(raw).hexdigest()),
             "- copy: `%s`, sha256 `%s`" % (a.out, hashlib.sha256(open(os.path.join(ROOT, a.out), "rb").read()).hexdigest()),
             "- differences between source and copy, key by key (%d):" % len(changes)]
    lines += ["  - `%s`" % c for c in changes]
    lines.append("- differences other than the allowed ones (workflow name; credentials of `Claude Model`): %d" % len(extra))
    lines += ["  - `%s`" % c for c in extra]
    text = "\n".join(lines) + "\n\n"
    with open(os.path.join(ROOT, a.report), "a", encoding="utf-8") as f:
        f.write(text)
    print(text)
    return 1 if extra else 0


if __name__ == "__main__":
    sys.exit(main())
