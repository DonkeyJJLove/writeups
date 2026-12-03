import itertools, json, time, math, csv
from pathlib import Path
from collections import deque
from fractions import Fraction
import numpy as np
from numba import njit
ROOT=Path(__file__).resolve().parent
H,L=128,12
SEED=20261203
# Explicit automaton for the event, retaining initial latent history even before first output.
ST=[(h,0) for h in range(8)]+[(h,1) for h in (1,3,5,7)]+[(h,2) for h in (3,7)]+[(7,r) for r in range(3,L)]
S=len(ST); idx={x:i for i,x in enumerate(ST)}
nxt=np.array([[idx[((2*h)%8,0)], S if r+1>=L else idx[((2*h+1)%8,r+1)]] for h,r in ST],dtype=np.int64)
HS=np.array([h for h,r in ST],dtype=np.int64)

@njit
def bound(p,radius,steps=128):
    lo=np.empty(S); hi=np.empty(S)
    for i in range(S):
        h=HS[i]; v=p[h%4] if h>=4 else 1-p[h%4]
        lo[i]=max(0.,v-radius);hi[i]=min(1.,v+radius)
    a=np.zeros(S+1);b=np.zeros(S+1);a[S]=1.;b[S]=1.
    for t in range(steps):
        for i in range(S):
            v0=a[nxt[i,0]];v1=a[nxt[i,1]]
            w=hi[i] if v1>=v0 else lo[i]
            b[i]=(1-w)*v0+w*v1
        a,b=b,a
    return a[:8].sum()/8.

@njit
def grid_bounds(P,radius):
    vals=np.empty(len(P))
    for i in range(len(P)): vals[i]=bound(P[i],radius)
    return vals

def exact(q,radius,den=100,steps=H):
    # Independent reference, direct integer backward recursion over every (history,run) state.
    D={(h,r):0 for h in range(8) for r in range(L)}; scale=1
    for t in range(steps):
        E={}
        for h,r in D:
            v0=D[((2*h)%8,0)]; v1=scale if r==L-1 else D[((2*h+1)%8,r+1)]
            w=q[h%4] if h>=4 else den-q[h%4]
            lo=max(0,w-radius); hi=min(den,w+radius)
            E[h,r]=max((den-lo)*v0+lo*v1,(den-hi)*v0+hi*v1)
        D=E;scale*=den
    return Fraction(sum(D[h,0] for h in range(8)),8*scale)

@njit
def nearest(safe, side):
    # Multi-source BFS on four-dimensional grid. All moves cost one step in L1.
    n=len(safe); source=np.full(n,-1,np.int32); dist=np.full(n,-1,np.int16); queue=np.empty(n,np.int32); end=0
    for i in range(n):
        if safe[i]: source[i]=i;dist[i]=0;queue[end]=i;end+=1
    begin=0
    strides=np.array([side**3,side**2,side,1])
    while begin<end:
        i=queue[begin]; begin+=1
        for stride in strides:
            v=(i//stride)%side
            for sign in (-1,1):
                if v+sign<0 or v+sign>=side: continue
                j=i+sign*stride
                if dist[j]<0:
                    dist[j]=dist[i]+1;source[j]=source[i];queue[end]=j;end+=1
    return source,dist

def wilson(x,n):
    z=1.959963984540054; p=x/n;d=1+z*z/n;c=(p+z*z/(2*n))/d;h=z*math.sqrt(p*(1-p)/n+z*z/(4*n*n))/d
    return [c-h,c+h]

@njit
def policy(p,radius,steps=128):
    # Choices for a worst-case state/history-aware disturbance, for MC cross-check.
    tab=np.empty((steps,S));a=np.zeros(S+1);b=np.zeros(S+1);a[S]=1.;b[S]=1.
    for t in range(steps):
        for i in range(S):
            h=HS[i];v=p[h%4] if h>=4 else 1-p[h%4]
            v0=a[nxt[i,0]];v1=a[nxt[i,1]]
            w=min(1.,v+radius) if v1>=v0 else max(0.,v-radius)
            tab[steps-1-t,i]=w;b[i]=(1-w)*v0+w*v1
        a,b=b,a
    return tab

def mc(p,radius,seed,n=200000):
    tab=policy(np.array(p),radius)
    rng=np.random.default_rng(seed);st=rng.integers(0,8,n);hits=np.zeros(n,dtype=bool)
    # Keep absorbing trajectories absorbed (nxt extended).
    trans=np.vstack((nxt,[[S,S]]));tab=np.column_stack((tab,np.zeros(H)))
    for t in range(H):
        y=rng.random(n)<tab[t,st]; st=trans[st,y.astype(np.int8)];hits|=st==S
    x=int(hits.sum());return {'n':n,'hits':x,'rate':x/n,'wilson95':wilson(x,n)}

def main():
    start=time.perf_counter();Q=np.array(list(itertools.product(range(0,101,5),repeat=4)),dtype=np.int16);P=Q/100.;rad=.03;tau=.05
    grid_bounds(P[:1],0.);nearest(np.ones(16,dtype=np.bool_),2);policy(P[0],rad)
    t=time.perf_counter();R=grid_bounds(P,0.);B=grid_bounds(P,rad);tgrid=time.perf_counter()-t
    # Strictly away from threshold; conservative guard for numerical DP.
    safe=R<=tau-1e-12;rob=B<=tau-1e-12;assert np.all(~rob|safe)
    a,d=nearest(safe,21);b,e=nearest(rob,21)
    assert np.all(d==np.abs(Q-Q[a]).sum(1)//5) and np.all(e==np.abs(Q-Q[b]).sum(1)//5)
    assert np.all(safe[a]) and np.all(rob[b]);assert np.all(e>=d)
    for dist,ok in [(d,safe),(e,rob)]:
        D=dist.reshape((21,)*4);assert np.all((dist==0)==ok)
        for axis in range(4):assert np.max(np.abs(np.diff(D,axis=axis)))<=1
    bad=~safe;vulnerable=~rob;N=int(bad.sum())
    def rec(i):return dict(q=Q[i].tolist(),risk=float(R[i]),robust=float(B[i]))
    def stat(ids):
        return {'n':int(ids.sum()),'mean_l1_point':float(np.mean(d[ids])*.05),'mean_l1_robust':float(np.mean(e[ids])*.05),'point_robust_failure':int(np.sum(~rob[a[ids]])),'robust_failure':int(np.sum(~rob[b[ids]])),'mean_changed_point':float(np.mean(np.sum(Q[ids]!=Q[a[ids]],axis=1))),'mean_changed_robust':float(np.mean(np.sum(Q[ids]!=Q[b[ids]],axis=1)))}
    # Profile used in stage XX and constrained 1-D family of all-proper-marginal equivalence.
    lineq=np.array([[i,1000-i,1000-i,i] for i in range(1001)],dtype=np.int16);linep=lineq/1000
    LR=grid_bounds(linep,0.);LB=grid_bounds(linep,rad);i0=700
    x=min(np.flatnonzero(LR<=tau-1e-12),key=lambda j:(abs(j-i0),j));y=min(np.flatnonzero(LB<=tau-1e-12),key=lambda j:(abs(j-i0),j))
    # Fine grid exact checks around boundary and representative profiles.
    checks=[]; rng=np.random.default_rng(SEED); near=np.argsort(np.abs(B-tau))[:12]; nearR=np.argsort(np.abs(R-tau))[:12]
    for i in set(rng.choice(len(Q),20,replace=False).tolist()+near.tolist()+nearR.tolist()):
        for radint,arr in [(0,R),(3,B)]:
            f=exact(Q[i].tolist(),radint);err=abs(float(f)-arr[i]);assert err<2e-12;assert (f<=Fraction(1,20))==bool(arr[i]<=tau-1e-12);checks.append(err)
    for j in sorted({i0,x,y,x+1,y+1}):
        for rr,arr in [(0,LR),(30,LB)]:
            f=exact(lineq[j].tolist(),rr,den=1000);assert abs(float(f)-arr[j])<2e-12;assert (f<=Fraction(1,20))==bool(arr[j]<=tau-1e-12);checks.append(abs(float(f)-arr[j]))
    # Independent proof of preserved four-bit proper marginals for all line profiles.
    margchecks=0
    words=np.array(list(itertools.product((0,1),repeat=4)))
    for j in range(len(lineq)):
        weights=np.array([lineq[j,b*2+c] if d==a else 1000-lineq[j,b*2+c] for a,b,c,d in words]);assert weights.sum()==8000
        for k in range(1,4):
            for sub in itertools.combinations(range(4),k):
                for val in itertools.product((0,1),repeat=k):
                    assert weights[np.all(words[:,sub]==val,axis=1)].sum()==8000//(2**k);margchecks+=1
    profiles=[]
    for label,j,rr in [('before',i0,0),('point_nominal',x,0),('point_stress',x,30),('robust_nominal',y,0),('robust_stress',y,30)]:
        v=exact(lineq[j].tolist(),rr,den=1000);sim=mc(linep[j],rr/1000,SEED+len(profiles));profiles.append(dict(label=label,p=linep[j].tolist(),radius=rr/1000,exact=float(v),**sim))
    # outside-model control: mixture of a constant-1 process (1/16) and a 15-cycle covering all other four-bit words.
    cyc=None
    for v in range(1<<15):
        s=format(v,'015b'); z=s+s[:3];w={z[i:i+4] for i in range(15)}
        if len(w)==15 and '1111' not in w:cyc=s;break
    assert cyc is not None
    summary={'seed':SEED,'grid_count':len(Q),'grid_seconds':tgrid,'radius':rad,'threshold':tau,'states':S,'horizon':H,'run':L,'safe_count':int(safe.sum()),'robust_count':int(rob.sum()),'min_threshold_gap_nominal':float(np.min(np.abs(R-tau))),'min_threshold_gap_robust':float(np.min(np.abs(B-tau))),'unsafe':stat(bad),'all_not_robust':stat(vulnerable),'example':{'before':rec(int(np.flatnonzero(np.all(Q==[70,30,30,70],axis=1))[0]))},'line':{'before':i0,'point':int(x),'robust':int(y),'risks':{str(j):{'p':linep[j].tolist(),'risk':float(LR[j]),'robust':float(LB[j])} for j in [i0,x,y,x+1,y+1]},'point_l1':4*abs(x-i0)/1000,'robust_l1':4*abs(y-i0)/1000,'line_grid':len(linep)},'exact_checks':len(checks),'max_error':max(checks),'marginal_checks':margchecks,'MC':profiles,'outside_model':{'cycle':cyc,'risk':.0625,'law':'uniform 4-bit windows'},'total_seconds':time.perf_counter()-start}
    i=int(np.flatnonzero(np.all(Q==[70,30,30,70],axis=1))[0]);summary['example'].update({'point':rec(a[i]),'robust':rec(b[i]),'cost_point':float(d[i]*.05),'cost_robust':float(e[i]*.05)})
    np.savez_compressed(ROOT/'results.npz',q=Q,nominal=R,robust=B,point_repair=a,robust_repair=b,point_steps=d,robust_steps=e,line_q=lineq,line_nominal=LR,line_robust=LB)
    with open(ROOT/'summary.json','w') as f:json.dump(summary,f,indent=2)
    print(json.dumps(summary,indent=2))
if __name__=='__main__':main()
