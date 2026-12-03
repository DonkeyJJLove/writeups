import numpy as np, itertools, json, csv, time
from pathlib import Path
N=12; L=1<<N; FULL=L-1
SEED=20261203; G=500; CAL=1024; PROBES=24; TRIAL=50; THRESH=.035
rng=np.random.default_rng(SEED); base=Path(__file__).parent
masks=np.arange(L,dtype=np.int32); pc=np.array([i.bit_count() for i in range(L)],dtype=np.int16)
singles=[1<<i for i in range(N)]; bits=np.array(singles,dtype=np.int32)
by_size={k:np.array([sum(1<<j for j in c) for c in itertools.combinations(range(N),k)],dtype=np.int32) for k in range(1,N+1)}
ordered=np.concatenate(list(by_size.values())); subset5=by_size[5]; combo5=np.array(list(itertools.combinations(range(N),5)))

def fw(a):
    a=np.asarray(a,dtype=float).copy(); h=1
    while h<len(a):
        x=a.reshape(-1,2*h); u=x[:,:h].copy(); v=x[:,h:].copy(); x[:,:h]=u+v; x[:,h:]=u-v; h*=2
    return a

def factor(e):
    phi=fw(np.bincount(e,minlength=L)/len(e))
    weights=fw(np.log(np.maximum(phi,1e-4)))/L
    return set(np.flatnonzero((weights>=THRESH)&(pc>=2)).tolist()), int(np.count_nonzero(phi<=0))

def graph(kind):
    if kind=='disjoint':
        groups=np.repeat(np.arange(5),[3,3,2,2,2]); rng.shuffle(groups); mat=np.eye(5,dtype=np.int8)[groups]
    elif kind=='global':
        groups=np.repeat(np.arange(4),3); rng.shuffle(groups); mat=np.zeros((N,5),np.int8); mat[np.arange(N),groups]=1; mat[:,4]=1
    else:
        mat=np.zeros((N,5),np.int8)
        for i in range(N): mat[i,rng.choice(5,size=1 if rng.random()<.30 else 2,replace=False)]=1
        for j in range(5):
            if not mat[:,j].any(): mat[rng.integers(N),j]=1
    return (mat.T@bits).tolist()

def noise(n,p=.02): return (rng.random((n,N))<p).astype(np.int32)@bits

def calibrate(roots):
    p=rng.uniform(.06,.16,len(roots)); a=rng.random((CAL,len(roots)))<p; e=noise(CAL)
    for i,r in enumerate(roots): e ^= a[:,i].astype(np.int32)*r
    active=set()
    # Idealized intervention interface: each catalogued source can be toggled alone.
    for r in roots:
        diff=np.full(PROBES,r,dtype=np.int32)^noise(PROBES)^noise(PROBES)
        votes=((diff[:,None]&bits)!=0).sum(axis=0); est=int(bits[votes>PROBES/2].sum())
        if est and pc[est]>=2: active.add(est)
    f256,b256=factor(e[:256]); f1024,b1024=factor(e)
    x=((e[:,None]&bits)!=0).astype(float); c=np.nan_to_num(np.corrcoef(x,rowvar=False),nan=0.0)
    score=np.maximum(c[combo5[:,:,None],combo5[:,None,:]],0).sum(axis=(1,2))-5
    return f256,f1024,active,int(subset5[np.argmin(score)]),b256,b1024

def family(roots): return sorted(set(roots)|set(singles))
def unions(roots):
    f=family(roots); f=[a for a in f if not any(a!=b and (a&b)==a for b in f)]; u=list({a|b for a in f for b in f})
    return np.array([a for a in u if not any(a!=b and (a&b)==a for b in u)],dtype=np.int32)

def select(roots):
    u=unions(roots); good=np.all((ordered[:,None]&u[None,:])!=ordered[:,None],axis=1); idx=np.flatnonzero(good)
    return int(ordered[idx[0]]) if len(idx) else 0

def maj_select(roots):
    f=np.array(family(roots),dtype=np.int32); a=ordered[pc[ordered]%2==1]; good=np.max(pc[a[:,None]&f],axis=1)*2<pc[a]; idx=np.flatnonzero(good)
    return int(a[idx[0]]) if len(idx) else 0

def robust(s,roots): return bool(s and np.all((s&unions(roots))!=s))
def robust_maj(s,roots): return bool(s and max((s&r).bit_count() for r in family(roots))*2<s.bit_count())

def decode(s,roots,err):
    if s==0: return np.full(len(err),-1,dtype=np.int8)
    e=err&s; f=np.array(family(roots),dtype=np.int32); ok0=np.any((e[:,None]&f)==e[:,None],axis=1); o=s^e; ok1=np.any((o[:,None]&f)==o[:,None],axis=1)
    return np.where(ok0&~ok1,0,np.where(ok1&~ok0,1,-1)).astype(np.int8)

def majority(s,err): return (pc[err&s]*2>pc[s]).astype(np.int8)
def stats(p): return [int(np.sum(p==v)) for v in [0,1,-1]]

def assessment(kind,g,roots,models):
    truthmulti={r for r in roots if pc[r]>=2}; actual=family(roots); oracle=select(roots); om=maj_select(roots)
    e1=rng.choice(actual,TRIAL).astype(np.int32)
    p1=rng.integers(len(actual),size=TRIAL); p2=rng.integers(len(actual)-1,size=TRIAL); p2+=p2>=p1; a=np.array(actual)
    tests=[e1,a[p1]|a[p2],e1|noise(TRIAL),noise(TRIAL)]; out=[]
    for method,s,estimate,is_maj in models:
        chosen=s if s and pc[s]<=5 else 0
        pred=[majority(chosen,e) if is_maj else decode(chosen,estimate,e) for e in tests]
        common=majority(chosen,np.array([FULL])) if is_maj else decode(chosen,estimate,np.array([FULL]))
        out.append(dict(kind=kind,graph=g,method=method,root_true=len(truthmulti),root_tp=len(truthmulti&estimate),root_fp=len(estimate-truthmulti),root_fn=len(truthmulti-estimate),exact_root=int(truthmulti==estimate),selected=int(chosen),size=int(pc[chosen]),min_size=int(pc[s]),oracle_size=int(pc[oracle]),oracle_majority_size=int(pc[om]),certified=int(bool(chosen) and not is_maj),truly_robust=int(robust_maj(chosen,roots) if is_maj else robust(chosen,roots)),common_result=int(common[0]),**{f'{label}_{k}':v for label,pr in zip(['single','double','single_noise','nominal_noise'],pred) for k,v in zip(['correct','wrong','abstain'],stats(pr))}))
    return out

def exact_checks():
    roots=[7,56,448,3840]; probs=[.07,.1,.13,.16]; phi=np.ones(L)
    for r,p in zip(roots,probs): phi*=np.where(pc[masks&r]%2,1-2*p,1.)
    w=fw(np.log(phi))/L; expected=np.zeros(L)
    for r,p in zip(roots,probs): expected[r]=-.5*np.log(1-2*p)
    expected[0]=-expected.sum()
    cycle=[(1<<i)|(1<<((i+1)%5)) for i in range(5)]; f=cycle+[1<<i for i in range(5)]; u=[a|b for a in f for b in f]
    feasible=[m for m in range(1,32) if all((m&a)!=m for a in u)]
    return dict(max_population_inversion_error=float(np.max(np.abs(w-expected))),cycle_5_min_size=min(m.bit_count() for m in feasible),cycle_5_robust=31 in feasible)

def main():
    t=time.perf_counter(); rows=[]; diag=[]
    for kind in ['disjoint','overlap','global']:
        for g in range(G):
            roots=graph(kind); f256,f1024,active,corr,b256,b1024=calibrate(roots); true={r for r in roots if pc[r]>=2}
            models=[('random5',31,set(),True),('correlation5',corr,set(),True),('spectral256',select(f256),f256,False),('spectral1024',select(f1024),f1024,False),('active240',select(active),active,False),('oracle',select(true),true,False)]
            rows.extend(assessment(kind,g,roots,models))
            diag.append(dict(kind=kind,graph=g,negative_moments256=b256,negative_moments1024=b1024,true_masks=';'.join(map(str,sorted(true))),spectral256=';'.join(map(str,sorted(f256))),spectral1024=';'.join(map(str,sorted(f1024))),active=';'.join(map(str,sorted(active)))))
            if kind=='overlap':
                hidden=roots+[FULL]; hidden_oracle={r for r in hidden if pc[r]>=2}; hm=models[:-1]+[('oracle',select(hidden_oracle),hidden_oracle,False)]
                rows.extend(assessment('hidden_global',g,hidden,hm))
        print('finished',kind,flush=True)
    for name,data in [('graphs.csv',rows),('calibration.csv',diag)]:
        with open(base/name,'w',newline='') as f:
            writer=csv.DictWriter(f,fieldnames=data[0].keys()); writer.writeheader(); writer.writerows(data)
    summary={'seed':SEED,'graphs_per_regime':G,'base_independent_graphs':3*G,'paired_hidden_graphs':G,'calibration_passive':CAL,'calibration_active_reads':2*PROBES*5,'trials_per_graph_per_regime':TRIAL,'total_test_scenarios':4*G*4*TRIAL,'method_evaluations':len(rows)*4*TRIAL,'threshold':THRESH,'analytical_checks':exact_checks(),'groups':{}}
    for kind in ['disjoint','overlap','global','hidden_global']:
        summary['groups'][kind]={}
        for method in ['random5','correlation5','spectral256','spectral1024','active240','oracle']:
            a=[r for r in rows if r['kind']==kind and r['method']==method]
            d={k:sum(r[k] for r in a) for k in ['root_true','root_tp','root_fp','root_fn','exact_root','certified','truly_robust']+[f'{label}_{k}' for label in ['single','double','single_noise','nominal_noise'] for k in ['correct','wrong','abstain']]}
            d['selected_graphs']=sum(bool(r['size']) for r in a); d['avg_selected_size']=sum(r['size'] for r in a)/max(1,d['selected_graphs']); d['false_certificates']=sum(r['certified'] and not r['truly_robust'] for r in a); d['common_wrong']=sum(r['common_result']==1 for r in a);d['common_abstain']=sum(r['common_result']==-1 for r in a);d['oracle_min_hist']={str(k):sum(r['oracle_size']==k for r in a) for k in range(13)}; d['oracle_majority_hist']={str(k):sum(r['oracle_majority_size']==k for r in a) for k in range(13)}
            summary['groups'][kind][method]=d
    summary['elapsed_seconds']=time.perf_counter()-t
    (base/'summary.json').write_text(json.dumps(summary,indent=2)); print(json.dumps({k:v for k,v in summary.items() if k!='groups'},indent=2))
    for k,gg in summary['groups'].items():
        print(k)
        for m,d in gg.items(): print(m,'exact',d['exact_root'],'sel',d['selected_graphs'],'robust',d['truly_robust'],'false cert',d['false_certificates'],'single',d['single_correct'],d['single_wrong'],d['single_abstain'],'commonwrong',d['common_wrong'],'avg size',d['avg_selected_size'])
        print('min',gg['oracle']['oracle_min_hist'],'majority',gg['oracle']['oracle_majority_hist'])
if __name__=='__main__': main()
