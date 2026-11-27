# (1) check the pair-move derivative formula at 50 digits; (2) minimize C/norm over comonotone pairs (Nelder-Mead).
import numpy as np, mpmath as mp, sys
from scipy.optimize import minimize
mp.mp.dps = 50
rng = np.random.default_rng(int(sys.argv[1])); n = int(sys.argv[2])
def Hm(P): return -sum(p*mp.log(p) for p in P)
def check_deriv():
    m = 4; Z = [mp.mpf(x) for x in rng.dirichlet(np.ones(n))]; a = [mp.mpf(x) for x in rng.dirichlet(np.ones(m))]
    v = [[mp.mpf(x) for x in rng.normal(size=n)] for _ in range(m)]
    vb = [sum(a[j]*v[j][i] for j in range(m)) for i in range(n)]; v = [[v[j][i]-vb[i] for i in range(n)] for j in range(m)]
    def X(vj):
        e = [Z[i]*mp.e**vj[i] for i in range(n)]; s = sum(e); return [x/s for x in e], mp.log(s)
    def logPhi(v):
        L = 0; lam = 0
        for j in range(m): Xj, lj = X(v[j]); L += a[j]*Hm(Xj); lam += a[j]*lj
        return mp.log(L) + 2*lam
    j, k = 0, 1
    def moved(t):
        w = [list(x) for x in v]
        w[j] = [v[j][i] - t*a[k]*(v[j][i]-v[k][i]) for i in range(n)]
        w[k] = [v[k][i] + t*a[j]*(v[j][i]-v[k][i]) for i in range(n)]
        return w
    num = mp.diff(lambda t: logPhi(moved(t)), 0)
    Xs = [X(v[i])[0] for i in range(m)]; L = sum(a[i]*Hm(Xs[i]) for i in range(m))
    psi = lambda P: [p*(mp.log(p)+Hm(P)) for p in P]
    Xj, Xk = Xs[j], Xs[k]; pj, pk = psi(Xj), psi(Xk)
    C = sum((mp.log(Xj[i])-mp.log(Xk[i]))*(2*L*(Xj[i]-Xk[i]) - pj[i] + pk[i]) for i in range(n))
    # predicted: d logPhi/dt = -(a_j a_k / L) * C
    return num, -(a[j]*a[k]/L)*C
for _ in range(3):
    u, w = check_deriv(); print('deriv numeric', mp.nstr(u, 20), 'formula', mp.nstr(w, 20))
H = lambda P: -(P*np.log(P)).sum()
psi = lambda P: P*(np.log(P) + H(P))
def sm(v): w = np.exp(np.sort(v)[::-1] - v.max()); w = w/w.sum(); w = np.maximum(w, 1e-15); return w/w.sum()
def f(v):
    X = sm(v[:n]); Y = sm(v[n:]); c = min(H(X), H(Y)); u = np.log(X) - np.log(Y)
    nrm = (u**2) @ (X+Y)
    if nrm < 1e-14: return 1.0
    return (u @ (2*c*(X-Y) - psi(X) + psi(Y)))/nrm
best = (np.inf, None)
for s in range(300):
    o = minimize(f, rng.normal(size=2*n)*rng.choice([0.5, 2, 5]), method='Nelder-Mead', options={'maxiter': 20000, 'xatol': 1e-12, 'fatol': 1e-16})
    if o.fun < best[0]: best = (o.fun, o.x)
print('n', n, 'min C/norm over comonotone pairs', best[0]); print(' X', sm(best[1][:n])); print(' Y', sm(best[1][n:]))
