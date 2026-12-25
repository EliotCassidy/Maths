"""Generate the connected perfect host classes and check the archived lists."""
from collections import defaultdict
from itertools import combinations
from pathlib import Path
import shutil
import subprocess
import tempfile

import networkx as nx

ROOT = Path(__file__).resolve().parents[2]


def parse(line):
    return nx.from_graph6_bytes(line)


def masks(graph):
    return [sum(1 << v for v in graph[w]) for w in range(len(graph))]


def signature(adj, subset, vertices):
    return tuple(sorted((adj[i] & subset).bit_count() for i in vertices))


def contains_smaller(g, known):
    adj = masks(g)
    for size, index in known.items():
        for vertices in combinations(range(len(g)), size):
            subset = sum(1 << v for v in vertices)
            patterns = index.get(signature(adj, subset, vertices))
            if patterns:
                induced = g.subgraph(vertices)
                if any(nx.is_isomorphic(induced, h) for h in patterns):
                    return True
    return False


def compare(graphs, n):
    names = ['cens9_small_obs' if n < 9 else 'cens9_minimal9' if n == 9
             else 'k4f_minimal_10']
    for name in names:
        labels = (ROOT / 'data' / (name + '.txt')).read_bytes().split()
        archive = [parse(s) for s in labels if s[0]-63 == n]
        assert len(graphs) == len(archive)
        for g in graphs:
            h, = (h for h in archive if nx.is_isomorphic(g, h))
            archive.remove(h)
        assert not archive


def run(d):
    geng = shutil.which('nauty-geng') or shutil.which('geng')
    if not geng:
        raise SystemExit('Install nauty and put geng on PATH.')
    exe = d / 'census'
    subprocess.run(['c++', '-std=c++17', '-O3', '-fsanitize=signed-integer-overflow',
                    '-fno-sanitize-recover=all', str(Path(__file__).with_suffix('.cpp')),
                    '-o', str(exe)], check=True)
    known = {}
    print("order connected-inputs candidates minimal K4-free-minimal")
    for n in range(6, 11):
        flags = '-ckPq' if n == 10 else '-cPq'
        lines = subprocess.check_output([geng, flags, str(n)])
        passed = subprocess.check_output([str(exe)], input=lines).splitlines()
        minimal = []
        for label in passed:
            graph = parse(label)
            if not contains_smaller(graph, known):
                minimal.append(graph)
        index = defaultdict(list)
        for g in minimal:
            index[signature(masks(g), (1 << n)-1, range(n))].append(g)
        known[n] = index
        k4free = sum(all(len(c) < 4 for c in nx.find_cliques(g)) for g in minimal)
        print(n, len(lines.splitlines()), len(passed), len(minimal), k4free, flush=True)
        compare(minimal, n)


if __name__ == '__main__':
    with tempfile.TemporaryDirectory() as folder:
        run(Path(folder))
