# Independent check of the bridge agent's best dim-6 instance (step 23 of annd_prism-2025231_7.jsonl):
# strict SBO of both matroids, and per-coordinate split status at the witness point, using my own
# split_index (scratchpad/w/exist.py: random LP vertices of D(x) + integer-kernel index), not exactchk/z3.
import sys, json, random, numpy as np
from fractions import Fraction as Fr
from collections import Counter
sys.path.insert(0,'/private/tmp/claude-501/s/818939804822/scratchpad/w')
sys.path.insert(1,'/Users/cassidy/Documents/Maths/sbo-icp-session/code')
import splitlat as S, exist as X
from sbo_strict import is_sbo, is_matroid
fn='/Users/cassidy/Documents/Maths/sbo-icp-session/code/bridge/out/annd_prism-2025231_7.jsonl'
rec=[json.loads(L) for L in open(fn) if json.loads(L)['step']==int(sys.argv[1])][0]
n=rec['r']['n']; B1,B2=rec['B1'],rec['B2']
print('M1 matroid/SBO',is_matroid(B1,n),is_sbo(B1,n),' M2 matroid/SBO',is_matroid(B2,n),is_sbo(B2,n))
C=sorted(set(B1)&set(B2)); V=np.array([[c>>i&1 for i in range(n)] for c in C],dtype=float)
print('common bases',len(C),'dim',np.linalg.matrix_rank(V-V[0]))
xs=[Fr(s) for s in sys.argv[2].split(',')]; x=xs+[1-t for t in xs]
# x must lie in Q: check by LP feasibility
from scipy.optimize import linprog
res=linprog(np.zeros(len(C)),A_eq=np.vstack([V.T,np.ones(len(C))]),b_eq=np.array([float(t) for t in x]+[1]),bounds=(0,None),method='highs')
print('x in Q:',res.status==0)
p=np.array([float(t) for t in x]); r1,r2=S.ranks(B1,n),S.ranks(B2,n); rng=random.Random(1)
for e in range(n):
    c=Counter(str(X.split_index(n,V,r1,r2,p,e,np.array([rng.gauss(0,1) for _ in range(n)]))) for _ in range(400))
    print(e,dict(c))
