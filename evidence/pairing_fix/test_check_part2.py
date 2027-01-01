#!/usr/bin/env python3
"""Show that evidence/S6/check_part2_sentences.py still catches changes to item (B) (brief_rework1.md section 4).

Copies the files the check reads (and evidence/pairing_fix/readme_changes.md) into a temporary directory outside
the repo, runs the check there once per case and prints each exit code. Each case starts from fresh copies.
  1. the copies as they are                                                          -> expected exit 0
  2. README.md: 1 word of a new sentence of item (B) changed                          -> expected exit 1
  3. brief_rework1.md section 6 (the pairs the check reads): 1 word of the same new
     sentence changed                                                                 -> expected exit 1
  4. the reviewer's sample (reviews/pairing_fix_r1.md, P2-1): in readme_changes.md the first old/new pair is
     widened to the date sentence before it, with the new date changed to a wrong one, and README.md is changed
     the same way                                                                     -> expected exit 1
The repo itself is not changed. The temporary directory is removed at the end.

Usage (from the repo root): python3 evidence/pairing_fix/test_check_part2.py
Exit 0 when all exit codes are as expected, 1 otherwise.
"""
import glob
import os
import shutil
import subprocess
import sys
import tempfile

CHECK = 'evidence/S6/check_part2_sentences.py'
README = 'README.md'
RW1 = 'evidence/pairing_fix/brief_rework1.md'
CHANGES = 'evidence/pairing_fix/readme_changes.md'
FILES = [README, 'docs/demo_script.md', CHECK, RW1, CHANGES] + sorted(glob.glob('evidence/S6/brief_*.md'))
# 1 word of the new sentence of pair 1 ("3 kinds" -> "3 sorts")
NEW1 = '3 kinds of change came after it.'
NEW1_WORD = '3 sorts of change came after it.'
# the reviewer's sample: pair 1 widened to the date sentence before it, with a wrong date in the new text
DATE_OLD = 'The final full run ran on December 13, 2026. '
DATE_WRONG = 'The final full run ran on December 14, 2026. '
OLD1_CODE = '```\n2 kinds of change came after it.\n```'
NEW1_CODE = '```\n3 kinds of change came after it.\n```'


def fresh(tmp):
    if os.path.exists(tmp):
        shutil.rmtree(tmp)
    for f in FILES:
        os.makedirs(os.path.join(tmp, os.path.dirname(f)), exist_ok=True)
        shutil.copy(f, os.path.join(tmp, f))


def replace_once(tmp, f, old, new, label):
    path = os.path.join(tmp, f)
    text = open(path, encoding='utf-8').read()
    if text.count(old) != 1:
        print('%s: the text to change occurs %d time(s) in %s, expected 1' % (label, text.count(old), f))
        return False
    open(path, 'w', encoding='utf-8').write(text.replace(old, new))
    return True


def run(tmp, label):
    p = subprocess.run([sys.executable, CHECK], cwd=tmp, capture_output=True, text=True)
    print('%s: exit %d' % (label, p.returncode))
    for l in p.stdout.splitlines():
        if l.startswith('(B)') or l.startswith('blocks:'):
            print('  ' + l)
    return p.returncode


def main():
    base = tempfile.mkdtemp(prefix='check_part2_')
    tmp = os.path.join(base, 'repo')
    codes = []
    try:
        fresh(tmp)
        codes.append(run(tmp, '1. copies as they are'))

        fresh(tmp)
        ok = replace_once(tmp, README, NEW1, NEW1_WORD, '2')
        codes.append(run(tmp, '2. README.md, 1 word changed') if ok else None)

        fresh(tmp)
        ok = replace_once(tmp, RW1, NEW1_CODE, NEW1_CODE.replace(NEW1, NEW1_WORD), '3')
        codes.append(run(tmp, '3. brief_rework1.md section 6, 1 word of a new sentence changed') if ok else None)

        fresh(tmp)
        ok = (replace_once(tmp, CHANGES, OLD1_CODE, '```\n' + DATE_OLD + '2 kinds of change came after it.\n```', '4')
              and replace_once(tmp, CHANGES, NEW1_CODE, '```\n' + DATE_WRONG + '3 kinds of change came after it.\n```', '4')
              and replace_once(tmp, README, DATE_OLD + NEW1, DATE_WRONG + NEW1, '4'))
        codes.append(run(tmp, '4. reviewer sample: pair 1 widened to the date in readme_changes.md, README.md changed '
                              'the same way') if ok else None)
    finally:
        shutil.rmtree(base)
    want = [0, 1, 1, 1]
    ok = codes == want
    print('expected exit codes %s; got %s: %s' % (', '.join(map(str, want)), ', '.join(str(c) for c in codes),
                                                  'as expected' if ok else 'NOT as expected'))
    sys.exit(0 if ok else 1)


if __name__ == '__main__':
    main()
