#!/usr/bin/env python3
"""Stand-in test of the wait at the end of block 2 of evidence/pairing_fix/RERUN.md (brief_rework2.md section 4).

usage (from the repo root; Python 3.9, standard library, zsh, git):
  python3 evidence/pairing_fix/test_rerun_wait.py

No container is started and no request is sent. Block 2 is taken with `blocks()` from rerun_blocks.py, as it is in
RERUN.md now, and run with `zsh -e` after three shell functions that stand in for `docker`, `curl` and `sleep`:
  docker  handles `volume create`, `run` and `logs`; any other call prints an error and returns 97
  curl    answers /healthz as the case says (0, or 22 as `curl -f` does on an HTTP error); prints nothing
  sleep   returns at once
Each stand-in writes one line per call to a call log. A settings file with fake N8N_PORT and N8N_URL, in a temporary
folder (removed afterwards), is PF_SETTINGS. In front of PATH there is a folder with `docker`, `curl` and `sleep`
programs that only note that they were reached and exit 97, so a call that passed the stand-ins would show.

Cases (start log / healthz):
  1 version line and "Editor is now accessible" from the first read / always fails
  2 version line, never "Editor is now accessible" / always answers
  3 version line; "Editor is now accessible" from the 5th read of the log on / always answers
  4 "Editor is now accessible", no version line / always answers
The same 4 cases run on block 2 of `git show 2ffdebc:evidence/pairing_fix/RERUN.md` (taken the same way), as a
control: on that version cases 1 and 2 end with exit code 0.

Writes evidence/pairing_fix/results/rerun_wait_test.txt (no times, no temporary paths).
Exit: 0 if every case of both groups gives the expected result and the stand-ins were called as expected; 1 if not.
"""
import os
import shutil
import subprocess
import sys
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, HERE)
import rerun_blocks  # noqa: E402

OUT = os.path.join(HERE, "results", "rerun_wait_test.txt")
OLD_REV = "2ffdebc"
SECTION = "2. Start a temporary n8n"
MESSAGE = "did not become ready"
VERSION = "Version: 3.6.5"

STANDINS = r'''
docker() {
  print -r -- "docker $*" >> "$STUB_DIR/calls"
  case "$1" in
    volume)
      if [[ $2 == create ]]; then print -r -- "${@[-1]}"; return 0; fi
      ;;
    run)
      print -r -- "stand-in-container"; return 0
      ;;
    logs)
      local n
      n=$(grep -c '^docker logs' "$STUB_DIR/calls")
      case "$STUB_CASE" in
        1) print -r -- "Version: 3.6.5"; print -r -- "Editor is now accessible via:" ;;
        2) print -r -- "Version: 3.6.5" ;;
        3) print -r -- "Version: 3.6.5"; if (( n >= 5 )); then print -r -- "Editor is now accessible via:"; fi ;;
        4) print -r -- "Editor is now accessible via:" ;;
      esac
      return 0
      ;;
  esac
  print -r -u2 -- "stand-in docker: not handled: $*"
  return 97
}
curl() {
  print -r -- "curl $*" >> "$STUB_DIR/calls"
  if [[ $STUB_CASE == 1 ]]; then return 22; fi
  return 0
}
sleep() {
  print -r -- "sleep $*" >> "$STUB_DIR/calls"
  return 0
}
'''

GUARD = '#!/bin/sh\necho "REAL $(basename "$0") REACHED $*" >> "$STUB_DIR/calls"\nexit 97\n'

SETTINGS = 'N8N_PORT=stand-in-port\nN8N_URL="http://stand-in.invalid"\n'

# case: (exit code, message on stderr, version line on stdout)
EXPECTED = {
    "new": {1: (1, True, False), 2: (1, True, False), 3: (0, False, True), 4: (1, False, False)},
    "old": {1: (0, False, True), 2: (0, False, True), 3: (0, False, True), 4: (1, False, False)},
}


def block2(rerun_path):
    saved = rerun_blocks.RERUN
    try:
        rerun_blocks.RERUN = rerun_path
        bs = rerun_blocks.blocks()
    finally:
        rerun_blocks.RERUN = saved
    sec, text = bs[1]
    if sec != SECTION:
        raise SystemExit("block 2 of %s is in section %r, not %r" % (os.path.basename(rerun_path), sec, SECTION))
    return text


def run_case(tmp, text, case):
    stub = tempfile.mkdtemp(prefix="case_", dir=tmp)
    guard_bin = os.path.join(stub, "bin")
    os.mkdir(guard_bin)
    for name in ("docker", "curl", "sleep"):
        p = os.path.join(guard_bin, name)
        with open(p, "w", encoding="utf-8") as f:
            f.write(GUARD)
        os.chmod(p, 0o755)
    settings = os.path.join(stub, "settings.env")
    with open(settings, "w", encoding="utf-8") as f:
        f.write(SETTINGS)
    open(os.path.join(stub, "calls"), "w").close()
    script = os.path.join(stub, "block2.zsh")
    with open(script, "w", encoding="utf-8") as f:
        f.write(STANDINS + "\n" + text)
    env = dict(os.environ)
    env.update({"STUB_DIR": stub, "STUB_CASE": str(case), "PF_SETTINGS": settings,
                "PATH": guard_bin + os.pathsep + env.get("PATH", "")})
    p = subprocess.run(["zsh", "-e", script], cwd=stub, env=env, capture_output=True, text=True, timeout=120)
    calls = open(os.path.join(stub, "calls"), encoding="utf-8").read().splitlines()
    count = {
        "docker volume create": sum(c.startswith("docker volume create ") for c in calls),
        "docker run": sum(c.startswith("docker run ") for c in calls),
        "docker logs": sum(c.startswith("docker logs ") for c in calls),
        "curl": sum(c.startswith("curl ") for c in calls),
        "sleep": sum(c.startswith("sleep ") for c in calls),
        "real": sum(c.startswith("REAL ") for c in calls),
    }
    return p.returncode, MESSAGE in p.stderr, VERSION in p.stdout, count


def yn(b):
    return "yes" if b else "no"


def main():
    tmp = tempfile.mkdtemp(prefix="rerun_wait_test_")
    try:
        old_path = os.path.join(tmp, "RERUN_%s.md" % OLD_REV)
        old = subprocess.run(["git", "show", "%s:evidence/pairing_fix/RERUN.md" % OLD_REV], cwd=ROOT,
                             capture_output=True, text=True)
        if old.returncode != 0:
            print("git show %s failed: %s" % (OLD_REV, old.stderr.strip()))
            return 1
        with open(old_path, "w", encoding="utf-8") as f:
            f.write(old.stdout)
        groups = [("new", "block 2 of RERUN.md as it is now", block2(rerun_blocks.RERUN)),
                  ("old", "block 2 of RERUN.md at %s (control)" % OLD_REV, block2(old_path))]
        lines = [
            "Stand-in test of RERUN.md block 2 (`python3 evidence/pairing_fix/test_rerun_wait.py`).",
            "No container was started and no request was sent: `docker`, `curl` and `sleep` were shell functions put in",
            "front of the block, run with `zsh -e`; PF_SETTINGS was a fake settings file. The cases are in the script's",
            "docstring. Each line: case, exit code (expected), \"%s\" on the error output (expected)," % MESSAGE,
            "\"%s\" on the standard output (expected), calls the stand-ins got." % VERSION,
        ]
        bad = 0
        for key, title, text in groups:
            lines += ["", "%s:" % title]
            for case in (1, 2, 3, 4):
                code, msg, ver, n = run_case(tmp, text, case)
                e_code, e_msg, e_ver = EXPECTED[key][case]
                called = n["docker volume create"] == 1 and n["docker run"] == 1 and n["docker logs"] >= 1 \
                    and n["real"] == 0
                ok = (code, msg, ver) == (e_code, e_msg, e_ver) and called
                bad += not ok
                lines.append(
                    "case %d: exit %d (expected %d); message %s (expected %s); version line %s (expected %s); "
                    "docker volume create %d, docker run %d, docker logs %d, curl %d, sleep %d, real commands "
                    "reached %d; %s" % (case, code, e_code, yn(msg), yn(e_msg), yn(ver), yn(e_ver),
                                        n["docker volume create"], n["docker run"], n["docker logs"], n["curl"],
                                        n["sleep"], n["real"], "as expected" if ok else "NOT as expected"))
        lines += ["", "cases not as expected: %d" % bad]
        with open(OUT, "w", encoding="utf-8") as f:
            f.write("\n".join(lines) + "\n")
        print("\n".join(lines))
        return 1 if bad else 0
    finally:
        shutil.rmtree(tmp, ignore_errors=True)


if __name__ == "__main__":
    sys.exit(main())
