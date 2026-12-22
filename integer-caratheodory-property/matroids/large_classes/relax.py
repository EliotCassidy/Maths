"""Relaxation for M_i = N_i + U_{1,A_i} with disjoint classes A_1, A_2 of any size.

R is the set of elements outside A_1 and A_2, e0 and e1 are its two lightest elements, k = 1, so w(R) = 2 and w(A_i) = 1.
On each side (N_1 on R+A_2, N_2 on R+A_1) a line is critical if it weighs more than 2-2a1. With at least thirteen
elements in R there are at most three, pairwise meeting in a class. A case fixes, for each side, the number c of
critical lines, the lines through e0 and through e1, and whether e0 and e1 are parallel.

Every other element of R, and every special element, is summarized by its region: the set of critical lines through
it and its line through e0 and through e1. A line through e is labelled if it contains the specials of all blocking
lines of some base, when these are collinear with e; there are at most 2^(c - lines through e) such lines. All other
lines through e are O, and P means parallel to e. Labelled lines are ordered by the weight of their specials.

The base {e, s, y, z} with e in {e0,e1} can be removed if on both sides {e, s, z} is independent and every critical
line missing e, s and z is light enough. build() returns a system that every failing target satisfies, so "unsat"
excludes a failure in that case. A side with three critical lines is replaced by the coarser tri_side(), which blocks
at least as much as the true side. See large_classes.md.
"""
import itertools as I
NORMAL = True   # flats attaining their bound are direct summands
from z3 import *

def build(spec, q, sbo=True, fail=True, tri=True, amax=(1, 6)):
    """spec: one (c, inc0, inc1, par) per side, inc_e the set of critical lines through e"""
    S = SolverFor('QF_LRA'); k = 1
    a = [Real('a0'), Real('a1')]
    S.add(a[0] > 0, a[0] <= a[1], amax[1] * a[1] <= amax[0] * k)   # 2k = w(R) > (q-1) a1 >= 12 a1 gives a1 <= k/6
    out = []
    for sd, (c, inc0, inc1, par) in enumerate(spec):
        if c == 3 and tri:
            out.append(tri_side(S, a, sd, q, inc0, inc1, par, sbo=sbo)); continue
        inc = [set(inc0), set(inc1)]
        C = range(c); SUB = range(1 << c)
        if par and inc[0] != inc[1]: S.add(False)          # parallel elements lie on the same lines
        for i, j in I.combinations(C, 2):
            if {i, j} <= inc[0] and {i, j} <= inc[1] and not par: S.add(False)
        miss = [[j for j in C if j not in inc[e]] for e in (0, 1)]
        SL = [list(range(1 << len(miss[e]))) for e in (0, 1)]
        LAB = [['P'] + SL[e] + ['O'] for e in (0, 1)]
        def possible(kk):
            s, l0, l1 = kk
            for e, l in ((0, l0), (1, l1)):
                m = sum(1 << j for j in inc[e])
                if l == 'P' and s != m: return False          # parallel to e: on the same critical lines as e
                if l != 'P' and bin(s & m).count('1') >= 2: return False   # two critical lines through e meet in the class of e
            if (l0 == 'P') != (l1 == 'P') and par: return False   # e0 parallel to e1
            if l0 == 'P' and l1 == 'P' and not par: return False
            return True
        keys = [(s, l0, l1) for s in SUB for l0 in LAB[0] for l1 in LAB[1] if possible((s, l0, l1))]
        nm = lambda p, kk: f'{p}{sd}_{kk[0]}_{kk[1]}_{kk[2]}'
        x = {kk: Real(nm('x', kk)) for kk in keys}            # elements of R other than e0, e1
        y = {kk: Real(nm('y', kk)) for kk in keys}            # special elements
        both = lambda kk: x[kk] + y[kk]
        pos = lambda v: v > 0
        P_ = lambda regs: Or([pos(both(kk)) for kk in regs] + [BoolVal(False)])
        S.add([v >= 0 for v in y.values()] + [Or(v == 0, v >= a[1]) for v in x.values()])
        S.add(Sum(list(x.values())) + a[0] + a[1] == 2 * k, Sum(list(y.values())) == k,
              Sum(list(x.values())) >= (q - 2) * a[1])
        # lab[0]: label of e1 through e0, lab[1]: label of e0 through e1
        lab = [{L: Bool(f'lab{sd}{e}_{L}') for L in LAB[e]} for e in (0, 1)]
        for e in (0, 1): S.add(PbEq([(b, 1) for b in lab[e].values()], 1), lab[e]['P'] == bool(par))
        on = lambda e, j: j in inc[e]
        if not par and not any(on(0, j) and on(1, j) for j in C):
            # the line e0e1 is not critical: bound it from below by the elements known to lie on it
            def online(kk):
                if 'P' in kk[1:]: return BoolVal(True)
                return Or(lab[0][kk[1]] if kk[1] in SL[0] else BoolVal(False), lab[1][kk[2]] if kk[2] in SL[1] else BoolVal(False))
            S.add(a[0] + a[1] + Sum([If(online(kk), both(kk), 0) for kk in keys]) <= 2 * k - 2 * a[1])
        W = [Sum([both(kk) for kk in keys if kk[0] >> j & 1]) + (a[0] if on(0, j) else 0) + (a[1] if on(1, j) else 0) for j in C]
        for j in C: S.add(W[j] > 2 * k - 2 * a[1], W[j] <= 2 * k)
        crit = [[Bool(f'crit{sd}_{e}_{j}') for j in C] for e in (0, 1)]
        for e in (0, 1):
            for j in C: S.add(crit[e][j] == (W[j] > 2 * k - 2 * a[e]))

        def single(regs, f):   # the positive regions in regs agree in f
            vals = {}
            for kk in regs: vals.setdefault(f(kk), []).append(pos(both(kk)))
            u = [Or(v) for v in vals.values()]
            return AtMost(*u, 1) if len(u) > 1 else BoolVal(True)

        # two critical lines meet in one class
        for i, j in I.combinations(C, 2):
            R2 = [kk for kk in keys if kk[0] >> i & 1 and kk[0] >> j & 1]
            S.add(Sum([both(kk) for kk in R2]) + sum(a[e] for e in (0, 1) if on(e, i) and on(e, j)) <= k)
            S.add(single(R2, lambda kk: (kk[1], kk[2])))
            for e in (0, 1):
                if on(e, i) and on(e, j): S.add([both(kk) == 0 for kk in R2 if kk[1 + e] != 'P'])
        for e in (0, 1):
            o = 1 - e
            # elements parallel to e lie on the same critical lines as e
            for kk in keys:
                if kk[1 + e] == 'P' and any(bool(kk[0] >> j & 1) != on(e, j) for j in C): S.add(both(kk) == 0)
            # a critical line through e is one line through e, the line eo if o is on it too
            for j in inc[e]:
                Rj = [kk for kk in keys if kk[0] >> j & 1 and kk[1 + e] != 'P']
                S.add(single(Rj, lambda kk: kk[1 + e]))
                if on(o, j):
                    for L in LAB[e]:
                        if L != 'P': S.add(Implies(lab[e][L], And([both(kk) == 0 for kk in Rj if kk[1 + e] != L] + [BoolVal(True)])))
            cls = a[e] + Sum([both(kk) for kk in keys if kk[1 + e] == 'P']) + (a[o] if par else 0)
            S.add(cls <= k)
            for L in SL[e]:
                WL = cls + Sum([both(kk) for kk in keys if kk[1 + e] == L]) + If(lab[e][L], a[o], 0)
                S.add(WL <= 2 * k)
                # a labelled line heavier than 2k-2a1 is critical, so it is a critical line through e
                S.add(Implies(WL > 2 * k - 2 * a[1], Or([And([both(kk) == 0 for kk in keys if kk[1 + e] == L and not kk[0] >> j & 1] + [BoolVal(True)]) for j in inc[e]] + [BoolVal(False)])))
                # it meets a critical line missing e in one class
                for j in miss[e]:
                    Rj = [kk for kk in keys if kk[0] >> j & 1 and kk[1 + e] == L]
                    S.add(Sum([both(kk) for kk in Rj]) <= k, single(Rj, lambda kk: (kk[0], kk[2 - e])))
            # elements parallel to e, or on the labelled line eo, lie on the line oe
            for kk in keys:
                l, m = kk[1 + e], kk[2 - e]
                if l == 'P':
                    S.add(Implies(pos(both(kk)), lab[e]['P']) if m == 'P' else Implies(And(Not(lab[e]['P']), pos(both(kk))), lab[o][m]))
                elif l != 'O':
                    S.add(Implies(And(lab[e][l], pos(both(kk))), Or(m == 'P', lab[o][m])))
        # a labelled line through e0 and one through e1 meet in one class, unless they are the same line
        for L0 in SL[0]:
            for L1 in SL[1]:
                R2 = [(s, L0, L1) for s in SUB if (s, L0, L1) in x]
                S.add(Or(lab[0]['P'], And(lab[0][L0], lab[1][L1]), And(Sum([both(kk) for kk in R2]) <= k, single(R2, lambda kk: kk[0]))))
        # canonical labels: a labelled line holds a special, labels ordered by special weight
        for e in (0, 1):
            Sw = [Sum([y[kk] for kk in keys if kk[1 + e] == L]) for L in SL[e]]
            S.add([Sw[i] >= Sw[i + 1] for i in range(len(Sw) - 1)])
            for kk in keys:
                if kk[1 + e] in SL[e]: S.add(Implies(pos(x[kk]), Sw[kk[1 + e]] > 0))
        if sbo:   # no M(K4): six points on four lines, each point on two of them
            for e in (0, 1):
                for L, L2 in I.combinations(SL[e], 2):
                    for i, j in I.combinations(miss[e], 2):
                        X = P_([kk for kk in keys if kk[0] >> i & 1 and kk[0] >> j & 1 and kk[1 + e] not in ('P', L, L2)])
                        pt = lambda m, n, LL: P_([kk for kk in keys if kk[0] >> m & 1 and not kk[0] >> n & 1 and kk[1 + e] == LL])
                        S.add(Not(And(X, pt(i, j, L), pt(j, i, L), pt(i, j, L2), pt(j, i, L2))))
            if not par:
                for L, L2 in I.combinations(SL[0], 2):
                    for M_, M2 in I.combinations(SL[1], 2):
                        q4 = [P_([kk for kk in keys if kk[1] == u and kk[2] == v]) for u in (L, L2) for v in (M_, M2)]
                        S.add(Implies(And([Not(lab[0][u]) for u in (L, L2)] + [Not(lab[1][v]) for v in (M_, M2)]), Not(And(q4))))
        # blocking
        T = [{} for e in (0, 1)]
        for e in (0, 1):
            for s in SUB:
                for L in LAB[e]:
                    regs = [y[kk] for kk in keys if kk[0] == s and kk[1 + e] == L]
                    if not regs: T[e][s, L] = BoolVal(False); continue
                    T[e][s, L] = Bool(f'T{sd}_{e}_{s}_{L}'); S.add(T[e][s, L] == (Sum(regs) > 0))

        def good(e, Is, Ls, other=False):
            """some special z makes {e,s,z} independent and lies on every blocking line; other: s is the other named element"""
            terms = []
            for s in SUB:
                cov = []
                for j in miss[e]:
                    if s >> j & 1: continue
                    if (on(1 - e, j) if other else Is >> j & 1): continue
                    cov.append(Not(crit[e][j]))
                for L in LAB[e]:
                    if L == 'P': continue
                    if other: terms.append(And(T[e][s, L], Not(lab[e][L]) if L != 'O' else BoolVal(True), *cov))
                    elif L == 'O' or L != Ls: terms.append(And(T[e][s, L], *cov))
            g = Or(terms + [BoolVal(False)])
            if other: return And(Not(lab[e]['P']), g)
            return BoolVal(False) if Ls == 'P' else g

        G = {}
        for e in (0, 1):
            for Is in SUB:
                for Ls in LAB[e]:
                    G[e, Is, Ls] = Bool(f'G{sd}_{e}_{Is}_{Ls}'); S.add(G[e, Is, Ls] == good(e, Is, Ls))
        blk = {kk: (Not(G[0, kk[0], kk[1]]), Not(G[1, kk[0], kk[2]])) for kk in keys}
        p = [Sum([If(And(blk[kk][0] == bool(m & 1), blk[kk][1] == bool(m & 2)), x[kk], 0) for kk in keys]) for m in range(4)]
        pair = Not(good(0, None, None, other=True))
        out.append(dict(x=x, y=y, p=p, pair=pair, W=W, lab=lab))
    if fail:
        Y = {(u, v): Real(f'Y{u}{v}') for u in range(4) for v in range(4) if u | v == 3}
        S.add([v >= 0 for v in Y.values()])
        for u in range(4):
            S.add(out[0]['p'][u] == Sum([Y[u, v] for v in range(4) if (u, v) in Y] + [RealVal(0)]),
                  out[1]['p'][u] == Sum([Y[v, u] for v in range(4) if (v, u) in Y] + [RealVal(0)]))
        S.add(Or(out[0]['pair'], out[1]['pair']))
    return S, a, out

def tri_side(S, a, sd, q, inc0, inc1, par, k=1, sbo=True):
    """A side with three critical lines L_0, L_1, L_2, coarsened so that it blocks at least as much as the true side.

    They form a triangle; V_i is the vertex off L_i, so V_i lies on the two other lines, and holds at most one special
    element. Elements of R other than e0, e1 are tracked by position: at V_i, on L_i alone, off the three lines, or
    parallel to e0 or e1. A base through e and s is counted as passing only when a special element at a vertex is
    certified to lie on every blocking line, off the line es and not parallel to e. The pair (e0, e1) passes only when
    e0, e1 lie on a common L_i and V_i holds a special element.
    """
    inc = [set(inc0), set(inc1)]
    if par and inc[0] != inc[1]: S.add(False)
    at = [None, None]                     # the vertex holding e, if any
    for e in (0, 1):
        if len(inc[e]) == 2: at[e] = ({0, 1, 2} - inc[e]).pop()
        if len(inc[e]) == 3: S.add(False)
    if not par and len(inc[0] & inc[1]) >= 2: S.add(False)          # two lines meet in one class
    nm = lambda p, i: Real(f'{p}{sd}_{i}')
    r = [nm('tr', i) for i in range(3)]                 # R at V_i, other than e0, e1
    sw = [nm('ts', i) for i in range(3)]                # special element at V_i
    rR = [nm('tl', i) for i in range(3)]                # R on L_i alone, not parallel to e0, e1
    rS = [nm('tsl', i) for i in range(3)]               # special elements on L_i alone
    offR, offS = Real(f'toR{sd}'), Real(f'toS{sd}')
    pe = [Real(f'tpe{sd}_{e}') if at[e] is None else RealVal(0) for e in (0, 1)]   # R parallel to e, off the vertices
    pz = [Real(f'tpz{sd}_{e}') if at[e] is None else RealVal(0) for e in (0, 1)]   # special elements parallel to e, off the vertices
    if par: S.add(pe[1] == 0, pz[1] == 0)
    S.add([v >= 0 for v in r + sw + rR + rS + [offR, offS] + pe + pz])
    S.add([Or(v == 0, v >= a[1]) for v in r + rR + [offR] + pe])
    Rother = Sum(r) + Sum(rR) + offR + pe[0] + pe[1]
    S.add(Rother + a[0] + a[1] == 2 * k, Sum(sw) + Sum(rS) + offS + pz[0] + pz[1] == k, Rother >= (q - 2) * a[1])
    V = [r[i] + sw[i] + sum(a[e] for e in (0, 1) if at[e] == i) for i in range(3)]
    named_on = lambda i: sum((a[e] + pe[e] + pz[e]) for e in (0, 1) if i in inc[e] and at[e] is None)
    W = []
    for i in range(3):
        S.add(V[i] <= k)
        W.append(sum(V[j] for j in range(3) if j != i) + rR[i] + rS[i] + named_on(i))
        S.add(W[i] > 2 * k - 2 * a[1], W[i] <= 2 * k)
    # a flat attaining its bound is a direct summand (see the note): V_i weighs k exactly when L_i weighs 2k, and a
    # class off the vertices weighs less than k
    for i in range(3):
        if NORMAL: S.add((V[i] == k) == (W[i] == 2 * k))
    for e in (0, 1):
        if at[e] is None:
            ce = a[e] + pe[e] + pz[e] + (a[1 - e] + pe[1 - e] + pz[1 - e] if par else 0)
            S.add(ce < k if NORMAL else ce <= k)
    crit = [[W[i] > 2 * k - 2 * a[e] for i in range(3)] for e in (0, 1)]
    sig = [sw[i] > 0 for i in range(3)]
    def covers(e, m, s_on):   # the special element at V_m lies on every blocking line for (e, s)
        return Not(And(crit[e][m], BoolVal(m not in inc[e] and m not in s_on)))
    # special groups: ('V', m) the special element at V_m, ('L', t) those on L_t alone, ('O', None) those off the lines;
    # none is parallel to e0 or e1 except possibly ('V', m) with at[e] == m
    # ('Z', f): special elements parallel to the named element f, off the vertices
    ZG = [(('V', m), sig[m]) for m in range(3)] + [(('L', t), rS[t] > 0) for t in range(3)] + [(('O', None), offS > 0)]
    ZG += [(('Z', f), pz[f] > 0) for f in (0, 1) if at[f] is None and not par]
    def lines_of(pos):
        if pos[0] == 'V': return {0, 1, 2} - {pos[1]}
        if pos[0] == 'L': return {pos[1]}
        if pos[0] == 'Z': return set(inc[pos[1]])
        return set()
    def cert_off(z, e_lines, e_at, s, s_at):
        """z is certainly not on the line through e and s (e, s not parallel), and not parallel to e or s.
        e_lines, s_lines: the critical lines through them; e_at, s_at: their vertex or None"""
        zl, sl = lines_of(z), lines_of(s) if s is not None else None
        if z[0] == 'V' and (e_at == z[1] or s_at == z[1]): return False     # parallel to e or to s
        if z[0] != 'V' and s[0] == z[0] and s[1] == z[1]: return False        # possibly parallel to s
        if any(t in zl and t not in sl for t in e_lines): return True        # line es meets L_t in the class of e
        if any(t in zl and t not in e_lines for t in sl): return True        # line es meets L_t in the class of s
        if any(u in sl and u not in zl for u in e_lines): return True        # line es is L_u
        # e on L_i alone and s on L_j alone: an element at the line es and L_m, the third line, would give M(K4)
        # with the three vertices, e and s
        if sbo and e_at is None and len(e_lines) == 1 and s[0] == 'L' and z[0] in ('L', 'Z') and len(zl) == 1:
            i = next(iter(e_lines)); j = s[1]
            if i != j and zl == {3 - i - j}: return True
        if z[0] == 'V' and s[0] == 'V':                                      # line V_i V_m is L_(3-i-m)
            return (3 - s[1] - z[1]) not in e_lines
        return False
    def passes(e, pos, s_par=None):
        """s_par: the named element that s is parallel to, if any"""
        s_on = lines_of(pos)
        s_at = pos[1] if pos[0] == 'V' else None
        inJ = lambda v: And(crit[e][v], BoolVal(v not in inc[e] and v not in s_on))
        cov = lambda z: And([Not(inJ(v)) for v in range(3) if v not in lines_of(z)])
        usable = [(z, g) for z, g in ZG if not (z[0] == 'Z' and z[1] in (e, s_par))]
        terms = [And(g, cov(z)) for z, g in usable if cert_off(z, inc[e], at[e], pos, s_at)]
        # two vertices off the line es: it holds at most one vertex unless it is a critical line through e and s
        if not (inc[e] & s_on):
            vs = [And(g, cov(z)) for z, g in usable if z[0] == 'V' and at[e] != z[1] and s_at != z[1]]
            if pos[0] == 'V': vs = []   # handled exactly above
            terms += [And(u, v) for u, v in I.combinations(vs, 2)]
        return Or(terms + [BoolVal(False)])
    groups = [(r[i], ('V', i)) for i in range(3)] + [(rR[i], ('L', i)) for i in range(3)] + [(offR, ('O', None))]
    p = [RealVal(0)] * 4; GR = []
    def add(w, b0, b1, name=None):
        GR.append((name, w, b0, b1))
        for m in range(4): p[m] = p[m] + If(And(b0 == bool(m & 1), b1 == bool(m & 2)), w, 0)
    for w, pos in groups:
        b = [BoolVal(True) if (pos[0] == 'V' and at[e] == pos[1]) else Not(passes(e, pos)) for e in (0, 1)]
        add(w, b[0], b[1], pos)
    for e in (0, 1):   # elements parallel to e, off the vertices, sit where e sits
        if at[e] is not None: continue
        pos = ('L', next(iter(inc[e]))) if inc[e] else ('O', None)
        b = [BoolVal(True), BoolVal(True)] if par else [None, None]
        if not par: b[e] = BoolVal(True); b[1 - e] = Not(passes(1 - e, pos, s_par=e))
        add(pe[e], b[0], b[1], ('pe', e))
    # the pair (e0, e1), with e0's threshold: J = critical lines for e0 missing e0 and e1
    pos1 = ('V', at[1]) if at[1] is not None else (('L', next(iter(inc[1]))) if len(inc[1]) == 1 else ('O', None))
    inJ = lambda v: And(crit[0][v], BoolVal(v not in inc[0] and v not in inc[1]))
    cov = lambda z: And([Not(inJ(v)) for v in range(3) if v not in lines_of(z)])
    cert = [And(g, cov(z)) for z, g in ZG if z[0] != 'Z' and cert_off(z, inc[0], at[0], pos1, at[1])]
    pair = BoolVal(True) if par else Not(Or(cert + [BoolVal(False)]))
    return dict(p=p, pair=pair, x={}, y={}, lab=[{}, {}], W=W, tri=dict(r=r, sw=sw, rR=rR, rS=rS, offR=offR, offS=offS, pe=pe, pz=pz, groups=GR, at=at))

def side_cases(t):
    """(c, inc0, inc1, par) up to permuting the critical lines"""
    seen = set(); res = []
    for c in range(t + 1):
        for pats in I.product(range(4), repeat=c):
            if list(pats) != sorted(pats): continue
            for par in (0, 1):
                inc0 = tuple(j for j in range(c) if pats[j] & 1); inc1 = tuple(j for j in range(c) if pats[j] & 2)
                if par and inc0 != inc1: continue
                if len(inc0) > 2 or len(inc1) > 2: continue       # no three critical lines are concurrent
                if (c, inc0, inc1, par) in seen: continue
                seen.add((c, inc0, inc1, par)); res.append((c, inc0, inc1, par))
    return res
