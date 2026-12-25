# GC test for random SBO sparse paving matroids, many circuit-hyperplanes.  gc3.py n r seed count kmax
import sys,random,json,time,itertools
av=sys.argv; n,r,seed,cnt,kmax=map(int,av[1:6]); sys.path.insert(0,'/Users/cassidy/Documents/Maths/sbo-icp-session/code'); from sbo_strict import is_sbo
import importlib.util
spec=importlib.util.spec_from_file_location('gcov','gc.py'); g=importlib.util.module_from_spec(spec); spec.loader.exec_module(g)
rng=random.Random(seed); allr=[sum(1<<i for i in c) for c in itertools.combinations(range(n),r)]; pc=g.pc; c=0; seen=set()
while c<cnt:
    X=[]; L=allr[:]; rng.shuffle(L); mx=rng.choice([4,5,6,8,99])
    for b in L:
        if len(X)>=mx: break
        if all(pc(b&x)<=r-2 for x in X):
            Y=X+[b]
            if r==3:   # exclude K4: 4 triples inside a 6-set
                U=[x|b for x in X if pc(x&b)==1]
                if any(sum(1 for y in Y if y&~u==0)>=4 for u in U): continue
            X=Y
    deg=tuple(sorted(sum(x>>i&1 for x in X) for i in range(n))); inter=tuple(sorted(pc(a&b) for a,b in itertools.combinations(X,2)))
    if len(X)<4 or (deg,inter) in seen: continue
    B=[b for b in allr if b not in X]
    if not is_sbo(B,n): continue
    seen.add((deg,inter)); c+=1; t=time.time(); R=g.cover(B,n,kmax,rng=random.Random(seed),tl=60)
    print(json.dumps(dict(n=n,r=r,nX=len(X),X=X,res=R[0],nG=len(R[1]),t=round(time.time()-t,1),p=[str(x) for x in R[2]] if len(R)>2 else None,msg=str(R[-1])[:70] if R[0]!='GC' else '',pres=[(k,A) for k,A,_ in R[1]])),flush=True)
