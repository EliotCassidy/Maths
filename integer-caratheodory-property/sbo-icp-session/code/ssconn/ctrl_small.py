"""Control experiments on small n: where does SBO enter SS-conn?  M1 sparse paving (SBO or not), M2 arbitrary
(SBO or not).  usage: ctrl_small.py seed count n r m2kinds(comma) [faceprob]"""
import sys, os, random, json, itertools, signal
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import sgen, ssc, mops, t_core, mats
def popc(x): return bin(x).count('1')
def det_mod(M, q):
    M = [r[:] for r in M]; k = len(M); d = 1
    for c in range(k):
        p = next((i for i in range(c, k) if M[i][c] % q), None)
        if p is None: return 0
        if p != c: M[c], M[p] = M[p], M[c]; d = -d
        d = d * M[c][c] % q; inv = pow(M[c][c], q - 2, q)
        for i in range(c + 1, k):
            f = M[i][c] * inv % q
            for j in range(c, k): M[i][j] = (M[i][j] - f * M[c][j]) % q
    return d % q
def linear(rng, n, r, q):
    for _ in range(50):
        A = [[rng.randrange(q) for _ in range(n)] for _ in range(r)]
        B = [sum(1 << i for i in c) for c in itertools.combinations(range(n), r) if det_mod([[A[i][j] for j in c] for i in range(r)], q)]
        if B: return B
def graphic(rng, n, r):
    # random multigraph-free graph with n edges on r+1 vertices, connected
    V = r + 1; allE = list(itertools.combinations(range(V), 2))
    if n > len(allE): return None
    for _ in range(100):
        E = rng.sample(allE, n)
        def isforest(S):
            par = list(range(V))
            def f(x):
                while par[x] != x: x = par[x]
                return x
            for i in S:
                a, b = f(E[i][0]), f(E[i][1])
                if a == b: return False
                par[a] = b
            return True
        B = [sum(1 << i for i in c) for c in itertools.combinations(range(n), r) if isforest(c)]
        if B: return B
def hasK4(X, r):
    for Q4 in itertools.combinations(X, 4):
        C = Q4[0] & Q4[1] & Q4[2] & Q4[3]
        if popc(C) == r - 3 and all(popc(a & b) == r - 2 for a, b in itertools.combinations(Q4, 2)) and popc(Q4[0] | Q4[1] | Q4[2] | Q4[3]) == r + 3: return True
    return False
def nearpairs(X, r): return sum(1 for a, b in itertools.combinations(X, 2) if popc(a & b) == r - 2)
if __name__ == '__main__':
    seed, count, n, r = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4]); kinds = sys.argv[5].split(',')
    fp = float(sys.argv[6]) if len(sys.argv) > 6 else 0.6
    rng = random.Random(seed); fo = open('out/ctrl_%d_%d_%d.jsonl' % (n, r, seed), 'a'); done = 0
    while done < count:
        CH = sgen.random_sparse_CH(rng, n, r, rng.randint(2, 10), near=rng.choice([0.5, 0.8, 0.95]))
        B1 = sgen.sparse_from_CH(n, r, CH)
        k = rng.choice(kinds)
        if k == 'bin': B2 = linear(rng, n, r, 2)
        elif k == 'ter': B2 = linear(rng, n, r, 3)
        elif k == 'gf5': B2 = linear(rng, n, r, 5)
        elif k == 'graph': B2 = graphic(rng, n, r)
        elif k == 'rspx': B2 = mops.relabel(sgen.sparse_from_CH(n, r, sgen.random_sparse_CH(rng, n, r, rng.randint(2, 10))), list(range(n)))
        else: B2 = sgen.M2_of(rng, n, r, k)
        if not B2 or popc(B2[0]) != r: continue
        N = sgen.face(rng, B2, n) if rng.random() < fp else B2
        X = ssc.caps_of(B1, N, n)
        if len(X) < 2: continue
        V = sorted(set(B1) & set(N))
        if len(V) < 3: continue
        dN = t_core.dimV(N, n)
        if dN != t_core.dimV(V, n) or dN < 2: continue
        res = ssc.run(n, B1, N, X, tmo=300, per_e=False)
        res.update(n=n, r=r, k2=k, B1=B1, B2=N, face=N != B2, sbo1=mops.sbo(B1, n), sbo2=mops.sbo(N, n), sbo2full=mops.sbo(B2, n),
                   K4X=hasK4(X, r), K4all=hasK4(CH, r), near=nearpairs(X, r))
        fo.write(json.dumps(res) + '\n'); fo.flush(); done += 1
        if res.get('SSconn') == 'sat': print('FAIL', json.dumps({k: res[k] for k in ('d', 'ncaps', 'sbo1', 'sbo2', 'K4X', 'K4all', 'SS', 'k2', 'near')}), flush=True)
