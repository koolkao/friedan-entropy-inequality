# gemini (352 s)

### (1) Step-by-step verification

Assuming the machine-checked classical $m$-distribution Theorem M and the $m = 2$ Steps 2–4 of `quantum-m2.md`, every step of `proof-clean.md` is mathematically valid.

- **m-term Ky Fan (`proof-clean.md`, *Proof, Step 1 (LE)*):** **Correct.**
  For faithful $\rho_j > 0$, each $\log \rho_j$ is Hermitian with decreasingly sorted eigenvalues $\log p^{(j)}_1 \ge \dots \ge \log p^{(j)}_n$. Because $a_j \ge 0$, $a_j \log \rho_j$ is Hermitian with decreasingly sorted eigenvalues $a_j \log p^{(j)}$ (including at $a_j = 0$, where both sides are $0$). Since every partial sum $\sum_{j=1}^r a_j \log \rho_j$ is Hermitian, the 2-term Ky Fan maximum principle $\sum_{i \le k} \lambda_i^\downarrow(A + B) \le \sum_{i \le k} \lambda_i^\downarrow(A) + \sum_{i \le k} \lambda_i^\downarrow(B)$ inducts cleanly to $m \ge 1$ summands (forced by $\sum a_j = 1$). Since $\exp$ is strictly increasing, $\mu_i^\downarrow = \exp(\lambda_i^\downarrow(\sum_j a_j \log \rho_j))$, and exponentiating gives $(W_m)$ (with equality at $k = n$ via $\det \exp = \exp \operatorname{tr}$).

- **m-term Horn (`proof-clean.md`, *Proof, Step 1 (Product means)*):** **Correct, with one structural point to keep in mind for the Lean formalization.**
  Set $A_j = \rho_j^{a_j/(2z)}$. Since $\rho_j > 0$, $a_j \ge 0$, and $z > 0$, each $A_j$ is Hermitian positive definite with decreasingly sorted singular values $s_i^\downarrow(A_j) = (p^{(j)}_i)^{a_j/(2z)}$ (including $a_j = 0$, where $\rho_j^0 = I$ and $(p^{(j)}_i)^0 = 1$).
  - *Structural difference from `quantum-m2.md`:* In `quantum-m2.md` (Step 1), Horn's inequality is only invoked on two PSD matrices $R, T$. For $m \ge 3$, the partial product $Y = A_1 \cdots A_{r-1}$ is generally **neither Hermitian nor normal**. Mathematically this is completely fine—Horn's inequality $\prod_{i \le k} s_i^\downarrow(YZ) \le \prod_{i \le k} s_i^\downarrow(Y)\, s_i^\downarrow(Z)$ holds for arbitrary $Y, Z \in M_n(\mathbb{C})$ (and even follows from the PSD case via SVD/polar decomposition), and the products are nonnegative so the inductive hypothesis multiplies cleanly. For the Lean code (`ProductM.lean`), this just requires the 2-factor Horn lemma not to assume Hermiticity of $Y$ (which Lean's typechecker would enforce if `friedan_product_multi` compiles).
  - Squaring gives $\prod_{i \le k} \lambda_i^\downarrow(X^* X) = (\prod_{i \le k} s_i^\downarrow(X))^2 \le \prod_{i \le k} c_i^{1/z}$. Since $X^* X > 0$ and $z > 0$, $t \mapsto t^z$ is strictly increasing on $[0, \infty)$, so $\lambda_i^\downarrow((X^* X)^z) = \lambda_i^\downarrow(X^* X)^z$, and raising the inequality to the power $z$ gives $(W_m)$ (again with equality at $k = n$ by multiplicativity of $|\det|$).

- **Weak log-majorization $\operatorname{eig}(M) \prec_{w,\log} c$ with decreasingly sorted spectra (`proof-clean.md`, *Statement*, *Step 1*, *Step 2*, *The alignment step for $m \ge 3$*, *Zero eigenvalues of $M$*):** **Correct.**
  - Sorting each $p^{(j)}$ decreasingly is essential in Step 1 (Ky Fan and Horn compare top-$k$ blocks of each summand/factor) and automatically guarantees that $c_i = \prod_j (p^{(j)}_i)^{a_j} > 0$ is sorted decreasingly (product of positive non-increasing sequences, using $a_j \ge 0$). Thus $\log c$ is sorted decreasingly, and for $\mu_n > 0$, $(W_m)$ is literally $\log \mu^\downarrow \prec_w \log c^\downarrow$.
  - For a general $M \ge 0$ in Theorem QM with zero eigenvalues and $K > 0$, the $\mu^\varepsilon$ perturbation from `quantum-m2.md` (*Zero eigenvalues of $M$*) transfers verbatim because faithfulness gives $c_n > 0$, allowing $0 < \varepsilon \le \min(\mu_r, c_n)$ while preserving both sorting and $(W_m)$ for $k > r$.

- **Normalization by $K$ (`proof-clean.md`, *Statement*, *Step 2*, *Step 3*, *Remark (2)*):** **Correct.**
  A natural skepticism here is that $K = \operatorname{tr} M = \sum_i \mu_i$ and $K_c = \sum_i c_i$ are generally **unequal** ($K \le K_c \le 1$, strictly smaller when the states do not commute). This causes no gap because $K$ is *internal* to the functional
  $$g(x) = \left(\sum_i e^{x_i}\right)^2 H\!\left(\frac{e^x}{\sum_i e^{x_i}}\right),$$
  which satisfies $g(\log \mu) = K^2 S(M/K)$ and $g(\log c) = K_c^2 H(c/K_c)$. Crucially, both coordinatewise monotonicity ($\partial_i g = K \mu_i[H(Z) - \log Z_i] \ge 0$) and Schur-convexity (the pair bracket $B$ depends only on $Z = \mu/K$) in `quantum-m2.md` Steps 2–3 hold on **all of $\mathbb{R}^n$** without any restriction on $K$ (indeed $g(x + s\mathbf{1}) = e^{2s} g(x)$). Hence Step 2 cleanly upgrades $(W_m)$ to $K^2 S(M/K) = g(\log \mu) \le g(\log c) = K_c^2 H(c/K_c)$, which is the exact RHS of classical Theorem M.
  - In the Hamiltonian corollary, $\sum_j a_j \log \rho_{H_j} = -H_a - (\sum_j a_j \log Z(H_j))I$, the scalar commutes with $-H_a$, so $M = e^{-H_a} / \prod_j Z(H_j)^{a_j}$, $K = Z(H_a)/\prod_j Z(H_j)^{a_j} > 0$, and $M/K = \rho_{H_a}$ (and as noted under *Zero weights*, this algebraic identity does not even use $\sum a_j = 1$).
  - Remark (2)'s $K \le \sum_i c_i \le 1$ is also right (weak log-majorization $\implies$ weak majorization by MOA 5.A.2, plus $\mu^\varepsilon \to \mu$ if $M$ is singular; then generalized Hölder or simply summing weighted AM-GM $c_i \le \sum_j a_j p_i^{(j)}$).

- **No extra alignment argument for $m \ge 3$ (`proof-clean.md`, *The alignment step for $m \ge 3$*, *Step 3*):** **Correct.**
  Although $m \ge 3$ introduces $m - 1$ mutually non-commuting relative unitaries between eigenbases, Step 1 (Ky Fan / Horn) already collapses all $m$ operators simultaneously against the single aligned vector $c_i = \prod_j (p^{(j)}_i)^{a_j}$. Step 2 never sees $m$, and Step 3 applies classical Theorem M directly to the $m$-tuple of positive probability vectors $(p^{(1)}, \dots, p^{(m)})$. Because Theorem M holds for arbitrary (not necessarily aligned or unaligned) probability vectors, no rearrangement theorem or multi-state alignment lemma is needed.

---

### (2) Missing cases, edge cases, and overclaims

There are **no mathematical overclaims** in the formal statements (Theorem QM and both Corollaries are conservatively restricted to faithful states, $a_j \ge 0$, $\sum a_j = 1$, $z > 0$, $K > 0$). There are several minor imprecisions and edge cases in the prose/remarks worth tightening:

1. **Implicit $n \ge 1$ and $m \ge 1$ (*Statement*):**
   $\sum_{j=1}^m a_j = 1$ forces $m \ge 1$ and $\operatorname{tr} \rho_j = 1$ forces $n \ge 1$, so both are technically implied, though stating $n, m \ge 1$ explicitly is cleaner. At $n = 1$, $p^{(j)}_1 = c_1 = 1$, $S(\rho_j) = S(M/K) = 0$, and $g \equiv 0$, so the theorem holds trivially.

2. **Non-faithful states (`proof-clean.md`, *Zero eigenvalues of $M$*):**
   - *LE parenthetical:* Non-faithful states are explicitly **not claimed**, which is right. In the parenthetical sketch ("$\sum_j a_j \log(\rho_j + \varepsilon) = (\log \varepsilon) C + D_\varepsilon$ with $C \ge 0$, so the exponential converges to a compression onto the common support"), note a slight imprecision when some $a_j = 0$: $C = \sum_j a_j (I - \operatorname{supp} \rho_j)$, so $\ker C$ is the common support of the **positive-weight** states $\{j : a_j > 0\}$, not all $m$ states.
   - *Product means parenthetical:* Valid **only** under the explicitly noted convention $\rho_j^0 = I$ for $a_j = 0$ (since $(\rho_j + \varepsilon I)^0 = I$, whereas the quantum-information convention $\rho_j^0 = \operatorname{supp}(\rho_j)$ is discontinuous and does not match the $\varepsilon \to 0^+$ limit). Positive $1$-homogeneity of $M(\rho_1, \dots, \rho_m)$ uses $\sum a_j = 1$, and $K_\varepsilon^2 S(M_\varepsilon/K_\varepsilon) \le K_\varepsilon^2 \log n \to 0$ handles $K = 0$.
   - *Theorem QM itself for non-faithful $\rho_j$:* Not claimed, though worth knowing it does not actually fail—if $c_1 \ge \dots \ge c_s > 0 = c_{s+1} = \dots = c_n$ ($s \ge 1$ since $p^{(j)}_1 \ge 1/n$), then $(W_m)$ at $k = s + 1$ forces $\mu_{s+1} = \dots = \mu_n = 0$, so the $\mu^\varepsilon$ trick works on the first $s$ coordinates (assuming classical Theorem M allows zero entries).

3. **Ordering of factors (`proof-clean.md`, *Statement* & *Remark (4)*):**
   - The Corollary is genuinely valid for every permutation of the factors (since $c_i$ is symmetric in $j$).
   - Remark (4)'s wording *"for $m \ge 3$ different orderings of the factors give different spectra"* is slightly loose if read as "all $m!$ orderings differ": reversing the order $(1, \dots, m) \leftrightarrow (m, \dots, 1)$ sends $X \mapsto X^*$ and hence $X^* X \mapsto X X^*$, which preserves the spectrum (for $m = 3$, there are at most $3$ distinct spectra, determined by which factor is in the middle).
   - Also, the same Horn proof immediately covers interleaved/split products $X = \prod_{t=1}^L \rho_{j_t}^{b_t/(2z)}$ with $b_t \ge 0$ and $\sum_{t: j_t = j} b_t = a_j$.

4. **$z$ range (`proof-clean.md`, *Statement* & *Remark (4)*):**
   - In the *Statement* parenthetical, `"sandwiched (z = a)"` omits the restriction $a > 0$ (unlike Remark (4) and `quantum-m2.md`, which note $a_1 > 0$ since $z > 0$ is required).
   - For **faithful** states, $z < 0$ is actually also true and redundant: setting $z = -w$ ($w > 0$) and $Y = X^{-1} = \rho_m^{a_m/(2w)} \cdots \rho_1^{a_1/(2w)}$ gives $(X^* X)^{-w} = (Y Y^*)^w$, which is isospectral to $(Y^* Y)^w$, i.e., the $z = +w$ product mean in reversed order. (Of course $z < 0$ breaks for singular states, and $z \to +\infty$ recovers the LE mean via Lie–Trotter.)

5. **Golden–Thompson parenthetical (`proof-clean.md`, *Statement*):**
   Describing $M = (X^* X)^z$ as *"the matrices in multivariate trace inequalities of Golden–Thompson / Araki–Lieb–Thirring type"* is accurate for multivariate Araki–Lieb–Thirring / Horn log-majorization, but slightly loose for multivariate Golden–Thompson at $m \ge 3$ (where naive $\operatorname{tr} e^{\sum H_j} \le \operatorname{tr}(|e^{H_1/2}\cdots e^{H_m/2}|^2)$ is false and true $m$-matrix Golden–Thompson inequalities require complex-power rotations/integrals). Crucially, the proof does **not** claim $M_{\text{LE}} \prec_{\log} M_{\text{prod}}$; it proves $(W_m)$ independently for each.

6. **Not claimed — Karcher mean (`proof-clean.md`, *Statement*):**
   The direction stated in *"log-majorization of the Karcher mean by the log-Euclidean mean"* is **correct** (checked on $2 \times 2$: for $A = e^{tZ}, B = e^{tX}$ at $a = 1/2$, $A \#_{1/2} B$ has top eigenvalue $e^s$ with $\tanh s = \tanh(t)/\sqrt{2}$, so $s < t/\sqrt{2}$ and $A \#_{1/2} B \prec_{\log} \exp(\frac{1}{2}\log A + \frac{1}{2}\log B)$). In fact, $(W_m)$ for the Karcher mean also follows directly without going through LE by the exact $\Lambda^k$ method of `quantum-m2.md`: operator monotonicity + normalization on scalars gives $\lambda_1(G) \le c_1$, and the Karcher equation is compatible with tensor powers and restriction to $\Lambda^k \mathbb{C}^n$.

7. **Minor housekeeping / CI note:**
   - `proof-clean.md` refers to `quantum-proof.md` (which is `quantum-m2.md` in the attached bundle).
   - The Lean summary notes development on Lean v4.36.0 / mathlib `fc4f59e577` + physlib `edc607c2`, whereas CI checks Lean v4.33.1 / mathlib `0df444a`; that toolchain/dependency gap is not a math issue, just something to watch for CI compatibility.

---

### (3) Verdict

**CORRECT** (conditioned on the stated machine-checked classical Theorem M and $m = 2$ Steps 2–4). The few points in (2) are minor wording/parenthetical refinements and edge-case clarifications, not gaps in the proof of Theorem QM or its two corollaries.

---

### (4) Literature

- **Friedan's inequality itself:** The $m = 2$ conjecture (commuting and non-commuting) is Daniel Friedan's MathOverflow question MO 138395 (August 2013), already cited in `quantum-m2.md`. I do **not** know of a prior published proof of the quantum inequality (for $m = 2$ or $m \ge 3$), nor of the general $(W_m)$-based reduction (Theorem QM) or its multivariate product-mean corollary.
- **Standard ingredients used (only citing what I am sure of):**
  - Ky Fan's maximum principle: K. Fan, *On a theorem of Weyl concerning eigenvalues of linear transformations I*, Proc. Natl. Acad. Sci. USA 35 (1949), 652–655.
  - Horn's multiplicative singular-value inequality: A. Horn, *On the singular values of a product of completely continuous operators*, Proc. Natl. Acad. Sci. USA 36 (1950), 374–375.
  - Weak majorization preservation and weak log-majorization $\implies$ weak majorization: A. W. Marshall, I. Olkin, and B. C. Arnold, *Inequalities: Theory of Majorization and Its Applications*, 2nd ed. (Springer, 2011), 3.A.8 and 5.A.2.
  - $\alpha$-$z$ Rényi family ($m = 2$): K. M. R. Audenaert and N. Datta, *$\alpha$-$z$-Rényi relative entropies*, J. Math. Phys. 56 (2015), 022202.
  - Antisymmetric tensor power ($\Lambda^k$) log-majorization technique (for Kubo–Ando / Karcher): T. Ando and F. Hiai, *Log majorization and complementary Golden–Thompson type inequalities*, Linear Algebra Appl. 197/198 (1994), 113–131 (and later log-majorization results for the Cartan/Karcher barycenter by F. Hiai and Y. Lim).
  - Multivariate Golden–Thompson context: D. Sutter, M. Berta, and M. Tomamichel, *Multivariate trace inequalities*, Commun. Math. Phys. 352 (2017), 37–58 (which uses complex-power rotations rather than plain products for $m \ge 3$).

