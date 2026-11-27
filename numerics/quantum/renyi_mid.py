# Renyi gamma in (1, 2 log 2]: global search (n = 2, 3, 4), normalized by (1-K); also Renyi local coefficient at uniform n
import numpy as np, mpmath as mp, sys
from scipy.optimize import minimize
mp.mp.dps = 40
def coef_unif(n, g, a=mp.mpf('0.3'), e=mp.mpf(10)**-12):
    p = [mp.mpf(1)/n]*n; u = [1, -1] + [0]*(n-2); v = [-1, 1] + [0]*(n-2)
    X = [pi+e*ui for pi, ui in zip(p, u)]; Y = [pi+e*vi for pi, vi in zip(p, v)]
    H = lambda P: mp.log(sum(t**g for t in P))/(1-g)
    z = [x**a*y**(1-a) for x, y in zip(X, Y)]; K = sum(z)
    return (a*H(X)+(1-a)*H(Y)-K**2*H([t/K for t in z]))/e**2/(a*(1-a))
for n in [2, 3, 4, 8]:
    # find zero crossing in gamma
    f = lambda g: coef_unif(n, g)
    try: print('n', n, 'local threshold gamma at uniform:', mp.nstr(mp.findroot(f, 1.4), 10), ' (2 log 2 =', mp.nstr(2*mp.log(2), 10), ')')
    except Exception as ex: print(n, ex)
