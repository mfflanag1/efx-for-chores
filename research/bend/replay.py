"""Replay from a writable extraction. Default audit uses only the standard library."""

import os, sys, argparse, subprocess
from pathlib import Path
from hashlib import sha256

base = Path(__file__).resolve().parent
os.chdir(base)


def digest():
    entries = Path("SHA256SUMS").read_text().splitlines()
    for row in entries:
        h, path = row.split(None, 1)
        if sha256((base.parent / path).read_bytes()).hexdigest() != h:
            raise ValueError(path)
    print(len(entries), "file digests matched", flush=True)


def run(tool, out, *args):
    p = subprocess.run(
        [sys.executable, "-B", tool + ".py", *args], stdout=subprocess.PIPE, check=True
    )
    if p.stdout != Path(out).read_bytes():
        raise ValueError(out)
    return out


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--all", action="store_true")
    args = parser.parse_args()
    digest()
    print(run("audit", "audit.log"), "matched", flush=True)
    print(run("second", "second.log"), "matched", flush=True)
    if args.all:
        from concurrent.futures import ThreadPoolExecutor
        from tempfile import TemporaryDirectory

        with TemporaryDirectory(dir=base) as directory:
            exe = Path(directory) / "probe"
            subprocess.run(
                ["c++", "-std=c++17", "-O3", "probe.cpp", "-o", exe], check=True
            )
            got = b"".join(subprocess.check_output([exe, j]) for j in ["2", "3"])
            if got != Path("probe.log").read_bytes():
                raise ValueError("probe.log")
            print("probe.log matched", flush=True)
        tasks = [
            ("generate", "examples.jsonl"),
            ("challenge", "challenge.log"),
            ("build", "build.log"),
        ]
        with ThreadPoolExecutor(max_workers=4) as pool:
            futures = [pool.submit(run, *task) for task in tasks]
            for f in futures:
                print(f.result(), "matched", flush=True)
    digest()
    print("PASS")
