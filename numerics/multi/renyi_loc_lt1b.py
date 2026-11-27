# Locate the most negative float local margin for gamma < 1 and recheck it at 40 digits (mpmath eigenvalues).
import numpy as np, sys, mpmath as mp
sys.argv = ['x', '3']
exec(open('renyi_loc2.py').read().split("print('n=2 p=0.5")[0])
rng = np.random.default_rng(3); worst = (np.inf, None, None)
for t in range(3000):
    n = rng.integers(2, 6); P = rng.dirichlet(np.ones(n)*rng.choice([0.1, 1, 5])); P = np.maximum(P, 1e-12); P /= P.sum()
    for g in [0.1, 0.3, 0.5, 0.7, 0.9, 0.99]:
        v = margin(P, g)
        if v < worst[0]: worst = (v, P, g)
v, P, g = worst; print('float margin', v, 'P', P, 'g', g)
mp.mp.dps = 40; Pm = [mp.mpf(t) for t in P]; Pm = [t/sum(Pm) for t in Pm]; G = mp.mpf(g); n = len(Pm)
Pg = [t**G for t in Pm]; s = sum(Pg); Pg = [t/s for t in Pg]; Hg = mp.log(s)/(1-G)
cov = lambda Q: mp.matrix([[ (Q[i] if i == j else 0) - Q[i]*Q[j] for j in range(n)] for i in range(n)])
A = (G/(1-G))*(G*cov(Pg) - cov(Pm)) + 2*Hg*cov(Pm)
# restrict to sum-zero directions: basis e_i - e_n
Bm = mp.matrix(n, n-1)
for i in range(n-1): Bm[i, i] = 1; Bm[n-1, i] = -1
Ar = Bm.T*A*Bm; Cr = Bm.T*cov(Pm)*Bm
L = mp.cholesky(Cr); Li = L**-1; Mm = Li*Ar*Li.T
ev = mp.eigsy(Mm)[0]
print('40-digit generalized eigenvalues (relative to Var_P):', [mp.nstr(e, 8) for e in ev])
