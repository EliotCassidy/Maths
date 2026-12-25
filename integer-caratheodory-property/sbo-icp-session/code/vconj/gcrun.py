# gcrun.py kind seed count kmax : GC test on certified non-gammoid SBO matroids (V8 extensions), n
import sys,random,json,time
sys.argv,av=[sys.argv[0]],sys.argv
sys.path.insert(0,'lib'); import gc as _; import importlib.util
spec=importlib.util.spec_from_file_location('gcov','gc.py'); g=importlib.util.module_from_spec(spec); spec.loader.exec_module(g)
import cert,mops,seeds16,sgen
kind,seed,cnt,kmax,n=av[1],int(av[2]),int(av[3]),int(av[4]),int(av[5]); rng=random.Random(seed); done=set()
_,V8,_=cert.vamos(); c=0
while c<cnt:
    cur=V8
    for m in range(8,n): cur=seeds16.random_extensions(cur,m,1,rng,maxgen=5)[0][1]
    sp=sgen.is_sparse_paving(cur,n)
    if kind=='nsp' and sp: continue
    if kind=='sp' and not sp: continue
    ii=(len(cur),tuple(sorted(sum(b>>i&1 for b in cur) for i in range(n))))
    if ii in done or min(ii[1])==0: continue   # new degree sequence, no loops
    done.add(ii); s=mops.sbo(cur,n)
    if (kind!='nonsbo')!=bool(s): continue
    t=time.time(); R=g.cover(cur,n,kmax,rng=random.Random(seed),tl=40); c+=1
    print(json.dumps(dict(n=n,sbo=bool(s),sp=sp,nb=len(cur),res=R[0],nG=len(R[1]),t=round(time.time()-t,1),p=[str(x) for x in R[2]] if len(R)>2 else None,msg=str(R[-1])[:60] if R[0]!='GC' else '',B=cur,pres=[(k,A) for k,A,_ in R[1]])),flush=True)
