# Renyi version, n points, global search with a kept in [0.02, 0.98] and no entry floor (log-parametrized),
# objective D/(1-K) with 1-K >= 1e-8; starts: random, and near the 2-point uniform law (the local minimizer).
import numpy as np, mpmath as mp, sys
from scipy.optimize import minimize
g = float(sys.argv[1]); n = int(sys.argv[2]); rng = np.random.default_rng(int(sys.argv[3]) if len(sys.argv) > 3 else 7)
def lsm(v): return v - np.logaddexp.reduce(v)
def Hg(lp): return np.logaddexp.reduce(g*lp)/(1-g)
def f(x):
    lX = lsm(x[:n]); lY = lsm(x[n:2*n]); a = 0.02 + 0.96/(1+np.exp(-x[-1]))
    lz = a*lX + (1-a)*lY; lK = np.logaddexp.reduce(lz); omk = -np.expm1(lK)
    if omk < 1e-8: return 1.0
    return (a*Hg(lX) + (1-a)*Hg(lY) - np.exp(2*lK)*Hg(lz - lK))/omk
best = (np.inf, None)
for s in range(int(sys.argv[4]) if len(sys.argv) > 4 else 300):
    if s % 2: x0 = rng.normal(size=2*n+1)*rng.choice([0.5, 2, 5])
    else:
        base = np.full(n, -30.0); base[:2] = 0; x0 = np.concatenate([base + rng.normal(size=n)*0.3, base + rng.normal(size=n)*0.3, [rng.normal()]])
    o = minimize(f, x0, method='Nelder-Mead', options={'maxiter': 20000, 'xatol': 1e-11, 'fatol': 1e-16})
    if o.fun < best[0]: best = (o.fun, o.x)
x = best[1]; mp.mp.dps = 60; G = mp.mpf(g)
def norm(v): e = [mp.e**mp.mpf(t) for t in v]; s = sum(e); return [t/s for t in e]
X = norm(x[:n]); Y = norm(x[n:2*n]); a = mp.mpf(0.02 + 0.96/(1+np.exp(-x[-1])))
Hm = lambda P: mp.log(sum(t**G for t in P))/(1-G)
z = [u**a*w**(1-a) for u, w in zip(X, Y)]; K = sum(z)
D = a*Hm(X)+(1-a)*Hm(Y) - K**2*Hm([t/K for t in z])
print(f'g={g} n={n}: min D/(1-K) float {best[0]:.6g}; mp60 D/(1-K) {mp.nstr(D/(1-K), 10)}, K {mp.nstr(K, 10)}, a {mp.nstr(a, 6)}')
print('   X', [mp.nstr(t, 5) for t in X]); print('   Y', [mp.nstr(t, 5) for t in Y])
