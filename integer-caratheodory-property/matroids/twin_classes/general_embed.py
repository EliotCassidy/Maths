"""general_embed.py seconds seed embed: on random concrete pairs of grids and targets, check that a base through one of the two lightest elements of R is removable; with probability embed also check that the concrete data satisfy the relaxation of general.py."""
import sys,random,itertools as I,time
from fractions import Fraction as Q
secs,seed,embed=float(sys.argv[1]),int(sys.argv[2]),float(sys.argv[3]); rnd=random.Random(seed); t0=time.time()
if embed:
    from general import *
    from fractions import Fraction as Q
    V=lambda x:RealVal(str(x))
def grid(q):
    while 1:
        mc,md=rnd.randint(1,5),rnd.randint(1,5); sp=rnd.choice((0,0,.1,.3)); g=[rnd.choice(('PZ','ZP','ZZ')) if rnd.random()<sp else (rnd.randint(1,mc),rnd.randint(1,md)) for _ in range(q)]
        pt={x for x in g if type(x) is tuple}
        if not any(a[0]!=d[0] and a[1]!=d[1] and (a[0],d[1]) in pt and (d[0],a[1]) in pt for a in pt for d in pt): return g
def ind(g,z,r,s): return g[r][z]!='P'!=g[s][z] and g[r][z]!=g[s][z]
def facets(g,w,h,k):
    """(slack, rank, elements of R, specials) from the rank inequalities"""
    R=range(len(g)); F=[]
    for p in set(g): 
        if type(p) is tuple: F.append((1,{r for r in R if g[r]==p},()))
    Z={r for r in R if type(g[r]) is str}
    if Z: F.append((1,Z,()))
    for z in (0,1):
        Pz={r for r in R if g[r][z]=='P'}; F.append((1,Pz,(z,)))
        for l in {g[r][z] for r in R}-{'P','Z'}: F.append((2,Pz|{r for r in R if g[r][z]==l},(z,)))
    return [(r*k-sum(w[e] for e in f)-sum(h[z] for z in s),r,f,s) for r,f,s in F]
n=ne=0; st={}
while time.time()-t0<secs:
    q=rnd.choice((7,7,7,8,9,10,13)); g=(grid(q),grid(q)); C=[(r,s,z,y) for r,s in I.combinations(range(q),2) for z in (0,1) if ind(g[0],z,r,s) for y in (0,1) if ind(g[1],y,r,s)]
    if len({e for c in C for e in c[:2]})<q or len({c[2] for c in C})<2 or len({c[3] for c in C})<2: continue
    for _ in range(20):
        # a few heavy bases plus a light cover of all elements: this creates critical lines
        w=[Q(0)]*q; h=[[Q(0)]*2,[Q(0)]*2]; k=Q(0); big=rnd.choice((1,3,10,40))
        B=[(c,rnd.randint(1,big)) for c in rnd.sample(C,min(len(C),rnd.randint(1,4)))]; miss=set(range(q))-{e for c,_ in B for e in c[:2]}
        while miss: e=rnd.choice(sorted(miss)); c=rnd.choice([c for c in C if e in c[:2]]); B.append((c,rnd.choice((1,1,1,2)))); miss-=set(c[:2])
        for (r,s,z,y),m in B: w[r]+=m; w[s]+=m; h[0][z]+=m; h[1][y]+=m; k+=m
        F=[facets(g[i],w,h[i],k) for i in (0,1)]
        if min(min(x) for x in h)==0 or min(f[0] for x in F for f in x)<=0: continue   # interior targets only
        n+=1; o=sorted(range(q),key=lambda e:w[e]); ok=0
        for r,s,z,y in C:
            if not {r,s}&set(o[:2]): continue
            d=[(x,rk-len({r,s}&f)-sum(t in S for t in ((z,),(y,))[i])) for i in (0,1) for x,rk,f,S in F[i]]
            a=min([w[r],w[s],h[0][z],h[1][y]]+[x for x,e in d if e==1])
            if all(x>=e*a for x,e in d): ok=1; break
        if not ok: print('FAILS',g,w,h,k); sys.exit(1)
        ties=len(set(w))<q
        if embed and rnd.random()<embed:
            ne+=1; j=2; S,av,kv,out,_=build(2,7,4,1,1,1,0); S.add([av[i]==V(w[o[i]]/k) for i in (0,1)]); rest=o[2:]; a2=w[o[1]]; exp=[]
            for i in (0,1):
                p,nb,gv,x,at,sl=out[i]; S.add(*[gv[z]==V(h[i][z]/k) for z in (0,1)]); lab=[{},{}]; G=g[i]
                for z in (0,1):
                    ls={l:next(f[0] for f in F[i] if f[1]==2 and f[3]==(z,) and any(G[r][z]==l and r in f[2] for r in range(q))) for l in {G[r][z] for r in range(q)}-{'P','Z'}}
                    nm={}
                    for t in (0,1):
                        l=G[o[t]][z]; nm.setdefault(l,('N',t)) if l not in 'PZ'.split() and l not in ('P','Z') else None
                    ex=sorted([l for l in ls if l not in nm and ls[l]<2*a2],key=lambda l:ls[l]); st[len(ex)]=st.get(len(ex),0)+1
                    for l in ls: lab[z][l]=nm.get(l) or (('E',ex.index(l)) if l in ex else ('O',0))
                    lab[z]['P']=('P',0); lab[z]['Z']=('Z',0); S.add([Bool(f'ex{i}{z}{e}')==(e<len(ex)) for e in range(4)])
                    for t in (0,1): S.add(at[z][t][lab[z][G[o[t]][z]]])
                val={}
                for r in rest: u=(lab[0][G[r][0]],lab[1][G[r][1]]); val[u]=val.get(u,0)+w[r]/k
                S.add([v==V(val.get(u,0)) for u,v in x.items()])
                # direct test of badness of (o[t],s) with threshold w[o[t]] on this side
                def bad(t,s):
                    r=o[t]
                    for z in (0,1):
                        if ind(G,z,r,s) and all(not(f[1]==2 and f[3]==(1-z,) and not {r,s}&f[2] and f[0]<2*w[r] and f[0]<2*h[i][z]) for f in F[i]): return 0
                    return 1
                e=[Q(0)]*4
                for r in rest: e[bad(0,r)+2*bad(1,r)]+=w[r]/k
                S.add([a==V(b) for a,b in zip(p,e)]); S.add(nb[0,1]==bool(bad(0,o[1])))
            if S.check()!=sat: print('MODEL REJECTS',g,w,h,k); sys.exit(1)
print('seed',seed,'targets',n,'embedded',ne,'extra critical lines',dict(sorted(st.items())))
