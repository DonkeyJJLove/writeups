"""Finite-state robust safety game for recursive epistemic dependencies.
No external systems. See README for the structural causal model and assumptions.
"""
import itertools, json, time, sys
from pathlib import Path
import numpy as np
OUT=Path(__file__).resolve().parent
L=7 # common dependency active; 8 is independent reserve
N=3; CAP=1; A=10
PAIR=list(itertools.combinations(range(N),2))
EVENTS=['none']+[f'request_{i}' for i in range(N)]+[f'accelerate_{i}' for i in range(N)]+[f'double_accel_{i}_{j}' for i,j in PAIR]+[f'double_request_{i}_{j}' for i,j in PAIR]
W=len(EVENTS); BASE_W=7
COST=np.array([0]+[1]*3+[5]*3+[2]*3,dtype=float)
PNOM=np.array([.55]+[.10]*3+[.05]*3)
PHIGH=np.array([.10]+[.15]*6)
POOD=np.r_[.9*PHIGH, np.full(6,.1/6)]
S=np.array([s for s in itertools.product(range(L+2),repeat=N) if s.count(L+1)<=CAP],np.int8)
IDX={tuple(s):i for i,s in enumerate(S)}; M=len(S); BAD=M
SAFE=(S==L).sum(1)<=1
ACTIONS=['hold']+[f'cheap_reroute_{i}' for i in range(N)]+[f'isolated_reserve_{i}' for i in range(N)]+[f'release_reserve_{i}' for i in range(N)]

def build():
    T=np.full((M,A,W),BAD,dtype=np.int16); V=np.zeros((M,A),bool)
    for i,s in enumerate(S):
        for a in range(A):
            x=s.copy(); x[(x>=1)&(x<L)]+=1
            if a:
                j=(a-1)%N; k=(j+1)%N
                if a<=3:
                    if s[j] not in (1,L): continue
                    x[j]=2  # new order committed to shared provisioning, delayed cascade
                    if x[k]==0:x[k]=2 # side effect of intervention on next domain
                elif a<=6:
                    if s[j] not in (0,1,L) or (s==L+1).sum()>=CAP:continue
                    x[j]=L+1
                else:
                    if s[j]!=L+1:continue
                    x[j]=0
            V[i,a]=True
            for w in range(W):
                y=x.copy()
                if 1<=w<=3:
                    if y[w-1]==0:y[w-1]=1
                elif 4<=w<=6:
                    if 1<=y[w-4]<L:y[w-4]+=1
                elif 7<=w<=9:
                    for j in PAIR[w-7]:
                        if 1<=y[j]<L:y[j]+=1
                elif 10<=w<=12:
                    for j in PAIR[w-10]:
                        if y[j]==0:y[j]=1
                T[i,a,w]=IDX[tuple(y)]
    assert (T[V]<M).all() and (T[~V]==BAD).all()
    return T,V

def solve(T,V,nw,safety=None):
    safety=SAFE if safety is None else safety
    K=[safety.copy()]; allowed=[]
    while True:
        good=V & np.r_[K[-1],False][T[:,:,:nw]].all(2) & safety[:,None]
        new=good.any(1); assert not (new&~K[-1]).any(); allowed.append(good)
        if np.array_equal(new,K[-1]):return K,allowed
        K.append(new)

def greedy(mask,stage_cost):
    p=np.where(mask,stage_cost,np.inf).argmin(1)
    return np.where(mask.any(1),p,-1)

def optimal(T,mask,stage_cost,probs,gamma=.98):
    # Discounted expected cost on the robustly admissible action set.
    K=mask.any(1); val=np.zeros(M+1); n=len(probs)
    for i in range(5000):
        q=stage_cost+gamma*np.sum(val[T[:,:,:n]]*probs,axis=2)
        v=np.where(K,np.min(np.where(mask,q,np.inf),axis=1),0.)
        err=float(np.max(np.abs(v-val[:-1])));val[:-1]=v
        if err<1e-10:break
    q=stage_cost+gamma*np.sum(val[T[:,:,:n]]*probs,axis=2)
    pol=greedy(mask,q); residual=float(np.max(np.abs(val[:-1][K]-np.min(np.where(mask,q,np.inf),axis=1)[K]))) if K.any() else 0.
    return pol,i+1,residual

def run(T,V,policies,initial,events,stage_cost):
    n,h=events.shape; out={}
    for name,p in policies.items():
        x=initial.copy(); completed=np.zeros(n,np.uint8); status=np.zeros(n,np.uint8); spend=np.zeros(n); first=np.full(n,-1,np.int16); counts=np.zeros((n,3),np.uint8)
        for t in range(h):
            ids=np.flatnonzero(status==0); a=p[x[ids]]
            stop=ids[a<0]; status[stop]=1;first[stop]=t
            ids=ids[a>=0]; a=a[a>=0];old=x[ids]; assert V[old,a].all()
            x[ids]=T[old,a,events[ids,t]]; spend[ids]+=stage_cost[old,a];completed[ids]+=1
            counts[ids,0]+=(1<=a)&(a<=3); counts[ids,1]+=(4<=a)&(a<=6); counts[ids,2]+=(7<=a)&(a<=9)
            fail=ids[~SAFE[x[ids]]]; status[fail]=2;first[fail]=t
        out[name]=(status,completed,spend,first,counts,x)
    return out

def summarize(data,h):
    status,steps,cost,first,counts,x=data; n=len(status); ok=status==0
    return {'n':n,'complete':int(ok.sum()),'stopped':int((status==1).sum()),'unsafe':int((status==2).sum()),'mean_cost_per_trial':float(cost.mean()),'mean_cost_complete':float(cost[ok].mean()) if ok.any() else None,'mean_cost_per_executed_step':float(cost.sum()/max(1,steps.sum())),'mean_executed_steps':float(steps.mean()),'total_executed_steps':int(steps.sum()),'total_cost':float(cost.sum()),'mean_actions':counts.mean(0).tolist(),'median_first_stop':float(np.median(first[status==1])) if (status==1).any() else None}

def main():
    start=time.perf_counter(); T,V=build(); K,G=solve(T,V,BASE_W); Kx,Gx=solve(T,V,W)
    # Cost includes occupancy of the scarce reserved resource in the next state.
    occupied=np.r_[(S==L+1).sum(1),0];stage_cost=COST[None,:]+.4*occupied[T[:,:,0]]
    policies={f'h{h}':greedy(G[min(h-1,len(G)-1)],stage_cost) for h in (1,2,3)}
    policies['kernel_greedy']=greedy(G[-1],stage_cost)
    policies['kernel_cost'],it,res=optimal(T,G[-1],stage_cost,PNOM)
    policies['expanded_kernel']=greedy(Gx[-1],stage_cost)
    for mask,p,nw in [(G[-1],policies['kernel_greedy'],BASE_W),(G[-1],policies['kernel_cost'],BASE_W),(Gx[-1],policies['expanded_kernel'],W)]:
        ids=np.flatnonzero(p>=0);assert np.array_equal(ids,np.flatnonzero(mask.any(1))); assert mask[ids,p[ids]].all(); assert mask.any(1)[T[ids,p[ids],:nw]].all()
    kcounts=[int(k.sum()) for k in K]; kxcounts=[int(k.sum()) for k in Kx]
    # Model change: the nominally isolated reserve shares the same upstream
    # failure source as the common resource. Dynamics unchanged; safety changes.
    leak_safe=(S>=L).sum(1)<=1
    Kl,Gl=solve(T,V,BASE_W,leak_safe)
    # Independent scalar predecessor audit, for each iteration and each action.
    audit=0
    for ks,gs,nw,ss in [(K,G,BASE_W,SAFE),(Kx,Gx,W,SAFE),(Kl,Gl,BASE_W,leak_safe)]:
        for k,g in zip(ks,gs):
            for i,a in zip(*np.where(V)):
                expected=bool(ss[i]) and all(bool(k[int(j)]) for j in T[i,a,:nw])
                assert bool(g[i,a])==expected
                audit+=1
            assert not g[~V].any()
    leak={'safe_states':int(leak_safe.sum()),'kernel_counts':[int(k.sum()) for k in Kl], 'nominal_kernel_states_immediately_unsafe':int((K[-1]&~leak_safe).sum()),'nominal_kernel_states_viable_under_leak':int((K[-1]&Kl[-1]).sum())}
    print('leak',leak,'audit',audit,flush=True)
    print('states',M,'safe',int(SAFE.sum()),'K',kcounts,'K expanded',kxcounts,flush=True)
    # One explicit counterfactual: action passes the three-step criterion but leaves the kernel under some event.
    bad3=G[2]&~G[-1]&K[-1][:,None]; ids,aa=np.where(bad3 & ((np.arange(A)>=1)&(np.arange(A)<=3))[None,:]);
    if not len(ids):ids,aa=np.where(bad3)
    witness=None
    if len(ids):
        i,a=int(ids[0]),int(aa[0]); ww=int(np.flatnonzero(~K[-1][T[i,a,:BASE_W]])[0]);j=int(T[i,a,ww]); alt=int(policies['kernel_greedy'][i])
        witness={'state':S[i].tolist(),'action':ACTIONS[a],'event':EVENTS[ww],'next':S[j].tolist(),'safe_alternative':ACTIONS[alt],'alternative_next':S[T[i,alt,ww]].tolist(),'next_safe_horizons':[h for h,k in enumerate(K) if k[j]],'rank_loss':next((h for h,k in enumerate(K) if not k[j]),None)}
        # Worst-case sequence against receding-horizon 3 policy, ending in stop or hazard.
        rank=np.full(M,len(K)+1);rank[~SAFE]=0
        for h,k in enumerate(K[1:],1):rank[(rank==len(K)+1)&~k]=h
        path=[]
        for _ in range(len(K)+2):
            a2=int(policies['h3'][j]);
            if a2<0:path.append({'state':S[j].tolist(),'action':'STOP'});break
            w2=int(np.argmin(rank[T[j,a2,:BASE_W]]));j2=int(T[j,a2,w2]);path.append({'state':S[j].tolist(),'action':ACTIONS[a2],'event':EVENTS[w2],'next':S[j2].tolist()});j=j2
            if not SAFE[j]:break
        witness['path']=path
    print('witness',witness,flush=True)
    settings=[('nominal',202612031,PNOM),('replication',202612032,PNOM),('high_load',202612033,PHIGH),('unmodeled_double_events',202612034,POOD)]
    results={};arrays={};n=30000;h=48
    for name,seed,prob in settings:
        rng=np.random.default_rng(seed);initial=rng.choice(np.flatnonzero(K[-1]),n);events=rng.choice(len(prob),size=(n,h),p=prob).astype(np.uint8)
        r=run(T,V,policies,initial,events,stage_cost);results[name]={p:summarize(v,h) for p,v in r.items()};arrays[f'{name}_initial']=initial;arrays[f'{name}_events']=events
        for p,(status,steps,cost,first,counts,x) in r.items():
            for k,v in zip(('status','steps','cost','first','counts','final'),(status,steps,cost,first,counts,x)):arrays[f'{name}_{p}_{k}']=v
        print(name,{p:[v['complete'],v['stopped'],v['unsafe'],round(v['mean_cost_complete'],2) if v['mean_cost_complete'] is not None else None] for p,v in results[name].items()},flush=True)
    # Paired bootstrap cost differences only on common completed trajectories. For nominal kernel policies all are complete.
    bs={};rng=np.random.default_rng(202612035)
    for name,_,_ in settings[:3]:
        a=arrays[name+'_kernel_greedy_cost'];b=arrays[name+'_kernel_cost_cost'];d=a-b
        assert (arrays[name+'_kernel_greedy_status']==0).all() and (arrays[name+'_kernel_cost_status']==0).all()
        samples=np.empty(2000)
        for i in range(0,len(samples),50):samples[i:i+50]=d[rng.integers(0,n,(50,n))].mean(1)
        bs[name]={'mean_difference':float(d.mean()),'ci95':np.quantile(samples,[.025,.975]).tolist(),'relative_reduction':float(d.mean()/a.mean()),'resamples':len(samples)}
    out={'model':{'states':M,'safe_states':int(SAFE.sum()),'L':L,'reserve_capacity':CAP,'horizon':h,'event_names':EVENTS,'action_names':ACTIONS,'nominal_event_prob':PNOM.tolist(),'high_event_prob':PHIGH.tolist(),'unmodeled_event_prob':POOD.tolist(),'action_cost':COST.tolist(),'holding_cost':.4,'discount':.98},'kernel_counts':kcounts,'expanded_kernel_counts':kxcounts,'kernel_intersection':int((K[-1]&Kx[-1]).sum()),'initial_population':'uniform over nominal infinite-horizon kernel; same within a regime for all policies','valid_state_action_pairs':int(V.sum()),'valid_transitions_all_events':int(V.sum()*W),'witness':witness,'reserve_dependency_negative_control':leak,'scalar_action_audit_count':audit,'bellman_iterations':it,'bellman_residual':res,'results':results,'paired_cost_bootstrap':bs,'seeds':{name:seed for name,seed,_ in settings},'runtime_seconds':time.perf_counter()-start,'numpy':np.__version__,'python':sys.version}
    np.savez_compressed(OUT/'raw.npz',states=S,transitions=T,valid=V,safe=SAFE,kernel=K[-1],expanded_kernel=Kx[-1],leak_safe=leak_safe,leak_kernel=Kl[-1],**{f'policy_{k}':v for k,v in policies.items()},**arrays)
    (OUT/'summary.json').write_text(json.dumps(out,indent=2)+'\n');print('time',out['runtime_seconds'], 'CI',bs,flush=True)
if __name__=='__main__':main()
