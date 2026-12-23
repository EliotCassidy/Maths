"""Instance generators for the families stress test.  Each returns (label, n, B1, B2, info) or None."""
import random, itertools
from mats import *
EXD = '/Users/cassidy/Documents/Maths/sbo-icp-session/code/cand15b.txt'
PYF = ['/Users/cassidy/Documents/Maths/sbo-icp-session/code/general/pyfail_cf11.txt',
       '/Users/cassidy/Documents/Maths/sbo-icp-session/code/general/pyfail_cf13a.txt']
def load_pair(fn):
    L = open(fn).read().split('\n'); n = int(L[0])
    return n, list(map(int, L[1].split()[2:])), list(map(int, L[2].split()[2:]))
KNOWN = []   # known SBO matroids that are not obviously gammoids (from Example D and the PY-failure pairs)
for fn in [EXD] + PYF:
    n0, a, b = load_pair(fn); KNOWN.append((n0, a)); KNOWN.append((n0, b))

def rand_transversal(rng, n, r, dens=None):
    while True:
        dens_ = dens or rng.uniform(0.2, 0.6)
        sets = [sum(1 << e for e in range(n) if rng.random() < dens_) for _ in range(r)]
        B = transversal(sets, n)
        if popc(B[0]) == r and len(B) > 1: return B, ('T', sets)
def rand_gammoid(rng, n, r):
    for _ in range(200):
        extra = rng.randint(1, 4); dens = rng.uniform(0.15, 0.45)
        B = gammoid(rng, n, r, extra, dens)
        if B and popc(B[0]) == r and len(B) > 1: return B, ('G', extra)
    return None, None
def rand_cotransversal(rng, n, r):
    B, info = rand_transversal(rng, n, n - r); return dual(B, n), ('coT', info[1])
def rand_partition(rng, n, r, allow_pairs=False):
    """random partition of range(n) into blocks (sizes 1..4, not all pairs), capacities summing to r"""
    for _ in range(1000):
        perm = list(range(n)); rng.shuffle(perm); blocks = []; i = 0
        while i < n:
            s = rng.choice([1, 2, 3, 3, 4, 4]); blocks.append(perm[i:i + s]); i += s
        if not allow_pairs and all(len(b) == 2 for b in blocks): continue
        caps = [rng.randint(1, max(1, len(b) - 1)) if len(b) > 1 else rng.randint(0, 1) for b in blocks]
        # adjust to sum r
        tries = 0
        while sum(caps) != r and tries < 100:
            j = rng.randrange(len(blocks)); tries += 1
            if sum(caps) < r and caps[j] < len(blocks[j]): caps[j] += 1
            elif sum(caps) > r and caps[j] > 0: caps[j] -= 1
        if sum(caps) != r: continue
        if all(c in (0, len(b)) for b, c in zip(blocks, caps)): continue
        return partition(blocks, caps, n), ('P', [(b, c) for b, c in zip(blocks, caps)])
    return None, None
def rand_laminar_m(rng, n, r=None):
    for _ in range(500):
        fam = random_laminar(rng, n)
        B = laminar(fam, n)
        if len(B) > 1 and (r is None or popc(B[0]) == r): return B, ('L', fam)
    return None, None
def rand_sparse_paving_sbo(rng, n, r, tries=20):
    """random sparse paving matroid (random circuit-hyperplanes), kept only if strictly SBO"""
    for _ in range(tries):
        allr = list(subsets_of_size(n, r)); rng.shuffle(allr); X = []
        target = rng.randint(1, max(2, len(allr) // 8))
        for S in allr:
            if all(popc(S & T) <= r - 2 for T in X): X.append(S)
            if len(X) >= target: break
        Xs = set(X); B = [S for S in subsets_of_size(n, r) if S not in Xs]
        if sbo(B, n, 120) == 'SBO': return B, ('SP', len(X))
    return None, None
def rand_sbo_any(rng, n, r):
    """a 'general SBO' matroid of rank r on n elements: transversal, gammoid, cotransversal, sparse paving SBO, or a
    (relabelled, minor of a) known SBO matroid"""
    kind = rng.choice(['T', 'G', 'coT', 'SP', 'K'])
    if kind == 'T': return rand_transversal(rng, n, r)
    if kind == 'G': return rand_gammoid(rng, n, r)
    if kind == 'coT': return rand_cotransversal(rng, n, r)
    if kind == 'SP': return rand_sparse_paving_sbo(rng, n, r)
    n0, B0 = rng.choice(KNOWN); r0 = popc(B0[0])
    # take a minor with n elements, rank r: contract c, delete n0-n-c
    for _ in range(50):
        c = r0 - r
        if c < 0 or n0 - n - c < 0: return None, None
        els = list(range(n0)); rng.shuffle(els); C = els[:c]; Dl = els[c:c + n0 - n - c]
        Bc = contract(B0, n0, C); rest = [e for e in range(n0) if e not in C]
        keep = [i for i, e in enumerate(rest) if e not in Dl]
        Bm = restrict(Bc, len(rest), keep)
        if Bm and popc(Bm[0]) == r: return Bm, ('Kminor', n0)
    return None, None
def common_dim_ok(B1, B2, n):
    C = set(B1) & set(B2)
    return len(C)
