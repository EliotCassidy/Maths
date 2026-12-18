"""Parity patterns and intrinsic minimality on graphs.

After perfection testing, no vertex deletions or determinant tests.
Input: short graph6 strings. Example: python3 intrinsic.py 'Ilu]@_Wz_'
The listing is exponential. Run intrinsic_check.py for independent tests.
"""
from functools import reduce
from itertools import combinations
from operator import or_
import json
import sys

from conjK_lib import complement, g6_decode, is_perfect, maximal_cliques, stable_masks


def bits(x):
    while x:
        b = x & -x
        yield b.bit_length()-1
        x ^= b


def bitsets(indices):
    return sum(1 << i for i in indices)


def circuits(rows, limit):
    """Minimal nonempty XOR dependencies with half-total odd.

    rows consists of (clique index, trace). Append a closing row to
    independent prefixes. Maintain the span, including the empty sum.
    """
    lookup = {}
    for i, t in rows:
        lookup.setdefault(t, []).append(i)

    def visit(prefix, start, span, total, parity):
        if len(prefix) >= 2 and parity ^ (total.bit_count()//2 % 2):
            for i in lookup.get(total, ()):
                if i > prefix[-1]:
                    yield prefix + (i,)
        if len(prefix)+1 >= limit:
            return
        for j in range(start, len(rows)-1):
            i, t = rows[j]
            if t not in span:
                yield from visit(prefix+(i,), j+1, span | {s ^ t for s in span},
                                 total ^ t, parity ^ (t.bit_count()//2 % 2))
    yield from visit((), 0, {0}, 0, 0)


class Tests:
    def __init__(self, n, a):
        self.n = n
        self.V = (1 << n)-1
        self.Q = sorted(maximal_cliques(n, a))
        self.S = stable_masks(n, a)
        self.at = [bitsets(i for i, s in enumerate(self.S) if s >> j & 1)
                   for j in range(n)]
        self.hit = [reduce(or_, (self.at[j] for j in bits(q)), 0) for q in self.Q]

    def evaluate(self, c, indices):
        """Return the forced set and one forcing clique per vertex, or None."""
        family = (1 << len(self.S))-1
        for i in indices:
            family &= self.hit[i]
        if not family:
            return None
        # The odd subclique K-c of a selected K tests occurrence of c.
        tests = []
        for v in bits(c):
            w = next(i for i in indices if self.Q[i] >> v & 1)
            tests.append((self.Q[w] ^ (1 << v), family & self.at[v]))
        for i, q in enumerate(self.Q):
            if (q & c).bit_count() % 2:
                tests.append((q, family & ~self.hit[i]))
        forced = {}
        for q, avoid in tests:
            if not avoid:
                return None
            first = (avoid & -avoid).bit_length()-1
            for v in bits(self.S[first]):
                if v not in forced and not (avoid & ~self.at[v]):
                    forced[v] = q
        return bitsets(forced), forced

    def patterns(self):
        for size in range(3, self.n-2):
            for C in combinations(range(self.n), size):
                c = bitsets(C)
                rows = [(i, q & c) for i, q in enumerate(self.Q)
                        if (q & c) and (q & c).bit_count() % 2 == 0]
                if len(rows) < 3:
                    continue
                for indices in circuits(rows, size):
                    if reduce(or_, (self.Q[i] for i in indices), 0) & c != c:
                        continue
                    result = self.evaluate(c, indices)
                    if result is not None:
                        yield c, tuple(self.Q[i] for i in indices), *result

    def profile(self):
        # Intersection over the empty family is V. A separate count
        # distinguishes box-perfect inputs from minimal obstructions.
        essential = self.V
        count = 0
        example = None
        for c, R, forced, blockers in self.patterns():
            count += 1
            essential &= forced
            if example is None or forced != self.V and example['forced_all']:
                example = dict(marked=list(bits(c)), cliques=[list(bits(q)) for q in R],
                               forced_all=forced == self.V,
                               forcing_cliques={i: list(bits(q)) for i, q in blockers.items()})
        status = ('box-perfect' if not count else 'minimal' if essential == self.V
                  else 'nonminimal')
        return dict(status=status, patterns=count, example=example,
                    dispensable=list(bits(self.V ^ essential)))


def analyze(s):
    if not s or any(not 63 <= ord(c) <= 126 for c in s) or s[0] == '~':
        raise ValueError('Expected short graph6.')
    n = ord(s[0])-63
    if len(s) != 1+(n*(n-1)//2+5)//6:
        raise ValueError('Bad graph6 length.')
    n, a = g6_decode(s)
    if not is_perfect(n, a):
        def cycle(adj):
            if n < 5 or not n % 2 or any(x.bit_count() != 2 for x in adj):
                return False
            reached = 1
            while True:
                more = reduce(or_, (adj[v] for v in bits(reached)), reached)
                if more == reached:
                    return reached.bit_count() == n
                reached = more
        kind = ('odd hole' if cycle(a) else 'odd antihole' if cycle(complement(n, a))
                else 'contains a proper odd hole or antihole')
        return dict(status='nonminimal' if kind.startswith('contains') else 'minimal',
                    imperfect=kind)
    return Tests(n, a).profile()


if __name__ == '__main__':
    for s in sys.argv[1:]:
        print(json.dumps(dict(graph6=s, **analyze(s))))
