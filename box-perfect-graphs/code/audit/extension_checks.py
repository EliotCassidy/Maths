"""Proposition 6.5 (formerly Section 12, item 6). Column labels are x0,y0,z0,x1,y1,z1,x2,y2,z2,u0,u1,u2 = 0,...,11."""
from graph_checks import *
def optimal():
    g=nx.cycle_graph(9)
    for i in [0,3,6]:
        g.add_edges_from([(i,j) for j in [0,3,6] if j!=i])
        g.add_edges_from([(i+2,j) for j in [0,3,6] if j!=i])
        g.add_edges_from([(9+i//3,k) for k in (i+2,(i+3)%9)])
    rows=[{i,(i+1)%9}|({9+i//3} if i%3==2 else set()) for i in range(9)]
    pts=[{1,4,7,9,10,11},{0,2,4,7,10},{1,3,5,7,11},{1,4,6,8,9}]
    assert perfect(g)
    cl=list(map(set,nx.find_cliques(g)))
    assert all(r in cl for r in rows)
    assert all(g.subgraph(p).size()==0 for p in pts)
    assert all(len(p&r)==1 for p in pts for r in rows)
    assert {frozenset(c) for c in cl if all(p&c for p in pts)}==set(map(frozenset,rows))
    assert abs(det([[int(i in r) for i in range(9)] for r in rows]))==2
    assert abs(det([[int(i in p) for i in (9,10,11)]+[1] for p in pts]))==2
    core=nx.convert_node_labels_to_integers(g.subgraph([0,2,3,5,6,8]))
    assert nx.is_isomorphic(core,mk('012 013 124 025'))
    assert faceaudit(core)[1]
    print('C9 extension verified. Edges:',sorted(g.edges()))
def gc():
    g=nx.from_graph6_bytes(b'GCrr}{')
    _,b=faceaudit(g)
    assert len(b)==1
    w,t,s=b[0]
    assert set(map(string,t))=={'1467','0357','256'}
    print('GCrr}{ private columns',[(string(c),[i for i in bits(c) if sum((x>>i)&1 for x in t)==1]) for c in t])
    assert len(s)==6
if __name__=='__main__':optimal();gc()
