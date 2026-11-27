# Other generalizations of Friedan's (classical) inequality: numerical search for violations.
import numpy as np, sys
from scipy.optimize import minimize
rng = np.random.default_rng(int(sys.argv[2]) if len(sys.argv) > 2 else 0)
which = sys.argv[1]
def H(p): p = p[p > 0]; return -(p*np.log(p)).sum()
def Hr(p, g):  # Renyi
    p = p[p > 0]
    return H(p) if abs(g-1) < 1e-12 else np.log((p**g).sum())/(1-g)
def Ht(p, g):  # Tsallis
    p = p[p > 0]
    return H(p) if abs(g-1) < 1e-12 else (1-(p**g).sum())/(g-1)
def sm(v): w = np.exp(v - v.max()); return w/w.sum()
def search(f, dim, NST=200):
    best = (np.inf, None)
    for s in range(NST):
        x0 = rng.normal(size=dim)*rng.choice([0.5, 1, 3, 6])
        o = minimize(f, x0, method='Nelder-Mead', options={'maxiter': 20000, 'fatol': 1e-14, 'xatol': 1e-10})
        if o.fun < best[0]: best = (o.fun, o.x)
    return best
if which == 'multi':   # m distributions, weights a_k
    for n in [2, 3, 4]:
        for m in [3, 4]:
            def f(v):
                Xs = [sm(v[k*n:(k+1)*n]) for k in range(m)]; a = sm(v[m*n:m*n+m])
                z = np.prod([X**ak for X, ak in zip(Xs, a)], axis=0); K = z.sum()
                lhs = sum(ak*H(X) for X, ak in zip(Xs, a))
                return (lhs - K**2*H(z/K))/max(lhs, 1e-300)
            b = search(f, m*n+m, 60); print('multi n', n, 'm', m, 'min D/lhs', b[0])
if which in ('renyi', 'tsallis'):
    HH = Hr if which == 'renyi' else Ht
    for g in [0.25, 0.5, 2, 3, 10]:
        for n in [2, 3]:
            def f(v):
                X = sm(v[:n]); Y = sm(v[n:2*n]); a = 1/(1+np.exp(-v[-1]))
                z = X**a*Y**(1-a); K = z.sum(); lhs = a*HH(X, g)+(1-a)*HH(Y, g)
                return (lhs - K**2*HH(z/K, g))/max(lhs, 1e-300)
            b = search(f, 2*n+1, 60)
            X = sm(b[1][:n]); Y = sm(b[1][n:2*n]); a = 1/(1+np.exp(-b[1][-1]))
            print(which, 'gamma', g, 'n', n, 'min D/lhs', round(b[0], 6), 'at X', np.round(X, 5), 'Y', np.round(Y, 5), 'a', round(a, 4))
if which == 'beta':   # best exponent: smallest beta with LHS >= K^beta H(Z): beta* = sup log(LHS/H(Z))/log K
    for n in [2, 3, 4]:
        for a0 in [0.1, 0.3, 0.5]:
            def f(v):
                X = sm(v[:n]); Y = sm(v[n:2*n]); a = a0
                z = X**a*Y**(1-a); K = z.sum(); lhs = a*H(X)+(1-a)*H(Y); hz = H(z/K)
                if K > 1-1e-9 or hz <= 0: return 0.0
                return -np.log(lhs/hz)/np.log(K)
            b = search(f, 2*n, 60); X = sm(b[1][:n]); Y = sm(b[1][n:2*n])
            print('beta* n', n, 'a', a0, ':', -b[0], 'at X', np.round(X, 5), 'Y', np.round(Y, 5))
