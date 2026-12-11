#!/usr/bin/env python3
"""Check brief section 0, point 2 (and point 1 for one export): raw workflow snapshots, sanitized, are byte-identical to each other and to the export.

usage: python3 evidence/S4/freeze_compare.py <export.json> <raw snapshot> [<raw snapshot> ...]   (Python 3.9, standard library only)
Each raw snapshot (the connector's get_workflow_details reply, kept under .local/raw/, not in git)
is run through scripts/sanitize_export.py into a temporary folder. Prints, per snapshot, the exit code
of the sanitize script, the sha256 of its output and whether it is byte-identical to the export.
Also prints `active` of the raw snapshot. Exit 0 when every snapshot sanitizes with exit 0 and is
identical to the export, 1 otherwise.
"""
import hashlib
import json
import os
import subprocess
import sys
import tempfile

SANITIZE = os.path.join("scripts", "sanitize_export.py")


def sha(path):
    return hashlib.sha256(open(path, "rb").read()).hexdigest()


def main():
    if len(sys.argv) < 3:
        print(__doc__)
        return 2
    export, snaps = sys.argv[1], sys.argv[2:]
    want = open(export, "rb").read()
    print("export: %s sha256 %s" % (export, sha(export)))
    print("| snapshot | active | sanitize exit | sha256 of sanitized | identical to export |")
    print("|---|---|---|---|---|")
    bad = 0
    with tempfile.TemporaryDirectory() as tmp:
        for i, snap in enumerate(snaps):
            raw = json.load(open(snap, encoding="utf-8"))
            wf = raw.get("workflow", raw)
            out = os.path.join(tmp, "s%d.json" % i)
            r = subprocess.run([sys.executable, SANITIZE, snap, out], stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
            same = r.returncode == 0 and os.path.exists(out) and open(out, "rb").read() == want
            digest = sha(out) if os.path.exists(out) else "-"
            print("| %s | %s | %d | %s | %s |" % (os.path.basename(snap), wf.get("active"), r.returncode, digest,
                                               "yes" if same else "NO"))
            if not same:
                bad += 1
    print("OK" if bad == 0 else "FAILED: %d snapshot(s) differ" % bad)
    return 0 if bad == 0 else 1


if __name__ == "__main__":
    sys.exit(main())
