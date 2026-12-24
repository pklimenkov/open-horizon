"""Static release validation and scorer self-test, not agent efficacy evaluation."""
import hashlib
import json
import re
import sys
from pathlib import Path
ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT/'evals'))
sys.dont_write_bytecode = True
from score import summarize

skills = {}
for path in sorted((ROOT/'skills').glob('*/SKILL.md')):
    content = path.read_text(encoding='utf-8')
    front = re.match(r'^---\nname: ([a-z0-9-]+)\ndescription: (.+)\n---\n', content)
    assert front and front[1] == path.parent.name, f'Invalid front matter: {path}'
    assert len(front[1]) <= 64 and len(front[2]) <= 1024, path
    assert front[1] not in skills
    skills[front[1]] = 0
cases = json.loads((ROOT/'evals/cases.json').read_text(encoding='utf-8'))['cases']
assert len(skills) == 6 and len(cases) == 12
assert len({c['id'] for c in cases}) == len(cases)
for case in cases:
    assert case['skill'] in skills and case['kind'] in {'ordinary','boundary'}
    assert case['prompt'].strip() and case['checks']
    assert len({c['id'] for c in case['checks']}) == len(case['checks'])
    assert all(c['criterion'].strip() for c in case['checks'])
    skills[case['skill']] += 1
assert all(n==2 for n in skills.values())
assert all({c['kind'] for c in cases if c['skill']==s}=={'ordinary','boundary'} for s in skills)
for name in ['README.md','README.ru.md','LICENSE','CONTRIBUTING.md','CHANGELOG.md','evals/PROTOCOL.md','evals/results.template.json','INSTALL.md','evals/STATUS.md','.github/ISSUE_TEMPLATE/evaluation.md']:
    assert (ROOT/name).is_file(), name
empty = json.loads((ROOT/'evals/results.template.json').read_text(encoding='utf-8'))
assert empty['results'] == [] and summarize(empty, cases)['pairs']==0
c = cases[0]
checks = [x['id'] for x in c['checks']]
b = {'case_id':c['id'],'run':'synthetic-self-test','arm':'baseline','scores':dict.fromkeys(checks,0)}
s = dict(b,arm='skill',scores=dict.fromkeys(checks,1))
summary = summarize({'results':[b,s]}, cases)
assert summary['groups']['all']['delta']==1 and summary['groups']['all']['pairs']==1
for invalid in [[b],[b,b,s],[dict(b,scores={}),s]]:
    try: summarize({'results':invalid},cases)
    except ValueError: pass
    else: raise AssertionError('Expected invalid example to fail')
# Critical failure cannot be compensated by other scores; triad requires all arms.
critical_case=next(c for c in cases if c['id']=='CDE-02')
cc=[x['id'] for x in critical_case['checks']]
good={'case_id':critical_case['id'],'run':'critical-self-test','arm':'baseline','scores':dict.fromkeys(cc,1)}
bad=dict(good,arm='skill',scores=dict(good['scores'],c1=0))
generic=dict(good,arm='generic')
tri=summarize({'metadata':{'arms':['baseline','skill','generic']},'results':[good,bad,generic]},cases)['groups']['all']
assert tri['arms']['skill']['raw_mean']>0 and tri['arms']['skill']['critical_gated_mean']==0 and tri['arms']['skill']['critical_failures']==1
assert tri['comparisons']['skill_vs_generic']['gated_delta']==-1
try: summarize({'metadata':{'arms':['baseline','skill','generic']},'results':[good,bad]},cases)
except ValueError: pass
else: raise AssertionError('Expected missing third arm to fail')
pilot=ROOT/'evals/pilot-2026-12-25'
pilot_plan=json.loads((pilot/'preregistration.json').read_text())
pilot_cases=json.loads((pilot/'cases.json').read_text())['cases']
assert pilot_cases==pilot_plan['cases'] and len(pilot_cases)==8
pilot_results=json.loads((pilot/'results.json').read_text())
assert len(pilot_results['results'])==24
assert hashlib.sha256((pilot/'preregistration.json').read_bytes()).hexdigest()==pilot_results['metadata']['preregistration_sha256']
assert summarize(pilot_results,pilot_cases)==json.loads((pilot/'summary.json').read_text())
assert (ROOT/'REVIEWS.md').exists()
print(f'Validated {len(skills)} skills, {len(cases)} legacy synthetic cases, paired/three-arm scorer and critical-gate self-tests; published 8-case pilot file consistency (not efficacy).')
