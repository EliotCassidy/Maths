"""Generate or check the exhaustive orbit logs. Use a fresh scratch directory."""
from concurrent.futures import ThreadPoolExecutor
from itertools import combinations_with_replacement
from pathlib import Path
import subprocess
import sys

if not __debug__:
    raise RuntimeError("Enable assertions")


def jobs(types):
    for i, j in combinations_with_replacement(range(len(types)), 2):
        if j >= 12 and types[i].count("1") + types[j].count("1") > 181:
            continue
        parts = 4 if i == j == 3 else 1
        for a in range(parts):
            yield i, j, a, parts


if __name__ == "__main__":
    exe, source, outdir, workers = sys.argv[1:]
    types = sorted(Path(source).read_text().split(), key=lambda s: (s.count("1"), s))
    assert len(types) == 2714 and types[:12] == Path(__file__).with_name("small.txt").read_text().split()
    relevant = [s for s in types if s.count("1") <= 181 - types[0].count("1")]
    assert len(relevant) == 97
    work = list(jobs(relevant))
    assert len(work) == 284
    folder = Path(outdir)
    folder.mkdir(exist_ok=True)
    data = "\n".join(relevant) + "\n"

    def replay(args):
        i, j, a, parts = args
        path = folder / (f"run.{i}.{j}" if parts == 1 else f"shard.{a}")
        if exe != "-":
            proc = subprocess.run([exe, *map(str, args)], input=data, text=True,
                                  capture_output=True, timeout=900, check=True)
            path.write_text(proc.stdout)
        line, hist = path.read_text().splitlines()
        t = line.split()
        assert t[:3] == [str(i),"x",str(j)] and t[9:11] == ["shard",f"{a}/{parts}"]
        assert t[13:15] == ["failed","0"]
        sizes = {int(k):int(v) for k,v in (p.split("=") for p in hist.split())}
        assert sum(sizes.values()) == len(range(a,int(t[8]),parts))
        assert not sizes or max(sizes) <= (91 if j < 12 else 55)
        return line, hist

    with ThreadPoolExecutor(int(workers)) as pool:
        for line, hist in pool.map(replay,work):
            print(line)
            print(hist.rstrip())
