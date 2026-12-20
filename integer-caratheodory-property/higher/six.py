"""Finite cube checks used in the minimum-support proof. Python 3.10+."""
from itertools import combinations, permutations, product
from functools import lru_cache
from math import gcd

if not __debug__:
    raise RuntimeError("Run with assertions enabled")

@lru_cache(None)
def det(M):
    if not M:
        return 1
    return sum((-1)**i * t * det(tuple(r[:i]+r[i+1:] for r in M[1:]))
               for i,t in enumerate(M[0]) if t)

def circuit(V):
    """Primitive relation, sorted and signed. Empty if not a full circuit."""
    c = [(-1)**j * det(V[:j]+V[j+1:]) for j in range(len(V))]
    if 0 in c:
        return ()
    g = gcd(*c)
    return min(tuple(sorted(s*x//g for x in c)) for s in (-1,1))

def patterns(n):
    # First vertex zero, remaining vertices in a cube of dimension n-2.
    cube = [(1,)+x for x in product((0,1), repeat=n-2)]
    out = set()
    for others in combinations(cube[1:], n-1):
        c = circuit((cube[0],)+others)
        if c and c[-1]>=2:    # neither sign has only unit coefficients
            out.add(c)
    return sorted(out)

def dot(a,b):
    return sum(i*j for i,j in zip(a,b,strict=True))

def drawings(c):
    # Enumerate row bases up to coordinate permutation and complementation.
    options = [(0,)+r for r in product((0,1),repeat=5) if not dot(c,(0,)+r)]
    for B in combinations(options,4):
        V = tuple(zip((1,)*6,*B))
        if not det(V[1:]):
            continue
        assert circuit(V)==c
        odd = [i for i,t in enumerate(c) if t%2]
        h = tuple(sum(r[i] for i in odd)//2 for r in zip(*V))
        for x in product((0,1),repeat=4):
            u = (1,)+x
            v = tuple(i-j for i,j in zip(h,u,strict=True))
            if min(v)>=0 and max(v)<=1 and u<=v:
                yield V,u,v

def pulling_order(W):
    """Find a lexicographic cost excluding every nonunit basis from optimality."""
    bad = []
    for S in combinations(range(len(W)),5):
        d = det(tuple(W[i] for i in S))
        if abs(d)<=1:
            continue
        moves = []
        for j in range(len(W)):
            if j in S:
                continue
            # Add d^2 copies of W[j], subtract their coordinates in the basis.
            move = [0]*len(W)
            move[j] = d*d
            for i in S:
                move[i] = -d*det(tuple(W[j if t==i else t] for t in S))
            assert all(dot(move,r)==0 for r in zip(*W))
            moves.append(move)
        bad.append(moves)
    for order in permutations(range(len(W))):
        if all(any(next(a[i] for i in order if a[i])>0 for a in moves)
               for moves in bad):
            return order
    return None

def main():
    for n in range(3,6):
        assert not patterns(n)
    A = (-3,-2,1,1,1,2)
    B = (-3,-1,-1,1,2,2)
    C = (-2,-1,-1,1,1,2)
    assert patterns(6)==[A,B,C]
    for c in (A,C,B):
        successes = exceptions = 0
        for V,u,v in drawings(c):
            W = tuple(sorted(set(V+(u,v))))
            if pulling_order(W) is not None:
                successes += 1
                continue
            assert c==B and len(W)==7
            # A tied replacement keeps u and v. No such subset has type B.
            for S in combinations(W,6):
                if u in S and v in S:
                    assert circuit(S)!=B
            exceptions += 1
        print(c, "lexicographic certificates",successes,"type reductions",exceptions)
    print("All checks passed.")

if __name__=="__main__":
    main()
