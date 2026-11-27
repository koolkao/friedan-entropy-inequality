import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))  # sibling modules under python3 -I
import mpmath as mp, qmp, random
mp.mp.dps = 50
eps = mp.mpf(10)**-15
random.seed(5)
def herm_rand(n, offonly=False):
    E = mp.matrix(n, n)
    for i in range(n):
        for j in range(i, n):
            if i == j:
                E[i, i] = 0 if offonly else mp.mpf(random.gauss(0, 1))
            else:
                c = mp.mpc(random.gauss(0, 1), random.gauss(0, 1)); E[i, j] = c; E[j, i] = mp.conj(c)
    t = qmp.tr(E)
    for i in range(n): E[i, i] -= t / n
    return E
vers = [('LE', None), ('petz', None), ('KA', None), ('sw', None), ('az', 2), ('az', 0.75)]
for ver, z in vers:
    worst = (1e9, None)
    for trial in range(400):
        n = random.choice([2, 3, 4])
        p = [mp.mpf(random.random())**random.choice([1, 4, 12]) + mp.mpf(10)**-6 for _ in range(n)]; sp = sum(p); p = [x/sp for x in p]
        a = random.uniform(0.5 if ver == 'sw' else 0.02, 0.98)
        r = mp.diag([mp.mpf(x) for x in p])
        E1 = herm_rand(n); E2 = herm_rand(n)
        d = qmp.D(r + eps*E1, r + eps*E2, a, ver, z)[0] / eps**2
        # compare with D(r + eps*(E1-E2), r) to see whether only the difference matters
        nrm = mp.re(sum(abs((E1-E2)[i, j])**2 for i in range(n) for j in range(n)))
        if d / nrm < worst[0]: worst = (d / nrm, (n, [float(x) for x in p], round(a, 3)))
    print(ver, z, 'min normalized 2nd-order coef', mp.nstr(worst[0], 6), worst[1])
