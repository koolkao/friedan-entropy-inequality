# Fable's prediction: the Renyi version fails for EVERY gamma > 1 once n is large ("dust").
# X = (p(1+e), p(1-e), dust), Y = (p(1-e), p(1+e), dust), dust = M atoms of mass (1-2p)/M each (common to X, Y, z).
# Exact computation with multiplicities, 60 digits.
import mpmath as mp, sys
mp.mp.dps = 60
def run(g, p, M, e, a):
    g, p, M, e, a = [mp.mpf(t) for t in (g, p, M, e, a)]
    d = (1-2*p)/M
    X = [(p*(1+e), 1), (p*(1-e), 1), (d, M)]; Y = [(p*(1-e), 1), (p*(1+e), 1), (d, M)]
    z = [(x**a*y**(1-a), k) for (x, k), (y, _) in zip(X, Y)]; K = sum(v*k for v, k in z)
    Hg = lambda P: mp.log(sum(k*v**g for v, k in P))/(1-g) if g != 1 else -sum(k*v*mp.log(v) for v, k in P)
    return a*Hg(X) + (1-a)*Hg(Y) - K**2*Hg([(v/K, k) for v, k in z]), K
for g, p, M, e in [(1.2, 0.1, 1e4, 0.1), (1.2, 0.1, 1e6, 0.1), (1.2, 0.1, 1e8, 0.1), (1.1, 0.05, 1e12, 0.1), (1.05, 0.02, 1e30, 0.1),
                   (1.01, 0.001, 10**300, 0.05), (1.0, 0.1, 1e6, 0.1), (0.9, 0.1, 1e6, 0.1), (0.5, 0.01, 1e9, 0.1)]:
    D, K = run(g, p, M, e, 0.5)
    print(f'gamma {g} p {p} M {M:.0e} e {e}: D = {mp.nstr(D, 10)}  K = {mp.nstr(K, 10)}')
