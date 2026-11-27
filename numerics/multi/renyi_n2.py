# Renyi, n = 2: Part III of the Shannon proof carries over if Omega_g(t) = 4cosh^2(t/2) h_g(t) is nondecreasing on
# [0, inf), where h_g(t) = (l(g t) - g l(t))/(1-g), l(t) = log(2cosh(t/2)) (binary Renyi entropy at logit t).
# Checks (40 digits): (1) Delta_g(A,0) = h_g'(A) + 2 h_g(A) l'(A) >= 0 on a grid (= Omega_g'/(4cosh^2));
# (2) rho(t) = -h_g''(t)/l''(t) is decreasing; (3) Delta_g(A,B) >= 0 on a grid A >= B >= 0;
# (4) Gemini's global counterexample for g > 1: X = (2q, 0, dust), Y = (0, 2q, dust).
import mpmath as mp
mp.mp.dps = 40
l = lambda t: mp.log(2*mp.cosh(t/2)); l1 = lambda t: mp.tanh(t/2)/2; l2 = lambda t: 1/(4*mp.cosh(t/2)**2)
def hg(t, g): return (l(g*t) - g*l(t))/(1-g)
def hg1(t, g): return g*(l1(g*t) - l1(t))/(1-g)
def hg2(t, g): return g*(g*l2(g*t) - l2(t))/(1-g)
def Delta(A, B, g): return hg1(A, g) - hg1(B, g) + 2*hg(A, g)*(l1(A) - l1(B))
ts = [mp.mpf(k)/100 for k in range(1, 100)] + [mp.mpf(k)/10 for k in range(10, 400)] + [mp.mpf(k) for k in range(40, 300, 5)]
for g in ['0.05', '0.3', '0.7', '0.95', '1.05', '1.2', '1.3', '1.38', '1.386', 2*mp.log(2), '1.387', '1.39', '1.5']:
    g = mp.mpf(g)
    d0 = min(Delta(A, 0, g)/A for A in ts)          # normalized by A (Delta ~ (2log2-g)A/4 near 0)
    r = [-hg2(t, g)/l2(t) for t in ts]; mono = all(r[i+1] <= r[i] + mp.mpf(10)**-30 for i in range(len(r)-1))
    dAB = min(Delta(A, B, g) for A in ts[::7] for B in ts[::7] if B <= A)
    print(f'g = {mp.nstr(g, 8)}: min Delta(A,0)/A = {mp.nstr(d0, 6)}, rho decreasing: {mono}, min Delta(A,B) on grid = {mp.nstr(dAB, 6)}')
for g, q2, N in [(1.35, 0.25, 10**4), (1.2, 0.2, 10**7), (1.05, 0.2, 10**40)]:
    g = mp.mpf(g); q2 = mp.mpf(q2); d = mp.mpf(10)**-30
    Sg = q2**g + d**g + N*((1-q2-d)/N)**g; HX = mp.log(Sg)/(1-g)
    z12 = mp.sqrt(q2*d); K = 2*z12 + (1-q2-d); Z = [z12/K, z12/K] + [((1-q2-d)/N)/K]
    HZ = mp.log(2*Z[0]**g + N*Z[2]**g)/(1-g)
    print(f'Gemini counterexample g={mp.nstr(g,4)}, 2q={q2}, N={N:.0e}: LHS {mp.nstr(HX, 8)}, RHS {mp.nstr(K**2*HZ, 8)}, D {mp.nstr(HX-K**2*HZ, 6)}')
