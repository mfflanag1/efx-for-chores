"""Numerical envelope at L=13. Full-label adversarial tests on the 12 Q records."""
from collections import Counter
from itertools import product, combinations_with_replacement as multisets, combinations
from pathlib import Path
from functools import lru_cache

def need(ok, *msg):
    if not ok:
        raise ValueError(msg)

def patterns():
    # Directly enumerate actual agent and item counts, without normalized partitions.
    modes=set()
    cap=(0,1,3,7,9,11,13)
    for h,i in product(range(3),range(7)):
        rem=6-h-i
        if rem<1:
            continue
        for q in range(1,rem+1):
            for breaks in combinations(range(1,rem),q-1):
                aa=[b-a for a,b in zip((0,)+breaks, breaks+(rem,))]
                for e in range(cap[h]+1):
                    for d in range(2*i, min(13-e,i+4-h)+1):
                        # Assign the local items in positive parts with v>=a+1.
                        def groups(prefix,left):
                            j=len(prefix)
                            if j==q:
                                if not left:
                                    yield prefix
                                return
                            a=aa[j]
                            for v in range(max(a+1,2*(a+i)-d),min(left,cap[h+a]-e)+1):
                                yield from groups(prefix+((a,v),),left-v)
                        for profile in groups((),13-d-e):
                            cost=h+d-i+sum((v-a)//2 for a,v in profile)
                            where=[]
                            if h and cost-1<=1:
                                where.append('deleted')
                            if i and d>=5 and d-i>=3 and cost-3<=1:
                                where.append('isolated')
                            for a,v in profile:
                                if v-a>=4 and cost-(v-a)//2+(v-a-3)//2<=1:
                                    where.append(('local',a,v))
                            for p in where:
                                modes.add((h,i,d,e,tuple(sorted(profile)),p))
    need(modes=={(0,0,0,0,((3,6),(3,7)),('local',3,7)),
                 (1,0,0,1,((1,2),(1,2),(1,2),(2,6)),('local',2,6))},modes)
    print('L=13 possible barriers (h,i,d,e,components,location)',sorted(modes))

def match(x,chosen):
    slots=[i for i in range(6) for _ in range(4 if i in chosen else 1)]
    job=[-1]*len(x)
    def push(u,seen):
        for j,mask in enumerate(x):
            if j in seen or not (mask>>slots[u]&1):
                continue
            seen.add(j)
            if job[j]<0 or push(job[j],seen):
                job[j]=u
                return True
        return False
    if not all(push(u,set()) for u in range(12)):
        return None
    alloc=[[] for _ in range(6)]
    for j,u in enumerate(job):
        need(u>=0)
        alloc[slots[u]].append(j)
    return alloc

def check_price(x,alloc,prices):
    need(sorted(t for b in alloc for t in b)==list(range(16)) and all(alloc))
    for lo,hi in prices:
        for i,b in enumerate(alloc):
            val=[lo if c>>i&1 else hi for c in x]
            sums=[sum(val[t] for t in pile) for pile in alloc]
            for t in b:
                need(all(sums[i]-val[t]<=sums[j] for j in range(6) if i!=j),x,alloc,lo,hi,i)
    return 2*16*5

def exercise(x,alloc):
    x=x+(0,)*4
    single=[i for i,b in enumerate(alloc) if len(b)==1]
    need(len(single)==4)
    start=[b[:] for b in alloc]
    for h,i in enumerate(single,12):
        start[i].append(h)
    tests=check_price(x,start,[(1,2),(1,3)])
    for lower in range(3,8):
        board=[b[:] for b in alloc]
        for h,i in enumerate(single,12):
            board[i]=[h]
        for i in single:
            need(len(board[i])==1)
            j=min(range(6),key=lambda j: sum(2 if x[t]>>i&1 else 2*lower+1 for t in board[j]))
            board[i],board[j]=board[j],board[i]
            board[i]=board[i]+alloc[i]
        tests+=check_price(x,board,[(1,lower),(1,lower+1) if lower<7 else (0,1)])
    return tests

@lru_cache(None)
def extensions(k):
    outer=64-2**k
    labels=[v for v in range(1,64) if v&outer and v.bit_count()<=4]
    return [y for y in multisets(labels,7-k)
            if all(sum(bool(v>>i&1) for v in y)>=2 for i in range(k,6))]

def redirects():
    cnt=Counter()
    checks=0
    seen=set()
    for row in Path('verify.log').read_text().splitlines():
        if not row.startswith('redirect '):
            continue
        t=tuple(map(int,row.split()[1:]))
        need(t not in seen)
        seen.add(t)
        k=len(t)-5
        for y in extensions(k):
            x=t+y
            if len(set(x))<8 or any(x.count(1<<i)>1 for i in range(6)):
                continue
            if k==4 and all(not (j&15) for j in y):
                need(set(y)=={16,32,48})
                cnt['internal']+=1
                continue
            for p in combinations(range(k),2):
                alloc=match(x,p)
                if alloc:
                    break
            need(alloc,x)
            checks+=exercise(x,alloc)
            cnt[k]+=1
    need(len(seen)==12 and checks==960*(cnt[4]+cnt[5]) and cnt['internal']==5,cnt)
    print('Q lift tests',len(seen),'local records',dict(cnt),'directed comparisons',checks)

if __name__=='__main__':
    patterns()
    redirects()
    print('PASS')
