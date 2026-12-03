"""Synthetic finite resource/certificate safety game, reduced model motivated by XII."""
import itertools as it,json,time,pathlib
import numpy as np
from numba import njit
O=pathlib.Path(__file__).parent
EDGES=list(it.combinations(range(4),2)); G=3**len(EDGES); B=24; L=4; INF=B+1
P=3**np.arange(6); D=(np.arange(G)[:,None]//P)%3
# edge status: absent/unprotected, active shared fault domain, independently protected
SAFE=np.array([[not any(D[g,e]==1 and o not in ij for e,ij in enumerate(EDGES)) for o in range(4)] for g in range(G)])
opts=[]; offsets=np.zeros((G,4,2),np.int32)
for g in range(G):
 edits=[(g,0,0,-1)]
 for e in range(6):
  d=D[g,e]
  if d==1:edits.append((g-int(P[e]),2,1,e))
  if d!=2:edits.append((g+(2-int(d))*int(P[e]),5,2,e))
 for v in range(4):
  ng=g-sum(int(D[g,e]*P[e]) for e,ij in enumerate(EDGES) if v in ij)
  if ng!=g:edits.append((ng,4,3,v))
 for o in range(4):
  offsets[g,o,0]=len(opts)
  for ng,c,k,e in edits:
   for no in range(4):
    if SAFE[ng,no]:opts.append((ng,no,c+int(no!=o),k,e))
  offsets[g,o,1]=len(opts)
OPT=np.array(opts,np.int16)
EV=np.tile(np.arange(G)[:,None],(1,7)); EVR=EV.copy()
for g in range(G):
 for e in range(6):
  if D[g,e]==0:EV[g,e+1]=g+P[e];EVR[g,e+1]=g+P[e]
  elif D[g,e]==2:EVR[g,e+1]=g-P[e]
EV=EV.astype(np.int16);EVR=EVR.astype(np.int16)
@njit
def fixed_point(safe,opt,off,ev,r,gap):
 q=np.full((G,4,L,gap),INF,np.int16)
 for g in range(G):
  for o in range(4):
   if safe[g,o]:q[g,o,:,:]=0
 for rounds in range(1,10000):
  nq=q.copy();change=False
  for g in range(G):
   for o in range(4):
    if not safe[g,o]:continue
    for age in range(L):
     for cd in range(gap):
      if q[g,o,age,cd]==INF:continue
      worst=0
      for e in range(7 if cd==0 else 1):
       og=ev[g,e];changed=og!=g
       if e and not changed:continue
       nc=gap-1 if changed else max(0,cd-1);best=INF
       for ix in range(off[og,o,0],off[og,o,1]):
        ng,no,c,k,_=opt[ix];force=changed or ng!=og or no!=o or age==L-1
        for au in range(1 if force else 2):
         au=1 if force else au;na=0 if au else age+1;cost=c+au;nxt=q[ng,no,na,nc]
         if nxt==INF:continue
         need=max(cost,cost+int(nxt)-r)
         if need<best:best=need
         if best==0:break
        if best==0:break
       worst=max(worst,best)
       if worst==INF:break
      assert worst>=q[g,o,age,cd]
      if worst!=q[g,o,age,cd]:nq[g,o,age,cd]=worst;change=True
  q=nq
  if not change:return q,rounds
 raise ValueError('no convergence')
@njit
def certify(q,safe,opt,off,ev,r,gap):
 checks=0;states=0
 for g in range(G):
  for o in range(4):
   for age in range(L):
    for cd in range(gap):
     b=q[g,o,age,cd]
     if b==INF:continue
     assert safe[g,o];states+=1
     for e in range(7 if cd==0 else 1):
      og=ev[g,e];ch=og!=g
      if e and not ch:continue
      nc=gap-1 if ch else max(0,cd-1);found=False
      for ix in range(off[og,o,0],off[og,o,1]):
       ng,no,c,k,_=opt[ix];force=ch or ng!=og or no!=o or age==L-1
       for au in range(1 if force else 2):
        au=1 if force else au;na=0 if au else age+1;cost=c+au;checks+=1
        if cost<=b and min(B,b-cost+r)>=q[ng,no,na,nc]:found=True;break
       if found:break
      assert found
 return states,checks
@njit
def select(g,og,o,age,nc,b,r,q,opt,off,policy):
 best=-1;ba=0;bs=1000000;changed=og!=g
 for ix in range(off[og,o,0],off[og,o,1]):
  ng,no,c,k,e=opt[ix]
  if policy==1 and (k==1 or k==2):continue
  force=changed or ng!=og or no!=o or age==L-1
  for au in range(1 if force or policy<3 else 2):
   au=1 if force else au;cost=c+au
   if cost>b:continue
   na=0 if au else age+1;nb=min(B,b-cost+r)
   if policy>=3 and nb<q[ng,no,na,nc]:continue
   score=cost*100+int(k)*5+int(no!=o)
   if policy in (2,4,5) and k==2 and changed and e>=0 and D[og,e]==1 and D[g,e]!=1:score-=10000
   if policy==5 and k==2:score-=5000
   if score<bs:bs=score;best=ix;ba=au
 return best,ba
@njit
def sim(U,E,q,actual_ev,r,gap,policy,hidden_at,hidden_mode):
 n,H=U.shape;out=np.zeros((n,10),np.int32)
 cache=np.full((G,7,4,L,gap,B+1),-2,np.int32);auditcache=np.zeros(cache.shape,np.int8)
 for i in range(n):
  g=0;o=3;age=0;cd=0;b=B;minb=b;seen=np.zeros(G*4,np.bool_);seen[g*4+o]=True
  status=0;steps=0;repairs=0;repeats=0;spend=0;audits=0;changes=0;harden=0;repl=0
  if policy>=3 and b<q[g,o,age,cd]:status=3
  for t in range(H):
   if status:break
   e=E[i,t] if U[i,t] and cd==0 else 0;og=actual_ev[g,e];ch=og!=g;nc=gap-1 if ch else max(0,cd-1)
   if ch:changes+=1
   ix=cache[g,e,o,age,cd,b];au=auditcache[g,e,o,age,cd,b]
   if ix==-2:
    ix,au=select(g,og,o,age,nc,b,r,q,OPT,offsets,policy);cache[g,e,o,age,cd,b]=ix;auditcache[g,e,o,age,cd,b]=au
   if ix<0:status=1;break
   ng,no,c,k,_=OPT[ix];cost=c+au
   if hidden_mode and t==hidden_at[i]:status=2 if hidden_mode==1 else 4;break
   assert SAFE[ng,no] and (au or (not ch and ng==og and no==o and age<L-1))
   if ng!=og or no!=o:
    repairs+=1;pos=ng*4+no
    if seen[pos]:repeats+=1
    seen[pos]=True
   if k==2:harden+=1
   if k==3:repl+=1
   b=min(B,b-cost+r);minb=min(minb,b);spend+=cost;audits+=au;age=0 if au else age+1;g=ng;o=no;cd=nc;steps+=1
  out[i]=np.array([status,steps,repairs,repeats,spend,audits,changes,minb,harden,repl],np.int32)
 return out

def summarize(x):
 n=len(x);st=x[:,0];s=x[:,1];full=st==0;out={'n':n,'complete':int(full.sum()),'stopped_budget_or_plan':int((st==1).sum()),'unsafe_hidden':int((st==2).sum()),'outside_kernel_initial':int((st==3).sum()),'stopped_by_independent_guard':int((st==4).sum()),'mean_completed_steps':float(s.mean()),'mean_repairs':float(x[:,2].mean()),'mean_repeated_repair_destinations':float(x[:,3].mean()),'total_repairs':int(x[:,2].sum()),'total_repeated_repair_destinations':int(x[:,3].sum()),'mean_spend':float(x[:,4].mean()),'mean_audits':float(x[:,5].mean()),'mean_graph_changes':float(x[:,6].mean()),'mean_min_reserve':float(x[:,7].mean()),'mean_harden':float(x[:,8].mean()),'mean_replacements':float(x[:,9].mean()),'survival':{str(h):float((s>=h).mean()) for h in [16,32,64,128,256]}}
 out['median_completed_steps_among_noncomplete']=float(np.median(s[~full])) if (~full).any() else None
 return out

def main():
 t=time.perf_counter();Q={};ex={}
 for rev in (0,1):
  for gap in (1,2,4):
   for r in (0,1,2,3):
    start=time.perf_counter();key=f'{rev}_{gap}_{r}';ev=EVR if rev else EV
    q,rounds=fixed_point(SAFE,OPT,offsets,ev,r,gap);a,c=certify(q,SAFE,OPT,offsets,ev,r,gap)
    Q[key]=q;ex[key]={'revocable':bool(rev),'gap':gap,'regen':r,'initial_min_budget':int(q[0,3,0,0]) if q[0,3,0,0]<INF else None,'winning_discrete_states':int(a),'winning_budget_states':int(np.maximum(0,B+1-q).sum()),'iterations':rounds,'certificate_action_checks':c,'seconds':time.perf_counter()-start};print(key,ex[key],flush=True)
 (O/'exact.json').write_text(json.dumps(ex,indent=2)+'\n');np.savez_compressed(O/'kernels.npz',safe=SAFE,options=OPT,offsets=offsets,edges=np.array(EDGES),**Q)
 H=256;N=10000;cases=[('nominal',0,1,1,.4),('burst',0,1,1,.85),('revocable',1,1,1,.4),('revocable_spaced',1,4,1,.75),('no_regen',0,1,0,.4)]
 results={};raw={};sim_t=time.perf_counter()
 for idx,(name,rev,gap,r,p) in enumerate(cases):
  for rep in range(2):
   rng=np.random.default_rng(202612031300+idx*2+rep);key=f'{name}_{rep}';U=rng.random((N,H),dtype=np.float32)<p;E=rng.integers(1,7,(N,H),dtype=np.int8);at=rng.integers(32,224,N,dtype=np.int16);q=Q[f'{rev}_{gap}_{r}'];ev=EVR if rev else EV
   raw[key+'_event_attempt']=U;raw[key+'_edge']=E;raw[key+'_hidden_at']=at;result={}
   for pol in range(4):
    x=sim(U,E,q,ev,r,gap,pol,at,0);result[str(pol)]=summarize(x);raw[key+'_'+str(pol)]=x
    if pol==3 and q[0,3,0,0]<INF:assert (x[:,0]==0).all()
   if name=='nominal':
    for mode in [1,2]:
     x=sim(U,E,q,ev,r,gap,3,at,mode);result['hidden_'+str(mode)]=summarize(x);raw[key+'_hidden_'+str(mode)]=x
    if q[0,3,0,0]<INF:assert result['hidden_1']['unsafe_hidden']==N and result['hidden_2']['stopped_by_independent_guard']==N
   if name=='revocable':
    x=sim(U,E,Q['0_1_1'],ev,r,gap,3,at,0);result['stale_model']=summarize(x);raw[key+'_stale_model']=x
   results[key]={'revocable':bool(rev),'gap':gap,'regen':r,'attempt_p':p,'seed':202612031300+idx*2+rep,'methods':result};print(key,{k:(v['complete'],v['mean_repairs'],v['mean_repeated_repair_destinations'],v['mean_spend']) for k,v in result.items()},flush=True)
 timing={'exact_seconds_including_compile':sim_t-t,'simulation_seconds_including_compile':time.perf_counter()-sim_t};print(timing,flush=True)
 out={'parameters':{'budget_cap':B,'certification_max_age_epochs':L,'edge_count':6,'topologies':G,'safe_graph_assignment_pairs':int(SAFE.sum()),'candidate_options':len(OPT),'horizon':H,'N_per_seed':N,'policies':{'0':'minimum immediate cost','1':'replacement and migration only','2':'durable-first','3':'fixed-point certified'}},'exact':ex,'simulations':results,'timing':timing};(O/'summary.json').write_text(json.dumps(out,indent=2)+'\n');np.savez_compressed(O/'raw.npz',**raw)
if __name__=='__main__':main()
