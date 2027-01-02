"""Exact: a point on five elements where one coordinate fails although no common base without loops exists and every base is at distance above one."""
from fractions import Fraction as F
from multiprocessing import Pool
from exact import splits, sets, idp
T=1038016231; D=[S for S in range(32) if T>>S&1]; V=sets(D,5); p=tuple(F(a,100) for a in (97,40,55,37,54))
def f(e): return splits(V,p,e)
if __name__=="__main__":
    S=set(D); print("bases",len(D),"decomposition in degrees 1 to 3:",idp(V,3)); print("bases without loops:",sum(all(X^1<<i not in S for i in range(5)) for X in D))
    print("least distance to a base:",min(sum(abs(a-b) for a,b in zip(p,v)) for v in V))
    with Pool(4) as P: print("point",*p,"| (saturated, not) for each coordinate:",*P.map(f,range(5)))
