# Is B(x) = S H(softmax x) = S log S - sum e^x x convex on R^n?  If yes, g = S * B is a product of two
# positive convex functions, so its Hessian = S B'' + B S'' + (grad S grad B^T + grad B grad S^T) has index <= 1.
import numpy as np, sys
rng = np.random.default_rng(int(sys.argv[1])); n = int(sys.argv[2]); N = int(sys.argv[3]); al = float(sys.argv[4]) if len(sys.argv) > 4 else 1.0
def hessB(x, al):
    # B_al = S^al H(softmax x) = S^(al-1) (S log S - T);  generic f(S,T) = S^(al-1)(S log S - T)
    e = np.exp(x); S = e.sum(); T = (e*x).sum()
    dS = e; dT = e*(x+1); d2S = np.diag(e); d2T = np.diag(e*(x+2))
    f = lambda S, T: S**(al-1)*(S*np.log(S) - T)
    # derivatives of f by hand
    fS = (al-1)*S**(al-2)*(S*np.log(S) - T) + S**(al-1)*(np.log(S) + 1)
    fT = -S**(al-1)
    fSS = (al-1)*(al-2)*S**(al-3)*(S*np.log(S)-T) + 2*(al-1)*S**(al-2)*(np.log(S)+1) + S**(al-1)/S
    fST = -(al-1)*S**(al-2); fTT = 0.0
    return fSS*np.outer(dS, dS) + fST*(np.outer(dS, dT)+np.outer(dT, dS)) + fS*d2S + fT*d2T
worst = np.inf
for t in range(N):
    Z = rng.dirichlet(np.ones(n)*rng.choice([0.05, 0.3, 1, 3])); Z = np.maximum(Z, 1e-300); Z /= Z.sum()
    x = np.log(Z)
    ev = np.linalg.eigvalsh(hessB(x, al)); worst = min(worst, ev[0]/np.abs(ev).max())
print('n', n, 'alpha', al, 'min normalized eigenvalue of Hess B_alpha', worst)
