"""Tally marker and active-set coverage and compare the four final restore lines."""
from collections import Counter
from pathlib import Path
from sys import argv

def require(ok):
    if not ok:
        raise ValueError("Invalid marker or inconsistent transcript")

def tally(rows):
    counts = Counter()
    total = cases = 0
    for word in rows:
        require(5 <= len(word) <= 14 and all(0 <= ord(x) - 48 <= 30 for x in word))
        z = word.count("0")
        require(z <= 4 and (z > 0 or word.count("@") >= 3))
        counts[z] += 1
        for h in range(1, 32):
            active = [i for i in range(5) if h & (1 << i)]
            padding = 6 - len(active)
            if z:
                if z + padding > 5:
                    continue
            elif 4 not in active or len(active) == 1:
                continue
            masks = [x for x in range(31) if x | h == h]
            ways = 1 if z else len(masks) ** padding
            for i in active:
                ways *= sum((x >> i) & 1 for x in masks)
            cases += 1
            total += ways
    return [counts[z] for z in range(5)], cases, total

def run(source, logs):
    rows = Path(source).read_text().splitlines()
    counts, cases, total = tally(rows)
    print("Terminal markers", len(rows), "histogram", counts)
    print("Active-set cases", cases, "raw products", total)
    if logs:
        lines = [Path(path).read_text().splitlines()[-1] for path in logs]
    else:
        lines = Path(__file__).with_name("inactive_restore.log").read_text().splitlines()
    require(len(lines) == 4)
    all_terms = Counter()
    for i, line in enumerate(lines):
        shard = rows[i::len(lines)]
        freq, eligible, products = tally(shard)
        data = line.split()
        rep = {key:int(value) for key, value in zip(data[::2],data[1::2])}
        require(rep['reps'] == len(shard) and rep['H'] == eligible and rep['sole'] == freq[0])
        require(rep['mass'] <= products and rep['weak'] <= rep['mass'])
        require(rep['fresh'] <= rep['leaves'] and rep['leaves'] + rep['joins'] <= rep['mass'])
        require(sum(rep[k] for k in ('sole','template','swaps','joins','leaves')) == rep['validated'])
        all_terms.update(rep)
    for key,value in all_terms.items():
        print(key,value)
    print("PASS")

if __name__ == "__main__":
    run(argv[1],argv[2:])
