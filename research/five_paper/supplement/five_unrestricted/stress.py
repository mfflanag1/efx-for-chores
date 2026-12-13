"""Labelled tests covering every branch of five.py. The proof uses the exact verifiers."""
import json
from collections import Counter
from fractions import Fraction
from random import Random
from five import ROWS, construct, distances, load, require

def test():
    rng=Random(121251)
    paths=Counter()
    total=checks=personal=0
    def one(tags,r=None):
        nonlocal total,checks,personal
        total+=len(tags)
        if r is None:
            personal+=1
            lower=[rng.choice([Fraction(0),Fraction(1,2),Fraction(1,10**15+1),Fraction(4,11)]) for i in ROWS]
        else:lower=[1/r]*5
        piles,branch=construct(tags,lower,r)
        paths[branch]+=1
        require(sorted(sum(piles,[]))==list(range(len(tags))))
        for i,w in enumerate(piles):
            x=lower[i]
            price=[x.numerator if j&(1<<i) else x.denominator for j in tags]
            sums=[sum(price[j] for j in q) for q in piles]
            for e in w:
                checks+=5
                require(all(sums[i]-price[e]<=v for v in sums))
    prices=[Fraction(x) for x in (1,'11/6',2,'20000000000000001/10000000000000000','5/2',3,'101/25',10**32+5)]
    for w in load('lost')+load('lost2'):
        masks=[ord(c)-65 for c in w]
        one(masks)
        one(masks+[0]*15+[15,23,27,29,30,31],Fraction(7,2))
        one(masks+[1]*5)
        one(masks+[1]*10+[2]*5)
        one(masks+[1]*70,Fraction(201,100))
    for r in prices:
        for masks in ([],[31]*20,[0]*37,[3,7,10,20,24,12],[1,2,4,8,16],
                      list(range(32))*3,[3,7,26,20,24,12],[3,3,7,7,12,24],[17]*6+[18]*9+[31]):
            one(masks,r)
    for k in range(4500):
        use=rng.sample(range(32),rng.randint(1,32))
        masks=rng.choices(use,k=rng.randint(0,120))
        core=[i for i,j in enumerate(masks) if j.bit_count()<=3]
        if k%3==0 and min(distances(core,masks))>=2:one(masks)
        else:one(masks,rng.choice(prices))
    expected={'near_equal','near_swap','near_one','level0','level1','level2','terminal1','terminal2','repeat','round_robin'}
    require(set(paths)==expected)
    return dict(paths=paths,executions=sum(paths.values()),items=total,comparisons=checks,personalized=personal)
if __name__=='__main__':print(json.dumps(test(),sort_keys=True,indent=2))
