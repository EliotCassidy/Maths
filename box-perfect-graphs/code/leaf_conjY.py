"""General (non-mnTU) test: tree T, family F, I nondominated (S(x) nonempty, no S(x) < S(y)).
Y1: every column lies in some exact cover of I.   Y2: aff hull of exact covers = {y : A_I y = 1}.
Y3: every node y not in I with S(y) not affinely forced ... (reported: nodes covered by all exact covers)."""
import random, sys, sympy, networkx as nx
from leaf_lib import rand_tree, rand_subtree
def covers(I, F):
    out = []
    def rec(j, used, ch):
        if j == len(F):
            if I <= used: out.append(ch)
            return
        rec(j + 1, used, ch)
        if not (F[j] & used): rec(j + 1, used | F[j], ch + [j])
    rec(0, frozenset(), []); return out
if __name__ == '__main__':
  rng = random.Random(int(sys.argv[1])); stats = {}
  def inc(k): stats[k] = stats.get(k, 0) + 1
  for it in range(int(sys.argv[2])):
      n = rng.randint(3, 10); T = rand_tree(n, rng)
      F = list({rand_subtree(T, rng, rng.randint(1, max(1, n // 2))) for _ in range(rng.randint(2, 9))})
      I = frozenset(rng.sample(range(n), rng.randint(1, n)))
      S = {x: frozenset(j for j, s in enumerate(F) if x in s) for x in T}
      if any(not S[x] for x in I) or any(S[x] < S[y] for x in I for y in T): continue
      C = covers(I, F); inc('tested')
      used = set(j for c in C for j in c)
      if len(used) < len(F): inc('Y1 fails')
      AI = sympy.Matrix([[1 if x in s else 0 for s in F] for x in sorted(I)])
      pts = [[1 if j in c else 0 for j in range(len(F))] for c in C]
      d = sympy.Matrix([[a - b for a, b in zip(p, pts[0])] for p in pts]).rank() if len(pts) > 1 else 0
      if d != len(F) - AI.rank(): inc('Y2 fails')
  print(stats)
