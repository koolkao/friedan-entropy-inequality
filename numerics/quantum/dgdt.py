# check the closed form dg/dt = (mu_i - mu_j) K [H(Z) - 1/2 log(Z_i Z_j) - t coth t] against mpmath diff
import mpmath as mp, random
mp.mp.dps = 50; random.seed(1); worst = 0
for it in range(500):
    n = random.randint(2, 7); x = [mp.mpf(random.gauss(-1, 2)) for _ in range(n)]
    i, j = random.sample(range(n), 2)
    def g(s):
        y = list(x); y[i] += s; y[j] -= s; mu = [mp.e**v for v in y]; K = sum(mu)
        return K**2 * -sum(m/K*mp.log(m/K) for m in mu)
    mu = [mp.e**v for v in x]; K = sum(mu); Z = [m/K for m in mu]; H = -sum(z*mp.log(z) for z in Z)
    t = (x[i]-x[j])/2
    cf = (mu[i]-mu[j])*K*(H - mp.log(Z[i]*Z[j])/2 - t*mp.coth(t))
    worst = max(worst, abs(cf - mp.diff(g, 0))/abs(cf))
print('max relative error of closed form:', mp.nstr(worst, 5))
