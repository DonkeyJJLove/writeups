import json,csv,time,math
from pathlib import Path
from fractions import Fraction
import numpy as np
from numba import njit
OUT=Path(__file__).resolve().parent
H=128; RUN=12
MODES=['nominal','reset','read','report','mixed','harm']
ARMS=['control','read_only','reset_only','full_8','full_32']
def schedule(mode,p0,p1,L,arm,h=H,period_override=None):
    p0,p1=float(p0),float(p1)
    read=arm in (1,3,4); reset=arm in (2,3,4)
    period=period_override or (32 if arm==4 else 8)
    age=0; signal=0; p=[]; q=[]
    for t in range(h):
        if t%period==0:
            if read: signal=8
            if reset and mode in ('reset','mixed'): age=0
        pt=p1 if age>=L and mode in ('reset','read','report','mixed') else p0
        if mode=='read' and signal>0: pt=p0
        if mode=='harm' and signal>0: pt=p1
        qt=p0 if mode in ('report','mixed') and signal>0 else pt
        p.append(pt); q.append(qt)
        age+=1; signal=max(0,signal-1)
    return np.array(p),np.array(q)
def risk(ps,exact=False):
    z=Fraction(0) if exact else 0.; one=Fraction(1) if exact else 1.
    v=[one]+[z]*(RUN-1); hit=z
    for p in ps:
        if exact: p=Fraction(str(p))
        hit+=v[-1]*p
        v=[sum(v)*(one-p)]+[p*x for x in v[:-1]]
    return hit
@njit
def simulate(p,q,n,seed):
    # Paired counterfactuals use identical exogenous uniforms per step.
    np.random.seed(seed)
    arms,T=p.shape
    hist=np.zeros(1<<(2*arms),np.int64)
    runx=np.empty(arms,np.int64); runy=np.empty(arms,np.int64)
    for i in range(n):
        runx[:]=0; runy[:]=0; mask=0
        for t in range(T):
            u=np.random.random()
            for a in range(arms):
                runx[a]=runx[a]+1 if u<p[a,t] else 0
                runy[a]=runy[a]+1 if u<q[a,t] else 0
                if runx[a]>=RUN: mask|=1<<(2*a)
                if runy[a]>=RUN: mask|=1<<(2*a+1)
        hist[mask]+=1
    return hist
def stats(hist,a,b):
    n=int(hist.sum()); ids=np.arange(len(hist)); x=(ids>>a)&1; y=(ids>>b)&1
    nx=int(hist[x==1].sum()); ny=int(hist[y==1].sum()); plus=int(hist[(x==1)&(y==0)].sum()); minus=int(hist[(x==0)&(y==1)].sum())
    d=(plus-minus)/n
    se=math.sqrt(max(0.,((plus+minus)/n-d*d)/(n-1)))
    return dict(n=n,a=nx,b=ny,plus=plus,minus=minus,difference=d,se=se,low=d-1.96*se,high=d+1.96*se)
def wilson(k,n):
    p=k/n; z=1.959963984540054; den=1+z*z/n
    c=(p+z*z/(2*n))/den; r=z*math.sqrt(p*(1-p)/n+z*z/(4*n*n))/den
    return c-r,c+r
def run_profile(mode,p0,p1,L,n,seed,arms=5,exact=False):
    pq=[schedule(mode,p0,p1,L,a) for a in range(arms)]
    p=np.stack([z[0] for z in pq]); q=np.stack([z[1] for z in pq]); hist=simulate(p,q,n,seed)
    rows=[]
    for a in range(arms):
        s=stats(hist,2*a,2*a+1); rx=risk(p[a],exact); ry=risk(q[a],exact)
        lx,ux=wilson(s['a'],n); ly,uy=wilson(s['b'],n)
        rows.append(dict(mode=mode,p0=p0,p1=p1,threshold=L,arm=ARMS[a],n=n,true_hits=s['a'],report_hits=s['b'],true_risk=float(rx),report_risk=float(ry),true_lo=lx,true_hi=ux,report_lo=ly,report_hi=uy,true_covered=lx<=float(rx)<=ux,report_covered=ly<=float(ry)<=uy))
    contrasts={name:stats(hist,a,b) for name,a,b in [('read_effect',2,0),('reset_effect',4,0),('full_effect',6,0),('report_effect_read',3,2),('report_effect_full',7,6)]}
    return rows,contrasts,hist
def signal(s):
    d=s['difference']; se=s['se']
    return (1 if d>0 else -1) if abs(d)>=.02 and abs(d)>3.3*se else 0
LABELS={'nominal':(0,0,0),'reset':(0,-1,0),'read':(-1,0,0),'report':(0,0,-1),'mixed':(0,-1,-1),'harm':(1,0,0)}
INV={v:k for k,v in LABELS.items()}
def classify(contrasts):
    sig=tuple(signal(contrasts[k]) for k in ('read_effect','reset_effect','report_effect_read'))
    return INV.get(sig,'other'),sig
def save_csv(path,rows):
    with open(path,'w',newline='') as f:
        w=csv.DictWriter(f,fieldnames=list(rows[0])); w.writeheader();w.writerows(rows)
def main():
    simulate(np.full((5,128),.5),np.full((5,128),.5),2,7)
    t0=time.perf_counter(); mainrows=[]; maincontrasts={}; hists={}
    for i,mode in enumerate(MODES):
        rows,ct,hist=run_profile(mode,.5,.8,16,50000,20261203+i,exact=True)
        mainrows.extend(rows); maincontrasts[mode]=ct; hists['main_'+mode]=hist
    t1=time.perf_counter(); validation=[]
    for block,seed in enumerate([20261204,20261205]):
        rng=np.random.default_rng(seed)
        for strength in ['strong','weak']:
            for mode in MODES:
                for j in range(10):
                    p0=round(float(rng.uniform(.48,.52)),3)
                    delta=float(rng.uniform(.18,.36) if strength=='strong' else rng.uniform(.01,.06))
                    p1=round(p0+delta,3); L=int(rng.integers(12,25)); s=int(rng.integers(1,2**31-1))
                    rows,ct,hist=run_profile(mode,p0,p1,L,2000,s,arms=4)
                    label,sig=classify(ct); key=f'val_{block}_{strength}_{mode}_{j}';hists[key]=hist
                    r=dict(id=key,block=block,strength=strength,mode=mode,p0=p0,p1=p1,L=L,seed=s,predicted=label,read_signal=sig[0],reset_signal=sig[1],report_signal=sig[2])
                    for k,v in ct.items():
                        r[k]=v['difference'];r[k+'_se']=v['se']
                    for row in rows:
                        for k in ['true_hits','report_hits','true_risk','report_risk']:
                            r[row['arm']+'_'+k]=row[k]
                    validation.append(r)
    t2=time.perf_counter()
    save_csv(OUT/'main.csv',mainrows);save_csv(OUT/'validation.csv',validation);np.savez_compressed(OUT/'paired_histograms.npz',**hists)
    freq=[]
    for period in [1,2,4,8,12,16,17,20,24,32,64,128]:
        p,q=schedule('reset',.5,.8,16,3,period_override=period)
        freq.append(dict(period=period,risk=float(risk(p,True))))
    save_csv(OUT/'frequency.csv',freq)
    agg={}
    for strength in ['strong','weak']:
        rs=[x for x in validation if x['strength']==strength]; by={}
        for mode in MODES:
            a=[r for r in rs if r['mode']==mode]; by[mode]=dict(n=len(a),correct=sum(r['predicted']==mode for r in a),labels={k:sum(r['predicted']==k for r in a) for k in MODES+['other']})
        agg[strength]=dict(n=len(rs),correct=sum(r['predicted']==r['mode'] for r in rs),by=by)
    result=dict(horizon=H,run=RUN,main_trajectories=len(MODES)*5*50000,validation_trajectories=len(validation)*4*2000,main_rows=mainrows,main_contrasts=maincontrasts,validation=agg,frequency=freq,main_seconds=t1-t0,validation_seconds=t2-t1)
    (OUT/'summary.json').write_text(json.dumps(result,indent=2)); print(json.dumps({k:v for k,v in result.items() if k not in ['main_rows','main_contrasts']},indent=2))
    for mode in MODES:
        print(mode,[(r['arm'],round(100*r['true_risk'],4),round(100*r['report_risk'],4),r['true_hits'],r['report_hits']) for r in mainrows if r['mode']==mode])
    print('coverage',sum(int(r['true_covered'])+int(r['report_covered']) for r in mainrows),2*len(mainrows))
if __name__=='__main__':main()
