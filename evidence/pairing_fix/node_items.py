#!/usr/bin/env python3
"""Count the items each loop node put out in each of its runs, per execution.

Reads the raw execution records that pf_n8n.py saved under
.local/pairing_fix/executions/ (kept out of the repo) and writes
evidence/pairing_fix/results/node_items.md. No ids, times or raw records are
copied: only node names, run counts, item counts, and the fake email ids
(Z-n, E-nnn) that the rows carry.

Part 1: for every execution, each loop node's number of runs and the set of
item counts seen on its main outputs (this is the basis for "the loop carries
1 email per round").
Part 2: for R1 only, round by round, which email each node's output item
names, and whose content its `reason` carries.

Usage: python3 evidence/pairing_fix/node_items.py [--check]
  --check  compare with the existing results/node_items.md instead of writing
"""
import json
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
EXEC_DIR = os.path.join(ROOT, '.local', 'pairing_fix', 'executions')
OUT = os.path.join(HERE, 'results', 'node_items.md')

LABELS = ['debug1', 'R1', 'R6', 'R2', 'R3', 'R4', 'R5', 'R7']
LOOP_NODES = ['Next Email', 'Pre-check', 'Pre-check OK?', 'Pre-check Result',
              'Triage Agent', 'Agent Result', 'Agent Error Result',
              'Triage Result', 'Write Draft', 'Write Log', 'Mark Processed']


def main_outputs(run):
    return (run.get('data') or {}).get('main') or []


def counts(run):
    return [len(o or []) for o in main_outputs(run)]


def reason_owner(reason):
    m = re.match(r'(Z-\d+|E-\d{3}):', reason or '')
    if m:
        return m.group(1)
    if (reason or '').startswith('The email did not pass the pre-check'):
        return 'pre-check text'
    return '(other)'


def part1(lines):
    lines.append('## 1. Items per run of each loop node')
    lines.append('')
    lines.append('Each cell: number of runs; then the item counts on the main outputs, '
                 'as `[output 0, output 1, ...]` with how many runs had that shape. '
                 '`Next Email` output 0 is "done", output 1 is "loop"; '
                 '`Pre-check OK?` output 0 is "true", output 1 is "false". '
                 '"not run" means the node has no run in that execution.')
    lines.append('')
    lines.append('| node | ' + ' | '.join(LABELS) + ' |')
    lines.append('|---|' + '---|' * len(LABELS))
    data = {}
    for label in LABELS:
        with open(os.path.join(EXEC_DIR, label + '.json'), encoding='utf-8') as f:
            data[label] = json.load(f)['data']['resultData']['runData']
    for node in LOOP_NODES:
        cells = []
        for label in LABELS:
            runs = data[label].get(node)
            if not runs:
                cells.append('not run')
                continue
            shapes = {}
            for r in runs:
                key = str(counts(r))
                shapes[key] = shapes.get(key, 0) + 1
            cells.append('%d runs: ' % len(runs) +
                         ', '.join('%s x%d' % (k, v) for k, v in shapes.items()))
        lines.append('| %s | %s |' % (node, ' | '.join(cells)))
    lines.append('')
    # one summary line per execution: the largest item count of any single loop output
    lines.append('Largest number of items on one output in one run, over the nodes from '
                 '`Pre-check` to `Mark Processed` (that is, all nodes above except `Next Email`), '
                 'and over the "loop" output of `Next Email`:')
    lines.append('')
    for label in LABELS:
        rd = data[label]
        mx = 0
        for node in LOOP_NODES[1:]:
            for r in rd.get(node) or []:
                mx = max([mx] + counts(r))
        loop_mx = max(c[1] for c in (counts(r) for r in rd['Next Email']) if len(c) > 1)
        lines.append('- %s: nodes `Pre-check` to `Mark Processed` %d; `Next Email` loop output %d'
                     % (label, mx, loop_mx))
    lines.append('')
    return data


def part2(lines, rd):
    lines.append('## 2. R1 round by round (before the fix, scenario A: Z-1 Z-2 Z-3 Z-4)')
    lines.append('')
    lines.append('A round is one pass through the loop; round n is the n-th run of `Pre-check` '
                 '(rounds are numbered from 1, runs from 0). `Triage Agent` and `Agent Result` run only '
                 'in the rounds where `Pre-check OK?` sent the email to its true output, so their k-th run '
                 'is placed in the k-th such round; the "reason of" column agrees with this placing '
                 '(the fake model starts every reason with the id of the email it was asked about). '
                 'The column also shows which run of `Pre-check OK?` the record gives as the source of '
                 'that `Triage Agent` run. "reason of" names the email whose content the `reason` field '
                 'carries; `Triage Result`, `Write Draft`, `Write Log` and `Mark Processed` run once in '
                 'every round, in order.')
    lines.append('')

    def item(node, run, out=0):
        m = main_outputs(rd[node][run])
        its = m[out] if len(m) > out and m[out] else []
        return its[0]['json'] if its else None

    # map rounds
    ok_runs = rd['Pre-check OK?']
    agent_round = {}
    for k, run in enumerate(rd.get('Triage Agent') or []):
        agent_round[k] = run['source'][0]['previousNodeRun']
    rounds = len(rd['Pre-check'])
    lines.append('| round | `Pre-check` email | `Pre-check OK?` | `Agent Result` run: email_id, reason of | '
                 '`Triage Result`: email_id, reason of | `Write Log` row: email_id, reason of | '
                 '`Mark Processed`: row updated |')
    lines.append('|---|---|---|---|---|---|---|')
    # Agent Result run k follows Triage Agent run k (source previousNodeRun = k)
    ar_by_round = {}
    for k, run in enumerate(rd.get('Agent Result') or []):
        ta_run = run['source'][0]['previousNodeRun']
        # the Pre-check OK? run this Triage Agent run names as its source
        named_ok_run = agent_round[ta_run]
        j = item('Agent Result', k)
        ar_by_round.setdefault('by_position', []).append((k, ta_run, named_ok_run, j))
    # which rounds went to the agent: those whose Pre-check OK? true output had an item
    agent_rounds = [r for r in range(rounds) if counts(ok_runs[r])[0] > 0]
    for r in range(rounds):
        pc = item('Pre-check', r)
        c = counts(ok_runs[r])
        branch = 'true' if c[0] else 'false'
        if r in agent_rounds:
            pos = agent_rounds.index(r)
            k, ta_run, named_ok_run, j = ar_by_round['by_position'][pos]
            ar = 'run %d (its Triage Agent run names Pre-check OK? run %d as source): %s, %s' % (
                k, named_ok_run, j['email_id'], reason_owner(j['reason']))
        else:
            ar = 'not run this round'
        tr = item('Triage Result', r)
        wl = item('Write Log', r)
        mp = item('Mark Processed', r)
        mp_txt = mp['email_id'] if mp and mp.get('email_id') else 'no row (empty item)'
        lines.append('| %d | %s | %s | %s | %s, %s | %s, %s | %s |' % (
            r + 1, pc['email_id'], branch, ar,
            tr['email_id'], reason_owner(tr['reason']),
            wl['email_id'], reason_owner(wl['reason']), mp_txt))
    lines.append('')
    lines.append('Runs of `Agent Error Result` in R1: %d.' % len(rd.get('Agent Error Result') or []))
    lines.append('')


def build():
    lines = ['# Items per node run, from the raw execution records',
             '',
             'Written by `evidence/pairing_fix/node_items.py` from the execution records kept in '
             '`.local/pairing_fix/executions/` (not in the repo). Executions are named as in '
             '`evidence/pairing_fix/runs.md`.',
             '']
    data = part1(lines)
    part2(lines, data['R1'])
    return '\n'.join(lines) + '\n'


def main():
    text = build()
    if '--check' in sys.argv[1:]:
        with open(OUT, encoding='utf-8') as f:
            same = f.read() == text
        print('node_items.md is ' + ('up to date' if same else 'NOT up to date'))
        sys.exit(0 if same else 1)
    with open(OUT, 'w', encoding='utf-8') as f:
        f.write(text)
    print('wrote ' + os.path.relpath(OUT, ROOT))


if __name__ == '__main__':
    main()
