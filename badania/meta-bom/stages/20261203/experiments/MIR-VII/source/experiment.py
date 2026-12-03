import numpy as np, itertools, json, csv, time, math, pathlib
R=pathlib.Path(__file__).parent
N=20000; T=64; ALL=np.uint16(4095)
SEEDS=[20261205,20261206]
REG=['nominal','bridge','alias','global','dormant_global','race_global']
METHODS=['static','passive','probe8','probe4','probe1','probe1_epoch','probe1_epoch95']
POP=np.array([i.bit_count() for i in range(4096)],dtype=np.uint8)
TRIPLES=list(itertools.combinations(range(5),3))
def make(rng,reg,n):
 p=np.argsort(rng.random((n,12)),axis=1); bits=(1<<p).astype(np.uint16)
 g=np.stack([bits[:,a:b].sum(1) for a,b in [(0,3),(3,6),(6,8),(8,10),(10,12)]],axis=1).astype(np.uint16)
 reps=bits[:,[0,3,6,8,10]]; ix=np.arange(n)
 tau=rng.integers(16,32,size=n).astype(np.int16); start=tau.copy()
 if reg=='nominal': tau[:]=T; start[:]=T; new=np.zeros(n,dtype=np.uint16)
 elif reg=='bridge': new=g[:,0]|g[:,1]|g[ix,rng.integers(2,5,size=n)]
 elif reg=='alias': new=ALL^g[ix,rng.integers(0,5,size=n)]
 else:
  new=np.full(n,ALL,dtype=np.uint16)
  if reg=='dormant_global': start+=rng.integers(8,13,size=n).astype(np.int16)
 tt=np.arange(T)[None,:]; active=(tt==start[:,None])|((tt>start[:,None])&(rng.random((n,T))<.18))
 old=np.where(rng.random((n,T))<.12,g[ix[:,None],rng.integers(0,5,size=(n,T))],0).astype(np.uint16)
 err=np.where(active,new[:,None],old).astype(np.uint16); truth=rng.integers(0,2,size=(n,T),dtype=np.uint8)
 y=err^np.where(truth,ALL,0).astype(np.uint16); probe=err.copy()
 if reg=='race_global': probe[ix,start]=old[ix,start]
 delivered=rng.random(n)<.95
 return g,reps,tau,start,new,active,err,truth,y,probe,delivered

def known(m,g,l): return (m==0)|(m==l)|np.any(m[:,None]==g,axis=1)
def run(data,method):
 g,reps,tau,start,new,active,err,truth,y,probe,delivered=data; n=len(tau)
 sel=(reps[:,0]|reps[:,1]|reps[:,2]).copy(); learned=np.zeros(n,dtype=np.uint16)
 pending=np.zeros(n,bool); blocked=pending.copy(); alarm=np.full(n,T,dtype=np.int16); learn_at=alarm.copy(); firstwrong=alarm.copy()
 wrong=np.zeros(n,np.uint8); good=wrong.copy(); hold=wrong.copy(); calls=wrong.copy(); reconfigs=wrong.copy()
 gen=method.startswith('probe1_epoch'); period={'probe8':8,'probe4':4,'probe1':1,'probe1_epoch':1,'probe1_epoch95':1}.get(method,0)
 for t in range(T):
  obs=y[:,t]
  if gen:
   event=(tau==t)&(delivered if method=='probe1_epoch95' else True); pending|=event; alarm[event&(alarm==T)]=t
  if method!='static':
   novel=~(known(obs,g,learned)|known(ALL^obs,g,learned)); alarm[novel&(alarm==T)]=t; pending|=novel
  else: novel=np.zeros(n,bool)
  if period:
   sample=~blocked&((t%period==0)|novel); calls+=sample; m=probe[:,t]; discovery=sample&~known(m,g,learned)
   if discovery.any():
    j=np.flatnonzero(discovery); mm=m[j]; gg=g[j]; rr=reps[j]
    alarm[j]=np.minimum(alarm[j],t); learn_at[j]=np.minimum(learn_at[j],t); learned[j]=mm
    safe=(mm!=ALL)&~np.any((mm[:,None]|gg)==ALL,axis=1); chosen=np.zeros(len(j),np.uint16)
    for a,b,c in TRIPLES:
     candidate=rr[:,a]|rr[:,b]|rr[:,c]; ok=(chosen==0)&(POP[candidate&mm]<=1); chosen[ok]=candidate[ok]
    assert np.all((chosen!=0)==safe)
    sj=j[safe]; sel[sj]=chosen[safe]; reconfigs[sj]+=1; pending[sj]=False; blocked[j[~safe]]=True
  allow=~(pending|blocked); pred=POP[obs&sel]>=2; bad=allow&(pred!=truth[:,t]); ok=allow&~bad
  wrong+=bad; good+=ok; hold+=~allow; firstwrong[bad&(firstwrong==T)]=t
 assert np.all(wrong.astype(int)+good+hold==T)
 return dict(wrong=wrong,good=good,hold=hold,calls=calls,alarm=alarm,learn_at=learn_at,firstwrong=firstwrong,reconfigs=reconfigs,learned_exact=(learned==new)&(learn_at<T))
def wilson(k,n):
 z=1.95996398454;p=k/n;d=1+z*z/n;c=(p+z*z/(2*n))/d;r=z*math.sqrt(p*(1-p)/n+z*z/(4*n*n))/d;return [max(0.,c-r),min(1.,c+r)]
def summarize(data,out):
 _,_,tau,start,*_=data;n=len(tau);change=tau<T;harm=start<T;a=out['alarm'];w=out['wrong'];first=out['firstwrong']
 return dict(n=n,decision_slots=n*T,wrong_slots=int(w.sum()),good_slots=int(out['good'].sum()),held_slots=int(out['hold'].sum()),trajectories_wrong=int((w>0).sum()),alarm_any=int((a<T).sum()),false_alarm_trajectories=int((~change&(a<T)).sum()),alarm_before_graph_change=int((change&(a<tau)).sum()),alarm_strictly_before_first_hazard=int((harm&(a<start)).sum()),alarm_by_first_hazard=int((harm&(a<=start)).sum()),wrong_before_or_without_alarm=int(((first<T)&(first<a)).sum()),learned_exact=int(out['learned_exact'].sum()),reconfigured=int((out['reconfigs']>0).sum()),probes=int(out['calls'].sum()))
def main():
 t0=time.perf_counter();rows=[];raw={};merged={}
 for seed in SEEDS:
  rng=np.random.default_rng(seed)
  for reg in REG:
   data=make(rng,reg,N);g,reps,tau,start,new,active,err,truth,y,probe,delivered=data;p=f'{seed}_{reg}'
   raw[p+'_tau']=tau;raw[p+'_start']=start;raw[p+'_new']=new
   if reg in ['global','dormant_global','race_global']:
    ne=np.where(active,0,err).astype(np.uint16);ot=truth^active.astype(np.uint8);oy=ne^np.where(ot,ALL,0).astype(np.uint16);assert np.array_equal(oy,y)
   for method in METHODS:
    o=run(data,method);r=summarize(data,o);rows.append(dict(seed=seed,regime=reg,method=method,**r));merged.setdefault((reg,method),[]).append(r)
    for k,v in o.items():raw[f'{p}_{method}_{k}']=v
   print(seed,reg,'done',flush=True)
 results=[]
 for (reg,method),rs in merged.items():
  s={k:sum(r[k] for r in rs) for k in rs[0]};s['wrong_trajectory_ci95']=wilson(s['trajectories_wrong'],s['n'])
  a=np.concatenate([raw[f'{seed}_{reg}_{method}_alarm'] for seed in SEEDS]);st=np.concatenate([raw[f'{seed}_{reg}_start'] for seed in SEEDS]);ok=(a<T)&(st<T);s['median_alarm_delay_from_activation']=float(np.median(a[ok]-st[ok])) if ok.any() else None;results.append(dict(regime=reg,method=method,**s))
 elapsed=time.perf_counter()-t0
 (R/'summary.json').write_text(json.dumps(dict(seeds=SEEDS,n_per_seed_regime=N,epochs=T,methods=METHODS,regimes=REG,runtime_seconds_excluding_export=elapsed,results=results,paired_global_equivalence_ticks=len(SEEDS)*N*T*3),indent=2))
 for fn,data in [('per_seed.csv',rows),('summary.csv',results)]:
  with (R/fn).open('w',newline='') as f:w=csv.DictWriter(f,fieldnames=list(data[0]));w.writeheader();w.writerows(data)
 np.savez_compressed(R/'trajectories.npz',**raw);print('runtime',elapsed)
if __name__=='__main__':main()
