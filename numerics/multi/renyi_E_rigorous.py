# Rigorous (interval-arithmetic) check of the one-variable inequality behind Renyi n = 2, g in (1, 2 log 2]:
#   E(r) = (1-r) [log(1+r) - log(1+r^c)/c] - (r - r^c)/(1+r^c) >= 0 on (0,1),  c = 2 log 2.
# (a) exact: E(1) = E'(1) = E''(1) = 0 (sympy, c symbolic = 2 log 2);
# (b) E''' < 0 on [r1, 1] by interval arithmetic => E(1-eps) = int_0^eps (eps-s)^2/2 (-E'''(1-s)) ds > 0 there;
# (c) E > 0 on [r0, r1] by interval arithmetic with adaptive bisection;
# (d) r in (0, r0]: explicit bound (proof.md 6.4): E >= r^c (1 - 1/c) - (7/2) r^2 > 0 for r <= r0 (r^{2-c} increasing).
import sympy as sp
from mpmath import iv, mp
r = sp.symbols('r', positive=True); c = 2*sp.log(2)
E = (1-r)*(sp.log(1+r) - sp.log(1+r**c)/c) - (r - r**c)/(1+r**c)
d1, d2, d3 = [sp.diff(E, r, k) for k in (1, 2, 3)]
print('(a) E(1) =', sp.simplify(E.subs(r, 1)), ' E\'(1) =', sp.nsimplify(sp.simplify(d1.subs(r, 1))), ' E\'\'(1) =', sp.simplify(d2.subs(r, 1)))
print('    numeric E\'(1), E\'\'(1) at 60 digits:', sp.N(d1.subs(r, 1), 60), sp.N(d2.subs(r, 1), 60))
iv.dps = 30
mp.dps = iv.dps
fE = sp.lambdify(r, E, modules=[{'log': iv.log}, 'mpmath'])
f3 = sp.lambdify(r, d3, modules=[{'log': iv.log}, 'mpmath'])
C = iv.mpf(2)*iv.log(iv.mpf(2))
def Eiv(x):
    rc = iv.exp(C*iv.log(x)); return (1-x)*(iv.log(1+x) - iv.log(1+rc)/C) - (x - rc)/(1+rc)
def E3iv(x):
    # third derivative, written out by sympy with c -> interval C
    expr = d3.subs(c, sp.Symbol('C'))
    return None
# build interval version of E''' via sympy with symbol C
Cs = sp.Symbol('C', positive=True)
Es = (1-r)*(sp.log(1+r) - sp.log(1+sp.exp(Cs*sp.log(r)))/Cs) - (r - sp.exp(Cs*sp.log(r)))/(1+sp.exp(Cs*sp.log(r)))
E3s = sp.diff(Es, r, 3)
E3f = sp.lambdify((r, Cs), E3s, modules=[{'log': iv.log, 'exp': iv.exp}])
def check(fun, lo, hi, want_pos, maxdepth=40):
    stack = [(iv.mpf(lo), iv.mpf(hi), 0)]; n = 0
    while stack:
        a, b, dpt = stack.pop(); x = iv.mpf([a.a, b.b]); v = fun(x); n += 1
        if (want_pos and v.a > 0) or ((not want_pos) and v.b < 0): continue
        if dpt > maxdepth: return False, (a, b, v), n
        m = (a.a + b.b)/2; stack += [(a, iv.mpf(m), dpt+1), (iv.mpf(m), b, dpt+1)]
    return True, None, n
r0, r1 = '1e-3', '0.98'
ok3, bad3, n3 = check(lambda x: E3f(x, C), r1, '1', want_pos=False)
print(f'(b) E\'\'\' < 0 on [{r1}, 1]:', ok3, bad3, 'boxes', n3)
assert ok3
okE, badE, nE = check(Eiv, r0, r1, want_pos=True)
print(f'(c) E > 0 on [{r0}, {r1}]:', okE, badE, 'boxes', nE)
assert okE
# (d) bound check at r0 and monotonic margin: need r^c (1-1/c) > 2 r^2 + r^{2c}, i.e. (1-1/c) > 2 r^{2-c} + r^c, worst at r = r0
x = iv.mpf(r0); marg = (1 - 1/C) - iv.mpf(3.5)*iv.exp((2-C)*iv.log(x))
print('(d) margin (1-1/c) - (7/2) r0^(2-c) =', marg)
assert marg.a > 0
# (a) numeric cross-check of E'(1) = E''(1) = 0
assert abs(sp.N(d1.subs(r, 1), 60)) < 1e-50 and abs(sp.N(d2.subs(r, 1), 60)) < 1e-50
print('ALL ASSERTS PASSED')
