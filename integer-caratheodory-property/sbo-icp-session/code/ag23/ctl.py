import itertools
K4=[0b111,0b110001,0b101010,0b011100]; T=[sum(1<<x for x in v) for v in itertools.combinations(range(6),3)]
k4=[b for b in T if b not in K4]; pr=[b for b in T if all(bin(b&q).count('1')==1 for q in (9,18,36))]
u13=[64,128,256]; f=lambda n,A,B: print(n,len(A),*A,len(B),*B)
f(6,k4,pr); f(9,[a|b for a in k4 for b in u13],[a|b for a in pr for b in u13])     # M(K4)+U(1,3) x pairs+U(1,3)
F=[sum(1<<x for x in v) for v in itertools.combinations(range(8),4)]
ag32=[b for b in F if (lambda e:e[0]^e[1]^e[2]^e[3])([x for x in range(8) if b>>x&1])]; f(8,ag32,[b for b in F if all(bin(b&(3<<2*i)).count('1')==1 for i in range(4))])
f(6,T,pr)
