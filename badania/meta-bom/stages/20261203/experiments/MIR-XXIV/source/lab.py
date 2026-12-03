import itertools, math, time, json, csv
from functools import lru_cache
from pathlib import Path
import numpy as np
from fractions import Fraction as F

OUT=Path(__file__).resolve().parent
T=12; L=4; K=3; P0=.5; P1=.85; EPS=.3; Q=(.64,.85)
WEIGHTS=[0,.001,.005,.01,.02,.03,.05,.075,.1,.15,.2,.3,.5,1,2]
# each action obtains one bit; strong read resets age AFTER observing. All costs refer to no-reset counterfactual coupled by shared uniforms.
@lru_cache(None)
def odds(c):
    return math.prod(r**v for r,v in zip((1.28,.72,1.7,.3),c))
def increment(c,a,y,active):
    if not active: return c
    z=list(c); z[2*a+(1-y)]+=1; return tuple(z)
def age_next(age,a): return 0 if a else min(K,age+1)
def follow_missing(age): return sum(min(K,age+j)<K for j in range(L))

def solve(lam):
    policy={}
    @lru_cache(None)
    def dp(t,age,c):
        r=odds(c); post=r/(1+r)
        if t==T:
            return min(post,1-post),post*(P1-P0)*follow_missing(age),0.
        damage=post*(P1-P0)*(t>=K and age<K)
        vals=[]
        for a in range(2):
            q=Q[a] if age==K else .5
            pr=.5*(1-post)+q*post
            m=[]
            for y in (0,1): m.append(dp(t+1,age_next(age,a),increment(c,a,y,age==K)))
            vals.append((sum((1-pr,pr)[j]*m[j][0] for j in (0,1)),damage+sum((1-pr,pr)[j]*m[j][1] for j in (0,1)),a+sum((1-pr,pr)[j]*m[j][2] for j in (0,1))))
        a=min(range(2),key=lambda j:(vals[j][0]+lam*vals[j][1],vals[j][1],vals[j][2])); policy[t,age,c]=a
        return vals[a]
    result=dp(0,0,(0,0,0,0)); return result,policy,dp.cache_info().currsize

def static_eval(seq):
    age=0; damage=0; m=[0,0]
    for t,a in enumerate(seq):
        damage+=int(t>=K and age<K)
        if age==K: m[a]+=1
        age=age_next(age,a)
    damage+=follow_missing(age)
    err=0.
    for i in range(m[0]+1):
        for j in range(m[1]+1):
            coeff=math.comb(m[0],i)*math.comb(m[1],j)
            b=.5**sum(m); v=Q[0]**i*(1-Q[0])**(m[0]-i)*Q[1]**j*(1-Q[1])**(m[1]-j)
            err+=.5*coeff*min(b,v)
    return err,.5*(P1-P0)*damage,sum(seq)

def static_enumerate():
    return [(seq,*static_eval(seq)) for seq in itertools.product(range(2),repeat=T)]

def hull(rows):
    # minimum error at each damage (integer multiples of .175)
    pts={}
    for seq,e,d,n in rows:
        k=round(d/(.5*(P1-P0)))
        if k not in pts or (e,n)<(pts[k][1],pts[k][3]): pts[k]=(seq,e,d,n)
    front=[]
    for row in sorted(pts.values(),key=lambda x:x[2]):
        if front and row[1]>=front[-1][1]-1e-14: continue
        while len(front)>=2:
            a,b=front[-2:]; slope1=(b[1]-a[1])/(b[2]-a[2]); slope2=(row[1]-b[1])/(row[2]-b[2])
            if slope1<slope2-1e-14: break
            front.pop()
        front.append(row)
    return front

def best_static_at(front,d):
    for a,b in zip(front,front[1:]):
        if a[2]<=d<=b[2]+1e-12:
            w=(d-a[2])/(b[2]-a[2]); return (1-w)*a[1]+w*b[1],a,b,w
    a=front[-1] if d>=front[-1][2] else front[0]; return a[1],a,a,0.

if __name__=='__main__':
    start=time.perf_counter(); rows=static_enumerate(); front=hull(rows)
    print('static hull',front)
    allres=[]
    for lam in WEIGHTS:
        vals,pol,n=solve(lam); best=best_static_at(front,vals[1]); print(lam,vals,n,'static',best[0], 'gain',best[0]-vals[0]); allres.append((lam,vals,best[0],n))
    print('time',time.perf_counter()-start)

# Independent exact rational optimization and forward verifier for the reported point.
RF=(F(32,25),F(18,25),F(17,10),F(3,10)); QF=(F(16,25),F(17,20)); DELTA=F(7,20)
@lru_cache(None)
def odds_f(c): return math.prod(r**v for r,v in zip(RF,c))

def solve_exact(lam=F(1,10)):
    policy={}
    @lru_cache(None)
    def dp(t,age,c):
        r=odds_f(c); post=r/(1+r)
        if t==T: return min(post,1-post),post*DELTA*follow_missing(age),F(0)
        damage=post*DELTA*(t>=K and age<K)
        vals=[]
        for a in range(2):
            pr=(1-post)/2+(QF[a] if age==K else F(1,2))*post
            m=[dp(t+1,age_next(age,a),increment(c,a,y,age==K)) for y in (0,1)]
            vals.append(tuple((1-pr)*m[0][j]+pr*m[1][j]+(damage if j==1 else a if j==2 else 0) for j in range(3)))
        a=min(range(2),key=lambda j:(vals[j][0]+lam*vals[j][1],vals[j][1],vals[j][2])); policy[t,age,c]=a
        return vals[a]
    result=dp(0,0,(0,0,0,0)); return result,policy,dp.cache_info().currsize

def forward_verify(policy, real_k=K, real_p=F(17,20), seq=None):
    # Full binary observation tree, evaluated by unnormalized joint masses per hypothesis.
    # Does not invoke Bellman recursion, or conditional posterior for computing error.
    err=F(0); damage=F(0); resets=F(0); action_times=[F(0) for _ in range(T)]; reset_hist=[F(0) for _ in range(T+1)]; false_neg=F(0); false_pos=F(0)
    leaves=0; branches=0
    def visit(t,age,c,m0,m1,nr):
        nonlocal err,damage,resets,leaves,branches,false_neg,false_pos
        if t==T:
            # Classification rule is nominal even under shift.
            pred=odds_f(c)>1
            err+=m0 if pred else m1
            false_pos+=m0 if pred else 0; false_neg+=m1 if not pred else 0
            damage+=m1*(real_p-F(1,2))*sum(t+j>=real_k and age+j<real_k for j in range(L))
            reset_hist[nr]+=m0+m1; leaves+=1; return
        a=seq[t] if seq is not None else policy[t,min(K,age),c]
        if a:
            resets+=m0+m1; action_times[t]+=m0+m1
        damage+=m1*(real_p-F(1,2))*(t>=real_k and age<real_k)
        p=real_p if age>=real_k else F(1,2)
        q=p if a else F(3,10)+F(2,5)*p
        for y in (0,1):
            branches+=1
            visit(t+1,0 if a else age+1,increment(c,a,y,age>=K),m0/2,m1*(q if y else 1-q),nr+a)
    visit(0,0,(0,0,0,0),F(1,2),F(1,2),0)
    return dict(error=err,damage=damage,resets=resets,fnr=2*false_neg,fpr=2*false_pos,action_times=action_times,reset_hist=reset_hist,leaves=leaves,branches=branches)

@lru_cache(None)
def exact_static_err(m0,m1):
    err=F(0)
    for i in range(m0+1):
        for j in range(m1+1):
            c=math.comb(m0,i)*math.comb(m1,j)
            b=F(1,2)**(m0+m1); v=QF[0]**i*(1-QF[0])**(m0-i)*QF[1]**j*(1-QF[1])**(m1-j)
            err+=c*min(b,v)/2
    return err

def exact_static(seq):
    age=0; n=0; m=[0,0]
    for t,a in enumerate(seq):
        n+=int(t>=K and age<K)
        if age==K: m[a]+=1
        age=age_next(age,a)
    n+=follow_missing(age)
    return exact_static_err(*m),DELTA*n/2,F(sum(seq))

def encode_policy(policy):
    base=T+1; powers=np.array([base**i for i in range(4)],dtype=np.int64)
    tab=np.full((T,K+1,base**4),-1,dtype=np.int8)
    for (t,age,c),a in policy.items(): tab[t,age,int(np.dot(c,powers))]=a
    # terminal likelihood sign is exact for all reachable posterior counters; no float decision ties
    pred=np.zeros(base**4,dtype=bool)
    for c in itertools.product(range(base),repeat=4):
        if sum(c)<=T: pred[int(np.dot(c,powers))]=odds_f(c)>1
    return tab,pred,powers

def monte(policy, mix, n=500_000, seed=20261203):
    tab,pred,powers=encode_policy(policy)
    rng=np.random.default_rng(seed); names=['passive','intrusive','best_static_mix','adaptive','static_min_error']
    stats={name:np.zeros(6,dtype=np.int64) for name in names}; pair=np.zeros(4,dtype=np.int64)
    for start in range(0,n,50_000):
        size=min(50_000,n-start)
        h=rng.random(size)<.5; u=rng.random((T+L,size)); v=rng.random((T,size)); mix_draw=rng.random(size)<float(mix)
        truth0=u<np.where((np.arange(T+L)[:,None]>=K)&h[None,:],P1,P0)
        trial={}
        for name in names:
            age=np.zeros(size,dtype=np.int16); code=np.zeros(size,dtype=np.int64); nr=np.zeros(size,dtype=np.int16); diff=np.zeros(size,dtype=np.int16)
            for t in range(T+L):
                active=age>=K
                x=u[t]<np.where(h&active,P1,P0); diff+=(x!=truth0[t])
                if t>=T: age=np.minimum(K,age+1); continue
                if name=='passive': a=np.zeros(size,dtype=np.int8)
                elif name=='intrusive': a=np.ones(size,dtype=np.int8)
                elif name=='adaptive': a=tab[t,age,code]; assert np.all(a>=0)
                elif name=='best_static_mix': a=(mix_draw & (t==T-1)).astype(np.int8)
                else: a=np.full(size,int(t in (3,7,11)),dtype=np.int8)
                y=x ^ ((a==0)&(v[t]<EPS)); code+=active*powers[2*a+(~y).astype(np.int8)]
                nr+=a; age=np.where(a,0,np.minimum(K,age+1))
            error=pred[code]!=h
            stats[name]+=np.array([error.sum(),diff.sum(),nr.sum(),(diff>0).sum(),(error&h).sum(),(error&~h).sum()])
            trial[name]=(error,diff)
        # paired difference, static - adaptive (positive means benefit)
        delta=trial['best_static_mix'][0].astype(np.int8)-trial['adaptive'][0].astype(np.int8)
        dd=trial['best_static_mix'][1].astype(np.int64)-trial['adaptive'][1].astype(np.int64)
        pair+=np.array([delta.sum(),np.square(delta,dtype=np.int64).sum(),dd.sum(),(dd*dd).sum()])
    result={name:dict(zip(['errors','changed_events','resets','any_changed','false_neg','false_pos'],map(int,s))) for name,s in stats.items()}
    def ci(a,b):
        mean=a/n; sd=math.sqrt(max(0,(b/n-mean**2)/(n-1))); return [mean-1.959964*sd,mean+1.959964*sd]
    return dict(n=n,seed=seed,metrics=result,paired_error_difference_ci=ci(pair[0],pair[1]),paired_damage_difference_ci=ci(pair[2],pair[3]),paired_sums=pair.tolist())

def serialize(x):
    if isinstance(x,F): return {'fraction':str(x),'value':float(x)}
    if isinstance(x,np.integer): return int(x)
    raise TypeError(type(x))

def run():
    start=time.perf_counter(); rows=static_enumerate(); front=hull(rows)
    curve=[]
    for lam in WEIGHTS:
        v,_,n=solve(lam); curve.append(dict(weight=lam,error=v[0],damage=v[1],resets=v[2],static_error_at_equal_damage=best_static_at(front,v[1])[0],states=n))
    exact,policy,n=solve_exact(); v=forward_verify(policy)
    assert (v['error'],v['damage'],v['resets'])==exact
    # prove static optimum for the target damage by supporting line through the first two hull points.
    stat0=exact_static((0,)*T); stat1=exact_static((0,)*(T-1)+(1,)); mix=exact[1]/stat1[1]
    assert 0<=mix<=1
    slope=(stat1[0]-stat0[0])/stat1[1]
    for seq,*_ in rows:
        e,d,_=exact_static(seq)
        assert e>=stat0[0]+slope*d
    same_damage_error=stat0[0]+slope*exact[1]
    d_equal_error=(exact[0]-stat0[0])/slope
    assert 0<=d_equal_error<=stat1[1]
    result=dict(model={'T':T,'followup':L,'memory_threshold':K,'p_nominal':P0,'p_alternative_active':P1,'passive_error':EPS,'prior_H1':.5,'lambda':'1/10'},static_count=len(rows),static_front=[dict(sequence=''.join('S' if a else 'P' for a in seq),error=e,damage=d,resets=nr) for seq,e,d,nr in front],curve=curve,exact_optimum={'error':exact[0],'damage':exact[1],'resets':exact[2],'states':n},forward_verification=v,static_mix={'probability_strong_last':mix,'error':same_damage_error,'damage':exact[1],'resets':mix},static_damage_at_equal_error=d_equal_error,relative_damage_reduction=1-exact[1]/d_equal_error,accuracy_gain=same_damage_error-exact[0],baseline_passive=stat0,baseline_intrusive=exact_static((1,)*T),baseline_best_static=exact_static((0,0,0,1,0,0,0,1,0,0,0,1)))
    # Under model mismatch, verify nominal decision strategy without reoptimizing.
    result['stress_tests']={}
    for label,k,p in [('longer_memory',5,F(17,20)),('weaker_effect',3,F(13,20)),('stronger_effect',3,F(19,20)),('out_of_horizon',16,F(17,20))]:
        result['stress_tests'][label]={'adaptive':forward_verify(policy,k,p),'passive':forward_verify(policy,k,p,seq=(0,)*T)}
    result['exact_analysis_seconds']=time.perf_counter()-start
    t=time.perf_counter(); result['monte_carlo']=monte(policy,mix); result['monte_seconds']=time.perf_counter()-t
    result['total_seconds']=time.perf_counter()-start
    with (OUT/'results.json').open('w') as f: json.dump(result,f,indent=2,default=serialize)
    with (OUT/'static_schedules.csv').open('w') as f:
        w=csv.writer(f); w.writerow(['schedule','bayes_error','counterfactual_damage','resets']); w.writerows((''.join('S' if a else 'P' for a in seq),e,d,nr) for seq,e,d,nr in rows)
    with (OUT/'policy.csv').open('w') as f:
        w=csv.writer(f); w.writerow(['t','age','passive_1','passive_0','strong_1','strong_0','action']); w.writerows((t,age,*c,'S' if a else 'P') for (t,age,c),a in sorted(policy.items()))
    print('EXACT',tuple(map(float,exact)),'states',n,'static mix',float(mix),'static err',float(same_damage_error),'same error cost',float(d_equal_error),'reduction',float(result['relative_damage_reduction']))
    print('BASELINES',[(key,[float(x) for x in result[key]]) for key in ('baseline_passive','baseline_intrusive','baseline_best_static')])
    print('VERIFY', {k:float(vv) if isinstance(vv,F) else vv for k,vv in v.items() if not isinstance(vv,list)})
    print('RESETS distribution',[float(x) for x in v['reset_hist']]); print('ACTIONS per t',[float(x) for x in v['action_times']]); print('STRESS',[(lab,[(m,float(val['error']),float(val['damage']),float(val['fnr'])) for m,val in vals.items()]) for lab,vals in result['stress_tests'].items()]); print('MC',result['monte_carlo']); print('TIMES',result['exact_analysis_seconds'],result['monte_seconds'],result['total_seconds'])
if __name__=='__main__': run()
