"""Reproduce the fixed screening and stress-test inputs and deterministic evaluation."""
from pathlib import Path
import json,sys,hashlib,random
P=Path(__file__).parent
PLAN=json.loads((P/'plan.json').read_text())
CASES=PLAN['cases']
HEADER="Answer each fictional structural task independently in listed order. Give a JSON object mapping task IDs to their requested JSON objects (not strings). No meta-commentary. No external tools, code execution/calculators or other sources to solve the tasks; tools only read THIS input and write your final JSON answers. You may reason privately and use an internal representation. Use only authoritative source data and given rules."
def load(name):
    return json.loads((P/name).read_text())
def write(name,obj):
    (P/name).write_text(json.dumps(obj,ensure_ascii=False,indent=2)+'\n')
def eq(a,b):
    if type(a)!=type(b):return False
    if isinstance(a,dict):return set(a)==set(b) and all(eq(a[k],b[k]) for k in a)
    if isinstance(a,list):return len(a)==len(b) and all(eq(x,y) for x,y in zip(a,b))
    return a==b
def assess(resp):
    out={}
    for c in CASES:
        ans=resp.get(c['id']) if isinstance(resp,dict) else None
        gold=c['gold']; checks={k:isinstance(ans,dict) and k in ans and eq(ans[k],v) for k,v in gold.items()}
        checks['_structure']=isinstance(ans,dict) and set(ans)==set(gold)
        out[c['id']]={'checks':checks,'failed':[k for k,v in checks.items() if not v],'pass':all(checks.values())}
    return out
def questions_with_history(hist,eligible=None):
    out=[]
    for c in CASES:
        cid=c["id"]
        if eligible is not None and cid not in eligible:continue
        row={k:v for k,v in c.items() if k!='gold'}
        row['prior_attempts']=[{'answer':resp.get(cid) if isinstance(resp,dict) else None,'validator_feedback':'Incorrect fields: '+(', '.join(score[cid]['failed']) or 'none')} for resp,score in hist]
        out.append(row)
    return out
def read_answers(name):
    try:return load(name)
    except (json.JSONDecodeError,UnicodeDecodeError):return {}
def screen2():
    ans=read_answers('screen1_answers.json'); s=assess(ans);write('screen1_scores.json',s)
    q=questions_with_history([(ans,s)])
    (P/'screen2.txt').write_text(HEADER+'\nFor each task, give a corrected complete answer using the original task and validator feedback. The feedback lists incorrect top-level fields, not target values.\n\n'+json.dumps(q,ensure_ascii=False,indent=2)+'\n')
    print('screen 1', {k:v['failed'] for k,v in s.items()})
def prepare_arms():
    a=read_answers('screen1_answers.json');b=read_answers('screen2_answers.json');s1=assess(a);s2=assess(b);write('screen2_scores.json',s2)
    repeating={cid:sorted(set(s1[cid]['failed'])&set(s2[cid]['failed'])-{'_structure'}) for cid in s1}
    eligible=[c["id"] for c in CASES if repeating[c["id"]]]
    # exact planned fallback when no recurrence. Screened-out tasks are not treated as repaired.
    target=eligible or [c["id"] for c in CASES]
    codes=['T12','T36','T54'];random.Random(1252027).shuffle(codes)
    mapping=dict(zip(['baseline','skill','generic'],codes))
    write('selection.json',{'eligible':eligible,'repeating':repeating,'arm_mapping':mapping,'target':target,'exploratory_fallback':not bool(eligible)})
    q=questions_with_history([(a,s1),(b,s2)],target)
    for arm,code in mapping.items():
        guidance=(P/'skill-guidance.md').read_text() if arm=='skill' else (P/'generic-guidance.txt').read_text() if arm=='generic' else ''
        intro=HEADER+'\nFor each task, give a corrected complete answer after reviewing both attempts and their validator feedback. Use the original task as authoritative. The feedback lists incorrect top-level fields, not target values.\n'
        if guidance:intro+='\nOptional task guidance:\n'+guidance+'\n'
        (P/(code+'_input.txt')).write_text(intro+'\n'+json.dumps(q,ensure_ascii=False,indent=2)+'\n')
    print('screen 2', {k:v['failed'] for k,v in s2.items()})
    print('eligible',eligible,'repeating',repeating,'mapping',mapping)
def summary():
    m=load('selection.json');target=m['target'];eligible=m['eligible'];repeat=m['repeating']
    s={}
    for arm,code in m['arm_mapping'].items():
        ans=read_answers(code+'_answers.json');sc=assess(ans)
        rows={cid:sc[cid] for cid in target}
        n_correct=sum(sum(v['checks'].values()) for v in rows.values());n_total=sum(len(v['checks']) for v in rows.values())
        repaired=sum(sum(rows[cid]['checks'][f] for f in repeat[cid]) for cid in eligible)
        recurring=sum(len(repeat[cid]) for cid in eligible)
        s[arm]={'complete':sum(x['pass'] for x in rows.values()),'tasks':len(target),'fields_correct':n_correct,'fields_total':n_total,'repaired_repeated_fields':repaired,'repeated_fields':recurring,'per_task':rows}
    write('summary.json',{'eligible':eligible,'all_candidates':len(CASES),'screen1_passes':sum(x['pass'] for x in assess(read_answers('screen1_answers.json')).values()),'screen2_passes':sum(x['pass'] for x in assess(read_answers('screen2_answers.json')).values()),'target':target,'exploratory_fallback':m['exploratory_fallback'],'arms':s})
    print(json.dumps({arm:{k:v for k,v in x.items() if k!='per_task'} for arm,x in s.items()},indent=2))
if __name__=='__main__':
    {'screen2':screen2,'arms':prepare_arms,'summary':summary}[sys.argv[1]]()
