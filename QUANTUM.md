# Friedan's inequality for non-commuting density matrices (Theorem 2)

Ming-Chih Kao (Stanford University). 27 November 2026. Added in v1.1.0 as a paper proof; machine-checked in v1.2.0.

> **Status (v1.2.0): Theorem 2 is machine-checked in Lean 4** for all five means, in the separate Lake project
> [`quantum-lean/`](quantum-lean/README.md) (Lean v4.36.0, Mathlib `fc4f59e577`, physlib `edc607c`). This includes
> Friedan's own question in its Hamiltonian form (`FriedanQ.friedan_question_check`, which restates MathOverflow
> 138395 literally), the α-z family for every z > 0 and for positive semidefinite states, and the Kubo–Ando mean.
> §9 lists the Lean theorems and says where the formal route differs from the paper proof below, which we keep.
> **Not machine-checked:** Corollary B for the log-Euclidean and Kubo–Ando means (non-faithful states), the
> remarks of §5 and the side findings of §6.
>
> In v1.1.0 Theorem 2 was a paper proof only. Its proof uses two results from the classical part, Theorem 1 itself
> and Lemma C of NOTE.md §6, together with standard matrix inequalities (Ky Fan, Horn, Ando–Hiai). In the Lean
> project these come from our own classical proof (ported to Lean v4.36), from physlib and from a vendored copy of
> atlas-lean's Ky Fan theorem (credits and licences in `quantum-lean/README.md`).
>
> The proof was developed with AI assistance (Claude). Automated AI referees checked it. Fable, Astra 6.2 and
> Gemini 4 Neon judged the proof correct; a first Gemini pass on an earlier draft found boundary gaps, since repaired.
> Astra 6.2 and Gemini 4 Neon then reviewed the v1.1 release separately (`reviews/v1.1/`). The Lean formalization
> of v1.2.0 was also developed with AI assistance (Claude), and Astra 6.2 and Gemini 4 Neon reviewed the v1.2 release
> separately (`reviews/v1.2/`). Both rounds are answered in `REVIEW-RESPONSES.md`. These are not human peer review. The author is responsible for the content.

## 1. The question

At the end of [MathOverflow 138395](https://mathoverflow.net/q/138395) (2013), Daniel Friedan restates his inequality
for two *commuting* Hamiltonians H₀, H₁, which are Hermitian n × n matrices. In his notation, Z(H) = tr e^{−H},
ρ_H = e^{−H}/Z(H), S(H) = −tr ρ_H log ρ_H, H_α = (1 − α)H₀ + αH₁ and K = Z(H_α)/(Z(H₀)^{1−α} Z(H₁)^α). The
inequality reads (1 − α) S(H₀) + α S(H₁) ≥ K² S(H_α). He then asks:

> Does the inequality hold without the assumption that H₀ and H₁ commute, i.e. in quantum statistical mechanics?

**Density-matrix form.** Put ρ = ρ_{H₁} and σ = ρ_{H₀}, and write a = α for the weight on ρ. Then
log ρ = −H₁ − log Z(H₁)·I and log σ = −H₀ − log Z(H₀)·I, so

  M := exp(a log ρ + (1 − a) log σ) = e^{−H_a} / (Z(H₀)^{1−a} Z(H₁)^a),  tr M = K,  M/K = ρ_{H_a}.

Friedan's question is therefore whether

  a S(ρ) + (1 − a) S(σ) ≥ K² S(M/K),  K = tr M,                                   (Q)

for this M, the log-Euclidean weighted geometric mean of ρ and σ. Here S is the von Neumann entropy. His ρ, σ are
Gibbs states, so they are *faithful* (positive definite). (Q) does not depend on the base of the logarithm, since
both sides scale by the same factor and M, K do not involve it. We use the natural logarithm, which Step 3 needs.

Other non-commutative "geometric means" of ρ (weight a) and σ (weight 1 − a) give other natural readings of the
question. All reduce to z_i = X_i^a Y_i^{1−a} when ρ and σ commute:

| Name | M | Range of a | tr M |
| --- | --- | --- | --- |
| log-Euclidean (LE; Friedan's question) | exp(a log ρ + (1 − a) log σ) | [0, 1] | Z(H_a)/(Z(H₀)^{1−a} Z(H₁)^a) |
| Petz (α-z with z = 1) | ρ^{a/2} σ^{1−a} ρ^{a/2} | [0, 1] | tr ρ^a σ^{1−a} |
| sandwiched (α-z with z = a) | (σ^{(1−a)/2a} ρ σ^{(1−a)/2a})^a | (0, 1] | sandwiched Rényi quasi-entropy |
| α-z, any fixed z > 0 | (ρ^{a/2z} σ^{(1−a)/z} ρ^{a/2z})^z | [0, 1] | α-z Rényi quasi-entropy |
| Kubo–Ando (KA) | σ #_a ρ = σ^{1/2}(σ^{−1/2} ρ σ^{−1/2})^a σ^{1/2} | [0, 1] | trace of the KA weighted geometric mean |

The α-z family follows Audenaert–Datta (2015, eqs. (2)–(6)). Its two operator orderings, ρ…σ…ρ and σ…ρ…σ, have
the same eigenvalues (XX* versus X*X; Audenaert–Datta, eq. (4) and the remark after it). In the sandwiched row the
σ…ρ…σ ordering is the usual one. As z → ∞ the α-z mean tends to LE by the Lie–Trotter product formula
(Audenaert–Datta §4, eq. (28), state the corresponding limit of the divergence, for equal supports). The sandwiched formula is undefined at a = 0. For faithful ρ its limit as a → 0⁺ is σ: if mI ≤ ρ ≤ LI
with m > 0, congruence and the operator monotonicity of t ↦ t^a give m^a σ^{1−a} ≤ M_a ≤ L^a σ^{1−a}. At a = 0 this
limit gives equality in (Q).

## 2. Statements

Throughout, ρ and σ are density matrices on ℂⁿ with eigenvalues p₁ ≥ … ≥ p_n and q₁ ≥ … ≥ q_n, and 0 ≤ a ≤ 1.
Put c_i = p_i^a q_i^{1−a}. Since p and q are sorted the same way, c₁ ≥ … ≥ c_n.

**Theorem 2 (Lean-checked in v1.2.0: `quantum-lean/`, §9).** Let ρ and σ be faithful. For each of the five means M in the
table (sandwiched: 0 < a ≤ 1), K = tr M > 0 and

  a S(ρ) + (1 − a) S(σ) ≥ K² S(M/K).

In particular, the answer to Friedan's quantum question is **yes**: for all Hermitian H₀, H₁ (commuting or not), all
n and all 0 ≤ α ≤ 1, (1 − α) S(H₀) + α S(H₁) ≥ K² S(H_α).

Theorem 2 follows from a spectral statement. Its only matrix input is a weak log-majorization.

**Proposition A (spectral form).** Let ρ and σ be faithful, and let M be any positive semidefinite n × n matrix with eigenvalues
μ₁ ≥ … ≥ μ_n such that

  ∏_{i≤k} μ_i ≤ ∏_{i≤k} c_i  for k = 1, …, n.                                       (W)

If K = tr M > 0, then a S(ρ) + (1 − a) S(σ) ≥ K² S(M/K).

**Corollary B (non-faithful states; for the α-z family, including Petz and sandwiched, the Lean theorem
`friedan_alphaZ_psd` checks the inequality for the direct formula, which §4 identifies with the regularized mean;
paper proof for the LE and KA means).** Let ρ and σ be arbitrary density matrices, and fix a in the range given in
the table (sandwiched: 0 < a ≤ 1). Define each mean by regularization, M(ρ, σ) := lim_{ε→0⁺} M(ρ + εI, σ + εI).
The limit exists, as §4 shows. For Petz, α-z and sandwiched with 0 < a < 1, it equals the formula in the table
evaluated at ρ and σ. At a = 1 every mean equals ρ, and at a = 0 each mean defined there equals σ. With the
convention K² S(M/K) := 0 when K = 0, (Q) holds for every mean in the table. For a ∈ {0, 1} equality holds. Only the ε-limit at a fixed a is claimed. At a ∈ {0, 1} the limits in a and in ε need
not commute.

*When can K vanish?* Let 0 < a < 1. Orthogonal supports (supp ρ ⊥ supp σ) make K = 0 for all five means. For the
α-z family (Petz and sandwiched included) they are also necessary. The LE and KA means can vanish without them.
Their range lies in supp ρ ∩ supp σ (§4), so K = 0 as soon as the supports meet only in 0. For example, two distinct
non-orthogonal pure states give K = 0. The argument in §4 does not use any of these characterizations.

**What is new.** The matrix inequalities in Step 1 are classical. Steps 2–4 are, as far as we found, new: they show
that g(x) = (Σ e^{x_i})² H(softmax x) is increasing and Schur-convex, so K² S(M/K) is monotone under weak
log-majorization of the spectrum of M. The reduction of the quantum inequality to the classical one is, as far as
we found, also new (§7 gives the literature search and its limitations).

## 3. Proof of Proposition A and Theorem 2

Write η(t) = −t log t. For x ∈ ℝⁿ put μ = e^x (coordinatewise), K = Σ μ_i, Z = μ/K, E = Σ μ_i x_i, and

  g(x) = K² H(Z).

So the right side of (Q) is g(log spec M) when M is positive definite.

### Step 1: each mean satisfies (W) (standard)

Let ρ and σ be faithful. Each of the five means is then positive definite. For each one, the determinant gives
equality in (W) at k = n, which is full log-majorization. Proposition A needs only (W).

- **LE.** log spec M = spec(aA + (1 − a)B) with A = log ρ, B = log σ. Ky Fan's maximum principle (Fan 1949,
  Theorem 1; MOA 9.G.1) says Σ_{i≤k} λ_i(H) is the maximum of Σ_{j≤k} ⟨Hx_j, x_j⟩ over orthonormal x₁, …, x_k.
  It is therefore subadditive in H, and λ↓(aA) = aλ↓(A) for a ≥ 0. Hence
  Σ_{i≤k} λ_i(aA + (1 − a)B) ≤ a Σ_{i≤k} log p_i + (1 − a) Σ_{i≤k} log q_i. Exponentiate.
- **α-z (Petz z = 1 and sandwiched z = a included).** Put R = ρ^{a/2z} and T = σ^{(1−a)/2z}. Then
  RT²R = (RT)(RT)*, so its eigenvalues are s_i(RT)², where s_i are the singular values. Horn's product inequality
  ∏_{i≤k} s_i(RT) ≤ ∏_{i≤k} s_i(R) s_i(T) is MOA 9.H.1. It is proved inside the proof of Horn (1950), Theorem 3,
  from his Theorem 2. It gives ∏_{i≤k} λ_i(RT²R) ≤ ∏_{i≤k} p_i^{a/z} q_i^{(1−a)/z}. Raise to the power z > 0.
  The other ordering has the same spectrum.
- **Kubo–Ando.** X #_a Y is monotone in Y by the Löwner–Heinz theorem (t ↦ t^a is operator monotone for
  0 ≤ a ≤ 1). It is monotone in X because σ #_a ρ = ρ #_{1−a} σ. Also (λI) #_a (νI) = λ^{1−a} ν^a I. Since
  σ ≤ q₁I and ρ ≤ p₁I, this gives λ₁(σ #_a ρ) ≤ q₁^{1−a} p₁^a.
  - For tensor powers, (σ #_a ρ)^{⊗k} = σ^{⊗k} #_a ρ^{⊗k}.
  - The antisymmetric subspace Λ^k ℂⁿ reduces σ^{⊗k} and ρ^{⊗k}. Products, inverses and functional calculus
    restrict to it, so Λ^k(σ #_a ρ) = Λ^kσ #_a Λ^kρ.
  - Apply the k = 1 bound to Λ^k and use λ₁(Λ^k X) = ∏_{i≤k} λ_i(X).

  This is the antisymmetric-power technique of Ando–Hiai (1994): the compound identity in the proof of their
  Theorem 2.1, and their Lemma 1.3. Alternatively, Ando–Hiai Corollary 2.3 with p = 1 gives
  σ #_a ρ ≺_log exp((1 − a) log σ + a log ρ). Combined with the LE case, this gives (W) for KA at once.

### Step 2: g is increasing in each coordinate

Since H(Z) = −E/K + log K, we have g = −KE + K² log K. With ∂_iK = μ_i and ∂_iE = μ_i(x_i + 1),

  ∂g/∂x_i = μ_i[−E − K x_i + 2K log K] = K μ_i [H(Z) − log Z_i] ≥ 0

on all of ℝⁿ. The inequality is strict for n ≥ 2; for n = 1, g ≡ 0. Also g is symmetric and smooth, and
g(x + s𝟙) = e^{2s} g(x).

### Step 3: g is Schur-convex (the pair lemma)

Fix i ≠ j and the other coordinates, and move along e_i − e_j: μ_i = s e^t, μ_j = s e^{−t}. Then
t = ½ log(Z_i/Z_j), log Z_{i,j} = ½ log(Z_iZ_j) ± t, and (μ_i + μ_j)/(μ_i − μ_j) = coth t for t ≠ 0. So

  ∂_ig − ∂_jg = (μ_i − μ_j) K · B,  B := H(Z) − ½ log(Z_iZ_j) − t coth t.

**Claim.** B ≥ 0 for every probability vector Z > 0 and every pair with Z_i > Z_j.

B is symmetric under i ↔ j, and x_i − x_j = 2t has the sign of μ_i − μ_j. So the claim gives
(x_i − x_j)(∂_ig − ∂_jg) ≥ 0 on all of ℝⁿ. The symmetric C¹ function g is then Schur-convex on ℝⁿ by the
Schur–Ostrowski criterion (MOA 3.A.4, applied with the open interval I = ℝ).

- **Two atoms.** Let Z = (y, 1 − y) with ½ < y < 1. Then coth t = 1/(2y − 1). Multiply B by 2(2y − 1) > 0: the
  coefficient of log y becomes −4y² and that of log(1 − y) becomes 4(1 − y)². So

    2(2y − 1)·B₂(y) = 4 d(y),  d(y) = −y² log y + (1 − y)² log(1 − y) = y η(y) − (1 − y) η(1 − y),

  and d ≥ 0 on [½, 1] is exactly Lemma C of NOTE.md §6 (Lean: `Friedan.dd_nonneg`). Only y ∈ (½, 1) is used. At
  y = ½ the factor 2(2y − 1) vanishes, but B₂(½) = 2 log 2 − 1 > 0 directly.
- **More atoms.** Write Z_i = wy and Z_j = w(1 − y) with 0 < w ≤ 1 and ½ < y < 1; t depends only on y. η is
  subadditive, so the remaining atoms contribute at least η(1 − w). Hence
  H(Z) ≥ wH₂(y) + η(w) + η(1 − w), where H₂(y) = η(y) + η(1 − y). Also −½ log(Z_iZ_j) = −log w − ½ log(y(1 − y)).
  So B ≥ B₂(y) + Δ with

    Δ = (w − 1)H₂(y) + η(w) + η(1 − w) − log w ≥ (1 − w)(1 − H₂(y)) ≥ 0.

  This uses η(w), η(1 − w) ≥ 0, −log w ≥ 1 − w and H₂ ≤ log 2 < 1 (natural logarithm). ∎

### Step 4: from (W) to the bound

Let μ > 0 first. Put x = log μ and y = log c, both sorted decreasingly. Then (W) says x ≺_w y (weak
submajorization): Σ_{i≤k} x_i ≤ Σ_{i≤k} y_i for all k. A function that is increasing in each coordinate and
Schur-convex preserves ≺_w (MOA 3.A.8). Here is the two-line argument. Put δ = Σ y_i − Σ x_i ≥ 0 and
v = (y₁, …, y_{n−1}, y_n − δ). Then v is sorted, x ≺ v (all partial sums of v are ≥ those of x, with equal totals)
and v ≤ y coordinatewise. So g(x) ≤ g(v) ≤ g(y) by Steps 3 and 2.

Now g(log c) = K_c² H(c/K_c) with K_c = Σ c_i > 0. This is the right side of the classical inequality for the
commuting, *aligned* pair X = p, Y = q. Theorem 1 (NOTE.md; Lean-checked) gives
g(log c) ≤ a H(p) + (1 − a) H(q) = a S(ρ) + (1 − a) S(σ). The von Neumann entropies depend only on the spectra.

The comparison uses each side's own trace: g(log μ) = K² H(μ/K) and g(log c) = K_c² H(c/K_c). Comparing S(M/K)
with H(c/K_c) directly would not work.

*Zero eigenvalues of M.* Write g̃(μ) = K² H(μ/K) = g(log μ). It is continuous on [0, ∞)ⁿ \ {0}. Let
r = rank M ≥ 1 (K > 0). For 0 < ε ≤ min(μ_r, c_n) (c_n > 0 by faithfulness), put
μ^ε = (μ₁, …, μ_r, ε, …, ε). It is sorted and positive, and it satisfies (W): the condition is unchanged for k ≤ r,
and for k > r, ε^{k−r} ≤ ∏_{r<i≤k} c_i. Also μ^ε → μ. Apply the above to μ^ε and let ε → 0⁺. A naive M + εI can
break (W) when some partial product is tight. ∎ (Proposition A)

*Proof of Theorem 2.* For faithful ρ and σ, each mean is positive definite (so K > 0) and satisfies (W) by Step 1.
Apply Proposition A. For the sandwiched mean, take 0 < a ≤ 1. For Friedan's form, use the identification in §1. ∎

## 4. Proof of Corollary B (non-faithful states)

Fix a. Put ρ_ε = (ρ + εI)/(1 + nε) and σ_ε = (σ + εI)/(1 + nε); these are faithful states. All five means are
positively 1-homogeneous, M(λX, λY) = λ M(X, Y), so M(ρ_ε, σ_ε) = M(ρ + εI, σ + εI)/(1 + nε). The two sides have
the same limit as ε → 0⁺ whenever either exists. Theorem 2 holds for (ρ_ε, σ_ε).

**The limits exist.**

- **Petz, α-z (z > 0) and sandwiched, 0 < a < 1.** Every exponent in the formula is positive, and X ↦ X^t is
  continuous on positive semidefinite matrices for t > 0. So the limit is the formula evaluated at ρ and σ.
- **Kubo–Ando.** By joint monotonicity, M(ρ + εI, σ + εI) decreases in the Löwner order as ε ↓ 0 and stays ≥ 0, so
  it converges. This is the standard definition of σ #_a ρ for singular arguments (Kubo–Ando 1980; Ando–Hiai 1994,
  p. 118).
- **LE, 0 < a < 1.** Let P and Q be the support projections of ρ and σ, and let P ∧ Q be the projection onto
  supp ρ ∩ supp σ. Hiai–Petz (1993), Lemma 4.1, perturbs only on the kernels: they prove that

    lim_{ε→0⁺} exp(A_ε),  A_ε := a log(ρ + εP^⊥) + (1 − a) log(σ + εQ^⊥),

  exists and equals exp(a log ρ ∔ (1 − a) log σ). This is the exponential, on ran(P ∧ Q), of the compression of
  a log ρ + (1 − a) log σ to that subspace (logs taken on the supports), extended by 0. To pass to the εI
  regularization, write a log(ρ + εI) + (1 − a) log(σ + εI) = A_ε + E_ε.
  - ρ + εI and ρ + εP^⊥ commute and agree on ker ρ. On supp ρ they are ρ + ε and ρ. So, in the operator norm,
    ‖log(ρ + εI) − log(ρ + εP^⊥)‖ ≤ ε/p_min, where p_min is the smallest positive eigenvalue of ρ. The same holds
    for σ, hence ‖E_ε‖ → 0.
  - For 0 < ε ≤ 1, ρ + εP^⊥ ≤ I and σ + εQ^⊥ ≤ I, so A_ε ≤ 0.
  - The Duhamel formula e^{A+E} − e^A = ∫₀¹ e^{s(A+E)} E e^{(1−s)A} ds then gives
    ‖e^{A_ε+E_ε} − e^{A_ε}‖ ≤ ‖E_ε‖ e^{‖E_ε‖} → 0.

  So, for 0 < a < 1, the εI-regularized LE mean converges to the Hiai–Petz limit, and its range is
  supp ρ ∩ supp σ.
- **Endpoints a ∈ {0, 1}.** At fixed a = 1, every formula gives ρ_ε (the zeroth power of a faithful matrix is I,
  and 0 · log σ_ε = 0), so the limit is ρ. Likewise a = 0 gives σ (except sandwiched, which is excluded at a = 0). Both sides of (Q) are
  then equal.

*Range of the KA mean.* If ρ ≤ λP and σ ≤ νI, then monotonicity and homogeneity give
σ #_a ρ ≤ (νI) #_a (λP) = ν^{1−a} λ^a P for 0 < a ≤ 1. By the symmetry σ #_a ρ = ρ #_{1−a} σ, also σ #_a ρ ≤ C·Q
for 0 ≤ a < 1. So for 0 < a < 1 the range of σ #_a ρ lies in supp ρ ∩ supp σ.

**Passing to the limit.** The left side a S(ρ_ε) + (1 − a) S(σ_ε) converges to a S(ρ) + (1 − a) S(σ). For the right
side, extend g̃ by g̃(0) = 0. Since 0 ≤ g̃(μ) ≤ K² log n, g̃ is continuous on all of [0, ∞)ⁿ. Sorted eigenvalues
are continuous functions of a Hermitian matrix, so K_ε² S(M_ε/K_ε) = g̃(spec M_ε) → g̃(spec M). This is
K² S(M/K), or 0 if K = 0. The inequality passes to the limit. ∎

## 5. Remarks

1. **K ≤ 1.** Weak log-majorization implies weak majorization (exp is convex and increasing; MOA 5.A.2.b). So
   K = Σ μ_i ≤ Σ c_i ≤ 1, the last step by Hölder. This is the standard bound for all these quasi-entropies.
   In particular the sandwiched K is ≤ 1 for every a ∈ (0, 1), including a < ½.
2. **The exponent 2 is sharp, already for commuting states.** Take X = (e, 1 − e) and Y = (1 − e, e) with
   a ∈ (0, 1), a ≠ ½. Then log(LHS/H(Z))/log K = 2 − |log|1 − 2a|| / (min(a, 1 − a) · log(1/e)) + o(1/log(1/e)).
   This tends to 2 from below as e → 0, so no factor K^β with β < 2 works. At a = ½ the ratio also tends to 2 from
   below, but more slowly. The analytic supremum is 2. The largest values that `numerics/quantum/gen.py beta`
   found are 1.9970, 1.9959 and 1.9849 at a = 0.1, 0.3, 0.5. They are the same for n = 2, 3, 4 (float) and occur
   at near-disjoint pairs.

   For n ≥ 2, exponent 2 is also the threshold for Schur-convexity of g_β(x) = K^β H(Z); for n = 1, g_β ≡ 0. On
   x = (t, −t), g_β behaves like e^{(β−2)t}(2t + 1). This tends to 0 when β < 2, while (0, 0) ≺ (t, −t) and
   g_β(0, 0) > 0. For β > 2, g_β = K^{β−2} g is a product of nonnegative, increasing,
   Schur-convex functions, hence Schur-convex (Schur–Ostrowski).
3. **Aligned commuting pairs are the worst case.** For fixed spectra the left side is fixed. The right side is at
   most g(log c), and the commuting pair with aligned eigenbases (p and q sorted the same way) attains it. So the
   quantum inequality is never closer to equality than the classical one with the same spectra.
4. **Classical byproduct.** For positive probability vectors X, Y and every permutation π,
   a log X + (1 − a) log(Y∘π) ≺ a log X↓ + (1 − a) log Y↓. With Steps 2–3, among all rearrangements of Y against X,
   the similarly ordered one gives the largest right side K² H(Z). By continuity this extends to vectors with zero
   entries, with K² H(Z) := 0 when K = 0.
5. **Which classical facts are used.** Only Theorem 1 (at the aligned pair) and Lemma C, both Lean-checked. At
   a = ½, Theorem 2 needs Theorem 1 only at a = ½, which is fedja's case (MathOverflow 138275).

## 6. Side findings: other entropies (remarks, not theorems)

These concern the *classical* inequality with H replaced by another entropy H_γ, with the same K and Z:
a H_γ(X) + (1 − a) H_γ(Y) ≥ K² H_γ(Z)? We record them so that nobody repeats the search. They are not part of
Theorem 1 or Theorem 2. The quantum versions inherit every failure, since commuting states are a special case.
`numerics/quantum/side_remarks.py` reproduces the numbers for the midpoint family, the coefficient grid, the
Tsallis γ = 10 point (with an interval enclosure) and the high-dimensional family. It works in mpmath at 50 and
100 digits, with exact decimal inputs. The other numbers come from the scripts named next to them.

1. **Rényi entropy H_γ(P) = log(Σ P_i^γ)/(1 − γ): false for every γ > 1.**
   - *Every γ > 1, in high dimension.* This construction was pointed out by the Astra 6.2 referee of v1.1.0.
     Gemini 4 Neon independently suggested the same family with general mass 2q in place of ½ (MULTI.md,
     Proposition R1).
     Take a = ½ and m + 2 atoms, X = (½, 0, 1/(2m), …, 1/(2m)) and Y = (0, ½, 1/(2m), …, 1/(2m)). Then K = ½,
     Z is uniform on the last m atoms, and K² H_γ(Z) = ¼ log m. But
     H_γ(X) = H_γ(Y) = (γ log 2 − log(1 + m^{1−γ}))/(γ − 1) < γ log 2/(γ − 1). So the inequality fails as soon as
     m ≥ 2^{4γ/(γ−1)}. A small positive perturbation keeps the failure, so faithful examples exist too.
     - Examples at 50 digits: γ = 1.2, m = 2²⁵ gives D = −0.32715; γ = 2, m = 1000 gives D = −0.34164.
     - A faithful perturbation of the γ = 2, m = 1000 example, evaluated directly, gives D = −0.35184.
   - *Two-point laws, γ > 2 log 2 ≈ 1.3863.* Take a = ½, X = (½ + e, ½ − e) and Y = (½ − e, ½ + e). Then Z is
     uniform, K² = 1 − 4e², and H_γ(X) = log 2 − 2γe² + O(e⁴). So D = (4 log 2 − 2γ)e² + O(e⁴) < 0 for small
     e > 0 when γ > 2 log 2.
     - The second-order coefficient for general a is 8a(1 − a)(2 log 2 − γ) (`renyi_local.py`, 60 digits).
     - For γ = 2 the failure has a closed form: D(e) = 4e² log 2 − log(1 + 4e²) < 0 for all 0 < e < ½, because
       log(1 + u) > u log 2 on (0, 1) by strict concavity. For example D(¼) = −0.0498567561742.
     - On uniform laws on n points, with the perturbation on two coordinates, the local threshold is 2 log n
       (`renyi_mid.py`, 40 digits, n = 2, 3, 4, 8).
   - *What the searches did not find.* `renyi.py` runs a float Nelder–Mead search and re-evaluates its best point
     at 50 digits. It found no violation for γ = 1.2 (n = 2 and n = 3; best D = 6.52·10⁻¹⁰ and 4.59·10⁻⁸) or for
     γ = 0.7 (n = 2). For γ = 1.4 it finds a near-uniform violation (n = 2, D = −1.44·10⁻¹²), as the two-point
     analysis predicts. For two-point laws the inequality holds at γ = 1 (Theorem 1) and fails for γ > 2 log 2.
     v1.1.0 left the range (1, 2 log 2] open for two-point laws. **v1.2.0 settles it:** on two points the Rényi
     analogue holds for every 0 < γ ≤ 2 log 2 and any number of distributions (Theorem R2 of [MULTI.md](MULTI.md),
     a paper proof, not machine-checked). For γ < 1 and n ≥ 3 it is still open; we know of no violation.
2. **Tsallis entropy T_γ(P) = (1 − Σ P_i^γ)/(γ − 1): false at γ = 10.** Take n = 2, X = (0.124915, 0.875085),
   Y = (0.257893, 0.742107) and a = 0.995 = 199/200, all exact decimals. Then D = −4.68254906912·10⁻⁷ and
   K = 0.999732689329, at 50 and at 100 digits.
   - mpmath interval arithmetic at 60 digits encloses D in an interval of width about 4·10⁻⁶¹ with negative upper
     end, which certifies the sign.
   - `renyi.py tsallis 10 2` found the point. Its float search is normalized by 1 − K, and its own 50-digit
     re-evaluation at unrounded inputs prints D = −4.6826·10⁻⁷.
   - The search found no violation at γ = 5 (n = 2).
3. **Tsallis, false for every 2 < γ < 3 (found while packaging this release).** On the family of item 1 with
   a = ½, the second-order coefficient is c(γ) = 4T₀ − γ2^{2−γ}, where T₀ = (1 − 2^{1−γ})/(γ − 1). Multiplying by
   2^γ(γ − 1)/4 > 0 gives f(γ) = 2^γ − 2 − γ(γ − 1). This f vanishes at γ = 1, 2, 3, and f‴ = (log 2)³ 2^γ > 0.
   The interpolation remainder therefore gives f(γ) = f‴(ξ)(γ − 1)(γ − 2)(γ − 3)/6 < 0 on (2, 3). (Both referees
   of this release supplied this argument.)
   - So D < 0 for small e at every γ ∈ (2, 3). Numerically, c(γ) is negative at every grid point 2.001, …, 2.999,
     and γ = 2.5, e = 0.1 gives D = −4.24287·10⁻⁴ (50 digits).
   - At γ = 2 and γ = 3 the family is exactly degenerate (D ≡ 0 at a = ½), because T₂(p, 1 − p) = 2p(1 − p) and
     T₃(p, 1 − p) = (3/2)p(1 − p).

## 7. Literature and novelty

**Verdict: novel as far as we searched (27 November 2026).** We found no proof, counterexample or partial result for
the non-commuting inequality, for any of the five means and any interior weight (not even a = ½). We also found no
statement of the monotonicity of K² S(M/K) under weak log-majorization (Steps 2–4). The only occurrence of the
quantum question that we found is Friedan's MathOverflow 138395. Its two answers do not address it, and the thread's last activity
is 2 August 2014 (checked through the StackExchange API).

**Sources searched.**
- Citation graphs in OpenAlex: works citing Ando–Hiai 1994, Audenaert–Datta 2015 and Hiai–Petz 1993, 494 distinct
  works. The 86 with "entrop" in the title were screened by hand.
- zbMATH Open, with eight abstract queries combining entropy with geometric mean, log-majorization,
  Golden–Thompson, Kubo–Ando and log-Euclidean.
- The arXiv API (abstracts).
- Daniel Friedan's 25 arXiv papers, by title and abstract, and the full texts of the 9 since 2017. None returns to
  the question.
- MathOverflow and Math.SE search.
- Web search (12 queries), and Google and Google Scholar (10 queries each, through the owner's browser).

The closest hits prove different statements: Zhang–Fei (J. Phys. A 47 (2014) 055301) on extremal fidelity and
relative entropy over unitary orbits; Bebiano–Lemos–da Providência (LAA 401 (2005)) on relative-entropy bounds;
barycentric Rényi divergences (Mosonyi–Bunth–Vrana, arXiv:2207.14282).

**Limitations.**
- We had no MathSciNet access, and Semantic Scholar was rate-limited throughout.
- OpenAlex citers were screened by title, so a paper proving the inequality as an unnamed lemma could be missed.
- The statement "(tr A)² S(A/tr A) is monotone under weak log-majorization" could exist under another name, for
  example in statistical mechanics.
- Physics phrasings (free energy, Gibbs states) were tried in web search only.

Pointers to earlier work are welcome.

**What is known.** The log-majorizations of Step 1 are classical (Ky Fan, Horn, Ando–Hiai). So are the
Schur-convexity criteria (Marshall–Olkin–Arnold) and the bound tr M ≤ Σ p_i^a q_i^{1−a}. The Hiai–Petz trace
order K_KA ≤ K_LE ≤ K_Petz (their Theorem 4.3) is related context. For the classical inequality, the case a = ½
was proved by fedja (MathOverflow 138275), and we found no earlier proof for any other interior weight (README).

**References** (each checked against the full text, and each DOI on Crossref on 27 November 2026, with no
retraction notice; Kubo–Ando is cited for the definition only, and its bibliographic data were checked on Crossref)

- T. Ando, F. Hiai, Log majorization and complementary Golden–Thompson type inequalities, *Linear Algebra Appl.*
  197–198 (1994) 113–131. doi:10.1016/0024-3795(94)90484-7.
- K. M. R. Audenaert, N. Datta, α-z-Rényi relative entropies, *J. Math. Phys.* 56 (2015) 022202.
  doi:10.1063/1.4906367, arXiv:1310.7178.
- K. Fan, On a theorem of Weyl concerning eigenvalues of linear transformations I, *Proc. Natl. Acad. Sci. USA* 35
  (1949) 652–655. doi:10.1073/pnas.35.11.652.
- F. Hiai, D. Petz, The Golden–Thompson trace inequality is complemented, *Linear Algebra Appl.* 181 (1993)
  153–185. doi:10.1016/0024-3795(93)90029-N.
- A. Horn, On the singular values of a product of completely continuous operators, *Proc. Natl. Acad. Sci. USA* 36
  (1950) 374–375. doi:10.1073/pnas.36.7.374.
- F. Kubo, T. Ando, Means of positive linear operators, *Math. Ann.* 246 (1980) 205–224. doi:10.1007/BF01371042.
- A. W. Marshall, I. Olkin, B. C. Arnold, *Inequalities: Theory of Majorization and Its Applications*, 2nd ed.,
  Springer (2011), doi:10.1007/978-0-387-68276-1. Cited: 3.A.4 (Schur–Ostrowski), 3.A.8, 5.A.2.b, 9.G.1 (Fan),
  9.H.1 (Horn).
- D. Friedan, An Entropy Inequality (generalized), MathOverflow 138395 (2013), https://mathoverflow.net/q/138395.

## 8. Numerical checks (`numerics/quantum/`)

Python 3 with numpy, scipy and mpmath. Run any script as `python3 -I numerics/quantum/<script> [args]`. The scripts
import their sibling modules by explicit path, so `-I` works. The outputs we obtained are in `numerics/quantum/out/`.
None of these checks is part of the proof.

| Script (arguments) | Precision | What it checks | Result (file in `out/`) |
| --- | --- | --- | --- |
| `qlib.py`, `qmp.py` | float / mpmath | Two float implementations of the five means (eigh functional calculus; scipy expm/logm/fractional powers with the other operator ordering) and an mpmath one | library |
| `chain.py 1 120` | working precision 60 digits (250 for sandwiched) | Every link of the proof on 120 random faithful pairs per mean (n = 2–4, a ∈ [0.02, 0.98]): the (W) slack for k < n, the log-determinant residual at k = n, g(log c) − RHS, LHS − g(log c); cases with a nonpositive computed eigenvalue of M are counted, not used | for LE, Petz, sandwiched, α-z (z = 2, 0.4), KA: all minima > 0, log-det residual ≤ 7.4·10⁻³³, no nonpositive-eigenvalue cases (`chain_1_120.txt`) |
| `qubitgrid.py <mean> <z>` | float | Qubits, fixed spectra, 41 rotation angles, 13 weights (sandwiched: a ≥ 0.5): the right side is largest at a commuting configuration | relative excess over the commuting maximum ≤ 7.6·10⁻¹¹ (KA) and ≤ 4.4·10⁻¹² (others); min D/LHS ≥ −7.5·10⁻¹², attained near pure states, where D itself is about −1.1·10⁻¹⁶; float noise (`qubitgrid_*.txt`) |
| `maxU.py <mean> 3 <z> 20 0` | float | Qutrits, 20 spectra pairs per mean: maximum of the right side over U(3) (Nelder–Mead, 6 starts) versus the best permutation | relative excess ≤ 1.4·10⁻¹⁶ for LE, Petz, sandwiched, α-z (z = 2), KA (`maxU_*.txt`) |
| `schur.py` | float, and 40-digit mpmath | Schur condition by the analytic gradient (2·10⁵ samples, K ≤ 1) and by mpmath directional derivatives (first 2000 samples); the pair bracket B | minima 2.2·10⁻¹⁶, 1.9·10⁻⁶ and 0.0, all ≥ 0 (`schur.txt`) |
| `dgdt.py` | 50 digits | The closed form of dg/dt in Step 3 against numerical differentiation (500 cases) | max relative error 1.8·10⁻⁴⁸ (`dgdt.txt`) |
| `local2.py`, `local3.py` | 50 digits | Second-order coefficient of the deficit at ρ = σ (qubit off-diagonal directions; 400 random directions, n = 2–4) | all positive, minima 5.5·10⁻⁴ and 3.7·10⁻³ (`local2.txt`, `local3.txt`) |
| `lidskii.py` | float | The stronger Lidskii-type membership x↓ − a l↓ ≺ (1 − a) m, with x = log spec M, l = log spec ρ, m = log spec σ (4000 cases per mean, n = 3–5; sandwiched a ≥ 0.5; not needed for the proof) | min slack ≥ 2.1·10⁻⁴ for all means (`lidskii.txt`) |
| `gen.py beta` | float | Sharpness of the exponent 2 (Remark 2) | sup of log(LHS/H(Z))/log K: 1.99701, 1.99590, 1.98495 at a = 0.1, 0.3, 0.5, at near-disjoint pairs (`gen_beta.txt`) |
| `side_remarks.py` | 50 and 100 digits | §6: the midpoint family, the coefficient grids, the Tsallis γ = 10 point with an interval enclosure, the high-dimensional Rényi family | as quoted in §6 (`side_remarks.txt`) |
| `renyi_local.py`, `renyi_mid.py` | 60 / 40 digits | §6 item 1 (local coefficients; thresholds 2 log n) | `renyi_local.txt`, `renyi_mid.txt` |
| `renyi.py <renyi\|tsallis> <γ> <n>` | float search, 50-digit re-evaluation | §6 items 1–2 (searches; run for Rényi γ = 0.7, 1.2, 1.4 and Tsallis γ = 5, 10) | `renyi_*.txt` |

**Precision pitfall (sandwiched mean).** For small a the exponent (1 − a)/2a is large: a spectral ratio of 10⁻¹²
raised to (1 − a)/a = 49 is 10⁻⁵⁸⁸. Float arithmetic is useless there. During development, a float/40-digit
evaluation at small a produced an apparent violation with K > 1, which disappeared at 250 digits (that run is not
archived here). Use a high working precision (we used 250 digits) for the sandwiched mean with a < 0.1. Check, as
`chain.py` does, that no computed eigenvalue of M is nonpositive and that the log-determinant residual is small.
The float scripts restrict the sandwiched mean to a ≥ 0.5. `qmp.mean` computes the displayed σ…ρ…σ ordering;
`qlib.mean` computes the isospectral ρ…σ…ρ ordering, and `qlib.mean2` the displayed one.

## 9. Lean formalization (v1.2.0)

The Lake project [`quantum-lean/`](quantum-lean/README.md) proves Theorem 2 for all five means, with no `sorry` and
only the axioms propext, Classical.choice and Quot.sound. Entropy is −tr(A log A) with 0 log 0 = 0, matrix functions
are the continuous functional calculus on Hermitian matrices, and real powers use 0⁰ = 1.

| Result | Lean theorem (`FriedanQ`) | Hypotheses |
| --- | --- | --- |
| Friedan's question (§1), MathOverflow 138395 restated literally | `friedan_question_check` (from `friedan_hamiltonian`) | Hermitian H₀, H₁ on ℂⁿ, n ≥ 1, 0 ≤ α ≤ 1 |
| Theorem 2, log-Euclidean | `friedan_LE` | faithful ρ, σ, 0 ≤ a ≤ 1 |
| Theorem 2, α-z (any z > 0) | `friedan_alphaZ` | faithful, 0 ≤ a ≤ 1 |
| Theorem 2, Petz | `friedan_petz` (z = 1) | faithful, 0 ≤ a ≤ 1 |
| Theorem 2, sandwiched | `friedan_sandwiched` (z = a, displayed ordering) | faithful, 0 < a ≤ 1 |
| Theorem 2, Kubo–Ando | `friedan_KA`, restated as `kuboAndo_check` | faithful, 0 ≤ a ≤ 1 |
| Corollary B, α-z family (direct formula) | `friedan_alphaZ_psd`, restated as `alphaZ_psd_check` | positive semidefinite ρ, σ, 0 ≤ a ≤ 1, z > 0 |
| Proposition A (log form, positive spectra) | `sortedQ`, `vecQ` | positive spectra, weak majorization of logarithms |

In `friedan_alphaZ_psd` the mean is the formula (ρ^{a/2z} σ^{(1−a)/z} ρ^{a/2z})^z evaluated at ρ and σ. For
0 < a < 1 this is the ε-limit of Corollary B; at a = 1 it is ρ and at a = 0 it is σ (0⁰ = 1). If K = 0 the Lean
term K² S(K⁻¹M) is 0, matching the convention of Corollary B.

**Where the formal route differs from §3.** Step 1 uses Ky Fan's maximum principle (atlas-lean, vendored), Horn's
inequality and compound matrices (physlib), and Mathlib's Löwner–Heinz inequality, as cited in §3; for Kubo–Ando,
Λᵏ(σ #_a ρ) = Λᵏσ #_a Λᵏρ is proved from physlib's compound-matrix lemmas. Step 3 uses a sharper core inequality,
(1 − u + v) η(v) ≤ (1 + u − v) η(u) for 0 < v ≤ u with u + v ≤ 1 (`pair_core`), in place of B ≥ B₂ + Δ; it also
reduces to Lemma C. Step 4 does not cite MOA 3.A.8 or Schur–Ostrowski: it moves along the segment from x to y and
sums by parts (`G_le`). For faithful states every mean is positive definite, so the zero-eigenvalue step of
Proposition A is not needed; the positive semidefinite α-z case perturbs the states instead,
ρ_t = (ρ + tI)/(1 + nt), and passes to the limit by continuity of the functional calculus. Theorem 1 enters through
`FriedanQ/Classical.lean`, our classical proof ported to Lean v4.36 (the proof body of `FriedanEntropy/Proof.lean`).
