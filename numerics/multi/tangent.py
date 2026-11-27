# Tangent-plane certificate test: g(x) = S^2 H(softmax x), S = sum e^x.  For x with S(x) < 1, is
#   H(Y) >= g(x) + grad g(x) . (log Y - x)   for every probability vector Y ?
# If yes for all x, the m-distribution inequality follows for every m (Jensen with an affine minorant).
import numpy as np, sys
from scipy.optimize import minimize
rng = np.random.default_rng(int(sys.argv[1])); n = int(sys.argv[2]); N = int(sys.argv[3])
def g(x):
    S = np.exp(x).sum(); P = np.exp(x)/S; return S**2*(-(P*np.log(P)).sum())
def grad(x):
    e = np.exp(x); S = e.sum(); T = (e*x).sum(); return e*(2*S*np.log(S) - T - S*x)
worst = (np.inf, None)
for t in range(N):
    Z = rng.dirichlet(np.ones(n)*rng.choice([0.3, 1, 3])); K = rng.uniform(0.02, 0.999)
    x = np.log(K*Z); gx = g(x); mu = grad(x)
    def f(v):
        Y = np.exp(v - v.max()); Y /= Y.sum(); Y = np.maximum(Y, 1e-300)
        return -(Y*np.log(Y)).sum() - gx - mu @ (np.log(Y) - x)
    best = np.inf
    for s in range(6):
        v0 = x + rng.normal(size=n)*rng.choice([0.1, 1, 3]) if s else x.copy()
        o = minimize(f, v0, method='Nelder-Mead', options={'maxiter': 4000, 'xatol': 1e-10, 'fatol': 1e-14})
        best = min(best, o.fun)
    if best < worst[0]: worst = (best, (Z, K))
print('n', n, 'worst min_Y [H(Y) - tangent]', worst[0], 'at Z', np.round(worst[1][0], 5), 'K', worst[1][1])
