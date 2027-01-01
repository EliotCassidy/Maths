import itertools,sys
from fractions import Fraction as Q
import os; H=os.path.dirname(os.path.abspath(__file__))+'/../primpairs/'
D=H+'hardest.txt'
R=[s for s in range(512) if bin(s).count("1")==4]; dec=lambda h:[b for i,b in enumerate(R) if int(h,16)>>i&1]
T={l.split()[0]:l.split()[2] for l in open(H+'types9.txt')}
pc=lambda a:bin(a).count('1'); n=ok=okb=0
for l in open(D):
    t=l.split(); p=list(map(int,t[4:13])); x=[Q(round(float(v)*10**9),10**9) for v in t[16:25]]; e0=max(range(9),key=lambda i:min(x[i],1-x[i])); x[e0]+=4-sum(x)
    o=sorted(range(9),key=lambda i:x[i]); e=o[8]; f,g=o[0],o[1]; S=sum(1<<i for i in range(9) if i not in(e,f,g)); z={e:1-x[e],f:x[f],g:x[g]}
    if max(max(z.values()),max(abs(x[i]-Q(1,2)) for i in range(9) if S>>i&1))>Q(15,100): continue
    n+=1; M1=dec(T[t[1]]); M2=[sum(1<<p[i] for i in range(9) if s>>i&1) for s in dec(T[t[2]])]; C=sorted(set(M1)&set(M2))
    im=lambda b:((~b>>e)&1,b>>f&1,b>>g&1)
    # slack forms of F: for T in S: r_i'(T)*deg - x(T); and x_i
    forms=[]
    for M in(M1,M2):
        m=[b&S for b in M if b>>e&1 and not b>>f&1 and not b>>g&1]
        for A in range(1,512):
            if A&~S==0 and A!=S: forms.append((max(pc(b&A) for b in m),A))
    val=lambda r,A,y:r*1-sum(y[i] for i in range(9) if A>>i&1)
    dl=sum(z.values()); ok+=all(val(r,A,x)>=dl*max([r-pc(b&A) for b in C]) for r,A in forms) and all(x[i]>=dl for i in range(9) if S>>i&1)
    # direct: unimodular triple of images and bases u with remainder in cone F
    zz=(z[e],z[f],z[g]); by={}
    for b in C: by.setdefault(im(b),[]).append(b)
    vs=[v for v in by if any(v)]; found=False
    for tr in itertools.combinations(vs,3):
        a,b,c=tr; det=a[0]*(b[1]*c[2]-b[2]*c[1])-a[1]*(b[0]*c[2]-b[2]*c[0])+a[2]*(b[0]*c[1]-b[1]*c[0])
        if abs(det)!=1: continue
        cr=lambda p,q:(p[1]*q[2]-p[2]*q[1],p[2]*q[0]-p[0]*q[2],p[0]*q[1]-p[1]*q[0]); dot=lambda p,q:sum(i*j for i,j in zip(p,q))
        w=[dot(zz,cr(b,c))*det,dot(zz,cr(c,a))*det,dot(zz,cr(a,b))*det]
        if min(w)<0: continue
        for u in itertools.islice(itertools.product(*(by[v][:40] for v in tr)),20000):
            y=[x[i]-sum(w[k]*(u[k]>>i&1) for k in range(3)) for i in range(9)]; deg=1-sum(w)
            if min(y)>=0 and all(r*deg>=sum(y[i] for i in range(9) if A>>i&1) for r,A in forms): found=True; break
        if found: break
    okb+=found
print('points',n,'inside explicit radius',ok,'direct construction works',okb)
