import sys
def load(path='/Users/cassidy/Documents/Maths/sbo-icp-session/code/cand15b.txt'):
    L=open(path).read().split('\n'); n=int(L[0])
    B1=list(map(int,L[1].split()[2:])); B2=list(map(int,L[2].split()[2:]))
    C=sorted(set(B1)&set(B2)); V=[tuple((b>>i)&1 for i in range(n)) for b in C]
    return n,B1,B2,V
