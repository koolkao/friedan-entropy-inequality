# Renyi / Tsallis analogues:  a H_g(X) + (1-a) H_g(Y) >= K^2 H_g(Z) ?  search with D/(1-K) normalization, floor 1e-7,
# then verify the best point at 50 digits.
import numpy as np, mpmath as mp, sys
from scipy.optimize import minimize
kind = sys.argv[1]; g = float(sys.argv[2]); n = int(sys.argv[3]); rng = np.random.default_rng(int(1000*g)+n)
FL = 1e-7
def sm(v): w = np.exp(v - v.max()); return FL + (1-len(v)*FL)*w/w.sum()
def HH(p):
    if kind == 'renyi': return np.log((p**g).sum())/(1-g)
    return (1-(p**g).sum())/(g-1)
def f(v):
    X = sm(v[:n]); Y = sm(v[n:2*n]); a = 0.005 + 0.99/(1+np.exp(-v[-1]))
    z = X**a*Y**(1-a); K = z.sum()
    if K > 1-1e-10: return 1.0
    return (a*HH(X)+(1-a)*HH(Y) - K**2*HH(z/K))/(1-K)
best = (np.inf, None)
for s in range(80):
    o = minimize(f, rng.normal(size=2*n+1)*rng.choice([0.5, 2, 6]), method='Nelder-Mead', options={'maxiter': 20000, 'fatol': 1e-15, 'xatol': 1e-11})
    if o.fun < best[0]: best = (o.fun, o.x)
v = best[1]; X = sm(v[:n]); Y = sm(v[n:2*n]); a = 0.005 + 0.99/(1+np.exp(-v[-1]))
mp.mp.dps = 50; G = mp.mpf(g)
Xm = [mp.mpf(t) for t in X]; Xm = [t/sum(Xm) for t in Xm]; Ym = [mp.mpf(t) for t in Y]; Ym = [t/sum(Ym) for t in Ym]; am = mp.mpf(a)
def Hm(P):
    s = sum(t**G for t in P); return mp.log(s)/(1-G) if kind == 'renyi' else (1-s)/(G-1)
z = [x**am*y**(1-am) for x, y in zip(Xm, Ym)]; K = sum(z)
D = am*Hm(Xm)+(1-am)*Hm(Ym) - K**2*Hm([t/K for t in z])
print(f'{kind} g={g} n={n}: min D/(1-K) float {best[0]:.6g}; mp50 D = {mp.nstr(D, 12)}, K = {mp.nstr(K, 8)}, a = {a:.4f}, X = {np.round(X, 6)}, Y = {np.round(Y, 6)}')
