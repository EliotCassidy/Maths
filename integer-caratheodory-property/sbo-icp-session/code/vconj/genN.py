import sys,random; sys.argv=['x','gg','0','0',sys.argv[1],sys.argv[2],sys.argv[3],sys.argv[4]]
cnt=int(sys.argv[6]); seed=int(sys.argv[7])
exec(open('gen18.py').read().split("g={'gg'")[0]); cnt=int(sys.argv[6]); rng=random.Random(int(sys.argv[7]))
# mixture: gammoids, sparse paving (any), V8-type, GF(2)/GF(3)/GF(5) random, direct extension
def linear(q):
    while True:
        V=[[rng.randrange(q) if rng.random()<.6 else 0 for _ in range(r)] for _ in range(n)]
        B=[]
        for c in itertools.combinations(range(n),r):
            M=[V[i][:] for i in c]; rk=0
            for col in range(r):
                pv=next((i for i in range(rk,r) if M[i][col]%q),None)
                if pv is None: break
                M[rk],M[pv]=M[pv],M[rk]; inv=pow(M[rk][col],-1,q)
                for i in range(rk+1,r):
                    f=M[i][col]*inv%q
                    if f: M[i]=[(x-f*y)%q for x,y in zip(M[i],M[rk])]
                rk+=1
            if rk==r: B.append(sum(1<<i for i in c))
        if len(B)>=6: return B
c=0
while c<cnt:
    t=rng.random()
    if t<.35: B=gam()
    elif t<.75: B=linear(rng.choice([2,2,3,5]))
    else: B=sgen.sparse_from_CH(n,r,sgen.random_sparse_CH(rng,n,r,rng.randint(1,8)))
    print(n,len(B),*B); c+=1
