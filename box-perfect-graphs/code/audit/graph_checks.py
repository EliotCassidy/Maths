"""Referee tests via bitsets of stable sets and exact determinant comparisons.
Run with no arguments from this directory. Requires NetworkX.
"""
import networkx as nx
import itertools as it
import json
from collections import Counter
from functools import lru_cache
from pathlib import Path
from matrix_checks import perfect,data
def bits(x):
    while x:
        i=x&-x
        yield i.bit_length()-1
        x^=i
def det(M):
    if not M:return 1
    a=[list(r) for r in M];n=len(a);sign=prev=1
    for i in range(n-1):
        p=next((k for k in range(i,n) if a[k][i]),None)
        if p is None:return 0
        if p!=i:a[p],a[i]=a[i],a[p];sign=-sign
        for j in range(i+1,n):
            for k in range(i+1,n):
                z=a[j][k]*a[i][i]-a[j][i]*a[i][k]
                assert z%prev==0
                a[j][k]=z//prev
        prev=a[i][i]
    return a[-1][-1]*sign
def minors(A,k):
    cols=list(zip(*A))
    return {abs(det(s)) for s in it.combinations(cols,k)}-{0}
@lru_cache(maxsize=60000)
def good(rows,n):
    if len(rows)<3:return True
    # Sufficient TU test by sparse-column and sparse-row expansion.
    # A two-entry incidence matrix of a bipartite graph is TU.
    sub=list(rows)
    while sub:
        once=twice=0
        for r in sub:
            twice|=r&once
            once|=r
        pruned=[r&twice for r in sub if (r&twice).bit_count()>=2]
        if pruned==sub:break
        sub=pruned
    if not sub:return True
    if all(r.bit_count()==2 for r in sub):
        color={};adj={}
        for r in sub:
            x,y=bits(r)
            adj.setdefault(x,[]).append(y);adj.setdefault(y,[]).append(x)
        ok=True
        for x in adj:
            if x in color:continue
            color[x]=0;todo=[x]
            while todo:
                a=todo.pop()
                for z in adj[a]:
                    if z not in color:
                        color[z]=1-color[a];todo.append(z)
                    elif color[z]==color[a]:ok=False
        if ok:return True
    # Fall back to the ORIGINAL rows if TU was not established.
    # F is full support on its union, d<=2 automatic, binary row rank <=2 automatic.
    base=[];B={}
    for mask in rows:
        a=[(mask>>j)&1 for j in range(n)];v=a[:]
        for j in range(n):
            if v[j]==0:continue
            if j not in B:
                B[j]=v;base.append(a);break
            w=B[j];v=[x*w[j]-y*v[j] for x,y in zip(v,w)]
    k=len(base)
    if k<=2 or k>=n-2:return True
    # Compare actual maximal minors.
    return len(minors(base,k))==1
def faceaudit(g):
    n=len(g);assert set(g)==set(range(n))
    SS=[0]+[sum(1<<j for j in x) for x in nx.enumerate_all_cliques(nx.complement(g))]
    full=(1<<len(SS))-1
    cols=[sum(1<<j for j,s in enumerate(SS) if s>>i&1) for i in range(n)]
    cliques=[sum(1<<i for i in c) for c in nx.find_cliques(g)]
    hits=[sum(cols[i] for i in bits(c)) for c in cliques]
    F={full}
    for t in hits+[full^c for c in cols]:
        F.update([s&t for s in F if s&t])
    bad=[]
    for s in F:
        if s.bit_count()<4:continue
        tight=[c for c,h in zip(cliques,hits) if s&h==s]
        if len(tight)<3:continue
        use=[i for i,h in enumerate(cols) if h&s]
        if len(use)<6:continue
        rows=tuple(sorted(set(sum(((c>>j)&1)<<i for i,j in enumerate(use)) for c in tight)))
        if not good(rows,len(use)):bad.append((use,tight,[SS[i] for i in bits(s)]))
    return len(F),bad
def string(x):
    return ''.join(map(str,bits(x)))
def mk(labels):
    g=nx.Graph()
    for q in labels.split():g.add_edges_from(it.combinations(map(int,q),2))
    return g
def testJ():
    Q='0149 0169 0345 0459 129 237 348'.split()
    g=mk(' '.join(Q));assert perfect(g)
    B=[[int(str(i) in q) for i in range(10)] for q in Q]
    m=[]
    for k in range(3,8):
        for I in it.combinations(range(7),k):
            for C in it.combinations(range(10),k):
                if any(set(i)<=set(I) and set(c)<=set(C) for i,c in m):continue
                if abs(det([[B[i][j] for j in C] for i in I]))>1:m.append((I,C))
    print('J minimal non-TU blocks',m)
    nf,bad=faceaudit(g)
    print('J faces',nf,'bad',len(bad),[(list(map(string,c)),list(map(string,a))) for _,c,a in bad])
    assert len(bad)==1 and len(bad[0][0])==10
    for o in ('aecdf','abdfe','abfce','abdcf','abdce'):
        for mem in 'f e cdf b d ce cd ae acef ab'.split():
            assert sum((x in mem)!=(y in mem) for x,y in zip(o,o[1:]+o[0]))<=2
    T='8 27 016 035 045 059 348'.split()
    print('J seven-row example det',det([[int(str(j) in t) for j in (0,3,4,5,7,8,9)] for t in T]))
    for s in '5678 2568 1578 078'.split():
        assert all(not g.has_edge(*e) for e in it.combinations(map(int,s),2))
        assert all(len(set(s)&set(row))==1 for row in T)
def examples():
    tally=Counter()
    for p,q,r,s in it.product(range(2),repeat=4):
        g=mk('015 126 237 34 40')
        for v,e in zip((p,q,r,s),('02','07','13','35')):
            if v:g.add_edge(*map(int,e))
        assert perfect(g)==bool(p or r)
        if not (p or r):tally['imperfect']+=1;continue
        _,b=faceaudit(g);assert b
        minimal=all(len(w)==8 for w,*_ in b)
        assert minimal== (not(p and q or r and s))
        tally['minimal' if minimal else 'other']+=1
    print('Free pairs',tally)
    g=mk('145 036 146 257 0457 0467');assert perfect(g)
    nf,b=faceaudit(g);assert b and all(len(w)==8 for w,*_ in b)
    print('Unequal sides',nf,len(b))
    g=mk('012 013 024 15 56 62')
    assert perfect(g) and not faceaudit(g)[1]
    h=nx.contracted_nodes(g,5,6,self_loops=False);assert faceaudit(h)[1]
    print('Contraction passed')
def unit_blocks(n,tight):
    # Work at full tight rank. Descend only until a nonzero minor exists.
    for k in range(min(len(tight),n),2,-1):
        bases=[]
        for R in it.combinations(tight,k):
            B=[[(r>>j)&1 for j in range(n)] for r in R]
            values=minors(B,k)
            if values:
                assert len(values)>1
                bases.append(B)
        if bases:
            for B in bases:
                cols=list(zip(*B))
                units=[j for j,c in enumerate(cols) if sum(c)==1]
                for U in it.combinations(units,n-k):
                    A=[c for j,c in enumerate(cols) if j not in U]
                    if U and abs(det(A))==2:
                        yield A,len({cols[j] for j in U})==len(U)
            return
    raise AssertionError('Bad face has no basis')

def minimal_block(A):
    return all(abs(det(sub))<=1 for d in range(3,len(A))
               for rows in it.combinations(A,d)
               for sub in it.combinations(zip(*rows),d))

def census():
    sets=[(data/'cens9_small_obs.txt').read_text().split(),(data/'cens9_minimal9.txt').read_text().split(),
          [json.loads(z)['g6'] for z in open(data/'k4f_classify_out.txt')]]
    for group,L in enumerate(sets):
        units=0
        types=Counter();seen=[]
        for z in L:
            g=nx.from_graph6_bytes(z.encode());assert perfect(g)
            assert not any(nx.is_isomorphic(g,h) for h in seen)
            seen.append(g)
            nf,b=faceaudit(g)
            assert len(b)==1 and len(b[0][0])==len(g),z
            types[len(g),len(b[0][2])]+=1
            if group==2:
                units+=any(unit_blocks(len(g),b[0][1]))
            if group==0 and len(g)==8:
                kinds={distinct for A,distinct in unit_blocks(8,b[0][1]) if minimal_block(A)}
                print('mnTU extensions',z,sorted(kinds))
                if z=='GCrr}{':
                    assert kinds=={False}
                elif z in ('GCpe^g','GCpe^w','GCZNNo','GCrmt['):
                    assert not kinds
                else:
                    assert True in kinds
        if group==2:
            print("Determinant-two unit witnesses on K4-free list",units)
            assert units==39
        print('Listed graphs by order and bad-face vertex count',types,flush=True)
def fig():
    a=nx.from_graph6_bytes(b'G?qax{')
    b=nx.from_graph6_bytes(b'G?otQ{')
    # a,b,c,d,e,x,y,z = 0,1,2,3,4,5,6,7
    g=mk('012 13 24 15 25 45 16 26 36 57 67')
    assert nx.is_isomorphic(g,a)
    g.remove_edge(1,5)
    assert nx.is_isomorphic(g,b)
    h=mk('01 12 23 34 40 02 015 126 237')
    assert nx.is_isomorphic(h,b)
    cograph=mk('01 23 02 12 34 04 14 015 126 047')
    assert nx.is_isomorphic(cograph,a)
    assert not any(nx.is_isomorphic(cograph.subgraph(U),nx.path_graph(4)) for U in it.combinations(range(5),4))
    print('CGR / DZZ figures' ,a.size(),b.size())
if __name__=='__main__':
    testJ(); examples();fig();census()
