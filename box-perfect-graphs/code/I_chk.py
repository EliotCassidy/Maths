import numpy as np
from I_pure3 import has_bad_proper_face, bad
cases=[([-4, -2, -1, -1, 5, 4, 3, -2, -3], [[1, 5, 7], [1, 2, 6], [0, 2, 4], [0, 3, 4], [4, 7, 8], [0, 5], [3, 5, 8], [3, 6, 7], [2, 5, 8]]),
([1, 1, -2, -2, 4, 3, -4, 1], [[0, 5, 6], [2, 3, 4], [1, 5, 6], [5, 6, 7], [0, 1, 2], [4, 6], [1, 2, 7], [0, 3, 7]]),
([-1, 2, -3, 1, 5, 2, -4, -2, 1], [[1, 2, 3], [2, 5, 8], [0, 8], [0, 4, 6], [0, 3], [1, 2, 8], [2, 4, 7], [2, 3, 5], [3, 7, 8], [1, 5, 6]])]
for d,T in cases:
    n=len(d); vecs=np.array([[1 if k in K else 0 for k in range(n)] for K in T])
    m=len(T)
    sol=np.linalg.lstsq(vecs.astype(float),np.ones(m),rcond=None)
    hyp=np.linalg.norm(vecs@sol[0]-1)<1e-8
    print(d,"hyperplane",hyp,"rank",np.linalg.matrix_rank(vecs),"m",m,"bad proper face:",has_bad_proper_face(vecs,tuple(range(m))) )
