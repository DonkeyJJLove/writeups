import numpy as np
import itertools, math, json, csv, time
from collections import defaultdict, deque
from pathlib import Path
from fractions import Fraction
ROOT=Path(__file__).resolve().parent
SEED=20261203
rng=np.random.default_rng(SEED)
start=time.perf_counter()
# Four letters (intervention a, output y). Joint kernels in units 1/32.
# Initial vectors also have denominator 32.
def build(m,q,k):
    n=(1<<m)*k
    M=np.zeros((4,n,n),dtype=np.int64)
    for a in range(2):
        for h in range(1<<m):
            par=h.bit_count()%2
            for c in range(2):
                w=4*(q[a] if c!=par else 8-q[a])
                nh=((h<<1)|c)&((1<<m)-1)
                for j in range(k):
                    M[2*a+c,h*k+j,nh*k:nh*k+k]=rng.multinomial(w,[1/k]*k) if k>1 else [w]
    perm=rng.permutation(n)
    M=M[:,perm][:,:,perm]
    alpha=np.full(n,32//n,dtype=np.int64)
    assert alpha.sum()==32 and np.all(M.reshape(2,2,n,n).sum(axis=(1,3))==32)
    return M,alpha
models=[]
for m,q0,q1,k in itertools.product((1,2,3),(1,2,4,6,7),(1,2,4,6,7),(1,2,4)):
    M,alpha=build(m,(q0,q1),k)
    models.append(dict(m=m,q0=q0,q1=q1,k=k,M=M,alpha=alpha))
# Exact signatures: common denominator 32^(d+1), all 4^d words.
for mo in models:
    vec=mo['alpha'][None,:]
    sig=[]
    for d in range(1,5):
        vec=np.einsum('ij,ajk->iak',vec,mo['M']).reshape(-1,len(mo['alpha']))
        sig.append(tuple(int(v) for v in vec.sum(axis=1)))
    mo['sig']=sig
classes=[]
for d in range(4):
    groups=defaultdict(list)
    for i,mo in enumerate(models): groups[mo['sig'][d]].append(i)
    classes.append(groups)
# Exact independent reachable linear-space test over Q.
def primitive(x):
    g=math.gcd(*x)
    return [v//g for v in x] if g>1 else x

def equivalent(A,B):
    n=len(A['alpha']); m=len(B['alpha'])
    init=[int(v) for v in A['alpha']]+[-int(v) for v in B['alpha']]
    mat=[]
    for a in range(4):
        mat.append([[(j,int(v)) for j,v in enumerate(row) if v] for row in A['M'][a]]+
                   [[(n+j,int(v)) for j,v in enumerate(row) if v] for row in B['M'][a]])
    queue=deque([(primitive(init),())]); basis={}; visits=0
    while queue:
        v,word=queue.popleft(); visits+=1
        if sum(v)!=0: return False,len(basis),visits,word
        w=v.copy()
        for j,b in sorted(basis.items()):
            if w[j]:
                p,c=b[j],w[j]
                w=primitive([p*x-c*y for x,y in zip(w,b)])
        j=next((i for i,x in enumerate(w) if x),None)
        if j is None: continue
        basis[j]=primitive(w)
        for a in range(4):
            u=[0]*(n+m)
            for i,x in enumerate(v):
                if x:
                    for z,t in mat[a][i]:u[z]+=x*t
            queue.append((primitive(u),word+(a,)))
    return True,len(basis),visits,None
# Verify all within-class pairs, and shortest explicit witnesses for other pairs.
pairs=[]; span_visits=0; span_pairs=0; max_rank=0
for i,j in itertools.combinations(range(len(models)),2):
    A,B=models[i],models[j]
    depth=next((d+1 for d in range(4) if A['sig'][d]!=B['sig'][d]),None)
    if depth is None:
        eq,rank,vis,w=equivalent(A,B)
        assert eq,(i,j,w)
        span_visits+=vis; span_pairs+=1; max_rank=max(rank,max_rank)
        pairs.append((i,j,0,''))
    else:
        k=next(k for k,(a,b) in enumerate(zip(A['sig'][depth-1],B['sig'][depth-1])) if a!=b)
        word=[]
        for _ in range(depth): word.append(str(k%4)); k//=4
        pairs.append((i,j,depth,''.join(word[::-1])))
sel=rng.choice([i for i,p in enumerate(pairs) if p[2]],size=1000,replace=False)
for ix in sel:
    i,j,d,_=pairs[ix]; eq,rank,vis,w=equivalent(models[i],models[j]); assert not eq and len(w)==d
    span_visits+=vis; span_pairs+=1; max_rank=max(max_rank,rank)
# Dense encoding estimate: 6-bit dimension and probability weights, denominator fixed.
size=lambda n:6+6*n+24*n*n
raw=sum(size(len(m['alpha'])) for m in models)
reps=[min(g,key=lambda i:len(models[i]['alpha'])) for g in classes[-1].values()]
dictbits=sum(size(len(models[i]['alpha'])) for i in reps)
refbits=math.ceil(math.log2(len(reps)))*len(models)
individual=sum(size(min(len(models[i]['alpha']) for i in classes[-1][m['sig'][-1]])) for m in models)
# Exact event probability by integer dynamic programming (run of L ones).
def exact_risk(m,q,policy,H,L):
    D={(h,0):1 for h in range(1<<m)}
    mask=(1<<m)-1
    for t in range(H):
        E=defaultdict(int)
        for (h,r),v in D.items():
            a=(h&1) if policy=='feedback' and t else 0
            par=h.bit_count()%2
            for y in (0,1):
                rr=r+1 if y else 0
                if rr<L: E[((h<<1)|y)&mask,rr]+=v*(q[a] if y!=par else 8-q[a])
        D=E
    den=(1<<m)*8**H
    return Fraction(den-sum(D.values()),den)
profiles=[('m1_persist',1,1,1,'fixed'),('iid',1,4,4,'fixed'),('m1_altern',1,7,7,'fixed'),('m2_low',2,1,1,'fixed'),('m2_high',2,7,7,'fixed'),('m3_low',3,7,7,'fixed'),('m3_high',3,1,1,'fixed'),('m2_feedback_low',2,7,1,'feedback'),('m2_feedback_high',2,1,7,'feedback')]
parity=np.array([i.bit_count()%2 for i in range(8)],dtype=np.uint8)
results=[]
mcstart=time.perf_counter()
for idx,(name,m,q0,q1,policy) in enumerate(profiles):
    counts={8:[],12:[]}; H=128
    for seed in (SEED+1000+idx,SEED+2000+idx):
        gen=np.random.default_rng(seed); N=100000
        h=gen.integers(0,1<<m,N,dtype=np.uint8); run=np.zeros(N,dtype=np.uint8); maxrun=run.copy()
        for t in range(H):
            qa=np.where(h&1,q1,q0) if policy=='feedback' and t else q0
            y=parity[h]^(gen.integers(0,8,N,dtype=np.uint8)<qa)
            h=((h<<1)|y)&((1<<m)-1)
            run=(run+1)*y; maxrun=np.maximum(run,maxrun)
        for L in counts:counts[L].append(int(np.count_nonzero(maxrun>=L)))
    for L,cc in counts.items():
        ex=exact_risk(m,(q0,q1),policy,H,L)
        total=sum(cc); n=200000; ph=total/n; z=1.959963984540054
        denom=1+z*z/n; center=(ph+z*z/(2*n))/denom; half=z*math.sqrt(ph*(1-ph)/n+z*z/(4*n*n))/denom
        results.append(dict(profile=name,order=m,q0=q0,q1=q1,policy=policy,horizon=H,run_length=L,exact=float(ex),exact_fraction=str(ex),mc_count=total,mc_n=n,mc_cohorts=cc,mc_rate=ph,wilson95=[max(0,center-half),min(1,center+half)],zero_one_sided95_upper=(1-0.05**(1/n) if total==0 else None)))
# Independent exact check by complete enumeration at horizon 8, event length 3.
for name,m,q0,q1,policy in profiles:
    H=8; L=3; bad=0
    for init in range(1<<m):
        for ys in itertools.product((0,1),repeat=H):
            h=init; p=1
            for t,y in enumerate(ys):
                a=(h&1) if policy=='feedback' and t else 0
                p*= (q0,q1)[a] if y!=h.bit_count()%2 else 8-(q0,q1)[a]
                h=((h<<1)|y)&((1<<m)-1)
            if '111' in ''.join(map(str,ys)):bad+=p
    assert Fraction(bad,(1<<m)*8**H)==exact_risk(m,(q0,q1),policy,H,L)
summary=dict(seed=SEED,models=len(models),pairs=len(pairs),classes_by_depth=[len(c) for c in classes],equivalent_pairs=sum(p[2]==0 for p in pairs),independent_span_pairs=span_pairs,span_vector_visits=span_visits,max_span_rank=max_rank,shortest_witness_counts={str(d):sum(p[2]==d for p in pairs) for d in range(5)},encoding={'raw_bits':raw,'individual_smallest_rep_bits':individual,'dictionary_bits':dictbits,'index_bits':refbits,'total_bits':dictbits+refbits},mc_trajectories=len(profiles)*200000,mc_steps=len(profiles)*200000*128,mc_seconds=time.perf_counter()-mcstart,risk_results=results,exact_risk_horizon8_checks=len(profiles),wall_seconds=time.perf_counter()-start)
with open(ROOT/'summary.json','w') as f:json.dump(summary,f,indent=2)
with open(ROOT/'pairs.csv','w') as f:
    w=csv.writer(f);w.writerow(['model_a','model_b','shortest_distinguishing_length_zero_if_equiv','word_base4_2a_plus_y']);w.writerows(pairs)
with open(ROOT/'models.json','w') as f:json.dump([{k:(v.tolist() if isinstance(v,np.ndarray) else v) for k,v in m.items() if k!='sig'} for m in models],f,separators=(',',':'))
with open(ROOT/'dictionary.json','w') as f:json.dump([{'representative':min(g,key=lambda i:len(models[i]['alpha'])),'members':g} for g in classes[-1].values()],f,indent=2)
print(json.dumps({k:v for k,v in summary.items() if k!='risk_results'},indent=2))
for r in results: print(r['profile'],r['run_length'],r['exact'],r['mc_count'],r['wilson95'])
