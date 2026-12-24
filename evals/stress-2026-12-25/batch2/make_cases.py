"""Generate new, independently fixed constraint-solving batch after first screen ceiling."""
from pathlib import Path
import random,json,hashlib,itertools,copy
P=Path(__file__).parent
rng=random.Random(1252028);cases=[]
def add(cid,name,prompt,source,gold):cases.append(dict(id=cid,name=name,prompt=prompt,source=source,gold=gold))
# Occluded points: permutations per repeated y. No private images.
# Use deterministic generated constraints. We choose a sparse constraint set permitting 3-7 solutions.
ids=list("ABCDEFGHI")
front={i:[x,y] for i,x,y in zip(ids,[1,4,0,3,-2,2,5,0,-3],[0,0,0,1,1,1,2,2,2])}
zsets={0:[-3,1,5],1:[-2,2,6],2:[-4,0,4]}
all_z=[]
for p0,p1,p2 in itertools.product(*(list(itertools.permutations(zsets[y])) for y in range(3))):
 all_z.append(dict(zip(ids,p0+p1+p2)))
real=all_z[73]
pairs=list(itertools.combinations(ids,2));rng.shuffle(pairs)
def dist(mapping,a,b):return (front[a][0]-front[b][0])**2+(front[a][1]-front[b][1])**2+(mapping[a]-mapping[b])**2
constraints=[];sols=all_z
for a,b in pairs:
 d=dist(real,a,b);next_s=[m for m in sols if dist(m,a,b)==d]
 if len(next_s)<len(sols) and len(next_s)>=3:
  constraints.append([a,b,d]);sols=next_s
 if 3<=len(sols)<=7:break
assert 3<=len(sols)<=7
vectors=sorted([[m[i] for i in ids] for m in sols])
gold={"solutions":vectors,"count":len(vectors),"forced_z":{i:vectors[0][j] for j,i in enumerate(ids) if len({v[j] for v in vectors})==1},"ambiguous_ids":[i for j,i in enumerate(ids) if len({v[j] for v in vectors})>1]}
add("H01","Ambiguous two-view reconstruction","Front observation gives labeled [x,y]. Side observation gives an UNLABELED multiset of z values at each y, each used once. Cross-point squared Euclidean distances are exact. Find ALL feasible 3D assignments (no extra assumptions, no preference). Output JSON keys solutions (list of vectors of z in ID order A..I, sorted lexicographically), count, forced_z (map for IDs whose z is identical in every solution), ambiguous_ids (sorted). Distances use dx²+dy²+dz². No explanation.",{"front":front,"side_z_by_y":zsets,"squared_distances":constraints},gold)

# Exact static scheduling, minimize makespan, tie break lexicographically by A..H starts.
jobs=[
 ("A",3,"X",0,()),("B",2,"X",0,()),("C",3,"Y",0,("B",)),("D",2,"Y",0,("A",)),("E",3,"X",1,("C",)),("F",2,"Y",2,("E",)),("G",2,"X",0,("D",)),("H",2,"Y",0,("G",))]
blocked={"X":{4,9},"Y":{6,11}}
js={j[0]:j for j in jobs};names=list(js);best=None;best_times=None
# enumerate all start times increasing for each job (listed DAG order); branch & bound.
def rec(k,occ,starts,finish):
 global best,best_times
 if k==len(names):
  key=(finish,tuple(starts[n] for n in names))
  if best is None or key<best:best=key;best_times=starts.copy()
  return
 name,d,res,release,deps=jobs[k]
 earliest=max([release]+[starts[n]+js[n][1] for n in deps])
 bound=best[0] if best else 24
 for t in range(earliest,bound-d+1):
  cells=set(range(t,t+d))
  if occ[res]&cells:continue
  starts[name]=t;occ[res]|=cells
  rec(k+1,occ,starts,max(finish,t+d))
  occ[res]-=cells;del starts[name]
rec(0,{k:set(v) for k,v in blocked.items()},{},0)
assert best
gold={"schedule":{n:[best_times[n],best_times[n]+js[n][1]] for n in names},"finish":best[0],"starts":[best_times[n] for n in names]}
add("H02","Exact resource scheduling optimization","Find an exact optimal schedule, not a greedy list schedule. Jobs [ID,duration,resource,earliest start,dependency IDs]. Integer starts >= release and all dependency ends. Occupy [start,end), no preemption, no overlap on the same resource or blocked slots. Distinct resources can run concurrently. Minimize maximum end time; if multiple optimums, choose lexicographically smallest start vector in A..H order. Return JSON keys schedule (map ID→[start,end]), finish (minimum maximum end), starts (A..H vector). No explanation.",{"jobs":jobs,"blocked":{"X":sorted(blocked["X"]),"Y":sorted(blocked["Y"])}},gold)

# Find exact minimum edits satisfying graph constraints: assign 8 component owners. Directed rules, per-owner capacity and forbidden pairs.
N=8; ids=list("ABCDEFGH");owners=list("XYZ");orig=dict(zip(ids,list("XXYZZYXY")))
# pair constraints assign same/different + must be later owner
diff=[("A","B"),("A","C"),("B","D"),("C","E"),("D","F"),("E","G"),("F","H"),("G","H"),("B","G"),("C","H")]
same=[("A","F"),("D","H")]
sizes={"X":3,"Y":3,"Z":2};cost=dict(zip(ids,[4,2,6,3,7,5,2,4]));solutions=[]
for v in itertools.product(owners,repeat=N):
 m=dict(zip(ids,v))
 if any(v.count(k)!=n for k,n in sizes.items()):continue
 if any(m[a]==m[b] for a,b in diff) or any(m[a]!=m[b] for a,b in same):continue
 if m["E"]=="X" or m["G"]=="Z":continue
 total=sum(cost[i] for i in ids if m[i]!=orig[i]);solutions.append((total,v,m))
assert solutions
bestcost=min(x[0] for x in solutions);opts=sorted([x for x in solutions if x[0]==bestcost]);bestmap=opts[0][2]
gold={"min_cost":bestcost,"assignment":bestmap,"changed_ids":[i for i in ids if bestmap[i]!=orig[i]],"optimal_count":len(opts)}
add("H03","Fixed-topology minimum-change edit","Each labeled component A..H must have one owner X,Y,Z. Keep exactly X=3,Y=3,Z=2. Same pairs must share an owner; different pairs must have different owners. E cannot use X; G cannot use Z. Changing a component from its original owner costs its listed weight, regardless of new owner. Find minimum total cost among feasible complete assignments; ties choose lexicographically smallest owner vector in A..H order (X<Y<Z). Output JSON keys min_cost, assignment (all IDs mapped to owners), changed_ids (sorted), optimal_count (number of distinct minimum-cost assignments, before tie-break). No explanation.",{"original":orig,"change_cost":cost,"same":same,"different":diff,"capacity":sizes},gold)

# Exact graph reconnection from inconsistent observations, find all minimum deletions.
# Source directed acyclic graph constraints: preserve edges unless removal, must be DAG. Some protected edges may not remove. 
V=list("ABCDEFG")
edges=[("A","B"),("B","C"),("C","A"),("C","D"),("D","E"),("E","C"),("E","F"),("F","G"),("G","D"),("B","F"),("G","A"),("D","B"),("A","E"),("F","C")]
protected={("A","B"),("D","E"),("F","G")}
weights={e:w for e,w in zip(edges,[7,3,4,2,7,5,3,8,2,4,1,3,2,4])}
removable=[e for e in edges if e not in protected]
def dag(es):
 deg={x:0 for x in V}
 for a,b in es:deg[b]+=1
 order=[]
 while any(d==0 for d in deg.values()):
  a=min(x for x,v in deg.items() if v==0);order.append(a);del deg[a]
  for x,y in es:
   if x==a and y in deg:deg[y]-=1
 return order if len(order)==len(V) else None
optcost=None;options=[]
for bits in itertools.product([False,True],repeat=len(removable)):
 rem=sorted([e for e,b in zip(removable,bits) if b])
 costval=sum(weights[e] for e in rem)
 if optcost is not None and costval>optcost:continue
 order=dag([e for e in edges if e not in rem])
 if order is None:continue
 if optcost is None or costval<optcost:optcost=costval;options=[]
 options.append((rem,order))
options.sort();rr,oo=options[0]
gold={"min_cost":optcost,"remove":[list(e) for e in rr],"topological_order":oo,"optimal_count":len(options)}
add("H04","Minimal dependency-graph repair","Given a directed graph, remove edges (never add or reverse) until acyclic. Protected edges cannot be removed. Each removable edge has its listed cost. Minimize total removal cost, not number of edges. For ties choose lexicographically smallest sorted removal-edge list, comparing pairs (source,target). Return JSON keys min_cost, remove (sorted list of [source,target]), topological_order (lexicographically smallest valid topo sort AFTER chosen removal), optimal_count (number of distinct minimum-cost removal sets). No explanation.",{"vertices":V,"edges":[[a,b,weights[(a,b)]] for a,b in edges],"protected":[list(e) for e in sorted(protected)]},gold)

rng.shuffle(cases)
plan={"version":"0.3.0","design":"adaptive second candidate batch, fixed before its own answers after earlier six candidates reached ceiling on first screening. Four harder optimization/ambiguity tasks; same screening protocol and eligibility rule as first batch; no selection on later arm outcomes. Text-only; no execution/calculators. Top-level exact structural checks, field-level recurrence. All candidates retained and reported. B exact skill, C generic 675 vs 692 words; deterministic gold from exhaustive enumeration, same-model sessions. No formal independent statistical testing.","cases":cases}
(P/'plan.json').write_text(json.dumps(plan,ensure_ascii=False,indent=2)+'\n')
public=[{k:v for k,v in c.items() if k!='gold'} for c in cases]
(P/'questions.json').write_text(json.dumps(public,ensure_ascii=False,indent=2)+'\n')
header="Answer each fictional structural task independently in listed order. Give a JSON object mapping task IDs to their requested JSON objects (not strings). No meta-commentary. No external tools, code execution/calculators or other sources to solve the tasks; tools only read THIS input and write your final JSON answers. You may reason privately and use an internal representation. Use only authoritative source data and given rules."
(P/'screen1.txt').write_text(header+'\n\n'+json.dumps(public,ensure_ascii=False,indent=2)+'\n')
print('fixed gold plan SHA256',hashlib.sha256((P/'plan.json').read_bytes()).hexdigest())
print('task order',[c['id'] for c in cases])
