# Renyi n = 2 lemmas (proof.md Section 6), 50 digits:
#  (I1) identity: (1-g) (1+r) A Delta_g(A,0) = Psi(x),  r = e^{-A}, x = r^g, with
#       Psi(x) = log(1/x) [ (1-r) log(1/r) (f(x) - f(r)) - (x - r)/(1+x) ],  f(y) = log(1+y)/log(1/y);
#  (I2) f is convex on (0,1);   (I3) k(r) = (1-r^2) log(1+r) - r^2 log(1/r) >= 0 on (0,1);
#  (I4) Psi(x) >= 0 for r < x < 1 (g in (0,1)); Psi(x) <= 0 for r^(2 log 2) <= x < r (g in (1, 2 log 2]).
import mpmath as mp
mp.mp.dps = 50
l = lambda t: mp.log(2*mp.cosh(t/2)); l1 = lambda t: mp.tanh(t/2)/2
hg = lambda t, g: (l(g*t) - g*l(t))/(1-g); hg1 = lambda t, g: g*(l1(g*t) - l1(t))/(1-g)
D0 = lambda A, g: hg1(A, g) + 2*hg(A, g)*l1(A)
f = lambda y: mp.log(1+y)/mp.log(1/y)
def Psi(x, r): return mp.log(1/x)*((1-r)*mp.log(1/r)*(f(x)-f(r)) - (x-r)/(1+x))
err = 0
for A in ['0.01', '0.3', '1', '2.5', '7', '20']:
    for g in ['0.2', '0.6', '0.9', '1.1', '1.3']:
        A, g = mp.mpf(A), mp.mpf(g); r = mp.e**(-A)
        err = max(err, abs((1-g)*(1+r)*A*D0(A, g) - Psi(r**g, r))/max(abs(Psi(r**g, r)), mp.mpf(10)**-45))
print('(I1) max relative error of the identity:', mp.nstr(err, 5))
ys = [mp.mpf(k)/1000 for k in range(1, 1000)] + [mp.mpf(10)**(-k) for k in range(4, 40)]
print('(I2) min f\'\' on grid:', mp.nstr(min(mp.diff(f, y, 2) for y in ys), 6))
k = lambda r: (1-r**2)*mp.log(1+r) - r**2*mp.log(1/r)
print('(I3) min k on grid:', mp.nstr(min(k(y) for y in ys), 6))
w1 = w2 = mp.inf
for r in [mp.mpf(j)/200 for j in range(1, 200)] + [mp.mpf(10)**(-j) for j in range(3, 30, 3)]:
    for t in range(1, 60):
        x = r + (1-r)*mp.mpf(t)/60; w1 = min(w1, Psi(x, r)/mp.log(1/x))
        gam = 1 + (2*mp.log(2)-1)*mp.mpf(t)/59; x2 = r**gam
        w2 = min(w2, -Psi(x2, r)/(mp.log(1/x2)*(r - x2)))
print('(I4) min over g<1 of Psi/log(1/x):', mp.nstr(w1, 6), '  min over 1<g<=2log2 of -Psi/(log(1/x)(r-x)):', mp.nstr(w2, 6))
