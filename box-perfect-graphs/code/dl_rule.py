"""Test the 'd_l rule' (candidate route to Conjecture 1): k heaviest row, J=row k,
K = other columns; for l in K pick a row d_l ⊇ {l} ∪ (N(l)∩J) (exists by Helly);
D = {k} ∪ {d_l}.  Does some choice give |D| = m-w+1 and an exact cover of D through
every j in J?"""
import itertools, sys
from mntu import parse_line
from uncovered import packings
def test(A):
    m=len(A); w=max(map(sum,A)); col=[set(i for i in range(m) if A[i][j]) for j in range(m)]
    heavy=[k for k in range(m) if sum(A[k])==w]; best=False
    for k in heavy:
        J=[j for j in range(m) if A[k][j]]; K=[l for l in range(m) if not A[k][l]]
        cands=[]
        for l in K:
            need={l}|{j for j in J if col[j]&col[l]}
            cands.append([i for i in range(m) if all(A[i][c] for c in need)])
        for choice in itertools.product(*cands):
            D=set(choice)|{k}
            if len(D)!=m-w+1: continue
            P=[set(p) for p,U in packings(A) if not (U & D)]
            if all(any(j in p for p in P) for j in J): return True
    return False
for m in range(4, int(sys.argv[1])+1):
    fn = "../data/mntu_dlex_%d.txt"%m
    res=[test([list(r) for r in parse_line(l)]) for l in open(fn)]
    print(m, "d_l rule works:", sum(res), "/", len(res))
