import sys; sys.path.insert(0,'..'); from bal import test
k=0
for l in open('f1.txt'):
    t=l.split(); D=int(t[1]); n=int(t[2])
    if t[0][0]!='h' or D!=5 or n>13: continue
    V=[tuple(int(x)>>j&1 for j in range(D)) for x in t[3:]]; b=test(V,2,2,t[0]+' n%d'%n)+test(V,2,3,t[0]); k+=1
    if k>=9: break
