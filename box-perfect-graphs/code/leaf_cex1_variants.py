"""Variants of the realising graph of counterexample 1: replace the private vertex t6 of internal
node 6 by a vertex whose subtree is X (X contains 6, avoids 8).  Check leaf-lemma for all mnTU A and box-perfection."""
import sys, itertools, networkx as nx, time
from chordal_leaves import analyse
from boxperfect import box_perfect
subs={0:[3,7,8,9],1:[1,3,6,7,8,10],2:[1,5,6,8,10],3:[1,5],4:[6,7,8],5:[1,3,6,7,8,9]}
base={6:{5},7:{10},8:{7},9:{9}}
for X in ([1,6],[1,5,6],[1,6,10],[1,5,6,10]):
    loc={v:set(s) for v,s in subs.items()}; loc.update(base); loc[10]=set(X)
    G=nx.Graph(); G.add_nodes_from(range(11))
    for u,v in itertools.combinations(range(11),2):
        if loc[u]&loc[v]: G.add_edge(u,v)
    g6=nx.to_graph6_bytes(G,header=False).decode().strip()
    t=time.time()
    print(X, "chordal",nx.is_chordal(G), "cliques",len(list(nx.find_cliques(G))), "leaf-analyse(g6,#mnTU,some,all)",analyse(g6), flush=True)
    print("   box_perfect", box_perfect(11,set(G.edges()),True), "%.0fs"%(time.time()-t), flush=True)
