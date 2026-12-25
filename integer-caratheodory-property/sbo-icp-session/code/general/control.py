"""Negative controls for the exact coverage machinery: BGHMW (IDP, no unimodular cover) must give 'sat' for J;
the odd parity tetrahedron (non-IDP) must give sat; the m=5 parity class must give sat for PY."""
from menu import run
import itertools
L=open('cfdata/bghmw.txt').read().split('\n')
V=[tuple(map(int,l.split())) for l in L[1:11]]
run(V,'BGHMW')
T=[v for v in itertools.product((0,1),repeat=3) if sum(v)%2==0]; run(T,'tetra')
P5=[v for v in itertools.product((0,1),repeat=5) if sum(v)%2==1]; run(P5,'odd-parity-5cube',menus=('PY','SS','J'))
