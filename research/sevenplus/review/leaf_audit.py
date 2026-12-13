"""Audit fresh terminal and restoration assignments with literal deletions."""
from pathlib import Path
from tempfile import TemporaryDirectory
from concurrent.futures import ThreadPoolExecutor
from collections import Counter
from hashlib import sha256
import argparse
import subprocess

root=Path(__file__).resolve().parent
leaf=root.parent/'leaf'
burn=root.parents[1]/'repair/verify/inactive_burnside.log'

def check(ok,msg):
    if not ok:raise ValueError(msg)

def patch(s,match,replacement):
    check(s.count(match)==1,match)
    return s.replace(match,replacement)
def build(folder,which):
    src=(leaf/(which+'.cpp')).read_text()
    if which=='direct':
        src=patch(src,' keys++;',' keys++;hist[z]++;')
        src=patch(src,'checks+=72;return true;','demand(literal.valid(a,w,live));checks+=72;return true;')
        src=patch(src,'cerr<<"r "', 'for(int i=0;i<6;i++)cerr<<"z"<<i<<" "<<hist[i]<<" ";cerr<<"r "')
    else:
        header=(leaf/'proof.hpp').read_text()
        header=patch(header,' certificates++;','''
 W concrete=a,actual=owners;
 for(int i=0;i<5;i++)if((live>>i)&1){concrete+=char(H);actual+=char(i);}
 require(literal.valid(concrete,actual,strong?31:0));
 certificates++;''')
        (folder/'proof.hpp').write_text(header)
        src=patch(src,'   sole++;','   require(literal.valid(initial,w,16));sole++;')
        src=patch(src,'  require(prove(initial+k,0,0,false));','  cout<<code(initial)<<" "<<code(k)<<"\\n";require(prove(initial+k,0,0,false));')
    src='#include "leaf_literal.hpp"\nint hist[6]{};\n'+src
    src=src.rstrip()
    check(src.endswith('}'),which)
    src=src[:-1]+'''cerr<<"literal "<<literal.accepted<<" actual "<<literal.deletions<<" hypothetical "<<literal.units<<endl;}'''
    cpp=folder/(which+'.cpp')
    cpp.write_text(src)
    subprocess.run(['c++','-O3','-std=c++17','-I',root,'-I',leaf,cpp,'-o',folder/which],check=True)

def run(exe,x,y,data=''):
    res=subprocess.run([exe,str(x),str(y)],capture_output=True,input=data,text=True,check=True)
    fields=res.stderr.split()
    check(len(fields)%2==0,fields)
    result=dict(zip(fields[::2],map(int,fields[1::2])))
    return result,res.stdout.splitlines()

def direct(folder,jobs):
    build(folder,'direct')
    ref=burn.read_text().splitlines()
    expected=[list(map(int,row.split())) for row in ref[:-1]]
    check(len(expected)==16 and sha256((leaf/'domain.hpp').read_bytes()).hexdigest()=='119c938495e33c103b79edcd1e3e914aeae848b1877527abcbefb9a238715361','domain')
    with ThreadPoolExecutor(jobs) as pool:
        work=[pool.submit(run,folder/'direct',r,n) for r,n,*hist in expected]
        totals=Counter();raw=[]
        for (r,n,*hist),task in zip(expected,work):
            out,markers=task.result()
            check([out.pop('r'),out.pop('n')]==[r,n] and [out.pop('z'+str(i)) for i in range(6)]==hist,(r,n))
            check(sum(hist)==out['keys'] and len(markers)==out['deferred'],(r,n))
            check(out['literal']*72==out['checks'],out)
            totals.update(out);raw+=markers
            print(r,n,*hist,len(markers),flush=True)
    check(sorted(raw)==(leaf/'markers').read_text().splitlines(),'markers')
    clipped=totals['keys']
    virtual=totals['fast']+totals['deep']
    direct=totals['literal']-virtual
    check(virtual+totals['concrete']==clipped and 26*virtual+direct+len(raw)==26*clipped,totals)
    print('Terminals',clipped,'all labels',26*clipped,'placeholders',virtual,'direct labels',direct,'deferred',len(raw))
    print('Assignments',totals['literal'],'deletion tests',totals['actual'],'unit tests',totals['hypothetical'])
    print('PASS')

def cases(marker):
    labels=[ord(c)-48 for c in marker]
    z=labels.count(0)
    check(all(0<=m<=30 for m in labels[:-1]),marker)
    check(32<=labels[-1]<64 and labels[-1].bit_count()<=4,marker)
    if not z:check(labels.count(16)>=3,marker)
    sets=products=0
    for H in range(1,32):
        k=H.bit_count()
        if z and z+6-k>5:continue
        if not z and not (H&16 and H!=16):continue
        sets+=1
        valid=[m for m in range(31) if not m&~H]
        ways=1
        for i in range(5):
            if H>>i&1:ways*=sum(1 for m in valid if m>>i&1)
        if not z:ways*=len(valid)**(6-k)
        products+=ways
    return sets,products

def restore(folder,jobs):
    build(folder,'restore')
    text=(leaf/'markers').read_text()
    markers=text.splitlines()
    check(len(markers)==len(set(markers))==6584,'markers')
    print('By empty labels',*[sum(x.count('0')==i for x in markers) for i in range(6)],flush=True)
    totals=Counter();products=0;singles={}
    with ThreadPoolExecutor(jobs) as pool:
        work=[pool.submit(run,folder/'restore',i,6,text) for i in range(6)]
        for i,task in enumerate(work):
            out,pairs=task.result()
            own=markers[i::6]
            counts=[cases(a) for a in own]
            check(out['H']==sum(c[0] for c in counts) and out['reps']==len(own),i)
            size=sum(c[1] for c in counts)
            products+=size
            check(out['mass']<=size and out['weak']<=out['mass'],i)
            check(out['long']==sum(len(a)>12 for a in own),i)
            zeros=[a for a in own if '0' not in a]
            check(out['sole']==len(zeros),i)
            check(out['literal']==out['validated']+len(zeros),i)
            check(out['hypothetical']==out['units']+12*len(zeros),i)
            check(out['actual']==out['deletions']+12*sum(map(len,zeros)),i)
            for pair in pairs:
                marker,suffix=pair.split()
                check(marker in own and marker.count('0')==3,marker)
                labels=[ord(v)-48 for v in suffix]
                check(len(labels)==6 and labels[0]==0 and labels==sorted(labels) and labels[-1]<=30,labels)
                occupied={0}
                for m in labels[1:]:
                    occupied={v|(1<<j) for v in occupied for j in range(5) if m>>j&1 and not v>>j&1}
                check(31 in occupied,labels)
                singles.setdefault(marker,[]).append(suffix)
            totals.update(out)
            print(i,'markers',len(own),'sets',out['H'],'raw products',size,'assignments',out['validated'],flush=True)
    sizes=[]
    for m,words in sorted(singles.items()):
        check(len(words)==len(set(words)),m)
        sizes.append(len(words))
    check(len(sizes)==totals['groups'] and sum(sizes)==totals['singles'],sizes)
    check(sum(k*(k+1)//2 for k in sizes)==totals['doubles'],sizes)
    print('Total sets',totals['H'],'raw products',products,'after shortcuts',totals['mass'])
    print('Postponed',totals['postponed'],'distinct batches per marker',*sizes)
    print('Single requests',totals['singles'],'unordered double requests',totals['doubles'])
    print('Validated',totals['validated'],'deletion tests',totals['deletions'],'unit tests',totals['units'],'additional sole-owner tests',totals['sole']*12)
    print('PASS')

if __name__=='__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('stage',choices=('direct','restore'))
    parser.add_argument('-j',type=int,default=1)
    args=parser.parse_args()
    with TemporaryDirectory(prefix='leaf_',dir=root) as folder:
        (direct if args.stage=='direct' else restore)(Path(folder),args.j)
