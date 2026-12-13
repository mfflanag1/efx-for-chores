"""Labelled constructor for the three-row theorem. No numerical tolerances.
allocate((a,b,c), ratio, masks) returns three consecutive groups of owner lists
in the input group order, using zero-based item labels. Pass fractions, ints
or strings for exact ratios. The three masks' bits 1,2,4 denote cheap rows.
"""
from collections import Counter,defaultdict
from fractions import Fraction
from itertools import permutations
from pathlib import Path
from random import Random
import importlib.util,json
base=Path(__file__).resolve().parent
files={(2,2,2):'core',(3,2,2):'seven',(4,2,2):'422',(2,3,3):'233'}
legacy=importlib.util.spec_from_file_location('paired_alloc',base.parent/'ladder'/'allocate.py')
paired=importlib.util.module_from_spec(legacy)
legacy.loader.exec_module(paired)
def shift(pi):
    # Canonical labels -> original labels
    return [sum(1<<pi[t] for t in range(3) if m>>t&1) for m in range(8)]
def orientations(pop,profile,counts):
    for pi in permutations(range(3)):
        if tuple(pop[t] for t in pi)!=profile:continue
        action=shift(pi)
        yield pi,action,tuple(counts[k] for k in action[:7])

def lines(profile):
    with (base/files[profile]/'all.txt').open('rb') as stream:
        for line in stream:
            payload=line.split(None,5)[5]
            yield tuple(payload.count(j) for j in range(48,55)),line

def warmup(profile,requests):
    # For a batch of tests, keep only entries matching requested residues.
    n=sum(profile)
    need={tuple(c%n for c in v) for pop,masks in requests
          for pi,action,v in orientations(pop,profile,Counter(masks))}
    index=defaultdict(list)
    for w,line in lines(profile):
        residue=tuple(c%n for c in w)
        if residue in need:index[residue].append((w,line))
    return index

def basic(pop,profile,r,masks,index):
    n=sum(pop)
    pool=[[] for _ in range(8)]
    for e,j in enumerate(masks):pool[j].append(e)
    counts=list(map(len,pool))
    if sum(counts[:7])<n:
        z=[[] for _ in range(n)]
        for i,e in enumerate(j for group in pool[:7] for j in group):z[i].append(e)
        return z,'tiny'
    if sum(counts[:7])-(counts[0]//n)*n<n:
        z=[pool[0][i::n] for i in range(n)]
        for i,e in enumerate(j for group in pool[1:7] for j in group):
            z[(i+counts[0])%n].append(e)
        return z,'tiny_rounds'
    need=defaultdict(list)
    for pi,action,v in orientations(pop,profile,counts):
        need[tuple(c%n for c in v)].append((pi,action,v))
    source=lines(profile) if index is None else (t for res in need for t in index[res])
    for w,line in source:
        residue=tuple(c%n for c in w)
        if residue not in need:continue
        f,l,d,h,q,*words=line.split()
        if Fraction(int(l),int(d))>r or (int(q) and r>Fraction(int(h),int(q))):continue
        for pi,action,v in need[residue]:
            if any(v[j]<w[j] or (v[j]>w[j] and j&~int(f)) for j in range(7)):continue
            z=[[pool[action[c-48]].pop() for c in word] for word in words]
            for items in pool[:7]:
                assert len(items)%n==0
                for i,pile in enumerate(z):pile.extend(items[i::n])
            bags=[[] for _ in range(3)];i=0
            for orig,k in zip(pi,profile):bags[orig]=z[i:i+k];i+=k
            return [w for group in bags for w in group],('lifted' if v!=w else 'base')
    raise AssertionError(('uncovered',pop,counts,r))

def insert_all(z,tags,masks,r):
    # Each observer points to a cheapest pile. Rotate a cycle to give its
    # participants cheapest piles. Then append a common unit to one of them.
    n=len(z)
    costs=[[sum(r.denominator if masks[e]&t else r.numerator for e in p) for p in z] for t in (1,2,4)]
    for e,m in enumerate(masks):
        if m!=7:continue
        path=[];i=0
        while i not in path:
            path.append(i);i=min(range(n),key=costs[tags[i]].__getitem__)
        cycle=path[path.index(i):];lookup=list(range(n))
        for j,k in zip(cycle,cycle[1:]+cycle[:1]):lookup[j]=k
        z=[z[k] for k in lookup]
        z[i].append(e)
        costs=[[row[k] for k in lookup] for row in costs]
        for row in costs:row[i]+=r.denominator
    return z

def construct(pop,r,masks,index=None):
    r=Fraction(r);masks=tuple(masks);pop=tuple(pop);n=sum(pop)
    if (r<1 or len(pop)!=3 or any(type(x)!=int or x<=0 for x in pop)
       or any(type(m)!=int or not 0<=m<=7 for m in masks)
       or not (5<=n<=8 or (min(pop)==1 and 9<=n<=10))):
        raise ValueError('Use three positive sizes summing to 5..8, or 9..10 with a singleton, ratio >=1 and masks 0..7.')
    tags=[j for j,k in enumerate(pop) for _ in range(k)]
    if r<=2:
        z=[[] for _ in tags];left=list(range(len(masks)));q,s=divmod(len(left),n)
        for i in list(range(s))+list(range(n))*q:
            e=max(left,key=lambda j:(masks[j]>>tags[i])&1)
            z[i].append(e);left.remove(e)
        how='small_ratio'
    elif min(pop)==1:
        pi=sorted(range(3),key=lambda j:-pop[j]);mp=shift(pi)
        a,b,_=[pop[j] for j in pi]
        z,how=paired.allocate(a,b,r,[mp.index(k) for k in masks])
        groups=[None]*3
        groups[pi[0]],groups[pi[1]],groups[pi[2]]=z[:a],z[a:-1],z[-1:]
        z=sum(groups,[])
    else:
        profile=next(k for k in files if sorted(k)==sorted(pop))
        z,how=basic(pop,profile,r,masks,index)
        z=insert_all(z,tags,masks,r)
    assert len(z)==n and sorted(sum(z,[]))==list(range(len(masks)))
    for t,p in zip(tags,z):
        def price(e):return r.denominator if masks[e]>>t&1 else r.numerator
        own=sum(map(price,p));least=min(sum(map(price,w)) for w in z)
        for e in p:assert own-price(e)<=least
    return z,how

def allocate(sizes,ratio,masks):
    return construct(sizes,ratio,masks)[0]

def tests():
    rng=Random(13122026)
    results={}
    for profile in files:
        n=sum(profile);jobs=[]
        ratios=['1','3/2','2','20001/10000','5/2','3','7/2','10','123456789/2']
        for i in range(550):
            pop=tuple(rng.sample(profile,3))
            if i<30:masks=[0]*(3*n)+[rng.randrange(1,7) for _ in range(i%n)]+[7]*i
            elif i<100:masks=[rng.randrange(8) for _ in range(rng.randrange(22))]
            else:masks=[k for k in range(8) for j in range(rng.randrange(5*n))]
            rng.shuffle(masks);jobs.append((pop,rng.choice(ratios),masks))
        # Families of sparse high-only residuals at two and three native rounds.
        for k in (3,5,6):
            for j in range(1,5):
                for r in ('201/100','7/2','100000'):
                    jobs.append((profile,r,[0]*(2*n-1)+[k]*(n*j)+[7]*11))
        idx=warmup(profile,[(a,m) for a,r,m in jobs])
        results[''.join(map(str,profile))]=dict(Counter(construct(a,r,m,idx)[1] for a,r,m in jobs))
        del idx
    for n in range(5,11):
        for _ in range(35):
            a=rng.randrange(1,n-1)
            construct(rng.sample((a,n-a-1,1),3),'17/5',[rng.randrange(8) for _ in range(40)])
    print(json.dumps(dict(table_results=results,singleton=210,total=210+sum(sum(c.values()) for c in results.values())),indent=2))
if __name__=='__main__':tests()
