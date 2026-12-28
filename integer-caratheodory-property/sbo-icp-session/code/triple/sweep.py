"""Finite four-omission tests on two wired graphs. Recovery checked at every split."""
from itertools import combinations
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'crossing'))
from two import run

if __name__ == '__main__':
    run(list(combinations(range(5), 2)), 3, exceptions=4)
    run([(0, 1), (1, 2), (2, 3), (3, 0)]*2, 4, exceptions=4)
