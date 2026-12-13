from order import *
from itertools import combinations
from random import Random
rng=Random(20261212)
seen={k:set() for k in range(3,6)}
counts=Counter()
for masks,cap,pi,piles in table():
    k=len(masks)
    checked(k in seen and all(0<m<63 for m in masks) and len(set(masks))==k,"mask alphabet")
    used=Counter(m for p in piles for m in p)
    checked(set(used)<=set(masks) and max(used.values())<=cap<=5,"copy budget")
    verify_order(pi,piles,range(64))
    rows=set()
    for sigma in permutations(masks):
        rows.add(tuple(sorted(sum((m>>i&1)<<j for j,m in enumerate(sigma)) for i in range(6))))
    checked(not rows&seen[k],"duplicate orbit")
    seen[k].update(rows)
    counts[k,cap]+=1
    for s in range(6):
        perm=rng.sample(range(6),6)
        inp=[sum((m>>j&1)<<perm[j] for j in range(6)) for m in masks]*5
        inp.extend(rng.randrange(64) for _ in range(12+(s-len(inp)+sum(map(len,piles)))%6))
        rng.shuffle(inp)
        repeated(inp)
for k in seen:
    def essential(x):
        return all(any(a^(1<<j) in x for a in x) for j in range(k))
    expected={x for x in combinations(range(1<<k),6) if essential(x)}
    checked(seen[k]==expected,"coverage")
    print("columns",k,"row sets",len(expected),"representatives by copy bound",[counts[k,i] for i in range(1,6)])
print("six-agent construction tests",6*sum(counts.values()))
total=0
for n in range(2,16):
    threshold=n*(n-1)
    for m in range(n):
        for extra in (0,n-2,n-1):
            inp=[1<<i for i in range(n-1) for _ in range(2*threshold)]+[1<<(n-1)]*extra+[0]*m
            # Randomly change the agent labels, add arbitrary extra masks and exercise all residues.
            perm=rng.sample(range(n),n)
            inp=[sum((x>>j&1)<<perm[j] for j in range(n)) for x in inp]
            inp.extend(rng.randrange(1<<n) for _ in range(n))
            rng.shuffle(inp)
            distance(n,inp)
            total+=1
print("distance construction tests",total)
print("PASS")
