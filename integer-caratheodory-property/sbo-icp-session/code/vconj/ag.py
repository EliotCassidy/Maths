import itertools,sys,time
sys.path.insert(0,'/Users/cassidy/Documents/Maths/sbo-icp-session/code')
from sbo_strict import is_sbo,is_matroid
pts=[(a,b) for a in range(3) for b in range(3)]
L=[c for c in itertools.combinations(range(9),3) if all(sum(pts[i][k] for i in c)%3==0 for k in (0,1))]
B=[sum(1<<i for i in c) for c in itertools.combinations(range(9),3) if c not in L]
print(len(L),is_matroid(B,9),is_sbo(B,9))
from fractions import Fraction as Fr
import importlib.util
spec=importlib.util.spec_from_file_location('gcov','gc.py'); g=importlib.util.module_from_spec(spec); spec.loader.exec_module(g)
for k in (0,1):
    t=time.time(); A=g.find_G(B,9,3,[Fr(1,3)]*9,k,tl=50); print(k,A,time.time()-t)
