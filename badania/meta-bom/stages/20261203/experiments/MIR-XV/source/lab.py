#!/usr/bin/env python3
"""Synthetic finite-domain study of grammar expansion, CEGIS and observability.
No external system. All truth tables are generated in this program."""
import random, itertools, math, time, csv, json, statistics, pathlib
ROOT=pathlib.Path(__file__).resolve().parent
N=8; SIZE=1<<N; FULL=(1<<SIZE)-1
DEGREES=range(1,6); SEEDS=(2026120301,2026120302); PER=200; HIDDEN_PER=200

def make_basis(n,order,max_degree=4):
    m=sorted([m for m in range(1<<n) if m.bit_count()<=max_degree],key=lambda m:(m.bit_count(),m))
    cols=[sum(1<<i for i,x in enumerate(order) if x&m==m) for m in m]
    rows=[sum(1<<j for j,term in enumerate(m) if x&term==term) for x in order]
    limits={d:sum(t.bit_count()<=d for t in m) for d in range(1,max_degree+1)}
    return m,cols,rows,limits

def truth_of_coeff(c,cols):
    pred=0
    while c:
        bit=c&-c; pred^=cols[bit.bit_length()-1]; c^=bit
    return pred

class Solver:
    def __init__(self,width,low=False):
        self.width=width; self.low=low; self.mask=(1<<width)-1; self.piv={}
    def add(self,r,b):
        r &= self.mask
        while r:
            j=((r&-r).bit_length()-1) if self.low else r.bit_length()-1
            if j not in self.piv:
                self.piv[j]=(r,b); return True
            a,y=self.piv[j]; r^=a; b^=y
        return b==0
    def solution(self):
        c=0
        for j in sorted(self.piv,reverse=self.low):
            r,b=self.piv[j]
            if ((r&c).bit_count()&1)^b: c|=1<<j
        return c

def cegis(y,basis,domain,mode):
    m,cols,rows,limits=basis
    ds=[1,2,3,4] if mode=='adaptive' else ([1] if mode=='affine' else [4])
    low=(mode=='wide_low'); sample=[]; calls=0; promotions=0; level=0
    solver=Solver(limits[ds[level]],low)
    while True:
        c=solver.solution(); p=truth_of_coeff(c,cols); calls+=1
        diff=(p^y)&domain
        if not diff:
            return dict(status='FIT', degree=max((m[j].bit_count() for j in range(len(m)) if c>>j&1),default=0), labels=len(sample), calls=calls, promotions=promotions, coefficient=c, errors=(p^y).bit_count())
        i=(diff&-diff).bit_length()-1
        sample.append((rows[i],(y>>i)&1))
        ok=solver.add(*sample[-1])
        while not ok:
            level+=1
            if level>=len(ds):
                return dict(status='UNSAT',degree=-1,labels=len(sample),calls=calls,promotions=promotions,coefficient=0,errors=-1)
            promotions+=1; solver=Solver(limits[ds[level]],low)
            ok=True
            for r,b in sample:
                if not solver.add(r,b): ok=False; break

def gen_target(rng,d,order,basis,dense=False):
    # invertible affine transform in visible coordinates: elementary row additions,
    # then offset; latent truth table polynomial is not given to the synthesizer.
    forms=[1<<i for i in range(N)]
    for _ in range(20):
        a,b=rng.sample(range(N),2); forms[a]^=forms[b]
    offset=rng.randrange(1<<N)
    pool=[m for m in range(1<<N) if m.bit_count()<=d]
    high=[m for m in pool if m.bit_count()==d]
    if dense:
        terms=[m for m in pool if rng.getrandbits(1)]
    else:
        terms=rng.sample(pool,min(len(pool),rng.randint(2,12)))
    if not any(t.bit_count()==d for t in terms): terms.append(rng.choice(high))
    latent=[]; y=0
    for i,x in enumerate(order):
        z=offset
        for j,row in enumerate(forms): z^=((x&row).bit_count()&1)<<j
        latent.append(z)
        yy=sum((z&t)==t for t in terms)&1
        y|=yy<<i
    return y,forms,offset,terms

def mobius_degree(y,order,n):
    a=[0]*(1<<n)
    for i,x in enumerate(order): a[x]=(y>>i)&1
    for j in range(n):
        for x in range(1<<n):
            if x>>j&1: a[x]^=a[x^(1<<j)]
    return max((x.bit_count() for x,b in enumerate(a) if b),default=0),a

def eval_scalar(c,terms,x):
    b=0
    for j,t in enumerate(terms):
        if c>>j&1 and x&t==t:b^=1
    return b

def main():
    t0=time.perf_counter(); records=[]; hidden_records=[]; count_checks=0; degree_checks=0; times={}
    example=None
    for seed in SEEDS:
        rng=random.Random(seed); order=list(range(SIZE)); rng.shuffle(order)
        basis=make_basis(N,order); m,cols,rows,limits=basis
        # First 128 randomly ordered states are an exploration pool. Final audit sees all states.
        pool=(1<<128)-1
        for d in DEGREES:
            for k in range(PER):
                dense=(seed==SEEDS[1]); y,forms,offset,terms=gen_target(rng,d,order,basis,dense)
                actual,anf=mobius_degree(y,order,N); degree_checks+=1; assert actual==d
                for regime,domain,modes in [('exact',FULL,['affine','adaptive','wide_low','wide_high']),('pool128',pool,['adaptive','wide_low'])]:
                    for mode in modes:
                        start=time.perf_counter(); r=cegis(y,basis,domain,mode); times[regime+'/'+mode]=times.get(regime+'/'+mode,0)+time.perf_counter()-start
                        if r['status']=='FIT':
                            # Independent scalar implementation for full-domain certificate.
                            active=[term for j,term in enumerate(m) if r['coefficient']>>j&1]
                            err=sum((sum(x&t==t for t in active)&1)!=((y>>i)&1) for i,x in enumerate(order)); count_checks+=SIZE; assert err==r['errors']
                        else: err=-1
                        records.append(dict(seed=seed,target_degree=d,index=k,regime=regime,method=mode,status=r['status'],degree=r['degree'],labels=r['labels'],calls=r['calls'],promotions=r['promotions'],full_errors=err,certificate=(r['status']=='FIT' and err==0)))
                # Independent algebraic interpolation control: all values at x of Hamming weight <= 4,
                # then exact validation. (No need to acquire all 256 to construct the candidate.)
                t_interp=time.perf_counter(); a=[0]*SIZE
                for i,x in enumerate(order):
                    if x.bit_count()<=4:a[x]=(y>>i)&1
                for j in range(N):
                    for x in m:
                        if x>>j&1:a[x]^=a[x^(1<<j)]
                c=sum(1<<j for j,term in enumerate(m) if a[term]); pred=truth_of_coeff(c,cols)
                times['exact/interpolation']=times.get('exact/interpolation',0)+time.perf_counter()-t_interp
                err=(pred^y).bit_count(); count_checks+=SIZE
                records.append(dict(seed=seed,target_degree=d,index=k,regime='exact',method='interpolation',status='FIT',degree=min(d,4),labels=len(m),calls=1,promotions=0,full_errors=err,certificate=(err==0)))
                if example is None and d==2 and k==0:
                    example=dict(seed=seed,degree=d,anf_terms=[term for term,b in enumerate(anf) if b])
        # Sensor task: x alone vs independent extra bit z. Both hidden values occur for every x.
        order9=[x|(z<<8) for z in (0,1) for x in order]; b9=make_basis(9,order9); full9=(1<<512)-1
        for k in range(HIDDEN_PER):
            f,*_=gen_target(rng,2,order,basis,False)
            # gate g is a monomial of order 0,1,2; nonzero by construction.
            gd=k%3; gmask=sum(1<<j for j in rng.sample(range(N),gd)); g=sum(1<<i for i,x in enumerate(order) if x&gmask==gmask)
            y=f|((f^g)<<SIZE); conflicts=g.bit_count()
            # Same visible x, incompatible true labels: strongest possible deterministic accuracy bound.
            err_floor=conflicts; best_correct=512-err_floor
            start=time.perf_counter(); r=cegis(y,b9,full9,'adaptive'); times['extra_sensor']=times.get('extra_sensor',0)+time.perf_counter()-start
            assert r['status']=='FIT' and r['errors']==0
            # Independently validate the new operator with the additional sensor.
            active=[term for j,term in enumerate(b9[0]) if r['coefficient']>>j&1]
            e=sum((sum(x&t==t for t in active)&1)!=((y>>i)&1) for i,x in enumerate(order9)); count_checks+=512; assert e==0
            hidden_records.append(dict(seed=seed,index=k,gate_degree=gd,conflicting_pairs=conflicts,minimum_errors_without_sensor=err_floor,best_accuracy_without_sensor=best_correct/512,with_sensor_certificate=True,with_sensor_labels=r['labels'],with_sensor_degree=r['degree']))
        print('finished',seed,'elapsed',round(time.perf_counter()-t0,2),flush=True)
    for name,data in [('trials.csv',records),('hidden.csv',hidden_records)]:
        with open(ROOT/name,'w',newline='') as f:
            w=csv.DictWriter(f,fieldnames=list(data[0])); w.writeheader(); w.writerows(data)
    summary={'seeds':SEEDS,'targets':len(SEEDS)*PER*5,'hidden_targets':len(hidden_records),'solver_runs':len(records),'full_domain_checks_total':count_checks,'scalar_final_checks':count_checks-len(SEEDS)*PER*5*SIZE,'interpolation_full_checks_bitset':len(SEEDS)*PER*5*SIZE,'degree_invariance_checks':degree_checks,'example':example,'timing_seconds':times,'elapsed_seconds':time.perf_counter()-t0,'by_group':{},'hidden':{}}
    for regime,method in sorted({(r['regime'],r['method']) for r in records}):
        groups={}
        for d in DEGREES:
            z=[r for r in records if r['regime']==regime and r['method']==method and r['target_degree']==d];
            if not z: continue
            fit=[r for r in z if r['status']=='FIT']; cert=[r for r in z if r['certificate']]
            groups[str(d)]=dict(n=len(z),fit=len(fit),cert=len(cert),unsat=len(z)-len(fit),mean_labels=statistics.mean(r['labels'] for r in z),mean_calls=statistics.mean(r['calls'] for r in z),mean_promotions=statistics.mean(r['promotions'] for r in z),mean_errors_among_fit=statistics.mean(r['full_errors'] for r in fit) if fit else None,cert_seed_counts={str(s):sum(r['certificate'] and r['seed']==s for r in z) for s in SEEDS})
        summary['by_group'][regime+'/'+method]=groups
    for gd in range(3):
        z=[r for r in hidden_records if r['gate_degree']==gd]; summary['hidden'][str(gd)]=dict(n=len(z),best_accuracy=z[0]['best_accuracy_without_sensor'],certified=sum(r['with_sensor_certificate'] for r in z),mean_labels=statistics.mean(r['with_sensor_labels'] for r in z))
    summary['pool_rank']={}
    for seed in SEEDS:
        o=list(range(SIZE)); random.Random(seed).shuffle(o); b=make_basis(N,o); summary['pool_rank'][str(seed)]={}
        for d,w in b[3].items():
            g=Solver(w)
            for x in b[2][:128]: assert g.add(x,0)
            summary['pool_rank'][str(seed)][str(d)]={'dimension':w,'rank':len(g.piv),'nullity':w-len(g.piv)}
    summary['note']='Exact CEGIS oracle has the complete finite truth table; counterexample counts do not measure total measurement cost. Timing includes bitset solver/oracle, excludes independent scalar audit and generator; not a repeated timing benchmark.'
    with open(ROOT/'summary.json','w') as f:json.dump(summary,f,indent=2)
    print(json.dumps(summary,indent=2))
if __name__=='__main__':main()
