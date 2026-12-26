# balanced decomposition with q=2 (theorem BD) on hard faces incl. d=3, and the unequal split w=z+(w-z), z in aQ, z_e in {floor,ceil}(a w_e/N)
import sys; sys.path.insert(0,'..'); from bal import pts,C10
def split(V,a,N):
    A=pts(V,a); R=pts(V,N-a); Y=pts(V,N); bad=[]; import itertools
    for y in Y:
        o=[sorted({a*t//N,-(-a*t//N)}) for t in y]
        if not any(z in A and tuple(p-q for p,q in zip(y,z)) in R for z in itertools.product(*o)): bad.append(y)
    return len(Y),len(bad),bad[:2]
L=[('C10P',C10)]; c={4:0,5:0,6:0}
for l in open('f1.txt'):
    t=l.split(); D=int(t[1]); n=int(t[2])
    if t[0][0]=='h' and n<=(20 if D<6 else 19) and c[D]<(8 if D<6 else 6): c[D]+=1; L.append((t[0]+' D%d n%d'%(D,n),[tuple(int(x)>>j&1 for j in range(D)) for x in t[3:]]))
tot={}
for nm,V in L:
    r=[(a,N,)+split(V,a,N) for a,N in ((2,4),(3,6),(2,5),(3,7),(2,7)) if not(len(V[0])==6 and N>6)]
    if nm=='C10P': print(nm,r,flush=True)
    else:
        for a,N,k,b,e in r:
            q=tot.setdefault((a,N),[0,0,0]); q[0]+=1; q[1]+=k; q[2]+=b
            if b: print(nm,a,N,k,b,e,flush=True)
print({k:v for k,v in tot.items()},'(faces, points, points without such a split)')
