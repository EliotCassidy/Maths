import random, time, sys
from pav import *
from sbolib import sbo
rng=random.Random(5); m=int(sys.argv[1])
for t in range(3):
    X=random_code(m,rng,tries=30)
    B=matroid_bases(X,m); t0=time.time(); r=sbo(B,2*m); print(len(X),len(B),r,round(time.time()-t0,1),flush=True)
