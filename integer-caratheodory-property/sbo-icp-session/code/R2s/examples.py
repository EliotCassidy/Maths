"""Example pairs (n, B1, B2, names): A, B (rainbow, M2 = pairs a_i b_i), D = cand15b, cf11, cf13a, cf13b."""
import itertools
from lib9 import *
GEN = '/Users/cassidy/Documents/Maths/sbo-icp-session/code/general/'
def _load(path):
    L = open(path).read().split('\n'); n = int(L[0])
    return n, list(map(int, L[1].split()[2:])), list(map(int, L[2].split()[2:]))
def exA():
    names = ['a1', 'a2', 'a3', 'a4', 'b1', 'b2', 'b3', 'b4']
    nb = "a1a2a3a4 a1a2a3b1 a1a2a3b2 a1a2a3b3 a1a2a3b4 a1a2b2b3 a1a2b2b4 a1a2b3b4 a1a3b2b3 a1a3b2b4 a1a3b3b4 a1a4b2b3 a1b1b2b3 a1b2b3b4 a2a3b2b3 a2a3b2b4 a2a3b3b4 a2a4b3b4 a2b1b3b4 a2b2b3b4 a3a4b1b2 a3b2b3b4".split()
    nbm = set(sum(1 << names.index(s[i:i + 2]) for i in (0, 2, 4, 6)) for s in nb)
    A = [x for x in (sum(1 << i for i in c) for c in itertools.combinations(range(8), 4)) if x not in nbm]
    P = [sum(1 << (i + 4 * s) for i, s in enumerate(ch)) for ch in itertools.product([0, 1], repeat=4)]
    return 8, A, P, names
def exB():
    names = ['a1', 'a2', 'a3', 'a4', 'b1', 'b2', 'b3', 'b4']
    CH = [0b11110000] + [(0b1111 & ~(1 << i)) | (1 << (4 + i)) for i in range(4)]
    Bm = [x for x in (sum(1 << i for i in c) for c in itertools.combinations(range(8), 4)) if x not in CH]
    P = [sum(1 << (i + 4 * s) for i, s in enumerate(ch)) for ch in itertools.product([0, 1], repeat=4)]
    return 8, Bm, P, names
def exD(): n, a, b = _load('/Users/cassidy/Documents/Maths/sbo-icp-session/code/cand15b.txt'); return n, a, b, [str(i) for i in range(n)]
def cf(tag): n, a, b = _load(GEN + 'pyfail_%s.txt' % tag); return n, a, b, [str(i) for i in range(n)]
ALL = {'A': exA, 'B': exB, 'D': exD, 'cf11': lambda: cf('cf11'), 'cf13a': lambda: cf('cf13a'), 'cf13b': lambda: cf('cf13b')}
