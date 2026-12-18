"""Counterexample 2 (k=5, |L|=3, spider): T' edges 0-1,1-8,8-4,8-5,5-6; rows 0,1,4,5,6; Steiner centre 8.
Columns s0={0,1,5,6,8}, s1={0,1,4,5,8}, s2={1,5,8}, s3={5,6,8}, s4={1,4,8}.  Realise as chordal graphs with
extra vertices making every node a maximal clique; test leaf lemma for all mnTU A and box-perfection."""
import sys, itertools, networkx as nx, time
from chordal_leaves import analyse
from boxperfect import box_perfect
subs={0:[0,1,5,6,8],1:[0,1,4,5,8],2:[1,5,8],3:[5,6,8],4:[1,4,8]}
variants={'private':{5:[0],6:[4],7:[6],8:[1],9:[5]}, 'leafward':{5:[0],6:[4],7:[6],8:[0,1],9:[5,6]},
          'leafward_only':{5:[0,1],6:[4],7:[5,6]}}
for name,extra in variants.items():
    loc={v:set(s) for v,s in subs.items()}; loc.update({v:set(s) for v,s in extra.items()})
    n=len(loc); G=nx.Graph(); G.add_nodes_from(range(n))
    for u,v in itertools.combinations(range(n),2):
        if loc[u]&loc[v]: G.add_edge(u,v)
    g6=nx.to_graph6_bytes(G,header=False).decode().strip(); t=time.time()
    print(name,"n",n,"chordal",nx.is_chordal(G),"cliques",sorted(sorted(c) for c in nx.find_cliques(G)),flush=True)
    print("   leaf-analyse (g6,#mnTU,some A works,all work)",analyse(g6),flush=True)
    print("   box_perfect",box_perfect(n,set(G.edges()),True),"%.0fs"%(time.time()-t),flush=True)
