"""Common-pair EFX, ordinary matching at surplus s-2. All labels start at zero."""
from itertools import combinations, product
import ah
from prior import ac, ag
from prior.ag import (OutsideDomain,inputs,check,cut,mask,base,restore,fill,matching,
                      visible,restrict,verify,balance)


def exceptional(x,T,I,stocks,j,log):
    """Keep the unassigned exceptional owners away from all supplying stocks."""
    if not T:return {},stocks
    hits={i:{a:next(z for z in W if visible(x,i,z)) for a,(_,W) in enumerate(stocks)
             if any(visible(x,i,z) for z in W)} for i in T}
    # Search over subsets of at most two agents. Use every eligible internal item.
    for size in range(len(T),-1,-1):
        for active in combinations(T,size):
            others=set(T)-set(active)
            excluded=set().union(*(hits[i] for i in others))
            safe=[a for a in range(len(stocks)) if a not in excluded]
            private=[z for z in I if not x[z]&mask(others)]
            need=3*size-len(private)
            if need<0 or len(safe)-need<j-size:continue
            y=[x[z] for z in private]+[mask(i for i in active if a in hits[i]) for a in safe]
            # First match the internal items by prioritizing them on the item side.
            slots=[i for i in active for _ in range(3)]
            allowed=[mask(z for z,v in enumerate(y) if v>>i&1) for i in slots]
            M=matching(allowed,[(a,0) for a in range(len(y))],range(len(slots)))
            if len(M)<len(slots) or any((a,0) not in M for a in range(len(private))):continue
            fixed={i:[] for i in active}
            used=set(excluded)
            for (a,_),slot in M.items():
                i=slots[slot]
                if a<len(private):fixed[i].append(private[a])
                else:
                    source=safe[a-len(private)]
                    used.add(source)
                    fixed[i].append(hits[i][source])
            log.append('fixed %s of %s'%(size,len(T)))
            return fixed,[pair for a,pair in enumerate(stocks) if a not in used]
    raise ValueError('exceptional quotas')


def rotate(B,segments):
    send=[z for _,items,_ in segments for z in items]
    targets=[i for _,_,owners in segments for i in owners]
    step=max(len(items) for _,items,_ in segments)
    check(len(send)==len(targets)>=2*step,'rotation')
    for a,z in enumerate(send):B[targets[(a+step)%len(send)]].append(z)
    return targets


def many(n,x,s,j,cert,log):
    stocks=ah.trim(x,cert.components,log)
    fixed,stocks=exceptional(x,cert.owners,cert.private,stocks,j,log)
    f=len(fixed)
    owners=[i for i in range(n) if i not in fixed]
    J=j-f
    stocks.sort(key=lambda p:len(p[1])-len(p[0]),reverse=J>len(stocks))
    extra=J-len(stocks)
    check(extra<=1 and (extra<=0 or not cert.owners),'short classes')
    if extra==1:log.append('double')
    segments=[]
    taken={z for P in fixed.values() for z in P}
    for a,(C,W) in enumerate(stocks[:J]):
        M=matching(x,[(i,0) for i in C],W)
        q=1+int(extra==1 and a==0)
        out=sorted(set(W)-set(M.values()))[:q]
        check(len(M)==len(C) and len(out)==q,'stock')
        taken.update(out)
        segments.append((C,W,out))
    pool=[z for z,v in enumerate(x) if v and z not in taken]
    check(len(pool)==len(owners)+s-f,'visible count')
    B=base(n,x,owners,pool,s-f)
    swap=None
    if B is None:
        check(f<=1,'two fixed triples')
        for Z in combinations(owners,2-f):
            confined=[z for z in pool if not x[z]&mask(set(owners)-set(Z))]
            if len(confined)>2*len(Z):break
        else:raise ValueError('missing shortage')
        log.append('repair '+str(len(Z)))
        a=next(i for i,(C,W,out) in enumerate(segments) if len(out)==1 and set(Z).isdisjoint(C))
        guard={z for C,W,out in segments for z in sorted(set(W)&set(pool))[:2*len(out)-1]}
        spare=next(z for z in confined if z not in guard)
        swap=(a,spare)
        pool.remove(spare)
        pool.extend(segments[a][2])
        B=base(n,x,owners,pool,s-f)
        check(B is not None,'repair')
    remaining=[]
    marked=list(fixed)
    for i,P in fixed.items():B[i]=P
    for a,(C,W,out) in enumerate(segments):
        targets=[i for i in C if set(W)&set(B[i])][:len(out)]
        check(len(targets)==len(out),'stock recipients')
        if swap and a==swap[0]:
            B[targets[0]].append(swap[1])
            marked+=targets
        else:remaining.append((C,out,targets))
    marked+=rotate(B,remaining)
    return fill(x,B,marked)


def multiple(n,x,s,j,cert,log):
    """At most four groups. Match the deleted items inside assigned groups."""
    groups=cert.components
    assigned=[[] for _ in groups]
    for z in sorted(cert.deleted,key=lambda z:sum(bool(x[z]&mask(C)) for C,_ in groups)):
        a=min((a for a,(C,W) in enumerate(groups) if x[z]&mask(C)),key=lambda a:(len(assigned[a]),-len(groups[a][0])))
        assigned[a].append(z)
    fixed={}
    if cert.owners:
        i,=cert.owners
        spare=next(z for C,W in sorted(groups,key=lambda g:len(g[0])) for z in W if visible(x,i,z))
        fixed[i]=list(cert.private)+[spare]
        check(len(fixed[i])==3,'special triple')
    used={z for P in fixed.values() for z in P}
    log.append('groups '+str(len(groups))+(' special' if fixed else ''))
    for quotas in product((1,2,3),repeat=len(groups)):
        if sum(quotas)!=j-len(fixed) or 2*max(quotas)>sum(quotas):continue
        B=[list(fixed.get(i,[])) for i in range(n)]
        segments=[]
        for (C,W),D,q in zip(groups,assigned,quotas):
            stock=sorted(set(W)-used)
            size=len(stock)+len(D)-q
            if not len(C)<=size<=2*len(C) or size<2*q-1:break
            for spare in combinations(stock,q):
                pool=sorted(set(stock)-set(spare))+D
                M=base(n,x,C,pool,size-len(C))
                if M is not None:break
            else:break
            for i in C:B[i]=M[i]
            targets=[i for i in C if set(stock)&set(B[i])][:q]
            if len(targets)<q:break
            segments.append((C,spare,targets))
        else:
            log.append('quotas '+''.join(map(str,sorted(quotas))))
            return fill(x,B,list(fixed)+rotate(B,segments))
    raise ValueError(('group quotas',x,cert))


def two(n,x,s,cert,r,log):
    sides=sorted(cert.components,key=lambda p:len(p[0])-len(p[1]))
    (A,U),(C,W)=sides
    e=len(U)-len(A)
    if e>n:
        log.append('unbalanced sides')
        M=base(n,x,A,U,len(A)-1,width=2)
        check(M is not None,'high side')
        P=balance(x,C,W,{i:1 if a==0 else 4 if a==1 else 3 for a,i in enumerate(C)})
        for i in C:M[i]=P[i]
        z,=[z for z,v in enumerate(x) if not v]
        if r<3:M[C[0]].append(z)
        else:
            low=[M[i] for i in C]
            held={0:low[0].pop()}
            low[0].append(z)
            local_x=restrict(x,C,range(len(x)))
            restore(local_x,r,low,held,log,set(range(1,len(C))))
            for i,row in zip(C,low):M[i]=row
        return M
    log.append('two sides')
    for u in range(s+1):
        v=s-u
        if not (u<=len(C) and v<=len(A)):continue
        B=[[] for _ in range(n)]
        for (owners,pool),q in zip(sides,[u,v]):
            extra=len(pool)-len(owners)-q
            if not 0<=extra<=len(owners):break
            M=base(n,x,owners,pool,extra)
            if M is None:break
            for i in owners:B[i]=M[i]
        else:
            used={z for row in B for z in row}
            return fill(x,B,rotate_two(B,A,C,sorted(set(U)-used),sorted(set(W)-used)))
    raise ValueError('two sides')


def rotate_two(B,A,C,U,W):
    marked=[]
    for dest,src in [(C,U),(A,W)]:
        for i,z in zip(dest,src):
            B[i].append(z)
            marked.append(i)
    return marked


def lift(n,x,T,piles,R,rem,B):
    P=[[] for _ in range(n)]
    for i in T:P[i]=piles[i]
    for i,row in zip(R,B):P[i]=[rem[z] for z in row]
    return P


def peel(n,x,s,j,T,r,log):
    log.append('tight '+str(len(T)))
    rest=sorted(set(range(n))-set(T))
    inside=[z for z,v in enumerate(x) if v and not v&mask(rest)]
    check(len(inside)==3*len(T),'tight')
    P=balance(x,T,inside,{i:3 for i in T})
    rem=sorted(set(range(len(x)))-set(inside))
    y=restrict(x,rest,rem)
    k=len(rest)
    b=s-len(T)
    l=j-len(T)
    if len(T)==2:
        B=ac.inner(k,y,b,r,log)
    elif b>=5 or any(y.count(1<<i)==3 for i in range(k)):
        B=ah.main_core(k,y,b,l,r,log)
    else:
        R=ah.parity(k,tuple(y),None)
        if not isinstance(R,ah.Barrier):B=ah.cheapest(k,y,b,r,R,log)
        elif not R.deleted and len(R.components)==3:B=multiple(k,y,b,l,R,log)
        else:B=ah.trade(k,y,b,l,R,log)
    check(all(len(row)>1 or not y[row[0]] for row in B),'return')
    return lift(n,x,T,P,rest,rem,B)


def trade(n,x,s,j,cert,r,log):
    h=len(cert.owners)
    p=s-2-len(cert.deleted)
    log.append(('large' if p<=0 else 'p'+str(p))+' h'+str(h))
    if h==2 and len(cert.private)==6:return peel(n,x,s,j,cert.owners,r,log)
    if p<=1:return many(n,x,s,j,cert,log)
    if len(cert.components)==2:return two(n,x,s,cert,r,log)
    return multiple(n,x,s,j,cert,log)


def core(n,x,s,j,r,log):
    for i in range(n):
        if x.count(1<<i)==3:return peel(n,x,s,j,[i],r,log)
    result=ah.parity(n,tuple(x),None)
    if isinstance(result,ah.Barrier):return trade(n,x,s,j,result,r,log)
    return ah.cheapest(n,x,s,r,result,log)


def five(x,r):
    """Five agents with 15 items. Enumerate distinct submultisets in cheap-first order."""
    n=5
    unit=r.denominator
    high=r.numerator
    prices=[[unit if m>>i&1 else high for m in x] for i in range(n)]
    def visit(i,left,caps,minimum):
        if i==n:return [] if not left else None
        items=sorted(left,key=lambda z:(prices[i][z],x[z],z))
        counts=range(1,len(items)-(n-i-1)+1) if i<n-1 else [len(items)]
        for size in sorted(counts,key=lambda a:abs(3-a)):
            if (size-1)*unit>min(minimum[i],2*high):continue
            seen=set()
            for P in combinations(items,size):
                sig=tuple(x[z] for z in P)
                if sig in seen:continue
                seen.add(sig)
                costs=[sum(row[z] for z in P) for row in prices]
                deletion=costs[i]-prices[i][P[0]]
                if deletion>min(minimum[i],2*high) or any(costs[a]<caps[a] for a in range(i)):continue
                rem=left.difference(P)
                if any(sum(prices[a][z] for z in rem)<(n-i-1)*w for a,w in enumerate(caps+[deletion])):continue
                B=visit(i+1,rem,caps+[deletion],[min(u,v) for u,v in zip(costs,minimum)])
                if B is not None:return [list(P)]+B
        return None
    B=visit(0,set(range(len(x))),[],[2*high]*n)
    check(B is not None,'five-agent fallback')
    return B


def four(x,s,r,log):
    items=[z for z,v in enumerate(x) if v]
    i=next((i for i in range(4) if all(visible(x,i,z) for z in items)),None)
    if i is not None:
        log.append('universal')
        return ag.cheap_piles(4,x,s,r,1,{i},log)
    B=ag.single_mark(4,x,s,items,log)
    check(B is not None,'missing mark')
    return B


def capped(n,x,s):
    L=sum(bool(v) for v in x)
    for c,bound in [(3,0),(2,s)]:
        value,R=cut(n,x,c=c)
        if L-c*n-value>bound:return False
    return True


def project(n,x,s,j,r,log):
    if capped(n,x,s):return core(n,x,s,j,r,log)
    if n==6:
        for i in range(n):
            if x.count(1<<i)<4:continue
            if s==6:raise OutsideDomain("four private items at eighteen")
            log.append('five')
            pair=[z for z,v in enumerate(x) if v==1<<i][:2]
            rem=sorted(set(range(len(x)))-set(pair))
            R=[v for v in range(n) if v!=i]
            return lift(n,x,[i],{i:pair},R,rem,five(restrict(x,R,rem),r))
    value,R=cut(n,x,c=2)
    if s+j-n-value<=s:value,R=cut(n,x,c=3)
    R=sorted(R)
    k=len(R)
    T=sorted(set(range(n))-set(R))
    a=len(T)
    inside=[z for z,v in enumerate(x) if v and not v&mask(R)]
    l=j+a-len(inside)
    if not a or (l<s and n!=6):
        raise OutsideDomain('projection')
    d=max(0,-l)
    special=None
    if l==1 and s==6 and r<3:
        special=next((a for a,i in enumerate(R) if sum(v>>i&1 for v in x)==k+s+l),None)
        if special is not None:d=1
    P=balance(x,T,inside,{i:2+int(u<d) for u,i in enumerate(T)})
    rem=sorted(set(range(len(x)))-{z for row in P.values() for z in row})
    y=restrict(x,R,rem)
    if l>=s and capped(k,y,s):
        log.append('project high')
        B=core(k,y,s,l,r,log)
    elif n==6:
        log.append('project '+str(l))
        if special is not None:
            log.append('universal shift')
            B=ag.cheap_piles(k,y,5,r,2,{special,(special+1)%k},log)
        elif l==1:B=four(y,s,r,log)
        else:
            check(-2<=l<=0 and d<=a,'small projection')
            items=[z for z,v in enumerate(y) if v]
            width=1 if s-d<k else 2
            B=base(k,y,range(k),items,len(items)-width*k,width=width)
            check(B is not None,'ordinary layers')
            fill(y,B,[])
    else:raise OutsideDomain('projected caps')
    return lift(n,x,T,P,R,rem,B)


def allocate(n,masks,ratio,*,trace=None):
    x,r=inputs(n,masks,ratio)
    s=len(x)-2*n
    j=sum(bool(v) for v in x)-n-s
    if not 5<=s<=j<=n:raise OutsideDomain('ordinary inventory')
    if any(cut(n,x,force=i)[0]<s-2 for i in range(n)):raise OutsideDomain('surplus')
    log=[] if trace is None else trace
    if r<2:
        log.append('small')
        B=[[] for _ in range(n)]
        left=list(range(len(x)))
        for i in list(range(s))+list(range(n))*2:
            z=next((a for a in left if visible(x,i,a)),left[0])
            B[i].append(z)
            left.remove(z)
    else:B=project(n,x,s,j,r,log)
    verify(n,x,B,r)
    for i,row in enumerate(B):
        costs=[1 if visible(x,i,z) else r for z in row]
        check(sum(costs)-min(costs)<=2*r,'deletion bound')
    return B
