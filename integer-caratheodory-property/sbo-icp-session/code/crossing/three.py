"""Look for simultaneous recovered pair equations with three omitted types."""
from itertools import combinations
from two import run

if __name__ == '__main__':
    run([(0, 3)]*2+[(0, 1)]*2+[(1, 2)]*2+[(2, 4)]*2, 20,
        special=True, exceptions=3)
    run(list(combinations(range(3), 2))*2, 5, exceptions=3)
    run(list(combinations(range(5), 2)), 3, exceptions=3)
