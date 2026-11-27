# Checks Astra's analytic proof of E(r) > 0 (c = 2 log 2): F = E/(1-r), P(r) = r(1+r)(1+r^c)^2(1-r)^2 F'(r)
# equals r^3 - 3r^2 + (1-r)[c(1+r)^2 - (1-r)^2] r^c + (3r-1) r^{2c}; F(r) = F(1/r); P has one sign change on (0,1).
from mpmath import mp, mpf, log, diff, tanh, cosh
mp.dps = 50
c = 2*log(2)
E = lambda r: (1-r)*(log(1+r) - log(1+r**c)/c) - (r - r**c)/(1+r**c)
F = lambda r: E(r)/(1-r)
P = lambda r: r**3 - 3*r**2 + (1-r)*(c*(1+r)**2 - (1-r)**2)*r**c + (3*r-1)*r**(2*c)
l = lambda t: log(2*cosh(t/2))
worst = 0
for k in range(1, 200):
    r = mpf(k)/200
    lhs = r*(1+r)*(1+r**c)**2*(1-r)**2*diff(F, r)
    worst = max(worst, abs(lhs - P(r))/(1+abs(P(r))))
    A = -log(r)
    Fa = l(A) - l(c*A)/c - (tanh(c*A/2)/tanh(A/2) - 1)/2
    assert abs(Fa - F(r)) < mpf(10)**-40, (r, Fa, F(r))
    assert abs(F(r) - F(1/r)) < mpf(10)**-40
print('P identity max rel err', worst)
assert worst < mpf(10)**-35
# sign changes of P on (0,1) on a fine grid, and positivity of E
signs = []; prev = None; changes = 0
for k in range(1, 20000):
    r = mpf(k)/20000
    s = P(r) > 0
    if prev is not None and s != prev: changes += 1
    prev = s
    assert E(r) > 0
print('sign changes of P on (0,1):', changes)
assert changes == 1
# eight exponents of P after expansion: 3, 2, c, c+1, c+2, c+3, 2c+1, 2c (distinct)
ex = sorted([3, 2, c, c+1, c+2, c+3, 2*c+1, 2*c]); print('exponents', [float(e) for e in ex])
assert all(ex[i+1] - ex[i] > mpf('1e-3') for i in range(7))
print('ok')
