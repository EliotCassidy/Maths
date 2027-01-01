"""Supplementary bounded check of Lemma 4 in onebase_REPORT.md: two or three distinct annihilated bases."""
from itertools import product
def fl(a,b): return a//b
F=[(a,b) for a in(-1,0,1) for b in(-1,0,1) if a or b]
def outside(c,p):
    for A,B in F:
        lo,hi=-10**6,10**6;ok=True
        for d,x,y in c:
            D=d-p[0];f=A*(x-p[1])+B*(y-p[2])+1
            if D==0: ok=f<=0
            elif D>0: lo=max(lo,-((-f)//D))
            else: hi=min(hi,(-f)//(-D))
            if lo>hi: ok=False
            if not ok: break
        if ok: return True
    return False
def missing(g):
    c=[tuple(sum(g[i][k] for i in range(3) if m>>i&1) for k in range(3)) for m in range(8)]
    cl=lambda p:tuple(t%2 for t in p)
    left=set(product((0,1),repeat=3))-{cl(p) for p in c}
    R=[range(min(p[k] for p in c),max(p[k] for p in c)+1) for k in range(3)]
    for p in product(*R):
        if not left: return False
        if cl(p) in left and not outside(c,p): left.discard(cl(p))
    return bool(left)
W=[(0,0),(1,0),(0,1),(1,1)]
n=0
for tr in ((0,1,2),(0,1,3),(0,2,3),(1,2,3)):
    for r in product(range(1,6),repeat=3):
        n+=1; assert not missing([(m,m*W[i][0],m*W[i][1]) for m,i in zip(r,tr)])
print("three bases:",n,"multiplicity patterns, none misses a class")
cnt={}
for w in((1,0),(0,1),(1,1),(1,-1)):
  for r1,r2 in product(range(1,5),repeat=2):
    for b,x,y in product(range(-4,5),range(-5,6),range(-5,6)):
      if x*w[1]==y*w[0]: continue
      g=[(r1,0,0),(r2,r2*w[0],r2*w[1]),(b,x,y)]
      if not missing(g): continue
      dg=w[0]*w[1]!=0; X,Y=x-b*w[0],y-b*w[1]
      perp=lambda p,q:abs(p)==abs(q)==1 and p*w[0]+q*w[1]==0
      A=dg and ((r2==1 and perp(x,y)) or (r1==1 and perp(X,Y)))
      B=dg and r1==r2==1 and b==0 and x*w[0]+y*w[1]==0
      C=r1==r2==1 and abs(b)==2 and (x-w[0])%2==0 and (y-w[1])%2==0
      assert A or B or C,(w,g)
      k=("tube" if A else "flat" if B else "rigid", "diag" if dg else "side"); cnt[k]=cnt.get(k,0)+1
print(cnt)
