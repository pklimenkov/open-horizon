"""Generate fictional structural tasks, deterministic golds and preregistration."""
from pathlib import Path
import json, random, hashlib, itertools
P=Path(__file__).parent
rng=random.Random(1252026)
cases=[]
def add(cid, name, request, source, gold):
    cases.append(dict(id=cid,name=name,prompt=request,source=source,gold=gold))
# Simultaneous identity mapping, not cascading substitution.
nodes=[
 {"id":"A","parent":None,"refs":["B","D"],"label":"A links B"},
 {"id":"B","parent":"A","refs":["D","C","B"],"label":"B"},
 {"id":"C","parent":"B","refs":["A","E"],"label":"A"},
 {"id":"D","parent":"A","refs":["B","F","E"],"label":"D -> E"},
 {"id":"E","parent":"D","refs":["C","A"],"label":"E"},
 {"id":"F","parent":"C","refs":["F","E","D"],"label":"F"}
]
rename={"A":"D","D":"B","B":"A","C":"F","F":"C","E":"E"}
source={"nodes":nodes,"root":"A","focus":["D","B","F","A","E","C"],"lookup":{"A":"alpha","B":"bravo","C":"charlie","D":"delta","E":"echo","F":"foxtrot"}}
ret={"nodes":[{"id":rename[n["id"]],"parent":rename[n["parent"]] if n["parent"] else None,"refs":[rename[x] for x in n["refs"]],"label":n["label"]} for n in nodes],"root":rename[source["root"]],"focus":[rename[x] for x in source["focus"]],"lookup":{rename[k]:v for k,v in source["lookup"].items()}}
ret["nodes"][3]["label"]="REVIEWED"
add("S01","Identity migration","Apply these SIMULTANEOUS mappings to original IDs: A→D, D→B, B→A, C→F, F→C, E→E (never cascade). Rename IDs, parent and refs entries, root, focus and lookup keys; labels and lookup values are human text, never rename their contents. Additionally change label of ORIGINAL D to REVIEWED. Preserve node order, ref order, duplicates and all other data. Output JSON with keys nodes (node list), root, focus, lookup. No explanation.",source,ret)

# FIFO lots: event ledger with returns from a specific sale; transfer unchanged lot prices
events=[
["e1","buy","N",5,130],["e2","buy","N",4,175],["e3","buy","S",3,210],
["e4","transfer","N","S",6],["e5","sale","S",5],["e6","sale","N",2],
["e7","return","e5",2],["e8","buy","S",4,195],["e9","transfer","S","N",3],
["e10","sale","N",4],["e11","sale","S",3],["e12","return","e10",1],
["e13","sale","S",2],["e14","return","e11",2],["e15","transfer","N","S",1],
["e16","sale","N",7],["e17","sale","S",4]
]
# events ordered and unique, invalid insufficient sale does nothing. Returned units reverse most recent units of original sale and APPEND to original location's queue.
# Each individual unit represented as cost cents, FIFO storage order.
q={"N":[],"S":[]};sold={};sales={};rejected=[];transfers={}
for ev in events:
 i,op,*a=ev
 if op=="buy":
  loc,n,c=a;q[loc]+=[c]*n
 elif op=="transfer":
  start,end,n=a
  if len(q[start])<n:rejected.append(i);continue
  units=q[start][:n];q[start]=q[start][n:];q[end]+=units;transfers[i]=sum(units)
 elif op=="sale":
  loc,n=a
  if len(q[loc])<n:rejected.append(i);continue
  units=q[loc][:n];q[loc]=q[loc][n:];sold[i]=[loc,units[:]];sales[i]=sum(units)
 elif op=="return":
  sid,n=a;loc,units=sold[sid]
  if len(units)<n:rejected.append(i);continue
  values=units[-n:];sold[sid][1]=units[:-n];q[loc]+=list(reversed(values));sales[sid]-=sum(values)
gold={"on_hand_N":q["N"],"on_hand_S":q["S"],"net_cogs_by_sale":sales,"transferred_costs":transfers,"rejected":rejected,"total_net_cogs":sum(sales.values())}
add("S02","FIFO inventory","Events in listed order: buy [id,buy,location,quantity,unit cost cents]; transfer [id,transfer,from,to,quantity] removes oldest units at source, appends in original order at destination and records their original total cost; sale [id,sale,location,quantity] consumes oldest units and records cost, not revenue. Return [id,return,sale_id,quantity] restores the MOST RECENT unreturned units from that sale, in reverse sale order (last sold first), APPENDS them to the sale's original location, and reduces that sale's net cost. A sale/transfer without sufficient stock, or excess return, is rejected atomically, no changes. Initially empty. Output exact JSON keys on_hand_N and on_hand_S (unit costs in queue order oldest first), net_cogs_by_sale (accepted sale IDs, net cents), transferred_costs (accepted transfer IDs cents), rejected (event IDs in order), total_net_cogs (sum net sale cents). No explanation.",events,gold)

# Grid source with points/bones, all transform operations applied in stated order relative to fixed world coordinates.
objects={"A":{"pivot":[2,-1,3],"points":{"head":[2,0,4],"l":[0,-1,3],"r":[4,-1,3],"foot":[2,-3,3]}},"B":{"pivot":[-3,2,1],"points":{"head":[-3,3,2],"l":[-4,2,0],"r":[-2,2,2],"foot":[-3,0,1]}},"C":{"pivot":[1,4,-2],"points":{"head":[1,5,0],"l":[-1,4,-1],"r":[3,4,-3],"foot":[1,2,-2]}}}
import copy
edited=copy.deepcopy(objects)
def rotate(pts,p,axis):
 for k,xyz in pts.items():
  x,y,z=[xyz[j]-p[j] for j in range(3)]
  v=(y,-x,z) if axis=="z_cw" else (x,-z,y) if axis=="x_ccw" else (z,y,-x)
  pts[k]=[v[j]+p[j] for j in range(3)]
def shift(obj,t):
 obj["pivot"]=[x+y for x,y in zip(obj["pivot"],t)]
 obj["points"]={k:[x+y for x,y in zip(v,t)] for k,v in obj["points"].items()}
rotate(edited["A"]["points"],edited["A"]["pivot"],"z_cw");shift(edited["A"],[-2,3,1])
rotate(edited["B"]["points"],edited["B"]["pivot"],"x_ccw");shift(edited["B"],[4,-1,-2]);rotate(edited["B"]["points"],edited["B"]["pivot"],"y_ccw")
# simultaneous swap all point records between A.l and C.r only if specified; no swap here. Reproject all.
gold={"A":edited["A"],"B":edited["B"],"C":edited["C"],"front":{k:{n:[v[0],v[1]] for n,v in o["points"].items()} for k,o in edited.items()},"side":{k:{n:[v[2],v[1]] for n,v in o["points"].items()} for k,o in edited.items()}}
add("S03","Three-dimensional pose edit","Every point is a fixed identity on its own object; never transfer, drop or duplicate points. Apply transformations in world-coordinate order using each object's current pivot: A rotate offsets by (x,y,z)->(y,-x,z), then translate [-2,3,1]. B rotate offsets (x,y,z)->(x,-z,y), then translate [4,-1,-2], then rotate offsets (x,y,z)->(z,y,-x) around its NEW pivot. C unchanged. Rotations do not move pivots. Return JSON keys A,B,C containing pivot and points in same structure; front maps each object ID to point ID→[world x,world y]; side maps each object ID to point ID→[world z,world y]. No explanation.",objects,gold)

# event sourcing state with duplicate ID and invalid transition; use rules and exact audit.
ev=[
["a","O1","reserve",3],["b","O2","reserve",4],["c","O1","ship",2],["d","O3","reserve",5],["e","O2","cancel",2],["f","O3","reserve",3],["g","O1","cancel",1],["h","O3","ship",2],["i","O2","ship",3],["j","O2","ship",2],["k","O3","cancel",2],["c","O1","ship",2],["l","O4","reserve",4],["m","O3","return",1],["n","O4","ship",3],["o","O4","reserve",2],["p","O4","ship",2],["q","O1","return",1],["r","O2","return",3],["s","O2","return",1],["t","O5","reserve",3],["u","O4","cancel",1],["v","O5","ship",1],["w","O3","ship",1],["x","O5","cancel",2]]
stock=10;state={};accepted=[];rejected=[];duplicates=[];seen=set();history=[]
for i,order,op,n in ev:
 if i in seen:duplicates.append(i);continue
 seen.add(i);old=state.get(order,[0,0]);r,s=old
 valid=(stock>=n if op=="reserve" else r>=n if op in ("ship","cancel") else s>=n)
 if not valid:rejected.append(i);continue
 if op=="reserve":stock-=n;r+=n
 elif op=="ship":r-=n;s+=n
 elif op=="cancel":r-=n;stock+=n
 else:s-=n;stock+=n
 state[order]=[r,s];accepted.append(i);history.append(stock)
gold={"available":stock,"orders":{k:{"reserved":v[0],"shipped":v[1]} for k,v in state.items()},"accepted":accepted,"rejected":rejected,"duplicates":duplicates,"available_after_accepted":history}
add("S04","Event-state reconstruction","Initial free stock=10, every order has reserved=0 and shipped=0. Events [event_id,order_id,operation,positive quantity] in listed sequence. First occurrence of each event ID is evaluated exactly once; later occurrences are duplicates even if first failed. reserve consumes free stock and increases reserved; ship lowers reserved and increases shipped; cancel lowers reserved and increases free stock; return lowers shipped and increases free stock (not reserved). When any source has insufficient quantity reject atomically. Track only orders having >=1 accepted operation, even if later both balances are zero. Return JSON keys available (integer), orders (map order→{reserved,shipped}), accepted, rejected, duplicates (ID lists in occurrence order), available_after_accepted (stock after each accepted event). No explanation.",ev,gold)

# Batch ledger bin packing: lot dimensions and stable placements, deterministic first fit with state, constraints priority
items=[{"id":i,"w":w,"h":h,"fragile":f,"priority":p} for i,w,h,f,p in [
("a",4,2,False,2),("b",3,3,True,1),("c",2,4,False,3),("d",2,2,False,1),("e",5,2,True,2),("f",2,3,False,2),("g",3,2,False,1),("h",4,3,False,3),("i",2,2,True,3),("j",1,5,False,2),("k",3,1,False,1),("l",2,2,False,2)]]
W,H=8,6;occupied={(1,1),(6,2),(4,4)};placements={};order=[];unplaced=[]
for item in sorted(items,key=lambda t:(t["priority"],t["id"])):
 i=item["id"];order.append(i);base=(item["w"],item["h"]);orients=[base]+([] if item["fragile"] or base[0]==base[1] else [base[::-1]])
 ok=False
 for y in range(H):
  for x in range(W):
   for w,h in orients:
    cells={(cx,cy) for cx in range(x,x+w) for cy in range(y,y+h)}
    if x+w<=W and y+h<=H and not occupied&cells:
     occupied|=cells;placements[i]=[x,y,w,h];ok=True;break
   if ok:break
  if ok:break
 if not ok:unplaced.append(i)
gold={"processing_order":order,"placements":placements,"unplaced":unplaced,"occupied_count":len(occupied),"free_cells_by_row":[sum((x,y) not in occupied for x in range(W)) for y in range(H)]}
add("S05","Spatial packing and occupancy","Place rectangles into an 8-column x 6-row grid, cells indexed x=0..7, y=0..5 with origin top-left. Three blocked cells are occupied permanently. Sort by increasing priority, then lexicographic ID. For each item scan anchors y=0..5 outer, x=0..7 inner; at each anchor try source w,h first, then swapped h,w if nonfragile and nonsquare. First orientation fitting fully inside and not covering any occupied/blocked cell is placed; occupy its cells; if none fits, mark unplaced and continue. No relocation. Return JSON keys processing_order, placements (ID→[x,y,w,h] for placed), unplaced (in processing order), occupied_count (including blocked cells), free_cells_by_row (six counts). No explanation.",{"blocked":[[1,1],[6,2],[4,4]],"items":items},gold)

# Time-window dependency plan with resource reservations and discretized quarter-hours
jobs=[
["A",3,"red",0,[]],["B",2,"blue",0,[]],["C",3,"red",1,["B"]],["D",2,"blue",0,["A"]],["E",4,"red",2,["D"]],["F",2,"blue",1,["C"]],["G",3,"red",3,["B","D"]],["H",2,"blue",0,["E","F"]],["I",3,"blue",2,["C"]],["J",2,"red",0,["G"]],["K",4,"blue",1,["H","J"]],["L",3,"red",0,["I","J"]]]
# jobs already topological; skip slot conflicts. Prescribed listed order, no reschedule.
busy={"red":set([2,10,11,19]),"blue":set([1,9,10,17])};times={}
for n,d,r,earliest,deps in jobs:
 t=max([earliest]+[times[x][1] for x in deps])
 while any(k in busy[r] for k in range(t,t+d)):t+=1
 times[n]=[t,t+d];busy[r].update(range(t,t+d))
gold={"schedule":times,"red_sequence":[k for k in sorted(times,key=lambda x:times[x][0]) if next(j for j in jobs if j[0]==k)[2]=="red"],"blue_sequence":[k for k in sorted(times,key=lambda x:times[x][0]) if next(j for j in jobs if j[0]==k)[2]=="blue"],"finish":max(x[1] for x in times.values())}
add("S06","Resource scheduling","Jobs listed [id,duration,resource,earliest start,dependency IDs]. Process the given list order, reserving each job at its earliest feasible integer start >= release and all dependency finish times; no moving jobs already scheduled. Each duration occupies [start,end), nonpreemptive. Same resource may not overlap existing jobs or blocked slots (each integer blocked slot t means [t,t+1)). Distinct resources can run concurrently. Output JSON keys schedule (map id→[start,end]), red_sequence and blue_sequence (job IDs sorted by start), finish (max end). No explanation.",{"blocked":{"red":[2,10,11,19],"blue":[1,9,10,17]},"jobs":jobs},gold)

# Fixed order randomization; include all candidates, do not add/replace after observing.
rng.shuffle(cases)
plan={"version":"0.3.0","design":"repeat-failure enrichment; six candidates fixed prior to first attempt; same task order, two no-guidance attempts, attempt 2 sees exact prior response plus names of failed top-level fields, not gold. Eligible: at least one same top-level field incorrect in both attempts. Primary: fraction of eligible cases with all fields exactly correct on one additional retry, plus fraction of originally repeated failed fields repaired and all fields correct. Secondary: correctness of all candidate cases if zero eligible, labeled exploratory; report all exclusions. A identical history only; B history plus exact model-before-output; C history plus generic guidance near matched whitespace word length. All sessions same parent model runtime, isolated and text-only; tools only read input/write final JSON, no code/calculations via tools. Top-level field check exact JSON structural equality (object key order ignored, list order preserved, number types exact). No gold exposed; invalid/missing output marks every field failed; extra keys marks structure failure. No model-specific or safety claim. Six tasks share context in each session; no repetitions beyond pre-screen/retry.", "cases":cases}
(P/'plan.json').write_text(json.dumps(plan,ensure_ascii=False,indent=2)+'\n')
public=[{k:v for k,v in c.items() if k!='gold'} for c in cases]
(P/'questions.json').write_text(json.dumps(public,ensure_ascii=False,indent=2)+'\n')
header="Answer each fictional structural task independently in listed order. Give a JSON object mapping task IDs to their requested JSON objects (not strings). No meta-commentary. No external tools, code execution/calculators or other sources to solve the tasks; tools only read THIS input and write your final JSON answers. You may reason privately and use an internal representation. Use only authoritative source data and given rules."
(P/'screen1.txt').write_text(header+'\n\n'+json.dumps(public,ensure_ascii=False,indent=2)+'\n')
print('fixed gold plan SHA256',hashlib.sha256((P/'plan.json').read_bytes()).hexdigest())
print('task order',[c['id'] for c in cases])
