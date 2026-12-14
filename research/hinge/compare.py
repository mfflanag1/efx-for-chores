"""Direct Hall comparison on owner subsets for all three graph types."""
from itertools import combinations
from pathlib import Path
from collections import Counter
import json
from audit import surplus, require
from allocate import pattern, ah


def hall(n,s,f,marks):
    active = sum(1<<i for i in marks)
    extra = 4 if len(marks)==1 else 3
    left = s-1 if not marks else s-3 if len(marks)==1 else s-4
    slack = [v-extra*(A&active).bit_count() for A,v in enumerate(f)]
    if min(slack)<0:
        return False
    relevant = [(A,v) for A,v in enumerate(slack) if v<2*left]
    for row in combinations([i for i in range(n) if i not in marks],left):
        T = sum(1<<i for i in row)
        if all(2*(A&T).bit_count()<=v for A,v in relevant):
            return True
    return False


def run():
    counts = Counter()
    for row in Path('examples.jsonl').read_text().splitlines():
        tag,n,x,records = json.loads(row)
        if n>7 or tag=='scattered' and counts['random']>=70:
            continue
        if tag=='scattered':
            counts['random']+=1
        counts['profiles']+=1
        f = surplus(n,x)
        s = len(x)-2*n
        for size in range(3):
            for marks in combinations(range(n),size):
                B = pattern(n,tuple(x),marks)
                actual = B is not None and not isinstance(B,ah.Barrier)
                require(actual==hall(n,s,f,marks),('disagreement',x,marks))
                key = ['ordinary','five','double'][size]
                counts[key+' yes' if actual else key+' no']+=1
                if actual:
                    require(sorted(z for P in B for z in P)==[z for z,m in enumerate(x) if m],'partition')
                    for i,P in enumerate(B):
                        require(all(x[z]>>i&1 for z in P),'item not cheap')
                        require(len(P) in ((6-size,) if i in marks else (1,3)),'demand')
    for key in ['ordinary','five','double']:
        require(counts[key+' yes'] and counts[key+' no'],key)
    print(dict(sorted(counts.items())))
    print('PASS')

if __name__=='__main__':
    run()
