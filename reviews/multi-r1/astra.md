# astra (282 s)

| Claim | Verdict |
|---|---|
| Theorem M for all \(n,m\), assuming the stated two-distribution theorem | **CORRECT.** The Hessian calculation and the induction on the number of weights both work, including for affinely dependent log-probability vectors. |
| Sharpness of the exponent \(2\) | **CORRECT** as a universal claim, already for \(n=m=2\). |
| For every Rényi order \(\gamma>1\), some finite \(n\) gives a counterexample | **CORRECT.** The elementary construction in `proof-clean.md` §5.2 proves this directly. |
| On two points, for all finite mixtures, the exact range is \(0<\gamma\le 2\log 2\), with \(\gamma=1\) supplied by Shannon | **CORRECT.** The interval subdivision has no coverage gap. There is also a short analytic proof of its target inequality, given below, so the verdict does not depend on the reported Python run. |

### 1. The index lemma and the maximum argument

In `proof-clean.md` §2, lines 45–61, I get the stated Hessian. At \(S=1\), put \(u=E[y]\), \(\lambda_i=-\log P_i\), and \(d_i=H+\lambda_i-1\). The diagonal contribution from the second derivatives of \(S,T\) is \(E[d y^2]\). The other contribution is
\[
3u^2-2uE[(1-\lambda)y]=u^2+2uE[\lambda y].
\]
Substituting \(\lambda=d+1-H\) and \(E[d]=2H-1\) gives
\[
q(y)=E[d(y+u)^2]+4(1-H)u^2.
\]
Thus \(v=y+u\mathbf1\) gives exactly \(q=E[dv^2]+(1-H)(Ev)^2\). The change is invertible because \(Ev=2u\). Translation to \(S=1\) is valid because translating the argument by \(c\mathbf1\) multiplies the entire Hessian by \(e^{2c}>0\).

The “at most one big atom” proof in §2, lines 30–37, works. There is a shorter proof that avoids its decimal estimates. Let \(p_*=\max_iP_i\). Then \(H\ge-\log p_*\), so
\[
d_i<0\quad\Longrightarrow\quad P_i p_*>e^{-1}.
\]
If a distinct index attains \(p_*\), then \(P_i+p_*\le1\) and \(P_i p_*\le1/4<e^{-1}\). Hence only a unique largest atom can have \(d_i<0\). Also \(d_i<0\) implies \(H<1+\log P_i\le1\).

This proves the index assertion in both cases. If all \(d_i\ge0\), the form is nonnegative on \(\ker E\). If \(d_i<0\) only at \(i=i_*\), then \(1-H>0\), and the form is nonnegative on \(\{v_{i_*}=0\}\). Each is a hyperplane, so every two-dimensional subspace meets it in a nonzero vector. This proves precisely the property §3 needs.

**The perturbation is essential.** A Hessian with at most one negative eigenvalue can occur at an interior maximum in dimension two, as \(-s^4-t^4\) shows at the origin. `proof-clean.md` §3, lines 80–100, makes the stronger argument correctly. Fix the \(k\) log-probability vectors. The function being maximized on the **closed weight simplex** is
\[
\phi_\varepsilon(a)=g\!\left(\sum_j a_jx_j\right)-\sum_j a_jg(x_j)+\varepsilon\|a\|^2,\qquad \varepsilon>0.
\]
It extends smoothly to the entire affine weight plane, since \(g\) is smooth on all of \(\mathbb R^n\). At a relative interior maximizer every direction \(b\) with \(\sum b_j=0\) is feasible for small displacements of either sign. The second derivative test would give
\[
q_{x(a)}(Jb)\le-2\varepsilon\|b\|^2,\qquad Jb=\sum_j b_jx_j.
\]
For nonzero \(b\) this first forces \(Jb\ne0\), and then forces \(q\) to be negative definite on the whole image of the tangent space. That image would have dimension \(k-1\ge2\). This also resolves the potential rank defect when vertices repeat or are affinely dependent.

Consequently a maximizer lies on a face. Deleting one zero weight invokes \(C(k-1)\), even if several weights vanish. Since \(\|a\|^2\le1\) on the simplex, this gives \(\phi\le\varepsilon\) everywhere. The induction starts with the identity at \(k=1\) and the assumed `classical-proof.md` theorem at \(k=2\). It never invokes the dimension argument on an edge. Section 4’s sharpness example also checks out, since \(t^{s/2}/(t\log(1/t))\to\infty\) for \(s<2\).

### 2. Rényi counterexamples and the binary reduction

In `proof-clean.md` §5.2, fix \(b=2q\in(0,1)\). The two private atoms disappear from the geometric product, and the \(N\) shared atoms retain total mass \(1-b\). Hence the right side is \((1-b)^2\log N\), while each input entropy satisfies
\[
H_\gamma(X)=\frac{\log\!\left(b^\gamma+(1-b)^\gamma N^{1-\gamma}\right)}{1-\gamma}
<\frac{\gamma}{\gamma-1}\log(1/b).
\]
The inequality sign is correct because \(1-\gamma<0\). Any integer \(N\) with \((1-b)^2\log N\) above this fixed bound gives a strict counterexample. Continuity gives one with strictly positive coordinates in that same dimension.

The local calculation in §5.1 agrees with differentiating the log normalizers of the two tilts. At uniform \(P\) the coefficient of \(a(1-a)t^2\) is \((\log n-\gamma/2)\operatorname{Var}_P(s)\). In the two-heavy-atom calculation of §5.2, writing \(N=\sum_iP_i^\gamma\) and \(\rho=2p^\gamma/N\), I likewise get the displayed sign \(2p\gamma-4p\log N-\gamma^2\rho\). The global construction already proves the claim without either expansion. One qualification matters for the wording “\(n\)-free threshold”: the paper proves that \(1\) is the **largest order valid in every dimension**. Validity at every smaller positive order in every dimension is explicitly left open in §5.4. The searches for \(n=3,4\) in §5.3 likewise do not prove exact thresholds there.

For the binary theorem in §6, the flip and the descent have the correct directions. The right side before the flip is
\[
\Omega_\gamma(w)\exp\!\left(-2\sum_j a_j l(A_j)\right).
\]
Taking absolute values increases \(|w|\) and preserves the exponential factor and the left side. Once all logits are nonnegative, moving the extreme groups toward one another preserves \(w\). Along that segment the derivative of \(L/K^2\) has the sign of
\[
-\big[h_\gamma'(A)-h_\gamma'(B)+2L(l'(A)-l'(B))\big].
\]
Since \(L\ge h_\gamma(A)\), condition (ii) suffices. Grouping ties before each move makes the extreme group weights positive and reduces the number of distinct logits at every collision.

Lemma R1’s derivative and monotonicity signs are correct. In Lemma R2, the same convexity of \(W_r\) applies on both sides of \(x=r\). For \(\gamma<1\), \(W_r'(r)\ge0\) follows from the stated \(k\), whose second derivative is negative and whose endpoint values are zero. The proof of \(f''\ge0\) also checks out, including \(u=\log(1+w)/w\ge\log2\) for \(0<w\le1\) by concavity of \(\log(1+w)\). For \(\gamma>1\), the sentence “Now \(W_r\) is concave” is a **sign typo**. The subsequent calculation correctly uses concavity of **\(-W_r\)**. Its two endpoint values therefore suffice.

Finally, \(h_\gamma(A)=\log2-\gamma A^2/8+O(A^4)\). Multiplying by \(4\cosh^2(A/2)\) gives the stated coefficient \(\log2-\gamma/2\). For every \(\gamma>2\log2\), the symmetric flipped pair violates the inequality for all sufficiently small nonzero \(A\). This is failure already for two inputs. A single input always gives equality.

### 3. An analytic replacement for the interval check

The only computer-assisted inequality in §6 is \(E(r)\ge0\) at \(c=2\log2\). It follows by counting zeros of a function with eight monomials.

Set \(F(r)=E(r)/(1-r)\). For \(r=e^{-A}\), direct simplification gives
\[
F(e^{-A})=l(A)-\frac{l(cA)}c
-\frac12\left(\frac{\tanh(cA/2)}{\tanh(A/2)}-1\right).
\]
This extends analytically through \(A=0\) and is even, so \(F(r)=F(1/r)\). Expanding at zero gives
\[
F(e^{-A})
=(c-1)\left(\frac{\log2}{c}-\frac12\right)
+\frac{(c-1)(c^2+c-3)}{24}A^2+O(A^4).
\]
The constant vanishes, and the quadratic coefficient is positive since \(4/3<c<2\). Thus \(F(1)=0\) and \(F'(r)<0\) immediately to the left of \(1\).

Differentiating the original expression for \(F\) and clearing the denominator gives
\[
\begin{aligned}
P(r)&=r(1+r)(1+r^c)^2(1-r)^2F'(r)\\
&=r^3-3r^2
 +(1-r)\big[c(1+r)^2-(1-r)^2\big]r^c
 +(3r-1)r^{2c}.
\end{aligned}
\]
In particular \(P(r)\sim(c-1)r^c>0\) near zero. On expansion, \(P\) has **at most eight distinct real powers of \(r\)**. A nonzero sum of \(k\) distinct real powers has at most \(k-1\) positive zeros counted with multiplicity. To see this, divide by the lowest power, differentiate to remove the constant, and apply Rolle’s theorem with multiplicities inductively.

There are therefore at most seven positive zeros counted with multiplicity. The zero at \(1\) accounts for at least three, because \(F'(1)=0\) and the multiplier contains \((1-r)^2\). Every zero in \((0,1)\) has a reciprocal zero of the same multiplicity in \((1,\infty)\), by \(F(r)=F(1/r)\). This leaves at most two zeros counted with multiplicity in \((0,1)\). Since \(P\) is positive near zero and negative near one, that count must be odd. It is exactly one.

Hence \(F\) first increases and then decreases on \((0,1)\). Its endpoint values are \(F(0+)=F(1)=0\), so \(F>0\) there, and \(E=(1-r)F>0\). This proves the critical-order step without transcendental interval certificates.

### 4. What the submitted script establishes

I reviewed `renyi_E_rigorous.py` from the supplied text without executing it. The subdivision in lines 29–41 covers the claimed ranges. The endpoints are passed as decimal strings. Each box uses the lower endpoint of `a` and upper endpoint of `b`. If the computed midpoint is itself a nondegenerate interval, the two child boxes **overlap**. The acceptance tests require a strictly positive lower bound or a strictly negative upper bound. All of \([0.001,0.98]\) and \([0.98,1]\), including their join, are accounted for on successful returns.

The live evaluations use `mpmath.iv` interval operations with outward rounding, including the enclosure of \(c\) in line 17. The third derivative actually tested is `E3f(x,C)` from lines 25–28 and 38. The ordinary `mpmath` lambdifications and the stub `E3iv` are unused. As a computer-assisted proof this relies on successful returns and the enclosing behavior of the interval primitives. The box counts are reported runs. Lines 38–43 print results without asserting success, and `nsimplify` in line 12 is not an exact-zero certificate. The expansion above independently gives \(E(1)=E'(1)=E''(1)=0\) exactly.

The small-\(r\) bound in §6(d) is valid and can be shortened. Since \(0<r^c<r\), one has \((r-r^c)/(1+r^c)\le r-r^c\). Using the two stated log bounds then gives directly
\[
E(r)\ge (1-1/c)r^c-\tfrac32r^2.
\]
Thus there is no uncovered tail. The Python script supplies no Lean proof term. The analytic argument above removes that dependency for a formalization under the specified axioms.

### 5. Boundary cases and attribution

Sections 3 and 6 handle zeros correctly **at fixed weights**. Delete zero weights first using \(0^0=1\). For the remaining weights every coordinate power is continuous down to zero. At \(K>0\), normalization and both entropies are continuous, so uniform smoothing is legitimate. At \(K=0\), nonnegativity of the left side suffices. At \(K=1\), coordinatewise weighted AM–GM must be equality in every coordinate, since its nonnegative deficits sum to \(1-K=0\). All positive-weight distributions therefore coincide, and the claimed inequality is equality. This includes a single active weight. For \(n=1\) both entropies vanish.

I know the MathOverflow question 138395 identified in `classical-proof.md` as the source of the two-distribution Shannon problem. I do not know a published reference for this particular Hessian index lemma, its application to Theorem M, or the exact binary Rényi threshold.

