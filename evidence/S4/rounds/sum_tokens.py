#!/usr/bin/env python3
"""Sum the Claude Model tokens of one whole round (brief section 5, step 5).

usage: python3 evidence/S4/rounds/sum_tokens.py <N>        a whole round
       python3 evidence/S4/rounds/sum_tokens.py <label>    a tuning rerun (tune1, tune2, ...)

Reads .local/raw/s4/round<N>.claude_model.json (or <label>.claude_model.json): the
execution of 01 Triage & Draft, fetched with only the `Claude Model` node. That file
holds the full prompt of every model round, so it stays in .local/ (git-ignored);
this script keeps only the numbers.

Writes evidence/S4/rounds/round<N>_tokens.json (or evidence/S4/tuning/<label>_tokens.json):
- one line per model round: which email, which agent run, status, input and
  output tokens (from that round's `tokenUsage`);
- per email: number of model rounds, tokens, cost;
- totals and the average cost per email.

Price: Haiku 5.5 public price (D-008), USD 0.10 per million input tokens and
USD 0.50 per million output tokens. The agent node's own statistics only count
the last round, so they are not used.

Exit 0 if every model round has a tokenUsage and exactly one email ID, and the
emails match round<N>_rows.json (or tuning/<label>_rows.json); otherwise exit 1.
"""
import json
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
HERE = os.path.dirname(os.path.abspath(__file__))
PRICE_IN = 0.10 / 1_000_000
PRICE_OUT = 0.50 / 1_000_000


def cost(tin, tout):
    return round(tin * PRICE_IN + tout * PRICE_OUT, 6)


def main():
    arg = sys.argv[1]
    if arg.isdigit():
        n, name, out_dir = int(arg), 'round%s' % arg, HERE
    else:
        n, name, out_dir = arg, arg, os.path.join(os.path.dirname(HERE), 'tuning')
    raw_path = os.path.join(ROOT, '.local', 'raw', 's4', '%s.claude_model.json' % name)
    rows_path = os.path.join(out_dir, '%s_rows.json' % name)
    raw = json.load(open(raw_path, encoding='utf-8'))
    rows = json.load(open(rows_path, encoding='utf-8'))
    problems = []

    ex = raw['execution']
    run_data = raw['data']['resultData']['runData']
    if list(run_data.keys()) != ['Claude Model']:
        problems.append('expected only the Claude Model node, got %s' % list(run_data.keys()))
    runs = run_data.get('Claude Model', [])

    model_rounds = []
    for i, r in enumerate(runs):
        ids = sorted(set(re.findall(r'E-\d{3}', json.dumps(r.get('inputOverride', {})))))
        out = ((r.get('data') or {}).get('ai_languageModel') or [[{}]])[0][0].get('json', {})
        tu = out.get('tokenUsage')
        line = {
            'model_round': i + 1,
            'email_id': ids[0] if len(ids) == 1 else None,
            'agent_run': (r.get('source') or [{}])[0].get('previousNodeRun'),
            'status': r.get('executionStatus'),
            'input_tokens': tu['promptTokens'] if tu else None,
            'output_tokens': tu['completionTokens'] if tu else None,
        }
        if len(ids) != 1:
            problems.append('model round %d: email IDs found in its input: %s' % (i + 1, ids))
        if not tu:
            problems.append('model round %d: no tokenUsage' % (i + 1))
        if r.get('executionStatus') != 'success':
            problems.append('model round %d: status %s' % (i + 1, r.get('executionStatus')))
        model_rounds.append(line)

    per_email = {}
    for m in model_rounds:
        e = per_email.setdefault(m['email_id'], {'model_rounds': 0, 'input_tokens': 0, 'output_tokens': 0})
        e['model_rounds'] += 1
        e['input_tokens'] += m['input_tokens'] or 0
        e['output_tokens'] += m['output_tokens'] or 0
    for e in per_email.values():
        e['cost_usd'] = cost(e['input_tokens'], e['output_tokens'])

    expected_ids = sorted(r['email_id'] for r in rows['demo_run_log_rows'])
    if sorted(k for k in per_email if k) != expected_ids:
        problems.append('emails with model rounds %s differ from the run log %s'
                        % (sorted(k for k in per_email if k), expected_ids))

    tin = sum(m['input_tokens'] or 0 for m in model_rounds)
    tout = sum(m['output_tokens'] or 0 for m in model_rounds)
    total_cost = cost(tin, tout)
    emails = len([k for k in per_email if k])
    result = {
        'round' if isinstance(n, int) else 'label': n,
        'run_id': rows['run_id'],
        'execution_started_at': ex.get('startedAt'),
        'execution_status': ex.get('status'),
        'price_usd_per_million': {'input': 0.10, 'output': 0.50},
        'totals': {
            'emails': emails,
            'model_rounds': len(model_rounds),
            'input_tokens': tin,
            'output_tokens': tout,
            'cost_usd': total_cost,
            'avg_cost_per_email_usd': round(total_cost / emails, 6) if emails else None,
        },
        'per_email': dict(sorted(per_email.items(), key=lambda kv: kv[0] or '')),
        'model_rounds': model_rounds,
        'problems': problems,
    }
    out_path = os.path.join(out_dir, '%s_tokens.json' % name)
    with open(out_path, 'w', encoding='utf-8') as f:
        json.dump(result, f, ensure_ascii=False, indent=2)
        f.write('\n')
    t = result['totals']
    print('%s, run_id %s: %d emails, %d model rounds, input %d, output %d, cost USD %.6f, avg per email USD %.6f'
          % (name, rows['run_id'], t['emails'], t['model_rounds'], tin, tout, total_cost, t['avg_cost_per_email_usd'] or 0))
    for p in problems:
        print('PROBLEM:', p)
    sys.exit(1 if problems else 0)


if __name__ == '__main__':
    main()
