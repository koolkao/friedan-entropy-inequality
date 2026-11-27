# Fable's n = 2 proof for all m: psi(s) = h(q), q(1-q) = e^s, q in (0, 1/2], s <= log(1/4), is convex;
# and the chord step (z = P^b P'^(1-b) with P = (1-q*, q*), P' = (q*, 1-q*)). 50-digit checks.
import mpmath as mp, random
mp.mp.dps = 50; random.seed(3)
h = lambda q: -(q*mp.log(q) + (1-q)*mp.log(1-q))
def psi(s): q = (1 - mp.sqrt(1 - 4*mp.e**s))/2; return h(q)
worst = mp.inf
for s in [mp.log(mp.mpf(1)/4) - mp.mpf(10)**(-k) for k in range(1, 12)] + [-mp.mpf(t)/10 for t in range(15, 600, 7)]:
    d2 = mp.diff(psi, s, 2); worst = min(worst, d2)
print('min psi\'\' on sampled s <= log 1/4:', mp.nstr(worst, 8))
bad = 0
for t in range(2000):
    m = random.randint(2, 6); a = [mp.mpf(random.random()) for _ in range(m)]; a = [x/sum(a) for x in a]
    X = [mp.mpf(random.random()) for _ in range(m)]
    z1 = mp.fprod([x**w for x, w in zip(X, a)]); z2 = mp.fprod([(1-x)**w for x, w in zip(X, a)])
    lhs = sum(w*h(x) for x, w in zip(X, a)); qs = (1 - mp.sqrt(1 - 4*z1*z2))/2
    jensen = lhs - h(qs)
    b = mp.log(z1/qs)/mp.log((1-qs)/qs)   # z1 = (1-q)^b q^(1-b)
    z2c = qs**b*(1-qs)**(1-b)
    if jensen < -mp.mpf(10)**-40 or not (0 <= b <= 1) or abs(z2c - z2) > mp.mpf(10)**-40: bad += 1
print('Jensen/chord failures:', bad, 'of 2000')
