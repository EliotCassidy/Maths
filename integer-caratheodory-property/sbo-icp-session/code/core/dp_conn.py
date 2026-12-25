"""Conjecture SS-conn (caps class): at p in relint of a type-I face, some fractional e has a vertex of D^Q_e(p) whose
type-II sides (q_i on a cap facet C_H) have CONNECTED minimal exchange subgraph.  (Cor. S2 => such a vertex is good.)
Vertices of D^Q: float LP (random objectives) then exact re-derivation (Fractions).  Minimal face of a type-II side:
edges ab of the cap facet with positive weight in some representation (float LP per edge).  SAMPLING.
usage: dp_conn.py npairs nfaces npts seed kind mode"""
import sys, random, json, numpy as np
from fractions import Fraction as Fr
from scipy.optimize import linprog
sys.path.insert(0,'/private/tmp/claude-501/s/818939804822/scratchpad/w16')
import cert, mops, seeds16, t_core, dp_exact
def popc(x): return bin(x).count('1')
class SplitQ(dp_exact.Split):
    def __init__(self, R, n, r, e, p, X):
        super().__init__(R, n, r, e, p); t = self.t
        for H in X:
            row = [1 if H >> f & 1 else 0 for f in self.Ep]
            if H >> e & 1: self.C.append((row, Fr(r - 2)))                       # q1(H-e) <= r-2
            else:
                pH = sum((p[f] for f in range(n) if H >> f & 1), Fr(0))
                self.C.append(([-x for x in row], -(pH - (1 - t) * (r - 1)) / t))  # q0(H) <= r-1
        self.Aub = np.array([c[0] for c in self.C], dtype=float); self.bub = np.array([float(c[1]) for c in self.C])
def conn_side(q, H, FBside, n):
    """q on cap facet of H (exactly). vertices of the cap facet inside this side: bases in FBside at distance 1 from H.
    returns number of components of the minimal-face exchange graph."""
    Hs = [j for j in range(n) if H >> j & 1]
    nbrs = [b for b in FBside if popc(b & H) == popc(H) - 1]
    W = np.array([[(b >> j) & 1 for j in range(n)] for b in nbrs], dtype=float).T   # n x k
    qf = np.array([float(x) for x in q]); k = W.shape[1]; used = []
    for i in range(k):
        c = np.zeros(k); c[i] = -1
        res = linprog(c, A_eq=np.vstack([W, np.ones(k)]), b_eq=np.concatenate([qf, [1]]), bounds=[(0, None)] * k, method='highs')
        if res.status == 0 and -res.fun > 1e-9: used.append(nbrs[i])
    # edges: (a,b) with b = H - a + b'
    par = {}
    def find(x):
        par.setdefault(x, x)
        while par[x] != x: par[x] = par[par[x]]; x = par[x]
        return x
    for b in used:
        a = [j for j in Hs if not b >> j & 1][0]; bb = [j for j in range(n) if b >> j & 1 and not H >> j & 1][0]
        par[find(a)] = find(bb)
    return len(set(find(x) for x in list(par)))
def check_point(FB, XN, p, n, r, nrng, nobj=60):
    RN = cert.rank_table(FB, n); frac = [e for e in range(n) if 0 < p[e] < 1]
    for e in sorted(frac, key=lambda e: abs(p[e] - Fr(1, 2))):
        S = SplitQ(RN, n, r, e, p, XN); F0 = [b for b in FB if not b >> e & 1 and b not in XN]; F1 = [b for b in FB if b >> e & 1 and b not in XN]
        seen = set()
        for _ in range(nobj):
            x = S.float_vertex(nrng.normal(size=S.m))
            if x is None: continue
            ex = S.exact_vertex(x)
            if not ex: continue
            q0, q1 = ex; key = tuple(q1)
            if key in seen: continue
            seen.add(key); ok = True
            for H in XN:
                Hs = [j for j in range(n) if H >> j & 1]
                if e in Hs and sum(q1[j] for j in Hs) == r - 1 and conn_side(q1, H, F1, n) != 1: ok = False; break
                if e not in Hs and sum(q0[j] for j in Hs) == r - 1 and conn_side(q0, H, F0, n) != 1: ok = False; break
            if ok: return e
    return None
if __name__ == '__main__':
    npairs,nfaces,npts,seed,kind,mode=int(sys.argv[1]),int(sys.argv[2]),int(sys.argv[3]),int(sys.argv[4]),sys.argv[5],sys.argv[6]
    rng=random.Random(seed); nrng=np.random.default_rng(seed)
    n8,V8,_=cert.vamos(); pool=[]
    for L,E in seeds16.random_extensions(V8,8,300,rng,maxgen=4):
        if not (seeds16.is_paving(E,9) and seeds16.is_paving(mops.dual(E,9),9)): continue
        s=mops.sbo(E,9)
        if (mode=='sbo' and s) or (mode=='ctrl' and not s): pool.append((E,mops.circuit_hyperplanes(E,9)))
    tot=dict(faces=0,points=0,ok=0); miss=[]; done=0
    while done<npairs:
        M1,CH=rng.choice(pool); M2,lab=t_core.rand_M2(rng,9,4,kind,[q[0] for q in pool])
        if not M2 or not mops.sbo(M2,9): continue
        X=[H for H in CH if H in set(M2)]
        if not X: continue
        done+=1
        for _ in range(nfaces):
            w=[rng.randint(0,2) for _ in range(9)]
            best=max(sum(w[j] for j in range(9) if b>>j&1) for b in M2)
            FB=[b for b in M2 if sum(w[j] for j in range(9) if b>>j&1)==best]
            XN=[H for H in X if H in set(FB)]; V=[b for b in FB if b not in set(XN)]
            if not XN or len(V)<3: continue
            if t_core.dimV(FB,9)!=t_core.dimV(V,9) or t_core.dimV(V,9)<2: continue
            tot['faces']+=1
            for _ in range(npts):
                wt=[Fr(rng.randint(1,9)) for _ in V]; H=rng.choice(XN); nb=[i for i,x in enumerate(V) if popc(x&H)==3]
                if nb and rng.random()<0.7:
                    for i in nb: wt[i]*=rng.randint(5,60)
                s=sum(wt); p=[sum((wt[i] for i,x in enumerate(V) if x>>j&1),Fr(0))/s for j in range(9)]
                if any(sum(p[j] for j in range(9) if Hh>>j&1)>=3 for Hh in XN): continue
                e=check_point(FB,XN,p,9,4,nrng)
                tot['points']+=1; tot['ok']+=e is not None
                if e is None: miss.append(dict(M1=M1,M2=M2,FB=FB,p=[str(x) for x in p]))
    tot.update(kind=kind,mode=mode); print(json.dumps(tot),flush=True)
    json.dump(miss[:30],open('logs16/dpc_miss_%s_%s_%d.json'%(mode,kind,seed),'w'))
