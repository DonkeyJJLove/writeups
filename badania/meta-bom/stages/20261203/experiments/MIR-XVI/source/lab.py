#!/usr/bin/env python3
"""MIRROR XVI: learned relational abstractions on synthetic Boolean programs.
Python 3.10+, standard library only. Two fixed independent random seeds.
"""
import collections, csv, functools, itertools, json, random, time
from pathlib import Path
OUT=Path(__file__).resolve().parent
CACHE=functools.lru_cache(maxsize=200000)
def A(a,b):return ('a',a,b)
def O(a,b):return ('o',a,b)
def X(a,b):return ('x',a,b)
def N(a):return ('n',a)
OPS=(A,O,X)
@CACHE
def size(e):return 1 if isinstance(e,int) else 1+sum(map(size,e[1:]))
@CACHE
def variables(e):return (e,) if isinstance(e,int) else tuple(dict.fromkeys(v for c in e[1:] for v in variables(c)))
def rename(e,m):return m[e] if isinstance(e,int) else (e[0],*(rename(c,m) for c in e[1:]))
def masks(n):return tuple(sum(1<<j for j in range(1<<n) if (j>>i)&1) for i in range(n))
MASKS={n:masks(n) for n in range(1,7)}; FULL={n:(1<<(1<<n))-1 for n in MASKS}
def truth(e,v,full):
    if isinstance(e,int):return v[e]
    a=truth(e[1],v,full)
    if e[0]=='n':return a^full
    b=truth(e[2],v,full)
    if e[0]=='a':return a&b
    if e[0]=='o':return a|b
    if e[0]=='x':return a^b
    raise ValueError(e)
def scalar(e,x):
    if isinstance(e,int):return bool((x>>e)&1)
    a=scalar(e[1],x)
    if e[0]=='n':return not a
    b=scalar(e[2],x)
    if e[0]=='a':return a and b
    if e[0]=='o':return a or b
    if e[0]=='x':return a!=b
    raise ValueError(e)
PERMS={n:[(p,tuple(sum(((j>>k)&1)<<p[k] for k in range(n)) for j in range(1<<n))) for p in itertools.permutations(range(n))] for n in range(2,5)}
@CACHE
def canonical(n,t):return min((sum(((t>>old)&1)<<j for j,old in enumerate(idx)),p) for p,idx in PERMS[n])
@CACHE
def info(e,m):
    vs=variables(e);n=len(vs)
    if n<2 or n>4 or size(e)<5:return None
    if m=='literal':return e,(),e
    b=rename(e,{v:i for i,v in enumerate(vs)})
    if m=='alpha':return b,vs,b
    t=truth(b,MASKS[n],FULL[n]);ct,p=canonical(n,t)
    return (n,ct),tuple(vs[j] for j in p),rename(b,{old:new for new,old in enumerate(p)})
# Generator only: recurring hidden families. The learner receives ASTs, not family labels.
def motif(f,v,form):
    a,b,c,*rest=v;d=rest[0] if rest else None
    if f==0:return [O(A(a,b),A(c,O(a,b))),O(O(A(a,b),A(a,c)),A(b,c)),X(X(A(a,b),A(a,c)),A(b,c)),N(A(A(O(N(a),N(b)),O(N(a),N(c))),O(N(b),N(c))))][form]
    if f==1:return [O(A(a,b),A(N(a),c)),X(c,A(a,X(b,c))),A(O(N(a),b),O(a,c)),N(O(A(a,N(b)),A(N(a),N(c))))][form]
    if f==2:return [N(O(X(a,b),X(b,c))),O(A(A(a,b),c),A(A(N(a),N(b)),N(c))),A(N(X(a,c)),N(X(b,c))),N(O(X(a,b),X(a,c)))][form]
    if f==3:return [X(X(a,b),X(c,d)),X(X(X(a,b),c),d),X(a,X(b,X(c,d))),N(X(N(X(a,c)),X(b,d)))][form]
    if f==4:return [O(A(a,b),A(c,d)),N(A(N(A(a,b)),N(A(c,d)))),O(A(c,d),A(b,a)),A(A(O(a,c),O(a,d)),A(O(b,c),O(b,d)))][form]
    if f==5:return [A(X(a,b),X(c,d)),N(O(N(X(a,b)),N(X(c,d)))),A(O(A(a,N(b)),A(N(a),b)),X(c,d)),N(O(N(X(d,c)),N(X(b,a))))][form]
    if f==6:return X(d,A(a,X(b,c)))
    if f==7:return A(O(a,b),O(c,d))
    if f==8:return O(X(a,b),A(c,d))
    if f==9:return N(O(A(a,b),X(c,d)))
    raise ValueError(f)
def shuffle_comm(e,rng):
    if isinstance(e,int):return e
    cs=[shuffle_comm(c,rng) for c in e[1:]]
    if len(cs)==2 and rng.random()<.5:cs.reverse()
    return (e[0],*cs)
def randomize_gates(e,rng):
    if isinstance(e,int):return e
    cs=[randomize_gates(c,rng) for c in e[1:]]
    return (rng.choice('aox') if len(cs)==2 else 'n',*cs)
def generate(rng,n,group,number):
    res=[]
    for i in range(number):
        fs=range(6,10) if group=='novel' else range(6)
        forms=range(2,4) if group=='rewritten' else range(2)
        parts=[]
        for _ in range(rng.randint(1,3)):
            f=rng.choice(fs);ar=3 if f<3 else 4
            p=shuffle_comm(motif(f,rng.sample(range(n),ar),rng.choice(forms)),rng)
            if group=='randomized':p=randomize_gates(p,rng)
            parts.append(p)
        e=parts[0]
        for p in parts[1:]:e=rng.choice(OPS)(e,p)
        if rng.random()<.3:e=rng.choice(OPS)(e,rng.randrange(n))
        if rng.random()<.2:e=N(e)
        res.append(e)
    return res
def nodes(e):
    if not isinstance(e,int):
        yield e
        for c in e[1:]:yield from nodes(c)
def mine(trees,m,limit=16):
    gain=collections.Counter();supp=collections.Counter();reps={}
    for e in trees:
        seen=set()
        for sub in nodes(e):
            r=info(sub,m)
            if r is None:continue
            k,args,b=r;g=size(sub)-1-len(args)
            if g<=0:continue
            gain[k]+=g;seen.add(k)
            cand=(size(b),repr(b),b,len(args))
            if k not in reps or cand[:2]<reps[k][:2]:reps[k]=cand
        supp.update(seen)
    cand=[]
    for k,g in gain.items():
        s,_,b,a=reps[k];dc=s+a+1
        if supp[k]>=5 and g>dc:cand.append((g-dc,repr(k),k,b,a,supp[k]))
    cand.sort(key=lambda c:(-c[0],c[1]))
    return {c[2]:(i,c[3],c[4],c[5]) for i,c in enumerate(cand[:limit])},len(cand)
def compress(e,m,lib):
    if isinstance(e,int):return 1,e
    kids=[compress(c,m,lib) for c in e[1:]]
    best=(1+sum(k[0] for k in kids),(e[0],*(k[1] for k in kids)))
    r=info(e,m)
    if r is not None:
        k,args,_=r
        if k in lib and 1+len(args)<best[0]:best=(1+len(args),('m',lib[k][0],*args))
    return best
def expand(e,defs):
    if isinstance(e,int):return e
    if e[0]=='m':
        b,a=defs[e[1]]
        return rename(b,e[2:]) if a else b
    return (e[0],*(expand(c,defs) for c in e[1:]))
def controls():
    for f in range(6):
        n=3 if f<3 else 4
        vals=[truth(motif(f,list(range(n)),i),MASKS[n],FULL[n]) for i in range(4)]
        assert len(set(vals))==1,(f,vals)
    for e in generate(random.Random(44),6,'rewritten',200):
        for sub in nodes(e):
            r=info(sub,'semantic')
            if r:
                (n,t),args,b=r
                assert truth(b,MASKS[n],FULL[n])==t
                assert truth(rename(b,args),MASKS[6],FULL[6])==truth(sub,MASKS[6],FULL[6])
# Bounded catalogue synthesis; semantic deduplication for every strategy.
# Learned primitives can be applied directly to distinct variables, not arbitrary subexpressions.
def seeds(lib,n=4):
    for i,b,a,_ in sorted(lib.values()):
        if 2<=a<=n:
            for p in itertools.permutations(range(n),a):yield truth(b,tuple(MASKS[n][j] for j in p),FULL[n]),rename(b,p)
def search(lib,budget=150000,n=4):
    full=FULL[n];initial=sorted(MASKS[n]);seen={x:0 for x in initial};witness={x:i for i,x in enumerate(MASKS[n])};levels=[initial];count=0
    start=time.perf_counter();reached=collections.Counter()
    def add(t,arr,level,w):
        nonlocal count
        count+=1
        if t not in seen:seen[t]=count;arr.append(t);reached[level]+=1;witness[t]=w()
    def finish():return seen,witness,count,(time.perf_counter()-start)*1000,dict(reached)
    for level in range(1,12):
        cur=[]
        if level==1 and lib:
            for val,body in seeds(lib,n):
                add(val,cur,level,lambda:body)
                if count>=budget:return finish()
        for x in levels[level-1]:
            add(x^full,cur,level,lambda:N(witness[x]))
            if count>=budget:return finish()
        for i in range((level-1)//2+1):
            j=level-1-i
            for ix,x in enumerate(levels[i]):
                for y in (levels[j][ix:] if i==j else levels[j]):
                    for op,t in zip(OPS,(x&y,x|y,x^y)):
                        add(t,cur,level,lambda:op(witness[x],witness[y]))
                        if count>=budget:return finish()
        levels.append(sorted(cur))
    return finish()
def run():
    controls();tstart=time.perf_counter();summaries=[];raw=[];sr=[];all_lib=[];lib_stats=[];search_raw=[]
    for rep,seed in enumerate((20261203,20261217),1):
        for func in (size,variables,canonical,info):func.cache_clear()
        train=generate(random.Random(seed),6,'train',1500);trainset=set(train)
        test={g:generate(random.Random(seed+100+10*j),6,g,1500) for j,g in enumerate(('transfer','rewritten','novel','randomized'))}
        synth={g:generate(random.Random(seed+500+10*j),4,g,1000) for j,g in enumerate(('transfer','rewritten','novel','randomized'))}
        libs={};md={}
        for m in ('literal','alpha','semantic'):
            t=time.perf_counter();lib,eligible=mine(train,m);ms=1000*(time.perf_counter()-t)
            libs[m]=lib;dc=sum(size(b)+a+1 for _,b,a,_ in lib.values());md[m]={'mine_ms':ms,'eligible':eligible,'size':len(lib),'definition_tokens':dc}
            lib_stats.append({'rep':rep,'method':m,**md[m]})
            for k,(i,b,a,support) in lib.items():all_lib.append({'rep':rep,'method':m,'id':i,'arity':a,'body':b,'key':repr(k),'training_support':support})
        for g,trees in {'train':train,**test}.items():
            original=[size(e) for e in trees];original_tt=[sum(int(scalar(e,x))<<x for x in range(64)) for e in trees]
            for m,lib in libs.items():
                defs={i:(b,a) for i,b,a,_ in lib.values()};t=time.perf_counter();encoded=[compress(e,m,lib) for e in trees];enc_ms=1000*(time.perf_counter()-t)
                costs=[c for c,_ in encoded];t=time.perf_counter()
                for ix,(e,(c,ce)) in enumerate(zip(trees,encoded)):
                    ok=original_tt[ix]==truth(expand(ce,defs),MASKS[6],FULL[6]);assert ok,(m,e,ce)
                    raw.append((rep,g,ix,m,original[ix],c,int(ok),int(e not in trainset)))
                check_ms=1000*(time.perf_counter()-t);total=sum(original);comp=sum(costs);dc=md[m]['definition_tokens'];new=[i for i,e in enumerate(trees) if e not in trainset]
                summaries.append({'rep':rep,'group':g,'method':m,'n':len(trees),'original':total,'encoded':comp,'definitions':dc,'net_saving_pct':100*(1-(comp+dc)/total),'covered':sum(x<y for x,y in zip(costs,original)),'encoding_ms':enc_ms,'verify_ms':check_ms,'unseen_exact_ast':len(new),'unseen_base':sum(original[i] for i in new),'unseen_encoded':sum(costs[i] for i in new)})
        direct={t for m in ('alpha','semantic') for t,_ in seeds(libs[m])}|set(MASKS[4])
        for m in ('base','alpha','semantic'):
            seen,witness,count,ms,reached=search(libs.get(m,{}));sr.append({'rep':rep,'method':m,'candidate_evaluations':count,'unique_functions':len(seen),'build_ms':ms,'by_level':reached})
            checked=set()
            for g,trees in synth.items():
                ts=[sum(int(scalar(e,x))<<x for x in range(16)) for e in trees];uniq=set(ts);nonseed=uniq-direct
                for ix,t in enumerate(ts):search_raw.append((rep,g,ix,m,t,seen.get(t,-1),int(t not in direct)))
                for t in (uniq&seen.keys())-checked:
                    assert sum(int(scalar(witness[t],x))<<x for x in range(16))==t;checked.add(t)
                row={'rep':rep,'method':m,'group':g,'tasks':len(ts),'unique_targets':len(uniq),'hit':sum(t in seen for t in ts),'unique_hit':sum(t in seen for t in uniq),'nonseed_unique':len(nonseed),'nonseed_unique_hit':sum(t in seen for t in nonseed)}
                for b in (1000,10000,50000,150000):row[f'hit_{b}']=sum(seen.get(t,10**9)<=b for t in ts)
                sr.append(row)
            sr.append({'rep':rep,'method':m,'independently_verified_witnesses':len(checked),'witness_assignments':len(checked)*16})
        print('rep',rep,'library',md,flush=True)
        for s in summaries:
            if s['rep']==rep:print(s['group'],s['method'],round(s['net_saving_pct'],2),s['covered'],flush=True)
        for s in sr:
            if s['rep']==rep:print(s,flush=True)
    with (OUT/'compression.csv').open('w',newline='') as f:
        w=csv.writer(f);w.writerow(['rep','group','task','method','base_tokens','encoded_tokens','equivalent','unseen_exact_ast']);w.writerows(raw)
    with (OUT/'synthesis.csv').open('w',newline='') as f:
        w=csv.writer(f);w.writerow(['rep','group','task','method','truth_table','first_candidate_index','outside_seed_union']);w.writerows(search_raw)
    result={'seconds':time.perf_counter()-tstart,'compression':summaries,'synthesis':sr,'library_stats':lib_stats,'seeds':[20261203,20261217],'total_program_checks':len(raw),'truth_assignments_checked':len(raw)*64}
    (OUT/'summary.json').write_text(json.dumps(result,indent=2));(OUT/'library.json').write_text(json.dumps(all_lib,indent=2));print('DONE',result['seconds'],flush=True)
if __name__=='__main__':run()
