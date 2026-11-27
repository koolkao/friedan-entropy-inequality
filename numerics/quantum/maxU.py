# For fixed spectra p,q and a: maximize RHS(U) = K^2 S(M/K) over unitaries U (sigma = U diag(q) U*),
# compare with the max over permutations (commuting). Report max relative excess (RHS_U - RHS_perm)/LHS.
import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))  # sibling modules under python3 -I
import numpy as np, sys, itertools, zlib
from scipy.optimize import minimize
from qlib import D, mexp
ver = sys.argv[1]; n = int(sys.argv[2]); z = None if sys.argv[3] == 'None' else float(sys.argv[3])
NT = int(sys.argv[4]); seed = int(sys.argv[5]) if len(sys.argv) > 5 else 0
rng = np.random.default_rng(seed + n*1000 + zlib.crc32(ver.encode()) % 1000)  # crc32: hash() is salted per run
def unit(h):
    H = np.zeros((n, n), complex); k = 0
    for i in range(n):
        for j in range(i+1, n): H[i, j] = h[k] + 1j*h[k+1]; k += 2
    H = H + H.conj().T
    return mexp(1j * H)
NU = n*(n-1)
res_all = []
worst = (-1e9, None)
for t in range(NT):
    conc = rng.choice([0.2, 0.5, 1, 3])
    p = rng.dirichlet(np.ones(n)*conc); q = rng.dirichlet(np.ones(n)*conc)
    p = 1e-5 + (1-n*1e-5)*p; q = 1e-5 + (1-n*1e-5)*q
    a = rng.uniform(0.5 if ver == 'sw' else 0.02, 0.98)
    r = np.diag(p)
    perm = max(D(r, np.diag(q[list(pi)]), a, ver, z)[2] for pi in itertools.permutations(range(n)))
    lhs = D(r, np.diag(q), a, ver, z)[1]
    f = lambda h: -D(r, (lambda U: U @ np.diag(q) @ U.conj().T)(unit(h)), a, ver, z)[2]
    best = -perm
    for s in range(6):
        o = minimize(f, rng.normal(size=NU)*rng.choice([0.3, 1, 3]), method='Nelder-Mead', options={'maxiter': 3000, 'xatol': 1e-10, 'fatol': 1e-14})
        best = min(best, o.fun)
    e = (-best - perm) / lhs
    if e > worst[0]: worst = (e, (np.round(p, 5), np.round(q, 5), round(a, 4), 'margin', (lhs-perm)/lhs))
print(ver, n, z, 'max relative excess of RHS over best commuting:', worst)
