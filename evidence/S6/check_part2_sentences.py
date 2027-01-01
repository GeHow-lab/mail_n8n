#!/usr/bin/env python3
"""Check that the 5 passages fixed by the supervisor (evidence/S6/brief_rerun_part2.md section 4.2), the 2
passages of part 2 (lower half), and the later passages listed below are in README.md (and docs/demo_script.md)
word for word.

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
(B) the last item of "More limits". It was the code block of evidence/S6/brief_part2b_addendum1.md section 1 C;
    evidence/S6/brief_part2d.md section 4.1 replaces the whole item. Now checked: the code block of brief_part2d.md
    section 4.1, with "[DATE]" replaced by DATE below (the UTC date of the 2 layout updates, evidence/S6/layout.md),
    must equal a README line, once; and the start of the old item (OLD_B below) must no longer occur in README.md.
    evidence/S6/brief_rework5.md section 2 replaces the last sentence of this item: its 2 code blocks are old/new;
    the old text must occur once in the block and is replaced by the new text before the block is looked for.
    evidence/pairing_fix/brief_rework1.md section 6 (the pairing fix, 2027-01-01, fixed by the supervisor) then
    changes 5 sentences of this item: its 10 code blocks are 5 old/new pairs; each old text must occur once in the
    block and is replaced by its new text, in order, before the block is looked for.
Part 2 (last brief, evidence/S6/brief_part2c.md and its addendum 1), 10 more checks:
README, section 2: the 8 code blocks of 2.1 to 2.4 are old/new pairs. Each new text must occur once in README.md;
    2.1 (a paragraph, a list and a paragraph) and 2.3 as whole lines, 2.2 and 2.4 inside a line (they replace part
    of a step). The old texts of 2.1, 2.2 and 2.4 must no longer occur; the new text of 2.3 begins with its old
    text, so for 2.3 no README line may equal the old text.
    evidence/S6/brief_part2c_addendum1.md section 2 replaces 4 sentences of these: its 8 code blocks are old/new
    pairs; pairs 1 to 3 are applied to the new text of 2.1 and pair 4 to the new text of 2.4 before they are looked
    for (each old text must occur once in that block), and the 4 old texts must no longer occur in README.md.
docs/demo_script.md, section 3: 3.1 old/new (two list lines), 3.2 and 3.3 one line each, 3.4 the old/new first
    item and the 5 added items. Each new text must occur once as whole lines; the old texts of 3.1 and 3.4 must no
    longer occur; the line before 3.2 must be item 6 of the preparation list ("6. "), the line before 3.3 must be
    item 3 of the after-recording list ("3. "), the line before the 5 added items must be the 4th item of the
    "actual recording" section (it begins "- 录屏期间没有执行过"). The line of evidence/S6/brief_part2d.md section
    4.3 was added later between the 4th and the 5th of the 5 added items, so it is put there in the expected text.
Part 2 (layout change, evidence/S6/brief_part2d.md), 1 more check:
docs/demo_script.md, section 4.3: the code block must occur once as a whole line; the line before it begins
    "- 留在成片里没有剪的" and the line after it begins "- 写这一节的时候".
Part 2 (closing brief, evidence/S6/brief_part2e.md), 1 more check:
README, section 2: exactly 1 README line equals the code block, and it comes after the line that begins
    "That is all that was tried in this trial." and before the line "**Part A: import**".
    evidence/S6/brief_part2e_addendum1.md section 2 has 2 code blocks (old, new): the old text must occur once in the
    block, and it is replaced by the new text before the block is looked for.
Exit 0: all found once (and (a), (c), (B) equal whole lines, (A) right after its anchor, the old start of (B) gone,
the part 2c, 2d and 2e checks above); 1 otherwise.
"""
import re
import sys

DATE = 'December 14, 2026'
OLD_B = '**`workflows/01_triage_and_draft.json` is the version the n8n editor saved'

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
p2d = open('evidence/S6/brief_part2d.md', encoding='utf-8').read()
add_blocks = re.findall(r'```\n(.*?)\n```', p2d[p2d.index('### 4.1'):p2d.index('### 4.2')], re.S)
d43_blocks = re.findall(r'```\n(.*?)\n```', p2d[p2d.index('### 4.3'):p2d.index('## 5.')], re.S)
if len(p2b_blocks) != 2 or len(add_blocks) != 1 or add_blocks[0].count('[DATE]') != 1:
    print('found %d code blocks in brief_part2b.md 5.1 (expected 2) and %d in brief_part2d.md 4.1 (expected 1, with'
          ' "[DATE]" once)' % (len(p2b_blocks), len(add_blocks)))
    bad += 1
else:
    anchor, text = p2b_blocks
    n = readme.count(text)
    after = readme.count(anchor + ' ' + text)
    where = [i + 1 for i, l in enumerate(lines) if text in l]
    print('(A) %d chars, found %d time(s) in README.md, line %s; right after its anchor: %s'
          % (len(text), n, where, 'yes' if after == 1 else 'no'))
    bad += (n != 1) + (after != 1)
    text = add_blocks[0].replace('[DATE]', DATE)
    rw5 = open('evidence/S6/brief_rework5.md', encoding='utf-8').read()
    rw5_blocks = re.findall(r'```\n(.*?)\n```', rw5[rw5.index('## 2.'):rw5.index('## 3.')], re.S)
    if len(rw5_blocks) != 2 or text.count(rw5_blocks[0]) != 1:
        print('(B) brief_rework5.md section 2: %d code blocks (expected 2); old text in the block: %d time(s) (expected 1)'
              % (len(rw5_blocks), text.count(rw5_blocks[0]) if rw5_blocks else 0))
        bad += 1
    else:
        text = text.replace(rw5_blocks[0], rw5_blocks[1])
    pf = open('evidence/pairing_fix/brief_rework1.md', encoding='utf-8').read()
    pf_blocks = re.findall(r'```\n(.*?)\n```', pf[pf.index('\n## 6.'):], re.S)
    if len(pf_blocks) != 10:
        print('(B) brief_rework1.md section 6: %d code blocks, expected 10' % len(pf_blocks))
        bad += 1
    for pf_old, pf_new in zip(pf_blocks[0::2], pf_blocks[1::2]):
        if text.count(pf_old) != 1:
            print('(B) brief_rework1.md section 6: old text %r occurs %d time(s) in the block' % (pf_old[:40], text.count(pf_old)))
            bad += 1
        text = text.replace(pf_old, pf_new)
    n = readme.count(text)
    eq = [i + 1 for i, l in enumerate(lines) if l == text]
    old_gone = readme.count(OLD_B) == 0
    print('(B) %d chars, found %d time(s) in README.md, line %s; whole line equal: %s; old item gone: %s'
          % (len(text), n, [i + 1 for i, l in enumerate(lines) if text in l], 'yes, line %d' % eq[0] if len(eq) == 1 else 'no',
             'yes' if old_gone else 'no'))
    bad += (n != 1) + (len(eq) != 1) + (not old_gone)
total = len(blocks) + len(p2b_blocks[1:]) + len(add_blocks)


def whole_lines(doc, text):
    """How often text occurs in doc starting at a line start and ending at a line end; and the first line number."""
    padded = '\n' + doc + '\n'
    n = padded.count('\n' + text + '\n')
    line = padded[:padded.find('\n' + text + '\n')].count('\n') + 1 if n else None
    return n, line


p2c = open('evidence/S6/brief_part2c.md', encoding='utf-8').read()
r_sec = re.findall(r'```\n(.*?)\n```', p2c[p2c.index('## 2.'):p2c.index('## 3.')], re.S)
d_sec = re.findall(r'```\n(.*?)\n```', p2c[p2c.index('## 3.'):p2c.index('## 4.')], re.S)
demo = open('docs/demo_script.md', encoding='utf-8').read()
demo_lines = demo.split('\n')
if len(r_sec) != 8 or len(d_sec) != 7:
    print('found %d code blocks in brief_part2c.md section 2 (expected 8) and %d in section 3 (expected 7)'
          % (len(r_sec), len(d_sec)))
    bad += 1
else:
    p2c_a = open('evidence/S6/brief_part2c_addendum1.md', encoding='utf-8').read()
    a_sec = re.findall(r'```\n(.*?)\n```', p2c_a[p2c_a.index('## 2.'):p2c_a.index('## 3.')], re.S)
    a_pairs = list(zip(a_sec[0::2], a_sec[1::2]))
    if len(a_sec) != 8:
        print('found %d code blocks in brief_part2c_addendum1.md section 2, expected 8' % len(a_sec))
        bad += 1
        a_pairs = []
    # which replacements of the addendum go into which new text of brief_part2c.md section 2
    a_into = {'2.1': a_pairs[:3], '2.4': a_pairs[3:]}
    for k, name in enumerate(('2.1', '2.2', '2.3', '2.4')):
        old, new = r_sec[2 * k], r_sec[2 * k + 1]
        for a_old, a_new in a_into.get(name, []):
            if new.count(a_old) != 1:
                print('README %s: addendum 1 old text %r occurs %d time(s) in the block' % (name, a_old[:40], new.count(a_old)))
                bad += 1
            new = new.replace(a_old, a_new)
        if name in ('2.1', '2.3'):
            n, line = whole_lines(readme, new)
            how = 'as whole lines'
        else:
            n = readme.count(new)
            line = [i + 1 for i, l in enumerate(lines) if new in l]
            how = 'inside a line'
        if name == '2.3':
            gone = sum(1 for l in lines if l == old) == 0
        else:
            gone = readme.count(old) == 0
        print('README %s: new text %d chars, found %d time(s) %s, line %s; old text gone: %s'
              % (name, len(new), n, how, line, 'yes' if gone else 'no'))
        bad += (n != 1) + (not gone)
        total += 1
    a_gone = sum(1 for a_old, _ in a_pairs if readme.count(a_old) == 0)
    print('README addendum 1: %d of %d old sentences gone' % (a_gone, len(a_pairs)))
    bad += a_gone != len(a_pairs) or len(a_pairs) != 4
    total += 1
    old31, new31, new32, new33, old34, new34, add34 = d_sec
    # brief_part2d.md 4.3 put 1 line between the 4th and the 5th added item
    if len(d43_blocks) == 1 and add34.count('\n') == 4:
        add34 = add34[:add34.rindex('\n')] + '\n' + d43_blocks[0] + add34[add34.rindex('\n'):]
    else:
        print('found %d code blocks in brief_part2d.md 4.3 (expected 1) and %d added items in brief_part2c.md 3.4'
              ' (expected 5)' % (len(d43_blocks), add34.count('\n') + 1))
        bad += 1
    for name, new, old, prev in (('3.1', new31, old31, None), ('3.2', new32, None, '6. '),
                                 ('3.3', new33, None, '3. '), ('3.4 added items', add34, None, '- 录屏期间没有执行过')):
        n, line = whole_lines(demo, new)
        msg = 'demo_script %s: new text %d chars, found %d time(s) as whole lines, line %s' % (name, len(new), n, line)
        bad += n != 1
        if old is not None:
            gone = demo.count(old) == 0
            msg += '; old text gone: %s' % ('yes' if gone else 'no')
            bad += not gone
        if prev is not None:
            ok = n == 1 and line > 1 and demo_lines[line - 2].startswith(prev)
            msg += '; line before begins with %r: %s' % (prev, 'yes' if ok else 'no')
            bad += not ok
        print(msg)
        total += 1
    n, line = whole_lines(demo, new34)
    gone = demo.count(old34) == 0
    print('demo_script 3.4 first item: new text %d chars, found %d time(s) as whole lines, line %s; old text gone: %s'
          % (len(new34), n, line, 'yes' if gone else 'no'))
    bad += (n != 1) + (not gone)
    total += 1
if len(d43_blocks) == 1:
    n, line = whole_lines(demo, d43_blocks[0])
    ok = (n == 1 and line > 1 and line < len(demo_lines) and demo_lines[line - 2].startswith('- 留在成片里没有剪的')
          and demo_lines[line].startswith('- 写这一节的时候'))
    print('demo_script 4.3 (brief_part2d.md): %d chars, found %d time(s) as whole lines, line %s; between the right '
          'lines: %s' % (len(d43_blocks[0]), n, line, 'yes' if ok else 'no'))
    bad += (n != 1) + (not ok)
else:
    bad += 1
total += 1
p2e = open('evidence/S6/brief_part2e.md', encoding='utf-8').read()
e_blocks = re.findall(r'```\n(.*?)\n```', p2e[p2e.index('## 2.'):p2e.index('## 3.')], re.S)
p2e_a = open('evidence/S6/brief_part2e_addendum1.md', encoding='utf-8').read()
ea_blocks = re.findall(r'```\n(.*?)\n```', p2e_a[p2e_a.index('## 2.'):p2e_a.index('## 3.')], re.S)
if len(ea_blocks) != 2:
    print('found %d code blocks in brief_part2e_addendum1.md section 2, expected 2' % len(ea_blocks))
    bad += 1
elif len(e_blocks) == 1:
    if e_blocks[0].count(ea_blocks[0]) != 1:
        print('README part2e: addendum 1 old text occurs %d time(s) in the block' % e_blocks[0].count(ea_blocks[0]))
        bad += 1
    e_blocks[0] = e_blocks[0].replace(ea_blocks[0], ea_blocks[1])
if len(e_blocks) == 1:
    eq = [i for i, l in enumerate(lines) if l == e_blocks[0]]
    before = [i for i, l in enumerate(lines) if l.startswith('That is all that was tried in this trial.')]
    after = [i for i, l in enumerate(lines) if l == '**Part A: import**']
    ok = len(eq) == 1 and len(before) == 1 and len(after) == 1 and before[0] < eq[0] < after[0]
    print('README part2e (brief_part2e.md section 2): %d chars, whole line equal %d time(s), line %s; between the right '
          'lines: %s' % (len(e_blocks[0]), len(eq), [i + 1 for i in eq], 'yes' if ok else 'no'))
    bad += (len(eq) != 1) + (not ok)
else:
    print('found %d code blocks in brief_part2e.md section 2, expected 1' % len(e_blocks))
    bad += 1
total += 1
print('blocks: %d; problems: %d' % (total, bad))
sys.exit(1 if bad or len(blocks) != 5 or total != 19 else 0)
