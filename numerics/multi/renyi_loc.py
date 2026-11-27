# Local second-order coefficient of the Renyi version at X = Y = P (n = 2, P = (p, 1-p)):
# X = P + e(1-a)d, Y = P - e a d with d = (1,-1). c(p, a, g) = lim D/e^2 (50 digits, e = 1e-15).
# Local threshold g_loc(p, a) = sup{g : c >= 0}. Scan p, a.
import mpmath as mp
mp.mp.dps = 60
def Hg(P, g): return mp.log(sum(t**g for t in P))/(1-g)
def coef(p, a, g, e=mp.mpf(10)**-15):
    P = [p, 1-p]; d = [1, -1]
    X = [P[i]+e*(1-a)*d[i] for i in range(2)]; Y = [P[i]-e*a*d[i] for i in range(2)]
    z = [x**a*y**(1-a) for x, y in zip(X, Y)]; K = sum(z)
    return (a*Hg(X, g)+(1-a)*Hg(Y, g) - K**2*Hg([t/K for t in z], g))/e**2/(a*(1-a))
def thr(p, a):
    f = lambda g: coef(p, a, g)
    lo, hi = mp.mpf('0.5'), mp.mpf(6)
    if f(hi) > 0: return hi
    return mp.findroot(f, (mp.mpf('1.01'), hi), solver='anderson') if f(mp.mpf('1.01')) > 0 else None
print('2log2 =', mp.nstr(2*mp.log(2), 12))
for a in ['0.1', '0.5', '0.9']:
    row = []
    for p in ['0.5', '0.45', '0.4', '0.3', '0.2', '0.1', '0.05', '0.01']:
        t = thr(mp.mpf(p), mp.mpf(a)); row.append((p, mp.nstr(t, 8) if t else None))
    print('a', a, row)
