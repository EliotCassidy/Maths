"""Joint annealing of (M1, p) for M2 = pairs (kept fixed), M1 strictly SBO at every step: minimise the V-objective of vqc.
usage: pairann.py lineno_in_best.txt seed minutes"""
import sys,json,random,time,math,subprocess,os
sys.path.insert(0,'lib'); from mops import *
ln,seed,minutes=int(sys.argv[1]),int(sys.argv[2]),float(sys.argv[3]); rng=random.Random(seed)
a=list(map(int,open(sys.argv[4] if len(sys.argv)>4 else 'best.txt').read().strip().split('\n')[ln].split())); n,k=a[0],a[1]; B1=a[2:2+k]; k2=a[2+k]; B2=a[3+k:3+k+k2]; w=a[3+k+k2:]
assert sbo(B1,n)
def move(n, B1, B2):
    """moves on M1 only (M2 = pairs partition kept fixed)"""
    B = B1; k = rng.random(); r = popc(B[0])
    if k < 0.5:
        a, b = rng.sample(range(n), 2); perm = list(range(n)); perm[a], perm[b] = b, a
        X = relabel(B, perm); return (n, X, B2, 'tr0')
    if k < 0.65:
        e = rng.randrange(n); D = delete(B, n, e)
        if popc(D[0]) != r: return None
        R = closure_rank_table(D, n - 1); Fl = [F for F in flats(D, n - 1, R) if 0 < R[F] < r]
        F = rng.choice(Fl + [(1 << (n - 1)) - 1]); X = principal_ext(D, n - 1, F, R)
        perm = [j if j < e else j + 1 for j in range(n - 1)] + [e]; X = relabel(X, perm)
        if X == B or not sbo(X, n): return None
        return n, X, B2, 'ext0'
    if k < 0.85:
        CH = circuit_hyperplanes(B, n)
        if not CH: return None
        X = relax(B, rng.choice(CH))
        if not sbo(X, n): return None
        return n, X, B2, 'rlx0'
    # tighten: remove one base (keeps a matroid only for special bases)
    for _ in range(30):
        b = rng.choice(B); X = [x for x in B if x != b]
        if is_matroid(X, n) and sbo(X, n): return n, X, B2, 'tgt0'
    return None

def ev(B1,B2,wd,it):
    s2=set(B2); V=[b for b in B1 if b in s2]
    if len(V)<8 or len(V)>45: return None
    w=[wd.get(b,1) for b in V]
    o=subprocess.run(['./vqc','anneal',str(rng.randrange(10**6)),str(it),'5','7'],input=' '.join(map(str,[n,len(B1),*B1,len(B2),*B2,*w]))+'\n',capture_output=True,text=True,env=dict(os.environ,HALF='1')).stdout
    if ' w=' not in o: return None
    x=o.split(); return float(x[3][5:]),int(x[4][6:]),('CAND' in o),dict(zip(V,map(int,o.split('w=')[1].split()))),x[1]
s2=set(B2); wd=dict(zip([b for b in B1 if b in s2],w)); cur=ev(B1,B2,wd,200); T=0.02; t0=time.time(); step=0; best=cur[0]; C=B1; print('start',cur[0],cur[1],flush=True)
while time.time()-t0<minutes*60:
    m=move(n,C,B2); step+=1
    if m is None: continue
    r=ev(m[1],B2,cur[3],250)
    if r is None: continue
    if r[2]:
        open('out/VCAND_%d_%d.txt'%(seed,step),'w').write(' '.join(map(str,[n,len(m[1]),*m[1],len(B2),*B2,*[r[3][b] for b in m[1] if b in s2]]))+'\n'); print('CAND',step,r[0],r[4],flush=True); break
    if r[0]<=cur[0] or rng.random()<math.exp((cur[0]-r[0])/T): cur=r; C=m[1]
    if r[0]<best:
        best=r[0]; open('out/pbest_%d.txt'%seed,'w').write(' '.join(map(str,[n,len(m[1]),*m[1],len(B2),*B2,*[r[3][b] for b in m[1] if b in s2]]))+'\n')
    T=max(.004,T*.99); print(step,m[3],round(r[0],3),r[1],r[4],'cur',round(cur[0],3),'best',round(best,3),round(time.time()-t0),flush=True)
