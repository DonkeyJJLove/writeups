"""Synthetic finite-state structural recovery experiment."""
import itertools as it,json,time
from pathlib import Path
import numpy as np
from numba import njit
import model_X as m
O=Path(__file__).parent; G=1024; W=m.W; A=22
EDGES=list(it.combinations(range(5),2)); B=1<<np.arange(10); POP=np.array([i.bit_count() for i in range(G)])
S=np.array([s for s in it.product(range(11),repeat=3) if all(s.count(j)<=1 for j in (8,9,10))],np.int8); M=len(S); I={tuple(s):i for i,s in enumerate(S)}
oldidx=np.array([I[tuple(s)] for s in m.S]); RES=np.where(S>=7,S-4,np.arange(3)[None,:]); assert np.array_equal(oldidx,np.flatnonzero(S.max(1)<=8))
MAPS=[()]+[((j,9),) for j in range(3)]+[((j,9),(k,10)) for j in range(3) for k in range(3) if j!=k]
COUNTS=np.array([len(t) for t in MAPS],np.int8); MIG=np.empty((len(m.S),len(MAPS)),np.int16)
for i,s in enumerate(m.S):
 for j,move in enumerate(MAPS):
  x=s.copy()
  for d,r in move:x[d]=r
  MIG[i,j]=I[tuple(x)]

def build():
 T=np.full((M,A,W),M,np.int16);V=np.zeros((M,A),bool)
 for i,s in enumerate(S):
  for a in range(A):
   x=s.copy();x[(x>=1)&(x<7)]+=1
   if a:
    j=(a-1)%3;k=(j+1)%3
    if a<=3:
     if s[j] not in (1,7):continue
     x[j]=2
     if x[k]==0:x[k]=2
    else:
     slot=8+(a-4)//6;use=(a-4)%6<3
     if use:
      if s[j] not in (0,1,7) or slot in s:continue
      x[j]=slot
     else:
      if s[j]!=slot:continue
      x[j]=0
   V[i,a]=1
   for w in range(W):
    y=x.copy()
    if 1<=w<=3:
     if y[w-1]==0:y[w-1]=1
    elif 4<=w<=6:
     if 1<=y[w-4]<7:y[w-4]+=1
    elif 7<=w<=9:
     for j in m.PAIR[w-7]:
      if 1<=y[j]<7:y[j]+=1
    elif 10<=w<=12:
     for j in m.PAIR[w-10]:
      if y[j]==0:y[j]=1
    T[i,a,w]=I[tuple(y)]
 return T,V
@njit
def kernels(T,V,safe):
 G,M=safe.shape;A=T.shape[1];W=T.shape[2];out=np.zeros((G,M),np.bool_);policy=np.full((G,M),-1,np.int8);rounds=np.zeros(G,np.int16)
 for g in range(G):
  k=np.zeros(M+1,np.bool_);k[:M]=safe[g];new=k.copy()
  while True:
   changed=False
   for i in range(M):
    if not k[i]:continue
    good=False
    for a in range(A):
     if not V[i,a]:continue
     good=True
     for w in range(W):
      if not k[T[i,a,w]]:good=False;break
     if good:break
    if not good:new[i]=False;changed=True
   rounds[g]+=1
   if not changed:break
   k[:]=new
  out[g]=k[:M]
  for i in range(M):
   if not k[i]:continue
   for a in range(A):
    if not V[i,a]:continue
    good=True
    for w in range(W):
     if not k[T[i,a,w]]:good=False;break
    if good:policy[g,i]=a;break
 return out,policy,rounds
@njit
def plan(K,MIG,counts,maxnew,cutcost):
 n=MIG.shape[0];G=K.shape[1];c=np.full((G,n),127,np.int16);tg=np.full((G,n),-1,np.int16);mv=np.full((G,n),-1,np.int8)
 for g in range(G):
  for i in range(n):
   for j in range(MIG.shape[1]):
    k=counts[j]
    if k<=maxnew and K[k,g,MIG[i,j]]:c[g,i]=6*k;tg[g,i]=g;mv[g,i]=j;break
 if cutcost<127:
  for g in range(G):
   for b in range(10):
    if not g&(1<<b):continue
    q=g^(1<<b)
    for i in range(n):
     if c[q,i]+cutcost<c[g,i]:c[g,i]=c[q,i]+cutcost;tg[g,i]=tg[q,i];mv[g,i]=mv[q,i]
 return c,tg,mv
@njit
def audit_plan(K,cost,targ,move,MIG,counts,pop,graphs,initials):
 total=0
 for k in range(len(graphs)):
  g=graphs[k];i=initials[k];best=127;sub=g
  while True:
   for j in range(MIG.shape[1]):
    total+=1
    if K[counts[j],sub,MIG[i,j]]:
     c=2*(pop[g]-pop[sub])+6*counts[j]
     if c<best:best=c
   if sub==0:break
   sub=(sub-1)&g
  assert cost[g,i]==best
  if best<127:
   q=targ[g,i];j=move[g,i];assert q&g==q and K[counts[j],q,MIG[i,j]] and 2*(pop[g]-pop[q])+6*counts[j]==best
 return total
def main():
 t0=time.perf_counter();T,V=build();old=np.load(O/'previous_raw.npz');oldT=old['transitions'];oldV=old['valid_actions'];assert np.array_equal(V[oldidx,:10],oldV)
 for i,a in zip(*np.where(oldV)):assert np.array_equal(T[oldidx[i],a],oldidx[oldT[i,a]])
 E=(np.arange(G)[:,None]&B)!=0;bad=np.array([(np.isin(RES,e)).sum(1)>1 for e in EDGES]);common=(S==7).sum(1)<=1
 safe=common[None,:]&~(E.astype(np.uint8)@bad.astype(np.uint8)>0); bad_new=(S>=9).sum(1)>1
 Ks=[];Ps=[];Rs=[]
 for cap,shared in [(0,False),(1,False),(2,False),(2,True)]:
  ss=safe & (S.max(1)[None,:]<=8+cap)
  if shared:ss=ss&~bad_new[None,:]
  vv=V.copy();vv[:,10+6*cap:]=False
  k,p,r=kernels(T,vv,ss);Ks.append(k);Ps.append(p);Rs.append(r);print('kernel',cap,shared,int(k.any(1).sum()),int(k.sum()),time.perf_counter()-t0,flush=True)
 K=np.array(Ks);P=np.array(Ps);assert np.array_equal(K[0][:,oldidx],old['kernels_13']);assert (K[0]<=K[1]).all() and (K[1]<=K[2]).all() and (K[3]<=K[2]).all()
 audit=0
 for k,p in zip(K,P):
  g,i=np.where(k);a=p[g,i];assert (a>=0).all() and V[i,a].all();assert k[g[:,None],T[i,a]].all();audit+=len(g)*W
 print('policy audit',audit,flush=True)
 clean=K[:3];shared=K[[0,1,3]];pclean=P[:3];pshared=P[[0,1,3]];plans={}
 for name,ks in [('clean',clean),('shared',shared)]:
  plans[name]={key:plan(ks,MIG,COUNTS,maxnew,cutcost) for key,maxnew,cutcost in [('cut_only',0,2),('one_new',1,127),('two_new',2,127),('joint',2,2)]}
 fail=np.flatnonzero(~K[0].any(1));pool=np.flatnonzero(old['kernels_13'][0]);print('collapsed',len(fail),'initial pool',len(pool),flush=True)
 rng=np.random.default_rng(2026120312);gg=rng.choice(fail,4000);ii=rng.choice(pool,4000);checks=0
 for name,ks in [('clean',clean),('shared',shared)]:checks+=int(audit_plan(ks,*plans[name]['joint'],MIG,COUNTS,POP,gg,ii))
 gi,si=np.ix_(fail,pool);N=len(fail)*len(pool);rmask=sum(int(b) for b,e in zip(B,EDGES) if 4 in e)
 def replace(g,s):
  gr=g&~rmask;ok=K[0,gr,oldidx[s]];return np.where(ok,5,127),np.broadcast_to(gr,ok.shape),np.zeros(ok.shape,np.int8)
 def data(name,g,s):
  out={key:tuple(a[g,s] for a in v) for key,v in plans[name].items()};out['replace_R']=replace(g,s);out['joint_unverified']=tuple(a[g,s] for a in plans['clean']['joint']);out['two_new_unverified']=tuple(a[g,s] for a in plans['clean']['two_new']);return out
 exact={}
 for name,ks in [('clean',clean),('shared',shared)]:
  exact[name]={}
  for key,(c,g,mv) in data(name,gi,si).items():
   ok=c<127;cert=ok&ks[COUNTS[np.maximum(mv,0)],np.maximum(g,0),MIG[si,np.maximum(mv,0)]]
   exact[name][key]={'planned':int(ok.sum()),'certified':int(cert.sum()),'mean_cost_planned':float(c[ok].mean()) if ok.any() else None,'cost_distribution':{str(int(v)):int((c==v).sum()) for v in np.unique(c)},'number_new':{str(i):int((ok&(COUNTS[np.maximum(mv,0)]==i)).sum()) for i in range(3)}}
  print('exact',name,N,exact[name],flush=True)
 raw={};results={};n=100000;h=48
 for name,ks,ps,seed in [('clean',clean,pclean,2026120313),('shared',shared,pshared,2026120314)]:
  rng=np.random.default_rng(seed);g=rng.choice(fail,n);s=rng.choice(pool,n);ev=rng.choice(W,(n,h),p=m.POOD).astype(np.uint8);result={};raw[name+'_graph']=g;raw[name+'_initial']=s;raw[name+'_events']=ev
  for key,(c,gr,mv) in data(name,g,s).items():
   attempted=c<127;cap=COUNTS[np.maximum(mv,0)];x=MIG[s,np.maximum(mv,0)].copy();status=np.where(attempted,0,1).astype(np.uint8);completed=np.zeros(n,np.uint8)
   ss=safe[np.maximum(gr,0),x] & (S[x].max(1)<=8+cap)
   if name=='shared':ss &=~bad_new[x]
   status[attempted&~ss]=2;p=pclean if key.endswith('unverified') else ps
   for t in range(h):
    ix=np.flatnonzero(status==0);a=p[cap[ix],gr[ix],x[ix]];status[ix[a<0]]=3;ix=ix[a>=0];a=a[a>=0];x[ix]=T[x[ix],a,ev[ix,t]];completed[ix]+=1
    good=safe[gr[ix],x[ix]]
    if name=='shared':good&=~bad_new[x[ix]]
    status[ix[~good]]=2
   cert=np.zeros(n,bool);ids=np.flatnonzero(attempted);cert[ids]=ks[cap[ids],gr[ids],MIG[s[ids],mv[ids]]]
   if not key.endswith('unverified'):assert np.array_equal(cert,attempted) and not (status>=2).any()
   result[key]={'planned':int(attempted.sum()),'certified':int(cert.sum()),'complete':int((status==0).sum()),'no_plan':int((status==1).sum()),'unsafe':int((status==2).sum()),'no_controller':int((status==3).sum()),'mean_cost_planned':float(c[attempted].mean()) if attempted.any() else None}
   for k,v in [('status',status),('cost',c),('target_graph',gr),('move',mv),('certificate',cert),('steps',completed)]:raw[name+'_'+key+'_'+k]=v
  results[name]=result;print('simulation',name,result,flush=True)
 summary={'model':{'old_states':len(m.S),'new_states':M,'old_graphs':G,'old_state_count_in_nominal_kernel':len(pool),'collapsed_graphs':len(fail),'events':W,'state_graph_pairs_exact':N,'migration_patterns':[list(t) for t in MAPS],'cost_isolate':2,'cost_provision':5,'cost_migrate':1,'cost_replace_R':5},'kernel_counts':{name:{'nonempty_graphs':int(k.any(1).sum()),'collapsed_graphs_recovered':int(k[fail].any(1).sum()),'complete_graph_kernel_size':int(k[-1].sum()),'total_states_across_graphs':int(k.sum())} for name,k in zip(['old','one_new','two_new','two_shared'],K)},'exact':exact,'independent_bruteforce_checks':checks,'policy_successor_checks':audit,'simulations':results,'runtime_seconds_including_numba_compile':time.perf_counter()-t0,'global_domain_negative_control':'An unavoidable fault domain covering all resources makes the safety predicate false for all three-observer states.'}
 (O/'summary.json').write_text(json.dumps(summary,indent=2)+'\n');np.savez_compressed(O/'raw.npz',states=S,transitions=T,valid=V,safe=safe,kernels=K,policies=P,old_to_new=oldidx,migrations=MIG,counts=COUNTS,rounds=np.array(Rs),collapsed_graphs=fail,initial_pool=pool,**{name+'_'+key+'_'+str(i):a for name,d in plans.items() for key,v in d.items() for i,a in enumerate(v)},**raw);print('done',time.perf_counter()-t0,flush=True)
if __name__=='__main__':main()
