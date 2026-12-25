import sys, time, itertools
sys.path.insert(0,'/Users/cassidy/Documents/Maths/sbo-icp-session/code/dim4')
import lib
from gpoly import *
from exD_load import load
# cube & cross-check vs lib.facets on random 0/1 sets
import random
rng=random.Random(3)
cube=list(itertools.product((0,1),repeat=4)); Q=Poly(cube); print('cube4 facets',len(Q.fac),'faces',len(Q.face_lattice()))
bad=0
for t in range(40):
    n=rng.choice([4,5]); pts=[v for v in itertools.product((0,1),repeat=n) if rng.random()<0.5]
    if len(pts)<n+1: continue
    Q=Poly(pts); d,_,fs=lib.facets(pts)
    A=set(Q.fac.keys()); B=set(F for _,_,F in fs)
    if A!=B or d!=Q.d: bad+=1; print('MISMATCH',pts)
print('random crosscheck mismatches',bad)
n,B1,B2,V=load(); t=time.time(); Q=Poly(V); print('exD dim',Q.d,'facets',len(Q.fac),time.time()-t)
t=time.time(); d,_,fs=lib.facets(V); print('lib facets',len(fs), set(Q.fac)==set(F for _,_,F in fs),time.time()-t)
