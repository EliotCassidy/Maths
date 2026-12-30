"""Audit first-arrival selection against direct enumeration on four vertices."""
from itertools import product, permutations, combinations

if not __debug__:
    raise RuntimeError("Enable assertions")

V = 15
arcs = [(1<<i,1<<j) for i in range(4) for j in range(4) if i != j]
cuts = {X:sum(1<<j for j,(a,b) in enumerate(arcs) if a & X == 0 and b & X)
        for X in range(1,16)}


def witnesses(r):
    # Enumerate sets by exact incoming degrees, test transitive closure,
    # rank by membership in the decision tree (unit masses).
    options = [[1<<i for i,(_,head) in enumerate(arcs) if head == v]
               for v in (1,2,4,8) if not v&r]
    choices = []
    for row in product(*options):
        w = sum(row)
        u = r
        for _ in range(3):
            for i,(a,b) in enumerate(arcs):
                if a&u and w>>i&1:
                    u |= b
        if u != V:
            continue
        tests = []
        u = r
        tested = set()
        while u != V:
            i,a,b = next((i,a,b) for i,(a,b) in enumerate(arcs)
                         if a&u and not b&u and i not in tested)
            tested.add(i)
            tests.append((w>>i)&1)
            if tests[-1]:
                u |= b
        choices.append((tests,w))
    return [w for tests,w in sorted(choices,reverse=True)]


def feasible(cap,r,s):
    return all((cap & cut).bit_count() >= int(not X&r)+int(not X&s)
               for X,cut in cuts.items())


def greedy(cap,r,s):
    if not feasible(cap,r,s):
        return None
    used = 0
    for label in range(2):
        while r != V:
            # Previously rejected arcs may be retested. A tight cut
            # ruling one out should persist along the rest of the path.
            for i,(a,b) in enumerate(arcs):
                if cap>>i&1 and r&a and not r&b and feasible(cap^(1<<i), r|b,s):
                    cap ^= 1<<i
                    used |= 1<<i
                    r |= b
                    break
            else:
                raise AssertionError("stuck")
        if label == 0:
            first = used
            used,r,s = 0,s,V
    return first,used


def forests():
    roots = range(1,16)
    W = {r:witnesses(r) for r in roots}
    assert [len(W[1]),len(W[3]),len(W[7]),len(W[V])] == [16,8,3,1]
    count = ok = 0
    for r,s in product(roots,repeat=2):
        # For each binary capacity, find the lex-best disjoint pair
        # by literal enumeration, before calling the growth procedure.
        best = [None]*4096
        for x,y in product(W[r], W[s]):
            if x&y:
                continue
            unused = 4095^(x|y)
            t = unused
            while True:
                cap = t|x|y
                if best[cap] is None:
                    best[cap] = x,y
                if not t:
                    break
                t = (t-1)&unused
        for cap,pair in enumerate(best):
            assert greedy(cap,r,s) == pair, (cap,r,s,pair)
            count += 1
            ok += pair is not None
    print("ordered forest labels and capacities",count,"feasible",ok)


def vamos():
    # Four legs, all unions of two legs forbidden except the last pair.
    legs = [{i,i+1} for i in range(0,8,2)]
    bad = [x|y for x,y in combinations(legs,2)][:-1]
    bases = {frozenset(b) for b in combinations(range(8),4) if set(b) not in bad}
    assert len(bases) == 65
    def strong(x,y):
        a = tuple(x-y)
        for b in permutations(y-x):
            for mask in range(1<<len(a)):
                p = {v for i,v in enumerate(a) if mask>>i&1}
                q = {v for i,v in enumerate(b) if mask>>i&1}
                if x-p|q not in bases or y-q|p not in bases:
                    break
            else:
                return True
        return False
    assert all(strong(x,y) for x,y in combinations(bases,2))
    print("Vamos strong orderings verified for all 2080 distinct unordered basis pairs")


if __name__ == "__main__":
    vamos()
    forests()
