#!/usr/bin/env python3
"""Check that the 5 passages fixed by the supervisor (evidence/S6/brief_rerun_part2.md section 4.2), and the 2
passages of part 2 (lower half), are in README.md word for word.

usage: python3 evidence/S6/check_part2_sentences.py   (run from the repo root; Python 3.9, standard library)

For each code block (a) to (e) of section 4.2: counts how often its text occurs in README.md (must be once).
For (e) only the part before the bracket "[" is looked for; the bracket is filled by the executor.
For (a) and (c), which replace whole paragraphs, also checks that the README line equals the block.
(a) is checked with the reset sentence replaced as evidence/S6/brief_rework3.md section 3 item 1 fixes it: the
first two ``...`` spans of that item are the old and the new sentence; the old one must occur once in block (a).
(c) is checked with the 2 replacements of evidence/S6/brief_part2.md section 3 (c) (after DECISIONS D-027): each
line "- `old` 换成 `new`" of that part; each old text must occur once in block (c).
Part 2 (lower half), 2 more passages:
(A) the second code block of evidence/S6/brief_part2b.md section 5.1: it must occur once in README.md, right after
    the first code block of that section and one space, in the same line.
(B) the code block of evidence/S6/brief_part2b_addendum1.md section 1 C (it replaces brief_part2b.md 5.2): a README
    line must equal it, once.
Exit 0: all found once (and (a), (c), (B) equal whole lines, (A) right after its anchor); 1 otherwise.
"""
import re
import sys

brief = open('evidence/S6/brief_rerun_part2.md', encoding='utf-8').read()
sec = brief[brief.index('### 4.2'):brief.index('### 4.3')]
blocks = re.findall(r'\*\*\((\w)\)\*\*.*?```\n(.*?)\n```', sec, re.S)
rw3 = open('evidence/S6/brief_rework3.md', encoding='utf-8').read()
rw3 = rw3[rw3.index('## 3.'):rw3.index('## 4.')]
old_reset, new_reset = re.findall(r'``(.+?)``', rw3)[:2]
p2 = open('evidence/S6/brief_part2.md', encoding='utf-8').read()
p2 = p2[p2.index('**(c) Known limitations'):p2.index('**(d) Known limitations')]
c_pairs = re.findall(r'^- `(.+?)` 换成 `(.+?)`$', p2, re.M)
lines = open('README.md', encoding='utf-8').read().split('\n')
readme = '\n'.join(lines)
bad = 0
for name, text in blocks:
    if name == 'e':
        text = text[:text.index(' [')]
    if name == 'a':
        if text.count(old_reset) != 1:
            print('(a) the reset sentence of brief_rework3.md section 3 occurs %d time(s) in the block' % text.count(old_reset))
            bad += 1
        text = text.replace(old_reset, new_reset)
    if name == 'c':
        if len(c_pairs) != 2:
            print('(c) found %d replacements in brief_part2.md section 3 (c), expected 2' % len(c_pairs))
            bad += 1
        for old, new in c_pairs:
            if text.count(old) != 1:
                print('(c) %r occurs %d time(s) in the block' % (old, text.count(old)))
                bad += 1
            text = text.replace(old, new)
    n = readme.count(text)
    where = [i + 1 for i, l in enumerate(lines) if text in l]
    whole = ''
    if name in ('a', 'c'):
        eq = [i + 1 for i, l in enumerate(lines) if l == text]
        whole = '; whole line equal: %s' % ('yes, line %d' % eq[0] if len(eq) == 1 else 'no')
        bad += len(eq) != 1
    print('(%s) %d chars, found %d time(s) in README.md, line %s%s' % (name, len(text), n, where, whole))
    bad += n != 1
p2b = open('evidence/S6/brief_part2b.md', encoding='utf-8').read()
p2b = p2b[p2b.index('### 5.1'):p2b.index('### 5.2')]
p2b_blocks = re.findall(r'```\n(.*?)\n```', p2b, re.S)
add = open('evidence/S6/brief_part2b_addendum1.md', encoding='utf-8').read()
add = add[add.index('**C. '):add.index('## 2.')]
add_blocks = re.findall(r'```\n(.*?)\n```', add, re.S)
if len(p2b_blocks) != 2 or len(add_blocks) != 1:
    print('found %d code blocks in brief_part2b.md 5.1 (expected 2) and %d in the addendum 1 C (expected 1)'
          % (len(p2b_blocks), len(add_blocks)))
    bad += 1
else:
    anchor, text = p2b_blocks
    n = readme.count(text)
    after = readme.count(anchor + ' ' + text)
    where = [i + 1 for i, l in enumerate(lines) if text in l]
    print('(A) %d chars, found %d time(s) in README.md, line %s; right after its anchor: %s'
          % (len(text), n, where, 'yes' if after == 1 else 'no'))
    bad += (n != 1) + (after != 1)
    text = add_blocks[0]
    n = readme.count(text)
    eq = [i + 1 for i, l in enumerate(lines) if l == text]
    print('(B) %d chars, found %d time(s) in README.md, line %s; whole line equal: %s'
          % (len(text), n, [i + 1 for i, l in enumerate(lines) if text in l], 'yes, line %d' % eq[0] if len(eq) == 1 else 'no'))
    bad += (n != 1) + (len(eq) != 1)
total = len(blocks) + len(p2b_blocks[1:]) + len(add_blocks)
print('blocks: %d; problems: %d' % (total, bad))
sys.exit(1 if bad or len(blocks) != 5 or total != 7 else 0)
