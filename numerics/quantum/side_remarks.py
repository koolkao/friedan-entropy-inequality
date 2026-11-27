# Side remarks in QUANTUM.md section 6 (classical Renyi / Tsallis analogues), checked in exact-input mpmath arithmetic.
#   D = a H_g(X) + (1-a) H_g(Y) - K^2 H_g(Z),  z_i = X_i^a Y_i^(1-a), K = sum z, Z = z/K.
# (1) Renyi order 2, a = 1/2, X = (1/2+e, 1/2-e), Y = (1/2-e, 1/2+e): closed form D = 4e^2 log 2 - log(1+4e^2) < 0.
# (2) Near-uniform second-order coefficient c(g) = lim D/e^2 for that family at a = 1/2:
#     Renyi: 4 log 2 - 2g (negative iff g > 2 log 2); Tsallis: 4 T0 - g 2^(2-g), T0 = (1-2^(1-g))/(g-1).
# (3) The Tsallis g = 10 point of renyi.py (n = 2), with its printed (rounded) inputs taken as exact decimals,
#     also enclosed by mpmath interval arithmetic (iv), which certifies the sign of D.
# (4) Renyi, any g > 1, high dimension (construction from the Astra 6.2 referee, v1.1 review): a = 1/2 on m + 2 atoms,
#     X = (1/2, 0, 1/(2m) x m), Y = (0, 1/2, 1/(2m) x m): K = 1/2, Z uniform on m atoms,
#     H_g(X) = (g log 2 - log(1 + m^(1-g)))/(g-1) stays bounded while K^2 H_g(Z) = (log m)/4 grows.
#     Evaluated with multiplicities (closed form), and directly on a faithful perturbation for g = 2, m = 1000.
import mpmath as mp

def Hg(P, g, kind):
    if g == 1: return -sum(t * mp.log(t) for t in P if t > 0)
    s = sum(t ** g for t in P)
    return mp.log(s) / (1 - g) if kind == 'renyi' else (1 - s) / (g - 1)

def D(X, Y, a, g, kind):
    z = [x ** a * y ** (1 - a) for x, y in zip(X, Y)]; K = sum(z)
    return a * Hg(X, g, kind) + (1 - a) * Hg(Y, g, kind) - K ** 2 * Hg([t / K for t in z], g, kind), K

for dps in (50, 100):
    mp.mp.dps = dps
    print(f'--- {dps} digits')
    # (1)
    for e in ['0.01', '0.1', '0.25', '0.4', '0.49']:
        e = mp.mpf(e); X = [mp.mpf(1) / 2 + e, mp.mpf(1) / 2 - e]; Y = X[::-1]
        d, K = D(X, Y, mp.mpf(1) / 2, 2, 'renyi')
        closed = 4 * e ** 2 * mp.log(2) - mp.log(1 + 4 * e ** 2)
        print(f'(1) Renyi-2 e={mp.nstr(e, 3)}: D = {mp.nstr(d, 12)}  closed form {mp.nstr(closed, 12)}  K = {mp.nstr(K, 10)}')
    # (2)
    e = mp.mpf(10) ** (-dps // 4)
    X = [mp.mpf(1) / 2 + e, mp.mpf(1) / 2 - e]; Y = X[::-1]
    for kind in ['renyi', 'tsallis']:
        for g in ['0.5', '1.2', '1.38', '1.39', '2', '2.25', '2.5', '2.75', '3', '4', '10']:
            g = mp.mpf(g)
            num = D(X, Y, mp.mpf(1) / 2, g, kind)[0] / e ** 2
            pred = 4 * mp.log(2) - 2 * g if kind == 'renyi' else 4 * (1 - 2 ** (1 - g)) / (g - 1) - g * 2 ** (2 - g)
            print(f'(2) {kind:7s} g={mp.nstr(g, 4):5s} D/e^2 = {mp.nstr(num, 10):>14s}  predicted {mp.nstr(pred, 10)}')
    # Tsallis coefficient on a fine grid of (2, 3)
    worst = max(4 * (1 - 2 ** (1 - g)) / (g - 1) - g * 2 ** (2 - g) for g in [2 + mp.mpf(k) / 1000 for k in range(1, 1000)])
    print('(2) Tsallis: max of the coefficient over g = 2.001, ..., 2.999:', mp.nstr(worst, 6))
    for g, e in [('2.5', '0.1'), ('2.25', '0.1'), ('2', '0.1'), ('2', '0.3')]:
        g = mp.mpf(g); e = mp.mpf(e); X = [mp.mpf(1) / 2 + e, mp.mpf(1) / 2 - e]
        print(f'(2) Tsallis g={mp.nstr(g, 3)}, a=1/2, e={mp.nstr(e, 2)}: D = {mp.nstr(D(X, X[::-1], mp.mpf(1) / 2, g, "tsallis")[0], 12)}')
    # (3)
    X = [mp.mpf('0.124915'), mp.mpf('0.875085')]; Y = [mp.mpf('0.257893'), mp.mpf('0.742107')]
    d, K = D(X, Y, mp.mpf('0.995'), 10, 'tsallis')
    print(f'(3) Tsallis g=10, a=0.995, X={[str(x) for x in X]}, Y={[str(y) for y in Y]}: D = {mp.nstr(d, 12)}, K = {mp.nstr(K, 12)}')

print('--- (3) interval enclosure (mpmath iv, 60 digits)')
from mpmath import iv
iv.dps = 60
Xi = [iv.mpf('0.124915'), iv.mpf('0.875085')]; Yi = [iv.mpf('0.257893'), iv.mpf('0.742107')]; ai = iv.mpf('0.995')
zi = [iv.exp(ai * iv.log(x) + (1 - ai) * iv.log(y)) for x, y in zip(Xi, Yi)]; Ki = zi[0] + zi[1]
Ti = lambda P: (1 - sum(t ** 10 for t in P)) / 9
Di = ai * Ti(Xi) + (1 - ai) * Ti(Yi) - Ki ** 2 * Ti([t / Ki for t in zi])
lo, hi = mp.mpf(Di.a.a), mp.mpf(Di.b.b)
print(f'(3) D in [{mp.nstr(lo, 15)}, {mp.nstr(hi, 15)}]; width {mp.nstr(hi - lo, 3)}; upper end < 0: {hi < 0}')
print('--- (4) Renyi, high dimension (50 digits)')
mp.mp.dps = 50
for g, m in [('1.2', 2 ** 25), ('1.5', 2 ** 13), ('2', 1000), ('3', 100)]:
    g = mp.mpf(g); m = mp.mpf(m)
    HX = (g * mp.log(2) - mp.log(1 + m ** (1 - g))) / (g - 1)
    print(f'(4) g={mp.nstr(g, 3)}, m={int(m)}: LHS = {mp.nstr(HX, 10)}, K^2 H_g(Z) = {mp.nstr(mp.log(m) / 4, 10)}, D = {mp.nstr(HX - mp.log(m) / 4, 10)}')
m = 1000; d = mp.mpf(10) ** -6
X = [mp.mpf(1) / 2, d] + [mp.mpf(1) / (2 * m)] * m; Y = [d, mp.mpf(1) / 2] + [mp.mpf(1) / (2 * m)] * m
X = [t / sum(X) for t in X]; Y = [t / sum(Y) for t in Y]
dd, K = D(X, Y, mp.mpf(1) / 2, 2, 'renyi')
print(f'(4) g=2, m=1000, faithful perturbation (zeros -> 1e-6, renormalized), direct: D = {mp.nstr(dd, 10)}, K = {mp.nstr(K, 10)}')
