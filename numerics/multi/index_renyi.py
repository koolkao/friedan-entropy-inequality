# Does g_r(x) = S^2 H_r(softmax x) (Renyi order r) also have Hessian index <= 1?  (Then the m-distribution Renyi
# version would reduce to m = 2 by the same maximum principle.)  Finite-difference Hessian at S = 1, float64.
import numpy as np, sys
rng = np.random.default_rng(1)
def gr(x, r):
    S = np.exp(x).sum(); P = np.exp(x)/S
    H = -(P*np.log(P)).sum() if r == 1 else np.log((P**r).sum())/(1-r)
    return S**2*H
def hess(x, r, h=1e-4):
    n = len(x); E = np.eye(n); Hm = np.zeros((n, n))
    for i in range(n):
        for j in range(n):
            Hm[i, j] = (gr(x+h*(E[i]+E[j]), r) - gr(x+h*(E[i]-E[j]), r) - gr(x-h*(E[i]-E[j]), r) + gr(x-h*(E[i]+E[j]), r))/(4*h*h)
    return Hm
for r in [0.3, 0.7, 1.0, 1.2]:
    mx = 0
    for t in range(3000):
        n = rng.integers(2, 7); P = rng.dirichlet(np.ones(n)*rng.choice([0.2, 1, 4])); P = np.maximum(P, 1e-6); P /= P.sum()
        ev = np.linalg.eigvalsh(hess(np.log(P), r)); mx = max(mx, int((ev < -1e-6*np.abs(ev).max()).sum()))
    print('Renyi order', r, 'max number of negative Hessian eigenvalues', mx)
