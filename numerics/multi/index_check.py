# 50-digit checks of the Index Lemma (proof.md, Lemma 2):
#  (1) the Hessian of g(x) = S^2 H(softmax x) at x = log P equals the form
#        q(y) = sum P_i (l_i - 1) y_i^2 + (Ey)^2 + 2 (Ey) E[lam y],  lam = log(1/P), l = H + lam;
#  (2) q(y) = E[d v^2] + (1 - H) (Ev)^2 with v = y + (Ey) 1, d = l - 1;
#  (3) at most one i has d_i < 0, and then H < 1;
#  (4) homogeneity: Hess g(x + c 1) = e^{2c} Hess g(x).
import mpmath as mp, random
mp.mp.dps = 50; random.seed(5)
def g(x):
    S = sum(mp.e**t for t in x); return S**2*mp.log(S) - S*sum(mp.e**t*t for t in x)
def hess_fd(x, h=mp.mpf(10)**-12):
    n = len(x); Hm = mp.matrix(n, n)
    for i in range(n):
        for j in range(n):
            def f(si, sj):
                y = list(x); y[i] += si*h; y[j] += sj*h; return g(y)
            Hm[i, j] = (f(1, 1) - f(1, -1) - f(-1, 1) + f(-1, -1))/(4*h*h)
    return Hm
def qform(P, y):
    lam = [-mp.log(p) for p in P]; H = sum(p*l for p, l in zip(P, lam)); l = [H+t for t in lam]
    Ey = sum(p*t for p, t in zip(P, y))
    return sum(p*(li-1)*t**2 for p, li, t in zip(P, l, y)) + Ey**2 + 2*Ey*sum(p*la*t for p, la, t in zip(P, lam, y))
def qform2(P, y):
    lam = [-mp.log(p) for p in P]; H = sum(p*l for p, l in zip(P, lam)); d = [H+t-1 for t in lam]
    Ey = sum(p*t for p, t in zip(P, y)); v = [t+Ey for t in y]; Ev = sum(p*t for p, t in zip(P, v))
    return sum(p*di*t**2 for p, di, t in zip(P, d, v)) + (1-H)*Ev**2
e1 = e2 = e3 = 0
for trial in range(30):
    n = random.randint(2, 6); w = [mp.mpf(random.random())**3 for _ in range(n)]; P = [t/sum(w) for t in w]
    x = [mp.log(p) for p in P]; Hm = hess_fd(x)
    for _ in range(3):
        y = [mp.mpf(random.gauss(0, 1)) for _ in range(n)]
        quad = sum(y[i]*Hm[i, j]*y[j] for i in range(n) for j in range(n))
        e1 = max(e1, abs(quad - qform(P, y))); e2 = max(e2, abs(qform(P, y) - qform2(P, y)))
    c = mp.mpf(random.uniform(-2, 0.5)); Hc = hess_fd([t+c for t in x])
    e3 = max(e3, max(abs(Hc[i, j] - mp.e**(2*c)*Hm[i, j]) for i in range(n) for j in range(n)))
print('(1) max |y^T Hess y - q(y)| =', mp.nstr(e1, 5)); print('(2) max |q - q2| =', mp.nstr(e2, 5)); print('(4) homogeneity error', mp.nstr(e3, 5))
# (3): random and targeted
bad = 0; cnt = 0
for trial in range(200000):
    n = random.randint(2, 30); k = random.random()
    if k < 0.3: w = [random.random()**random.choice([1, 4, 12]) for _ in range(n)]
    elif k < 0.6: p = random.uniform(0.3, 0.7); q = random.uniform(0.3, 1-p); w = [p, q] + [random.random()*(1-p-q)/n for _ in range(n)]
    else: p = random.uniform(0.25, 0.5); w = [p, p*random.uniform(0.9, 1)] + [(1-2*p)/n]*n
    s = sum(w); P = [t/s for t in w]
    import math
    H = -sum(t*math.log(t) for t in P if t > 0); neg = [t for t in P if t > 0 and -math.log(t) + H - 1 < 0]
    if len(neg) > 1 or (len(neg) == 1 and H >= 1): bad += 1
    cnt += len(neg) == 1
print('(3) configurations violating "at most one d_i < 0, and then H < 1":', bad, ' (cases with exactly one negative d:', cnt, ')')
