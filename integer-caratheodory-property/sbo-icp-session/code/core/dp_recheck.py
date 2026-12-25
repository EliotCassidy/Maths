import sys, json, numpy as np
sys.path.insert(0,'/private/tmp/claude-501/s/818939804822/scratchpad/w16')
import cert, mops, dp_avoid
f=json.load(open(sys.argv[1]))[int(sys.argv[2])]; M1,M2,p=f['M1'],f['M2'],np.array(f['p'])
CH=mops.circuit_hyperplanes(M1,9); X=[H for H in CH if H in set(M2)]
print('X',[[j for j in range(9) if H>>j&1] for H in X]); print('p(H)',[p[[j for j in range(9) if H>>j&1]].sum() for H in X])
R=cert.rank_table(M2,9); rng=np.random.default_rng(1)
for e in range(9):
    if not (1e-6<p[e]<1-1e-6): continue
    vs=dp_avoid.split_vertices(R,9,4,e,p,int(sys.argv[3]),rng)
    U=set()
    for q0,q1 in vs: U.add(tuple(np.round(np.concatenate([q0,q1]),6)))
    nav=0
    for q0,q1 in vs:
        ok=all((q1[[j for j in range(9) if H>>j&1]].sum()<=3-1e-7) if H>>e&1 else (q0[[j for j in range(9) if H>>j&1]].sum()<=3-1e-7) for H in X)
        nav+=ok
    print('e',e,'t',round(p[e],3),'distinct vertices',len(U),'avoiding',nav)
print('--- pure-vertex analysis')
for e in range(9):
    if not (1e-6<p[e]<1-1e-6): continue
    vs=dp_avoid.split_vertices(R,9,4,e,p,400,rng)
    pure0=pure1=0; seen=set()
    for q0,q1 in vs:
        key=tuple(np.round(np.concatenate([q0,q1]),6))
        if key in seen: continue
        seen.add(key)
        ok=all((q1[[j for j in range(9) if H>>j&1]].sum()<=3-1e-7) if H>>e&1 else (q0[[j for j in range(9) if H>>j&1]].sum()<=3-1e-7) for H in X)
        if not ok: continue
        i0=np.allclose(q0,np.round(q0),atol=1e-7); i1=np.allclose(q1,np.round(q1),atol=1e-7)
        pure0+=i0; pure1+=i1
    print('e',e,'avoiding distinct',len([1 for _ in [0]]), 'q0 integral',pure0,'q1 integral',pure1)
