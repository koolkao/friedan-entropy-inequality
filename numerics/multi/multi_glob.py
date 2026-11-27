# m distributions on n points (Shannon): global search of D/(1-K) with every weight a_j >= amin (no entry floor),
# 60-digit re-evaluation of the best point. Usage: multi_glob.py n m seed starts amin
import numpy as np, mpmath as mp, sys
from scipy.optimize import minimize
n, m = int(sys.argv[1]), int(sys.argv[2]); rng = np.random.default_rng(int(sys.argv[3])); NS = int(sys.argv[4]); amin = float(sys.argv[5])
def lsm(v): return v - np.logaddexp.reduce(v)
def H(lp): return -(np.exp(lp)*lp).sum()
def parts(x):
    lX = [lsm(x[j*n:(j+1)*n]) for j in range(m)]
    w = np.exp(x[m*n:] - x[m*n:].max()); w /= w.sum(); a = amin + (1-m*amin)*w
    return lX, a
def f(x):
    lX, a = parts(x); lz = sum(aj*l for aj, l in zip(a, lX)); lK = np.logaddexp.reduce(lz); omk = -np.expm1(lK)
    if omk < 1e-8: return 1.0
    return (sum(aj*H(l) for aj, l in zip(a, lX)) - np.exp(2*lK)*H(lz - lK))/omk
best = (np.inf, None)
for s in range(NS):
    x0 = rng.normal(size=m*n+m)*rng.choice([0.5, 2, 6])
    o = minimize(f, x0, method='Nelder-Mead', options={'maxiter': 60000, 'xatol': 1e-11, 'fatol': 1e-16})
    o = minimize(f, o.x, method='Nelder-Mead', options={'maxiter': 60000, 'xatol': 1e-12, 'fatol': 1e-17})
    if o.fun < best[0]: best = (o.fun, o.x)
lX, a = parts(best[1]); mp.mp.dps = 60
X = [[mp.e**mp.mpf(t) for t in l] for l in lX]; X = [[t/sum(P) for t in P] for P in X]; am = [mp.mpf(t) for t in a]; am = [t/sum(am) for t in am]
Hm = lambda P: -sum(t*mp.log(t) for t in P)
z = [mp.fprod([X[j][i]**am[j] for j in range(m)]) for i in range(n)]; K = sum(z)
D = sum(am[j]*Hm(X[j]) for j in range(m)) - K**2*Hm([t/K for t in z])
print(f'n={n} m={m} amin={amin}: float min D/(1-K) {best[0]:.6g}; mp60 D/(1-K) {mp.nstr(D/(1-K), 10)}, K {mp.nstr(K, 8)}, a {np.round(a, 4)}')
for P in X: print('   X', [mp.nstr(t, 4) for t in P])
