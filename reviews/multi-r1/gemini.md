# gemini (487 s)

Here is a section-by-section audit of `proof-clean.md` and `renyi_E_rigorous.py` (assuming the machine-checked $m=2$ theorem of `classical-proof.md`).

---

## 1. Step-by-Step Verification

### Theorem M: Log coordinates, Index Lemma, and Induction (Sections 1–3)

* **Section 1 (Log coordinates):** Correct. With $S(x)=\sum_i e^{x_i}$, $P(x)=e^x/S(x)$, $T(x)=\sum_i x_i e^{x_i}$, we have $H(P(x))=\log S - T/S$, hence $g(x)=S^2 H(P(x)) = S^2\log S - S T$. Since $S(x) > 0$ on all of $\mathbb{R}^n$, $g$ is real-analytic on $\mathbb{R}^n$, satisfies $g(x+c\mathbf{1})=e^{2c}g(x)$, and for $x_j=\log X^{(j)}\in M=\{S=1\}$ we get $g(\sum a_j x_j)=K^2 H(Z)$ and $\sum a_j g(x_j)=\sum a_j H(X^{(j)})$.

* **Section 2, Lemma 1 ("at most one big atom"):** Correct.
  * If $P_i > e^{H-1}$, then $e^{H-1} < P_i \le 1 \implies H < 1$.
  * If $P_1, P_2 > p_0 := e^{H-1}$, then $p_0 \ge e^{-1}$ (since $H\ge 0$) and $2p_0 < P_1 + P_2 \le 1 \implies H < 1-\log 2 \approx 0.30685 < 0.31$. Moreover $P_1, P_2 \in (e^{-1}, 1-e^{-1})$.
  * By concavity of $\eta(t)=-t\log t$, $\eta(P_k) \ge \min(\eta(e^{-1}), \eta(1-e^{-1})) = \min(0.36788\ldots, 0.28995\ldots) > 0.28$, giving $H \ge \eta(P_1)+\eta(P_2) > 0.56 > 0.31 > H$, contradiction.
  * Note that $d_i := H + \log(1/P_i) - 1 < 0 \iff P_i > e^{H-1}$, linking Lemma 1 directly to Lemma 2.

* **Section 2, Lemma 2 (Index Lemma):** **Correct** — recomputed by hand from scratch.
  * Direct differentiation of $g(x)=S^2\log S - ST$ gives
    $$\frac{\partial g}{\partial x_i} = (2S\log S - T - S x_i)e^{x_i},$$
    $$\frac{\partial^2 g}{\partial x_i \partial x_k} = e^{x_i}e^{x_k}(2\log S + 1 - x_i - x_k) + \delta_{ik}e^{x_i}(2S\log S - T - S(x_i+1)).$$
  * By homogeneity $\operatorname{Hess} g(x+c\mathbf{1})=e^{2c}\operatorname{Hess} g(x)$, we may scale to $S=1$, where $e^{x_i}=P_i$, $x_i=-\lambda_i$, $T=-H$, $d_i=H+\lambda_i-1$:
    $$\operatorname{Hess} g_{ik} = \delta_{ik} P_i d_i + P_i P_k(1+\lambda_i+\lambda_k),$$
    so $q(y) = \mathbb{E}[d y^2] + (\mathbb{E} y)^2 + 2(\mathbb{E} y)\mathbb{E}[\lambda y]$. Matches `proof-clean.md` exactly.
  * Substituting $\lambda_i = d_i + (1-H)$, $c=\mathbb{E} y$, and $\mathbb{E}[d]=2H-1$:
    $$q(y) = \mathbb{E}[d y^2] + 2c\mathbb{E}[d y] + (3-2H)c^2 = \mathbb{E}[d(y+c)^2] + c^2(3-2H-(2H-1)) = \mathbb{E}[d(y+c)^2] + 4(1-H)c^2.$$
  * Setting $v = y + c\mathbf{1}$ gives an invertible linear map ($y = v - \frac{1}{2}(\mathbb{E} v)\mathbf{1}$, $\det(I + \mathbf{1}P^T)=2$) with $\mathbb{E} v = 2c$, so
    $$q(y) = \mathbb{E}[d v^2] + (1-H)(\mathbb{E} v)^2.$$
    (Sanity check: $y=\mathbf{1} \implies v=2\mathbf{1}$, $q(\mathbf{1})=4(2H-1)+4(1-H)=4H = \left.\frac{d^2}{ds^2}(e^{2s}H)\right|_{0}$.)
  * **Index bound:** On any $2$-dimensional subspace $W\subset\mathbb{R}^n$:
    * Case (A) (all $d_i\ge 0$): pick $0\ne v\in W$ with $\mathbb{E} v = 0$; then $\tilde q(v)=\mathbb{E}[d v^2]\ge 0$.
    * Case (B) (exactly one $d_{i_0}<0$, and $H<1$ by Lemma 1): pick $0\ne v\in W$ with $v_{i_0}=0$; then $\tilde q(v)=\sum_{i\ne i_0} P_i d_i v_i^2 + (1-H)(\mathbb{E} v)^2 \ge 0$.
    * Thus $q$ is negative definite on no $2$-dimensional subspace (so $\operatorname{Hess} g$ has at most one negative eigenvalue). For Lean formalization, you do not need eigenvalues or Sylvester's law at all—just state Lemma 2 directly in the "no $2$-dimensional negative-definite subspace" form (equivalently: for linearly independent $u_1,u_2$, some nontrivial linear combination has $q\ge 0$).

* **Section 3 (Induction and interior-maximum argument):** **Completely valid.** Checking every detail asked:
  * *Function and domain:* For fixed $x_1,\dots,x_k\in M$ ($k\ge 3$) and $\varepsilon > 0$, we maximize
    $$\phi_\varepsilon(a) = g\!\left(\sum_{j=1}^k a_j x_j\right) - \sum_{j=1}^k a_j g(x_j) + \varepsilon\sum_{j=1}^k a_j^2$$
    over the compact standard simplex $\Delta_{k-1}=\{a\in\mathbb{R}^k : a_j\ge 0,\ \sum a_j=1\}$.
  * *Twice differentiability:* Because $S(x)=\sum_{i=1}^n e^{x_i} > 0$ everywhere on $\mathbb{R}^n$, $g$ is $C^\infty$ on all of $\mathbb{R}^n$, so $\phi_\varepsilon$ is $C^\infty$ on all of $\mathbb{R}^k$ (in particular on the affine hyperplane $\{\sum a_j = 1\}$), with no singularities anywhere on $\Delta_{k-1}$ or its neighborhood.
  * *Why an interior maximum is impossible:* If a maximizer $a^*$ lies in $\operatorname{relint}(\Delta_{k-1}) = \{a\in\Delta_{k-1} : \forall j,\, a_j > 0\}$, then for every $b\in V_0=\{b\in\mathbb{R}^k : \sum b_j=0\}$, the segment $s\mapsto a^*+sb$ stays inside $\Delta_{k-1}$ for $|s|$ sufficiently small. Hence $s\mapsto \phi_\varepsilon(a^*+sb)$ has an unconstrained 1D local maximum at $s=0$, giving
    $$0 \ge \left.\frac{d^2}{ds^2}\phi_\varepsilon(a^*+sb)\right|_{s=0} = q_{x(a^*)}(Jb) + 2\varepsilon |b|^2, \qquad Jb := \sum_{j=1}^k b_j x_j.$$
    For every $b\in V_0\setminus\{0\}$, $2\varepsilon|b|^2 > 0$, so $q_{x(a^*)}(Jb) < 0$. This **simultaneously** forces:
    1. $J|_{V_0}$ is injective (if $Jb=0$ for $b\ne 0$, then $0=q_{x(a^*)}(0) < 0$, impossible — so duplicate $x_j$'s, affine dependence, $K=1$, $n=1$, and $k-1 > n$ are all ruled out automatically without case splits), and
    2. $q_{x(a^*)}$ is strictly negative definite on $J(V_0)$, which has dimension $\dim V_0 = k-1 \ge 2$, contradicting Lemma 2.
  * *Boundary faces, $m=2$, and well-foundedness:* Since $a^*\notin\operatorname{relint}(\Delta_{k-1})$, some $a^*_{j_0}=0$. Dropping index $j_0$ leaves $k-1$ points in $M$ with weights in $\Delta_{k-2}$ giving the same $\phi(a^*)$, so $\phi(a^*)\le 0$ by $C(k-1)$. Since $|a^*|^2=\sum (a^*_j)^2 \le \sum a^*_j = 1$, every $a\in\Delta_{k-1}$ satisfies $\phi(a)\le \phi_\varepsilon(a)\le \phi_\varepsilon(a^*)\le \varepsilon$; letting $\varepsilon\to 0^+$ yields $C(k)$. Base cases: $C(1)$ is $\phi\equiv 0$; $C(2)$ is the two-distribution theorem on all of $\Delta_1$ (including endpoints $a\in\{(1,0),(0,1)\}$ where $\phi=0$). The induction on $k\ge 2$ is well-founded; $k\ge 3$ is precisely where $\dim V_0 = k-1\ge 2$ kicks in.

* **Section 4 (Sharpness of $K^2$):** Correct (for all $n\ge 2, m\ge 2$).

---

### Rényi Counterexample Family for $\gamma > 1$ (Section 5)

* **Elementary global counterexample (Section 5, item 2):** **Correct and self-contained.**
  * For any $\gamma > 1$, $q\in(0,1/2)$, $N\ge 1$, $n=N+2$, $a=1/2$, $X=(2q,0,w,\dots,w)$, $Y=(0,2q,w,\dots,w)$ with $w=(1-2q)/N$: $K=1-2q$, $Z$ is uniform on $N$ points, so $K^2 H_\gamma(Z)=(1-2q)^2\log N \to \infty$ as $N\to\infty$.
  * Meanwhile $\sum X_i^\gamma = (2q)^\gamma + (1-2q)^\gamma N^{1-\gamma} > (2q)^\gamma$, and dividing by $1-\gamma < 0$ reverses the inequality: $H_\gamma(X)=H_\gamma(Y) < \frac{\gamma}{\gamma-1}\log\frac{1}{2q}$, independent of $N$. Thus LHS $<$ RHS for all large $N$. Strictly positive counterexamples follow by continuity since $K>0$ and $H_\gamma$ is continuous on the closed simplex for $\gamma > 0$.
* **Local condition and dust-family sketch (Section 5, items 1–2):** Recomputed by hand; all formulas are exact:
  * Along $X\propto P e^{(1-a)ts}$, $Y\propto P e^{-ats}$, $Z\equiv P$, $K(t)^2 = 1 - a(1-a)t^2\operatorname{Var}_P(s)+O(t^3)$, and $H_\gamma''(0)=D_2=\frac{\gamma}{1-\gamma}[\gamma\operatorname{Var}_{P_\gamma}(s)-\operatorname{Var}_P(s)]$, giving $D/(t^2 a(1-a)) \to D_2/2 + \operatorname{Var}_P(s)H_\gamma(P)$ and threshold $2\log n$ at uniform.
  * On the dust family with $s=(1,-1,0,\dots,0)$, $\operatorname{Var}_P(s)=2p$, $\operatorname{Var}_{P_\gamma}(s)=2p^\gamma/N_0=\rho$, and $D_2/2+\operatorname{Var}_P(s)H_\gamma(P) = \frac{1}{2(\gamma-1)}(2p\gamma - 4p\log N_0 - \gamma^2\rho) \to \frac{1}{2(\gamma-1)}(2p\gamma + 4p\gamma\log(1/p) - 4p\log 2 - \gamma^2) < 0$ for small $p$.
  * Minor notation clash in Section 5 item 2: `N` denotes $\sum P^g$ in the proof sketch, and then denotes $n-2$ (number of dust atoms) three lines later.

---

### Two-Point Rényi Proof and `renyi_E_rigorous.py` (Section 6)

* **Counterexample for $\gamma > 2\log 2$:** Correct. $h_\gamma(t)=\log 2 - \frac{\gamma}{8}t^2 + O(t^4)$ and $4\cosh^2(t/2)=4+t^2+O(t^4)$ give $\Omega_\gamma(A)=4\log 2 + (\log 2 - \gamma/2)A^2 + O(A^4)$.
* **Logit identities, Fact (i), Step 1, Step 2:** Correct (modulo explicitly dropping $a_j=0$ before Step 2; see Section 2 below).
  * Step 2's multi-$m$ Robin Hood descent is genuinely clean: moving the max logit $A$ (total weight $\alpha>0$) down by $s/\alpha$ and min logit $B$ (weight $\beta>0$) up by $s/\beta$ preserves $w$ and $Z$, keeps all logits in $[B(s), A(s)]\subset[0,\infty)$ (so $L(s)\ge h_\gamma(A(s))$), gives $dQ/ds = -c(s)[h_\gamma'(A)-h_\gamma'(B)+2L(l'(A)-l'(B))] \le -c(s)\Delta_\gamma(A,B) \le 0$, and reduces the number of distinct logits by at least $1$ per move.
* **Lemma R1 (reduction of (ii) to $B=0$):** Correct. $\rho(t) = -h_\gamma''(t)/l''(t) = \frac{\gamma}{1-\gamma}(1-\gamma R(t)^2)$ with $R(t)=\cosh(t/2)/\cosh(\gamma t/2)$ and $(\log R)'=\frac{1}{2}(\tanh(t/2)-\gamma\tanh(\gamma t/2))$. Monotonicity of $b\mapsto b\tanh(bt/2)$ makes $\rho$ nonincreasing on $[0,\infty)$ for both $0<\gamma<1$ and $\gamma>1$, so $\partial_B\Delta_\gamma = l''(B)(\rho(B)-2h_\gamma(A))$ changes sign at most once from $+$ to $-$.
* **Lemma R2, Reduction + Convexity of $f$ + Case $0 < \gamma < 1$:** **All completely correct** (recomputed by hand).
  * Identity (I1): $(1-\gamma)(1+r)A\Delta_\gamma(A,0) = \log(1/x)\cdot W_r(x)$ holds identically.
  * Convexity of $f(y)=\log(1+y)/\log(1/y)$: $f''(y) = e^s(e^s\phi'(s))'$ with $e^s\phi'(s)=-(\sigma(s)/s + u(s)/s^2)$; $(\sigma/s)' < 0$ since $s < 1+e^s$; $(u/s^2)'=(s(u-\sigma)-2u)/s^3 < 0$ since $u-\sigma \le w/2 = e^{-s}/2$ (as $(\log(1+w)-\frac{w}{1+w}-\frac{w^2}{2})' = \frac{w}{(1+w)^2}-w < 0$), $s e^{-s}/2 \le \frac{1}{2e} < 2\log 2 \le 2u$ (note: $u(s)=\frac{\log(1+w)}{w}\ge \log 2$ on $w\in(0,1)$ follows from concavity of $\log(1+w)$, worth stating in one line).
  * Case $0<\gamma<1$: $W_r$ is convex on $[r,1)$, $W_r(r)=0$, and $W_r'(r) = \frac{(1-r^2)\log(1+r)-r^2\log(1/r)}{r(1+r)\log(1/r)} = \frac{k(r)}{r(1+r)\log(1/r)} > 0$ since $k'(r)=1-2r\log(1+1/r)$ is strictly decreasing (as $(r\log(1+1/r))' = \log(1+1/r) - \frac{1}{1+r} > 0$) with $k(0^+)=k(1)=0$.
* **Lemma R2, Case $1 < \gamma \le c = 2\log 2$:**
  * Reduction to $E(r) := E_r(r^c) \ge 0$ on $(0,1)$ is **correct**: $E_r(x)=-W_r(x)$ has decreasing derivative $E_r'(x)=-(1-r)\log(1/r)f'(x)+(1+r)/(1+x)^2$, hence is concave on $[r^c, r]$ with $E_r(r)=0$.
  * **Part (a) ($E(1)=E'(1)=E''(1)=0$):** **True**, verified by hand expansion in $\varepsilon = 1-r$:
    $$E(1-\varepsilon) = \frac{(c-1)(c^2+c-3)}{24}\varepsilon^3 + O(\varepsilon^4) \approx 0.004959\,\varepsilon^3, \qquad E'''(1) = -\frac{(c-1)(c^2+c-3)}{4} \approx -0.02976 < 0.$$
    (Also checks out at $r=1/2$: $E(1/2)\approx 0.000945 > 0$, showing how tight the inequality is.)
  * **Part (b) (integral remainder on $[0.98, 1]$):** Mathematically valid once $E''' < 0$ on $[0.98, 1]$ is certified.
  * **Part (d) (analytic bound on $(0, 0.001]$):** **True**, and in fact the proof is unnecessarily complicated: since $r > r^c > 0$, $\frac{r-r^c}{1+r^c} < r - r^c$ directly (no $1/(1+t)\le 1-t+t^2$ needed!), giving immediately
    $$E(r) \ge (1-r)\!\left(r - \frac{r^2}{2} - \frac{r^c}{c}\right) - (r - r^c) \ge r^c\!\left(1-\frac{1}{c}\right) - \frac{3}{2}r^2 > 0 \quad \text{for } r\in(0,0.001].$$
    (In `proof-clean.md`, claiming $1/(1+t)\le 1-t+t^2$ yields $E\ge r^c(1-1/c)-\frac{3}{2}r^2 - r^{2c}$ skips showing $r^{2c+1}-r^{c+1}<0$, though the stated inequality is true and weaker than the one above.) Note also that part (d) needs no computer check at all: $c\in(1.386,1.387) \implies 1-1/c > 0.278$ and $3.5\cdot(0.001)^{2-c} < 3.5\cdot 10^{-1.5} < 0.112$.
  * **Audit of `renyi_E_rigorous.py` (role and adequacy):**
    * *What is done right:* `C = iv.mpf(2)*iv.log(iv.mpf(2))` encloses $2\log 2$; `r**c` is rewritten as `exp(Cs*log(r))` in `Eiv` and `E3s`, and `E3f = sp.lambdify((r, Cs), E3s, modules=[{'log': iv.log, 'exp': iv.exp}])` restricts functions to `iv.log`/`iv.exp` (no silent Python `math` float fallback). `mpmath.iv` uses `libmp` directed rounding (`round_floor`/`round_ceiling`) for `+,-,*,/,exp,log`. The starting enclosures `iv.mpf('1e-3')` and `iv.mpf('0.98')` round outward, so `(0, 0.001]`, `[a.a, b.b]` in (c), and `[a.a, 1]` in (b) cover $(0,1]$ without gaps. All denominators in `E3s` ($r$, $1+r$, $C$, $1+e^{C\log r}$) stay strictly positive on $[0.98, 1]$.
    * *Defects / inadequacies:*
      1. **`sp.nsimplify` in part (a) (line 11):** `sp.nsimplify(sp.simplify(d1.subs(r, 1)))` uses numerical guessing and is **not** a rigorous symbolic verification of $E'(1)=0$. (Trivially replaced by the exact 5-line hand proof above.)
      2. **Precision mismatch in bisection (lines 14, 30):** `iv.dps = 30` is set, but `mp.dps` is never set (remains at default 15 digits). Hence `m = (a.a + b.b)/2` computes midpoints at 15-digit precision (53 bits). At `maxdepth=40` on $[0.001, 1]$, box widths are $\ge 2^{-40}$ (relative width $\ge 10^{-9} \gg 2^{-53}$), so `a.a < m < b.b` still holds and no gap is created, *but* this is a real latent bug if depth ever approaches 53.
      3. **No assertions / dead code (lines 15–16, 19–22, 32–37):** `fE`, `f3`, `E3iv` are unused dead code, and the script only `print`s `ok3`, `okE`, and the margin interval rather than asserting `ok3 is True`, `okE is True`, and `margin.a > 0`.
      4. **Unverified trust base & Lean-4 formalization gap:** `mpmath.iv` is an unverified third-party Python library, and a 498,377-box naive bisection (caused by severe interval dependency / cancellation near $r=0.98$, where $E(0.98)\approx 4\times 10^{-8}$) cannot be translated directly into a Lean 4 / Mathlib proof. To formalize Theorem R2 in Lean 4, one will either need an analytic proof of $E(r)>0$ or a much tighter certificate (e.g., centered/mean-value form $E(m)+E'([a,b])([a,b]-m)$, Taylor models, or pushing $r_1$ lower where $E'''<0$ still holds, which should cut the box count by orders of magnitude).

---

## 2. Missing Cases (Zero Entries, $K = 1$, Boundary Weights)

1. **Theorem M (Sections 1–3):**
   * *Boundary weights ($a_j = 0$):* Handled by dropping $a_j=0$ first, using the explicitly stated convention $0^0=1$ (matching Lean's `Real.rpow 0 0 = 1`). After dropping zeros, $m'\ge 1$ and all remaining $a_j > 0$.
   * *Zero entries ($X_i^{(j)} = 0$) and $K = 0$:* Once all $a_j > 0$, $t\mapsto t^{a_j}$ is continuous on $[0,1]$, so $(1-\varepsilon)X^{(j)}+\varepsilon u$ makes all entries positive and both sides continuous at $\varepsilon = 0^+$ whenever $K > 0$. (Tiny wording nitpick in Section 3: "`K stays > 0 near e = 0`"—in fact $K(\varepsilon)>0$ for all $\varepsilon\in(0,1]$; what is used is $K(0)=K>0$ for continuity of $Z(\varepsilon)=z(\varepsilon)/K(\varepsilon)$ at $0$.) If $K=0$, RHS $= 0 \le$ LHS.
   * *$K = 1$ (equal distributions) and partial duplicates / affine dependence / $n=1$:* Handled seamlessly without case splits—for $C(1)$ and $C(2)$ directly, and for $k\ge 3$ by the $+\varepsilon|a|^2$ perturbation, which forces $J|_{V_0}$ to be injective at any interior maximizer.

2. **Theorem R2 (Section 6):**
   * **Missing explicit reduction for $a_j = 0$:** Section 6 *Boundary* says *"Zero entries (infinite logits) and $K = 0$ are handled as in Section 3"*, omitting the explicit step of dropping distributions with $a_j = 0$. This step is **necessary** before Step 2: if a zero-weight distribution attains the maximum or minimum logit, its group weight $\alpha$ or $\beta$ is $0$ and $A(s)=A-s/\alpha$, $B(s)=B+s/\beta$ divides by zero.
   * *Zero entries and $K=0$:* Once $a_j>0$, $H_\gamma(p,1-p)=\frac{1}{1-\gamma}\log(p^\gamma+(1-p)^\gamma)$ is continuous on $[0,1]$ (since $p^\gamma+(1-p)^\gamma \ge \min(1,2^{1-\gamma})>0$) and nonnegative, so the $\varepsilon$-perturbation and $K=0$ cases work exactly as in Section 3.
   * *$K = 1$ (all $A_j$ equal) and $m=1$:* Step 2 terminates in $0$ moves with $K=1$ and $Q=h_\gamma(w)=H_\gamma(Z)$.

---

## 3. Verdict per Claim

| Claim | Verdict | Notes / Required Fix |
|---|---|---|
| **Theorem M** ($\sum a_j H(X^{(j)}) \ge K^2 H(Z)$ for all $n, m$) | **CORRECT** | Lemma 1, Lemma 2 (Index Lemma), and the $\phi_\varepsilon$ induction reducing to $m=2$ are all complete, rigorous, and well-suited for Lean 4 formalization. |
| **Rényi failure for every $\gamma > 1$** (suitable $n$) | **CORRECT** | The elementary global counterexample in Section 5 item 2 is short, rigorous, and completely proves the claim. |
| **Theorem R2 ($n=2$, $0 < \gamma < 1$, all $m$)** | **FIXABLE GAP (minor)** | Purely analytic and correct once the reduction "drop $a_j=0$ first" is stated explicitly before Step 2 (and one line justifying $u(s)\ge \log 2$ in the convexity of $f$). |
| **Theorem R2 ($n=2$, $1 < \gamma \le 2\log 2$, all $m$)** | **FIXABLE GAP** | The analytic reduction to $E(r)\ge 0$ on $(0,1)$ and the sharpness counterexample for $\gamma > 2\log 2$ are **correct** (modulo dropping $a_j=0$ before Step 2). However, the final step $E(r)\ge 0$ relies on `renyi_E_rigorous.py`, which uses heuristic `sp.nsimplify` for (a), leaves `mp.dps=15` during midpoint bisection, lacks assertions, and depends on an unverified 498k-box `mpmath.iv` run. Fix: (1) drop $a_j=0$ explicitly; (2) prove (a) and (d) analytically as above; (3) for a classical computer-assisted proof, set `mp.dps = iv.dps`, add assertions, and cut the box count via centered-form/Taylor bounds; for Lean 4, replace the Python check with either an analytic proof of $E>0$ or a compact kernel-checked dyadic/Taylor-model certificate. |

---

## 4. Literature Remarks

* **Friedan's $m=2$ inequality:** Originated with Daniel Friedan (MathOverflow 138395, cited in `classical-proof.md`).
* **Index Lemma + $+\varepsilon|a|^2$ maximum principle (Sections 2–3):** The general principle—that a smooth function whose Hessian has at most one negative eigenvalue cannot have a strict local maximum on any affine slice of dimension $\ge 2$, and hence (via $+\varepsilon|a|^2$ perturbation) attains its maximum on a polytope over its $1$-skeleton—is a standard instance of the maximum principle for $2$-convex / $(n-1)$-subharmonic functions (e.g., Harvey–Lawson's theory of $p$-plurisubharmonic / $p$-convex functions). However, I do **not** know of any published source containing Lemma 1, Lemma 2 for $g(x)=S(x)^2 H(\operatorname{softmax}(x))$, Theorem M for $m\ge 3$, or the two-point Rényi threshold $\gamma^*(2)=2\log 2$.
* **Gibbs variational formula for Rényi entropy ($\gamma < 1$, Section 5 item 4):** $H_\gamma(P) = \max_Q\left[H(Q)-\frac{\gamma}{1-\gamma}D_{\mathrm{KL}}(Q\|P)\right]$ is standard (cf. van Erven & Harremoës, *"Rényi Divergence and Kullback-Leibler Divergence"*, IEEE Trans. Inf. Theory, 2014).

