import sys,random,numpy as np,vq; from fractions import Fraction as Fr; from scipy.optimize import linprog
a=list(map(int,open(sys.argv[1]).read().split())); n=a[0];k=a[1];B1=a[2:2+k];k2=a[2+k];B2=a[3+k:3+k+k2];w=a[3+k+k2:];V=[b for b in B1 if b in set(B2)];D=sum(w)
A=np.array([[b>>i&1 for i in range(n)]+[1] for b in V],float).T; b=A@(np.array(w)/D); pe=[Fr(sum(x for x,bb in zip(w,V) if bb>>i&1),D) for i in range(n)]
rng=np.random.default_rng(1); st={}; ex=None
for _ in range(300):
    r=linprog(rng.normal(size=len(V)),A_eq=A,b_eq=b,bounds=(0,None),method='highs'); S=[i for i in range(len(V)) if r.x[i]>1e-9]
    vec=[[V[i]>>j&1 for j in range(n)]+[1] for i in S]; ind=vq.index(vec); st[ind]=st.get(ind,0)+1
    if ind==1 and ex is None:
        rows=[[Fr(v[j]) for v in vec]+[(pe+[Fr(1)])[j]] for j in range(n+1)]; R,piv=vq.rref(rows)
        if piv==list(range(len(S))): c=[R[q][-1] for q in range(len(S))]; 
        if min(c)>0: ex=([V[i] for i in S],[str(x) for x in c])
print('simplices through p, index histogram',st); print('exact saturated simplex:',ex)
print('dim Q',np.linalg.matrix_rank(A)-1)
