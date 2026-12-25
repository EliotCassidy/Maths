"""Matroid operations on base-bitmask lists (exact, brute force). Strict SBO check via ./sbo (two-sided)."""
import itertools, subprocess, os, random
HERE = os.path.dirname(os.path.abspath(__file__))
def popc(x): return bin(x).count('1')
def rk(B, S): return max(popc(b & S) for b in B)
def rankfun(B, n):
    r = [0] * (1 << n)
    for b in B:
        # all subsets of b: rank lower bound |S & b|
        pass
    return None
def bits(x): return [i for i in range(x.bit_length()) if x >> i & 1]
def relabel_mask(x, perm):  # perm: old index -> new index
    return sum(1 << perm[i] for i in bits(x))
def relabel(B, perm): return sorted(relabel_mask(b, perm) for b in B)
def dual(B, n): f = (1 << n) - 1; return sorted(f ^ b for b in B)
def compress(x, keep):  # keep: sorted list of kept old indices -> new 0..
    return sum(1 << j for j, i in enumerate(keep) if x >> i & 1)
def delete(B, n, e):
    keep = [i for i in range(n) if i != e]; r = rk(B, ((1 << n) - 1) ^ (1 << e))
    return sorted(set(compress(b, keep) for b in B if popc(b & ~(1 << e)) == r and not b >> e & 1)) if r == popc(B[0]) else sorted(set(compress(b & ~(1 << e), keep) for b in B))
def contract(B, n, e):
    keep = [i for i in range(n) if i != e]
    if any(b >> e & 1 for b in B): return sorted(set(compress(b & ~(1 << e), keep) for b in B if b >> e & 1))
    return sorted(set(compress(b, keep) for b in B))  # loop
def dsum(B, n, C, m): return sorted(b | (c << n) for b in B for c in C)
def truncate(B, n):
    r = popc(B[0]); out = set()
    for b in B:
        for x in bits(b): out.add(b & ~(1 << x))
    return sorted(out)
def closure_rank_table(B, n):
    R = [0] * (1 << n)
    for S in range(1 << n): R[S] = rk(B, S)
    return R
def principal_ext(B, n, F, R=None):
    """add element n freely on flat F (bitmask). Bases: old bases, plus I+n with I indep, |I|=r-1, F not in cl(I)."""
    r = popc(B[0]); R = R or closure_rank_table(B, n); out = set(B)
    for b in B:
        for x in bits(b):
            I = b & ~(1 << x)
            if R[I | F] == r: out.add(I | (1 << n))
    return sorted(out)
def flats(B, n, R=None):
    R = R or closure_rank_table(B, n); full = (1 << n) - 1; out = []
    for S in range(1 << n):
        rs = R[S]; ok = True
        for e in range(n):
            if not S >> e & 1 and R[S | (1 << e)] == rs: ok = False; break
        if ok: out.append(S)
    return out
def is_matroid(B, n):
    Bs = set(B)
    for A in B:
        for C in B:
            for a in bits(A & ~C):
                if not any(((A & ~(1 << a)) | (1 << c)) in Bs for c in bits(C & ~A)): return False
    return True
def sbo(B, n, timeout=60):
    try:
        out = subprocess.run([os.path.join(HERE, 'sbo')], input='%d %d %s\n' % (n, len(B), ' '.join(map(str, B))), capture_output=True, text=True, timeout=timeout).stdout.strip()
    except subprocess.TimeoutExpired: return None
    return out == 'SBO'
def circuit_hyperplanes(B, n):
    r = popc(B[0]); Bs = set(B); out = []
    for S in itertools.combinations(range(n), r):
        m = sum(1 << i for i in S)
        if m in Bs: continue
        # m is a circuit-hyperplane iff every r-1 subset is independent and m is closed... check: all m - x + y (y not in m) are bases
        if all(((m & ~(1 << x)) | (1 << y)) in Bs for x in S for y in range(n) if not m >> y & 1): out.append(m)
    return out
def relax(B, m): return sorted(set(B) | {m})
def parallel_connection(B1, n1, p1, B2, n2, p2):
    """P(M1,M2) identifying p1 (in M1) with p2 (in M2). New ground: M1's elements 0..n1-1, then M2's minus p2."""
    r1, r2 = popc(B1[0]), popc(B2[0]); keep2 = [i for i in range(n2) if i != p2]
    n = n1 + n2 - 1; r = r1 + r2 - 1
    def r1f(S): return rk(B1, S)
    def r2f(S): return rk(B2, S)
    out = []
    for S in itertools.combinations(range(n), r):
        X1 = sum(1 << i for i in S if i < n1); X2 = sum(1 << keep2[i - n1] for i in S if i >= n1)
        if X1 >> p1 & 1:
            rr = r1f(X1) + r2f(X2 | (1 << p2)) - 1
        else:
            rr = min(r1f(X1) + r2f(X2), r1f(X1 | (1 << p1)) + r2f(X2 | (1 << p2)) - 1)
        if rr == r: out.append(sum(1 << i for i in S))
    return out, n
