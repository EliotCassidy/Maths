"""Cross-check the ray filter using actual coefficients and exact fractions."""
from fractions import Fraction
from itertools import product
import check


def direct(T, U, N, M, h):
    if len(T+U) != 3:
        return True
    D = [check.direction(s) for s in T+U]
    for j, s in enumerate(N):
        # Solve D v = n by Gaussian elimination.
        rows = [list(map(Fraction, r)) for r in zip(*D, check.direction(s))]
        for i in range(3):
            p = next(k for k in range(i, 3) if rows[k][i])
            rows[i], rows[p] = rows[p], rows[i]
            rows[i] = [x/rows[i][i] for x in rows[i]]
            for k in range(3):
                if i != k:
                    rows[k] = [x-rows[k][i]*y for x, y in zip(rows[k], rows[i])]
        # One pair of coefficients per occupied cell, plus the added side.
        lines = [(0, Fraction(1))]
        for i, row in enumerate(rows):
            v = row[-1]
            lines.append((h, v))
            if i >= len(T):
                lines.append((3-h, -v))
            else:
                for k, group in enumerate(M):
                    if group[i]:
                        lines.append((3-h, -v-(j == k)))
        end = min(-x/y for x, y in lines if y < 0)
        weights = [x+end*y for x, y in lines]
        assert end > 0 and min(weights) == 0
        if max(weights) >= 3:
            return False
    return True


def margins():
    count = 0
    for m in range(1, 7):
        lists = [t for n in (1, 2, 3) for t in product(range(1, m+1), repeat=n)
                 if sum(t) == m]
        for a, b in product(lists, repeat=2):
            cells = set()

            def fill(k, row, col, prefix):
                if k == len(a)*len(b):
                    if not any(row+col):
                        cells.add(prefix)
                    return
                i, j = divmod(k, len(a))
                for v in range(min(row[i], col[j])+1):
                    rr, cc = row.copy(), col.copy()
                    rr[i] -= v
                    cc[j] -= v
                    fill(k+1, rr, cc, prefix+(v,))

            fill(0, list(b), list(a), ())
            assert cells == {sum(M, ()) for M in check.tables(a, b)}
            count += 1
    print("margin pairs", count)


if __name__ == '__main__':
    assert __debug__
    margins()
    mode = ('free', 1)
    live = {S: v for S in check.signatures(13, mode) if (v := check.initial(S))}
    check.descend(live, check.graph(live), False)
    counts = [0, 0]
    for S, selections in check.graph(live).items():
        for T, U, candidates in selections:
            for Q, N in candidates:
                if not live[S] & live[Q]:
                    continue
                for M in check.tables(tuple(s[0] for s in T), tuple(s[1] for s in N)):
                    for args in ((T, U, N, M, 1), (N, U, T, tuple(zip(*M)), 2)):
                        value = direct(*args)
                        assert value == check.safe(*args)
                        counts[value] += 1
    assert min(counts) > 0
    print("free mass 13, ray tests rejected", counts[0], "retained", counts[1])
