import subprocess, numpy as np
from gx import Poly
JN = '/private/tmp/claude-501/s/818939804822/scratchpad/w4/jn'
def build_input(V):
    d = len(V[0]); Q = Poly(V); lines = ['%d %d' % (d, Q.k)]
    for e in range(d):
        for l in (0, 1):
            pts = [v for v in V if v[e] == l]
            if not pts: lines.append('0'); lines.append('0'); continue
            lines.append(str(len(pts))); lines += [' '.join(map(str, v)) for v in pts]
            if len(pts) == 1: fs = []
            else: fs = Poly(pts).facets
            lines.append(str(len(fs)))
            lines += [' '.join(map(str, a)) + ' %d %d' % (b, m) for a, b, m in fs]
    return Q, '\n'.join(lines) + '\n'
def samples(V, ns, rng, alpha=1.0):
    A = np.array(V, dtype=float); W = rng.dirichlet([alpha] * len(V), size=ns); return W @ A
def run(V, P, inp=None):
    if inp is None: _, inp = build_input(V)
    s = inp + '%d\n' % len(P) + '\n'.join(' '.join('%.17g' % x for x in p) for p in P) + '\n'
    out = subprocess.run([JN, 'sample'], input=s, capture_output=True, text=True).stdout.split()
    return out
def listbad(V):
    _, inp = build_input(V)
    return subprocess.run([JN, 'list'], input=inp, capture_output=True, text=True).stdout
def badcounts(V, inp=None):
    if inp is None: _, inp = build_input(V)
    out = subprocess.run([JN, 'listall'], input=inp, capture_output=True, text=True).stdout.split()
    return list(map(int, out))
def runall(V, P, inp=None):
    if inp is None: _, inp = build_input(V)
    s = inp + '%d\n' % len(P) + '\n'.join(' '.join('%.17g' % x for x in p) for p in P) + '\n'
    return subprocess.run([JN, 'sampleall'], input=s, capture_output=True, text=True).stdout.split()
