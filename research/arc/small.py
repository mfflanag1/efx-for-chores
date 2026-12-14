from itertools import permutations
from functools import lru_cache
def generate(j):
    small=[a for a in range(1,32) if a.bit_count()<=2]
    pairs=[a for a in small if a.bit_count()==2]
    triples=[31-a for a in pairs]
    keys=sorted(small,key=lambda z:(z.bit_count(),z))
    # Only the relative ordering of singleton multiplicities is used for pruning.
    actions=[[sum(1<<p[i] for i in range(5) if m>>i&1) for m in range(32)]
             for p in permutations(range(5))]
    def symmetric(x):
        return min(tuple(sorted(p[a] for a in x)) for p in actions)
    out=set()
    counts=[0]*16
    @lru_cache(30000)
    def enough(x,k):
        if not k:return True
        if len(x)<2*k:return False
        for j in range(1,len(x)):
            if not x[0]&x[j] and enough(x[1:j]+x[j+1:],k-1):return True
        return enough(x[1:],k)
    inner=[0]*32
    cap=[0,3,5,7,6+j,11+j]
    def cover(x,T):
        if enough(x,j):return
        if not T:
            out.add(symmetric(x))
            return
        for z in triples:
            if T[0]&~z:continue
            d=max(0,(4 if j==2 else 7)-inner[z])
            if any(inner[a]+d>cap[a.bit_count()] for a in range(1,32) if not z&~a):continue
            for a in range(1,32):
                if not z&~a:inner[a]+=d
            cover(x+(z,)*d,[t for t in T if t&~z])
            for a in range(1,32):
                if not z&~a:inner[a]-=d
    def go(x,a):
        if enough(x,j):return
        counts[a]+=1
        if a==15:
            T=[t for t in (pairs if j==3 else triples) if all(inner[b]<=b.bit_count() for b in keys if not b&~t)]
            cover(x,T)
            return
        b=keys[a]
        supers=[m for m in range(1,32) if not b&~m]
        lim=min(cap[m.bit_count()]-inner[m] for m in supers)
        if 0<a<5:lim=min(lim,inner[keys[a-1]])
        for k in range(lim+1):
            for m in supers:inner[m]+=k
            go(x+(b,)*k,a+1)
            for m in supers:inner[m]-=k
    go((),0)
    if len(out)!=(4 if j==3 else 0):raise ValueError(out)
    for t in out:
        if len(t)!=11 or t.count(1)!=3 or any(sum((u&30)==b for u in t)!=2 for b in [2,4,8,16]):raise ValueError(t)
    print('index',j,'prefixes by depth',counts,'residual patterns',len(out))
    for t in sorted(out)[:20]:print(t)
if __name__=='__main__':
    for j in (2,3):generate(j)
    print('PASS')
