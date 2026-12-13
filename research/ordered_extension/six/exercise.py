from six import allocate,table
from random import Random
random=Random(6113)
tests=delchecks=0
for k,r,p,w in table():
    for count in range(6):
        sigma=random.sample(range(6),6)
        cols=[sum((a>>i&1)<<b for a,b in zip(r,sigma)) for i in range(k)]
        inp=cols*17+[random.randrange(64) for _ in range(12+count)]
        random.shuffle(inp)
        piles=allocate(inp)
        tests+=1
        for i in range(6):
            for low in (0,1):
                costs=[low if m>>i&1 else 1 for m in inp]
                loads=[sum(costs[e] for e in pile) for pile in piles]
                for x in piles[i]:
                    for v in loads:
                        if loads[i]-costs[x]>v:raise RuntimeError("deletion")
                        delchecks+=1
print(tests,"constructor calls and",delchecks,"literal endpoint deletion comparisons PASS")
