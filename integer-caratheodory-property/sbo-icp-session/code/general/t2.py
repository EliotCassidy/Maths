import random, sys
from pav import *
from sbolib import sbo
rng=random.Random(int(sys.argv[1])); m=int(sys.argv[2]); N=int(sys.argv[3])
st={}
for t in range(N):
    X=random_code(m,rng,tries=rng.randint(3,40),fullN=False)
    if not X: continue
    n=cond_N(X,m); s=sbo(matroid_bases(X,m),2*m)[:6]
    st[(n,s)]=st.get((n,s),0)+1
print(st)
