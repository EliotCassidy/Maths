"""control for Program B: M1 = M(K4) instead of AG(2,3); the cube of the opposite-pairs partition matroid must give an exception that fails WUC"""
import z3_base as b, z3_cubes as c
K4=[(0,1,2),(0,4,5),(1,3,5),(2,3,4)]
col=lambda x,y,z: tuple(sorted((x,y,z))) in K4
for M in (b,c): M.colAG=col; M.LINES=K4
r=c.run(list(range(6)),('two',((0,1,3,4),(0,2,3,5))),'inc',0); print(r[0],r[1],r[2][-1:] )
