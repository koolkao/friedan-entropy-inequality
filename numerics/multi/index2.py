# Index of the Hessian form of g at S = 1 (P = e^x), written as
#   q(y) = E[(l-1) y^2] + (Ey)^2 + 2 (Ey) E[lam y],   lam_i = log(1/P_i), l_i = H + lam_i.
# Checks: (i) the analytic form equals the Hessian; (ii) index <= 1 on targeted families (one big atom + dust,
# two big atoms, near l_i = 1); (iii) is q >= 0 on the hyperplane {y_1 = 0}, atom 1 = argmax P?
import numpy as np, sys
rng = np.random.default_rng(int(sys.argv[1])); N = int(sys.argv[2])
def qmat(P):
    lam = -np.log(P); H = P @ lam; l = H + lam
    return np.diag(P*(l-1)) + np.outer(P, P) + np.outer(P, P*lam) + np.outer(P*lam, P)
def hess(x):
    e = np.exp(x); S = e.sum(); T = (e*x).sum(); dS = e; dT = e*(x+1)
    fS = 2*S*np.log(S) + S - T; fT = -S; fSS = 2*np.log(S) + 3; fST = -1.0
    return fSS*np.outer(dS, dS) + fST*(np.outer(dS, dT)+np.outer(dT, dS)) + fS*np.diag(e) + fT*np.diag(e*(x+2))
P = rng.dirichlet(np.ones(5)); print('form vs Hessian', np.abs(qmat(P) - hess(np.log(P))).max())
def sample():
    k = rng.integers(0, 5); n = rng.integers(2, 40)
    if k == 0: P = rng.dirichlet(np.ones(n)*rng.choice([0.05, 0.5, 2]))
    elif k == 1: p = rng.uniform(0.3, 0.999); P = np.concatenate([[p], (1-p)*rng.dirichlet(np.ones(n-1)*rng.choice([0.2, 5]))])
    elif k == 2: p = rng.uniform(0.1, 0.5); r = rng.uniform(0, 1-2*p); P = np.concatenate([[p, p*rng.uniform(0.8, 1)], (1-2*p)*rng.dirichlet(np.ones(n))])
    elif k == 3: p = rng.uniform(0.3, 0.95); P = np.concatenate([[p], np.full(n, (1-p)/n)])
    else: P = rng.dirichlet(np.ones(n)*0.02)
    P = np.maximum(P, 1e-200); return P/P.sum()
maxidx = 0; worst_h = np.inf; worst_idx_case = None
for t in range(N):
    P = sample(); Q = qmat(P); s = np.sqrt(P); Qn = Q/np.outer(s, s)   # normalize: y = z/sqrt(P)
    ev = np.linalg.eigvalsh(Qn); scale = np.abs(ev).max()
    idx = int((ev < -1e-11*scale).sum()); maxidx = max(maxidx, idx)
    if idx > 1: worst_idx_case = P
    i1 = np.argmax(P); keep = [i for i in range(len(P)) if i != i1]
    ev2 = np.linalg.eigvalsh(Qn[np.ix_(keep, keep)])
    if ev2[0]/scale < worst_h: worst_h = ev2[0]/scale; wP = P
print('max index found', maxidx, worst_idx_case if worst_idx_case is not None else '')
print('min eigenvalue of q on {y_argmax = 0} (normalized)', worst_h)
if worst_h < 0: print('  at P (sorted)', np.round(np.sort(wP)[::-1][:8], 5), 'H', -(wP*np.log(wP)).sum())
