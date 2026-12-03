#!/usr/bin/env python3
import collections as C, csv, itertools as I, json, random, time
from pathlib import Path
OUT=Path(__file__).resolve().parent
A=3; DEPTHS=(2,3,4,6,8); SEEDS=(20261203,20261204); FAMILIES=200; BUDGET=328
# machine = (transition table, output table, initial state)
def reachable(m):
 d,y,s=m; order=[s]; seen={s}
 for q in order:
  for r in d[q]:
   if r not in seen: seen.add(r); order.append(r)
 return order

def base(rng):
 n=rng.randrange(4,9)
 return [((s+1)%n,rng.randrange(n),rng.randrange(n)) for s in range(n)],[tuple(rng.randrange(2) for _ in range(A)) for s in range(n)],0

def relabel(m,rng):
 d,y,s=m; n=len(d); p=list(range(n)); rng.shuffle(p); nd=[None]*n; ny=[None]*n
 for q in range(n): nd[p[q]]=tuple(p[r] for r in d[q]); ny[p[q]]=y[q]
 return nd,ny,p[s]

def clone(m,rng,k):
 # Redundant memory changes internal states, but preserves the base projection.
 d,y,s=m; nd=[]; ny=[]
 for q in range(len(d)):
  for j in range(k):
   nd.append(tuple(d[q][a]*k+((j+1)%k if a==0 else rng.randrange(k)) for a in range(A))); ny.append(y[q])
 return relabel((nd,ny,s*k),rng)

def delayed(m,pat,prefix_only):
 d,y,s=m; L=len(pat); k=L+1 if prefix_only else L; md=[]; my=[]
 for j in range(k):
  row=[]; bits=[]
  for a in range(A):
   if prefix_only:
    match=(j==L-1 and a==pat[j]); nxt=(j+1 if j<L and a==pat[j] else L)
   else:
    z=pat[:j]+(a,); match=(z==pat); nxt=max(t for t in range(L) if t==0 or z[-t:]==pat[:t])
   row.append(nxt); bits.append(int(match))
  md.append(row); my.append(bits)
 nd=[]; ny=[]
 for q in range(len(d)):
  for j in range(k):
   nd.append(tuple(d[q][a]*k+md[j][a] for a in range(A))); ny.append(tuple(y[q][a]^my[j][a] for a in range(A)))
 return nd,ny,s*k

def local(m,rng):
 d,y,s=m; ny=list(y); q=rng.randrange(len(d)); a=rng.randrange(A); z=list(ny[q]); z[a]^=1; ny[q]=tuple(z)
 return d,ny,s

def canonical(m):
 # Partition refinement and canonical BFS numbering of quotient.
 d,y,s=m; qs=reachable(m); c={q:0 for q in qs}; rounds=0
 while True:
  intern={}; new={}
  for q in qs:
   key=(y[q],tuple(c[r] for r in d[q])); new[q]=intern.setdefault(key,len(intern))
  rounds+=1
  if new==c: break
  c=new
 rep={v:q for q,v in c.items()}; start=c[s]; order=[start]; index={start:0}; code=[]
 for v in order:
  q=rep[v]; nxt=[]
  for r in d[q]:
   w=c[r]
   if w not in index: index[w]=len(order); order.append(w)
   nxt.append(index[w])
  code.append((y[q],tuple(nxt)))
 return tuple(code),rounds,len(qs)

def witness(m,n):
 # Independent verifier: shortest distinguishing word in the product graph.
 d,y,s=m; e,z,t=n; start=(s,t); todo=C.deque([(s,t,())]); seen={start}; checks=0
 while todo:
  q,r,w=todo.popleft()
  for a in range(A):
   checks+=1
   if y[q][a]!=z[r][a]: return w+(a,), checks
   p=(d[q][a],e[r][a])
   if p not in seen: seen.add(p); todo.append((*p,w+(a,)))
 return None, checks

def trace(m,w):
 d,y,q=m; out=[]
 for a in w: out.append(y[q][a]); q=d[q][a]
 return tuple(out)

def blackbox(m,n,words):
 # Only output comparisons along words; each word resets both machines.
 d,y,s=m; e,z,t=n; steps=0
 for w in words:
  q,r=s,t
  for a in w:
   steps+=1
   if y[q][a]!=z[r][a]: return True,steps
   q=d[q][a]; r=e[r][a]
 return False,steps

def debruijn(k,n):
 a=[0]*(k*n+1); seq=[]
 def visit(t,p):
  if t>n:
   if n%p==0: seq.extend(a[1:p+1])
  else:
   a[t]=a[t-p]; visit(t+1,p)
   for j in range(a[t-p]+1,k): a[t]=j; visit(t+1,t)
 visit(1,1); return seq
DB=debruijn(A,5); ALL3=list(I.product(range(A),repeat=3)); ALL4=list(I.product(range(A),repeat=4))
NAMES=('reset_exhaustive4','reset_random12','continuous_random','continuous_debruijn5','hybrid_reset3_debruijn5')
def schedules(rng):
 word=lambda n:tuple(rng.randrange(A) for _ in range(n))
 k=rng.randrange(len(DB)); cyc=DB[k:]+DB[:k]; db=tuple(cyc+cyc[:4]); assert len(db)==247 and len(set(tuple(db[j:j+5]) for j in range(243)))==243
 tests=dict(zip(NAMES,[ALL4+[word(4)],[word(12) for _ in range(27)]+[word(4)],[word(BUDGET)],[db+word(81)],ALL3+[db]]))
 assert all(sum(map(len,v))==BUDGET for v in tests.values()); return tests

def mkfamily(rng):
 m=base(rng); out=[('base',0,m),('clone',0,clone(m,rng,2)),('clone',0,clone(m,rng,3))]; probes=[]
 for L in DEPTHS:
  pat=tuple(rng.randrange(A) for _ in range(L))
  for typ,prefix in [('substring',False),('prefix',True)]:
   x=delayed(m,pat,prefix); idx=len(out); out.extend([(typ,L,relabel(x,rng)),(typ,L,clone(x,rng,2))]); probes.append((idx,pat))
 x=local(m,rng); idx=len(out); out.extend([('local',0,x),('local',0,clone(x,rng,2))]); probes.append((idx,None))
 return out,probes

def bits_for_table(n):
 w=max(1,(n-1).bit_length()); return 16+w+n*A*(w+1)

def summarize_probes(rows):
 groups={}
 for typ,delay in sorted(set((r['kind'],r['delay']) for r in rows)):
  rr=[r for r in rows if (r['kind'],r['delay'])==(typ,delay)]
  g={'n':len(rr),'bfs_witness_min':min((r['witness_len'] for r in rr if r['witness_len']),default=None),'bfs_witness_max':max((r['witness_len'] for r in rr if r['witness_len']),default=None)}
  for name in NAMES: g[name]={'detected':sum(r[name] for r in rr),'mean_steps':sum(r[name+'_steps'] for r in rr)/len(rr)}
  groups[f'{typ}_{delay}']=g
 return groups

def run():
 begin=time.perf_counter(); machines=[]; rows=[]; probes=[]; pair_checks=pair_edges=eqpairs=inequ=discrepancies=cross_checks=0; depths=C.Counter(); series=[]
 for seed in SEEDS:
  rng=random.Random(seed); trng=random.Random(seed+100000); t0=time.perf_counter(); before=len(rows); startp=len(probes)
  for fid in range(FAMILIES):
   fam,targets=mkfamily(rng); sched=schedules(trng); canon=[]
   for ix,(kind,L,m) in enumerate(fam):
    k,rounds,nreach=canonical(m); machines.append(m); canon.append(k)
    rows.append(dict(seed=seed,family=fid,index=ix,kind=kind,delay=L,states=len(m[0]),reachable=nreach,minimal=len(k),rounds=rounds,canonical=k))
   for i,j in I.combinations(range(len(fam)),2):
    w,edges=witness(fam[i][2],fam[j][2]); pair_checks+=1; pair_edges+=edges; discrepancies+=int((canon[i]==canon[j])!=(w is None))
    if w is None: eqpairs+=1
    else:
     inequ+=1; depths[len(w)]+=1; assert trace(fam[i][2],w)!=trace(fam[j][2],w)
   for idx,pat in [(1,None),(2,None)]+targets:
    kind,L,m=fam[idx]; w,edges=witness(fam[0][2],m)
    if kind in ('prefix','substring'): assert len(w)==L and w==pat
    if kind=='clone': assert w is None
    r=dict(seed=seed,family=fid,kind=kind,delay=L,witness_len=len(w) if w else 0,witness=''.join('ABC'[a] for a in w) if w else '',bfs_edges=edges)
    for name,words in sched.items():
     hit,steps=blackbox(fam[0][2],m,words); r[name]=int(hit); r[name+'_steps']=steps; assert not (w is None and hit)
    probes.append(r)
  series.append(dict(seed=seed,models=len(rows)-before,probes=len(probes)-startp,seconds=time.perf_counter()-t0)); print('seed',seed,'complete',flush=True)
 assert discrepancies==0
 rr=random.Random(82731)
 for _ in range(10000):
  i,j=rr.sample(range(len(machines)),2); w,edges=witness(machines[i],machines[j]); cross_checks+=1; pair_edges+=edges; assert (rows[i]['canonical']==rows[j]['canonical'])==(w is None)
  if w is not None: assert trace(machines[i],w)!=trace(machines[j],w)
 # Global partition, independent check of the canonical dictionaries.
 flat_y=[]; flat_d=[]; roots=[]
 for m in machines:
  d,y,s=m; qs=reachable(m); idx={q:len(flat_y)+i for i,q in enumerate(qs)}; roots.append(idx[s]); flat_y.extend(y[q] for q in qs); flat_d.extend(tuple(idx[r] for r in d[q]) for q in qs)
 c=[0]*len(flat_y); progression=[]; depth=0
 while True:
  depth+=1; intern={}; nc=[]
  for y,d in zip(flat_y,flat_d):
   key=(y,c[d[0]],c[d[1]],c[d[2]]); nc.append(intern.setdefault(key,len(intern)))
  progression.append(dict(depth=depth,classes=len({nc[i] for i in roots}),all_state_classes=len(intern)))
  if nc==c: break
  c=nc; assert depth<100
 left={}; right={}
 for r,root in zip(rows,roots):
  key=r['canonical']; lab=nc[root]; assert left.setdefault(key,lab)==lab and right.setdefault(lab,key)==key
 classes={key:i for i,key in enumerate(left)}; K=len(classes); orig_bits=sum(bits_for_table(r['states']) for r in rows); reach_bits=sum(bits_for_table(r['reachable']) for r in rows); individual_min_bits=sum(bits_for_table(r['minimal']) for r in rows); dictionary_bits=sum(bits_for_table(len(k)) for k in classes); index_bits=len(rows)*max(1,(K-1).bit_length()); total_bits=dictionary_bits+index_bits
 toy=([(0,0,0)],[(0,0,0)],0); ab=delayed(toy,(0,1),True); ba=delayed(toy,(1,0),True)
 example={''.join('ABC'[a] for a in w):[trace(ab,w),trace(ba,w)] for w in [(0,),(1,),(0,1),(1,0)]}
 for r in rows: r['class_id']=classes[r.pop('canonical')]
 for filename,data in [('models.csv',rows),('probes.csv',probes)]:
  with open(OUT/filename,'w',newline='') as f: wr=csv.DictWriter(f,fieldnames=list(data[0])); wr.writeheader(); wr.writerows(data)
 # Dictionary stores exact minimal automata with dense class IDs.
 (OUT/'dictionary.json').write_text(json.dumps({str(v):k for k,v in classes.items()},separators=(',',':')))
 summary=dict(seeds=SEEDS,families=len(SEEDS)*FAMILIES,models=len(rows),probes=len(probes),budget=BUDGET,blackbox_trials=len(probes)*5,blackbox_max_steps=len(probes)*5*BUDGET,blackbox_actual_steps=sum(sum(v for k,v in r.items() if k.endswith('_steps')) for r in probes),within_family_pairs=pair_checks,cross_family_pairs=cross_checks,within_eq_pairs=eqpairs,within_inequ_pairs=inequ,product_edges=pair_edges,discrepancies=discrepancies,states_allocated=sum(r['states'] for r in rows),states_reachable=len(flat_y),states_minimal_individual=sum(r['minimal'] for r in rows),states_dictionary=sum(map(len,classes)),classes=K,progression=progression,witness_histogram=dict(sorted(depths.items())),bits=dict(original=orig_bits,reachable=reach_bits,individual_minimized=individual_min_bits,dictionary=dictionary_bits,index=index_bits,shared=total_bits),groups=summarize_probes(probes),per_seed_groups={str(s):summarize_probes([r for r in probes if r['seed']==s]) for s in SEEDS},series=series,example=example,seconds=time.perf_counter()-begin)
 (OUT/'summary.json').write_text(json.dumps(summary,indent=2)); print(json.dumps({k:v for k,v in summary.items() if k not in ('groups','per_seed_groups')},indent=2),flush=True)
if __name__=='__main__': run()
