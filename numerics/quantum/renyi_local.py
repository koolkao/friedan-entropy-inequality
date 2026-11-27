# local (second-order) coefficient of D for Renyi/Tsallis versions at X = Y = p, along X = p + e u, Y = p + e v
import mpmath as mp
mp.mp.dps = 60
def Hg(P, g, kind):
    s = sum(t**g for t in P)
    if g == 1: return -sum(t*mp.log(t) for t in P)
    return mp.log(s)/(1-g) if kind == 'renyi' else (1-s)/(g-1)
def coef(p, u, v, a, g, kind, e=mp.mpf(10)**-12):
    X = [pi+e*ui for pi, ui in zip(p, u)]; Y = [pi+e*vi for pi, vi in zip(p, v)]
    z = [x**a*y**(1-a) for x, y in zip(X, Y)]; K = sum(z)
    return (a*Hg(X, g, kind)+(1-a)*Hg(Y, g, kind) - K**2*Hg([t/K for t in z], g, kind))/e**2
for kind in ['renyi', 'tsallis']:
    print(kind)
    for g in ['0.5', '0.9', '1.1', '1.2', '1.25', '1.3', '1.35', '1.4', '2']:
        g = mp.mpf(g)
        vals = [coef([mp.mpf(1)/2]*2, [1, -1], [-1, 1], mp.mpf(a), g, kind) for a in ['0.1', '0.5', '0.9']]
        # uniform on 2 points, X-Y opposite; coefficient / (a(1-a))
        print('  gamma', mp.nstr(g, 4), [mp.nstr(c/(mp.mpf(a)*(1-mp.mpf(a))), 8) for c, a in zip(vals, ['0.1', '0.5', '0.9'])])
