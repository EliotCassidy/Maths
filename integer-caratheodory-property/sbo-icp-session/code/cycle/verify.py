"""Finite checks for the two cycles. All arithmetic is exact."""
from collections import defaultdict
from math import prod
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "routing"))
from seed import A, B, star
from mlib import saturated

if not __debug__:
    raise RuntimeError("Enable assertions")


def cycles(t):
    assert t >= 8 and t % 2 == 0
    C = [0, 1, 7, 6, 5, 4, 2, 3]
    D = [0, 3, 6, 2, 1, 5, 4, 7]
    x = 4
    for _ in range((t-8)//2):
        for P in [C, D]:
            P[:] = [v+2 if v > x else v for v in P]
            i, j = P.index(x), P.index(x+3)
            assert abs(i-j) == 1
            added = [x+1, x+2] if P is C else [x+2, x+1]
            P[max(i, j):max(i, j)] = added if i < j else added[::-1]
        x += 1
    return C, D


def graph(t):
    # First t edges belong to C. D arcs here run in the combined direction.
    arcs, classes = [], []
    for side, P in enumerate(cycles(t)):
        assert sorted(P) == list(range(t))
        start = len(arcs)
        groups = [set(), set()]
        for i, j in zip(P, P[1:]+P[:1]):
            u, v = sorted([i, j])
            if side and (i, j) == (t-1, 0):
                u, v = v, u
            groups[(u, v) == (i, j)].add(len(arcs))
            arcs.append((u, v))
        for K in groups:
            assert len(K) >= 3
            assert any(sum(arcs[e][0] <= v < arcs[e][1] for e in K) >= 2
                       for v in range(t))
        assert set.union(*groups) == set(range(start, start+t))
        classes.append(groups)
    assert arcs[-1] == (t-1, 0) and all(u < v for u, v in arcs[:-1])
    gates = []
    for v in range(t):
        ins = [i for i, (_, w) in enumerate(arcs) if w == v]
        outs = [i for i, (w, _) in enumerate(arcs) if w == v]
        assert sorted([len(ins), len(outs)]) == [1, 3]
        if len(ins) == 1:
            labels = dict(zip(ins+outs, [1, 0, 2, 3]))
        else:
            labels = dict(zip(outs+ins, [0, 1, 2, 3]))
        gates.append(labels)
    return arcs, classes, gates


def states(t, arcs, side):
    """Enumerate all transfer subsets of a partner by block size changes."""
    out = defaultdict(list)
    for mask in range(1 << t):
        delta = [0]*t
        moves = set()
        for i in range(t):
            if mask >> i & 1:
                e = i+side*t
                moves.add(e)
                u, v = arcs[e]
                delta[u] += (1 if side else -1)
                delta[v] -= (1 if side else -1)
        out[tuple(delta)].append(moves)
    return out


def directed_paths(t, arcs):
    def extend(v, used):
        if v == t-1:
            yield frozenset(used | {2*t-1})
        else:
            for i, (u, w) in enumerate(arcs[:-1]):
                if u == v:
                    yield from extend(w, used | {i})
    return {frozenset(), *extend(0, set())}


def local_images(arcs, labels, v, t, active):
    # Directly replace a tail by a head in each selected seed base.
    out = []
    for side, F in enumerate([A, B]):
        remove, add = 0, 0
        for e, a in labels.items():
            if e in active and e // t == side:
                if arcs[e][side] == v:
                    remove |= 1 << a
                else:
                    add |= 1 << a
        out.append({(b ^ remove) | add for b in F if b & remove == remove and not b & add})
    return out[0] & out[1]


def diagrams():
    result = {}
    for flag in [False, True]:
        E, (M, N), _ = star(flag)
        for word in M & N:
            turn = [e for i, e in enumerate(E) if word >> i & 1 and e[0] != e[1]]
            assert len(turn) <= 1
            key = turn[0] if turn else None
            result.setdefault(key, set()).add(word & 511)
    return result


def compare(t):
    arcs, classes, gates = graph(t)
    S, T = [states(t, arcs, side) for side in range(2)]
    D = diagrams()
    paths = directed_paths(t, arcs)
    assert set.union(set(), *paths) == set(range(2*t))
    common = set(S) & set(T)
    seen, witness = set(), []
    count = 0
    for delta in sorted(common):
        assert len(S[delta]) == len(T[delta]) == 1
        moves = S[delta][0] | T[delta][0]
        assert all(not K <= moves for groups in classes for K in groups)
        assert frozenset(moves) in paths
        seen.add(frozenset(moves))
        W = []
        for v in range(t):
            labels = gates[v]
            raw = local_images(arcs, labels, v, t, moves)
            I = [e for e in labels if e in moves and arcs[e][1] == v]
            O = [e for e in labels if e in moves and arcs[e][0] == v]
            assert len(I) == len(O) <= 1
            tag = (labels[O[0]], labels[I[0]]) if I else None
            extra = sum(1 << labels[e] for e in I+O if arcs[e][e//t] != v)
            assert raw and raw == {x | extra for x in D[tag]}
            assert all(x.bit_count() == 4+delta[v] for x in raw)
            W.append(raw)
        count += prod(map(len, W))
        if t == 8:
            witness.append(sum(min(F) << (9*i) for i, F in enumerate(W)))
    assert paths == seen
    print('blocks', t, 'states', len(common), 'bases', count)
    if t == 8:
        # Add one-block changes at baseline, then extend by transfer columns.
        baseline = min(A & B)
        start = sum(baseline << (9*i) for i in range(t))
        cols = [start]
        for i in range(t):
            for v in sorted(A & B):
                w = start ^ ((baseline ^ v) << (9*i))
                if (v ^ baseline).bit_count() == 2 and saturated(cols+[w], 9*t)[0]:
                    cols.append(w)
        assert len(cols) == 8*t+1
        for w in witness:
            if saturated(cols+[w], 9*t)[0]:
                cols.append(w)
        assert len(cols) == 9*t and saturated(cols, 9*t) == (True, 1)
        print('interior support', len(cols), 'index 1')
        print('masks', *cols)


if __name__ == "__main__":
    for n in (8, 10, 12, 14):
        compare(n)
