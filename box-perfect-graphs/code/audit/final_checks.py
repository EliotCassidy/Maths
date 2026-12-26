"""Independent exact tests for the two preprints. Run with assertions enabled."""
from itertools import combinations as comb, product
from math import gcd
from functools import lru_cache, reduce
from collections import Counter
import networkx as nx

def echelon(M):
    piv={}
    for v in M:
        while any(v):
            j=next(i for i,x in enumerate(v) if x)
            if j not in piv:
                g=reduce(gcd,v)
                piv[j]=[x//g for x in v]
                break
            u=piv[j]
            v=[u[j]*a-v[j]*b for a,b in zip(v,u)]
    return list(piv.values())

def indices(mask):
    while mask:
        l=mask&-mask
        yield l.bit_length()-1
        mask^=l

def stables(g):
    return [0]+[sum(1<<j for j in c) for c in nx.enumerate_all_cliques(nx.complement(g))]

def cycles():
    """Compare packing ranks and check every allowed triple and superset."""
    for m in (3, 5, 7, 9, 11):
        n = (1 << m) - 1
        cycle = nx.cycle_graph(m)
        edges = [(1 << i) | (1 << ((i + 1) % m)) for i in range(m)]

        def omissions(g):
            return [sum(1 << i for i in range(m) if not s & edges[i])
                    for s in stables(g)]

        def rank_test(misses, R):
            pts = ([1] + [(u >> i) & 1 for i in indices(R)]
                   for u in misses if u | R == R)
            return len(echelon(pts)) == R.bit_count() + 1

        allsets = omissions(cycle)
        good = set()
        for R in range(1, n + 1):
            ids = list(indices(R))
            odd = sum((b - a) % 2 for a, b in zip(ids, ids[1:] + [ids[0]+m]))
            assert rank_test(allsets, R) == (odd >= 3)
            if odd >= 3:
                good.add(R)

        realised = set()
        triples = [t for t in good if t.bit_count() == 3]
        tests = 0
        for T in sorted(triples):
            cuts = list(indices(T))
            g = cycle.copy()
            ends = [{(a+1) % m, b} for a,b in zip(cuts, cuts[1:] + cuts[:1])]
            for a,b in comb(ends, 2):
                g.add_edges_from(product(a, b))
            triangles = {frozenset(c) for c in product(*ends)}
            path = {i: frozenset(indices(edges[i])) for i in indices(n ^ T)}
            assert set(map(frozenset, nx.find_cliques(g))) == triangles | set(path.values())
            # Directly exclude all odd holes and antiholes in the constructed core.
            for size in range(5, m+1, 2):
                for vs in comb(range(m), size):
                    h = g.subgraph(vs)
                    for H in (h, nx.complement(h)):
                        assert not (all(d == 2 for _, d in H.degree) and nx.is_connected(H))
            actual = omissions(g)
            for R in range(1, n+1):
                if R & T != T:
                    continue
                tests += 1
                assert rank_test(actual, R)
                # Solve the cycle equalities independently by walking around it.
                # Scale by 16m. Slacks are 1/2 on T and 1/(8m) on R minus T.
                scale = 16*m
                rhs = [scale - (8*m if T >> i & 1 else 2 if R >> i & 1 else 0)
                       for i in range(m)]
                x = [sum((-1)**i * v for i,v in enumerate(rhs)) // 2]
                for b in rhs:
                    x.append(b - x[-1])
                last = x.pop()
                assert last == x[0] and min(x) > 0
                assert all(sum(x[v] for v in q) < scale for q in triangles)
                assert {i for i,q in path.items() if sum(x[v] for v in q) == scale} == set(indices(n ^ R))
                assert all(sum(x[v] for v in indices(edges[i])) < scale for i in indices(R))
                realised.add(R)
        assert realised == good
        print("cycle", m, "sets", n, "positive", len(good), "cores", len(triples),
              "triple-superset tests", tests, flush=True)

@lru_cache(maxsize=200000)
def determinant(rows):
    if not rows:return 1
    return sum((-1)**j*x*determinant(tuple(r[:j]+r[j+1:] for r in rows[1:])) for j,x in enumerate(rows[0]) if x)

def badfaces(g,full=False):
    # For perfect graphs every face is an intersection of tight maximal
    # cliques and coordinate zero sets. Compute its direction from its points.
    n=len(g)
    S=stables(g)
    facets=[sum((1<<j) for j in c) for c in nx.find_cliques(g)]
    masks=[sum(1<<i for i,x in enumerate(S) if x&c) for c in facets]
    masks += [sum(1<<i for i,x in enumerate(S) if not (x>>v&1)) for v in range(n)]
    faces={(1<<len(S))-1}
    for y in masks:
        faces.update({x&y for x in faces if x&y})
    bad=[]
    for f in faces:
        if f.bit_count()<4:continue
        pts=[S[j] for j in indices(f)]
        varied=reduce(int.__or__,(x^pts[0] for x in pts))
        if varied.bit_count()<6:continue # nonregularity requires dimension and codimension >=3 after fixing constants
        cols=list(indices(varied))
        B=echelon([[int((x^pts[0])>>i&1) for i in cols] for x in pts[1:]])
        d=len(B)
        if d<3 or d>len(cols)-3:continue
        dets=set()
        for cc in comb(range(len(cols)),d):
            v=abs(determinant(tuple(tuple(row[j] for j in cc) for row in B)))
            if v:dets.add(v)
            if len(dets)>1:
                if not full:return True
                bad.append(tuple(sorted(pts)))
                break
    return (len(faces),bad) if full else False

def matchings(edges):
    if not edges:
        yield []
        return
    e,*tail=edges
    yield from matchings(tail)
    for i,f in enumerate(tail):
        for rest in matchings(tail[:i]+tail[i+1:]):
            yield [(e,f)]+rest

def hosts():
    counts=Counter()
    for n in range(1,5):
        X=list(range(n));edges=list(comb(X,2))
        for mask in range(1<<len(edges)):
            E=[edges[i] for i in indices(mask)]
            for pairs in matchings(list(range(len(E)))):
                G=nx.complete_graph(n)
                for i,e in enumerate(E):G.add_edges_from((n+i,v) for v in e)
                G.add_edges_from((n+i,n+j) for i,j in pairs)
                yes=False
                for ids in comb(range(len(E)),3):
                    if any(i in ids and j in ids for i,j in pairs): continue
                    d=Counter(v for i in ids for v in E[i])
                    if len(d)==3 or max(d.values())==3:yes=True;break
                assert badfaces(G)==yes,(G.edges,E,pairs)
                counts[n,yes]+=1
    assert sum(counts.values())==516 and sum(z for (n,t),z in counts.items() if t)==313
    print('matching hosts',counts)

def example():
    G=nx.empty_graph(10)
    for row in ['0149','0169','0345','0459','129','237','348']:G.add_edges_from(comb(map(int,row),2))
    nf,bad=badfaces(G,True)
    assert bad==[tuple(sorted(sum(1<<i for i in map(int,r)) for r in ['789','39','2568','246','1578','028']))]
    assert nf==13263
    print('J',nf,'nonempty faces',len(bad),'bad',flush=True)

if __name__=='__main__':
    cycles()
    example()
    hosts()
