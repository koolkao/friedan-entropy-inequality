# Exact local (second-order) condition for the Renyi version at X = Y = P (derived in NOTES.md):
#   along X = P^{(1-a) e s}, Y = P^{-a e s} (Z = P exactly), D / (e^2 a(1-a)) -> D2/2 + Var_P(s) H_g(P),
#   D2 = (g/(1-g)) [g Var_{P_g}(s) - Var_P(s)],  P_g = escort P^g / sum P^g.
# So the local condition is  min_s { (g/(1-g)) [g Var_{P_g}(s) - Var_P(s)] + 2 Var_P(s) H_g(P) } >= 0,
# a generalized eigenvalue problem. Scan random P (n = 2..5) and report the smallest local threshold.
import numpy as np, sys
from scipy.linalg import eigh
from scipy.optimize import brentq, minimize
rng = np.random.default_rng(int(sys.argv[1]))
def cov(P, n):
    C = np.diag(P) - np.outer(P, P); return C
def margin(P, g):
    n = len(P); Pg = P**g/(P**g).sum(); Hg = np.log((P**g).sum())/(1-g)
    A = (g/(1-g))*(g*cov(Pg, n) - cov(P, n)) + 2*Hg*cov(P, n)
    B = cov(P, n) + np.ones((n, n))  # positive definite; A kills constants (A 1 = 0)
    return eigh(A, B, eigvals_only=True)[0]
def thr(P):
    gs = np.linspace(1.001, 8, 400); ms = [margin(P, g) for g in gs]
    for i in range(len(gs)-1):
        if ms[i] >= -1e-13 and ms[i+1] < -1e-13: return brentq(lambda g: margin(P, g)+1e-14, gs[i], gs[i+1])
    return np.inf
print('n=2 p=0.5 threshold', thr(np.array([0.5, 0.5])), '2log2', 2*np.log(2))
for n in [2, 3, 4, 5]:
    best = (np.inf, None)
    for t in range(3000 if n > 2 else 400):
        P = rng.dirichlet(np.ones(n)*rng.choice([0.2, 1, 5])) if n > 2 else np.array([p := rng.uniform(0.01, 0.99), 1-p])
        P = np.maximum(P, 1e-12); P /= P.sum(); T = thr(P)
        if T < best[0]: best = (T, P)
    # polish
    f = lambda v: thr(np.maximum(np.exp(v-v.max())/np.exp(v-v.max()).sum(),1e-9))
    o = minimize(f, np.log(best[1]), method='Nelder-Mead', options={'xatol': 1e-9, 'fatol': 1e-12, 'maxiter': 3000})
    print('n', n, 'min local threshold', o.fun, 'at P', np.round(np.exp(o.x)/np.exp(o.x).sum(), 6))
# gamma < 1: any local failure?
worst = np.inf
for t in range(3000):
    n = rng.integers(2, 6); P = rng.dirichlet(np.ones(n)*rng.choice([0.1, 1, 5])); P = np.maximum(P, 1e-12); P /= P.sum()
    for g in [0.1, 0.3, 0.5, 0.7, 0.9, 0.99]:
        worst = min(worst, margin(P, g))
print('gamma<1: min local margin', worst)
