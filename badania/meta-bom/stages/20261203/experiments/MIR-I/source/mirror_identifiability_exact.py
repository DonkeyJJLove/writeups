import itertools, collections, math, json
from pathlib import Path

def rank(xs):
    b = {}
    for x in xs:
        while x:
            j = x.bit_length()-1
            if j in b: x ^= b[j]
            else: b[j] = x; break
    return len(b)

def act(rows,x):
    return sum(((r&x).bit_count()%2)<<j for j,r in enumerate(rows))

ops=[a for a in itertools.product(range(1,8),repeat=3) if rank(a)==3]
classes = {key: collections.defaultdict(list) for key in ('full','one_bit','two_bits')}
for a in ops:
    for x0 in range(8):
        x=x0; tr=[x]
        for _ in range(4): x=act(a,x);tr.append(x)
        for key,mask in [('full',7),('one_bit',1),('two_bits',3)]:
            classes[key][tuple(x&mask for x in tr)].append((a,x0,rank(tr[:-1])))
summary={}
for key,group in classes.items():
    h=collections.Counter(); by_d=collections.Counter(); unique_a=unique_x=unique_pair=0
    for members in group.values():
        k=len({a for a,x,d in members}); q=len({x for a,x,d in members}); h[len(members)]+=1
        unique_a += len(members)*(k==1); unique_x +=len(members)*(q==1); unique_pair+=len(members)*(len(members)==1)
        if key=='full':
            d=members[0][2]; expected=math.prod(8-2**i for i in range(d,3)); assert k==expected; by_d[(d,k)]+=len(members)
    summary[key]={'classes':len(group),'pair_multiplicity_histogram':dict(sorted(h.items())),'uniquely_identifiable_A_pairs':unique_a,'uniquely_identifiable_x0_pairs':unique_x,'uniquely_identifiable_both_pairs':unique_pair,'by_trajectory_input_rank':{f'rank_{d}_operators_{k}':v for (d,k),v in sorted(by_d.items())}}
assert len(ops)==168
out={'operators':len(ops),'initial_states':8,'total_pairs':len(ops)*8,'observations':5,'transitions':4,'results':summary}
Path('/mnt/data/mirror_identifiability_exact.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps(out,indent=2))
