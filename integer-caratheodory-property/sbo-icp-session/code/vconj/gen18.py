# gen18.py kind seed count n r  -> instance lines on stdout
import sys,random,itertools,json
sys.path.insert(0,'/private/tmp/claude-501/s/818939804822/scratchpad/w18/lib')
import mats,mops,cert,sgen,gen,seeds16
kind,seed,cnt,n,r=sys.argv[1],*map(int,sys.argv[2:6]); rng=random.Random(seed)
pc=lambda x:bin(x).count('1')
def perm(B): p=list(range(n)); rng.shuffle(p); return sorted(sum(1<<p[i] for i in range(n) if b>>i&1) for b in B)
def out(A,B):
    C=set(A)&set(B)
    if len(C)<4: return False
    print(' '.join(map(str,[n,len(A),*sorted(A),len(B),*sorted(B)])),flush=True); return True
def gam():
    while True:
        k=rng.random()
        if k<.4: B=mats.gammoid(rng,n,r,rng.randint(0,4),rng.uniform(.2,.6))
        elif k<.7: B=gen.rand_transversal(rng,n,r)[0]
        elif k<.85: B=gen.rand_cotransversal(rng,n,r)[0]
        else: B=gen.rand_laminar_m(rng,n,r)[0]
        if B and pc(B[0])==r and len(B)>3: return B
def pairs(): return [sum(1<<x for x in c) for c in itertools.product(*[(i,i+n//2) for i in range(n//2)])]
def ext():   # non-gammoid SBO, non sparse-paving extension of V8 (n=9) or coextension-ish dual
    _,B,_=cert.vamos()
    while True:
        cur=B
        for m in range(8,n): cur=seeds16.random_extensions(cur,m,1,rng,maxgen=4)[0][1]
        if sgen.is_sparse_paving(cur,n) and rng.random()<.95: continue
        if mops.sbo(cur,n): return cur
def vam():
    _,B,_=cert.vamos(); return B
def rsp(): return sgen.M1_rsp(rng,n,r)[1]
g={'gg':(gam,gam),'gp':(gam,pairs),'eg':(ext,gam),'ee':(ext,ext),'er':(ext,rsp),'vv':(vam,vam),'vg':(vam,gam),'rr':(rsp,rsp),'rg':(rsp,gam),'rp':(rsp,pairs),'vp':(vam,pairs)}[kind]
c=0
while c<cnt:
    A=perm(g[0]()); B=perm(g[1]()); c+=out(A,B)
