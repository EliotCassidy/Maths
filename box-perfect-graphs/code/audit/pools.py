"""Reconcile the two lists of test instances up to graph isomorphism."""
from collections import Counter
from pathlib import Path
import networkx as nx

ROOT = Path(__file__).resolve().parents[2]


def graph(label):
    return nx.from_graph6_bytes(label.encode())


def main():
    names = ('cens9_small_obs', 'cens9_minimal9', 'k4f_minimal_10',
             'minimal_nonTU_chordal_10')
    first = [[line.split()[0] for line in
              (ROOT / 'data' / (name + '.txt')).read_text().splitlines() if line.strip()]
             for name in names]
    assert list(map(len, first)) == [11, 27, 80, 7]
    records = [line.split() for line in
               (ROOT / 'audit/second/verify.log').read_text().splitlines()
               if ' total ' not in line]
    assert Counter(row[0] for row in records) == dict(small=38, K4free=86, larger=12, J=1)
    representatives = []
    def identify(label):
        g = graph(label)
        for i, h in enumerate(representatives):
            if nx.could_be_isomorphic(g, h) and nx.is_isomorphic(g, h):
                return i
        representatives.append(g)
        return len(representatives)-1

    pool = {identify(s) for part in first for s in part}
    assert len(pool) == 125
    counts = Counter(identify(row[1]) for row in records)
    assert (len(counts), len(pool.intersection(counts))) == (126, 118)
    assert Counter(counts.values()) == {1: 115, 2: 11}
    print('First pool, second entries, second classes, common classes',
          len(pool), len(records), len(counts), len(pool.intersection(counts)))
    print('Multiplicities of the second classes', sorted(Counter(counts.values()).items()))
    previous = ['GCpe^g', 'GCpe^w', 'GCZNNo']
    found = {}
    for group, label, *rest in records:
        if group == 'K4free' and len(label) == 6 and rest[2] == 'S':
            equivalent, = (s for s in previous if identify(s) == identify(label))
            found[label] = equivalent
            print(label, equivalent)
    assert found == dict(zip(['G@YP}w', 'G@hP~w', 'GQDh~o'], previous))


if __name__ == '__main__':
    main()
