"""Run after the two standalone C++ programs, as specified in the report."""
from collections import Counter
import networkx as nx
import itertools as it
import sys
from pathlib import Path
from math import gcd
data=Path(__file__).resolve().parents[2]/"data"

def check_dlex():
    got=set(tuple(map(int,x.split()[1:])) for x in open(sys.argv[1]))
    def bits(s):
        return int(s[::-1],2)
    for n in range(3,9):
        old={tuple(bits(w) for w in line.split()[1:]) for line in (data/f'mntu_dlex_{n}.txt').read_text().splitlines()}
        new={x for x in got if len(x)==n}
        print(n,len(new),'same as archived up to bit order?',old==new)
        assert old==new
def full(v,n):
    if len(v)<n+1:return False
    B={}
    for x in v:
        row=[1]+[(x>>i)&1 for i in range(n)]
        for i in range(n+1):
            if not row[i]:continue
            if i not in B:
                B[i]=row
                break
            c=row[i];p=B[i];row=[p[i]*a-c*b for a,b in zip(row,p)]
        if len(B)==n+1:return True
    return False
def perfect(g):
    for h in (g,nx.complement(g)):
        for k in range(5,len(g)+1,2):
            for U in it.combinations(h,k):
                if all(sum(j in h[i] for j in U)==2 for i in U) and nx.is_connected(h.subgraph(U)):return False
    return True
def feasible(rows):
    n=len(rows)
    V=range(n); graph=nx.Graph();graph.add_nodes_from(V)
    for w in rows:graph.add_edges_from(it.combinations([i for i in V if w>>i&1],2))
    basis=perfect(graph)
    H=graph.copy()
    if not basis:
        assert all(w.bit_count()==2 for w in rows)
        order=nx.cycle_basis(graph)[0]
        H.add_edge(order[0],order[2])
        assert perfect(H)
    pts=[]
    for p in range(1<<n):
        if any((p>>i)&(p>>j)&1 for i,j in H.edges()):continue
        miss=sum(1<<i for i,w in enumerate(rows) if not(w&p))
        pts.append(miss)
    vals=set()
    for R in range(1<<n):
        d=R.bit_count()
        if d in vals:continue
        S=[i for i in V if R>>i&1]
        P=[sum(((x>>i)&1)<<j for j,i in enumerate(S)) for x in pts if x&~R==0]
        if full(P,d):vals.add(d)
    if not basis:
        assert vals==set(range(3,n+1)) # exclusion of 0,1,2 by parity
    return sorted(vals)
if __name__=='__main__':
    check_dlex()
    stats=Counter();fail=Counter();variants=Counter()
    for line in open(sys.argv[2]):
        mult,*rows=map(int,line.split());n=len(rows)
        f=feasible(rows);r=f[0];rp=min(set(f)-{0})
        w=max(x.bit_count() for x in rows);stats[n,r]+=1
        assert r!=4 and list(range(rp,n+1))==[v for v in f if v]
        assert max(3,w-1)<=rp<=w+1
        if rp!=max(3,w-1):
            assert n==8
            fail[w,rp]+=1;variants[w,rp]+=mult
            W=[x for x in rows if x.bit_count()==w]
            assert any(a|b|c==255 for a,b,c in it.product(W,repeat=3))
    assert fail=={(6,6):6,(4,5):2}
    assert variants=={(6,6):112,(4,5):38}
    assert sum(stats.values())==142
    print('r distribution by order',sorted(stats.items()))
    print('exceptions by (w,r+)',fail,variants)
    print('A*', feasible([int(w,2) for w in '00111111 11001111 00001111 00010111 00110011 00010001 01000010 10001000'.split()]))
