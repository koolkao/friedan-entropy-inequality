# Quantum Theorem M: numerical check at 50 digits (mpmath).
# For m faithful states and weights a: LE mean M = exp(sum a_j log rho_j) and product means
# M = (X^* X)^z, X = rho_{pi(1)}^{a/2z} ... rho_{pi(m)}^{a/2z}. Checks (W_m) and
# D = sum a_j S(rho_j) - K^2 S(M/K) >= 0.
import random, sys
from mpmath import mp, mpf, matrix, eigh, log, exp, randmatrix, mpc
mp.dps = int(sys.argv[3]) if len(sys.argv) > 3 else 50
random.seed(int(sys.argv[1]) if len(sys.argv) > 1 else 1)

def herm_fun(A, f):
    E, Q = eigh(A)
    n = A.rows
    D = matrix(n, n)
    for i in range(n): D[i, i] = f(E[i])
    return Q * D * Q.transpose_conj()

def rand_unitary(n):
    A = matrix(n, n)
    for i in range(n):
        for j in range(n):
            A[i, j] = mpc(random.gauss(0, 1), random.gauss(0, 1))
    # Gram-Schmidt
    Q = matrix(n, n)
    for j in range(n):
        v = A[:, j]
        for k in range(j):
            qk = Q[:, k]
            c = sum((qk[i].conjugate() * v[i]) for i in range(n))
            v = v - c * qk
        nv = mp.sqrt(sum(abs(v[i])**2 for i in range(n)))
        for i in range(n): Q[i, j] = v[i] / nv
    return Q

def rand_state(n, kind):
    if kind == 'nearpure':
        p = [mpf(10) ** (-random.uniform(3, 12)) for _ in range(n - 1)]
        p = [1 - sum(p)] + p
    else:
        p = [mpf(random.random()) ** 3 + mpf(10) ** -6 for _ in range(n)]
        s = sum(p); p = [x / s for x in p]
    U = rand_unitary(n)
    D = matrix(n, n)
    for i in range(n): D[i, i] = p[i]
    return U * D * U.transpose_conj(), sorted(p, reverse=True)

def S_of(A):
    E, _ = eigh(A)
    return sum(-e * log(e) for e in E if e > 0)

def check(rhos, specs, a, M):
    n = M.rows
    E, _ = eigh((M + M.transpose_conj()) / 2)
    mu = sorted([e.real if hasattr(e, 'real') else e for e in E], reverse=True)
    c = [mp.fprod([specs[j][i] ** a[j] for j in range(len(a))]) for i in range(n)]
    W = min(mp.fprod(c[:k]) - mp.fprod(mu[:k]) for k in range(1, n + 1))
    K = sum(mu)
    rhs = K ** 2 * sum(-(m / K) * log(m / K) for m in mu if m > 0)
    lhs = sum(a[j] * S_of(rhos[j]) for j in range(len(a)))
    return W, lhs - rhs, K

worstD = {}; worstW = {}
for trial in range(int(sys.argv[2]) if len(sys.argv) > 2 else 300):
    n = random.randint(2, 5); m = random.randint(3, 5)
    kinds = [random.choice(['gen', 'gen', 'nearpure']) for _ in range(m)]
    st = [rand_state(n, k) for k in kinds]
    rhos = [s[0] for s in st]; specs = [s[1] for s in st]
    a = [mpf(random.random()) for _ in range(m)]
    if random.random() < 0.3: a[random.randrange(m)] = mpf(0)
    s = sum(a); a = [x / s for x in a]
    L = sum((a[j] * herm_fun(rhos[j], log) for j in range(m)), matrix(n, n))
    MLE = herm_fun((L + L.transpose_conj()) / 2, exp)
    for name, M in [('LE', MLE)] + [
            ('prod z=%s' % z, None) for z in (mpf('0.3'), mpf(1), mpf(2), mpf(5))]:
        if M is None:
            z = mpf(name.split('=')[1])
            perm = list(range(m)); random.shuffle(perm)
            X = matrix(n, n)
            for i in range(n): X[i, i] = 1
            for j in perm:
                X = X * herm_fun(rhos[j], lambda t, j=j: t ** (a[j] / (2 * z)))
            N = X.transpose_conj() * X
            M = herm_fun((N + N.transpose_conj()) / 2, lambda t: t ** z if t > 0 else mpf(0))
        W, D, K = check(rhos, specs, a, M)
        key = name.split()[0]
        worstD[key] = min(worstD.get(key, mpf(1)), D)
        worstW[key] = min(worstW.get(key, mpf(1)), W)
        if D < -mpf(10) ** -40 or W < -mpf(10) ** -40:
            print('VIOLATION', name, n, m, D, W, K)
print('min deficit D:', {k: mp.nstr(v, 8) for k, v in worstD.items()})
print('min (W_m) slack:', {k: mp.nstr(v, 8) for k, v in worstW.items()})
