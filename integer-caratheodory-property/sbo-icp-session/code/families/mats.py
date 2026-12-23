"""Matroid generators (bases as bitmasks) for the families stress test.
transversal, gammoid (restriction of strict gammoid = contraction-dual of transversal), (generalised) partition,
laminar, dual, direct sum, truncation, restriction/contraction; strict SBO check via ./sbo (sbo.cpp)."""
import itertools, random, subprocess, os
HERE = os.path.dirname(os.path.abspath(__file__))
def popc(x): return bin(x).count('1')
def subsets_of_size(n, r):
    for S in itertools.combinations(range(n), r): yield sum(1 << e for e in S)
def match_ok(sets, S):
    """is there a matching of all sets into distinct elements of bitmask S? (sets: list of bitmasks)"""
    match = {}
    def aug(i, seen):
        m = sets[i] & S
        while m:
            e = (m & -m).bit_length() - 1; m &= m - 1
            if e in seen: continue
            seen.add(e)
            if e not in match or aug(match[e], seen): match[e] = i; return True
        return False
    return all(aug(i, set()) for i in range(len(sets)))
def transversal(sets, n):
    sets = [s for s in sets if s]
    if not sets: return [0]
    out = subprocess.run([os.path.join(HERE, 'trans')], input='%d %d\n%s\n' % (n, len(sets), ' '.join(map(str, sets))), capture_output=True, text=True).stdout.split()
    return sorted(map(int, out[2:]))
def transversal_py(sets, n):
    """bases of the transversal matroid presented by `sets` (bitmasks); rank = matching number"""
    sets = [s for s in sets if s]
    for r in range(len(sets), 0, -1):
        # rank r if some r-subset of the sets can be matched; bases = r-sets S matchable to r of the sets
        out = set()
        for S in subsets_of_size(n, r):
            # S is independent iff S can be matched into the family (Hall); test by matching elements -> sets
            if elem_match(S, sets): out.add(S)
        if out: return sorted(out)
    return [0]
def elem_match(S, sets):
    """can every element of S be matched to a distinct set containing it?"""
    els = [e for e in range(S.bit_length()) if S >> e & 1]
    match = {}
    def aug(e, seen):
        for i, s in enumerate(sets):
            if s >> e & 1 and i not in seen:
                seen.add(i)
                if i not in match or aug(match[i], seen): match[i] = e; return True
        return False
    return all(aug(e, set()) for e in els)
def dual(B, n): full = (1 << n) - 1; return sorted(full ^ b for b in B)
def rank_of(B, S): return max(popc(b & S) for b in B)
def restrict(B, n, E):
    """restriction to the element list E (relabelled 0..|E|-1)"""
    Em = sum(1 << e for e in E); r = rank_of(B, Em)
    out = set()
    for b in B:
        c = b & Em
        if popc(c) == r: out.add(relabel(c, E))
    return sorted(out)
def contract(B, n, C):
    """contract the element list C, relabel the rest"""
    Cm = sum(1 << e for e in C); rc = rank_of(B, Cm); rest = [e for e in range(n) if not Cm >> e & 1]
    return sorted({relabel(b & ~Cm, rest) for b in B if popc(b & Cm) == rc})
def relabel(c, E): return sum(1 << i for i, e in enumerate(E) if c >> e & 1)
def gammoid(rng, n, r, extra, dens):
    """random gammoid of rank <= r on n elements: strict gammoid on n+extra vertices (dual of a transversal matroid
    of rank n+extra-r' ), restricted to the first n vertices."""
    U = n + extra; rr = U - r   # transversal of rank rr on U, dual has rank r
    sets = [sum(1 << e for e in range(U) if rng.random() < dens) | (1 << rng.randrange(U)) for _ in range(rr)]
    T = transversal(sets, U)
    D = dual(T, U)
    return restrict(D, U, list(range(n)))
def partition(blocks, caps, n):
    """generalised partition matroid: |I cap block_i| <= cap_i; bases have size sum caps"""
    choices = [list(itertools.combinations(bl, c)) for bl, c in zip(blocks, caps)]
    out = []
    for pick in itertools.product(*choices):
        out.append(sum(1 << e for part in pick for e in part))
    return sorted(out)
def laminar(family, n):
    """family: list of (bitmask, cap), laminar; matroid of sets I with |I cap A| <= cap(A)."""
    best = -1; out = []
    for S in range(1 << n):
        if all(popc(S & A) <= c for A, c in family):
            k = popc(S)
            if k > best: best = k; out = [S]
            elif k == best: out.append(S)
    return sorted(out)
def random_laminar(rng, n, depth=3):
    """random laminar family on range(n) with capacities (top set gets a capacity too, making it a truncation)."""
    fam = []
    def split(elems, lev):
        if len(elems) <= 1 or lev > depth: return
        k = rng.randint(1, min(3, len(elems)))
        perm = elems[:]; rng.shuffle(perm)
        cuts = sorted(rng.sample(range(1, len(perm)), min(k, len(perm) - 1))) if len(perm) > 1 else []
        parts = []; prev = 0
        for c in cuts + [len(perm)]: parts.append(perm[prev:c]); prev = c
        for p in parts:
            if len(p) >= 2 and rng.random() < 0.8:
                fam.append((sum(1 << e for e in p), rng.randint(1, len(p) - 1)))
                split(p, lev + 1)
    els = list(range(n)); split(els, 0)
    if rng.random() < 0.6: fam.append(((1 << n) - 1, rng.randint(2, n - 2)))
    return fam
def direct_sum(B1, n1, B2, n2): return sorted(b1 | (b2 << n1) for b1 in B1 for b2 in B2)
def truncate(B, k):
    out = set()
    for b in B:
        els = [e for e in range(b.bit_length()) if b >> e & 1]
        for S in itertools.combinations(els, k): out.add(sum(1 << e for e in S))
    return sorted(out)
def permute(B, perm):
    return sorted(sum(1 << perm[e] for e in range(len(perm)) if b >> e & 1) for b in B)
def sbo(B, n, timeout=600):
    inp = "%d %d\n" % (n, len(B)) + " ".join(map(str, B)) + "\n"
    try:
        out = subprocess.run([os.path.join(HERE, 'sbo')], input=inp, capture_output=True, text=True, timeout=timeout).stdout.strip()
    except subprocess.TimeoutExpired:
        return 'TIMEOUT'
    return out.split()[0] if out else 'ERR'
def is_loopless_coloopless(B, n):
    allor = 0; alland = (1 << n) - 1
    for b in B: allor |= b; alland &= b
    return allor == (1 << n) - 1 and alland == 0
