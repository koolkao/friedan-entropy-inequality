# second-order coefficient of D(rho, rho + eps*E) for off-diagonal E at diagonal rho (mpmath)
import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))  # sibling modules under python3 -I
import mpmath as mp, qmp, sys, itertools
mp.mp.dps = 50
eps = mp.mpf(10)**-15
def coef(p, a, ver, z=None, i=0, j=1, E=None):
    n = len(p); r = mp.diag([mp.mpf(x) for x in p])
    if E is None:
        E = mp.matrix(n, n); E[i, j] = 1; E[j, i] = 1
    s = r + eps * E
    d = qmp.D(r, s, a, ver, z)[0]
    return d / eps**2
vers = [('LE', None), ('petz', None), ('KA', None), ('sw', None), ('az', 2), ('az', 0.75)]
for ver, z in vers:
    worst = (1e9, None)
    for q in [0.5, 0.6, 0.7, 0.8, 0.9, 0.95, 0.99, 0.999]:
        for a in [0.05, 0.1, 0.25, 0.5, 0.75, 0.9, 0.95]:
            if ver == 'sw' and a < 0.5: continue
            c = coef([q, 1-q], a, ver, z)
            if c < worst[0]: worst = (c, (q, a))
    print(ver, z, 'qubit worst coef', mp.nstr(worst[0], 8), worst[1])
