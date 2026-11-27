# (1) Schur-convexity of g(x) = (sum e^x)^2 H(softmax x): (x_i-x_j)(d_i g - d_j g) >= 0, two ways:
#     (a) analytic gradient d_i g = mu_i(C - K x_i);  (b) mpmath numeric derivative along e_i - e_j.
# (2) the pair-lemma bracket H(Z) - 1/2 log(Z_i Z_j) - t coth t >= 0.
import numpy as np, mpmath as mp
rng = np.random.default_rng(3); mp.mp.dps = 40
def g_mp(x):
    mu = [mp.e**xi for xi in x]; K = sum(mu); return K**2 * -sum((m/K)*mp.log(m/K) for m in mu)
wa = 1e9; wb = 1e9; wc = 1e9
for t in range(200000):
    n = rng.integers(2, 8); x = rng.normal(size=n) * rng.choice([0.3, 1, 3, 10]) - rng.uniform(0, 5)
    mu = np.exp(x); K = mu.sum(); Z = mu / K; H = -(Z*np.log(Z)).sum()
    C = -(mu*x).sum() + 2*K*np.log(K); grad = mu*(C - K*x)
    i, j = rng.choice(n, 2, replace=False)
    if x[i] == x[j] or K > 1: continue  # float cancellation for huge K; the region of interest is K <= 1
    wa = min(wa, (x[i]-x[j])*(grad[i]-grad[j]) / (abs(x[i]-x[j])*K*mu[i]))
    tt = 0.5*abs(x[i]-x[j]); wc = min(wc, H - 0.5*np.log(Z[i]*Z[j]) - tt/np.tanh(tt))
    if t < 2000:
        xm = [mp.mpf(v) for v in x]
        def f(s):
            y = list(xm); y[i] += s; y[j] -= s; return g_mp(y)
        dd = mp.diff(f, 0)
        wb = min(wb, (x[i]-x[j]) * dd / abs(x[i]-x[j]) / (K*mu[i]))
print('analytic Schur condition min (normalized):', wa)
print('mpmath directional-derivative Schur condition min (normalized):', mp.nstr(wb, 8))
print('pair bracket min:', wc)
