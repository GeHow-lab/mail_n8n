#!/usr/bin/env python3
"""Show that evidence/S6/check_part2_sentences.py still catches a changed word in item (B).

Copies the files the check reads into a temporary directory (outside the repo), runs the check there
3 times and prints each exit code:
  1. the copies as they are                                   -> expected exit 0
  2. README.md: 1 word of a new sentence of item (B) changed   -> expected exit 1
  3. readme_changes.md: 1 word of the same new sentence changed -> expected exit 1
The repo itself is not changed. The temporary directory is removed at the end.

Usage (from the repo root): python3 evidence/pairing_fix/test_check_part2.py
Exit 0 when all 3 exit codes are as expected, 1 otherwise.
"""
import glob
import os
import shutil
import subprocess
import sys
import tempfile

CHECK = 'evidence/S6/check_part2_sentences.py'
FILES = ['README.md', 'docs/demo_script.md', CHECK, 'evidence/pairing_fix/readme_changes.md'] + \
    sorted(glob.glob('evidence/S6/brief_*.md'))
# 1 word of the new sentence of pair 1 in readme_changes.md section 2 ("3 kinds" -> "3 sorts")
OLD = '3 kinds of change came after it.'
NEW = '3 sorts of change came after it.'


def run(tmp, label):
    p = subprocess.run([sys.executable, CHECK], cwd=tmp, capture_output=True, text=True)
    last = [l for l in p.stdout.splitlines() if l.startswith('(B)') or l.startswith('blocks:')]
    print('%s: exit %d' % (label, p.returncode))
    for l in last:
        print('  ' + l)
    return p.returncode


def main():
    tmp = tempfile.mkdtemp(prefix='check_part2_')
    try:
        for f in FILES:
            os.makedirs(os.path.join(tmp, os.path.dirname(f)), exist_ok=True)
            shutil.copy(f, os.path.join(tmp, f))
        codes = [run(tmp, '1. copies as they are')]
        for f, label in (('README.md', '2. README.md, 1 word changed'),
                         ('evidence/pairing_fix/readme_changes.md', '3. readme_changes.md, 1 word changed')):
            path = os.path.join(tmp, f)
            text = open(path, encoding='utf-8').read()
            if text.count(OLD) != 1:
                print('%s: the sentence to change occurs %d time(s) in %s, expected 1' % (label, text.count(OLD), f))
                codes.append(None)
                continue
            open(path, 'w', encoding='utf-8').write(text.replace(OLD, NEW))
            codes.append(run(tmp, label))
            shutil.copy(f, path)  # put the copy back before the next case
    finally:
        shutil.rmtree(tmp)
    ok = codes == [0, 1, 1]
    print('expected exit codes 0, 1, 1; got %s: %s' % (', '.join(str(c) for c in codes), 'as expected' if ok else 'NOT as expected'))
    sys.exit(0 if ok else 1)


if __name__ == '__main__':
    main()
