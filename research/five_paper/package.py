"""Package exact files only, check extracted links, rebuild and compare.
Option --all also replays both mathematical checks from the packaged files.
"""
from hashlib import sha256
from pathlib import Path
from tempfile import TemporaryDirectory
from zipfile import ZipFile, ZipInfo, ZIP_DEFLATED
import argparse
import re
import subprocess
import sys

root = Path(__file__).resolve().parent
target = root/'output/efx-five-agents-paper.zip'
paper = 'output/pdf/efx-five-agents.pdf'
base = 'supplement/SHA256SUMS'


def digest(blob):
    return sha256(blob).hexdigest()


def require(ok, message):
    if not ok:
        raise ValueError(message)


def payload():
    files = {k: (root/k).read_bytes() for k in [
        'README.md', 'manuscript.tex', 'build.sh', paper, 'package.py',
        'check_revision.py', 'REVISION.log', 'CLEAN_REPLAY.log', base]}
    require(digest(files[base]) == '48026d452f43038d4bec75cedcdc258ee2fcb96d54ea49d634ba73a046505c01', 'historical manifest')
    for line in files[base].decode().splitlines():
        expected, name = line.split('  ', 1)
        key = 'supplement/' + name
        blob = (root/key).read_bytes()
        require(digest(blob) == expected, key)
        files[key] = blob
    require(len(files) == 57, 'file count')
    return files


def package(files):
    metadata = ''.join(digest(blob)+'  '+name+'\n' for name, blob in sorted(files.items()))
    with ZipFile(target, 'w') as z:
        for name, blob in sorted({**files, 'SHA256SUMS': metadata.encode()}.items()):
            info = ZipInfo(name, (2026, 12, 12, 12, 0, 0))
            info.external_attr = 0o100644 << 16
            z.writestr(info, blob, compress_type=ZIP_DEFLATED, compresslevel=6)
    print(target.name, target.stat().st_size, 'bytes', digest(target.read_bytes()), flush=True)


def run_full(dest, cmd, expected):
    result = subprocess.run([sys.executable, '-B', *cmd], cwd=dest, check=True, stdout=subprocess.PIPE)
    require(result.stdout == (dest/expected).read_bytes(), (cmd, result.stdout))
    print(expected, 'matched', flush=True)


def check(files, full):
    with TemporaryDirectory(dir=root) as directory:
        dest = Path(directory)
        with ZipFile(target) as z:
            z.extractall(dest)
        manifest = (dest/'SHA256SUMS').read_text().splitlines()
        require(len(manifest) == len(files), 'manifest length')
        for line in manifest:
            expected, name = line.split('  ', 1)
            require(digest((dest/name).read_bytes()) == expected, name)
        for name, blob in files.items():
            path = dest/name
            require(path.read_bytes() == blob, name)
            if name.endswith('.md'):
                for link in re.findall(r'\]\(([^)]+)\)', blob.decode()):
                    if not link.startswith('http'):
                        require((path.parent/link).is_file(), (name, link))
        print('Verified', len(files), 'files, relative links and original supplementary hashes', flush=True)
        (dest/paper).unlink()
        subprocess.run(['sh', 'build.sh'], cwd=dest, check=True)
        require((dest/paper).read_bytes() == files[paper], 'PDF mismatch')
        print('Rebuilt the revised PDF byte for byte', digest(files[paper]), flush=True)
        run_full(dest, ['check_revision.py'], 'REVISION.log')
        if full:
            run_full(dest, ['supplement/five_unrestricted/replay.py', '--all', '--regenerate'], 'CLEAN_REPLAY.log')
        print('PASS', flush=True)


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--all', action='store_true')
    files = payload()
    package(files)
    check(files, parser.parse_args().all)

