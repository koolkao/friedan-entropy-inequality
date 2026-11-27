# Local Renyi threshold on n = M + 2 points along the family P = (p, p, dust: M atoms of (1-2p)/M), direction (1,-1,0..):
# coefficient sign = 2 p g - 4 p log N - g^2 rho,  N = 2p^g + M^(1-g) (1-2p)^g,  rho = 2 p^g / N.
# gamma_loc(n) = inf_p sup{g : coefficient >= 0 on (1, g]}. Compare with 2 log 2.
import mpmath as mp
mp.mp.dps = 40
def coef(g, p, M):
    N = 2*p**g + M**(1-g)*(1-2*p)**g; rho = 2*p**g/N
    return 2*p*g - 4*p*mp.log(N) - g**2*rho
def thr(p, M):
    lo, hi = mp.mpf(1) + mp.mpf(10)**-12, 2*mp.log(2) + mp.mpf('0.5')
    if coef(hi, p, M) >= 0: return hi
    if coef(lo, p, M) < 0: return lo
    for _ in range(100):
        mid = (lo+hi)/2
        if coef(mid, p, M) >= 0: lo = mid
        else: hi = mid
    return lo
print('2 log 2 =', mp.nstr(2*mp.log(2), 10))
for M in [1, 2, 5, 10, 30, 100, 1000, 10**4, 10**6, 10**9, 10**15, 10**30, 10**100]:
    best = min((thr(mp.mpf(p)/1000, mp.mpf(M)), p) for p in list(range(1, 500, 3)))
    print(f'n = M+2 = {M}+2: min_p local threshold {mp.nstr(best[0], 10)} at p = {best[1]/1000}')
