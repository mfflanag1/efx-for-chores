"""Exact verifier. No constructor or graph library imports."""
from collections import Counter
from itertools import combinations_with_replacement
from pathlib import Path
import json


def require(ok,info):
    if not ok:raise ValueError(info)


def surplus(n,x):
    N=[sum(1<<z for z,m in enumerate(x) if m>>i&1) for i in range(n)]
    unions=[0]
    for row in N:unions.extend(u|row for u in unions[:])
    return [v.bit_count()-A.bit_count() for A,v in enumerate(unions)]


def verify(n,x,B,r,unit):
    require(len(B)==n and all(B) and sorted(z for row in B for z in row)==list(range(len(x))),('partition',x,B))
    for i,P in enumerate(B):
        prices=[unit if v>>i&1 else r for v in x]
        limit=min([sum(prices[z] for z in Q) for a,Q in enumerate(B) if a!=i]+[2*r])
        for z in P:
            lhs=sum(prices[w] for w in P if z!=w)
            require(lhs<=limit,('EFX or 2r',n,x,B,r,unit,i,z,lhs,limit))
    return len(x)*(n-1)


def census3():
    for s in range(1,4):
        for x in combinations_with_replacement(range(8),6+s):
            if all(sum(bool(A&v) for v in x)>=s+A.bit_count() for A in range(1,8)):
                yield x


def run():
    traces=Counter()
    summary=Counter()
    tags=Counter()
    seen=set()
    small=set()
    six=Counter()
    for row in Path('examples.jsonl').read_text().splitlines():
        tag,n,x,records=json.loads(row)
        s=len(x)-2*n
        require(1<=s<=n and all(type(v)==int and 0<=v<1<<n for v in x),row)
        f=surplus(n,x)
        require(min(f[1:])>=s,('hypotheses',x))
        j=f[-1]-s
        uncovered=(1<<n)-1
        for A in range(1,1<<n):
            if f[A]==s:uncovered &= ~A
        summary['rootless']+=uncovered==0
        summary['at equality']+=min(f[1:])==s
        summary['largest n']=max(n,summary['largest n'])
        summary['largest s']=max(s,summary['largest s'])
        if n==6 and s==5 and not uncovered and max(v.bit_count() for v in x)<=4:
            six[j]+=1
        seen.add((n,tuple(x)))
        tags[tag]+=1
        if tag=='census':
            require(n==3,tag)
            small.add(tuple(x))
        lo=1
        for a,b,B,log in records:
            require(a==lo and a>0 and (b>a or b==0),row)
            lo=b
            traces.update(log)
            summary['intervals']+=1
            summary['directed checks']+=verify(n,x,B,a,1)
            summary['directed checks']+=verify(n,x,B,b,1) if b else verify(n,x,B,1,0)
        require(lo==0,'final ray')
    require(small==set(census3()),'incomplete census')
    require(sum(tags.values())==len(seen),'duplicate')
    required=['compressed','root','guarded','private cycle','alternating mixed','alternating balanced',
              'join pair','subdivide','round','slope 2','slope 3','wide','shift 1','lower','middle','exchange','abundant']
    require(all(traces[key] for key in required),('coverage',traces))
    print('records',len(seen),dict(sorted(tags.items())))
    print('totals',dict(sorted(summary.items())))
    print('six agents at 17, no root, mask sizes <=4, by j',dict(sorted(six.items())))
    print('execution labels',dict(sorted(traces.items())))
    print('PASS')


if __name__=='__main__':run()
