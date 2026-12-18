"""For lemma-failing instances: does R = L u D (D = internal rows strictly dominated by a node of T') span?"""
import json, sys, networkx as nx
from leaf_search2 import rpack_span
from leaf_lib import structure
from collections import Counter
c = Counter()
for fn in sys.argv[1:]:
    for line in open(fn):
        if not line.startswith('FAIL'): continue
        d = json.loads(line[5:]); Tp = nx.Graph([tuple(e) for e in d['Tedges']]); rows = d['rows']
        subs = [frozenset(s) for s in d['subs']]
        _, L, I, Sig = structure(Tp, rows)
        cs = {x: frozenset(j for j, s in enumerate(subs) if x in s) for x in Tp}
        D = [i for i in I if any(x != i and cs[i] < cs[x] for x in Tp)]
        c[('L u D spans', rpack_span(Tp, rows, subs, L + D), 'locmin', d['locmin'])] += 1
print(c)
