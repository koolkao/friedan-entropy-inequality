# Index test: how many negative eigenvalues does the Hessian of g(x) = S^2 H(softmax x) have on {S <= 1}?
# If at most ONE everywhere, the m-distribution inequality follows from m = 2 by a maximum principle on faces.
import numpy as np, sys
rng = np.random.default_rng(int(sys.argv[1])); n = int(sys.argv[2]); N = int(sys.argv[3])
def hess(x):
    # g = S^2 log S - S T,  S = sum e^x, T = sum e^x x.  Analytic Hessian.
    e = np.exp(x); S = e.sum(); T = (e*x).sum()
    dS = e; dT = e*(x+1)
    d2S = np.diag(e); d2T = np.diag(e*(x+2))
    # f(S,T) = S^2 log S - S T
    fS = 2*S*np.log(S) + S - T; fT = -S
    fSS = 2*np.log(S) + 3; fST = -1.0; fTT = 0.0
    Hm = fSS*np.outer(dS, dS) + fST*(np.outer(dS, dT) + np.outer(dT, dS)) + fS*d2S + fT*d2T
    return Hm
cnt = {}; worst2 = (np.inf, None)
for t in range(N):
    Z = rng.dirichlet(np.ones(n)*rng.choice([0.05, 0.3, 1, 3])); Z = np.maximum(Z, 1e-300); Z /= Z.sum()
    K = rng.choice([rng.uniform(0, 1), 1-10**rng.uniform(-8, -1), 10**rng.uniform(-6, 0)])
    x = np.log(K*Z); ev = np.linalg.eigvalsh(hess(x)); ev = ev/np.abs(ev).max()
    k = int((ev < -1e-12).sum()); cnt[k] = cnt.get(k, 0) + 1
    if len(ev) > 1 and ev[1] < worst2[0]: worst2 = (ev[1], Z, K)
print('n', n, 'counts of #negative eigenvalues:', dict(sorted(cnt.items())), ' min 2nd eigenvalue (normalized)', worst2[0])
if worst2[0] < 0: print('  at Z', np.round(worst2[1], 6), 'K', worst2[2])
