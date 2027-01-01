"""Supplementary checks for fourplane_REPORT.md, using integer arithmetic only."""
from itertools import combinations, product
from pathlib import Path
from collections import Counter
import sys

assert __debug__
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'seven'))
from check import controls, bits, rank, sbo


def forms(v):
    a,b,c,d=v
    return (a,b,c,d,a+b,a+c,a+d)


def parity_targets(widths):
    # Work in twice the displacement from the centre. Each class modulo four
    # fixes the target parity. A sum of zero modulo four is necessary.
    box=[range(-l,l+1,2) for l in widths[:4]]
    wanted={r for r in product(*(range(l%2,4,2) for l in widths[:4]))
            if sum(r)%4==0}
    assert len(wanted)==8
    found=set()
    for z in product(*box):
        if not sum(z) and all(abs(x)<=l for x,l in zip(forms(z),widths)):
            found.add(tuple(x%4 for x in z))
    return wanted-found


def rounding():
    # Componentwise minimal widths used in the hand argument, up to relabeling.
    widths = [(3,1,1,1,2,2,2),
              (1,1,2,2,2,3,1),(1,1,2,2,2,1,3),
              (3,1,2,2,4,1,1),(1,3,2,2,4,1,1)]
    for w in widths:
        assert not parity_targets(w)
    assert parity_targets((2,)*7)=={(2,2,2,2)}
    print('Minimal width tests',len(widths)*8,'integral-centre exception confirmed')

    dirs=[v for v in product(range(-2,3),repeat=4)
          if sum(v)==0 and v>(0,0,0,0)]
    stats=Counter()
    for triples in combinations(dirs,3):
        if rank(triples)!=3:
            continue
        w=tuple(sum(map(abs,t)) for t in zip(*map(forms,triples)))
        f=sum(l%2 for l in w[:4])
        missed=parity_targets(w)
        if f:
            assert not missed
        stats[f,len(missed)]+=1
    print('Independent triples by half entries and missed classes',sorted(stats.items()))


def charts():
    # In a three-parameter chart, the two nonconstant trace coefficients
    # must together have spread at most one with 0.
    tests=0
    for m in range(16):
        a,b,c,d=bits(m,4)
        # Singleton elimination on position four. Parameters are the
        # first two positions, with the third given by the sum.
        for x,y,z in [(a-c,b-c,0)]:
            assert max(x,y,z)-min(x,y,z)<=1
        # Pair elimination on 12|34, coordinates 1 and 3.
        charges=(a-b,c-d,0)
        assert (max(charges)-min(charges)>1)==(m in (6,9))
        tests+=1
    print('Traces checked in each chart',tests)


def gate_examples():
    # First six positions high majority, next three low majority, four free.
    w=(12,)*6+(3,)*3+(5,7,6,6)
    H=63
    n,k=13,15
    fixed=(1607,4)
    for first,expected,rows in [
        ((63,5),{(-1,0)},[3697,1595,1595,6332,2615,2615,4207,4207,
                          4414,4414,4271,1311,3103,3103,1213]),
        ((1031,3),{(0,2)},[3768,1595,1595,5542,5542,5685,3853,4191,
                            4191,2111,2111,2111,2111,4159,127]),
        ((1991,4),{(1,3)},[3768,3768,3768,2335,2335,2335,5167,5167,
                            5167,4663,4663,5175,127,127,127]),
        ((0,0),set(),[3673,3673,3673,1207,1207,1207,6191,6191,
                      6191,5182,4159,4159,830,830,319])]:
        caps=[first,(2631,4) if first[0]==1991 else fixed]
        V=[v for v in range(1<<n) if v.bit_count()==7 and
           all((m&v).bit_count()<=h for m,h in caps)]
        assert set(rows)<=set(V) and len(rows)==k
        assert tuple(map(sum,zip(*(bits(t,n) for t in rows))))==w
        assert rank([(1,)+bits(t,n) for t in set(rows)])==len(set(rows))
        assert [i for i,t in enumerate(w) if min(t,k-t)>3]==list(range(9,13))
        small=set()
        for u in range(1,(1<<n)-1):
            mass=sum(a*b for a,b in zip(w,bits(u,n)))
            for mask,h in caps:
                r=min(7,u.bit_count(),h+(u&~mask).bit_count())
                gap=k*r-mass
                assert gap>0
                if gap<=3:
                    small.add((r-(u&H).bit_count(),u>>9))
        assert small==expected|{(0,0),(1,15)}
        # The third case has one allowed further split (13|24).
        if first[0]==1991:
            assert [v for v in V if (v&511)==H and (v&1991).bit_count()==4]==[575,1087]
        print('Cap',first,'common bases',len(V),'extra rows',sorted(expected),
              'support rank',len(set(rows)))


def relative(bases):
    from itertools import combinations_with_replacement
    from collections import defaultdict
    pts={v:bits(v,7) for v in bases}
    directions={tuple(a-b for a,b in zip(pts[u],pts[v])):u^v
                for u,v in combinations(sorted(bases),2)}
    span_cache={}
    counts=Counter()
    for k in (8,10,12):
        fibre=defaultdict(set)
        for rows in combinations_with_replacement(sorted(bases),k):
            w=tuple(map(sum,zip(*(pts[v] for v in rows))))
            if sum(min(t,k-t)>3 for t in w)<=3:
                fibre[w].add(tuple(sorted(set(rows))))
        for w,ss in fibre.items():
            for d,mask in directions.items():
                # Exempt the large counts. Leave every other row in G.
                if any(c and min(t,k-t)==3 for c,t in zip(d,w)):
                    continue
                independent=hit=False
                for s in ss:
                    key=(d,s)
                    if key not in span_cache:
                        cols=[(1,)+pts[v] for v in s]
                        ok=rank(cols+[(0,)+d])==len(s)+1
                        span={0}
                        for v in s:
                            span|={a^(128|v) for a in span}
                        span_cache[key]=(ok,mask in span)
                    ok,possible=span_cache[key]
                    independent |= ok
                    hit |= possible
                assert independent or hit
                counts[independent,hit]+=1
    print('Relative tests (independent, parity hit)',sorted(counts.items()))



def split_tests(A,B,bases):
    from functools import lru_cache
    from collections import defaultdict
    from itertools import combinations_with_replacement
    pts={v:bits(v,7) for v in bases}
    bounds={s:min(max((s&v).bit_count() for v in M) for M in (A,B))
            for s in range(1,128)}

    @lru_cache(None)
    def tight(k,w):
        return frozenset(s for s,r in bounds.items()
                         if sum(t for i,t in enumerate(w) if s>>i&1)==r*k)

    def parity(v):
        return sum((x%2)<<i for i,x in enumerate(v))

    @lru_cache(None)
    def kernel(rows):
        # Cut the full integer lattice by one equation at a time.
        # Euclidean column operations are unimodular.
        V=[bits(1<<j,7) for j in range(7)]
        for s in sorted(rows):
            def dot(v):
                return sum(t for i,t in enumerate(v) if s>>i&1)
            if not any(map(dot,V)):
                continue
            for j in range(1,len(V)):
                while dot(V[j]):
                    q=dot(V[0])//dot(V[j])
                    V[0],V[j]=V[j],tuple(a-q*b for a,b in zip(V[0],V[j]))
            assert dot(V.pop(0))
        span={0}
        for v in V:
            span|={a^parity(v) for a in span}
        assert len(span)==2**(7-rank([bits(s,7) for s in rows]))
        assert all((s&v).bit_count()%2==0 for s in rows for v in span)
        return span

    stats=Counter()
    variants=Counter()
    for k in (8,10,12):
        fibre=defaultdict(set)
        good=set()
        for rows in combinations_with_replacement(sorted(bases),k):
            w=tuple(map(sum,zip(*(pts[v] for v in rows))))
            ex=[i for i,t in enumerate(w) if min(t,k-t)>3]
            if len(ex)!=4:
                continue
            S=set(rows)
            ok=rank([(1,)+pts[v] for v in S])==len(S)
            for i in range(7):
                if w[i] in (0,k):
                    continue
                y=tuple(map(sum,zip(*(pts[v] for v in rows if v>>i&1))))
                fibre[w,i].add(y)
                if ok:
                    good.add((w,i,y))
        for (w,i),ys in fibre.items():
            parities={parity(y) for y in ys}
            for y in ys:
                z=tuple(a-b for a,b in zip(w,y))
                eq=tight(w[i],y)|tight(k-w[i],z)|{1<<i}
                J=kernel(eq)
                if {parity(y)^p for p in parities}&J=={0}:
                    key=len(ys)==1,len(J).bit_length()-1
                    if min(w[i],k-w[i])>3:
                        stats[key]+=1
                    else:
                        def eligible(m,x):
                            need=sum(min(t,m-t)>3 or (min(t,m-t)==3 and
                                     any(d>>j&1 for d in J)) for j,t in enumerate(x))
                            return k-m<=7 and need<=3
                        if not (eligible(w[i],y) or eligible(k-w[i],z)):
                            continue
                        variants[key]+=1
                    assert (w,i,y) in good
    print('Split test by uniqueness and local dimension',sorted(stats.items()))
    print('Variant on low elements',sorted(variants.items()))


def quotient():
    # Coordinates (P0,P1,F). Each binary set is a union of cosets of
    # its own kernel. Check the projection and avoidance arguments.
    stats=Counter()
    for f in range(3):
        for a,b in product(range(4-f),repeat=2):
            def choices(n):
                vals=list(product(range(1,2**f),range(2**n)))
                for mask in range(1<<len(vals)):
                    yield {(0,0)}|{v for i,v in enumerate(vals) if mask>>i&1}
            for X,Y in product(choices(b),choices(a)):
                B0={(x,y,z) for z,y in X for x in range(1<<a)}
                B1={(x,y,z) for z,x in Y for y in range(1<<b)}
                if len(B0&B1)!=1:
                    continue
                A0={z for x,y,z in B0}
                A1={z for x,y,z in B1}
                assert A0&A1=={0}
                for B,A in [(B0,A0),(B1,A1)]:
                    for z in range(1<<f):
                        if z not in A:
                            assert not any(t==z for x,y,t in B)
                stats[f]+=1
    print('Binary quotient tests by dimension',sorted(stats.items()))



def split_example():
    n=7
    V=[sum(1<<i for i in S) for S in combinations(range(n),3)]
    A=[v for v in V if v not in (19,28,41,70)]
    B=[v for v in V if all((v&m).bit_count()==1 for m in (5,10,112))]
    sbo(n,A,1)
    sbo(n,B,1)
    bases=set(A)&set(B)
    e,p,q=16,32,64
    relative(bases)
    quotient()
    split_tests(A,B,bases)
    parts=[[v for v in bases if v&bit] for bit in (e,p,q)]
    assert sorted(parts[0])==[22,25]
    assert set(parts[1])=={35,38,44} and set(parts[2])=={67,73,76}
    for l in range(6,101):
        w=(4,l-2,l-2,4,l,1,1)
        splits=set()
        for t in range(l+1):
            y=(t,l-t,l-t,t,l,0,0)
            for u,v in product(*parts[1:]):
                if tuple(i+j+k for i,j,k in zip(y,bits(u,n),bits(v,n)))==w:
                    splits.add(t)
        assert splits=={3}
        support=[25,22,35,76]
        assert set(support)<=bases
        assert rank([(1,)+bits(v,n) for v in support])==4
        assert tuple(map(sum,zip(*(bits(v,n) for v in
                                    [25]*3+[22]*(l-3)+[35,76]))))==w
        # Endpoint mixtures in twice-residual coordinates.
        for twice_t,masks in [(5,[35,44,73,73]),(7,[38,38,67,76])]:
            yy=(twice_t,2*l-twice_t,2*l-twice_t,twice_t,2*l,0,0)
            assert set(masks)<=bases
            assert tuple(2*u-v for u,v in zip(w,yy))==tuple(
                map(sum,zip(*(bits(v,n) for v in masks))))
    print('Split family degrees 8..102, endpoints 5/2 and 7/2, unique integer 3')


if __name__=='__main__':
    controls()
    rounding()
    charts()
    gate_examples()
    split_example()
