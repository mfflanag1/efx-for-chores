"""Independent of produce.cpp and generate.py. Run with Python 3.10+."""
from pathlib import Path
from itertools import combinations_with_replacement,permutations
from functools import cache
from collections import Counter

def check(ok):
    if not ok: raise ValueError("Invalid or incomplete certificate")

def possible(demands):
    # Each item of demands is a vertex's admissible neighbors as a bitset.
    def match(i,used):
        if i==len(demands):return True
        available=demands[i]&~used
        while available:
            bit=available&-available
            if match(i+1,used|bit):return True
            available^=bit
        return False
    return match(0,0)

@cache
def tails(l,t):
    # Labelled T multisets up to permutations of S, with L fixed pointwise.
    mask=(1<<l)-1
    alphabet=[j for j in range(1,64) if j&~mask and j.bit_count()<=4]
    def transform(a,p):
        return (a&mask)+sum((a>>j&1)<<b for j,b in enumerate(p,l))
    orbit_maps=[[transform(x,p) for x in range(64)] for p in permutations(range(l,6))]
    expanded=set()
    reps=[]
    labelled=0
    for y in combinations_with_replacement(alphabet,t):
        if not possible([a&~mask for a in y]):continue
        labelled+=1
        if y in expanded:continue
        reps.append(y)
        expanded.update(tuple(sorted(g[a] for a in y)) for g in orbit_maps)
    check(labelled==len(expanded))
    return reps,labelled

def verify(word,masks,l,synthetic=0):
    check(len(word)==len(masks) and set(word)<=set('012345'))
    if synthetic:check(len(set(word[-synthetic:]))==synthetic and min(word[-synthetic:])>=str(l))
    owners=list(map(int,word))
    for i in range(6):
        for low,high in ((0,1),(1,2)):
            totals=[0]*6
            own=[]
            for x,a in zip(masks,owners):
                v=low if x>>i&1 else high
                totals[a]+=v
                if a==i:own.append(v)
            best=min(totals)
            for v in own:check(totals[i]-v<=best)
            if i<l:check(totals[i]-low<=best)

def main():
    count=Counter()
    with Path("bulk.txt").open() as fb,Path("residual.txt").open() as fr:
        for l in (1,2,3):
            for n in range(6,12):
                for b in combinations_with_replacement(range(1<<l),n):
                    if b[5]==0:continue
                    if not possible([sum((x>>i&1)<<j for j,x in enumerate(b)) for i in range(l)]):continue
                    for t in range(6-l):
                        count['keys']+=1
                        line=next(fb).strip()
                        if line!='*':
                            verify(line,b+(63,)*t,l,t)
                            count['generic']+=1
                        else:
                            count['markers']+=1
                            reps,total=tails(l,t)
                            count['expanded']+=total
                            for y in reps:
                                *tail,w=next(fr).split()
                                check(tuple(map(int,tail))==y)
                                verify(w,b+y,l)
                                count['actual']+=1
            print("Through",l,dict(count),flush=True)
        check(not fb.read() and not fr.read())
    print("PASS")
if __name__=="__main__":main()
