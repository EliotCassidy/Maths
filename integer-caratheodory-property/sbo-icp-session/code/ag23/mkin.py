import sys,itertools
P=[(x,y) for x in range(3) for y in range(3)]
S=[int(c) for c in sys.argv[1]]
if sys.argv[1]=='012345' and len(sys.argv)>2: L=[(0,1,2),(0,4,5),(1,3,5),(2,3,4)]   # control M(K4)
else: L=[tuple(S.index(x) for x in l) for l in itertools.combinations(S,3) if all(sum(P[i][k] for i in l)%3==0 for k in (0,1))]
print(len(S),len(S),*[1<<i for i in range(len(S))],len(L),*[sum(1<<i for i in l) for l in L])
