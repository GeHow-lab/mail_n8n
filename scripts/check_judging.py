#!/usr/bin/env python3
"""Check one filled-in copy of the review checklist (S4).

usage: python3 scripts/check_judging.py <judging file> <round rows.json>

<judging file> is a copy of docs/review_checklist.md with the three empty columns
(Result, Judged by, Quote) filled in, for example
evidence/S4/checklist_round1_executor.md. <round rows.json> is the export of
that round's rows, for example evidence/S4/rounds/round1_rows.json (keys
`demo_drafts_rows` and `demo_run_log_rows`).

Checks:
1. All 119 items are there, in the order of docs/review_checklist.md, and the
   first four columns (Item, Category, Statement, Basis) are unchanged. Every
   line that is not an item row is unchanged too.
2. Result is `pass` or `fail`; Judged by and Quote are not empty.
3. Every passage between « and » is found in that email's draft subject, draft
   body, reason or tool_calls of this round. Before comparing, `\\|` in the
   quote is read as `|`, and runs of whitespace in both are made one space.
   tool_calls is compared both as stored (compact JSON) and as shown in
   round<N>_rows.md (indented JSON).
4. A must_say item judged `pass` and a must_not_say item judged `fail` have at
   least one passage between « and ».

Prints the number of `pass` and `fail` items and the IDs of the `fail` items.
Exit 0 when there is no problem, 1 otherwise. Python standard library only.
"""
import json
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CHECKLIST = os.path.join(ROOT, 'docs', 'review_checklist.md')
ITEM_RE = re.compile(r'^\| E-\d{3}\.[A-Z]\d+ \|')
QUOTE_RE = re.compile(r'«([^«»]*)»')


def split_row(line):
    """Split a markdown table row on | that is not written as \\|."""
    s = line.strip()
    if s.startswith('|'):
        s = s[1:]
    if s.endswith('|') and not s.endswith('\\|'):
        s = s[:-1]
    return [c.strip() for c in re.split(r'(?<!\\)\|', s)]


def norm(text):
    return re.sub(r'\s+', ' ', text).strip()


def read_lines(path):
    with open(path, encoding='utf-8') as f:
        return f.read().split('\n')


def sources_by_email(rows):
    out = {}
    for d in rows.get('demo_drafts_rows', []):
        s = out.setdefault(d['email_id'], [])
        s += [d.get('draft_subject') or '', d.get('draft_body') or '', d.get('reason') or '']
    for lg in rows.get('demo_run_log_rows', []):
        s = out.setdefault(lg['email_id'], [])
        s.append(lg.get('reason') or '')
        tc = lg.get('tool_calls') or ''
        s.append(tc)
        try:
            s.append(json.dumps(json.loads(tc), ensure_ascii=False, indent=1))
        except ValueError:
            pass
    return {k: [norm(t) for t in v if t] for k, v in out.items()}


def main():
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    judged_path, rows_path = sys.argv[1], sys.argv[2]
    ref_lines = read_lines(CHECKLIST)
    got_lines = read_lines(judged_path)
    with open(rows_path, encoding='utf-8') as f:
        rows = json.load(f)
    sources = sources_by_email(rows)
    problems = []

    ref_items = [split_row(l) for l in ref_lines if ITEM_RE.match(l)]
    got_items = [split_row(l) for l in got_lines if ITEM_RE.match(l)]
    if len(ref_items) != 119:
        problems.append('docs/review_checklist.md has %d items, expected 119' % len(ref_items))

    # 1. lines that are not item rows are unchanged
    ref_other = [l for l in ref_lines if not ITEM_RE.match(l)]
    got_other = [l for l in got_lines if not ITEM_RE.match(l)]
    if ref_other != got_other:
        for i, (a, b) in enumerate(zip(ref_other, got_other)):
            if a != b:
                problems.append('a line that is not an item row differs from the checklist: %r' % b[:120])
                break
        else:
            problems.append('the judging file has %d lines that are not item rows, the checklist has %d'
                            % (len(got_other), len(ref_other)))

    # 1. items: same IDs, same order, first four columns unchanged
    ref_ids = [r[0] for r in ref_items]
    got_ids = [r[0] for r in got_items]
    missing = [i for i in ref_ids if i not in got_ids]
    extra = [i for i in got_ids if i not in ref_ids]
    if missing:
        problems.append('items missing: %s' % ', '.join(missing))
    if extra:
        problems.append('items not in the checklist: %s' % ', '.join(extra))
    if not missing and not extra and ref_ids != got_ids:
        problems.append('items are not in the order of the checklist')
    ref_by_id = {r[0]: r for r in ref_items}

    n_pass, fails = 0, []
    for cells in got_items:
        item = cells[0]
        if len(cells) != 7:
            problems.append('%s: %d columns, expected 7' % (item, len(cells)))
            continue
        ref = ref_by_id.get(item)
        if ref and cells[:4] != ref[:4]:
            problems.append('%s: Item, Category, Statement or Basis differs from the checklist' % item)
        category, result, judged_by, quote = cells[1], cells[4], cells[5], cells[6]

        # 2. Result, Judged by, Quote
        if result == 'pass':
            n_pass += 1
        elif result == 'fail':
            fails.append(item)
        else:
            problems.append('%s: Result is %r, expected pass or fail' % (item, result))
        if not judged_by:
            problems.append('%s: Judged by is empty' % item)
        if not quote:
            problems.append('%s: Quote is empty' % item)

        # 3. every «» passage is in this email's subject, body, reason or tool_calls
        passages = QUOTE_RE.findall(quote)
        rest = QUOTE_RE.sub('', quote)
        if '«' in rest or '»' in rest:
            problems.append('%s: « and » do not pair up' % item)
        email = item.split('.')[0]
        src = sources.get(email, [])
        for p in passages:
            q = norm(p.replace('\\|', '|'))
            if not q:
                problems.append('%s: an empty passage «»' % item)
            elif not any(q in s for s in src):
                problems.append('%s: passage not found in %s this round: «%s»' % (item, email, p[:100]))

        # 4. at least one passage where the result rests on what was written
        if not passages and ((category == 'must_say' and result == 'pass')
                             or (category == 'must_not_say' and result == 'fail')):
            problems.append('%s: %s judged %s needs at least one passage between « and »'
                            % (item, category, result))

    print('file: %s' % judged_path)
    print('rows: %s (run_id %s)' % (rows_path, rows.get('run_id')))
    print('items: %d; pass: %d; fail: %d' % (len(got_items), n_pass, len(fails)))
    print('fail items: %s' % (', '.join(fails) if fails else 'none'))
    if problems:
        print('problems: %d' % len(problems))
        for p in problems:
            print('  - ' + p)
        sys.exit(1)
    print('problems: 0')
    sys.exit(0)


if __name__ == '__main__':
    main()
