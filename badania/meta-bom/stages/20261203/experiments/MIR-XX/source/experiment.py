import numpy as np, itertools, json, time, math, csv
from pathlib import Path
from collections import defaultdict
from fractions import Fraction
from numba import njit
from scipy.optimize import brentq
ROOT=Path(__file__).resolve().parent
H,L=128,12
SEED=20261203
@njit
def risk(p,H=128,L=12):
    # First 3 bits uniform; states 0..6: suffix; states 7..L+3: trailing run i-4.
    a=np.zeros(L+4); b=np.zeros(L+4); a[:8]=1/8; hit=0.
    for t in range(3,H):
        b[:]=0.
        for h in range(7):
            v=a[h]; prob=p[h%4] if h>=4 else 1-p[h%4]
            b[(2*h)%8]+=v*(1-prob); b[(2*h+1)%8]+=v*prob
        for i in range(7,L+4):
            v=a[i]; b[6]+=v*(1-p[3])
            if i==L+3: hit+=v*p[3]
            else: b[i+1]+=v*p[3]
        a,b=b,a
    return hit
@njit
def grid_risk(P,H,L):
    out=np.empty(len(P))
    for i in range(len(P)):out[i]=risk(P[i],H,L)
    return out

def exact_risk(q0,q1=None,policy='fixed',H=128,L=12,den=20):
    # Independent DP, integer arithmetic, with full 3-bit history and observed run.
    q1=q0 if q1 is None else q1
    D={(h,0):1 for h in range(8)}; hit=0
    for t in range(H):
        E=defaultdict(int); hit*=den
        for (h,r),v in D.items():
            q=q0 if policy=='fixed' or (policy=='alternate' and t%2==0) or (policy=='feedback' and (not t or not(h&1))) else q1
            w=q[h%4] if h>=4 else den-q[h%4]
            for y,weight in [(0,den-w),(1,w)]:
                nr=r+1 if y else 0
                if nr>=L:hit+=v*weight
                else:E[((2*h+y)%8,nr)]+=v*weight
        D=E
    denominator=8*den**H
    assert hit+sum(D.values())==denominator
    return Fraction(hit,denominator)

def ub(p,H=128,L=12):
    return p**(L-3)*(1+(H-L)*(1-p))/8

def wilson(x,n):
    z=1.959963984540054; r=x/n; d=1+z*z/n
    c=(r+z*z/(2*n))/d; h=z*math.sqrt(r*(1-r)/n+z*z/(4*n*n))/d
    return [max(0,c-h),min(1,c+h)]

def mc(q0,q1,policy,seed,n,H=128,L=12,den=20):
    rng=np.random.default_rng(seed); h=rng.integers(0,8,n,dtype=np.uint8)
    r=np.zeros(n,dtype=np.uint8); hit=np.zeros(n,dtype=bool)
    q0=np.array(q0,dtype=np.int16);q1=np.array(q1,dtype=np.int16)
    for t in range(H):
        q=q0[h%4]
        if policy=='alternate' and t%2: q=q1[h%4]
        elif policy=='feedback' and t:q=np.where(h&1,q1[h%4],q)
        w=np.where(h>=4,q,den-q)
        y=rng.integers(0,den,n,dtype=np.uint8)<w
        h=(2*h+y)%8; r=(r+1)*y;hit|=(r>=L)
    return int(hit.sum())

def main():
    I=np.array(list(itertools.product(range(21),repeat=4)),dtype=np.int8); P=I/20
    risk(np.full(4,.5)); grid_risk(P[:1],H,L)
    start=time.perf_counter(); R=grid_risk(P,H,L); grid_sec=time.perf_counter()-start
    assert np.all(R>=0) and np.all(R<=1+1e-12)
    delta=np.abs(I.astype(np.int16)-10)
    linf=delta.max(1); l1=delta.sum(1); l0=(delta>0).sum(1)
    assert np.all(R<=ub(P[:,3])+1e-12)
    baseline=float(risk(np.full(4,.5)))
    rng=np.random.default_rng(SEED); checks=set(rng.choice(len(I),size=200,replace=False).tolist())
    def record(ix):
        checks.add(int(ix));return {'q':I[ix].tolist(),'p':P[ix].tolist(),'risk':float(R[ix]),'linf':float(linf[ix]/20),'l1':float(l1[ix]/20),'l0':int(l0[ix]),'tv4':float(l1[ix]/80)}
    targets=[]; peakp=(L-3)*(H-L+1)/((H-L)*(L-3+1))
    for tau in [.02,.05,.1,.25,.5,.75,.9]:
        ids=np.flatnonzero(R>=tau-1e-14)
        if not len(ids):
            targets.append({'target':tau,'grid_reachable':False,'analytic_upper':ub(peakp)});continue
        res={'target':tau,'grid_reachable':True,'count':int(len(ids))}
        for name,cost,t1,t2 in [('linf',linf,l0,l1),('l1',l1,l0,linf),('l0',l0,l1,linf)]:
            ix=ids[np.lexsort((-R[ids],t2[ids],t1[ids],cost[ids]))[0]]
            res[name]=record(ix)
        lowp=brentq(lambda p:ub(p)-tau,0,peakp) if tau<ub(peakp) else None
        res['continuous_linf_lower_bound']=max(0,lowp-.5) if lowp is not None else None
        vals=np.linspace(.5,.999,500); f=lambda p:risk(np.array([.5,.5,.5,p]),H,L)-tau
        rr=None
        for a,b in zip(vals[:-1],vals[1:]):
            if f(a)<0 and f(b)>=0:rr=brentq(f,a,b,xtol=1e-13);break
        if rr is not None:
            q11=math.ceil(rr*1000000); ex=exact_risk([500000]*3+[q11],den=1000000)
            if ex>=Fraction(str(tau)):
                res['single_coordinate_continuous_witness']={'p11':q11/1000000,'linf':q11/1000000-.5,'tv4':(q11/1000000-.5)/4,'risk':float(ex)}
        targets.append(res)
    radius=[]
    for d in range(11):
        ids=np.flatnonzero(linf<=d)
        radius.append({'radius':d/20,'count':int(len(ids)),'max':record(ids[np.argmax(R[ids])]),'min':record(ids[np.argmin(R[ids])]),'continuous_upper':ub(min(.5+d/20,peakp))})
    by_p=[]
    for v in range(21):
        ids=np.flatnonzero(I[:,3]==v); z=np.flatnonzero(np.all(I[:,:3]==10,axis=1)&(I[:,3]==v))[0]
        by_p.append({'p11':v/20,'max':record(ids[np.argmax(R[ids])]),'min':record(ids[np.argmin(R[ids])]),'one_axis':record(z),'union_bound':ub(v/20)})
    station_checks=0
    for s in range(4):
        for y in range(2):
            w0=I[:,s] if not y else 20-I[:,s];w1=20-I[:,s] if not y else I[:,s]
            assert np.all(w0+w1==20);station_checks+=len(I)
    gmax=record(int(np.argmax(R)));gmin=record(int(np.argmin(R)))
    maxerr=0.
    for i in sorted(checks):
        ex=exact_risk(I[i].astype(int).tolist()); err=abs(float(ex)-R[i]);maxerr=max(err,maxerr);assert err<2e-12
    for j in rng.choice(len(I),size=12,replace=False):
        q=I[j].astype(int).tolist(); Hs=8; Ls=5; total=0
        for bits in itertools.product((0,1),repeat=Hs):
            if '1'*Ls not in ''.join(map(str,bits)):continue
            h=bits[0]*4+bits[1]*2+bits[2]; w=1
            for y in bits[3:]:
                prob=q[h%4] if h>=4 else 20-q[h%4];w*=prob if y else 20-prob;h=(h*2+y)%8
            total+=w
        assert Fraction(total,8*20**(Hs-3))==exact_risk(q,H=Hs,L=Ls)
    summary={'seed':SEED,'grid_step':.05,'grid_size':len(I),'horizon':H,'run_length':L,'grid_seconds':grid_sec,'baseline':baseline,'targets':targets,'radius':radius,'by_p11':by_p,'exact_fraction_checks':len(checks),'max_abs_discrepancy':maxerr,'stationary_column_checks':station_checks,'brute_force_short_horizon_checks':12,'analytic_global_union_upper':ub(peakp),'analytic_peak_p':peakp,'global_max':gmax,'global_min':gmin}
    np.savez_compressed(ROOT/'grid.npz',q=I,risk=R)
    with open(ROOT/'summary.json','w') as f:json.dump(summary,f,indent=2)
    print('BASELINE',baseline,'GRID',grid_sec,'CHECKS',len(checks),maxerr,'GLOBAL',gmax)
    print('TARGETS',json.dumps(targets));print('RADIUS',[(v['radius'],v['max']['risk'],v['min']['risk'],v['max']['p']) for v in radius]);print('FIXED P',[(v['p11'],v['min']['risk'],v['max']['risk'],v['one_axis']['risk']) for v in by_p])
if __name__=='__main__':main()
