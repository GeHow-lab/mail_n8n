#!/usr/bin/env python3
"""Run the delivery checks of brief.md section 10 (and, since rework 1, brief_rework1.md section 5.4) one by one
and write evidence/pairing_fix/checks.md.

Each check runs as its own process from the repo root; for each, checks.md gets the command, the exit code
and the last lines of its output (stdout and stderr together). Nothing is stopped early: every check runs,
and the script exits 1 if any exit code differs from the expected one.

Run it after `git add` of the files to be committed, because the 2 red-line runs at the end read the index
(default mode) and the commits of main..HEAD (range mode).

Usage (from the repo root): python3 evidence/pairing_fix/run_checks.py
"""
import datetime
import os
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
OUT = os.path.join(HERE, 'checks.md')
PY = 'python3'

# (group, command, expected exit code, how many last lines to keep)
CHECKS = [
    ('brief section 10, in its order', [PY, 'scripts/check_readme.py'], 0, 3),
    ('brief section 10, in its order', [PY, 'scripts/check_data.py'], 0, 2),
    ('brief section 10, in its order', [PY, 'scripts/check_prompt.py'], 0, 3),
    ('brief section 10, in its order', [PY, 'scripts/check_segments.py'], 0, 3),
    ('brief section 10, in its order', [PY, 'scripts/check_scorer.py'], 0, 3),
    ('brief section 10, in its order', [PY, 'scripts/check_review.py'], 0, 3),
    ('brief section 10, in its order', [PY, 'evidence/S6/check_part2_sentences.py'], 0, 3),
    ('brief section 10, in its order', [PY, 'evidence/pairing_fix/check_pf5.py'], 0, 3),
    ('files of this fix that are made by scripts', [PY, 'evidence/pairing_fix/make_inputs.py', '--check'], 0, 3),
    ('files of this fix that are made by scripts', [PY, 'evidence/pairing_fix/make_runs_md.py', '--check'], 0, 2),
    ('files of this fix that are made by scripts', [PY, 'evidence/pairing_fix/node_items.py', '--check'], 0, 2),
    ('files of this fix that are made by scripts', [PY, 'evidence/pairing_fix/make_compare_outputs.py', '--check'], 0, 7),
    ('self-tests', [PY, 'evidence/pairing_fix/make_bad_samples.py'], 0, 3),
    ('self-tests', [PY, 'evidence/pairing_fix/test_check_part2.py'], 0, 1),
    ('self-tests', [PY, 'evidence/pairing_fix/rerun_blocks.py', 'check'], 0, 11),
    ('self-tests', [PY, 'evidence/pairing_fix/test_rerun_wait.py'], 0, 1),
    ('red lines, after git add', [PY, 'scripts/check_redlines.py', '.'], 0, 3),
    ('red lines, after git add', [PY, 'scripts/check_redlines.py', '.', '--range', 'main..HEAD'], 0, 3),
]


def main():
    started = datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')
    head = subprocess.run(['git', 'rev-parse', '--short', 'HEAD'], cwd=ROOT, capture_output=True, text=True).stdout.strip()
    lines = ['# Checks before the commit (pairing_fix)', '',
             'Made by `evidence/pairing_fix/run_checks.py`, started %s (UTC), with `HEAD` at `%s` and the files of the '
             'fix added to the index (`git add`). Each check ran as its own process from the repo root; the table gives '
             'its exit code, and the sections below the last lines it printed.' % (started, head), '',
             '| # | group | command | expected | exit code |', '|---|---|---|---|---|']
    details = []
    bad = 0
    for i, (group, cmd, want, keep) in enumerate(CHECKS, 1):
        p = subprocess.run(cmd, cwd=ROOT, capture_output=True, text=True)
        out = (p.stdout + p.stderr).rstrip('\n').split('\n')
        tail = out[-keep:]
        bad += p.returncode != want
        shown = ' '.join(cmd)
        lines.append('| %d | %s | `%s` | %d | %d |' % (i, group, shown, want, p.returncode))
        details += ['### %d. `%s`' % (i, shown), '', 'Exit code %d. Last %d line(s):' % (p.returncode, len(tail)), '',
                    '```'] + tail + ['```', '']
    lines += ['', 'All exit codes as expected: %s.' % ('yes' if not bad else 'NO (%d differ)' % bad), '',
              'The range-mode red-line run reads the commits of `main..HEAD` only, so it does not cover the commit '
              'that adds this file; the run after that commit, and a default-mode run after `checks.md` itself was '
              'added, are in the report to the supervisor.', '', '## Last lines of each check', ''] + details
    with open(OUT, 'w', encoding='utf-8') as f:
        f.write('\n'.join(lines).rstrip('\n') + '\n')
    print('wrote %s; checks: %d; not as expected: %d' % (os.path.relpath(OUT, ROOT), len(CHECKS), bad))
    sys.exit(1 if bad else 0)


if __name__ == '__main__':
    main()
