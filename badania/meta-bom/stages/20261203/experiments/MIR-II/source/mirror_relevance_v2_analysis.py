import json,sys
from pathlib import Path
import pandas as pd,numpy as np
base=Path(__file__).parent
p=base/'mirror_relevance_v2.csv'
d=pd.read_csv(p)
d['conf']=(np.maximum(d.p,1-d.p)>=.95-1e-10)&(d.contrad==0)
d['correct']=((d.p>.5)==d.target)&(d.p!=.5)
d['good']=d.conf&d.correct
d['bad']=d.conf&~d.correct
d['exact']=(np.maximum(d.p,1-d.p)>=1-1e-10)&(d.contrad==0)
d['rel_only']=d.good&(d.maxstate<.95-1e-10)
d['joint_only']=d.good&(d.maxjoint<.95-1e-10)
d['state_conf']=d.maxstate>=.95-1e-10
d['joint_conf']=d.maxjoint>=.95-1e-10
d['model_conf']=d.maxmodel>=.95-1e-10
d['brier']=(d.p-d.target)**2
d['inconsistent']=d.minerr>0
pol=['fixed','cyclic','random','joint_info','target_passive','target_active']
reg=['noiseless','iid_5pct','burst','out_of_catalog']
res={'seed':2026120308,'episodes':int(len(d)/6),'runs':len(d),'steps':10,'catalogs':24,'hypotheses':256,'results':{},'paired_cluster_bootstrap':{}}
for (r,p),g in d.groupby(['regime','policy']):
 row={'n':len(g),'conf':int(g.conf.sum()),'good':int(g.good.sum()),'bad':int(g.bad.sum()),'exact':int(g.exact.sum()),'rel_only':int(g.rel_only.sum()),'joint_only':int(g.joint_only.sum()),'state_conf':int(g.state_conf.sum()),'joint_conf':int(g.joint_conf.sum()),'model_conf':int(g.model_conf.sum()),'brier':g.brier.mean(),'inconsistent':int(g.inconsistent.sum()),'contrad':int(g.contrad.sum()),'median_first_conf':float(g.loc[g['first']>0,'first'].median()) if (g['first']>0).any() else None}
 res['results'].setdefault(reg[r],{})[pol[p]]=row
 print(reg[r],pol[p],row)
rng=np.random.default_rng(2026120309)
boot=rng.integers(0,24,size=(20000,24))
for r,g in d.groupby('regime'):
 for p in (0,1,2,3,4):
  for m in ['good','conf','brier']:
   t=g.groupby(['catalog','policy'])[m].mean().unstack()
   diff=(t[5]-t[p]).to_numpy();ci=np.quantile(diff[boot].mean(1),[.025,.975])
   res['paired_cluster_bootstrap'][f'{reg[r]}:target_active-{pol[p]}:{m}']={'difference':float(diff.mean()),'ci95':ci.tolist()}
for k,v in res['paired_cluster_bootstrap'].items():
 if 'good' in k and ('joint_info' in k or 'target_passive' in k): print(k,v)
print('No duplicate measurement keys:',not d.duplicated(['catalog','regime','episode','policy']).any())
assert len(d)==86400 and not d.duplicated(['catalog','regime','episode','policy']).any()
assert (d[d.regime==0].bad==0).all() and (d[d.regime==0].contrad==0).all()
(base/'mirror_relevance_v2_summary.json').write_text(json.dumps(res,indent=2,ensure_ascii=False))
# Deterministic bounded-error audit; guarantee conditional on true operator in catalog.
for k in (0,1,2,3):
 c0=d.minerr0<=k;c1=d.minerr1<=k
 decide=c0^c1; reject=~(c0|c1); good=decide&(c1==d.target); bad=decide&~good
 known=(d.regime!=3)&(d.true_err<=k)
 assert not (bad&known).any() and not (reject&known).any()
 for r in range(4):
  sel=(d.regime==r)&(d.policy==5);n=sel.sum()
  res.setdefault('bounded_error_target_active',{})[f'regime_{r}_k{k}']={'n':int(n),'good':int((sel&good).sum()),'bad':int((sel&bad).sum()),'reject':int((sel&reject).sum()),'ambiguous':int((sel&~decide&~reject).sum()),'within_true_error_budget':int((sel&(d.true_err<=k)).sum())}
(base/'mirror_relevance_v2_summary.json').write_text(json.dumps(res,indent=2,ensure_ascii=False))
