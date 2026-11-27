# qubit grid: rho = diag(p,1-p), sigma = R(th) diag(q,1-q) R(th)^T. Fixed spectra -> LHS fixed.
# Report min over grid of D, and of the "quantum excess" max_th RHS(th) - max(RHS(0),RHS(pi/2)).
import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))  # sibling modules under python3 -I
import numpy as np, sys
from qlib import D
ver = sys.argv[1]; z = None if sys.argv[2] == 'None' else float(sys.argv[2])
ps = np.concatenate([np.linspace(0.5, 0.99, 25), 1 - np.logspace(-2, -6, 9)])
qs = np.concatenate([np.linspace(0.01, 0.99, 50), np.logspace(-6, -2, 9), 1 - np.logspace(-2, -6, 9)])
ths = np.linspace(0, np.pi/2, 41)
As = [0.02, 0.05, 0.1, 0.2, 0.3, 0.4, 0.5, 0.6, 0.7, 0.8, 0.9, 0.95, 0.98]
if ver == 'sw': As = [a for a in As if a >= 0.5]
worst = (1e9, None); exc = (-1e9, None); cnt = 0
for a in As:
    for p in ps:
        r = np.diag([p, 1-p])
        for q in qs:
            R = []
            for th in ths:
                c, s_ = np.cos(th), np.sin(th); U = np.array([[c, -s_], [s_, c]])
                sg = U @ np.diag([q, 1-q]) @ U.T
                d, l, rh, K = D(r, sg, a, ver, z); R.append(rh)
                rel = d / l
                if rel < worst[0]: worst = (rel, (a, p, q, th, d, l))
            R = np.array(R); e = (R.max() - max(R[0], R[-1])) / l
            if e > exc[0]: exc = (e, (a, p, q, ths[R.argmax()]))
            cnt += 1
print(ver, z, 'min D/lhs', worst, '\n   max relative quantum excess of RHS over commuting', exc)
