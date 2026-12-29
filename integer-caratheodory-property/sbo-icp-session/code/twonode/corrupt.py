"""corrupt.py W LINE : single random corruptions of the tree of one case. Prints what check.cpp says. A changed set in a line P
gives another valid case split, and some weights are not needed, so a few changes of kind member and weight may pass."""
import os, random, subprocess, sys
from collections import Counter
here = os.path.dirname(os.path.abspath(__file__)); W = sys.argv[1]; h0, h1, p, v, _ = open(here + '/cases.txt').read().split('\n')[int(sys.argv[2]) - 1].split()
T = subprocess.run(['bash', here + '/tree.sh', W, v, h0, h1, p], capture_output=True, text=True).stdout.split('\n'); random.seed(1); out = Counter()
def pick(k, m=1): return random.choice([i for i, l in enumerate(T) if l[:1] == k and len(l.split()) > m])
for kind in ('none', 'leaf', 'weight', 'member', 'derived', 'pattern', 'missing'):
    for _ in range(1 if kind == 'none' else 4):
        t = T[:]
        if kind == 'leaf': t[pick('L')] = 'X'
        if kind == 'weight': i = pick('L', 5); w = t[i].split(); w[2 * random.randrange(1, len(w) // 2 + 1)] = '0'; t[i] = ' '.join(w)
        if kind == 'member': t[pick('P')] = f'P {random.randrange(7688)}'
        if kind == 'derived': i = pick('D', 5); w = t[i].split(); t[i] = ' '.join(w[:4] + [str((int(w[4]) + 1) % 7688)])
        if kind == 'pattern': w = t[0].split(); w[3] = '?' * len(p); t[0] = ' '.join(w)
        if kind == 'missing': del t[pick('L')]
        r = subprocess.run(['timeout', '60', W + '/check', '8', '4', here + '/y8.txt'], input='\n'.join(t), capture_output=True, text=True).stdout
        out[kind, 'OK' if r.startswith('OK') else 'FAIL'] += 1
print(dict(out))
