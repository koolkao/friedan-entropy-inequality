# n = 2, m distributions: check (1) the inequality, (2) the flip step, (3) the Robin Hood descent
# (move the top group down and the bottom group up, Z fixed) is monotone: Q = L/K^2 never increases.
import mpmath as mp, random, sys
mp.mp.dps = 50
random.seed(int(sys.argv[1]) if len(sys.argv) > 1 else 1)
l = lambda t: mp.log(2*mp.cosh(t/2))
def h(t):
    p = 1/(1+mp.e**(-t)); q = 1-p
    return -(p*mp.log(p) + q*mp.log(q))
Om = lambda t: 4*mp.cosh(t/2)**2*h(t)
def D(A, a):
    w = sum(ai*Ai for ai, Ai in zip(a, A))
    return sum(ai*h(Ai) for ai, Ai in zip(a, A)) - Om(w)*mp.e**(-2*sum(ai*l(Ai) for ai, Ai in zip(a, A)))
def Q(A, a):
    w = sum(ai*Ai for ai, Ai in zip(a, A)); lK = l(w) - sum(ai*l(Ai) for ai, Ai in zip(a, A))
    return sum(ai*h(Ai) for ai, Ai in zip(a, A))*mp.e**(-2*lK)
worstD = mp.inf; flipbad = 0; rhbad = 0; steps = 0
for trial in range(int(sys.argv[2]) if len(sys.argv) > 2 else 2000):
    m = random.randint(3, 6)
    a = [mp.mpf(random.random()) for _ in range(m)]; s = sum(a); a = [x/s for x in a]
    A = [mp.mpf(random.choice([1, 3, 10]))*mp.mpf(random.gauss(0, 1)) for _ in range(m)]
    d = D(A, a); worstD = min(worstD, d/max(1-mp.e**(l(sum(x*y for x, y in zip(a, A))) - sum(x*l(y) for x, y in zip(a, A))), mp.mpf(10)**-40))
    Ab = [abs(x) for x in A]
    if D(Ab, a) > d + mp.mpf(10)**-40: flipbad += 1
    # Robin Hood on Ab
    vals = sorted(set(Ab)); grp = {v: sum(ai for ai, Ai in zip(a, Ab) if Ai == v) for v in vals}
    cur = [(v, grp[v]) for v in vals]  # ascending
    q0 = Q([v for v, _ in cur], [g for _, g in cur])
    while len(cur) > 1:
        (b, wb), (t, wt) = cur[0], cur[-1]
        nb = cur[1][0] if len(cur) > 2 else None; nt = cur[-2][0] if len(cur) > 2 else None
        # move: top down by s/wt, bottom up by s/wb; stop when top hits nt or bottom hits nb or they meet
        smax = []
        if len(cur) > 2: smax = [(t-nt)*wt, (nb-b)*wb]
        else: smax = [(t-b)/(1/wt+1/wb)]
        sm = min(smax)
        # check monotonicity along the move at several points
        for k in range(1, 6):
            ss = sm*k/5
            new = [(v, g) for v, g in cur[1:-1]] + [(b+ss/wb, wb), (t-ss/wt, wt)]
            q1 = Q([v for v, _ in new], [g for _, g in new]); steps += 1
            if q1 > q0 + mp.mpf(10)**-35: rhbad += 1
            q0 = q1
        new = sorted(new); merged = []
        for v, g in new:
            if merged and abs(merged[-1][0]-v) < mp.mpf(10)**-30: merged[-1] = (merged[-1][0], merged[-1][1]+g)
            else: merged.append((v, g))
        cur = merged
print('min D/(1-K)', mp.nstr(worstD, 8), 'flip violations', flipbad, 'RH steps', steps, 'RH increases', rhbad)
