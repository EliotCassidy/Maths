"""Additional triple tests on the rank-seven maximizer list in eight.txt."""
from ast import literal_eval
from pathlib import Path
from subprocess import run
from tempfile import TemporaryDirectory

from eight import (HERE, block_vectors, compatible, dot, extensions, independent_use,
                   insert, maximizers, patterns, possible, profiles, second_pair, signs)


def triple_filter(states, allowed):
    """Test the smallest row lists. Stop on the first surviving extension."""
    out = {}
    tested = 0
    for (c, m), X in states.items():
        out[c, m] = X
        if len(X) > 8:
            continue
        for r in block_vectors(c):
            if sum(r) != 3 or min(r) >= 0:
                continue
            h = (3, *(dot(x, r) for x in X))
            if not independent_use(X, m, h):
                continue
            tested += 1
            for L, rows in extensions(X, h):
                if possible(L, m, 8, allowed, 14):
                    Y = tuple(x for x in rows if insert(L, x) == L)
                    if second_pair(Y, m, allowed):
                        break
            else:
                del out[c, m]
                break
    print("triple tests, remaining states", tested, len(out), flush=True)
    return out


def main():
    states = {}
    for line in (HERE/"eight.txt").read_text().splitlines():
        if line.startswith("(("):
            key, rows = line.split(" possible rows: ")
            states[literal_eval(key)] = tuple(tuple(map(int, x)) for x in rows.split())
    assert len(states) == 82
    # General ties need not be maximizers. Use all initial profiles here.
    allowed = set().union(*(signs(c, m) for c, X in patterns() for m in profiles(c)))
    assert all(signs(c, m) <= allowed for c, m in states)
    with TemporaryDirectory() as tmp:
        exe = Path(tmp)/"compatibility"
        run(["c++", "-std=c++17", "-O3", HERE/"compatibility.cpp", "-o", exe], check=True)
        states, ties = maximizers(states)
        best = triple_filter(states, allowed)
        best = compatible(exe, best, ties)
        print("remaining necessary patterns", len(best))
        for (c, m), X in best.items():
            print((c, m), "possible rows:", " ".join("".join(map(str, x)) for x in X))


if __name__ == "__main__":
    main()
