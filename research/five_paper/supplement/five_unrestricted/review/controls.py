"""Malformed fixtures in a temporary directory. Does not write to the input files."""
from pathlib import Path
from subprocess import run, PIPE
from sys import argv
from tempfile import TemporaryDirectory

here=Path(__file__).resolve().parent
data=here.parent
checker=Path(argv[1]).resolve() if len(argv)>1 else here/'audit'
files='seed remains batches.in lost lost2 terminal.txt level0.bin level1.bin level2.bin'.split()

def reject(file,bad,label,expected):
    with TemporaryDirectory(dir=here) as folder:
        d=Path(folder)
        for f in files:
            if f!=file:(d/f).symlink_to(data/f)
        (d/file).write_bytes(bad)
        result=run([checker,d],stdout=PIPE,stderr=PIPE,text=True)
        if result.returncode!=1 or f'FAIL: {expected}' not in result.stderr:
            raise RuntimeError((label,result.returncode,result.stdout,result.stderr))
        print(f'Rejected {label} ({expected})',flush=True)

for file,reason in [('seed','missing minimal seed orbit'),('remains','missing unpeelable remainder'),('batches.in','wrong peelable batch universe')]:
    reject(file,(data/file).read_bytes().split(b'\n',1)[1],f'first {file} entry omitted',reason)
reject('terminal.txt',(data/'terminal.txt').read_bytes().replace(b'BBBBBBBGKS 1 ',b'BBBBBBBGKS 0 ',1),
       'missing permission to extend a terminal core','terminal wrong protection')
if (data/'seed').read_bytes().splitlines()[0]!=b'BGKN' or (data/'remains').read_bytes().splitlines()[0]!=b'':
    raise RuntimeError('binary controls expect a different first record')
reject('level0.bin',b'\x00'*7,'truncation','short binary witness stream')
reject('level0.bin',b'\x00'*8,'four chores handed to one agent','literal deletion at 2')
# Four singletons and an empty pile are always EFX. However, agent 1 sees
# mask B as expensive, so a hypothetical unit deletion does not suffice.
reject('level0.bin',(1+2*64+3*512).to_bytes(8,'little'),
       'unprotected singletons','protected deletion at 2')
reject('level0.bin',b'\xff'*8,'unlisted exception','missing exception orbit')
reject('level0.bin',(1<<63).to_bytes(8,'little'),'nonzero padding','nonzero unused bits')
payload=(data/'level2.bin').read_bytes()
if payload.count(b'\xff'*8)!=4:raise RuntimeError('unexpected number of level 2 flags')
reject('level2.bin',payload.replace(b'\xff'*8,b'\x00'*8,1),
       'a pure B exception removed','final failure pattern mismatch')
