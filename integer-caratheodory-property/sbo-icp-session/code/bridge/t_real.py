import sys; sys.path.insert(0,'.')
import ex, realize14
for nm in ['A','B']:
    n,B1,B2=ex.ALL[nm](); C=sorted(set(B1)&set(B2)); V=[tuple((x>>j)&1 for j in range(4)) for x in C]
    r,B,it=realize14.realize(V,4); print(nm,'control',r,it,len(B) if B else None)
