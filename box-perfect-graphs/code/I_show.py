import sys, random
import sympy as sp
from I_explore import *
random.seed(int(sys.argv[1])); N=int(sys.argv[2])
mins=[l.split()[0] for m in (6,8,10) for l in open("../data/k4f_minimal_%d.txt"%m)]
shown=0
for it in range(N):
    s=random.choice(mins[:7])
    n0,a0=g6_decode(s)
    r=random_k4f_perfect_ext(n0,a0,random.randint(1,2))
    if r is None: continue
    n,adj=r
    st,info,Q=analyse(n,adj,open('/dev/null','w'))
    for cl,(T,bad,simp) in info.items():
        if bad and not simp:
            M=sp.Matrix([[(Q[c]>>v)&1 for v in range(n)] for c in T])
            dep=M.T.nullspace()
            sets=lambda c:''.join(str(v) for v in range(n) if Q[c]>>v&1)
            print("G",g6_encode(n,adj),"n",n,"edges",[(u,v) for u in range(n) for v in range(u+1,n) if adj[u]>>v&1])
            print("  T:",[sets(c) for c in T])
            for d in dep: print("  dep:",{sets(T[i]):d[i] for i in range(len(T)) if d[i]!=0})
            above=[c2 for c2 in info if c2!=cl and c2&cl==cl]
            covers=[c2 for c2 in above if not any(c3!=c2 and c3&cl==cl and c2&c3==c3 and c3!=cl for c3 in above)]
            for c2 in covers:
                T2=info[c2][0]
                print("   cover",'BAD' if info[c2][1] else 'good','simp' if info[c2][2] else 'NS',"removed",[sets(c) for c in T if c not in T2])
            shown+=1
            break
    if shown>=int(sys.argv[3]): break
