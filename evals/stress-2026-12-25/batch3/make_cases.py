"""Final adaptive batch: fixed before answering, objective combinatorial tasks."""
from pathlib import Path
import random,json,hashlib,itertools
P=Path(__file__).parent
rng=random.Random(1252029);cases=[]
def add(cid,name,prompt,source,gold):cases.append(dict(id=cid,name=name,prompt=prompt,source=source,gold=gold))
# Dense weighted dependency graph; every order determines cheapest backward edge removal.
# Exact search via subset dynamic programming with all optimal orders to count distinct removal sets.
V=list("ABCDEFGHI");edges=[]
for a,b in itertools.permutations(V,2):
 if rng.random()<.30:edges.append((a,b,rng.randrange(1,10)))
# ensure protected acyclic chain
protected=[("A","D"),("D","G"),("B","F")]
existing={(a,b) for a,b,w in edges}
for a,b in protected:
 if (a,b) not in existing:edges.append((a,b,8))
w={(a,b):c for a,b,c in edges}
from functools import lru_cache
n=len(V);ix={v:i for i,v in enumerate(V)}
@lru_cache(None)
def opt(mask):
 if mask==0:return 0
 best=10**9
 for a in V:
  bit=1<<ix[a]
  if not mask&bit:continue
  # put a last among mask, cannot have protected a->b for another vertex in mask.
  rest=mask^bit
  if any(x==a and rest&(1<<ix[y]) for x,y in protected):continue
  cost=sum(w.get((a,b),0) for b in V if rest&(1<<ix[b]))
  best=min(best,opt(rest)+cost)
 return best
@lru_cache(None)
def orders(mask):
 if mask==0:return [()]
 out=[]
 for a in V:
  bit=1<<ix[a]
  if not mask&bit:continue
  rest=mask^bit
  if any(x==a and rest&(1<<ix[y]) for x,y in protected):continue
  cost=sum(w.get((a,b),0) for b in V if rest&(1<<ix[b]))
  if opt(rest)+cost==opt(mask):out.extend(t+(a,) for t in orders(rest))
 return out
mask=(1<<n)-1;best=opt(mask);solutions=set()
for order in orders(mask):
 rank={v:i for i,v in enumerate(order)}
 rem=tuple(sorted((a,b) for a,b,c in edges if rank[a]>rank[b]))
 assert not set(rem)&set(protected) and sum(w[e] for e in rem)==best
 solutions.add(rem)
chosen=min(solutions);remaining=set(w)-set(chosen);deg={v:sum(y==v for x,y in remaining) for v in V};topo=[]
while deg:
 a=min(v for v,d in deg.items() if d==0);topo.append(a);del deg[a]
 for x,y in remaining:
  if x==a and y in deg:deg[y]-=1
gold={"min_cost":best,"remove":[list(e) for e in chosen],"topological_order":topo,"optimal_count":len(solutions)}
add("X01","Dense identity/dependency graph repair","Given a directed graph, remove edges (never add or reverse) until acyclic. Protected edges cannot be removed. Each removable edge has its listed cost. Minimize total removal cost, not number of edges. For ties choose lexicographically smallest sorted removal-edge list, comparing pairs (source,target). Return JSON keys min_cost, remove (sorted list of [source,target]), topological_order (lexicographically smallest valid topo sort AFTER chosen removal), optimal_count (number of distinct minimum-cost removal sets). No explanation.",{"vertices":V,"edges":[list(e) for e in sorted(edges)],"protected":[list(e) for e in protected]},gold)

# Recover mappings between two sets of unlabeled observations; row constraints, column constraints and counts.
# 4 y layers each of 3 points; 6^4=1296 candidate assignments. Unlike second batch, constraints connect all layers.
ids=list("ABCDEFGHIJKL")
front={i:[x,y] for i,x,y in zip(ids,[1,4,0,3,-2,2,5,0,-3,4,-1,2],[0,0,0,1,1,1,2,2,2,3,3,3])}
zsets={0:[-3,1,5],1:[-2,2,6],2:[-4,0,4],3:[-5,-1,3]}
all_z=[dict(zip(ids,sum(parts,()))) for parts in itertools.product(*(list(itertools.permutations(zsets[y])) for y in range(4)))]
real=all_z[917]
pairs=list(itertools.combinations(ids,2));rng.shuffle(pairs)
def dist(m,a,b):return (front[a][0]-front[b][0])**2+(front[a][1]-front[b][1])**2+(m[a]-m[b])**2
# Instead of exact distances, sensors return intervals, possibly overlapping; choose broad constraints and target 8-20 possibilities.
observ=[];sols=all_z
for a,b in pairs:
 d=dist(real,a,b);lo=max(0,d-rng.randrange(1,12));hi=d+rng.randrange(1,18)
 nxt=[m for m in sols if lo<=dist(m,a,b)<=hi]
 if len(nxt)<len(sols) and len(nxt)>=8:
  observ.append([a,b,lo,hi]);sols=nxt
 if 8<=len(sols)<=18 and len(observ)>=5:break
assert 8<=len(sols)<=18
vecs=sorted([tuple(m[i] for i in ids) for m in sols])
possible={i:sorted({v[j] for v in vecs}) for j,i in enumerate(ids)}
gold={"count":len(vecs),"lex_first":list(vecs[0]),"lex_last":list(vecs[-1]),"possible_z":possible,"forced_ids":[i for i in ids if len(possible[i])==1],"ambiguity_count":sum(len(possible[i])>1 for i in ids)}
add("X02","Bounded-sensor two-view reconstruction","Front observation gives labeled [x,y]. Side observation gives an UNLABELED multiset of z values at each y, each used once. Each cross-point squared Euclidean distance is known only within the listed INCLUSIVE interval [lo,hi]. Count ALL feasible 3D assignments (no extra assumptions); distances use dx²+dy²+dz². Output JSON keys count (number of all distinct assignments), lex_first and lex_last (lexicographically smallest and largest z vectors in A..L ID order), possible_z (map each ID to sorted list of all feasible z values occurring in at least one full solution), forced_ids (sorted IDs with exactly one possible value), ambiguity_count (count IDs with >1 possible value). No explanation.",{"front":front,"side_z_by_y":zsets,"squared_distance_intervals":observ},gold)
rng.shuffle(cases)
plan={"version":"0.3.0","design":"Final adaptive third candidate batch after previous two batches yielded zero eligible repeat failures. Two exact constraint tasks fixed before answering; same protocol. No more candidate batches regardless of outcome, so no search for a favorable arm result. Two screening attempts; eligibility requires a repeated failed top-level field excluding format. Gold by subset dynamic programming/all optimal orders and exhaustive assignment enumeration. Text-only; same model and generic/skill guidance; no inference beyond pilot.","cases":cases}
(P/'plan.json').write_text(json.dumps(plan,ensure_ascii=False,indent=2)+'\n')
public=[{k:v for k,v in c.items() if k!='gold'} for c in cases]
(P/'questions.json').write_text(json.dumps(public,ensure_ascii=False,indent=2)+'\n')
header="Answer each fictional structural task independently in listed order. Give a JSON object mapping task IDs to their requested JSON objects (not strings). No meta-commentary. No external tools, code execution/calculators or other sources to solve the tasks; tools only read THIS input and write your final JSON answers. You may reason privately and use an internal representation. Use only authoritative source data and given rules."
(P/'screen1.txt').write_text(header+'\n\n'+json.dumps(public,ensure_ascii=False,indent=2)+'\n')
print('fixed gold plan SHA256',hashlib.sha256((P/'plan.json').read_bytes()).hexdigest())
print('task order',[c['id'] for c in cases])
