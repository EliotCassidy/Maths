"""Exact local checks for Theorem 29. No optimization or numerical oracle."""
from collections import Counter
from itertools import combinations, permutations, product
import subprocess
import sys


def sets(E, k):
    return [frozenset(t) for t in combinations(sorted(E), k)]


def row(s):
    return frozenset(int(c, 16) for c in s)


def cap(R):
    return 3 if len(R) == 4 else 4


def slack(R, X):
    return cap(R) - len(X & R)


def fits(X, group):
    return all(slack(R, X) >= 0 for R in group)


def compatible(G, H):
    return all(cap(R) + cap(S) >= 5 + len(R & S) for R in G for S in H)


def groups(E):
    for k in (4, 5, 6):
        for R in sets(E, k):
            yield (R,)
            if k == 4:
                for marks in sets(E - R, 2):
                    yield R, R | marks


V = row("01234")
src = row("012")
dst = row("567")


def switched(*indices):
    return (V - set(indices)) | {i+5 for i in indices}


def witnesses(n, all_groups):
    """Allow every eligible row as witness. Try all label partitions."""
    counts = Counter()
    for B in all_groups:
        if not fits(V, B):
            continue
        eligible = {R for R in B if 3 + slack(R, V) + 2 > n-5-(len(R) != 5)}
        # A violated row in a different group forces loss on every tight B row.
        if any(slack(R, V) == 0 and (not src <= R or dst & R) for R in B):
            continue
        support = [{R for R in eligible if i in R and i+5 not in R} for i in range(3)]
        for labels in ("012", "001", "010", "011"):
            if not all(support[i] & support[j] for i, j in combinations(range(3), 2)
                       if labels[i] != labels[j]):
                continue
            common = set.intersection(*support)
            if common:
                for K in common:
                    d = slack(K, V)+2
                    if d == 2:
                        assert n == 10 and len(K) != 5
                        counts["tight"] += 1
                    else:
                        assert d == 3 and len(K) == n-5
                        assert K == src | (set(range(n)) - V - dst)
                        counts["common3"] += 1
            else:
                C, H = B
                assert len(C & src) == 2 and H & V == src
                assert len(H & dst) == 1 and not C & dst
                assert slack(C, V) == slack(H, V) == 1
                assert labels != "012"
                counts["opposite"] += 1
    print(n, "eligible supports", sorted(counts.items()))


def forced(n, all_groups):
    # Reconstruct each label from the forbidden single, double and triple.
    labels = []
    for i in (0, 1):
        possible = {G for G in all_groups if fits(V, G) and all(
            not fits(X, G) for X in (switched(i), switched(i, 3), switched(i, 2, 3)))}
        assert len(possible) == 2  # two orientations before naming i and k
        possible = {G for G in possible if any(
            slack(R, switched(i)) < 0 and (3 not in R if i == 0 else 8 in R)
            for R in G)}
        assert len(possible) == 1
        labels.append(possible.pop())
    I, L = labels
    assert I == (row("1245"), row("124578"))
    assert L == (row("0468"), row("023468"))
    # Reconstruct A from the three gains, the partial switch and the extra.
    K = src | (set(range(n)) - V - dst)
    cases = []
    for A in all_groups:
        if len(A) != 2 or not all(compatible(A, G) for G in (I, L, (K,))):
            continue
        for J, mate in permutations(A):
            if n == 10 and len(J) == 6:
                continue
            if slack(J, V) != 3 or J & src or not dst <= J:
                continue
            if slack(J, switched(3)) != 3:
                continue
            changes = [slack(mate, switched(i))-slack(mate, V) for i in range(4)]
            if changes == [-1, -1, 0, 1]:
                cases.append((J, A))
    assert Counter(len(J) for J, A in cases) == ({4: 1} if n == 10 else {4: 2, 6: 2})
    for J, A in cases:
        if 9 in J:  # representatives under interchanging 9 and the eleventh point
            obstruction(n, (A, I, L, (K,)), all_groups, len(J))


def minor_test():
    # Assume only the two bases and six nonbases. Leave all other sets free.
    X, Y = row("1369"), row("0458")
    forbidden = set(map(row, "1458 3569 0145 0348 0468 0189".split()))
    assert X not in forbidden and Y not in forbidden
    for perm in permutations(Y):
        sigma = dict(zip(sorted(X), perm))
        for a in sets(X, 1) + sets(X, 2):
            b = {sigma[i] for i in a}
            if ((X-a) | b) in forbidden or ((Y-b) | a) in forbidden:
                break
        else:
            raise AssertionError(perm)
    print("rank-four minor: 2 bases, 6 nonbases, 0 surviving permutations")
    return forbidden


def obstruction(n, Gs, all_groups, size):
    assert all(compatible(G, H) for G, H in combinations(Gs, 2))
    E = set(range(n))
    family = [X for X in sets(E, 5) if all(fits(X, G) for G in Gs)]
    X, Y = row("12369"), row("02458")
    assert X in family and Y in family
    assert all((Z | {2}) not in family for Z in minor_nonbases)
    for Z, G in zip((X, Y), Gs):
        assert min(slack(R, Z) for R in G) == 0
        assert all(fits(Z, T) for T in all_groups if compatible(G, T))

    def valid(a, b):
        return (X-set(a)) | set(b) in family and (Y-set(b)) | set(a) in family

    left = sorted(X-Y)
    assert [sorted(j for j in Y-X if valid([i], [j])) for i in left] == [
        [4], [0, 4, 8], [0, 4, 8], [0, 4, 5, 8]]
    hist = Counter()
    for perm in permutations(Y-X):
        pairs = list(zip(left, perm))
        for k in range(1, 5):
            if any(not valid(*zip(*p)) for p in combinations(pairs, k)):
                hist[k] += 1
                break
    assert hist == {1: 22, 2: 2}
    # Independent C++ check, including basis exchange and all basis pairs.
    data = [n, len(family)] + [sum(1 << i for i in Z) for Z in family]
    ans = subprocess.run([sys.argv[1]], input=" ".join(map(str, data))+"\n",
                         text=True, check=True, capture_output=True, timeout=30)
    stats = ans.stdout.split()
    assert stats[4:8] == ["matroid", "1", "SBO", "0"]
    assert int(stats[9]) == len(family)*(len(family)-1)//2 and stats[-1] == "8"
    print("J size", size, "first failure", sorted(hist.items()), ans.stdout.strip())


def mixed(all_groups):
    # In §5 normalize h=3, j=2, ell=8, t=9 and u=10.
    J = row("356789")
    Z = row("2456a")  # h -> u, 0 -> 5, 1 -> 6
    As = [G for G in all_groups if len(G) == 2 and G[1] == J and slack(G[0], Z) >= 3]
    assert As == [(row("3789"), J)]
    Fs = [G for G in all_groups if fits(V, G) and not fits(switched(2), G)
          and not fits(V - {2} | {9}, G)]
    assert Fs and all(G[-1] == row("013479") for G in Fs)
    assert not any(compatible(A, F) for A, F in product(As, Fs))
    print("opposite final A groups", len(As), "F groups", len(Fs), "compatible pairs 0")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    minor_nonbases = minor_test()
    for n in (10, 11):
        choices = list(groups(set(range(n))))
        witnesses(n, choices)
        forced(n, choices)
        if n == 11:
            mixed(choices)
