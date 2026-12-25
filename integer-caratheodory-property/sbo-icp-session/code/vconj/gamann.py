"""Search a V failure with M1 an explicit GAMMOID (T/Z, T transversal with sets A on E+Z) and M2 = pairs. State: presentation. gamann.py m seed minutes k"""
import sys,random,time,math,subprocess,os,json,itertools
import importlib.util
spec=importlib.util.spec_from_file_location('gcov','gc.py'); g=importlib.util.module_from_spec(spec); spec.loader.exec_module(g)
m,seed,minutes,k=int(sys.argv[1]),int(sys.argv[2]),float(sys.argv[3]),int(sys.argv[4]); n=2*m; r=m; rng=random.Random(seed)
B2=[sum(1<<(i+m*s) for i,s in enumerate(ch)) for ch in itertools.product((0,1),repeat=m)]; s2=set(B2)
def ev(A,wd,it):
    B1=g.bases_TZ(A,n,r,k); V=[b for b in B1 if b in s2]
    if len(V)<m+2 or len(V)>45: return None
    w=[wd.get(b,1) for b in V]
    o=subprocess.run(['./vqc','anneal',str(rng.randrange(10**6)),str(it),str(max(4,m-1)),'7'],input=' '.join(map(str,[n,len(B1),*B1,len(B2),*B2,*w]))+'\n',capture_output=True,text=True,env=dict(os.environ,HALF='1')).stdout
    if ' w=' not in o: return None
    x=o.split(); return float(x[3][5:]),int(x[4][6:]),('CAND' in o),dict(zip(V,map(int,o.split('w=')[1].split()))),B1
cur=None; t0=time.time(); best=9; T=.03; st=0; A=None
while time.time()-t0<minutes*60:
    if cur is None or st>150:
        A=[sum(1<<j for j in range(r+k) if rng.random()<rng.choice((.25,.35,.5))) or 1 for _ in range(n+k)]; cur=ev(A,{},200); st=0; T=.03; continue
    A2=list(A)
    for _ in range(rng.choice((1,1,2))):
        i=rng.randrange(n+k)
        if rng.random()<.2: j=rng.randrange(n); A2[i],A2[j]=A2[j],A2[i]
        else: A2[i]^=1<<rng.randrange(r+k)
    if 0 in A2: continue
    x=ev(A2,cur[3],220)
    if x is None: st+=1; continue
    if x[2]:
        V=[b for b in x[4] if b in s2]; fn='out/VGAM_%d_%d.txt'%(m,seed); open(fn,'w').write(' '.join(map(str,[n,len(x[4]),*x[4],len(B2),*B2,*[x[3][b] for b in V]]))+'\n'); print('CAND',json.dumps(dict(A=A2,k=k)),round(time.time()-t0),flush=True); break
    if x[0]<cur[0]-1e-9: st=0
    else: st+=1
    if x[0]<=cur[0] or rng.random()<math.exp((cur[0]-x[0])/T): cur=x; A=A2
    if x[0]<best: best=x[0]; print('best',round(best,3),x[1],round(time.time()-t0),flush=True)
    T=max(.004,T*.99)
print('end',best)
