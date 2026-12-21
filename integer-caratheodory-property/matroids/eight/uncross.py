"""Uncrossing identity s_F+s_G = s_(F&G)+s_J+delta*k+w(J-(F|G)), J the closure of F|G, on all flats of the listed matroids."""
import sys,random
random.seed(1); N=8; n=0; hist={}
for line in open(sys.argv[1]):
    s=line.strip(); R=int(sys.argv[2]); T=[x for x in range(256) if bin(x).count('1')==R]; B=[t for t,c in zip(T,s) if c=='1']
    r=[max(bin(x&b).count('1') for b in B) for x in range(256)]
    cl=lambda x:sum(1<<e for e in range(N) if r[x|1<<e]==r[x]); F=sorted({cl(x) for x in range(256)})
    w=[random.randint(1,9) for _ in range(N)]; k=random.randint(1,40); W=lambda x:sum(w[e] for e in range(N) if x>>e&1); sl=lambda x:r[x]*k-W(x)
    for i,a in enumerate(F):
        for b in F[:i]:
            J=cl(a|b); d=r[a]+r[b]-r[a&b]-r[a|b]; assert d>=0 and (a&b) in F
            assert sl(a)+sl(b)==sl(a&b)+sl(J)+d*k+W(J&~(a|b)); n+=1; key=(r[a],r[b],d) if r[a]<=r[b] else (r[b],r[a],d); hist[key]=hist.get(key,0)+1
print('pairs of flats checked',n); print({k:v for k,v in sorted(hist.items()) if 0<k[0] and k[1]<R})
