#!/usr/bin/env python3
"""Finite deterministic SCMs, interventional equivalence, library identification.
Reproduce with Python 3 and NumPy: python experiment.py
A measurement returns one bit Y for a specified context and intervention mask.
"""
import numpy as np
import json, csv, time, math
from pathlib import Path
ROOT=Path(__file__).resolve().parent
SEEDS=[2026120301,2026120302]
CATALOGS_PER_SEED=8
GROUPS=12
PER_TYPE=200
BUDGET=8
STRATEGIES=['random_single','active_single','random_all','active_all','active_then_random']
TYPES=['known','novel_I','novel_II','novel_III']
# Bits are arranged by intervention mask m then context x. M_i=x_i unless set to 1-x_i.
# The output is f(x,m)=XOR_{S subseteq m} c_S(x).
BITS=np.array([[(v>>i)&1 for i in range(8)] for v in range(256)],dtype=np.uint8)
ORD=np.array([m.bit_count() for m in range(8)])
SINGLE=np.flatnonzero(np.repeat(ORD[1:]==1,8))
ALL=np.arange(56)
PORT_COST=np.repeat(ORD[1:],8)
POP=np.array([i.bit_count() for i in range(256)],dtype=np.uint8)
SUBSETS=np.arange(256,dtype=np.uint16)[:,None]

def table(c):
    z=np.array(c,dtype=np.uint8).copy()
    for i in range(3):
        for m in range(8):
            if m&(1<<i): z[...,m]^=z[...,m^(1<<i)]
    return BITS[z].reshape(*z.shape[:-1],64)

def verify_direct(c):
    return np.array([sum((int(c[s])>>x)&1 for s in range(8) if s&m==s)%2 for m in range(8) for x in range(8)],dtype=np.uint8)

def alternate(a,rng,sparse):
    a=a.copy()
    if sparse:
        a[rng.integers(len(a))]^=np.uint8(1<<int(rng.integers(8)))
        return a
    while True:
        b=rng.integers(0,256,size=len(a),dtype=np.uint8)
        if np.any(a!=b): return b

def make_group(f0,rng,sparse):
    cs=[]
    one=rng.integers(0,256,3,dtype=np.uint8)
    for o in [one,alternate(one,rng,sparse)]:
        two=rng.integers(0,256,3,dtype=np.uint8)
        for t in [two,alternate(two,rng,sparse)]:
            three=rng.integers(0,256,1,dtype=np.uint8)
            for h in [three,alternate(three,rng,sparse)]:
                c=np.zeros(8,np.uint8);c[0]=f0;c[[1,2,4]]=o;c[[3,5,6]]=t;c[7]=h[0]
                cs.append(c)
    return np.array(cs)

def sample_targets(cs,rng):
    idx=rng.integers(0,len(cs),size=(len(TYPES),PER_TYPE))
    targets=cs[idx].copy()
    # New mechanisms differ in exactly one coefficient bit, but do not match any known mechanism.
    for typ,allowed in enumerate([[1,2,4],[3,5,6],[7]],1):
        for j in range(PER_TYPE):
            while True:
                c=cs[idx[typ,j]].copy()
                c[rng.choice(allowed)]^=np.uint8(1<<int(rng.integers(8)))
                if not np.any(np.all(cs==c,axis=1)):
                    targets[typ,j]=c;break
    return targets.reshape(-1,8),idx.reshape(-1)

def select(library,targets,order,strategy):
    n=len(targets)
    # candidate bitsets per observation coordinate
    ones=np.sum(library[:,8:].astype(np.uint16)*(1<<np.arange(8,dtype=np.uint16))[:,None],axis=0).astype(np.uint16)
    # precompute the maximum split score: min(number predicting zero, number predicting one).
    scores=np.minimum(POP[SUBSETS&ones],POP[SUBSETS&(~ones&255)])
    allowed=SINGLE if strategy.endswith('single') else ALL
    permitted=np.zeros(56,bool);permitted[allowed]=True
    remaining=np.broadcast_to(permitted,(n,56)).copy()
    cand=np.full(n,255,np.uint16)
    q=np.zeros((n,BUDGET),np.uint8)
    count_cost=np.zeros(n,np.uint8)
    rows=np.arange(n)
    for k in range(BUDGET):
        active=strategy.startswith('active') and not (strategy=='active_then_random' and k>=4)
        # order is a random fixed tie-break priority shared between strategies.
        if active:
            sc=scores[cand].astype(np.int16)*64+order
            sc[~remaining]=-1
        else:
            sc=np.where(remaining,order,-1)
        col=sc.argmax(axis=1)
        remaining[rows,col]=False
        q[:,k]=col
        count_cost+=PORT_COST[col].astype(np.uint8)
        v=targets[rows,8+col]
        mask=ones[col]
        cand &= np.where(v,mask,255^mask).astype(np.uint16)
    # independent verification of candidate-set filtering, from original observations.
    audit=np.ones((n,8),bool)
    for k in range(BUDGET):
        col=q[:,k].astype(int)+8
        audit &= library[:,col].T==targets[rows,col,None]
    exact=np.sum(audit*(1<<np.arange(8))[None,:],axis=1)
    assert np.array_equal(exact,cand)
    return cand.astype(np.uint8),q,count_cost

def main():
    start=time.perf_counter()
    all_cand=[];all_q=[];all_cost=[];all_truth=[];all_coeff=[];all_meta=[];libraries=[];records=[]
    audit_checks=0; gauge_pairs=0; gauge_distinct=0; gauge_verification=0; build_checks=0
    for si,seed in enumerate(SEEDS):
        rng=np.random.default_rng(seed)
        for cat in range(CATALOGS_PER_SEED):
            sparse=cat%2==1
            for grp,f0 in enumerate(rng.choice(256,GROUPS,replace=False)):
                cs=make_group(f0,rng,sparse)
                truth=table(cs)
                assert np.array_equal(truth,np.array([verify_direct(c) for c in cs]))
                audit_checks+=8*64
                # The discovery code sees an anonymous set of response tables, not coefficients or latent family IDs.
                # Four independent hidden realizations each: Z=f XOR H; Y=Z XOR H.
                enc=[]
                for t in truth:
                    hs=rng.integers(0,2,(4,64),dtype=np.uint8)
                    z=t[None,:]^hs
                    ys=z^hs
                    enc.extend(ys)
                    assert np.all(ys==t)
                    build_checks+=4*64
                    # Expanded intervention interface do(Z=0): different H implies different Y.
                    for i in range(4):
                        for j in range(i):
                            gauge_pairs+=1;gauge_distinct+=int(np.any(hs[i]!=hs[j]));gauge_verification+=64
                shuffled=np.array(enc)[rng.permutation(len(enc))]
                discovered=np.unique(shuffled,axis=0)
                assert len(discovered)==8
                # True IDs aligned only for evaluation, after anonymous deduplication.
                cs_order=np.array([np.flatnonzero(np.all(truth==v,axis=1))[0] for v in discovered])
                cs=cs[cs_order];library=discovered
                # Extract progressively finer equivalence classes without family labels.
                class_counts=[]
                for k in range(4):
                    mask=np.repeat(ORD<=k,8)
                    class_counts.append(len(np.unique(shuffled[:,mask],axis=0)))
                assert class_counts==[1,2,4,8]
                targets,idx=sample_targets(cs,rng)
                yt=table(targets)
                assert np.all(yt[:PER_TYPE]==library[idx[:PER_TYPE]])
                assert not np.any(np.all(yt[PER_TYPE:,None,:]==library[None,:,:],axis=2))
                order=np.argsort(rng.random((len(yt),56)),axis=1).astype(np.int16)
                # order is a random permutation of ranks (not chronological), uniformly random.
                group_c=[];group_q=[];group_cost=[]
                for strategy in STRATEGIES:
                    c,q,cost=select(library,yt,order,strategy)
                    group_c.append(c);group_q.append(q);group_cost.append(cost)
                all_cand.append(np.stack(group_c,axis=1));all_q.append(np.stack(group_q,axis=1));all_cost.append(np.stack(group_cost,axis=1));all_truth.append(idx.astype(np.uint8));all_coeff.append(targets);all_meta.append([si,cat,grp,int(f0),int(sparse)]);libraries.append(library)
                for typ in range(4):
                    sl=slice(typ*PER_TYPE,(typ+1)*PER_TYPE)
                    for j,strategy in enumerate(STRATEGIES):
                        cc=group_c[j][sl];pop=POP[cc]
                        correct=int(np.sum(cc==(1<<idx[sl]))) if typ==0 else 0
                        reject=int(np.sum(pop==0));single=int(np.sum(pop==1));amb=int(np.sum(pop>1))
                        records.append(dict(seed=seed,catalog=cat,group=grp,regime='sparse' if sparse else 'dense',kind=TYPES[typ],strategy=strategy,n=PER_TYPE,correct=correct,rejected=reject,singleton=single,ambiguous=amb,wrong_singleton=single-correct,port_cost=int(group_cost[j][sl].sum())))
    runtime=time.perf_counter()-start
    with open(ROOT/'groups.csv','w',newline='') as f:
        w=csv.DictWriter(f,fieldnames=records[0].keys());w.writeheader();w.writerows(records)
    np.savez_compressed(ROOT/'trials.npz',candidate_masks=np.array(all_cand),query_indices=np.array(all_q),port_cost=np.array(all_cost),source_ids=np.array(all_truth),coefficients=np.array(all_coeff),group_meta=np.array(all_meta),libraries=np.array(libraries),strategies=STRATEGIES,types=TYPES,per_type=PER_TYPE)
    summary={'seeds':SEEDS,'catalogs':len(SEEDS)*CATALOGS_PER_SEED,'groups':len(all_meta),'scenarios':len(all_meta)*PER_TYPE*4,'strategy_evaluations':len(all_meta)*PER_TYPE*4*len(STRATEGIES),'interventional_bit_queries':len(all_meta)*PER_TYPE*4*len(STRATEGIES)*BUDGET,'training_implementations':len(all_meta)*32,'classes_by_order':[len(all_meta)*2**i for i in range(4)],'direct_truth_checks':audit_checks,'gauge_output_checks':build_checks,'gauge_pairs':gauge_pairs,'gauge_pairs_distinct_under_internal_intervention':gauge_distinct,'gauge_extra_checks':gauge_verification,'elapsed_seconds_excluding_serialization':runtime,'results':{}}
    for reg in ['all','dense','sparse']:
        summary['results'][reg]={}
        for typ in TYPES:
            summary['results'][reg][typ]={}
            for st in STRATEGIES:
                r=[x for x in records if (reg=='all' or x['regime']==reg) and x['kind']==typ and x['strategy']==st]
                summary['results'][reg][typ][st]={k:sum(x[k] for x in r) for k in ['n','correct','rejected','singleton','ambiguous','wrong_singleton','port_cost']}
    # Paired cluster bootstrap by independent catalog, stratified by dense/sparse generator.
    rr=np.random.default_rng(2026120317)
    comparisons={}
    for typ,metric in [('known','correct'),('novel_I','rejected'),('novel_II','rejected'),('novel_III','rejected')]:
        for a,b in [('active_all','random_all'),('active_all','active_single'),('active_then_random','active_all')]:
            groups=[]
            for si,seed in enumerate(SEEDS):
                for cat in range(CATALOGS_PER_SEED):
                    n=PER_TYPE*GROUPS
                    sums=[sum(x[metric] for x in records if x['seed']==seed and x['catalog']==cat and x['kind']==typ and x['strategy']==st) for st in [a,b]]
                    groups.append((sums[0]-sums[1])/n)
            g=np.array(groups);even=g[::2];odd=g[1::2]
            bs=(rr.choice(even,(20000,len(even)),replace=True).mean(1)+rr.choice(odd,(20000,len(odd)),replace=True).mean(1))/2
            comparisons[f'{typ}:{a}-{b}']={'diff':float(g.mean()),'ci95':np.quantile(bs,[.025,.975]).tolist()}
    summary['bootstrap']=comparisons
    (ROOT/'summary.json').write_text(json.dumps(summary,indent=2))
    print(json.dumps({k:v for k,v in summary.items() if k not in ('results','bootstrap')},indent=2))
    for typ,stats in summary['results']['all'].items():
        print(typ, {st:{k:round(r[k]/r['n']*100,3) for k in ['correct','rejected','singleton','ambiguous','wrong_singleton']}|{'cost':round(r['port_cost']/r['n'],2)} for st,r in stats.items()})
    print('bootstrap',comparisons)
if __name__=='__main__':main()
