"""Regenerate the orbit lists of markers in file order from the binary tables."""
from itertools import permutations
from pathlib import Path
import mmap

maps=[bytes([65+sum(1<<p[i] for i in range(5) if x>>i&1) for x in range(32)]) for p in permutations(range(5))]
def canonical(w):
    return min(bytes(sorted(t[c-65] for c in w)) for t in maps)
def regenerate(k,outer,inner,output):
    x=Path(outer).read_bytes().splitlines()
    y=Path(inner).read_bytes().splitlines()
    seen={}
    with open(f'level{k}.bin','rb') as f, mmap.mmap(f.fileno(),0,access=mmap.ACCESS_READ) as stream:
        pos=0
        for left in x:
            subset=y if left.count(b'A')==0 else [r for r in y if (r+left).count(b'A')<=4]
            end=pos+8*len(subset)
            start=pos
            while True:
                p=stream.find(b'\xff'*8,start,end)
                if p<0:break
                p+=(-p)%8
                if stream[p:p+8]!=b'\xff'*8:raise ValueError('misaligned marker')
                seen[canonical(left+subset[(p-pos)//8])]=None
                start=p+8
            pos=end
        if pos!=len(stream):raise ValueError('length')
    Path(output).write_bytes(b''.join(w+b'\n' for w in seen))
if __name__=='__main__':
    regenerate(0,'seed','remains','lost')
    regenerate(1,'lost','batches.in','lost2')
