# Theorem R2 check: n = 2, m = 3..6, Renyi order g: D >= 0, flip step, and the Robin Hood descent monotone (40 digits).
import mpmath as mp, random, sys
mp.mp.dps = 40; random.seed(4)
l = lambda t: mp.log(2*mp.cosh(t/2))
for G in ['0.2', '0.6', '0.95', '1.1', '1.3', '1.386294361119890618834464242916']:
    g = mp.mpf(G); h = lambda t: (l(g*t) - g*l(t))/(1-g)
    Om = lambda t: 4*mp.cosh(t/2)**2*h(t)
    def D(A, a):
        w = sum(x*y for x, y in zip(a, A)); return sum(x*h(y) for x, y in zip(a, A)) - Om(w)*mp.e**(-2*sum(x*l(y) for x, y in zip(a, A)))
    def Q(A, a):
        w = sum(x*y for x, y in zip(a, A)); return sum(x*h(y) for x, y in zip(a, A))*mp.e**(-2*(l(w) - sum(x*l(y) for x, y in zip(a, A))))
    worst = mp.inf; flip = 0; inc = 0
    for trial in range(600):
        m = random.randint(2, 6); a = [mp.mpf(random.random()) for _ in range(m)]; a = [x/sum(a) for x in a]
        A = [mp.mpf(random.choice([0.3, 1, 3, 10]))*mp.mpf(random.gauss(0, 1)) for _ in range(m)]
        d = D(A, a); worst = min(worst, d)
        Ab = [abs(x) for x in A]
        if D(Ab, a) > d + mp.mpf(10)**-30: flip += 1
        cur = sorted(zip(Ab, a)); q0 = Q([v for v, _ in cur], [w for _, w in cur])
        while len(cur) > 1:
            (b, wb), (t, wt) = cur[0], cur[-1]
            sm = min((t-cur[-2][0])*wt, (cur[1][0]-b)*wb) if len(cur) > 2 else (t-b)/(1/wt+1/wb)
            for k in range(1, 5):
                ss = sm*k/4; new = list(cur[1:-1]) + [(b+ss/wb, wb), (t-ss/wt, wt)]
                q1 = Q([v for v, _ in new], [w for _, w in new])
                if q1 > q0 + mp.mpf(10)**-28: inc += 1
                q0 = q1
            new.sort(); merged = []
            for v, w in new:
                if merged and abs(merged[-1][0]-v) < mp.mpf(10)**-25: merged[-1] = (merged[-1][0], merged[-1][1]+w)
                else: merged.append((v, w))
            cur = merged
    print(f'g = {G[:8]}: min D = {mp.nstr(worst, 6)}, flip violations {flip}, descent increases {inc}')
