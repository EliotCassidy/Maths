"""Necessary profiles for a degree-twelve failure with eight vertices of rank seven."""
from collections import Counter
from pathlib import Path
from subprocess import run
import sys
from tempfile import TemporaryDirectory

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "eleven"))
from eight import HERE, compatible, dot, moves, options, pair_filter, patterns, profiles, rank, signs


def best(states, moves_for):
    """Maximize mixed coordinates, then minimize descending multiplicities."""
    out, ties = {}, {}
    for key, X in states.items():
        c, m = key
        old = tuple(t-1 for t in m)
        keep = []
        for G in moves_for[key]:
            new = tuple(sum((t-1)*r[j] for r, t in G) for j in range(8))
            assert sum(new) == 4
            delta = [int(0 < dot(new, x) < 4)-int(0 < dot(old, x) < 4) for x in X]
            if min(delta) < 0:
                continue
            sizes = sorted([t for r, t in G for _ in range(sum(r))], reverse=True)
            if sizes < sorted(m, reverse=True):
                X = ()
                break
            X = tuple(x for x, u in zip(X, delta) if not u)
            if rank(X) < 6:
                break
            if sizes == sorted(m, reverse=True):
                keep.append(G)
        if rank(X) == 6:
            out[key] = X
            ties[key] = keep
    return out, ties


def main():
    with TemporaryDirectory() as tmp:
        exe = Path(tmp)/"compatibility"
        run(["c++", "-std=c++17", "-O3", HERE/"compatibility.cpp", "-o", exe], check=True)
        states, moves_for = {}, {}
        n = count = 0
        for c, X in patterns():
            n += 1
            opts = list(options(c, 4))
            for m in profiles(c, 4):
                count += 1
                L = moves(m, opts)
                if L is not None:
                    states[c, m] = X
                    moves_for[c, m] = L
        print("relations, profiles, after direct reductions", n, count, len(states), flush=True)
        states = compatible(exe, states, moves_for)
        allowed = set().union(*(signs(c, m) for c, m in states))
        filtered = False
        while True:
            candidates, ties = best(states, moves_for)
            print("maximizer candidates", len(candidates), flush=True)
            refined = compatible(exe, candidates, ties)
            if refined == states:
                if filtered:
                    break
                refined = pair_filter(states, allowed)
                filtered = True
            states = refined
        print("Remaining profiles by multiplicities")
        for m, n in sorted(Counter(tuple(sorted(m)) for c, m in states).items()):
            print(m, n)
        if "--profiles" in sys.argv:
            for key, X in states.items():
                print(key, "possible rows:", " ".join("".join(map(str, x)) for x in X))


if __name__ == "__main__":
    main()
