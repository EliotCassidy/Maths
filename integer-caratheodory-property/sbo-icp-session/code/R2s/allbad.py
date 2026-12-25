"""For an example pair: at each coordinate e, find (z3, exact) p in int Q at which every split vertex at e is bad;
print the bad vertices at p with the anatomy of their face matroids and common mod-l flows."""
import sys, z3, time
from fractions import Fraction as Fr
from examples import ALL
from anat import *

def ss_joins(Q, e):
    J = full_joins(Q)
    out = []
    for G0, G1, ix in J:
        for A, B in ((G0, G1), (G1, G0)):
            if all(Q.V[i][e] == 0 for i in A) and all(Q.V[i][e] == 1 for i in B):
                out.append((A, B, ix))
    return out

def lin(a, Y): return z3.Sum([a[i] * Y[i] for i in range(len(a)) if a[i]] + [z3.RealVal(0)])

def allbad_point(Q, joins, extra=None):
    d = Q.d; Y = [z3.Real('y%d' % i) for i in range(d)]; eps = z3.Real('eps'); s = z3.Solver(); s.add(eps > 0)
    for a, b in Q.fac.values(): s.add(lin(a, Y) <= b - eps)
    good = [j for j in joins if j[2] == 1]; bad = [j for j in joins if j[2] > 1]
    for G0, G1, ix in good:
        s.add(z3.Or([lin(a, Y) >= b + eps for a, b in join_facets(Q, G0, G1)]))
    if extra: extra(s, Y, eps)
    if s.check() != z3.sat: return None
    m = s.model(); return [Fr(str(m.eval(v, model_completion=True).as_fraction())) for v in Y]

def describe(n, B1, B2, C, names, Q, e, G0, G1, ix, r1, r2):
    g0 = [C[i] for i in G0]; g1 = [C[i] for i in G1]
    comps, ker = anatomy(n, B1, B2, C, e, g0, g1, r1, r2)
    nm = lambda S: '{' + ','.join(names[f] for f in S) + '}'
    print('   index', ix, 'dims', len(G0) - 1 if False else Q.face_lattice()[G0], Q.face_lattice()[G1])
    print('    G0 verts', [nm([f for f in range(n) if c >> f & 1]) for c in g0])
    print('    G1 verts', [nm([f for f in range(n) if c >> f & 1]) for c in g1])
    for k in sorted(comps):
        big = [c for c in comps[k] if len(c) > 1]
        print('    comps side%d M%d:' % k[:1] + '' if False else '    comps side%d M%d:' % (k[0], k[1] + 1), ' '.join(nm(c) for c in big))
    for l, K in ker.items():
        if K: print('    common mod-%d flows:' % l, [{names[f]: v for f, v in y.items()} for y in K])

if __name__ == '__main__':
    ex = sys.argv[1]; n, B1, B2, names = ALL[ex]()
    C, V = common(B1, B2, n); Q = Poly(V); Q.face_lattice(); r1 = rank_fn(B1, n); r2 = rank_fn(B2, n)
    print(ex, 'n', n, 'dim', Q.d, 'verts', len(V), 'facets', len(Q.fac), flush=True)
    es = [int(x) for x in sys.argv[2].split(',')] if len(sys.argv) > 2 else range(n)
    for e in es:
        if len({v[e] for v in V}) < 2: continue
        J = ss_joins(Q, e)
        y = allbad_point(Q, J)
        print('e', names[e], 'joins', len(J), 'bad', sum(1 for j in J if j[2] > 1), 'all-bad point:', None if y is None else [str(t) for t in Q.ch.from_chart(y)], flush=True)
        if y is None: continue
        for G0, G1, ix in J:
            if in_open(join_facets(Q, G0, G1), y):
                describe(n, B1, B2, C, names, Q, e, G0, G1, ix, r1, r2)
