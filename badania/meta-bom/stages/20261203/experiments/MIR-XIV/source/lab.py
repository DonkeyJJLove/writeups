import itertools as it
import numpy as np
from numba import njit
import json, time
from pathlib import Path
ROOT=Path(__file__).parent
N=6; CAP=12; MAX_EDGES=4
EDGES=list(it.combinations(range(N),2)); TRIPLES=list(it.combinations(range(N),3)); T=len(TRIPLES)
edgeids={e:i for i,e in enumerate(EDGES)}
tri_masks=np.array([sum(1<<edgeids[e] for e in it.combinations(t,2)) for t in TRIPLES],np.int32)
G=np.array([g for g in range(1<<len(EDGES)) if g.bit_count()<=MAX_EDGES and any((g & int(m))==0 for m in tri_masks)],np.int32)
lookup={int(g):i for i,g in enumerate(G)}
valid=(G[:,None]&tri_masks[None,:])==0
D=np.array([[len(set(t)-set(u)) for u in TRIPLES] for t in TRIPLES],np.int16)
C=1+2*D
neighbors=np.full((len(G),1+len(EDGES)),-1,np.int32)
for i,g in enumerate(G):
 neighbors[i,0]=i
 for j in range(len(EDGES)):
  neighbors[i,j+1]=lookup.get(int(g)^(1<<j),-1)

@njit
def solve(valid, neighbors, costs, permitted, cap, regen):
 ng,nt=valid.shape
 INF=cap+1
 req=np.zeros((ng,nt),np.int16); count=0; hist=[]
 while True:
  worst=np.zeros_like(req)
  for g in range(ng):
   for h in neighbors[g]:
    if h>=0:
     for a in range(nt):
      if req[h,a]>worst[g,a]: worst[g,a]=req[h,a]
  nxt=np.full_like(req,INF)
  for g in range(ng):
   for s in range(nt):
    best=INF
    for a in range(nt):
     if not valid[g,a] or not permitted[s,a] or worst[g,a]>cap: continue
     k=costs[s,a]+max(0,worst[g,a]-regen)
     if k<best: best=k
    nxt[g,s]=best
  count+=1
  hist.append(np.sum(np.maximum(0,cap+1-nxt)))
  if np.array_equal(nxt,req): return nxt,worst,count,np.array(hist)
  req=nxt

def main():
 print('graphs',len(G),'triples',T,'total',len(G)*T*(CAP+1),flush=True)
 for r in range(1,6):
  for k in (1,2,3):
   a,w,n,h=solve(valid,neighbors,C,D<=k,CAP,r)
   print(r,k,'viable',int(h[-1]),'finite pairs',int((a<=CAP).sum()),'nominal',a[0].tolist(),'iterations',n,flush=True)

# Stage XIV: counterexample-guided extension of a deliberately small action grammar.
@njit
def solve_local(valid, neighbors, costs, permitted, cap, regen):
 ng,nt=valid.shape
 INF=cap+1
 req=np.zeros((ng,nt),np.int16); count=0; hist=[]
 while True:
  worst=np.zeros_like(req)
  for g in range(ng):
   for h in neighbors[g]:
    if h>=0:
     for a in range(nt):
      if req[h,a]>worst[g,a]: worst[g,a]=req[h,a]
  nxt=np.full_like(req,INF)
  for g in range(ng):
   for s in range(nt):
    best=INF
    for a in range(nt):
     if not valid[g,a] or not permitted[g,s,a] or worst[g,a]>cap: continue
     k=costs[s,a]+max(0,worst[g,a]-regen)
     if k<best: best=k
    nxt[g,s]=best
  count+=1
  hist.append(np.sum(np.maximum(0,cap+1-nxt)))
  if np.array_equal(nxt,req): return nxt,worst,count,np.array(hist)
  req=nxt

@njit
def policies(valid, costs, permitted, cap, regen, req, worst, lookahead):
 ng,nt=valid.shape
 pol=np.full((ng,nt,cap+1),-1,np.int8)
 for g in range(ng):
  for s in range(nt):
   for b in range(cap+1):
    if lookahead and b<req[g,s]: continue
    best=100000
    for a in range(nt):
     if not valid[g,a] or not permitted[g,s,a] or costs[s,a]>b: continue
     left=min(cap,b-costs[s,a]+regen)
     if lookahead and left<worst[g,a]: continue
     # Cheapest admissible action. Tie-break by residual worst-case requirement,
     # and then lexicographic triple. Local baseline has no future information.
     score=1000*costs[s,a]+(20*worst[g,a] if lookahead else 0)+a
     if score<best: best=score; pol[g,s,b]=a
 return pol

@njit
def rollout(pol, graphs, s0, b0, costs, valid, cap, regen):
 n,L=graphs.shape; nm=pol.shape[0]
 steps=np.zeros((nm,n),np.int16); cost=np.zeros((nm,n),np.int32)
 changes=np.zeros((nm,n),np.int16); macros=np.zeros((nm,n),np.int16)
 unsafe=np.zeros((nm,n),np.uint8)
 for k in range(nm):
  for i in range(n):
   s=s0[i]; b=b0[i]
   for t in range(L):
    g=graphs[i,t]; a=pol[k,g,s,b]
    if a<0: break
    c=costs[s,a]
    if not valid[g,a] or c>b:
     unsafe[k,i]=1; break
    cost[k,i]+=c
    if s!=a: changes[k,i]+=1
    if c>=5: macros[k,i]+=1
    b=min(cap,b-c+regen); s=a; steps[k,i]+=1
 return steps,cost,changes,macros,unsafe

def verify_policy(p,req,allowed,regen):
 # Independent vectorized checker: expand every graph/assignment/budget state,
 # then inspect all successors of every authorized decision.
 g,s,b=np.indices(p.shape); a=p.astype(np.int16); yes=a>=0
 assert np.array_equal(yes,b>=req[:,:,None])
 gi,si,bi,ai=g[yes],s[yes],b[yes],a[yes]
 c=C[si,ai]
 assert np.all(valid[gi,ai]) and np.all(c<=bi) and np.all(allowed[gi,si,ai])
 left=np.minimum(CAP,bi-c+regen)
 h=neighbors[gi]; next_mask=h>=0
 h2=np.maximum(h,0)
 need=req[h2,ai[:,None]]
 assert np.all((left[:,None]>=need)|(~next_mask))
 return {'authorized_states':int(yes.sum()),'successor_checks':int(next_mask.sum()),'rejected_states':int((~yes).sum())}

def graph_paths(rng,g0,L,stay):
 paths=np.empty((len(g0),L),np.int16); paths[:,0]=g0
 # Uniform among available edge additions/removals, otherwise remain unchanged.
 lists=[row[row>=0][1:] for row in neighbors]
 choices=np.zeros((len(G),len(EDGES)),np.int16)
 counts=np.array([len(row) for row in lists])
 for i,row in enumerate(lists): choices[i,:len(row)]=row
 for t in range(1,L):
  prev=paths[:,t-1]
  choice=choices[prev,(rng.random(len(g0))*counts[prev]).astype(np.int32)]
  paths[:,t]=np.where(rng.random(len(g0))<stay,prev,choice)
 return paths

def experiment():
 import csv
 st=time.perf_counter(); regen=2; seed=20261203; L=64
 r1,w1,it1,h1=solve(valid,neighbors,C,D<=1,CAP,regen)
 r2,w2,it2,h2=solve(valid,neighbors,C,D<=2,CAP,regen)
 r3,w3,it3,h3=solve(valid,neighbors,C,D<=3,CAP,regen)
 base=np.broadcast_to(D<=1,(len(G),T,T)).copy()
 full=np.broadcast_to(D<=3,base.shape).copy()
 local=base.copy()
 # Synthesize a new atomic macro when no original action can meet the
 # full-grammar fixed-point threshold. Full grammar serves as an offline oracle,
 # not as evidence of an unconstrained self-modifying agent.
 rule_rows=[]
 for g in range(len(G)):
  for s in range(T):
   target=int(r3[g,s]);
   if target>CAP: continue
   safe=[a for a in range(T) if valid[g,a] and w3[g,a]<=CAP and int(C[s,a])+max(0,int(w3[g,a])-regen)==target]
   assert safe
   if any(base[g,s,a] for a in safe): continue
   a=min(safe,key=lambda a:(int(C[s,a]),int(w3[g,a]),a)); local[g,s,a]=True
   rule_rows.append([g,int(G[g]),s,a,int(D[s,a]),target,int(w3[g,a])])
 rnew,wnew,itnew,hnew=solve_local(valid,neighbors,C,local,CAP,regen)
 assert np.array_equal(rnew,r3) and np.array_equal(r2,r3)
 P=np.stack([policies(valid,C,base,CAP,regen,r1,w1,False),policies(valid,C,base,CAP,regen,r1,w1,True),policies(valid,C,full,CAP,regen,r3,w3,False),policies(valid,C,local,CAP,regen,rnew,wnew,True),policies(valid,C,full,CAP,regen,r3,w3,True)])
 names=['local_single','certified_single','local_full','synthesized','full_oracle']
 checks={name:verify_policy(P[k],r1 if k==1 else rnew if k==3 else r3,base if k==1 else local if k==3 else full,regen) for k,name in enumerate(names) if k in (1,3,4)}
 print('synthesized rules',len(rule_rows),'checks',checks,flush=True)
 # Reachable in one topology edit from a previously safe assignment.
 reachable=np.array([valid[row[row>=0]].any(0) for row in neighbors]); gap=(r1>rnew)&reachable
 witness=np.argwhere(gap)
 print('reachable pairs',reachable.sum(),'gap',len(witness),flush=True)
 # Two independent random seeds, three explicitly distinct evaluation strata.
 # General sample: choose uniformly among reachable graph/old-triple pairs.
 # Stress: choose among the 60 reachable counterexamples; do not treat as prevalence.
 # Nominal: graph initially empty, arbitrary triple, same budget distribution.
 elig=np.argwhere(reachable & (rnew<=CAP)); results=[]; records={};
 for rep in range(2):
  rng=np.random.default_rng(seed+rep)
  for group,n in [('nominal',50000),('general',50000),('stress',50000)]:
   if group=='nominal':
    gi=np.zeros(n,dtype=np.int32); si=rng.integers(T,size=n,dtype=np.int16)
   else:
    pool=elig if group=='general' else witness
    gi,si=pool[rng.integers(len(pool),size=n)].T
   # Start inside new viability set; deliberately not conditioning on old viability.
   low=rnew[gi,si]; bi=low+(rng.random(n)*(CAP+1-low)).astype(np.int16)
   paths=graph_paths(rng,gi,L,stay=.25)
   tt=time.perf_counter(); steps,cost,changes,macros,unsafe=rollout(P,paths,si,bi,C,valid,CAP,regen); elapsed=time.perf_counter()-tt
   records[f'{rep}_{group}_steps']=steps; records[f'{rep}_{group}_cost']=cost; records[f'{rep}_{group}_changes']=changes; records[f'{rep}_{group}_macros']=macros; records[f'{rep}_{group}_unsafe']=unsafe
   records[f'{rep}_{group}_initial']=np.stack([gi,si,bi],axis=1)
   records[f'{rep}_{group}_graphs']=paths
   for k,name in enumerate(names):
    results.append(dict(rep=rep,group=group,method=name,n=n,complete=int((steps[k]==L).sum()),stop=int(((steps[k]<L)&(unsafe[k]==0)).sum()),unsafe=int(unsafe[k].sum()),steps=int(steps[k].sum()),cost=int(cost[k].sum()),changes=int(changes[k].sum()),macros=int(macros[k].sum()),rollout_elapsed_s=elapsed))
   print(rep,group,[(x['method'],x['complete'],x['stop'],x['unsafe']) for x in results[-5:]],flush=True)
 # Stress exact budgets for all 60 reachable gap pairs; includes no hidden fault.
 assert all(any(valid[h,s] for h in neighbors[g] if h>=0) for g,s in witness)
 # Compare alternate regeneration assumptions; no Monte Carlo needed.
 sensitivity=[]
 for regen_i in range(1,6):
  for k in (1,2,3):
   rr,ww,ii,hh=solve(valid,neighbors,C,D<=k,CAP,regen_i)
   sensitivity.append(dict(regeneration=regen_i,max_moves=k,viable_states=int(hh[-1]),viable_pairs=int((rr<=CAP).sum()),nominal_min_reserve=int(rr[0,0]),iterations=ii))
 # Explicit limit of the threat model: all resource pairs share a fault domain.
 # A fail-closed admission check of measured topology is separate from the learner.
 outside_mask=(1<<len(EDGES))-1
 assert outside_mask not in lookup and not any((outside_mask & int(m))==0 for m in tri_masks)
 # Negative control: exhaustively compare each original output with a measured
 # graph consisting of itself plus one additional edge, including outside G.
 # Select only cases where the new edge creates a conflict among selected resources.
 hidden_cases=0; detected=0
 for g in range(len(G)):
  for a in np.flatnonzero(valid[g]):
   for e in range(len(EDGES)):
    if G[g]&(1<<e) or not (tri_masks[a]&(1<<e)): continue
    hidden_cases+=1
    measured=int(G[g])|(1<<e)
    if (measured not in lookup) or (measured & int(tri_masks[a])): detected+=1
 assert hidden_cases==detected
 # Store sufficient artifacts for independent reproduction.
 with (ROOT/'rules.csv').open('w',newline='') as f:
  cw=csv.writer(f); cw.writerow(['graph_index','edge_mask','old_triple_index','new_triple_index','migrations','minimum_budget','worst_future_budget']); cw.writerows(rule_rows)
 with (ROOT/'results.csv').open('w',newline='') as f:
  cw=csv.DictWriter(f,fieldnames=results[0].keys());cw.writeheader();cw.writerows(results)
 with (ROOT/'sensitivity.csv').open('w',newline='') as f:
  cw=csv.DictWriter(f,fieldnames=sensitivity[0].keys());cw.writeheader();cw.writerows(sensitivity)
 np.savez_compressed(ROOT/'model.npz',graphs=G,triples=TRIPLES,edges=EDGES,valid=valid,neighbors=neighbors,costs=C,threshold_single=r1,threshold_full=r3,threshold_synthesized=rnew,policy=P,local_permission=local,reachable=reachable)
 np.savez_compressed(ROOT/'trials.npz',**records)
 initial_states=len(G)*T*(CAP+1)
 summary=dict(seed=seed,resources=N,graphs=len(G),triple_assignments=T,max_edges=MAX_EDGES,budget_cap=CAP,regeneration=regen,horizon=L,model_states=initial_states,viable_single=int(h1[-1]),viable_double=int(h2[-1]),viable_full=int(h3[-1]),viable_synthesized=int(hnew[-1]),fixed_point_iterations=[it1,it2,it3,itnew],convergence=[h1.tolist(),h2.tolist(),h3.tolist(),hnew.tolist()],rules=len(rule_rows),rules_by_migrations={str(k):sum(row[4]==k for row in rule_rows) for k in [2,3]},candidate_macro_entries=int((full&~base).sum()),reachable_gap_pairs=len(witness),gap_pairs=int((r1>r3).sum()),reachable_pairs=int(reachable.sum()),certificates=checks,hidden_edge_controls=hidden_cases,hidden_edge_detected_with_truthful_revalidation=detected,trajectories=sum(x['n'] for x in results if x['method']==names[0]),strategy_evaluations=sum(x['n'] for x in results),total_executed_steps=sum(x['steps'] for x in results),results=results,sensitivity=sensitivity,wall_seconds=time.perf_counter()-st)
 (ROOT/'summary.json').write_text(json.dumps(summary,indent=2))
 print(json.dumps({k:v for k,v in summary.items() if k not in ('results','sensitivity','convergence')},indent=2),flush=True)

if __name__=='__main__': experiment()
