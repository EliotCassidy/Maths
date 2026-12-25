"""Check the split counterexample, zigzag labels, overlaps and graph J."""
from pathlib import Path
from itertools import combinations as choose
import networkx as nx

root = Path(__file__).resolve().parents[2]
def read(z): return nx.from_graph6_bytes(z.encode())
def edges(*words):
    g=nx.Graph()
    for word in words: g.add_edges_from(choose(map(int,word),2))
    return g
def tight_stable(g,rows):
    return [set(S) for S in nx.enumerate_all_cliques(nx.complement(g)) if all(set(S)&R for R in rows)]

# The condition at a good face is insufficient. Here 3,4,5 are ears.
sun=edges('013','124','205')
F=[{3},{4},{5},{0,5},{1,4},{2,4}]
assert tight_stable(sun,F)==[{3,4,5}]
# K0={3}. Replace 3 by two isolated vertices.
child=sun.copy()
child.remove_node(3)
child.add_nodes_from([6,7])
assert {frozenset(c) for c in nx.find_cliques(child)}=={frozenset(map(int,r)) for r in ['012','124','205','6','7']}
print('Good-face split: unique stable vertex 345, output maximal cliques 012,124,205,6,7')

# Reconstruct the eight classes from their path and additional incidences.
def zig(k,links,extra=False):
    g=nx.path_graph(2*k)
    g.add_edges_from(('w',v) for v in range(2*k))
    g.add_edges_from(('c',int(v)-1) for v in links)
    g.add_edges_from([('p',0),('p','c'),('q',2*k-1),('q','c')])
    if extra:g.add_edge('q',1)
    return g

labels=[z.split()[1] for z in (root/'audit/second/verify.log').read_text().splitlines() if z.startswith('K4free ') and ' S ' in z]
assert len(labels)==8
prescribed = [('134',False), ('1234',False), ('134',True),
              ('126',False), ('1246',False), ('12356',False),
              ('12346',False), ('123456',False)]
for z in labels:
    g=read(z)
    k=(len(g)-4)//2
    options=['134','1234'] if k==2 else ['126','1246','12346','12356','123456']
    matches=[(links,extra) for links in options for extra in ([False,True] if k==2 else [False]) if nx.is_isomorphic(g,zig(k,links,extra))]
    print(z,matches)
    assert matches == [prescribed[labels.index(z)]]
# Check graph J directly via the seven specified cliques.
Q=[set(map(int,r)) for r in '0149 0169 0345 0459 129 237 348'.split()]
J=edges(*Q)
assert {frozenset(c) for c in nx.find_cliques(J)}==set(map(frozenset,Q))
sets=tight_stable(J,[Q[i] for i in [1,3,4,5,6]])
assert len(sets)==6 and {i for i in J if sum(i in s for s in sets)%2}==set(range(5))
assert len({tuple(v in s for s in sets) for v in J})==10
print('J: six points, correct parity and ten distinct signatures')
# Check complement parents and possible equal-coordinate pairs on each unique bad face.
parents=['G?qax{','G?otQ{','G?qm'+chr(96)+'{']
for z in ['H@Mi}^~','HBfHz^~','HHbIx~~']:
    g=read(z)
    p=nx.complement(g.subgraph(set(g)-{8}))
    h,=[t for t in parents if nx.is_isomorphic(p,read(t))]
    assert g.degree(8)==8
    # stable sets of the unique full-support face with six stable vertices
    M=[set(c) for c in nx.find_cliques(g)]
    possible=set()
    for rows in choose(M,4):
        S=tight_stable(g,rows)
        if len(S)!=6 or set.union(*S)!=set(g): continue
        possible.add(tuple(sorted(tuple(sorted(x)) for x in S)))
    def determinant(M):
        if not M: return 1
        return sum((-1)**i * v * determinant([r[:i]+r[i+1:] for r in M[1:]]) for i,v in enumerate(M[0]) if v)
    def bad(S):
        diffs=[[int(v in s)-int(v in S[0]) for v in range(9)] for s in S[1:]]
        sizes={abs(determinant([[r[i] for i in cols] for r in diffs])) for cols in choose(range(9),5)}
        return len(sizes-{0})>1
    ss,=[S for S in possible if bad(S)]
    twins=[(i,j) for i,j in choose(g,2) if all((i in t)==(j in t) for t in ss)]
    assert not twins
    print('Complement parent',z,h,'equal-coordinate pairs',twins)
other=[line.split()[1] for line in (root/'audit/second/verify.log').read_text().splitlines() if line.startswith("larger ") and line.split()[1]!='total']
matches=[(a,b) for a in labels for b in other if nx.is_isomorphic(read(a),read(b))]
assert len(other)==12 and len(matches)==5
print("Overlaps",matches)
