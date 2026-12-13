"""Replay from a writable extraction. Default audit uses only the standard library."""
import os,sys,argparse,subprocess
from pathlib import Path
from hashlib import sha256

base=Path(__file__).resolve().parent
os.chdir(base)
def digest():
    entries=Path("SHA256SUMS").read_text().splitlines()
    for row in entries:
        h,path=row.split(None,1)
        if sha256((base.parent/path).read_bytes()).hexdigest()!=h:raise ValueError(path)
    print(len(entries),'file digests matched',flush=True)

def run(tool,out,*args):
    p=subprocess.run([sys.executable,'-B',tool+'.py',*args],stdout=subprocess.PIPE,check=True)
    if p.stdout!=Path(out).read_bytes():raise ValueError(out)
    print(out,'matched',flush=True)

if __name__=='__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('--all',action='store_true')
    args=parser.parse_args()
    digest()
    run('audit','audit.log')
    if args.all:
        run('twelve_tests','twelve.log')
        run('stress','stress.log')
        run('challenge','challenge.log')
        run('generate','examples.jsonl')
        run('build','build.log')
    digest()
    print('PASS')
