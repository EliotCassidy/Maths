"""Generate test pairs. mk.py count seed outprefix : writes outprefix.in (pairs) and outprefix.txt (names, invariants).
Every M1 has an explicit non-gammoid minor (AG(2,3), P7 or V8: contract/delete sets re-verified as an equality of base sets);
pairs kept only if: both matroids connected, no common product separation (Theorem U does not apply), dim Q >= 7. SBO is checked separately (sbo.cpp)."""
import sys, random
from mlib import *
cnt,seed,out=int(sys.argv[1]),int(sys.argv[2]),sys.argv[3]; rg=random.Random(seed)
AG,V=ag23(),vamos(); P7=lines(7,[(0,1,2),(0,3,4),(1,3,5),(2,3,6),(4,5,6)]); m=lambda *x:sum(1<<i for i in x)
def pe(n,B,*Fl): return principal(n,B,m(*Fl))
C=freecoext(9,AG); D=[]                       # name,(n,B),(contract,delete),base matroid of the minor
def add(nm,nB,con,dele,ref):
    k,X=minor(nB[0],nB[1],con,dele); assert X==ref,nm; D.append((nm,)+nB)
add('C10=AG free coext',C,m(9),0,AG)
add('T4(AG+U23)',(12,trunc(dsum(9,AG,3,uniform(2,3))[1],4)),0,m(9,10,11),AG)
add('T4(AG+U22)',(11,trunc(dsum(9,AG,2,uniform(2,2))[1],4)),0,m(9,10),AG)
x=pe(10,C[1],0,1,2,9); add('C10+pe(0129)',x,m(9),m(10),AG); x2=pe(x[0],x[1],3,4,5,9); add('C10+pe+pe',x2,m(9),m(10,11),AG)
x=pe(9,AG,0,1); x=dsum(x[0],x[1],2,uniform(2,2)); add('T4(AG+pe(line)+U22)',(12,trunc(x[1],4)),0,m(9,10,11),AG)
x=pe(8,V,0,1,2,3); add('V8+pe(0123)',x,0,m(8),V); y=pe(x[0],x[1],0,1,4,5); add('V8+2pe',y,0,m(8,9),V); y=pe(x[0],x[1],2,8); add('V8+pe+pe(line)',y,0,m(8,9),V)
z=pe(y[0],y[1],4,6); add('V8+3pe',z,0,m(8,9,10),V)
x=(10,trunc(dsum(8,V,2,uniform(2,2))[1],5)); add('T5(V8+U22)',x,m(8),m(9),V)
x=twosum(7,P7,0,6,transversal([(0,1,2,3),(1,2,3,4),(3,4,5,0)]),0)     # elements 0..5 = P7 minus point 0; one element of the other part plays point 0
P7r=relabel(P7,[6,0,1,2,3,4,5]); w=next((c,d) for i in range(6,11) for c in range(1<<11) for d in ((0x7ff&~0x3f&~(1<<i)&~c),) if not c&(0x3f|1<<i) and minor(*x,c,d)[1]==P7r); add('P7 2sum T6',x,*w,P7r)
x=(11,trunc(dsum(7,P7,4,uniform(3,4))[1],5)); add('T5(P7+U34)',x,m(7,8),m(9,10),P7); x=(10,trunc(dsum(7,P7,3,uniform(2,3))[1],4)); add('T4(P7+U23)',x,m(7),m(8,9),P7)
D+=[(nm+' dual',n,dual(n,B)) for nm,n,B in list(D)]
def partner(n,r):
    k=rg.random()
    if k<.45:
        c=[d for d in D if d[1]==n and pc(d[2][0])==r]; d=rg.choice(c); return d[0],d[2]
    if k<.8:                                   # transversal
        while True:
            T=[tuple(x for x in range(n) if rg.random()<rg.choice([.35,.5])) for _ in range(r)]; B=transversal(T) if all(T) else [0]
            if pc(B[0])==r and len(B)>20: return 'transversal '+str(T).replace(' ',''),B
    while True:                                # partition with capacities
        L=[[] for _ in range(rg.randint(2,3))]
        for i in range(n): rg.choice(L).append(i)
        if min(map(len,L))<2: continue
        cp=[rg.randint(1,len(l)-1) for l in L]
        if sum(cp)==r: return 'partition '+str(L).replace(' ','')+str(cp).replace(' ',''),partition(L,cp)
if __name__=='__main__':
    fi=open(out+'.in','w'); ft=open(out+'.txt','w'); k=0; rej={}
    for nm,n,B in D: print('M1',nm,'n',n,'r',pc(B[0]),'bases',len(B),'comp',components(n,B),file=ft)
    while k<cnt:
        nm,n,A=rg.choice(D); r=pc(A[0]); q,B=partner(n,r); p=list(range(n)); rg.shuffle(p); B=relabel(B,p); Q=sorted(set(A)&set(B)); why=None
        if components(n,A)>1 or (components(n,B)>1 and not q.startswith('partition')): why='disconnected'
        elif len(Q)<8 or affdim(Q,n)<7: why='dim'
        elif common_product_seps(n,A,B): why='product separation'
        if why: rej[why]=rej.get(why,0)+1; continue
        print(n,len(A),*A,len(B),*B,file=fi); print(k,'|',nm,'|',q,'| perm',p,'| n',n,'r',r,'common',len(Q),'dim',affdim(Q,n),file=ft); k+=1
    print('rejected',rej,file=ft)
