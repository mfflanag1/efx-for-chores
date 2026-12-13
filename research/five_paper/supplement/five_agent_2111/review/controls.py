"""Exercise rejection paths without modifying either certificate."""
from pathlib import Path
from subprocess import run, PIPE
from tempfile import TemporaryDirectory
from sys import argv

folder = Path(__file__).resolve().parent
binary = Path(argv[1]).resolve() if len(argv)>1 else folder/'support'
p = (folder.parent/'projected.txt').read_text()
d = (folder.parent/'direct.txt').read_text()
def test(label,expected,ps=p,ds=d):
    with TemporaryDirectory(dir=folder) as tmp:
        pp,dd=Path(tmp)/'p.txt',Path(tmp)/'d.txt'
        pp.write_text(ps)
        dd.write_text(ds)
        child=run([binary,pp,dd],stdout=PIPE,stderr=PIPE,text=True)
        output=child.stdout+child.stderr
        if child.returncode!=1 or 'FAIL: ' not in child.stderr or expected not in output:
            raise RuntimeError((label,child.returncode,output))
        print(f'Rejected {label} ({expected.strip()})')

test("extra token", "trailing text", ps=p.splitlines()[0]+" junk\n")
test("out-of-model mask", "invalid item",ps="7 2 1 1 0 1 1 1 7 0\n")
test("reversed interval", "malformed interval",ps="7 4 1 3 1 1 1 1 0 0\n")
test("invented protection", "no joint matching", ps="7 2 1 1 0 0 0 0 0 1\n")
test("misassigned owners", "failed direct assignment",ds="9 2 1 1 0 666 999 999 6e 99\n")
test("one missing direct line", "uncovered 9\n",ds=d.split('\n',1)[1])
test("one omitted ratio interval", "uncovered 9\n",ds=d.replace("9 2 1 1 0 999 999 666 6e 99\n","9 2 1 9 4 999 999 666 6e 99\n9 5 2 1 0 999 999 666 6e 99\n",1))
