# gamma < 1: the exact local condition (renyi_loc2.py margin) on random P, n <= 5.
import numpy as np, sys
sys.argv = ['x', '3']
exec(open('renyi_loc2.py').read().split("print('n=2 p=0.5")[0])
rng = np.random.default_rng(3); worst = np.inf
for t in range(3000):
    n = rng.integers(2, 6); P = rng.dirichlet(np.ones(n)*rng.choice([0.1, 1, 5])); P = np.maximum(P, 1e-12); P /= P.sum()
    for g in [0.1, 0.3, 0.5, 0.7, 0.9, 0.99]: worst = min(worst, margin(P, g))
print('gamma<1: min local margin over 3000 random P, n<=5:', worst)
