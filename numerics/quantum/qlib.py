# Quantum versions of Friedan's inequality. D = a S(rho) + (1-a) S(sigma) - K^2 S(M/K), K = Tr M.
# M is a "weighted geometric mean" of rho (weight a) and sigma (weight 1-a). Versions:
#  LE   : exp(a log rho + (1-a) log sigma)            (Friedan's own: H_a = linear interpolation of Hamiltonians)
#  petz : rho^{a/2} sigma^{1-a} rho^{a/2}              (K = Tr rho^a sigma^{1-a}; alpha-z with z=1)
#  sw   : (sigma^{(1-a)/2a} rho sigma^{(1-a)/2a})^a    (sandwiched, alpha-z with z=a)
#         mean() returns the isospectral rho-outer ordering (rho^{1/2} sigma^{(1-a)/a} rho^{1/2})^a; mean2() the displayed one
#  az   : (rho^{a/2z} sigma^{(1-a)/z} rho^{a/2z})^z    (alpha-z family; z->inf gives LE)
#  KA   : sigma #_a rho = s^{1/2}(s^{-1/2} r s^{-1/2})^a s^{1/2}  (Kubo-Ando weighted geometric mean)
import numpy as np
import scipy.linalg as sl

def fun(A, f):
    A = (A + A.conj().T) / 2
    w, V = np.linalg.eigh(A)
    return (V * f(w)) @ V.conj().T

def mpow(A, t): return fun(A, lambda w: np.clip(w, 1e-300, None) ** t)
def mlog(A): return fun(A, lambda w: np.log(np.clip(w, 1e-300, None)))
def mexp(A): return fun(A, np.exp)

def S_eig(A):
    w = np.linalg.eigvalsh((A + A.conj().T) / 2)
    w = w[w > 1e-300]
    return float(-(w * np.log(w)).sum())

def mean(r, s, a, ver, z=None):
    if ver == 'LE': return mexp(a * mlog(r) + (1 - a) * mlog(s))
    if ver == 'petz': z = 1.0
    if ver == 'sw': z = a
    if ver in ('petz', 'sw', 'az'):
        R = mpow(r, a / (2 * z)); return mpow(R @ mpow(s, (1 - a) / z) @ R, z)
    if ver == 'KA':
        sh = mpow(s, 0.5); si = mpow(s, -0.5)
        return sh @ mpow(si @ r @ si, a) @ sh
    raise ValueError(ver)

def D(r, s, a, ver, z=None):
    M = mean(r, s, a, ver, z); K = float(np.trace(M).real)
    lhs = a * S_eig(r) + (1 - a) * S_eig(s)
    rhs = K ** 2 * S_eig(M / K)
    return lhs - rhs, lhs, rhs, K

# --- independent implementation 2: scipy expm/logm/fractional_matrix_power, entropy via -Tr X logm X
def _S2(A):
    A = (A + A.conj().T) / 2
    return float(-np.trace(A @ sl.logm(A)).real)

def mean2(r, s, a, ver, z=None):
    fp = sl.fractional_matrix_power
    if ver == 'LE': return sl.expm(a * sl.logm(r) + (1 - a) * sl.logm(s))
    if ver == 'petz': z = 1.0
    if ver == 'sw': z = a
    if ver in ('petz', 'sw', 'az'):
        # use the other ordering (same spectrum): sigma^{(1-a)/2z} rho^{a/z} sigma^{(1-a)/2z}
        Sg = fp(s, (1 - a) / (2 * z)); return fp(Sg @ fp(r, a / z) @ Sg, z)
    if ver == 'KA':
        # r #_{1-a} s = r^{1/2}(r^{-1/2} s r^{-1/2})^{1-a} r^{1/2}  (symmetry of the KA mean)
        rh = sl.sqrtm(r); ri = np.linalg.inv(rh)
        return rh @ fp(ri @ s @ ri, 1 - a) @ rh
    raise ValueError(ver)

def D2(r, s, a, ver, z=None):
    M = mean2(r, s, a, ver, z); M = (M + M.conj().T) / 2; K = float(np.trace(M).real)
    lhs = a * _S2(r) + (1 - a) * _S2(s)
    return lhs - K ** 2 * _S2(M / K), lhs, K ** 2 * _S2(M / K), K

def rand_state(n, rng, conc=1.0):
    G = rng.normal(size=(n, n)) + 1j * rng.normal(size=(n, n))
    Q, R = np.linalg.qr(G); Q = Q * (np.diag(R) / abs(np.diag(R)))
    p = rng.dirichlet(np.ones(n) * conc)
    return (Q * p) @ Q.conj().T

def from_params(x, n):
    # n x n complex lower-triangular T -> T T^*/Tr
    T = np.zeros((n, n), complex); k = 0
    for i in range(n):
        for j in range(i + 1):
            if i == j: T[i, j] = x[k]; k += 1
            else: T[i, j] = x[k] + 1j * x[k + 1]; k += 2
    A = T @ T.conj().T
    return A / np.trace(A).real
def nparams(n): return n * n
