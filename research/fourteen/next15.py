"""Two calibration cases for fifteen chores. No census of all inputs is claimed."""
from pathlib import Path
import sys
from itertools import combinations,product
from collections import Counter
from fractions import Fraction
root=Path(__file__).resolve().parent
sys.path.insert(0,str(root.parent/'thirteen'))
sys.path.insert(0,str(root/'reserve'))
from next14 import graph,obstruction,matching,check
from capacity import schedule
from test import efx,extended

ceilings=[Fraction(1,2)]*6

def calibrate(base,extra):
    seq=schedule(base,ceilings)
    check(len(seq)>=3)
    final=extended(base,seq[:3],extra)
    x=sum(final,[])
    check(len(x)==15 and efx(final,ceilings))
    g=graph(x)
    rows=[g[1<<i] for i in range(6)]
    check(len(set(rows))==6 and min(len(a^b) for a,b in combinations(rows,2))>=2)
    check(all(len(g[a])>=a.bit_count()+1 for a in range(1,64)))
    check(x.count(0)<=5 and max(a.bit_count() for a in x)<=4)
    u=[a for a,b in Counter(x).items() if a and b%6]
    check(len(u)>=8 and all(any(y&1<<i for y in u) for i in range(6)))
    outcomes=Counter()
    for p in combinations(range(6),3):
        kind,t=obstruction(g,sum(1<<i for i in p))
        check(kind!='pass' and matching(6,x,p) is None)
        outcomes[kind]+=1
    # For fixed owners, giving each new item the mask of all agents
    # except its owner simultaneously maximizes every directed comparison.
    adversary=[63^(1<<i) for i in seq]
    for k in range(len(seq)+1):check(efx(extended(base,seq[:k],adversary[:k]),ceilings))
    print('Masked piles',final,'all 20 held tests fail',sorted(outcomes.items()))
    print('Twelve-item base',base,'maximum ordered additions',seq)

if __name__=='__main__':
    calibrate([[9,17],[18,34],[12,36],[33,10],[20,0],[3,0]],[0]*3)
    tournament=[[(2<<i)|(2<<((i+j)%5)) for j in [1,2]] for i in range(5)]
    calibrate([[1,1]]+tournament,[1,1,0])
    print('PASS')

