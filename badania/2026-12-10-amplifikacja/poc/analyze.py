#!/usr/bin/env python3
"""Analyze a fixed offline amplification experiment; this script runs no workload."""
import argparse, csv, json, math, statistics
from collections import defaultdict
from pathlib import Path
METHODS = ['EAGER_INDEXED', 'DIRECT_FACTORED', 'VERSION_LAZY']
EVENTS = ['SHARED_REVOKE', 'LOCAL_DENY', 'UNUSED_REVOKE', 'NOOP']
COUNTERS = ('source_writes revision_writes dependency_edges_visited authorization_evaluations '
 'decision_value_writes certificate_refreshes certificate_checks group_version_comparisons '
 'queries allow deny payload_words').split()
KEY = ['dataset_id','event','Q','phase','trial','method']
TEXT = {'dataset_id','event','phase','method','scope','suite'}
TIMES = [f'{p}_{c}_ns' for p in ['reset','update','query','horizon'] for c in ['cpu','wall']]
def load_csv(path):
    with path.open(newline='') as f:
        return [{k:v if k in TEXT else int(v) for k,v in r.items()} for r in csv.DictReader(f)]
def key(r): return tuple(r[k] for k in KEY)
def quantiles(xs):
    v=sorted(xs); n=len(v)
    return dict(n=n,sum=sum(v),min=v[0],p50=statistics.median(v),
                p95=v[math.ceil(.95*n)-1],p99=v[math.ceil(.99*n)-1],max=v[-1])
def aggregate(rs):
    out={'n':len(rs)}
    for k in TIMES: out[k]=quantiles([r[k] for r in rs])
    for scope in ['update','query']:
        for field in COUNTERS:
            k=scope+'_'+field; vals=[r[k] for r in rs]
            out[k]={'sum':sum(vals),'min':min(vals),'max':max(vals),'mean':sum(vals)/len(vals)}
    for k in ['U','K_event','L']:
        out[k]={'min':min(r[k] for r in rs),'max':max(r[k] for r in rs)}
    out['logical_fanout_per_source_change']=out['L'] if out['U']=={'min':1,'max':1} else None
    out['update_recomputations_per_source_change']=out['update_authorization_evaluations'] if out['U']=={'min':1,'max':1} else None
    return out
def write_csv(path, records):
    flat=[]
    for r in records:
        d={}
        for k,v in r.items():
            if isinstance(v,dict):
                for a,b in v.items(): d[k+'_'+a]=b
            else: d[k]=v
        flat.append(d)
    names=list(dict.fromkeys(k for r in flat for k in r))
    with path.open('w',newline='') as f:
        w=csv.DictWriter(f,fieldnames=names);w.writeheader();w.writerows(flat)
def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--results',type=Path,default=Path('results'))
    p.add_argument('--out',type=Path,default=Path('analysis'))
    args=p.parse_args();args.out.mkdir(parents=True,exist_ok=True)
    manifest=json.loads((args.results/'manifest.json').read_text())
    ms=load_csv(args.results/'measurements.csv')
    cs=load_csv(args.results/'counters.csv'); audits=load_csv(args.results/'audit.csv')
    indexed={key(r):r for r in ms};assert len(indexed)==len(ms)
    ck=set()
    for r in cs:
        scope=r['scope'].lower(); assert scope in ['update','query']
        k=key(r)+(scope,);assert k not in ck;ck.add(k)
        for name in COUNTERS:indexed[key(r)][scope+'_'+name]=r[name]
    assert len(ck)==2*len(ms)
    ak=set()
    for r in audits:
        k=key(r);assert k not in ak;ak.add(k)
        for field in ['timed_mismatches','counted_mismatches','eager_materialized_mismatches','counted_eager_materialized_mismatches']:
            assert r[field]==0,(field,r)
        assert r['timed_checked']==r['counted_checked']==r['Q']
    assert ak==set(indexed)
    measured=[r for r in ms if r['phase'].lower()=='measured']
    assert len(measured)==5508,len(measured)
    by_case=defaultdict(list); by_trial=defaultdict(list)
    for r in measured:
        by_case[(r['dataset_id'],r['event'],r['Q'],r['method'])].append(r)
        by_trial[(r['dataset_id'],r['event'],r['Q'],r['trial'])].append(r)
        for c in ['cpu','wall']:
            assert r['horizon_'+c+'_ns']==r['update_'+c+'_ns']+r['query_'+c+'_ns']
        assert r['query_queries']==r['Q']==r['query_allow']+r['query_deny']
        assert r['query_payload_words']==8*r['query_allow']
        if r['event']=='SHARED_REVOKE':
            assert r['U']==1 and r['K_event']==r['K'] and r['L']==r['K']//2
            expected=3*r['K']//4 if r['method']=='EAGER_INDEXED' else 0
            assert r['update_authorization_evaluations']==r['update_dependency_edges_visited']==expected
            assert r['update_decision_value_writes']==(r['L'] if r['method']=='EAGER_INDEXED' else 0)
        elif r['event']=='LOCAL_DENY': assert r['U']==r['L']==1
        elif r['event']=='UNUSED_REVOKE':
            assert r['U']==1 and r['L']==r['K_event']==0
            assert r['update_authorization_evaluations']==r['update_dependency_edges_visited']==0
        else:
            assert r['event']=='NOOP' and r['U']==r['L']==0
            assert r['update_source_writes']==r['update_authorization_evaluations']==0
        if r['Q']==0: assert r['query_cpu_ns']==r['query_wall_ns']==0
    assert len(by_case)==324
    for rs in by_case.values():assert len(rs)==17 and len({r['trial'] for r in rs})==17
    for rs in by_trial.values():
        assert len(rs)==3
        for field in ['query_allow','query_deny','query_payload_words']:
            assert len({r[field] for r in rs})==1
    finish(args,manifest,ms,measured,audits,by_case)

def finish(args,manifest,ms,measured,audits,by_case):
    groups=defaultdict(list)
    for r in measured:groups[(r['K'],r['event'],r['Q'],r['method'])].append(r)
    pooled=[]
    for (k,event,q,method),rs in sorted(groups.items()):
        assert len(rs)==51
        pooled.append({'K':k,'event':event,'Q':q,'method':method,**aggregate(rs)})
    cases=[]
    for _,rs in sorted(by_case.items()):
        cases.append({**{k:rs[0][k] for k in ['dataset_id','K','seed','event','Q','method']},**aggregate(rs)})
    totals={}
    for method in METHODS:
        rs=[r for r in measured if r['method']==method]
        totals[method]={'trials':len(rs),'queries':sum(r['query_queries'] for r in rs),
            'allow':sum(r['query_allow'] for r in rs),'deny':sum(r['query_deny'] for r in rs),
            'update_cpu_ns':sum(r['update_cpu_ns'] for r in rs),
            'query_cpu_ns':sum(r['query_cpu_ns'] for r in rs),
            'horizon_cpu_ns':sum(r['horizon_cpu_ns'] for r in rs),
            'horizon_wall_ns':sum(r['horizon_wall_ns'] for r in rs)}
    clock=load_csv(args.results/'clock_calibration.csv')
    fields=['timed_checked','counted_checked','eager_materialized_checked','counted_eager_materialized_checked']
    audit_summary={'all_passed':True,**{k:sum(r[k] for r in audits) for k in fields}}
    result={'units':{'time':'ns','amplification':'counts per source fact change'},
        'quantiles':'p50 median; p95,p99 nearest rank; pooled rows = 17 trials x 3 seeds',
        'scope':'fixed one-update experiment; horizon time is sum of measured update and query phases',
        'manifest':manifest,'measurement_rows':len(measured),'rows_including_warmup':len(ms),
        'audit':audit_summary,
        'clock_calibration':{k:quantiles([r[k] for r in clock]) for k in ['cpu_ns','wall_ns']},
        'by_configuration_pooled_seeds':pooled,'by_case':cases,'method_totals':totals}
    (args.out/'summary.json').write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n')
    write_csv(args.out/'configuration_summary.csv',pooled)
    write_csv(args.out/'case_summary.csv',cases)
    print(json.dumps({'measurement_rows':len(measured),'audit':audit_summary,'method_totals':totals}))

if __name__=='__main__':main()
