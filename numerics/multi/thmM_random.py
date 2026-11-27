# Direct 40-digit test of Theorem M on random and structured configurations (m up to 8, n up to 8),
# including near-point masses and near-disjoint supports. Reports min D and min D/(1-K).
import mpmath as mp, random
mp.mp.dps = 40; random.seed(11)
Hm = lambda P: -sum(t*mp.log(t) for t in P if t > 0)
minD = mp.inf; minR = mp.inf
for t in range(20000):
    n = random.randint(2, 8); m = random.randint(3, 8)
    X = []
    for j in range(m):
        e = random.choice([1, 3, 10, 30]); w = [mp.mpf(random.random())**e + mp.mpf(10)**(-random.randint(3, 30)) for _ in range(n)]
        X.append([v/sum(w) for v in w])
    a = [mp.mpf(random.random())**random.choice([1, 3]) for _ in range(m)]; a = [v/sum(a) for v in a]
    z = [mp.fprod([X[j][i]**a[j] for j in range(m)]) for i in range(n)]; K = sum(z)
    D = sum(a[j]*Hm(X[j]) for j in range(m)) - K**2*Hm([v/K for v in z])
    minD = min(minD, D); minR = min(minR, D/(1-K))
print('min D', mp.nstr(minD, 8), 'min D/(1-K)', mp.nstr(minR, 8))
