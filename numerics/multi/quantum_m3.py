# Remark 4 check: log-Euclidean m-state version  sum a_j S(rho_j) >= K^2 S(M/K),  M = exp(sum a_j log rho_j), K = tr M.
# Random faithful states (dims 2..4, m = 3..5), 30-digit mpmath (eigen-decompositions via mp.eighe).
import mpmath as mp, random
mp.mp.dps = 30; random.seed(2)
def rand_state(d):
    G = mp.matrix(d, d)
    for i in range(d):
        for j in range(d): G[i, j] = mp.mpc(random.gauss(0, 1), random.gauss(0, 1))
    r = random.choice([0.0, 1.0, 3.0])
    R = G*G.H
    for i in range(d): R[i, i] += mp.mpf(10)**(-r)
    return R/sum(R[i, i] for i in range(d)).real
def fun(A, f):
    E, Q = mp.eighe(A); D = mp.diag([f(e.real) for e in E]); return Q*D*Q.H
def S(A):
    E, _ = mp.eighe(A); return -sum(e.real*mp.log(e.real) for e in E if e.real > 0)
worst = mp.inf
for t in range(300):
    d = random.randint(2, 4); m = random.randint(3, 5)
    rhos = [rand_state(d) for _ in range(m)]; a = [mp.mpf(random.random()) for _ in range(m)]; a = [x/sum(a) for x in a]
    L = sum((a[j]*fun(rhos[j], mp.log) for j in range(m)), mp.zeros(d, d)); M = fun(L, mp.exp)
    K = sum(M[i, i] for i in range(d)).real
    D = sum(a[j]*S(rhos[j]) for j in range(m)) - K**2*S(M/K)
    worst = min(worst, D/(1-K))
print('quantum LE, m = 3..5, d = 2..4: min D/(1-K) =', mp.nstr(worst, 8))
