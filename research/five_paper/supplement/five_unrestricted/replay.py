"""Regenerate any missing witness tables and check the full five-agent result.

Run from a writable extraction. Use --all to include mutation and stress tests.
Use --regenerate to additionally rebuild the small domains and compare them.
"""
import argparse
import hashlib
import os
from pathlib import Path
import shutil
import subprocess
import sys
from tempfile import TemporaryDirectory

root=Path(__file__).resolve().parent
companion=root.parent/'five_agent_2111'
python=[sys.executable,'-B']
cxx=[os.environ.get('CXX','c++'),'-O3','-std=c++17','-Wall','-Wextra','-pedantic']
expected={name:h for h,name in (line.split() for line in (root/'sha.log').read_text().splitlines())}
def digest(p):
    h=hashlib.sha256()
    with p.open('rb') as f:
        for chunk in iter(lambda:f.read(1024*1024),b''):h.update(chunk)
    return h.hexdigest()

def check_hash(p):
    if digest(p)!=expected[p.name]:raise ValueError(f'Unexpected data in {p.name}')

def run(cmd,base=root,report=None):
    data=subprocess.run(cmd,cwd=base,check=True,stdout=subprocess.PIPE).stdout
    if report is not None:
        if (base/report).read_bytes()!=data:raise RuntimeError(f'Report mismatch {base.name}/{report}')
        print('Matched',base.name,report,flush=True)
    return data

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--regenerate',action='store_true',help='Rebuild every separated-row data file')
    parser.add_argument('--all',action='store_true',help='Include negative controls and allocator tests')
    args=parser.parse_args()
    with TemporaryDirectory(dir=root) as folder:
        work=Path(folder)
        def compile_program(src,name):
            run(cxx+[root/src,'-o',work/name])
            return work/name
        needs=args.regenerate
        for name in expected:
            if name.endswith('.bin') and not (root/name).exists():
                needs=True
                continue
            check_hash(root/name)
        if needs:
            print('Generating the separated-row tables',flush=True)
            if args.regenerate:
                run([compile_program('domains.cpp','domains')],work)
                for name in ['seed','remains','batches.in']:check_hash(work/name)
            else:
                for name in ['seed','remains','batches.in']:shutil.copy(root/name,work/name)
            for name in ['lost','lost2']:shutil.copy(root/name,work/name)
            log=run([compile_program('produce.cpp','generate')],work)
            if log!=(root/'generated.log').read_bytes():raise ValueError('Generator report mismatch')
            if args.regenerate:
                run(python+[root/'exceptions.py'],work)
                for name in ['lost','lost2']:check_hash(work/name)
                data=run([compile_program('terminal.cpp','terminal')],work)
                if data!=(root/'terminal.txt').read_bytes():raise ValueError('Terminal witness mismatch')
            for level in range(3):
                name=f'level{level}.bin'
                check_hash(work/name)
                if not (root/name).exists():os.replace(work/name,root/name)
            print('Generated data match the recorded digests',flush=True)
        audit=compile_program('review/audit.cpp','audit')
        run([audit,root],report='review/verified.log')
        run(python+['challenge/terminal_check.py'],report='challenge/check.log')
        if args.all:
            run(python+['review/controls.py',audit],report='review/controls.log')
            run(python+['stress.py'],report='stress.json')
            run(python+['challenge/allocator_check.py'],report='challenge/allocator.log')
        run(python+['verify.py'],companion,'verified.json')
        support=compile_program('../five_agent_2111/review/support.cpp','support')
        run([support,'projected.txt','direct.txt'],companion,'review/verified.log')
        if args.all:
            run(python+['review/controls.py',support],companion,'review/controls.log')
    print('PASS')
if __name__=='__main__':main()
