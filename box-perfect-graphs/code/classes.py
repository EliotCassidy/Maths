import sys, networkx as nx
from networkx.algorithms.isomorphism import categorical_node_match
from mntu import parse_line
def bip(A):
    G = nx.Graph(); m = len(A)
    for i in range(m): G.add_node(("r", i), side=0)
    for j in range(len(A[0])): G.add_node(("c", j), side=1)
    for i in range(m):
        for j in range(len(A[0])):
            if A[i][j]: G.add_edge(("r", i), ("c", j))
    return G
def classes(lines):
    buckets = {}; reps = []
    nm = categorical_node_match("side", None)
    for l in lines:
        G = bip(parse_line(l)); h = nx.weisfeiler_lehman_graph_hash(G, node_attr="side", iterations=4)
        for (G2, l2) in buckets.get(h, []):
            if nx.is_isomorphic(G, G2, node_match=nm): break
        else:
            buckets.setdefault(h, []).append((G, l)); reps.append(l)
    return reps
if __name__ == "__main__":
    for fn in sys.argv[1:]:
        reps = classes(open(fn).read().splitlines()); print(fn, "classes:", len(reps))
        open(fn.replace(".txt", "_classes.txt"), "w").write("\n".join(reps) + "\n")
