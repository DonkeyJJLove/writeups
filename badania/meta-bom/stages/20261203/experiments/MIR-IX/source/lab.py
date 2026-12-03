import json,time,sys,itertools
from pathlib import Path
import numpy as np
import sklearn
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import make_pipeline
from predictive_viii import generate,H,R,D,W
OUT=Path(__file__).parent
COST=np.array([[1,2,3],[2,1,2],[3,2,1],[1,3,2]],dtype=np.int16)
BITS=1<<np.arange(D); MASKS=np.arange(1<<D)
FLAGS=(MASKS[:,None]&BITS)!=0
HAZARD=((FLAGS[:,None,:]&~FLAGS[None,:,:]).sum(2)>=2).astype(float)
AC=(FLAGS.astype(int)@COST.T).T
MAXC=int(COST.sum()); ALPHA=.05
SEEDS={k:20261203081+i for i,k in enumerate(['train_normal','train_noisy','train_shift','nominal','replication','noisy','policy_shift','fallback','audit','bootstrap'])}
NTRAIN=18000; NTEST=30000

def features(d):
    z=d['telemetry'][:,:W+1]
    cur=z[:,-2:].mean(1); slope=np.einsum('t,ntrd->nrd',np.arange(-2,3,dtype=np.float32)/10,z)
    return np.concatenate([cur,slope,z[:,-1],cur+H*slope],axis=-1).reshape(-1,4*D)

def fit(regime,seed):
    d=generate(NTRAIN,seed,regime); x=features(d); y=((d['first']<=H)*BITS).sum(-1).ravel()
    model=make_pipeline(StandardScaler(),LogisticRegression(max_iter=300,random_state=0))
    model.fit(x,y); assert np.array_equal(model.classes_,MASKS)
    return model

def predict(model,x,n):
    prob=model.predict_proba(x).reshape(n,R,8); risk=prob@HAZARD
    risk[:,:,FLAGS.sum(1)>=D-1]=0
    return risk

def rcost(actions):return AC[np.arange(R)[None,:],actions].sum(1)
def bound(risk,a):return np.take_along_axis(risk,a[:,:,None],axis=2).squeeze(2).sum(1)

def solve(risk,alpha=ALPHA):
    n=len(risk);dp=np.full((n,MAXC+1),np.inf);dp[:,0]=0.; back=[]
    for r in range(R):
        ndp=np.full_like(dp,np.inf); ch=np.full(dp.shape,255,np.uint8)
        for a,c in enumerate(AC[r]):
            v=dp[:,:MAXC+1-c]+risk[:,r,a,None]
            sub=ndp[:,c:]; better=v<sub
            sub[better]=v[better];ch[:,c:][better]=a
        dp=ndp;back.append(ch)
    ok=dp<=alpha+1e-12; assert np.all(ok.any(1))
    c=ok.argmax(1);a=np.empty((n,R),np.int8);rows=np.arange(n)
    for r in range(R-1,-1,-1):
        a[:,r]=back[r][rows,c];c-=AC[r,a[:,r]]
    assert np.all(c==0) and np.all(bound(risk,a)<=alpha+1e-12)
    return a

def greedy(risk):
    n=len(risk);a=np.zeros((n,R),np.int8);rows=np.arange(n);rr=np.arange(R)[None,:]
    for _ in range(R*D):
        active=bound(risk,a)>ALPHA+1e-12
        if not active.any():break
        cur=risk[rows[:,None],rr,a]; new=a[:,:,None]|BITS
        val=risk[rows[:,None,None],rr[:,:,None],new]
        gain=np.where((a[:,:,None]&BITS)==0,(cur[:,:,None]-val)/COST,-np.inf)
        arg=gain.reshape(n,-1).argmax(1);r=arg//D;j=arg%D
        a[rows[active],r[active]]|=BITS[j[active]].astype(np.int8)
    assert np.all(bound(risk,a)<=ALPHA+1e-12)
    return a

STRUCT=np.array([min((a for a in MASKS if FLAGS[a].sum()>=D-1),key=lambda a:AC[r,a]) for r in range(R)],np.int8)

def apply(first,a,guard=False):
    planned=first<=H;reserved=FLAGS[a]; redirected=planned&reserved; kept=planned&~reserved
    emergency=np.zeros_like(kept)
    if guard:
        rank=np.where(kept,first.astype(np.int16)*10-COST,999)
        choice=rank.argmin(2);winner=np.eye(D,dtype=bool)[choice]&kept
        emergency=kept&~winner; kept=winner
    hazard=(kept.sum(2)>=2).any(1)
    return hazard,redirected,emergency

def metrics(first,a,risk,guard,leak):
    h,pre,em=apply(first,a,guard); c=rcost(a);ec=(em*COST).sum((1,2));base=(first<=H).sum(2).max(1)>=2
    hidden=((pre|em)&leak).any(1).sum(1)>=2;newh=h|hidden
    result=dict(n=len(h),hazards=int(h.sum()),risk=float(h.mean()),baseline_hazards=int(base.sum()),prevented=int((base&~h).sum()),created=int((~base&h).sum()),mean_reserved_cost=float(c.mean()),mean_reserved_edges=float(FLAGS[a].sum((1,2)).mean()),mean_redirected_attempts=float((pre|em).sum((1,2)).mean()),mean_emergency_cost=float(ec.mean()),mean_model_union_bound=float(np.minimum(1,bound(risk,a)).mean()),fraction_meets_model_target=float((bound(risk,a)<=ALPHA+1e-12).mean()),mean_total_cost={str(k):float((c+k*ec).mean()) for k in [1,3,5,10]},fallback_hazards=int(newh.sum()),fallback_risk=float(newh.mean()),fallback_created=int((~base&newh).sum()))
    return result,{'hazard':h,'cost':c,'emergency':ec,'fallback_hazard':newh}

def audit(risk,a,seed):
    rng=np.random.default_rng(seed); ix=rng.choice(len(a),1000,replace=False)
    combos=np.array(list(itertools.product(MASKS,repeat=R)),np.int8);cs=rcost(combos)
    exhaustive=sum(risk[ix,r,:][:,combos[:,r]] for r in range(R))
    minimum=np.where(exhaustive<=ALPHA+1e-12,cs[None,:],MAXC+1).min(1)
    assert np.array_equal(rcost(a[ix]),minimum)
    return {'instances':len(ix),'actions_per_instance':len(combos),'comparisons':int(len(ix)*len(combos)),'mismatches':int(np.sum(rcost(a[ix])!=minimum))}

def ci_mean(v,seed,rep=5000):
    rng=np.random.default_rng(seed);res=[];n=len(v)
    for i in range(0,rep,32):
        m=min(32,rep-i);res.extend(v[rng.integers(0,n,(m,n))].mean(1))
    return [float(z) for z in np.quantile(res,[.025,.975])]

def main():
    start=time.perf_counter();print('train',flush=True)
    models=[fit(regime,SEEDS[key]) for regime,key in [('normal','train_normal'),('noisy','train_noisy'),('policy_shift','train_shift')]]
    summary={'parameters':{'horizon':H,'resources':R,'domains':D,'costs':COST.tolist(),'target':ALPHA,'train_each':NTRAIN,'test_each':NTEST,'seeds':SEEDS,'fallback_probability':.35},'results':{},'audits':{},'confidence_intervals':{},'timing':{}}
    arrays={}
    for name,regime in [('nominal','normal'),('replication','normal'),('noisy','noisy'),('policy_shift','policy_shift')]:
        print('test',name,flush=True);d=generate(NTEST,SEEDS[name],regime);first=d['first'];x=features(d)
        risks=[predict(m,x,NTEST) for m in models];nom=risks[0];rob=np.maximum.reduce(risks)
        t=time.perf_counter();g=greedy(nom);tg=time.perf_counter();a=solve(nom);ta=time.perf_counter();b=solve(rob);tb=time.perf_counter()
        zero=np.zeros_like(a);st=np.broadcast_to(STRUCT,a.shape);acts={'none':zero,'greedy':g,'optimal_nominal':a,'optimal_robust':b,'structural':st,'guard':zero,'nominal_guard':a,'robust_guard':b}
        summary['timing'][name]={'greedy_batch_ms':(tg-t)*1000,'nominal_batch_ms':(ta-tg)*1000,'robust_batch_ms':(tb-ta)*1000}
        leak=np.random.default_rng(SEEDS['fallback']+SEEDS[name]%1000).random(first.shape)<.35
        results={};tr={};arrays[name+'_first']=first;arrays[name+'_leak']=leak
        arrays[name+'_nominal_risk']=nom.astype(np.float32);arrays[name+'_robust_risk']=rob.astype(np.float32)
        for k,act in acts.items():
            results[k],tr[k]=metrics(first,act,rob if k in ['optimal_robust','robust_guard'] else nom,k in ['guard','nominal_guard','robust_guard'],leak)
            arrays[name+'_'+k+'_actions']=act;arrays[name+'_'+k+'_hazard']=tr[k]['hazard'];arrays[name+'_'+k+'_fallback_hazard']=tr[k]['fallback_hazard'];arrays[name+'_'+k+'_emergency']=tr[k]['emergency']
        assert np.all(rcost(a)<=rcost(g)) and all(not tr[k]['hazard'].any() for k in ['structural','guard','nominal_guard','robust_guard'])
        future=first<=H;results['oracle_hindsight']={'mean_realized_redirect_cost':float(((future*COST).sum(2)-np.max(future*COST,axis=2)).sum(1).mean())}
        summary['results'][name]=results
        if name=='nominal':
            summary['audits']['nominal_dp']=audit(nom,a,SEEDS['audit']);summary['audits']['robust_dp']=audit(rob,b,SEEDS['audit']+1)
            for k,j in [('optimal_nominal','greedy'),('optimal_robust','optimal_nominal'),('optimal_robust','none')]:
                delta=tr[k]['hazard'].astype(float)-tr[j]['hazard'];cdelta=tr[k]['cost'].astype(float)-tr[j]['cost']
                summary['confidence_intervals'][k+'_vs_'+j]={'risk_difference':float(delta.mean()),'risk_ci95':ci_mean(delta,SEEDS['bootstrap']),'cost_difference':float(cdelta.mean()),'cost_ci95':ci_mean(cdelta,SEEDS['bootstrap']+1)}
            for k in ['nominal_guard','robust_guard']:
                saved=(tr['guard']['emergency']-tr[k]['emergency']).mean()
                results[k]['break_even_emergency_multiplier']=float(tr[k]['cost'].mean()/saved) if saved>0 else None
        print({k:(round(v['risk']*100,3),round(v['mean_reserved_cost'],3),round(v['mean_emergency_cost'],3),round(v['fallback_risk']*100,3)) for k,v in results.items() if 'risk' in v},flush=True)
    allworlds=np.array(list(itertools.product(MASKS,repeat=R)),np.int8)
    safe=((FLAGS[allworlds]&~FLAGS[STRUCT][None,:,:]).sum(2)<2).all(1)
    hard=(FLAGS[allworlds].sum(2)>=D-1).all(1)
    summary['audits']['structural']={'future_worlds':len(allworlds),'safe_worlds':int(safe.sum()),'minimum_reservation_cost':int(rcost(allworlds[hard]).min()),'chosen_cost':int(rcost(STRUCT[None,:])[0]),'minimum_blocked_edges':int(FLAGS[allworlds[hard]].sum((1,2)).min())}
    summary['wall_seconds_excluding_save']=time.perf_counter()-start;summary['versions']={'python':sys.version,'numpy':np.__version__,'sklearn':sklearn.__version__}
    np.savez_compressed(OUT/'results.npz',**arrays);(OUT/'summary.json').write_text(json.dumps(summary,indent=2)+'\n')
    print('seconds',summary['wall_seconds_excluding_save'],flush=True)
if __name__=='__main__':main()
