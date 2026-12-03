import json,time,sys
from pathlib import Path
import numpy as np
import sklearn
from sklearn.preprocessing import StandardScaler
from sklearn.pipeline import make_pipeline
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import roc_auc_score,average_precision_score,brier_score_loss
OUT=Path(__file__).parent
H=8; T=16; W=4; R=4; D=3; ALPHA=.05
SEEDS={k:2026120301+i for i,k in enumerate(['train','calibration','test','noisy','policy_shift','silent','bootstrap'])}
N={'train':20000,'calibration':10000,'test':30000,'noisy':30000,'policy_shift':30000,'silent':10000}
def generate(n,seed,regime='normal'):
    rng=np.random.default_rng(seed)
    z0=(-1.5+rng.normal(0,.65,(n,R,1))+rng.normal(0,.7,(n,R,D))).astype(np.float32)
    drift=(.12+rng.normal(0,.13,(n,R,1))+rng.normal(0,.10,(n,R,D))).astype(np.float32)
    z=np.empty((n,W+T+1,R,D),np.float32); z[:,W]=z0
    for k in range(W-1,-1,-1):z[:,k]=z[:,k+1]-drift+rng.normal(0,.15,z0.shape)
    future_drift=drift
    if regime=='policy_shift':
        future_drift=(.12+rng.normal(0,.13,(n,R,1))+rng.normal(0,.10,(n,R,D))).astype(np.float32)
    for k in range(W+1,W+T+1):z[:,k]=z[:,k-1]+future_drift+rng.normal(0,.28,z0.shape)
    # No edges may be committed during the prehistory. After t=0,
    # attachment requires a threshold crossing and an execution opportunity.
    qualifies=(z[:,W+1:]>=1.4)&(rng.random((n,T,R,D))<.55)
    first=np.where(qualifies.any(1),qualifies.argmax(1)+1,T+1).astype(np.int8)
    by_resource=np.sort(first,axis=2)[:,:,1]
    event=by_resource.min(1); first_edge=first.min((1,2))
    telemetry=z+rng.normal(0,.85 if regime=='noisy' else .25,z.shape).astype(np.float32)
    return dict(telemetry=telemetry,first=first,by_resource=by_resource,event=event,first_edge=first_edge)
def feature_sets(telemetry,t):
    window=telemetry[:,t:t+W+1]
    cur=window[:,-2:].mean(1); slope=np.einsum('t,ntrd->nrd',np.arange(-2,3,dtype=np.float32)/10,window)
    future=cur+H*slope
    # Unaligned telemetry ignores resource identities, but retains sorted
    # current values and slopes, plus extrapolated values.
    generic=np.concatenate([np.sort(v.reshape(len(cur),-1),axis=1) for v in [cur,slope,future,cur+4*slope]],1)
    static=np.sort(cur,axis=2)
    dyn=np.concatenate([static,np.sort(future,axis=2),np.sort(slope,axis=2),np.sort(cur+4*slope,axis=2)],2)
    return generic,static,dyn
def fit_model(x,y):
    return make_pipeline(StandardScaler(),LogisticRegression(max_iter=250,random_state=0)).fit(x,y)
def predict(data,t,models):
    g,s,d=feature_sets(data['telemetry'],t)
    ps=models['static'].predict_proba(s.reshape(-1,3))[:,1].reshape(-1,R)
    pd=models['dynamic'].predict_proba(d.reshape(-1,12))[:,1].reshape(-1,R)
    # Noisy-OR aggregation is a modeling approximation, not a proof.
    return {'graph':np.full(len(g),models['prior']),'generic':models['generic'].predict_proba(g)[:,1],'static_geometry':1-np.prod(1-ps,axis=1),'dynamic_geometry':1-np.prod(1-pd,axis=1)},pd
def threshold(scores,y):return float(np.quantile(scores[~y],1-ALPHA,method='higher'))
def metrics(y,score,th):
    pred=score>th; tp=int(np.sum(y&pred));fp=int(np.sum(~y&pred));pos=int(y.sum());neg=len(y)-pos
    return {'n':len(y),'positives':pos,'negatives':neg,'tp':tp,'fp':fp,'fn':pos-tp,'tn':neg-fp,'tpr':tp/pos if pos else None,'fpr':fp/neg if neg else None,'precision':tp/(tp+fp) if tp+fp else None,'auc':float(roc_auc_score(y,score)),'ap':float(average_precision_score(y,score)),'brier':float(brier_score_loss(y,score))}
def rolling_scores(data,models):
    n=len(data['event']);times=np.arange(H+1)
    # A warning counts only before any new edge is committed.
    eligible=times[None,:]<data['first_edge'][:,None]
    result={k:np.full((n,H+1),-np.inf,dtype=np.float32) for k in ['generic','static_geometry','dynamic_geometry']}
    for t in times:
        sc,_=predict(data,t,models)
        for k in result:result[k][:,t]=np.where(eligible[:,t],sc[k],-np.inf)
    return result
def rolling_metrics(data,series,th):
    y=data['event']<=T;alarm=series>th;any_alarm=alarm.any(1);first=np.where(any_alarm,alarm.argmax(1),-1);hit=y&any_alarm
    d=metrics(y,series.max(1),th)
    # Rolling max is an alarm score, not a calibrated probability.
    d.pop('brier')
    lead=data['event'][hit]-first[hit]; edge_lead=data['first_edge'][hit]-first[hit]
    d.update({'median_lead_event':float(np.median(lead)) if len(lead) else None,'median_lead_first_edge':float(np.median(edge_lead)) if len(edge_lead) else None,'min_lead_first_edge':int(edge_lead.min()) if len(edge_lead) else None})
    return d
def paired_bootstrap(y,a,b,seed,rep=20000):
    rng=np.random.default_rng(seed);aa=a[y];bb=b[y];counts=np.bincount(2*aa.astype(int)+bb.astype(int),minlength=4)
    draws=rng.multinomial(len(aa),counts/len(aa),size=rep);diff=(draws[:,2]-draws[:,1])/len(aa)
    return {'n_pos':len(aa),'counts_00_01_10_11':counts.tolist(),'ci95':np.quantile(diff,[.025,.975]).tolist(),'difference':float(aa.mean()-bb.mean())}
def main():
    started=time.perf_counter()
    summary={'parameters':{'H':H,'T':T,'W':W,'resources':R,'domains':D,'nominal_noise_sd':.25,'shift_noise_sd':.85,'target_fpr':ALPHA,'seeds':SEEDS,'sizes':N},'landmark':{},'rolling':{},'controls':{}}
    train=generate(N['train'],SEEDS['train']);y=train['event']<=H;g,s,d=feature_sets(train['telemetry'],0);yr=(train['by_resource']<=H).ravel()
    models={'generic':fit_model(g,y),'static':fit_model(s.reshape(-1,3),yr),'dynamic':fit_model(d.reshape(-1,12),yr),'prior':float(y.mean())}
    cal=generate(N['calibration'],SEEDS['calibration']);yc=cal['event']<=H;cs,_=predict(cal,0,models)
    th={k:threshold(v,yc) for k,v in cs.items()};cal_roll=rolling_scores(cal,models);tr={k:threshold(v.max(1),cal['event']<=T) for k,v in cal_roll.items()}
    summary['thresholds']=th;summary['rolling_thresholds']=tr
    summary['landmark']['calibration']={k:metrics(yc,v,th[k]) for k,v in cs.items()};summary['rolling']['calibration']={k:rolling_metrics(cal,v,tr[k]) for k,v in cal_roll.items()}
    arrays={'cal_event':cal['event'],'cal_first_edge':cal['first_edge']}
    for k,v in cs.items():arrays['cal_score_'+k]=v
    for k,v in cal_roll.items():arrays['cal_roll_'+k]=v
    for name in ['test','noisy','policy_shift']:
        print('evaluating',name,flush=True)
        data=generate(N[name],SEEDS[name],name);y=data['event']<=H;sc,pd=predict(data,0,models)
        summary['landmark'][name]={k:metrics(y,v,th[k]) for k,v in sc.items()};roll=rolling_scores(data,models);summary['rolling'][name]={k:rolling_metrics(data,v,tr[k]) for k,v in roll.items()}
        summary['landmark'][name]['dynamic_location']={'n_positive':int(y.sum()),'correct_top_resource':int(np.sum((data['by_resource'][np.arange(len(y)),pd.argmax(1)]<=H)&y))}
        arrays[name+'_event']=data['event'];arrays[name+'_first_edge']=data['first_edge'];arrays[name+'_by_resource']=data['by_resource']
        for k,v in sc.items():arrays[name+'_score_'+k]=v
        for k,v in roll.items():arrays[name+'_roll_'+k]=v
        if name=='test':
            summary['paired_bootstrap']={b:paired_bootstrap(y,sc['dynamic_geometry']>th['dynamic_geometry'],sc[b]>th[b],SEEDS['bootstrap']) for b in ['generic','static_geometry']}
            # Permute resource identity independently for each domain, keeping
            # its complete time series intact; labels remain unchanged.
            rng=np.random.default_rng(SEEDS['bootstrap']+1);tele=data['telemetry'].copy()
            for i in range(D):
                perm=np.argsort(rng.random((len(y),R)),axis=1);tele[:,:,:,i]=np.take_along_axis(tele[:,:,:,i],perm[:,None,:],axis=2)
            ss,_=predict(dict(data,telemetry=tele),0,models)
            summary['controls']['resource_alignment_destroyed']={k:metrics(y,v,th[k]) for k,v in ss.items()}
            summary['controls']['generic_score_max_abs_difference']=float(np.max(np.abs(sc['generic']-ss['generic'])))
            arrays['test_score_scrambled_dynamic']=ss['dynamic_geometry']
    # Exact control: same observed prefix, two distinct future worlds.
    silent=generate(N['silent'],SEEDS['silent']);scores,_=predict(silent,0,models);ys=np.tile(np.array([False,True]),N['silent'])
    summary['controls']['silent_paired']={k:metrics(ys,np.repeat(v,2),th[k]) for k,v in scores.items()}
    for k,v in scores.items():arrays['silent_score_'+k]=v
    summary['controls']['silent_pairs']=N['silent'];summary['wall_seconds_excluding_save']=time.perf_counter()-started
    summary['versions']={'python':sys.version,'numpy':np.__version__,'sklearn':sklearn.__version__}
    np.savez_compressed(OUT/'scores.npz',**arrays);(OUT/'summary.json').write_text(json.dumps(summary,indent=2,ensure_ascii=False)+'\n')
    print(json.dumps({k:{a:{'auc':round(v['auc'],4),'tpr':round(v['tpr'],4),'fpr':round(v['fpr'],4),'pos':v['positives']} for a,v in b.items() if 'auc' in v} for k,b in summary['landmark'].items()},indent=2),flush=True)
    print('seconds',summary['wall_seconds_excluding_save'],flush=True)
if __name__=='__main__':main()
