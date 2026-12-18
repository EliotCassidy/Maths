"""Chordal graph G realising counterexample 1; check other mnTU submatrices and box-perfection."""
import sys, itertools, networkx as nx, numpy as np, time
subs={0:[3,7,8,9],1:[1,3,6,7,8,10],2:[1,5,6,8,10],3:[1,5],4:[6,7,8],5:[1,3,6,7,8,9]}
priv={6:5,7:10,8:7,9:9,10:6}      # private (witness) vertices at nodes 5,10,7,9,6
loc={v:set(s) for v,s in subs.items()}; loc.update({v:{x} for v,x in priv.items()})
G=nx.Graph(); G.add_nodes_from(range(11))
for u,v in itertools.combinations(range(11),2):
    if loc[u]&loc[v]: G.add_edge(u,v)
print("chordal",nx.is_chordal(G),"g6",nx.to_graph6_bytes(G,header=False).decode().strip())
print("max cliques",sorted(sorted(c) for c in nx.find_cliques(G)))
if 'leaves' in sys.argv:
    from chordal_leaves import analyse
    print(analyse(nx.to_graph6_bytes(G,header=False).decode().strip()))
if 'box' in sys.argv:
    from boxperfect import box_perfect
    t=time.time(); print("box_perfect:",box_perfect(11,set(G.edges()),True), time.time()-t)
