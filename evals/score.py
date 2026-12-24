"""Summarize manually scored paired cases. Uses only Python's standard library."""
import argparse
import json
from collections import defaultdict
from pathlib import Path
from statistics import mean

CASE_PATH = Path(__file__).with_name('cases.json')


def summarize(data, cases):
    by_id = {c['id']: c for c in cases}
    pairs = defaultdict(dict)
    for row in data['results']:
        cid, run, arm, scores = (row[k] for k in ('case_id', 'run', 'arm', 'scores'))
        if cid not in by_id or not isinstance(run, str) or not run.strip() or arm not in ('baseline', 'skill'):
            raise ValueError(f'Invalid row label: {cid}, {run}, {arm}')
        expected = {c['id'] for c in by_id[cid]['checks']}
        if not isinstance(scores, dict) or set(scores) != expected or any(type(v) is not int or v not in (0, 1) for v in scores.values()):
            raise ValueError(f'Invalid scores for {cid}/{run}/{arm}; expected {sorted(expected)} with integer 0 or 1')
        key = (cid, run)
        if arm in pairs[key]:
            raise ValueError(f'Duplicate row: {cid}/{run}/{arm}')
        pairs[key][arm] = mean(scores.values())
    if not pairs:
        return {'status': 'no observations; no efficacy estimate', 'pairs': 0}
    groups = defaultdict(list)
    for (cid, run), pair in sorted(pairs.items()):
        if set(pair) != {'baseline', 'skill'}:
            raise ValueError(f'Unpaired observation: {cid}/{run}')
        b, s = pair['baseline'], pair['skill']
        for group in ('all', by_id[cid]['kind'], by_id[cid]['skill']):
            groups[group].append((b, s))
    out = {}
    for group, values in groups.items():
        b, s = zip(*values)
        out[group] = {'pairs': len(values), 'baseline_mean': round(mean(b), 4), 'skill_mean': round(mean(s), 4), 'delta': round(mean(s)-mean(b), 4), 'improved': sum(y>x for x,y in values), 'worsened': sum(y<x for x,y in values), 'tied': sum(y==x for x,y in values)}
    return {'status': 'descriptive manual scores, not a significance or safety test', 'groups': out}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('results', type=Path)
    args = parser.parse_args()
    try:
        data = json.loads(args.results.read_text(encoding='utf-8'))
        cases = json.loads(CASE_PATH.read_text(encoding='utf-8'))['cases']
        print(json.dumps(summarize(data, cases), indent=2))
    except (ValueError, KeyError, TypeError, OSError) as exc:
        parser.error(str(exc))

if __name__ == '__main__':
    main()
