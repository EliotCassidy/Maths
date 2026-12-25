# gencap.py file ncapsmin seed count mode(sbo/k4) : N from file, random cap families X in B(N), pairwise |cap|<=r-2, M1 = sparse paving with CHs X
import sys,random; sys.path.insert(0,'/Users/cassidy/Documents/Maths/sbo-icp-session/code'); from sbo_strict import is_sbo; import itertools
fn,mn,seed,cnt,mode=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]),int(sys.argv[4]),sys.argv[5]; rng=random.Random(seed); L=[list(map(int,l.split())) for l in open(fn)]
c=0;tr=0
while c<cnt and tr<50*cnt:
    tr+=1; l=rng.choice(L); n=l[0];B=l[2:];r=bin(B[0]).count('1'); X=[]; 
    for b in rng.sample(B,len(B)):
        if all(bin(b&x).count('1')<=r-2 for x in X): X.append(b)
        if len(X)>=mn+rng.randint(0,2): break
    if len(X)<mn or len(B)-len(X)<4: continue
    M=[sum(1<<i for i in s) for s in itertools.combinations(range(n),r)]; M=[b for b in M if b not in X]
    s=is_sbo(M,n)
    if s!=(mode=='sbo'): continue
    print(n,len(B),*B,len(X),*X); c+=1
