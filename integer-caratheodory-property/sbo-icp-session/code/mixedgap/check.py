"""Finite local audits of Theorem 21. Only integer arithmetic."""
from itertools import product, combinations, permutations

if not __debug__:
    raise RuntimeError("Enable assertions")


def switches():
    # c,z memberships in the two colors and the two violated rows.
    # Work in the three-switch cube. At 0 and 3 the violations have
    # slack zero. At 1,2 one has slack -1 and the other +1.
    counts = [0, 0, 0]
    for c, z in product(product(range(2), repeat=4), repeat=2):
        h, k, s, t = [b-a for a, b in zip(c, z)]
        if (s, t) == (1, 1):
            continue  # would violate both
        neutral = c[0] == c[1] or z[0] == z[1]
        # Labels 0,1,2 denote H,K,a possible new color.
        for top in product((0, "L"), range(3), range(3), (1, "L")):
            states = [0, 'S', 'T', 1]
            for i, label in enumerate(top):
                a, b = [(0, 0), (-1, 1), (1, -1), (0, 0)][i]
                states.append('S' if s > a else 'T' if t > b else label)
            if all(isinstance(states[i], int) == (i.bit_count() % 2 == 0)
                   for i in range(8)):
                continue
            ok = True
            for i, j in combinations(range(8), 2):
                if states[i] == states[j]:
                    continue
                dist = (i ^ j).bit_count()
                if type(states[i]) == type(states[j]) and dist == 1:
                    ok = False
                if type(states[i]) == type(states[j]) == int and dist == 2:
                    for a, b in ((i, j), (j, i)):
                        delta = (b & 3).bit_count() - (a & 3).bit_count()
                        axis = (b >> 2) - (a >> 2)
                        if states[a] == 0 and delta + h*axis != 2:
                            ok = False
                        if states[a] == 1 and -delta + k*axis != 2:
                            ok = False
            if not ok:
                continue
            # The fixed V_0 proof requires no minimum-d assumption.
            assert not (c[2:] == (1, 1) and z[2:] != (1, 1) and h == 0)
            if states[5:7] == ['S', 'T']:
                assert states[4] == 0 and states[7] == 1
                if h > 0 or (h == 0 and k > 0):
                    continue
                assert h+k <= 0
                counts[0] += 1
            elif isinstance(states[4], int) or isinstance(states[7], int):
                assert not neutral
                assert (h, k) == ((-1, 1) if states[4] == 0 else (1, -1))
                counts[1] += 1
            elif neutral:
                assert (h, k) == (1, 1) and 2 in states[5:7]
                assert sorted((s, t)) == [-1, 1]
                counts[2] += 1
    assert min(counts) > 0, counts
    print("translated cube cases reached", len(counts))


def cover():
    # A full pair of disjoint bases at distance d. Limit the improving
    # graph to their paired switches, hence test all possible covers
    # of those edges. Add a common and an unused point for boundary swaps.
    total = 0
    for d in range(5):
        a = set(range(d)) | {2*d}
        b = set(range(d, 2*d)) | {2*d}
        E = set(range(2*d+2))
        for row in product((False, True), repeat=len(E)):
            H = {i for i in E if row[i]}
            up = [i for i in range(d) if i not in H and i+d in H]
            for choice in product((0, d), repeat=len(up)):
                C = {i+j for i, j in zip(up, choice)}
                for c, z in product(b, E-b):
                    y = b ^ {c, z}
                    assert len(y & H)-len(a & H) <= 1+len(C & (y ^ a))
                    total += 1
    print("one-switch cover tests", total)


def budgets():
    outcomes = set()
    for j, i, o in product(range(4), repeat=3):
        q = j + max(i-1, 0) + max(o-1, 0)
        if q < 2 and j+i+o >= 2:
            if not q:
                assert (j, i, o) == (0, 1, 1)
            else:
                assert 4 <= j+i+o+2 <= 5
            outcomes.add((j, i, o))
    print("neutral budgets including parity", len(outcomes))
    # (7) is affine on [0,1/2]. Strict feasibility requires a
    # positive value at an endpoint. Check the threshold 1/3 too.
    viable = set()
    for extra, m in product(range(7), range(2, 10)):
        def diff(n, s):
            return 2*(n-s) - (extra*(n-s) + 2*(n-2*s) + 2*(m-2)*(n-s))
        if max(diff(1, 0), diff(2, 1)) > 0:
            viable.add((extra, m))
            if extra:
                assert max(diff(1, 0), diff(3, 1)) <= 0
    assert viable == {(0, 2), (1, 2)}
    print("height increase and reversals", sorted(viable))


def balanced(b):
    # Minimal obstruction to SBO if every balanced choice keeps height b.
    # Paired transversals, with even endpoints on the S side.
    V, U = 2*b, 2*b+1
    E = set(range(U+1))
    S = set(range(0, V, 2)) | {V}
    T = set(range(1, V, 2)) | {V}
    rank = b+1
    rows = [(S, b//2+1), (T, b//2+1)]
    transversals = [{2*i+x for i, x in enumerate(p)}
                    for p in product(range(2), repeat=rank)]
    choices = [D for D in transversals if V in D and len(S & D) == b//2+1]
    rows.extend((E-D, b) for D in choices)
    assert all(a+c >= rank+len(J & L) for (J, a), (L, c) in combinations(rows, 2))
    assert all(2*a >= len(J) for J, a in rows)
    bases = {frozenset(D) for D in transversals if all(len(D & J) <= a for J, a in rows)}
    assert all(frozenset(D) in bases for D in choices)
    assert not any(frozenset(E-D) in bases for D in bases)
    print("IDP exclusion b", b, "balanced", len(choices), "transversal bases", len(bases))


def pattern():
    # Check the final capacity/size formulas by enumerating the four
    # row incidences at F,G. No claim that these lists cause failure.
    for b in (4, 6, 8, 10):
        V, U, F, G = range(2*b, 2*b+4)
        E = set(range(G+1))
        A = set(range(b))
        B = set(range(b, 2*b))
        v = A | {V, F}
        w = v ^ {0, b, b//2, b+b//2}
        H, K = B | {U, F}, E-w
        assert 2*(b+1)-(b+2)-len(H & K) == 1
        passed = 0
        for sf, sg, tf, tg in product(range(2), repeat=4):
            S = set(range(b//2)) | set(range(b+b//2, 2*b)) | {V}
            T = (A | B)-S | {V}
            for J, f, g in ((S, sf, sg), (T, tf, tg)):
                if f:
                    J.add(F)
                if g:
                    J.add(G)
                assert len(J & v) == len(J & w) == b//2+1+f
            rows = [(S, len(S & v)), (T, len(T & v)), (H, b+1), (K, b+1)]
            if all(a+c >= b+2+len(J & L) for (J, a), (L, c) in combinations(rows, 2)):
                assert b+1+len(S & v)-(b+2)-len(S & K) == sf-sg
                assert b+1+len(T & v)-(b+2)-len(T & K) == tf-tg
                assert sg <= sf and tg <= tf
                assert all(min(b+2-a, len(J)-a) >= b//2 for J, a in rows[:2])
                passed += 1
        assert passed == 7
        print("pattern b", b, "compatible incidences", passed)


def finale():
    # For b=4 check all possible extra edges including the case
    # where F and G have the same membership. Count matchings directly.
    b = 4
    masks = [1, 1, 2, 2]
    graph_count = 0
    for f, g in product((1, 2, 3), (0, 1, 2)):
        if g & ~f:
            continue
        extra = [(b, i) for i in range(b) if f == 3-masks[i]]
        extra += [(i, b) for i in range(b) if g == masks[i]]
        for choices in product((0, 1), repeat=len(extra)):
            edges = {e for e, take in zip(extra, choices) if take}
            C = {b} | {j for i, j in edges if i == b}
            assert all((i in C) == (j in C) for i, j in edges if j != b)
            assert not any(i in C for i, j in edges if j == b)
            edges.update((i, i) for i in range(b+1))
            for active in product((0, 1), repeat=b):
                D = [i for i in range(b) if active[i]]+[b]
                assert sum(all(e in edges for e in zip(D, p))
                           for p in permutations(D)) == 1
            graph_count += 1
    print("fundamental graphs b 4", graph_count)
    # When both counts decrease, enumerate every potential row tight
    # at a double that could forbid its translate. Require compatibility
    # with S,T only. The families for distinct j must be disjoint.
    V, U, F, G = range(8, 12)
    S, T = {0, 1, 6, 7, V, F}, {2, 3, 4, 5, V, F}
    seen = set()
    for j in (0, 1):
        D = {0, 1, 2, 3, V, F} ^ {2, 6, j, j+4}
        options = set()
        for mask in range(1 << 10):
            L = {i for i in range(10) if mask >> i & 1} | {G}
            a = len(L & D)
            if a+4 >= 6+max(len(L & S), len(L & T)):
                assert L & set(range(8)) == D & set(range(8))
                options.add(frozenset(L))
        assert options and not options & seen
        seen |= options
    print("separate prime violations b 4", len(seen))
    # Endpoint tests on the affine bounds of section 7.1.
    for b in range(4, 42, 2):
        for n, s in [(3, 1), (2, 1)]:
            assert 2*n+4*(n-s) <= 2*b*(n-s)
            assert b*n+4*(n-2*s) <= 2*b*(n-s)


if __name__ == "__main__":
    switches()
    cover()
    budgets()
    for width in (4, 6, 8):
        balanced(width)
    pattern()
    finale()
