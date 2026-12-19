"""Fresh finite referee checks for the paper at 77352c1. Only graph labels are inputs."""
from itertools import combinations as choose, product
from pathlib import Path
from collections import Counter
import networkx as nx
import json,sys
D=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[3] / 'data'
def encode(g):return nx.to_graph6_bytes(g,header=False).strip().decode()
def read(a):return nx.from_graph6_bytes(a.encode())
def ss(g):
    return [frozenset()]+list(map(frozenset,nx.enumerate_all_cliques(nx.complement(g))))
def perfect(g):
    return all(not any(len(c)%2 and len(c)>3 for c in nx.chordless_cycles(h)) for h in (g,nx.complement(g)))
def det(M):
    if not M:return 1
    a=[list(r) for r in M];s=d=1
    for i in range(len(a)-1):
        p=next((p for p in range(i,len(a)) if a[p][i]),None)
        if p is None:return 0
        if p!=i:a[p],a[i]=a[i],a[p];s=-s
        for j in range(i+1,len(a)):
            for k in range(i+1,len(a)):
                a[j][k]=(a[i][i]*a[j][k]-a[j][i]*a[i][k])//d
        d=a[i][i]
    return a[-1][-1]*s
def basis(M):
    B={}
    for i,x in enumerate(M):
        for j,y in B.values():
            if x[j]:x=[v*y[j]-w*x[j] for v,w in zip(x,y)]
        if any(x):B[i]=(next(j for j,v in enumerate(x) if v),x)
    return list(B)
def matrix(R,V):return [[int(j in q) for j in V] for q in R]
def vols(B):return {abs(det(x)) for x in choose(zip(*B),len(B))}-{0}
def diff(T,V):
    A=matrix(T,V)
    return [[x-y for x,y in zip(row,A[0])] for row in A[1:]]
def bad(g):
    # A bad face must contain an even-row/even-column nonsingular square
    # submatrix in its tight rows on its support (Lemma 2.1).
    # Start with those equalities, descend by arbitrary clique & zero cuts.
    V=set(g);Q=list(map(frozenset,nx.find_cliques(g))); T=ss(g)
    hits={q:sum(1<<j for j,t in enumerate(T) if not q.isdisjoint(t)) for q in Q}
    absent={v:sum(1<<j for j,t in enumerate(T) if v not in t) for v in V}
    cuts=list(hits.values())+list(absent.values())
    seen=set()
    if max(map(len,Q))<=3:
        # Even positive row degrees in a minimal non-TU block must
        # be two, so such a block is a single odd cycle.
        for cycle in nx.simple_cycles(g,length_bound=len(g)-3):
            if len(cycle)%2==0:continue
            c=set(cycle)
            edges=[{u,v} for u,v in zip(cycle,cycle[1:]+cycle[:1])]
            for R in product(*[[q for q in Q if q&c==e] for e in edges]):
                f=(1<<len(T))-1
                for q in R:f&=hits[q]
                if f.bit_count()<4 or any(f&~absent[v]==0 for v in c):continue
                levels={f}
                for cut in cuts:
                    levels |= {t for s in levels if (t:=s&cut).bit_count()>=4 and all(t&~absent[v] for v in c)}
                seen |= levels
    else:
        for r in range(3,min(len(Q),len(V)-3)+1):
            for R in choose(Q,r):
                X=[v for v in V if sum(v in q for q in R) in range(2,r+1,2)]
                if len(X)<r:continue
                f=(1<<len(T))-1
                for q in R:f&=hits[q]
                if f.bit_count()<4:continue
                for c in choose(X,r):
                    if any(len(q.intersection(c))%2 for q in R) or not det(matrix(R,c)):continue
                    levels={f}
                    for cut in cuts:
                        levels |= {t for s in levels if (t:=s&cut).bit_count()>=4 and all(t&~absent[v] for v in c)}
                    seen |= levels
    for f in seen:
        U=[s for j,s in enumerate(T) if f>>j&1]
        A=diff(U,sorted(V));J=basis(A)
        if len(J)<3:continue
        vs=vols([A[i] for i in J])
        if len(vs)>1:
            tight=[q for q in Q if hits[q]&f==f]
            assert len(basis(matrix(tight,set.union(set(),*U))))+len(J)==len(set.union(set(),*U))
            yield U,tight,len(g)-len(J)
def unit(V,R,r):
    for K in choose(R,r):
        Y=[j for j in V if sum(j in q for q in K)==1]
        if len(V)>r and any(abs(det(matrix(K,V-set(T))))==2 for T in choose(Y,len(V)-r)):return True
    return False
def merge(g,x,y):
    return nx.contracted_nodes(g,x,y,self_loops=False)
def unfold(g):
    for z in g:
        if g.degree(z)!=2:continue
        x,y=g[z]
        if g.has_edge(x,y):continue
        X=set(g[x]);Y=set(g[y])
        if any(g.has_edge(a,b) for a,b in product(X-Y,Y-X)):continue
        h=merge(g,x,y);h.remove_node(z)
        if perfect(h) and next(bad(h),None):return x,y,z
def split(g,U,R,r):
    # Equal coordinates necessary. Parent full-support tight rows must
    # coincide with projections of child rows when split-compatible.
    for x,y in nx.non_edges(g):
        if any((x in t)!=(y in t) for t in U):continue
        h=merge(g,x,y)
        usable={frozenset((q-{y})|({x} if y in q else set())) for q in R}
        common=[q for q in usable if x in q and (q-{x})<=set(g[x])&set(g[y])]
        if not common:continue
        A=matrix(usable,list(h));J=basis(A)
        if len(J)!=r-1 or len(vols([A[j] for j in J]))<2:continue
        free=sorted(set(h)-{x}-set(h[x]))
        for k in range(len(free)+1):
            for X in choose(free,k):
                p=h.copy();p.add_edges_from((x,v) for v in X)
                if not perfect(p):continue
                T=[s for s in ss(p) if all(not q.isdisjoint(s) for q in usable)]
                if T and len(basis(diff(T,list(p))))==len(p)-r+1:
                    return x,y,X,sorted(common[0])
def main():
    general=(D/'cens9_small_obs.txt').read_text().split()+(D/'cens9_minimal9.txt').read_text().split()
    k4=[json.loads(line)['g6'] for line in (D/'k4f_classify_out.txt').read_text().splitlines()]
    extras=[s.split()[0] for s in (D/'cens9_bigcheck_out.txt').read_text().splitlines()]
    for z in ['H@MQW~^','H@h]^vv','HAGX|Z^','HAJe|~z','HCXHg}~']:
        h=nx.complement(read(z));h.add_edges_from((j,9) for j in range(9));extras.append(encode(h))
    for group,L in [('small',general),('K4free',k4),('larger',extras),('J',['Ilu]@_Wz_'])]:
        total=Counter()
        for z in L:
            g=read(z);assert perfect(g)
            F=list(bad(g))
            assert len(F)==1,(z,len(F))
            U,R,r=F[0]
            V=set(g);assert set().union(*U)==V
            A=matrix(R,sorted(V))
            B=[A[i] for i in basis(A)]
            assert vols(B)=={1,2}
            w=unit(V,R,r);u=unfold(g)
            code='U'*w+'F'*bool(u)
            detail=u
            if not code:
                detail=split(g,U,R,r)
                if detail:code='S'
                else:
                    for v in g:
                        if g.degree(v)!=len(g)-1:continue
                        h=nx.complement(g.subgraph(V-{v}))
                        if perfect(h) and next(bad(h),None):code='C';detail=v;break
            total[code]+=1
            print(group,z,r,len(U),code or 'NONE',detail,flush=True)
        print(group, 'total',total,flush=True)
if __name__=='__main__':main()
