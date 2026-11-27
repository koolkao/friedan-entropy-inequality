# End-to-end check of the reduction chain: RHS_quantum = g(x) <= g(c) <= LHS, with x = log spec(M) ≺ c = a l↓ + (1-a) m↓.
import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))  # sibling modules under python3 -I
import numpy as np, mpmath as mp, sys, random
import qmp
from qlib import rand_state
def g_vec(mu):
    K = sum(mu); return K**2 * -sum((m/K)*mp.log(m/K) for m in mu if m > 0)
vers = [('LE', None), ('petz', None), ('sw', None), ('az', 2), ('az', '0.4'), ('KA', None)]  # z as a string: converted at working precision
# usage: chain.py SEED N   (N random pairs per version)
rng = np.random.default_rng(int(sys.argv[1])); N = int(sys.argv[2])
for ver, z in vers:
    worst = [mp.inf]*3; cnt = 0; bad = 0; detres = mp.mpf(0)
    for t in range(N):
        n = int(rng.choice([2, 3, 4])); a = mp.mpf(rng.uniform(0.02, 0.98))
        mp.mp.dps = 250 if ver == 'sw' else 60
        def st():
            # random state in mpmath: random unitary from numpy (float, exactly representable) + mp spectrum
            U = qmp.tomp(np.linalg.qr(rng.normal(size=(n, n)) + 1j*rng.normal(size=(n, n)))[0])
            # re-unitarize in mp (Gram-Schmidt via QR in mp)
            Q, R = mp.qr(U)
            sp = [mp.mpf(rng.uniform(0, 1))**int(rng.choice([1, 3, 8])) + mp.mpf(10)**-12 for _ in range(n)]
            ssum = sum(sp); sp = [v/ssum for v in sp]
            return Q * mp.diag(sp) * Q.transpose_conj(), sp
        r, p = st(); s, q = st()
        M = qmp.mean(r, s, a, ver, None if z is None else mp.mpf(z))
        w, V = mp.eigh(qmp.herm(M)); mu = sorted([mp.re(v) for v in w], reverse=True)
        if mu[-1] <= 0: bad += 1; continue   # faithful input: a nonpositive eigenvalue means lost precision
        p = sorted(p, reverse=True); q = sorted(q, reverse=True)
        c = [pi**a * qi**(1-a) for pi, qi in zip(p, q)]
        # (i) log-majorization slack: min over k < n of [sum_{i<=k} log c_i - sum_{i<=k} log mu_i]; at k = n the slack is 0
        sl = min(sum(mp.log(c[i]) - mp.log(mu[i]) for i in range(k)) for k in range(1, n))
        detres = max(detres, abs(sum(mp.log(c[i]) - mp.log(mu[i]) for i in range(n))))   # should be ~0 (det M = prod c)
        lhs = a*qmp.S(r) + (1-a)*qmp.S(s)
        rhsq = g_vec(mu); gc = g_vec(c)
        for idx, v in enumerate([sl, gc - rhsq, lhs - gc]):
            worst[idx] = min(worst[idx], v)
    print(ver, z, 'min logmaj slack (k<n)', mp.nstr(worst[0], 6), ' max |log-det residual|', mp.nstr(detres, 3),
          ' min g(c)-RHS_q', mp.nstr(worst[1], 6), ' min LHS-g(c)', mp.nstr(worst[2], 6), ' nonpositive-eigenvalue cases', bad)
