"""w13 helpers on top of code/pavpart/plib.py (not modified)."""
import sys, os, subprocess, itertools, random
sys.path.insert(0, '/Users/cassidy/Documents/Maths/sbo-icp-session/code/pavpart')
from plib import *
HERE13 = os.path.dirname(os.path.abspath(__file__))

def sbo_bases(B, n):
    inp = "%d %d\n" % (n, len(B)) + " ".join(map(str, B)) + "\n"
    return subprocess.run([os.path.join(HERE13, 'sbo')], input=inp, capture_output=True, text=True).stdout.strip()

def sparse_bases(n, r, CH):
    """bases of sparse paving matroid with circuit-hyperplanes CH (bitmasks, size r, pairwise |H&H'|<=r-2)"""
    S = set(CH)
    return [sum(1 << i for i in c) for c in itertools.combinations(range(n), r) if sum(1 << i for i in c) not in S]

def inst_sbo(inst, CHextra=()):
    """strict SBO of the sparse paving matroid whose CH are inst.X (+ extra non-M2-basis CH)"""
    return sbo_bases(sparse_bases(inst.n, inst.r, list(inst.X) + list(CHextra)), inst.n)

def random_code(spec, rng, tries=200):
    """random sparse family: M2-bases pairwise |x^x'|>=4"""
    tmp = Inst(spec, [])
    B = tmp.M2B[:]; X = []
    for _ in range(tries):
        x = rng.choice(B)
        if x in X: continue
        if all(pc(x ^ y) >= 4 for y in X): X.append(x)
    return X

def greedy_code(spec, rng, order=None):
    tmp = Inst(spec, []); B = tmp.M2B[:]; rng.shuffle(B); X = []
    for x in B:
        if all(pc(x ^ y) >= 4 for y in X): X.append(x)
    return X

FANO = [(0,1,5),(0,2,6),(1,3,6),(4,5,6),(1,2,4),(2,3,5),(0,3,4)]
def bm(t, off=0): return sum(1 << (i + off) for i in t)
