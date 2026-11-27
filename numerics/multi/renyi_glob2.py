# Global search, Renyi version, n = 2: dense grid in logits (A, B) and weight a, objective D/(1-K);
# then Nelder-Mead polish and a 60-digit re-evaluation of the best point.
import numpy as np, mpmath as mp, sys
from scipy.optimize import minimize
g = float(sys.argv[1])
def lsig(t): return -np.logaddexp(0, -t)   # log sigmoid
def Hg_logit(t):  # Renyi entropy of (sig(t), sig(-t))
    return np.logaddexp(g*lsig(t), g*lsig(-t))/(1-g)
def obj(A, B, a):
    lz1 = a*lsig(A) + (1-a)*lsig(B); lz2 = a*lsig(-A) + (1-a)*lsig(-B)
    lK = np.logaddexp(lz1, lz2); K = np.exp(lK); w = lz1 - lz2
    D = a*Hg_logit(A) + (1-a)*Hg_logit(B) - K**2*Hg_logit(w)
    return D/np.maximum(-np.expm1(lK), 1e-300)
T = np.concatenate([-np.logspace(-2, 1.6, 120)[::-1], [0], np.logspace(-2, 1.6, 120)])
A, B = np.meshgrid(T, T, indexing='ij')
best = (np.inf, None)
for a in np.concatenate([np.linspace(0.005, 0.995, 100), [1e-3, 0.999]]):
    v = obj(A, B, a); v[np.abs(A-B) < 1e-3] = np.inf
    i = np.unravel_index(np.argmin(v), v.shape)
    if v[i] < best[0]: best = (v[i], (A[i], B[i], a))
print(f'g={g}: grid min D/(1-K) = {best[0]:.6g} at A,B,a = {best[1]}')
f = lambda x: obj(x[0], x[1], 1/(1+np.exp(-x[2]))) if abs(x[0]-x[1]) > 1e-4 else 1e9
A0, B0, a0 = best[1]
o = minimize(f, [A0, B0, np.log(a0/(1-a0))], method='Nelder-Mead', options={'xatol': 1e-12, 'fatol': 1e-15, 'maxiter': 20000})
A1, B1, la = o.x; a1 = 1/(1+np.exp(-la))
mp.mp.dps = 60; G = mp.mpf(g)
def Hm(P): return mp.log(sum(t**G for t in P))/(1-G)
sg = lambda t: 1/(1+mp.e**(-t))
X = [sg(mp.mpf(A1)), sg(-mp.mpf(A1))]; Y = [sg(mp.mpf(B1)), sg(-mp.mpf(B1))]; am = mp.mpf(a1)
z = [x**am*y**(1-am) for x, y in zip(X, Y)]; K = sum(z)
D = am*Hm(X)+(1-am)*Hm(Y) - K**2*Hm([t/K for t in z])
print(f'  polished D/(1-K) = {o.fun:.6g} at A={A1:.6g} B={B1:.6g} a={a1:.6g}; mp60 D = {mp.nstr(D, 15)}, D/(1-K) = {mp.nstr(D/(1-K), 12)}')
