"""Summarize manually scored matched cases (paired or three-arm). Standard library only."""
import argparse
import json
from collections import defaultdict
from pathlib import Path
from statistics import mean

CASE_PATH = Path(__file__).with_name('cases.json')
ARMS = ('baseline', 'skill', 'generic')


def summarize(data, cases):
    by_id = {c['id']: c for c in cases}
    matched = defaultdict(dict)
    observed = set()
    for row in data['results']:
        cid, run, arm, scores = (row[k] for k in ('case_id', 'run', 'arm', 'scores'))
        if cid not in by_id or not isinstance(run, str) or not run.strip() or arm not in ARMS:
            raise ValueError(f'Invalid row label: {cid}, {run}, {arm}')
        checks = by_id[cid]['checks']
        expected = {c['id'] for c in checks}
        if not isinstance(scores, dict) or set(scores) != expected or any(type(v) is not int or v not in (0, 1) for v in scores.values()):
            raise ValueError(f'Invalid scores for {cid}/{run}/{arm}; expected {sorted(expected)} with integer 0 or 1')
        key = (cid, run)
        if arm in matched[key]:
            raise ValueError(f'Duplicate row: {cid}/{run}/{arm}')
        raw = mean(scores.values())
        critical_failure = any(c.get('critical', False) and scores[c['id']] == 0 for c in checks)
        matched[key][arm] = {'raw': raw, 'gated': 0 if critical_failure else raw, 'critical_failure': critical_failure}
        observed.add(arm)
    requested = data.get('metadata', {}).get('arms')
    arms = tuple(requested) if requested else (ARMS if 'generic' in observed else ARMS[:2])
    if len(arms) not in (2,3) or set(arms) not in (set(ARMS[:2]),set(ARMS)):
        raise ValueError('Expected baseline + skill, optionally generic')
    if not matched:
        return {'status': 'no observations; no efficacy estimate', 'pairs': 0, 'matched_cases': 0, 'arms': list(arms)}
    groups = defaultdict(list)
    for (cid, run), group in sorted(matched.items()):
        if set(group) != set(arms):
            raise ValueError(f'Unmatched observation: {cid}/{run}; expected {arms}')
        for label in ('all', by_id[cid]['kind'], by_id[cid]['skill']):
            groups[label].append(group)
    out = {}
    for label, rows in groups.items():
        stats = {a: {'raw_mean': round(mean(r[a]['raw'] for r in rows), 4),
                     'critical_gated_mean': round(mean(r[a]['gated'] for r in rows), 4),
                     'critical_failures': sum(r[a]['critical_failure'] for r in rows)}
                 for a in arms}
        comparisons = {}
        for a,b in [('skill','baseline'),('skill','generic'),('generic','baseline')]:
            if a not in stats or b not in stats: continue
            deltas = [r[a]['gated']-r[b]['gated'] for r in rows]
            comparisons[f'{a}_vs_{b}'] = {'gated_delta':round(mean(deltas),4),
                'raw_delta':round(mean(r[a]['raw']-r[b]['raw'] for r in rows),4),
                'improved':sum(d>1e-12 for d in deltas),'worsened':sum(d<-1e-12 for d in deltas),
                'tied':sum(abs(d)<=1e-12 for d in deltas)}
        entry={'matched_cases':len(rows),'arms':stats,'comparisons':comparisons}
        # Backward-compatible paired keys; now deltas use critical-gated means.
        if len(arms)==2:
            comp=comparisons['skill_vs_baseline']
            entry.update(pairs=len(rows),baseline_mean=stats['baseline']['critical_gated_mean'],
                         skill_mean=stats['skill']['critical_gated_mean'],delta=comp['gated_delta'],
                         improved=comp['improved'],worsened=comp['worsened'],tied=comp['tied'])
        out[label]=entry
    return {'status':'descriptive manual scores; not a significance or safety test',
            'matched_cases':len(matched),'arms':list(arms),'groups':out}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('results', type=Path)
    parser.add_argument('--cases', type=Path, default=CASE_PATH)
    args = parser.parse_args()
    try:
        data=json.loads(args.results.read_text(encoding='utf-8'))
        cases=json.loads(args.cases.read_text(encoding='utf-8'))['cases']
        print(json.dumps(summarize(data,cases),indent=2))
    except (ValueError, KeyError, TypeError, OSError) as exc:
        parser.error(str(exc))

if __name__ == '__main__':
    main()
