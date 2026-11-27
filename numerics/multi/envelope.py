# The all-m statement on n points is  g(x) <= Phi(x)  on {S(x) <= 1}, Phi = lower convex envelope of H on
# M = {log-probability vectors}. Compute Phi_grid(x) >= Phi(x) by an LP over a grid of points of M; any x with
# Phi_grid(x) < g(x) would be a certified violation (for some finite m <= n+1). Report min (Phi_grid - g)/(1-K)
# and the support size of the optimal measure (how many distributions it uses).
import numpy as np, sys, itertools
from scipy.optimize import linprog
n = int(sys.argv[1]); N = int(sys.argv[2]); T = float(sys.argv[3]); NX = int(sys.argv[4]); rng = np.random.default_rng(int(sys.argv[5]))
ax = np.linspace(-T, T, N)
pts = np.array(list(itertools.product(ax, repeat=n-1)))
pts = np.hstack([pts, np.zeros((len(pts), 1))])
L = pts - np.logaddexp.reduce(pts, axis=1)[:, None]          # log-probability vectors
Hs = -(np.exp(L)*L).sum(axis=1)
def g(x): S = np.exp(x).sum(); P = np.exp(x)/S; return S**2*(-(P*np.log(P)).sum())
Aeq = np.vstack([L.T, np.ones(len(L))])
worst = (np.inf, None); sizes = {}
for t in range(NX):
    # random interior point: a random convex combination of 2-4 grid points (so it is in the hull)
    k = rng.integers(2, n+2); idx = rng.choice(len(L), k, replace=False); w = rng.dirichlet(np.ones(k))
    x = w @ L[idx]; K = np.exp(x).sum()
    if K > 1-1e-6: continue
    r = linprog(Hs, A_eq=Aeq, b_eq=np.append(x, 1), bounds=(0, None), method='highs')
    if r.status != 0: continue
    sup = int((r.x > 1e-9).sum()); sizes[sup] = sizes.get(sup, 0) + 1
    val = (r.fun - g(x))/(1-K)
    if val < worst[0]: worst = (val, x, K, r.fun, g(x), sup, r.x)
val, x, K, phi, gx, sup, lam = worst
print(f'n={n} grid {N}^{n-1} T={T}: min (Phi_grid - g)/(1-K) = {val:.6g} at K={K:.5f}, Phi={phi:.6g}, g={gx:.6g}, support {sup}; support sizes {sizes}')
for i in np.nonzero(lam > 1e-9)[0]: print('   weight', round(lam[i], 5), 'P', np.round(np.exp(L[i]), 5))
