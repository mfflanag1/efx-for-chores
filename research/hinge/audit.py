"""Exact verifier. No constructor or graph library imports."""
from collections import Counter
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


def run():
    stats=Counter()
    traces=Counter()
    tags=Counter()
    inputs=set()
    sizes=Counter()
    for row in Path('examples.jsonl').read_text().splitlines():
        tag,n,x,records=json.loads(row)
        s=len(x)-2*n
        require(4<=s<=n and all(type(v)==int and 0<=v<1<<n for v in x),tag)
        f=surplus(n,x)
        require(min(f[1:])>=max(3,s-2) and f[-1]-s==s-2,('hypotheses',x))
        j=f[-1]-s
        # Check the group cap wherever AL needs it.
        internal=[f[-1]+A.bit_count()-f[-1-A] for A in range(1<<n)]
        u,a = max((w-3*A.bit_count(),A.bit_count()) for A,w in enumerate(internal))
        require(u<=1 or s-2-2*a-u<=0,'unsupported projection')
        lo=1
        inputs.add((n,tuple(x)))
        tags[tag]+=1
        stats['exact minimum']+=int(min(f[1:])==s-2)
        stats['six agents at 17']+=int((n,s)==(6,5))
        stats['largest n']=max(n,stats['largest n'])
        stats['six agents at 18']+=int((n,s)==(6,6))
        stats['largest s']=max(s,stats['largest s'])
        stats['inventory '+str(j)]+=1
        if n==6 and s==5 and max(z.bit_count() for z in x)<=4:sizes[j]+=1
        for a,b,B,log in records:
            require(lo==a and a>0 and (b>a or b==0),row)
            lo=b
            stats['intervals']+=1
            stats['checks']+=verify(n,x,B,a,1)
            stats['checks']+=verify(n,x,B,b,1) if b else verify(n,x,B,1,0)
            traces.update(log)
        require(lo==0,row)
    require(len(inputs)==sum(tags.values()),'duplicate')
    keys=['two fours','ordinary split','private triple 5','separated','project -2','crossed triples','ordinary barrier']
    require(all(traces[k] for k in keys),traces)
    print('distinct records',len(inputs),dict(sorted(tags.items())))
    print('intervals and endpoints',dict(sorted(stats.items())))
    print('six agents at 17, masks of size at most four',dict(sorted(sizes.items())))
    print('labels',dict(sorted(traces.items())))
    print('PASS')

if __name__=='__main__':run()
