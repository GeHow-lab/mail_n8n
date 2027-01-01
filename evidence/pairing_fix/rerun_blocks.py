#!/usr/bin/env python3
"""Take the sh blocks out of evidence/pairing_fix/RERUN.md, check them with `zsh -n` or run one with `zsh -e`.

usage (from the repo root; Python 3.9, standard library, zsh):
  python3 evidence/pairing_fix/rerun_blocks.py list              number, section and first line of each sh block
  python3 evidence/pairing_fix/rerun_blocks.py check             `zsh -n` on each block as it stands (syntax only)
  python3 evidence/pairing_fix/rerun_blocks.py run N --log FILE  run block N with `zsh -e` from the repo root, in
                                                                 this process's environment; its output (stdout and
                                                                 stderr) goes to the screen and to FILE
The blocks are the fenced blocks that open with a line of exactly "```sh", numbered from 1 in file order. A block
is written unchanged to a temporary file (removed afterwards), which zsh then reads.
Exit: check 0 if every block exits 0; run returns the block's exit code; 2 for wrong arguments.
"""
import os
import re
import subprocess
import sys
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
RERUN = os.path.join(HERE, "RERUN.md")


def blocks():
    out, section, cur = [], "", None
    for line in open(RERUN, encoding="utf-8").read().split("\n"):
        if cur is None:
            if line.startswith("## "):
                section = line[3:]
            elif line == "```sh":
                cur = []
        elif line == "```":
            out.append((section, "\n".join(cur) + "\n"))
            cur = None
        else:
            cur.append(line)
    return out


def with_file(text, fn):
    fd, path = tempfile.mkstemp(prefix="rerun_block_", suffix=".zsh")
    try:
        with os.fdopen(fd, "w", encoding="utf-8") as f:
            f.write(text)
        return fn(path)
    finally:
        os.remove(path)


def main():
    a = sys.argv[1:]
    bs = blocks()
    if a == ["list"]:
        for i, (sec, text) in enumerate(bs, 1):
            print("block %d (section %s): %s" % (i, sec, text.split("\n")[0][:100]))
        return 0
    if a == ["check"]:
        bad = 0
        for i, (sec, text) in enumerate(bs, 1):
            p = with_file(text, lambda path: subprocess.run(["zsh", "-n", path], capture_output=True, text=True))
            bad += p.returncode != 0
            msg = (p.stdout + p.stderr).strip().replace("\n", " / ")
            print("block %d (section %s): zsh -n exit %d%s" % (i, sec, p.returncode, (": " + msg) if msg else ""))
        print("blocks: %d; not 0: %d" % (len(bs), bad))
        return 1 if bad else 0
    if len(a) == 4 and a[0] == "run" and a[2] == "--log" and re.fullmatch(r"\d+", a[1]) and 1 <= int(a[1]) <= len(bs):
        sec, text = bs[int(a[1]) - 1]

        def go(path):
            with open(a[3], "w", encoding="utf-8") as log:
                p = subprocess.Popen(["zsh", "-e", path], cwd=ROOT, stdout=subprocess.PIPE, stderr=subprocess.STDOUT,
                                     text=True)
                for line in p.stdout:
                    sys.stdout.write(line)
                    log.write(line)
                code = p.wait()
                log.write("[block %d (section %s) ended with exit code %d]\n" % (int(a[1]), sec, code))
            return code

        code = with_file(text, go)
        print("[block %s (section %s) ended with exit code %d]" % (a[1], sec, code))
        return code
    print(__doc__)
    return 2


if __name__ == "__main__":
    sys.exit(main())
