from lib import *
from itertools import combinations
C4=cube_pts(4); print('4-cube facets',len(facets(C4)[2]), 'faces', len(faces(C4)))  # expect 8, 81-1=80
C3=cube_pts(3); print('3-cube faces',len(faces(C3)))  # 26 nonempty+? 8+12+6+1=27
# 6-subsets of 3-cube: f-vectors by orbit type
G=b_group(3); seen=set()
for S in combinations(C3,6):
    key=min(tuple(sorted(act(g,v) for v in S)) for g in G)
    if key in seen: continue
    seen.add(key)
    F=faces(list(key)); dims=[len(aff_data([key[i] for i in f])[1]) if len(f)>1 else 0 for f in F]
    M=set(C3)-set(key)
    print(sorted(M), 'f-vector', [dims.count(d) for d in range(4)])
