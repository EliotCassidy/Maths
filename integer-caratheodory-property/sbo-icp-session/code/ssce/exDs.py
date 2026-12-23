import numpy as np
from chart import *
from fast import *
n, B1, B2 = load_pair('/Users/cassidy/Documents/Maths/sbo-icp-session/code/cand15b.txt')
C = sorted(set(B1) & set(B2)); V = [vec(b, n) for b in C]
Q, inp = build_input(V); print('dim', Q.k, 'n', n)
rng = np.random.default_rng(1)
P = np.vstack([samples(V, 3000, rng, 0.4), samples(V, 3000, rng, 1.0)]); P = 0.99 * P + 0.01 * np.mean(np.array(V, float), 0)
out = run(V, P, inp)
act = [e for e in range(n) if len(set(v[e] for v in V)) > 1]
fails = [sum(o[e] == 'B' for o in out) for e in range(n)]
co = [o.count('B') for o in out]
print('active', act, 'fails', fails, 'maxsim', max(co), 'zero', sum(o.count('0') for o in out))
# chart version (cube coords only)
W, J = project(V); Qw, inpw = build_input(W)
Pw = P[:, J]; outw = run(W, Pw, inpw)
print('chart', J, 'fails', [sum(o[e] == 'B' for o in outw) for e in range(6)], 'maxsim', max(o.count('B') for o in outw))
