# mpmath high-precision implementation (eigen-decomposition based), independent of numpy.
# mpow/mlog floor eigenvalues at 10^(-3 dps); chain.py checks that no eigenvalue of M is nonpositive.
import mpmath as mp
def herm(A): return (A + A.transpose_conj()) / 2
def fun(A, f):
    A = herm(A); w, V = mp.eighe(A) if hasattr(mp,'eighe') else mp.eigh(A)
    n = A.rows; F = mp.matrix(n, n)
    for i in range(n): F[i, i] = f(w[i])
    return V * F * V.transpose_conj()
def mpow(A, t): return fun(A, lambda x: mp.power(max(mp.re(x), mp.mpf(10)**(-mp.mp.dps*3)), t))
def mlog(A): return fun(A, lambda x: mp.log(max(mp.re(x), mp.mpf(10)**(-mp.mp.dps*3))))
def mexp(A): return fun(A, mp.exp)
def S(A):
    w, V = mp.eigh(herm(A)); return -sum((mp.re(x) * mp.log(mp.re(x)) for x in w if mp.re(x) > 0), mp.mpf(0))
def tr(A): return mp.re(sum(A[i, i] for i in range(A.rows)))
def mean(r, s, a, ver, z=None):
    a = mp.mpf(a)
    if ver == 'LE': return mexp(a * mlog(r) + (1 - a) * mlog(s))
    if ver == 'petz': z = 1
    if ver == 'sw':   # the displayed ordering (sigma^t rho sigma^t)^a, t = (1-a)/2a  (QUANTUM.md section 1)
        Sg = mpow(s, (1 - a) / (2 * a)); return mpow(Sg * r * Sg, a)
    if ver in ('petz', 'az'):
        z = mp.mpf(z); R = mpow(r, a / (2 * z)); return mpow(R * mpow(s, (1 - a) / z) * R, z)
    if ver == 'KA':
        sh = mpow(s, mp.mpf(1)/2); si = mpow(s, -mp.mpf(1)/2); return sh * mpow(si * r * si, a) * sh
def D(r, s, a, ver, z=None):
    a = mp.mpf(a); M = mean(r, s, a, ver, z); K = tr(M)
    lhs = a * S(r) + (1 - a) * S(s); rhs = K**2 * S(M / K)
    return lhs - rhs, lhs, rhs, K
def tomp(A):
    n = A.shape[0]; M = mp.matrix(n, n)
    for i in range(n):
        for j in range(n): M[i, j] = mp.mpc(complex(A[i, j]).real, complex(A[i, j]).imag)
    return M
