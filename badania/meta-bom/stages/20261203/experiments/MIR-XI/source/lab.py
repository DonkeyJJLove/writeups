"""MIRROR CRITICAL XI: exhaustive common-cause topology analysis of LAB X.
Reproduce with Python 3 and NumPy. No external systems or production data.
"""
import itertools, json, time, csv, math
from collections import Counter
from pathlib import Path
import numpy as np
import model_X as m
OUT=Path(__file__).resolve().parent
NAMES=['P0','P1','P2','C','R']
EDGES=list(itertools.combinations(range(5),2)); LABEL=['-'.join(NAMES[i] for i in e) for e in EDGES]
B=len(EDGES); G=1<<B; ALL=G-1; MASKS=np.arange(G); BITS=1<<np.arange(B)
E=(MASKS[:,None]&BITS)!=0; POP=E.sum(1); CR=1<<LABEL.index('C-R')
def label(g):return [LABEL[i] for i in np.flatnonzero(E[g])]
def subs(g):
    z=g
    while True:
        yield z
        if z==0:return
        z=(z-1)&g

def solve_all(T,V,safe,nw):
    k=safe.copy(); hist=[k.sum(1)]; rounds=0
    while True:
        new=np.empty_like(k)
        for lo in range(0,G,32):
            a=k[lo:lo+32]; new[lo:lo+32]=safe[lo:lo+32]&(V[None,:,:]&np.pad(a,((0,0),(0,1)))[:,T[:,:,:nw]].all(3)).any(2)
        assert not (new&~k).any(); rounds+=1
        if np.array_equal(new,k):break
        k=new; hist.append(k.sum(1))
    return k,np.array(hist),rounds

def weighted_auc(y,s,w):
    # Exact weighted rank statistic, half credit for ties.
    y=np.asarray(y,dtype=bool);s=np.asarray(s);w=np.asarray(w,float)
    Wp=w[y].sum(); Wn=w[~y].sum(); neg=0.;ans=0.
    for v in np.unique(s):
        n=w[(s==v)&~y].sum(); p=w[(s==v)&y].sum();ans+=p*(neg+.5*n);neg+=n
    return float(ans/(Wp*Wn))

def path_stats(size,allowed):
    n=int(allowed.bit_count());surv=[];counts=[];rows=[]
    for d in range(n+1):
        ii=[g for g in subs(allowed) if g.bit_count()==d];v=int(sum(size[g]>0 for g in ii))
        counts.append([d,v,len(ii)]);surv.append(v/len(ii))
    for g in subs(allowed):
        if not size[g] or g==allowed:continue
        missing=[int(b) for b in BITS if (allowed&int(b)) and not(g&int(b))]
        f=sum(size[g|b]==0 for b in missing)
        risk=f/len(missing)
        for b in missing:
            rows.append((g,b,int(size[g|b]==0),risk,1/math.comb(n,int(POP[g]))/len(missing)))
    return counts,surv,rows

def robust_dynamic(T,V,safe,static,allowed,nw):
    """At most one permitted edge appears per transition, after action selection.
    Next epoch observes the new topology. No deletion. Environment chooses edge and event.
    Compute backwards on subset lattice; only no-change successors require fixed point.
    """
    dk={}; policies={}; audit=0
    for g in sorted(subs(allowed),key=int.bit_count,reverse=True):
        cap=V.copy()
        for b in BITS:
            b=int(b)
            if allowed&b and not g&b:
                cap &= np.r_[dk[g|b],False][T[:,:,:nw]].all(2)
        k=static[g].copy()
        while True:
            good=cap & np.r_[k,False][T[:,:,:nw]].all(2)&safe[g,:,None]
            new=good.any(1);assert not(new&~k).any();audit+=1
            if np.array_equal(new,k):break
            k=new
        assert (static[allowed]<=k).all() and (k<=static[g]).all()
        dk[g]=k
        good=cap & np.r_[k,False][T[:,:,:nw]].all(2)&safe[g,:,None]
        assert np.array_equal(good.any(1),k)
        policies[g]=m.greedy(good,m.COST[None,:])
        ids=np.flatnonzero(k);a=policies[g][ids]
        assert good[ids,a].all()
        for b in BITS:
            b=int(b)
            if allowed&b and not g&b:
                assert dk[g|b][T[ids,a,:nw]].all()
        assert k[T[ids,a,:nw]].all()
    return dk,policies,audit

def sim_dynamic(T,V,safe,K,allowed,nw,dpol,dk,seed=20261203011,n=100000,h=48):
    rng=np.random.default_rng(seed)
    # Paired trials: same initial states, environmental events and edge changes.
    aedges=np.array([int(b) for b in BITS if allowed&int(b)],dtype=np.int16)
    order=aedges[np.argsort(rng.random((n,len(aedges))),axis=1)]
    when=rng.random((n,h))<.15
    if nw==m.BASE_W:
        prob=m.PNOM
    else:
        prob=m.POOD
    events=rng.choice(nw,(n,h),p=prob).astype(np.uint8)
    graphs=np.zeros((n,h+1),np.int16); progress=np.zeros(n,np.int16);rr=np.arange(n)
    for t in range(h):
        active=when[:,t]&(progress<len(aedges));ii=rr[active]
        graphs[:,t+1]=graphs[:,t];graphs[ii,t+1]|=order[ii,progress[ii]];progress[ii]+=1
    pstat=np.full((G,m.M),-1,dtype=np.int8);pdyn=pstat.copy()
    for g in subs(allowed):
        good=V & np.r_[K[g],False][T[:,:,:nw]].all(2)&safe[g,:,None]
        pstat[g]=m.greedy(good,m.COST[None,:]);pdyn[g]=dpol[g]
    result={};raw={'events':events,'graph_sequence':graphs}
    for popname,initial in [('dynamic_kernel',rng.choice(np.flatnonzero(dk[0]),n)),('nominal_kernel',rng.choice(np.flatnonzero(K[0]),n))]:
        raw[popname+'_initial']=initial
        result[popname]={}
        for pname,p in [('static_kernel',pstat),('dynamic_kernel',pdyn)]:
            x=initial.copy();status=np.zeros(n,np.uint8);steps=np.zeros(n,np.uint8)
            for t in range(h):
                ids=rr[status==0];g=graphs[ids,t];a=p[g,x[ids]]
                stopped=ids[a<0];status[stopped]=1
                ids=ids[a>=0];a=a[a>=0];assert V[x[ids],a].all()
                x[ids]=T[x[ids],a,events[ids,t]];steps[ids]+=1
                fail=ids[~safe[graphs[ids,t+1],x[ids]]];status[fail]=2
            result[popname][pname]={'complete':int((status==0).sum()),'stopped':int((status==1).sum()),'unsafe':int((status==2).sum()),'mean_executed_steps':float(steps.mean()),'initial_population_n':n}
            raw[popname+'_'+pname+'_status']=status;raw[popname+'_'+pname+'_steps']=steps
    assert result['dynamic_kernel']['dynamic_kernel']['complete']==n
    return {'seed':seed,'n_per_initial_population':n,'horizon':h,'mutation_probability_per_step':.15,'results':result},raw

def main():
    start=time.perf_counter();T,V=m.build()
    resources=np.where(m.S==m.L,3,np.where(m.S==m.L+1,4,np.arange(3)[None,:]))
    bad=np.array([(np.isin(resources,e)).sum(1)>1 for e in EDGES]); safe=m.SAFE[None,:]&~(E.astype(np.uint8)@bad.astype(np.uint8)>0)
    assert np.array_equal(safe[CR],(m.S>=m.L).sum(1)<=1)
    summary={'model':{'states':m.M,'resources':NAMES,'edges':LABEL,'graphs':G,'meaning':'Each new edge denotes one common-cause failure domain shared by the two endpoint resources, not a transitive link. Pending domains use private resources until activation. One arbitrary fault domain is assumed. LAB X dynamics unchanged. No probability weights for mutation selection in exact results.'}}
    arrays={'states':m.S,'transitions':T,'valid_actions':V,'safe':safe,'edge_bits':E,'resources':resources}
    csvrows=[]
    for nw in [m.BASE_W,m.W]:
        t=time.perf_counter();K,H,rounds=solve_all(T,V,safe,nw);elapsed=time.perf_counter()-t;size=K.sum(1);ss=safe.sum(1)
        # Every inclusion edge must shrink the kernel. Independently audit all final masks.
        monotone=0; fixed=0
        for g in range(G):
            for b in BITS:
                if not(g&int(b)):
                    assert (K[g|int(b)]<=K[g]).all();monotone+=1
            gg=V & np.r_[K[g],False][T[:,:,:nw]].all(2)&safe[g,:,None]
            assert np.array_equal(gg.any(1),K[g]);fixed+=1
        cuts=[g for g in range(G) if size[g]==0 and all(size[g^int(b)]>0 for b in BITS if g&int(b))]
        assert all((size[g]==0)==any(g&c==c for c in cuts) for g in range(G))
        # Independent scalar audit for all minimal critical sets and all of their immediate predecessors.
        audit_graphs=sorted(set(cuts+[c^int(b) for c in cuts for b in BITS if c&int(b)]+[0]));scalar_count=0
        for g in audit_graphs:
            k=safe[g].copy()
            while True:
                new=np.zeros(m.M,dtype=bool)
                for i in np.flatnonzero(safe[g]):
                    for a in np.flatnonzero(V[i]):
                        scalar_count+=1
                        if all(k[int(j)] for j in T[i,a,:nw]):
                            new[i]=True;break
                if np.array_equal(new,k):break
                k=new
            assert np.array_equal(k,K[g])
        # Distance in number of edge additions, given current graph and admissible set.
        def dist(g,allowed):
            cs=[(c&~g).bit_count() for c in cuts if c&~allowed==0]
            return min(cs,default=None)
        prec={}
        for key,allowed in [('all',ALL),('CR_protected',ALL^CR)]:
            counts,surv,rows=path_stats(size,allowed)
            arr=np.array(rows);g=arr[:,0].astype(int);y=arr[:,2].astype(int);w=arr[:,4];scores={'edge_count':POP[g],'instantaneous_safe_volume':-ss[g],'kernel_volume':-size[g],'exact_critical_completion_risk':arr[:,3]}
            # Exact risk is derived from the same complete topology catalogue, not fitted predictor.
            auc={name:weighted_auc(y,s,w) for name,s in scores.items()}
            prec[key]={'by_edge_count':counts,'survival_uniform_random_order':surv,'first_collapse_prob':[surv[i-1]-surv[i] for i in range(1,len(surv))],'expected_first_collapse_step':sum(surv[:-1]),'eligible_one_edge_transitions':len(rows),'weighted_auc':auc,'distance_distribution_viable_graphs':dict(sorted(Counter(dist(g,allowed) for g in subs(allowed) if size[g]).items())),'base_distance':dist(0,allowed)}
        # Structural design: forbid a set of edges that intersects every critical set.
        protect=[g for g in range(G) if all(g&c for c in cuts)];dmin=min(g.bit_count() for g in protect);mins=[g for g in protect if g.bit_count()==dmin]
        dyn=[]
        for p in mins:
            allowed=ALL^p;dk,dpol,na=robust_dynamic(T,V,safe,K,allowed,nw)
            dyn.append({'protected':label(p),'allowed':label(allowed),'maximal_topology_kernel':int(size[allowed]),'initial_dynamic_kernel':int(dk[0].sum()),'dynamic_fixed_point_iterations':na,'all_dynamic_kernel_sizes':{str(g):int(k.sum()) for g,k in sorted(dk.items())}})
            if p==mins[0]:
                sim,rs=sim_dynamic(T,V,safe,K,allowed,nw,dpol,dk,seed=20261203011+nw)
                for name,val in rs.items():arrays[f'sim_{nw}_{name}']=val
        # State-specific robustness to a single permanent mutation, with or without CR.
        state_margin={}
        for key,allowed in [('all',ALL),('CR_protected',ALL^CR)]:
            first=[int(b) for b in BITS if allowed&int(b)]
            remain=K[0]&K[first].all(0)
            # Minimum edge additions to remove each nominally viable state from the recomputed kernel.
            vi=np.flatnonzero(K[0]);ds=[min((int(g).bit_count() for g in subs(allowed) if not K[g,s]),default=None) for s in vi]
            state_margin[key]={'robust_to_every_single_edge_after_recomputation':int(remain.sum()),'state_distance_distribution':dict(sorted(Counter(ds).items()))}
        # Matched counterexample: same number of edges and safe state count, different infinite-horizon viability.
        witness=None
        for g in np.flatnonzero(size>0):
            gg=np.flatnonzero((size==0)&(ss==ss[g])&(POP==POP[g]));
            if len(gg):
                b=int(gg[0]);witness={'safe_graph':label(g),'safe_graph_kernel':int(size[g]),'critical_graph':label(b),'critical_graph_kernel':int(size[b]),'instantaneous_safe_states_both':int(ss[g]),'edge_count_both':int(POP[g])};break
        info={'runtime_s':elapsed,'fixed_point_rounds':rounds,'base_kernel':int(size[0]),'base_safe':int(ss[0]),'viable_graphs':int((size>0).sum()),'empty_graphs':int((size==0).sum()),'minimal_cuts':[{'mask':c,'edges':label(c),'safe_states':int(ss[c]),'predecessor_kernel_sizes':[int(size[c^int(b)]) for b in BITS if c&int(b)],'kernel_history':H[:,c].tolist()} for c in cuts],'cut_order_distribution':dict(sorted(Counter(c.bit_count() for c in cuts).items())),'single_edges':[{'edge':LABEL[i],'safe_states':int(ss[b]),'kernel':int(size[b])} for i,b in enumerate(BITS)],'precursors':prec,'minimum_protected_edges':dmin,'minimal_protection_designs':dyn,'state_margin':state_margin,'matched_witness':witness,'dynamic_simulation':sim,'monotonicity_checks':monotone,'fixed_point_checks':fixed,'scalar_audit_graphs':len(audit_graphs),'scalar_state_action_checks':scalar_count}
        summary[str(nw)]=info;arrays[f'kernels_{nw}']=K;arrays[f'history_{nw}']=H
        for g in range(G):
            csvrows.append([nw,g,';'.join(label(g)),int(POP[g]),int(ss[g]),int(size[g]),int(g in cuts),dist(g,ALL),dist(g,ALL^CR) if not g&CR else None])
        print(nw, 'viable',info['viable_graphs'],'cuts',info['cut_order_distribution'],'single',info['single_edges'],'prec',prec,'protect',dyn,'state margin',state_margin,'matched',witness,'audit',scalar_count,flush=True)
    summary['elapsed_seconds']=time.perf_counter()-start
    np.savez_compressed(OUT/'raw.npz',**arrays)
    with open(OUT/'topologies.csv','w') as f:
        w=csv.writer(f);w.writerow(['event_support','graph_mask','edges','n_edges','instantaneous_safe','kernel_size','minimal_critical','distance_all','distance_CR_protected']);w.writerows(csvrows)
    (OUT/'summary.json').write_text(json.dumps(summary,indent=2,default=lambda x:x.item() if isinstance(x,np.generic) else x.tolist())+'\n')
    print('elapsed',summary['elapsed_seconds'])
if __name__=='__main__':main()
