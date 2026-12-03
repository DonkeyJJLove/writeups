import numpy as np, json, csv, time, math
from pathlib import Path
from numba import njit
from scipy.optimize import brentq
ROOT=Path(__file__).resolve().parent
# bit 0 is most recent; sign at the all-ones history is +1
PROFILES=[('nominal',[7],[.04]),('parameter',[7],[.22]),('structure3',[5],[.22]),('memory6',[37],[.22]),('memory10',[531],[.22]),('two_modes',[32,63],[.15,.15]),('four_modes',[32,35,45,63],[.075]*4),('outside13',[4096|37],[.24])]
N=200; B=6; W=1024; AUDIT=16384; K=10; ALPHA=.01; DRIFT=.02; H=128; RUN=12
@njit
def sign(s,m):
    z=m & (~s); a=1
    while z:
        a=-a; z &= z-1
    return a
@njit
def transform(a):
    h=1
    while h<len(a):
        for i in range(0,len(a),2*h):
            for j in range(i,i+h):
                x=a[j];y=a[j+h];a[j]=x+y;a[j+h]=x-y
        h*=2
@njit
def coeff(a,n):
    transform(a)
    for i in range(len(a)): a[i]=a[i]*sign(0,i)/(2*n)
    return a
@njit
def gen(seed,masks,ds,n):
    np.random.seed(seed)
    scores=np.zeros((n,B,3)); audits=np.zeros((n,1<<K)); changes=np.zeros(n,np.int64)
    limits=(8,64,1024)
    for j in range(n):
        change=np.random.randint(2,4); changes[j]=change; s=np.random.randint(8192)
        for b in range(B):
            a=np.zeros(1<<K)
            for t in range(W):
                p=.5
                if b<change: p+=.04*sign(s,7)
                else:
                    for i in range(len(masks)): p+=ds[i]*sign(s,masks[i])
                y=int(np.random.random()<p); a[s&1023]+=2*y-1; s=((s<<1)|y)&8191
            c=coeff(a,W); c[7]-=.04
            for i in range(3): scores[j,b,i]=np.max(np.abs(c[1:limits[i]]))
        a=np.zeros(1<<K)
        for t in range(AUDIT):
            s=np.random.randint(8192); p=.5
            for i in range(len(masks)):p+=ds[i]*sign(s,masks[i])
            y=int(np.random.random()<p); a[s&1023]+=2*y-1
        audits[j]=coeff(a,AUDIT)
    return scores,audits,changes
@njit
def iid_risk(p):
    a=np.zeros(RUN);a[0]=1.;hit=0.
    for t in range(H):
        hit+=a[-1]*p
        b=np.zeros(RUN);b[0]=np.sum(a)*(1-p)
        for j in range(1,RUN):b[j]=a[j-1]*p
        a=b
    return hit
PSTAR=brentq(lambda p:iid_risk(p)-.05,.5,.9); TARGET=PSTAR-.002
# repair: replace next actual bit with an independent Bernoulli(t), probability r;
# feedback the resulting bit into the mechanism. Derive r by interval feasibility.
@njit
def action(f,e,target):
    L=max(0.,.5+f-e); U=min(1.,.5+f+e); l=1-target;u=target
    r=0.
    if U>L:r=max(r,1-(u-l)/(U-L))
    if U>u:r=max(r,(U-u)/U)
    if L<l:r=max(r,(l-L)/(1-L))
    r=min(1.,r+1e-12)
    if r<1e-10:return 0.,.5
    tlo=max(0.,(l-(1-r)*L)/r);thi=min(1.,(u-(1-r)*U)/r)
    return r,(tlo+thi)/2
@njit
def build_policy(masks,cs,e,states,target):
    r=np.empty(states);t=np.empty(states)
    for s in range(states):
        f=0.
        for i in range(len(masks)):f+=cs[i]*sign(s,masks[i])
        r[s],t[s]=action(f,e,target)
    return r,t
@njit
def verify(masks,ds,r,t,states,drift):
    upper=0.;lower=1.; avg=0.; ps=np.empty(states)
    for s in range(states):
        p=.5
        for i in range(len(masks)):p+=ds[i]*sign(s,masks[i])
        i=s&(len(r)-1); q=(1-r[i])*p+r[i]*t[i];ps[s]=q
        upper=max(upper,(1-r[i])*min(1.,p+drift)+r[i]*t[i]);lower=min(lower,(1-r[i])*max(0.,p-drift)+r[i]*t[i]);avg+=r[i]
    return upper,lower,avg/states,ps
@njit
def risk_dp(p):
    # starts with uniform history and zero run counter; event counts future bits only
    S=len(p);a=np.zeros((S,RUN));a[:,0]=1./S;hit=0.
    for _ in range(H):
        b=np.zeros((S,RUN))
        for s in range(S):
            z=(2*s)&(S-1);o=z|1
            for j in range(RUN):
                v=a[s,j];b[z,0]+=v*(1-p[s]);
                if j+1==RUN:hit+=v*p[s]
                else:b[o,j+1]+=v*p[s]
        a=b
    return hit
@njit
def mc(p,seed,n):
    np.random.seed(seed);hits=0
    for i in range(n):
        s=np.random.randint(len(p)); run=0;hit=False
        for j in range(H):
            y=int(np.random.random()<p[s]);s=((s<<1)|y)&(len(p)-1)
            run=run+1 if y else 0
            if run>=RUN:hit=True
        hits+=hit
    return hits

def policy(c,k,smax):
    c=c[:1<<k]; eps=math.sqrt(math.log(2*(len(c)-1)/ALPHA)/(2*AUDIT))
    ids=np.flatnonzero(np.abs(c[1:])>eps)+1
    if len(ids)>smax: return None,ids,eps,None
    rest=np.delete(np.abs(c[1:]),ids-1); missing=smax-len(ids)
    e=len(ids)*eps+sum(np.sort(rest)[-missing:]+eps) if missing else len(ids)*eps
    r,t=build_policy(ids,c[ids],e+DRIFT,1<<k,TARGET)
    return (r,t),ids,eps,float(e)

def main():
    start=time.perf_counter(); seeds=[221203,221204]; cal=[]
    for seed in seeds:
        scores,_,_=gen(seed+999,np.array([7]),np.array([.04]),500);cal.append(scores.max(axis=1))
    thresholds=np.quantile(np.concatenate(cal),.99,axis=0,method='higher')
    rows=[];examples=[]
    for seed in seeds:
      for pi,(name,m,d) in enumerate(PROFILES):
        masks=np.array(m,np.int64); ds=np.array(d,float); scores,audits,ch=gen(seed+10000*pi,masks,ds,N)
        states=1<<max(int(max(m)).bit_length(),K)
        actual_r=np.zeros(1);actual_t=np.array([.5]);_,_,_,rawp=verify(masks,ds,actual_r,actual_t,states,DRIFT)
        for j in range(N):
          for i,(k,smax) in enumerate([(3,2),(6,2),(10,2),(10,4)]):
            col={3:0,6:1,10:2}[k]; alarms=np.flatnonzero(scores[j,:,col]>thresholds[col]);first=int(alarms[0]) if len(alarms) else -1
            pol,ids,eps,e=policy(audits[j],k,smax)
            exact_support=set(ids.tolist())==set(m)
            row=dict(seed=seed,profile=name,case=j,k=k,smax=smax,change=int(ch[j]),alarm=first,exact_support=int(exact_support),selected=';'.join(map(str,ids)),certified=int(pol is not None),eps=eps,error_bound=e)
            if pol is not None:
                upper,lower,cost,p=verify(masks,ds,*pol,states,DRIFT)
                row.update(upper=float(upper),lower=float(lower),cost=float(cost),envelope_ok=int(upper<=PSTAR+1e-10 and lower>=1-PSTAR-1e-10))
                if j==0 and seed==seeds[0]:
                    # exact risk for nominal and worst upward disturbance in each state (not necessarily exact worst risk)
                    nominal=risk_dp(p); base=risk_dp(rawp)
                    examples.append(dict(profile=name,k=k,smax=smax,base=base,repaired=nominal,upper=upper,cost=cost,selected=ids.tolist(),mc=mc(p,seed+pi*11+i,20000),mc_n=20000))
            rows.append(row)
    fields=list(dict.fromkeys(k for row in rows for k in row));
    with open(ROOT/'trials.csv','w') as f:w=csv.DictWriter(f,fieldnames=fields);w.writeheader();w.writerows(rows)
    summary=[]
    for name,_,_ in PROFILES:
      for k,smax in [(3,2),(6,2),(10,2),(10,4)]:
        rr=[r for r in rows if r['profile']==name and r['k']==k and r['smax']==smax]; cc=[r for r in rr if r['certified']]; alarms=[r for r in rr if r['alarm']>=r['change']]; early=[r for r in rr if 0<=r['alarm']<r['change']]
        summary.append(dict(profile=name,k=k,smax=smax,n=len(rr),alarm_after=len(alarms),alarm_any=sum(r['alarm']>=0 for r in rr),alarm_early=len(early),median_delay=float(np.median([r['alarm']-r['change'] for r in alarms])) if alarms else None,support=sum(r['exact_support'] for r in rr),issued=len(cc),envelope_ok=sum(r['envelope_ok'] for r in cc),mean_cost=float(np.mean([r['cost'] for r in cc])) if cc else None))
    # globally known amplitude bound .30 nominal + .02 drift (only if this physical bound is independently valid)
    universal_r=1-(TARGET-.5)/(.30+DRIFT)
    out=dict(pstar=PSTAR,target=TARGET,thresholds=thresholds.tolist(),alpha=ALPHA,drift=DRIFT,universal_r=universal_r,summary=summary,examples=examples,seconds=time.perf_counter()-start)
    (ROOT/'summary.json').write_text(json.dumps(out,indent=2));print(json.dumps(out,indent=2))
if __name__=='__main__':main()
