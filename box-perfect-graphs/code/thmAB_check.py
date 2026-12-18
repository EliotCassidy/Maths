"""Exhaustive check (connected chordal graphs, n <= N) of
 Thm A: omega <= 3:  3-sun-free  =>  clique matrix TU
 Thm B: maximal cliques of size >= 4 pairwise disjoint:  {3-sun, co-3-sun+dominating}-free => TU
(The converse directions hold in general: TU => box-perfect (Cameron); 3-sun, S3bar+ not box-perfect.)"""
import sys, subprocess, itertools, networkx as nx
from multiprocessing import Pool
from networkx.algorithms.isomorphism import GraphMatcher
from chordal_test import tu
SUN = nx.from_graph6_bytes(b"EyuG"); S3BP = nx.from_graph6_bytes(b"F@d^w")
def job(g6):
    G = nx.from_graph6_bytes(g6.encode())
    if not nx.is_chordal(G): return None
    cl = [frozenset(c) for c in nx.find_cliques(G)]
    big = [c for c in cl if len(c) >= 4]
    disjoint = all(not (a & b) for a, b in itertools.combinations(big, 2))
    omega3 = not big
    if not disjoint: return ("other",)
    n = G.number_of_nodes(); idx = {v: i for i, v in enumerate(G)}
    T = tu([[1 if v in c else 0 for v in G] for c in cl])
    sunfree = not GraphMatcher(G, SUN).subgraph_is_isomorphic()
    s3bpfree = not GraphMatcher(G, S3BP).subgraph_is_isomorphic()
    return ("A" if omega3 else "B", T, sunfree, s3bpfree)
if __name__ == "__main__":
    for n in range(4, int(sys.argv[1]) + 1):
        gs = subprocess.run(["nauty-geng", "-c", "-q", str(n)], capture_output=True, text=True).stdout.split()
        with Pool(2) as p: res = [r for r in p.imap_unordered(job, gs, chunksize=256) if r and r[0] != "other"]
        A = [r for r in res if r[0] == "A"]; B = [r for r in res if r[0] in ("A", "B")]
        badA = sum(1 for r in A if r[2] and not r[1])
        badB = sum(1 for r in B if r[2] and r[3] and not r[1])
        consistent = sum(1 for r in B if r[1] and not (r[2] and r[3]))   # TU but contains obstruction (impossible)
        print("n=%d  omega<=3 chordal: %d (TU %d), violations of A: %d | big-disjoint chordal: %d (TU %d), violations of B: %d, TU-with-obstruction: %d"
              % (n, len(A), sum(r[1] for r in A), badA, len(B), sum(r[1] for r in B), badB, consistent), flush=True)
