import itertools, json

def partitions(n):
    def rec(a):
        if len(a)==n:
            yield tuple(a)
        else:
            for k in range(max(a, default=-1)+2):
                yield from rec(a+[k])
    return list(rec([]))

def ref(p,q):
    return all(p[i]!=p[j] or q[i]==q[j] for i in range(len(p)) for j in range(len(p)))

def norm(a):
    m={}
    return tuple(m.setdefault(v,len(m)) for v in a)

def main():
    P=partitions(4)
    S=list(itertools.permutations(range(4)))
    A=(0,0,1,1)
    c=ok=good=bad=fixed=0
    for p,g in itertools.product(P,S):
        gp=norm(p[i] for i in g)
        ga=norm(A[i] for i in g)
        c+=1
        ok+=ref(p,A)==ref(gp,ga)
        good+=ref(p,A)
        bad+=ref(p,A) and not ref(gp,A)
        fixed+=gp==p
    result=dict(partition_counts=[dict(n=n,partitions=len(partitions(n))) for n in range(1,6)],transport_cases=c,decision_sufficiency_preserved_with_transport=ok,initially_sufficient_pairs=good,initially_sufficient_but_fail_if_decision_not_transported=bad,fixed_partitions=fixed)
    assert c==ok==360
    print(json.dumps(result,indent=2))

if __name__=="__main__":
    main()
