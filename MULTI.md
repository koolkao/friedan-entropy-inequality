# Friedan's inequality for m distributions (Theorem M), and the Rényi analogue

Ming-Chih Kao (Stanford University). 27 November 2026. Added in v1.2.0; Theorem R2 machine-checked in v1.3.0.

> **Status.**
> - **Theorem M is machine-checked in Lean 4** (`FriedanMulti.theoremM` in `FriedanMulti/`, built in the main Lake
>   project on Lean v4.33.1 and Mathlib `0df444a`). `scripts/CheckMulti.lean` restates it independently. The paper
>   proof below (§§1–3) is the route that was formalized.
> - **Theorem R2 (the two-point Rényi theorem, 0 < γ < 1 and 1 < γ ≤ 2 log 2, all m) is machine-checked in Lean 4
>   since v1.3.0** (`FriedanR2.theoremR2` in `FriedanMulti/R2*.lean`, same project; `scripts/CheckR2.lean`
>   restates it independently). The Lean proof of the key inequality E > 0 takes a different route from §5.2
>   (see "Map to the Lean proof (Theorem R2)" there).
> - **Not machine-checked:** Proposition R1 (failure for every γ > 1 in high dimension), the failure of the
>   two-point inequality above 2 log 2, the remarks in §4 and the numerical observations in §5.4.
>
> These results were developed with AI assistance (Claude). Gemini 4 Neon, Fable 5.2 and Astra 6.2 contributed the
> ideas credited in §7. Three automated AI referees (Fable 5.2, Astra 6.2, Gemini 4 Neon) checked a draft of this
> note separately; their reports are in `reviews/multi-r1/`. Astra 6.2 and Gemini 4 Neon then reviewed the v1.2
> release (`reviews/v1.2/`) and the v1.3 release (`reviews/v1.3/`) separately, answered in `REVIEW-RESPONSES.md`. These are not human peer review. The author is
> responsible for the content.

## Statement

Let n ≥ 1 and m ≥ 1. Let X⁽¹⁾, …, X⁽ᵐ⁾ be probability vectors on {1, …, n} and a₁, …, a_m ≥ 0 weights with
Σⱼ aⱼ = 1. Put zᵢ = ∏ⱼ (X⁽ʲ⁾ᵢ)^{aⱼ} (with 0⁰ = 1), K = Σᵢ zᵢ and, when K > 0, Z = z/K. Let H be the Shannon entropy
(natural logarithm, 0 log 0 = 0).

**Theorem M (Lean-checked).** If K > 0, then

  Σⱼ aⱼ H(X⁽ʲ⁾) ≥ K² H(Z).

For m = 2 this is Theorem 1 of [NOTE.md](NOTE.md), Friedan's inequality (MathOverflow 138395). If K = 0 the
product K² H(Z) has the natural value 0 and the claim is trivial. The exponent 2 is sharp, already for m = 2 (§4,
Remark 4).

In Lean (`FriedanMulti/Statement.lean`) the statement is written in the style of the Left to Solve statement
`mo-138395`: `X : Fin m → Fin n → ℝ` with nonnegative entries and rows summing to 1, `a : Fin m → ℝ` nonnegative
with sum 1, `zᵢ = ∏ⱼ X j i ^ a j` (`Real.rpow`), the hypothesis `0 < K`, and
`entropy P = ∑ i, Real.negMulLog (P i)`.

## 1. Log coordinates

For x ∈ ℝⁿ put S(x) = Σᵢ e^{xᵢ}, P(x) = e^x/S(x) (softmax) and

  g(x) = S(x)² H(P(x)) = S² log S − S T,  T(x) = Σᵢ xᵢ e^{xᵢ}.

g is smooth on ℝⁿ, and g(x + c𝟙) = e^{2c} g(x) for c ∈ ℝ (P is unchanged and S scales by e^c). Let
𝓜 = {x : S(x) = 1} be the set of log-probability vectors; on 𝓜, g(x) = H(e^x).

For positive X⁽ʲ⁾ put xⱼ = log X⁽ʲ⁾ ∈ 𝓜. Then Σⱼ aⱼ xⱼ = log z, S(log z) = K and P(log z) = Z, so

  K² H(Z) = g(Σⱼ aⱼ xⱼ),  Σⱼ aⱼ H(X⁽ʲ⁾) = Σⱼ aⱼ g(xⱼ).

So Theorem M for positive vectors reads: **g(Σⱼ aⱼ xⱼ) ≤ Σⱼ aⱼ g(xⱼ) for all x₁, …, x_m ∈ 𝓜.** For m = 2 this is
Theorem 1 (positive case).

## 2. The Hessian of g has at most one negative eigenvalue

**Lemma 1 (at most one big atom).** Let P be a probability vector with entropy H. At most one index i has
Pᵢ > e^{H−1}, and if one does, then H < 1.

*Proof.* If Pᵢ > e^{H−1}, then e^{H−1} < Pᵢ ≤ 1, so H < 1. Suppose P₁, P₂ > p₀ := e^{H−1}. Since H ≥ 0, p₀ ≥ e^{−1}.
Since P₁ + P₂ ≤ 1, each of P₁, P₂ lies in (e^{−1}, 1 − e^{−1}), and p₀ < ½, i.e. H < 1 − log 2 < 0.31. The function
η(t) = −t log t is concave, so on [e^{−1}, 1 − e^{−1}] it is at least min(η(e^{−1}), η(1 − e^{−1})) =
min(0.3678…, 0.2899…) > 0.28. Hence H ≥ η(P₁) + η(P₂) > 0.56, a contradiction. ∎

**Lemma 2 (Index Lemma).** For every x ∈ ℝⁿ the Hessian of g at x has at most one negative eigenvalue.

*Proof.* By homogeneity, Hess g(x + c𝟙) = e^{2c} Hess g(x), so we may assume S(x) = 1, i.e. x = log P with P a
positive probability vector. Write E for expectation under P, λᵢ = log(1/Pᵢ), H = E[λ] = H(P), lᵢ = H + λᵢ (so
E[l] = 2H) and dᵢ = lᵢ − 1.

*Hessian.* With f(S, T) = S² log S − S T: f_S = 2S log S + S − T, f_T = −S, f_SS = 2 log S + 3, f_ST = −1,
f_TT = 0. Also ∂S/∂xᵢ = e^{xᵢ}, ∂T/∂xᵢ = e^{xᵢ}(xᵢ + 1), ∂²S/∂xᵢ∂x_k = δᵢₖ e^{xᵢ} and
∂²T/∂xᵢ∂x_k = δᵢₖ e^{xᵢ}(xᵢ + 2). At S = 1 (e^{xᵢ} = Pᵢ, T = −H, f_S = 1 + H, f_SS = 3) the chain rule gives the
quadratic form

  q(y) = yᵀ (Hess g) y = Σᵢ Pᵢ (lᵢ − 1) yᵢ² + (E y)² + 2 (E y) E[λ y].

(Diagonal part: Pᵢ(1 + H) − Pᵢ(xᵢ + 2) = Pᵢ(H + λᵢ − 1). Rank-two part: 3PPᵀ − (Ptᵀ + tPᵀ) with t = P(1 − λ),
which is PPᵀ + P(Pλ)ᵀ + (Pλ)Pᵀ.)

*Rewriting.* Since λᵢ = dᵢ + (1 − H), E[λy] = E[dy] + (1 − H) Ey. With c = Ey,

  q = E[d y²] + 2c E[d y] + (3 − 2H) c² = E[d (y + c)²] + c² (3 − 2H − E d),

and E d = 2H − 1. With v = y + c𝟙 (an invertible linear change of variables: Ev = 2c and y = v − (Ev/2)𝟙),

  q = E[d v²] + (1 − H) (E v)².

*Index.* Pᵢ > e^{H−1} is the same as dᵢ < 0. By Lemma 1, either (A) every dᵢ ≥ 0, or (B) exactly one dᵢ < 0 and
H < 1. In case (A), E[d v²] is positive semidefinite and (1 − H)(Ev)² has rank one, so q has at most one negative
eigenvalue. In case (B), E[d v²] is diagonal with exactly one negative coefficient and (1 − H)(Ev)² ≥ 0. So q
cannot be negative definite on any 2-dimensional subspace, since E[d v²] would then be negative definite there. ∎

The Lean proof (`FriedanMulti.index`) uses Lemma 2 only in the following form: for all x, y₁, y₂ there is
(s, t) ≠ (0, 0) with q_x(s y₁ + t y₂) ≥ 0.

## 3. Proof of Theorem M

*Reductions.* Distributions with aⱼ = 0 do not change z (X⁰ = 1), so they may be dropped. If K > 0, replace each
X⁽ʲ⁾ by (1 − e)X⁽ʲ⁾ + e·u, with u uniform. All entries become positive, and both sides are continuous at e = 0
(t ↦ t^{aⱼ} is continuous on [0, 1], H is continuous, and K stays positive near e = 0). So it suffices to prove the
log-coordinate statement of §1 for x₁, …, x_m ∈ 𝓜.

*Induction on m.* Claim C(k): for all x₁, …, x_k ∈ 𝓜 and all a in the simplex Δ_{k−1},
φ(a) := g(Σⱼ aⱼxⱼ) − Σⱼ aⱼ g(xⱼ) ≤ 0. C(1) is trivial (φ = 0) and C(2) is Theorem 1. Let k ≥ 3 and assume C(k − 1).
Every point of the relative boundary of Δ_{k−1} has some aⱼ = 0, so φ ≤ 0 there by C(k − 1), applied to the
remaining k − 1 points, whose weights still sum to 1.

φ extends to a smooth function on the affine plane {Σ aⱼ = 1}. Let V₀ = {b ∈ ℝᵏ : Σ bⱼ = 0} (dimension k − 1 ≥ 2)
and J b = Σⱼ bⱼxⱼ. For a ∈ Δ_{k−1} and b ∈ V₀,

  d²/ds² φ(a + s b) at s = 0 equals q_{x(a)}(J b),  x(a) = Σⱼ aⱼ xⱼ,

since the second term of φ is affine in a. Fix ε > 0 and let φ_ε(a) = φ(a) + ε|a|². It is continuous on the compact
set Δ_{k−1}, so it has a maximizer a*. Suppose a* is in the relative interior. Then for every b ∈ V₀ \ {0} the
function s ↦ φ_ε(a* + s b) has a local maximum at 0, so q_{x(a*)}(Jb) + 2ε|b|² ≤ 0, i.e. q_{x(a*)}(Jb) < 0. Then J
is injective on V₀, and q_{x(a*)} is negative definite on the subspace J(V₀) of dimension k − 1 ≥ 2. This
contradicts Lemma 2. So a* is on the relative boundary, and for all a ∈ Δ_{k−1}

  φ(a) ≤ φ_ε(a) ≤ φ_ε(a*) = φ(a*) + ε|a*|² ≤ ε   (|a*|² ≤ 1 on Δ_{k−1}).

Letting ε → 0 gives φ ≤ 0 on Δ_{k−1}, which is C(k). By induction C(m) holds, and with the reductions this proves
Theorem M. ∎

The maximum-principle step is standard and we do not claim it. A C² function whose Hessian has a nonnegative
eigenvalue at every point is "subaffine" and satisfies the maximum principle on compact sets; the proof adds ε|x|²
and looks at an interior maximum, as above (Harvey–Lawson 2009, Def. 2.1, Lemma 2.2, Props. 2.3 and 2.4; the cone of
Hessians with λ₂ ≥ 0 is their branch P₁, §10). Lemma 2 says that the restriction of a ↦ g(Σⱼ aⱼxⱼ) to every affine
slice of dimension ≥ 2 is subaffine in this sense. The new ingredient is Lemma 2 itself, together with Theorem 1.

### Map to the Lean proof

| Section | Lean declaration (`FriedanMulti/`) |
| --- | --- |
| §1 g, its first and second derivatives along lines | `gg`, `g1`, `QQ`, `hd_gg`, `hd_g1`, `cont_QQ` (`Calc.lean`) |
| §2 rewriting q = E[d v²] + (1 − H)(Ev)² | `QQ_eq` (`Calc.lean`) |
| §2 Lemma 1 | `one_big`, `two_big_alg` (`Calc.lean`; tangent bound −log p ≥ log 2 + 1 − 2p and an `nlinarith` certificate) |
| §2 Lemma 2, in the form used | `index` (`Calc.lean`) |
| §3 faces, compactness, φ | `Face`, `face_compact`, `phi`, `cont_phi` (`Induction.lean`) |
| §3 C(1), C(2) | `face_one`, `face_two`, `two` (the log form of Theorem 1, from `Friedan.main_proof`) |
| §3 no interior maximum of φ_ε, induction step | `dir_exists`, `no_local_max`, `face_step`, `face_claim` (`Induction.lean`) |
| §1 log-coordinate statement | `log_thm` (`Induction.lean`) |
| §3 reductions (positive case, then zero entries by continuity) | `pos_case`, `theoremM` (`Main.lean`) |

`scripts/CheckMulti.lean` proves `check_theoremM`, a restatement with the entropies written out as raw
`Real.negMulLog` sums, and `check_m2`, which derives the Left to Solve statement `mo-138395` (m = 2) from Theorem M.

## 4. Remarks

1. **Two points suffice.** The proof shows more. For any finite set of points of 𝓜, g lies below the affine
   interpolation of H on every simplex with vertices among them as soon as it does so on every edge. So m = 2
   (Theorem 1) is the whole content, and Lemma 2 is the only new ingredient.
2. **m ≥ 3 is stronger than m = 2 for fixed points** (n ≥ 2, numerical). Equivalently, g lies below the convex
   envelope of H|_𝓜 on {S ≤ 1}. That envelope uses up to n + 1 points. In LP experiments (`numerics/multi/envelope.py`)
   3- and 4-point supports are typical for n = 2 and 3.
3. **n = 2 has a short independent proof** (Fable 5.2, checked by us; not machine-checked). Let ψ(s) = h(q) with
   q(1 − q) = e^s and q ∈ (0, ½], where h is the binary entropy. Then ψ is convex, so
   Σⱼ aⱼ h(X⁽ʲ⁾) ≥ ψ(Σⱼ aⱼ log(X⁽ʲ⁾₁X⁽ʲ⁾₂)) = h(q*) with q*(1 − q*) = z₁z₂. Also z = P^b P′^{1−b} for
   P = (1 − q*, q*), P′ = (q*, 1 − q*) and some b ∈ [0, 1] (since z₁ + z₂ = K ≤ 1 and z₁z₂ = q*(1 − q*), z₁ lies
   in [q*, 1 − q*]), and Theorem 1 for (P, P′) gives h(q*) ≥ K² H(Z). This is for positive vectors; if z₁z₂ = 0,
   then H(Z) = 0 and there is nothing to prove.
4. **Sharpness of K².** Theorem M contains m = 2 (take X⁽³⁾ = … = X⁽ᵐ⁾ = X⁽²⁾), and for m = 2 the exponent is
   sharp. With X = (t, 1 − t), Y = (1 − t, t) and a = ½, K = 2√(t(1 − t)) and Z is uniform. The left side is
   h(t) ~ t log(1/t), while K^s log 2 ~ 2^s t^{s/2} log 2 is larger than h(t) for small t when s < 2. So no K^s
   with s < 2 works for any m ≥ 2.
5. **Quantum m-state version, log-Euclidean mean** (v1.2 sketch; since v1.3.0 written out, refereed and
   machine-checked as quantum Theorem M in [QUANTUM.md](QUANTUM.md) §10, together with the product means). For
   faithful density matrices ρ₁, …, ρ_m, Ky Fan's inequality gives that the eigenvalues of
   Σⱼ aⱼ log ρⱼ are majorized by Σⱼ aⱼ log pⱼ↓, where pⱼ↓ is the decreasing spectrum of ρⱼ. So the spectrum of
   exp(Σⱼ aⱼ log ρⱼ) is log-majorized by ∏ⱼ (pⱼ↓)^{aⱼ}. Steps 2–4 of [QUANTUM.md](QUANTUM.md) (g is increasing and
   Schur-convex) reduce the inequality to the aligned commuting case, which is Theorem M. A numerical check is
   `numerics/multi/quantum_m3.py` (d = 2–4, m = 3–5; no violation, minimum D/(1 − K) = 0.1375).

## 5. The Rényi analogue (Theorem R2 Lean-checked; Proposition R1 a paper proof)

Let H_γ(P) = log(Σᵢ Pᵢ^γ)/(1 − γ) be the Rényi entropy of order γ > 0, γ ≠ 1. The question is whether

  Σⱼ aⱼ H_γ(X⁽ʲ⁾) ≥ K² H_γ(Z)   (R_γ)

holds with the same K and Z. Write D for the left side minus the right side.

### 5.1 Failure for every γ > 1

**Proposition R1.** For every γ > 1 there are n and two probability vectors X, Y on n points with
½H_γ(X) + ½H_γ(Y) < K² H_γ(Z). Faithful (strictly positive) examples exist too.

*Proof* (elementary construction suggested by Gemini 4 Neon; the same family with 2q = ½ was given independently
by the Astra 6.2 referee of v1.1, QUANTUM.md §6). Let q ∈ (0, ½), N ≥ 1, n = N + 2, w = (1 − 2q)/N and

  X = (2q, 0, w, …, w),  Y = (0, 2q, w, …, w),  a = ½.

Then z = (0, 0, w, …, w), K = 1 − 2q and Z is uniform on N points, so K² H_γ(Z) = (1 − 2q)² log N → ∞ as N → ∞.
But H_γ(X) = H_γ(Y) = log((2q)^γ + (1 − 2q)^γ N^{1−γ})/(1 − γ) < (γ/(γ − 1)) log(1/(2q)) stays bounded. A small
positive perturbation keeps the strict inequality, since both sides are continuous where K > 0. ∎

Examples (`numerics/multi/renyi_n2.py`, 40 digits): γ = 1.35, 2q = 0.25, N = 10⁴ gives LHS 4.8853 < RHS 5.1808, so
(R_γ) fails at γ = 1.35 < 2 log 2 already for n = 10002; γ = 1.2, 2q = 0.2, N = 10⁷ gives LHS 8.7030 < RHS 10.3156.

A second family, with all atoms positive, was predicted by Fable 5.2 and checked at 60 digits
(`numerics/multi/renyi_dust.py`): X = (p(1 + e), p(1 − e), dust), Y = (p(1 − e), p(1 + e), dust), with M "dust"
atoms of mass (1 − 2p)/M common to X and Y, and a = ½. For example γ = 1.2, p = 0.1, e = 0.1 gives D = −0.0026 at
M = 10⁶; γ = 1.01, p = 0.001, e = 0.05 gives D = −0.080 at M = 10³⁰⁰. Along this family the threshold order for
fixed n drops below 2 log 2 between n = 102 and n = 1002 (`renyi_nthr.py`, numerical).

### 5.2 Two points: the exact range 0 < γ ≤ 2 log 2

**Theorem R2 (the positive part Lean-checked in v1.3.0: `FriedanR2.theoremR2`).** Let n = 2, γ ∈ (0, 1) ∪ (1, 2 log 2], m ≥ 1, X⁽¹⁾, …, X⁽ᵐ⁾ probability vectors on two points and
weights aⱼ ≥ 0 with Σ aⱼ = 1. If K > 0, then Σⱼ aⱼ H_γ(X⁽ʲ⁾) ≥ K² H_γ(Z). For every γ > 2 log 2 the inequality
fails already for m = 2 (paper proof, not formalized).

With γ = 1 covered by Theorem M, the two-point inequality holds exactly for 0 < γ ≤ 2 log 2 ≈ 1.3863.

*Failure above 2 log 2.* Take X = (σ(A), σ(−A)), Y its flip and a = ½. Then the weighted logit is w = 0,
K = 1/cosh(A/2), and the inequality reads Ω_γ(A) ≥ Ω_γ(0), with Ω_γ defined below. But
Ω_γ(A) = 4 log 2 + (log 2 − γ/2)A² + O(A⁴).

*Boundary.* Zero entries (infinite logits) are handled as in §3: H_γ is continuous on the two-point simplex, so the
positive case implies the general one when K > 0.

*Logits.* Write X⁽ʲ⁾ = (σ(Aⱼ), σ(−Aⱼ)) with σ(t) = 1/(1 + e^{−t}), and let ℓ(t) = log(2cosh(t/2)) as in NOTE.md §6,
so ℓ′(t) = tanh(t/2)/2 and ℓ″(t) = 1/(4cosh²(t/2)). Since σ(t)^γ + σ(−t)^γ = 2cosh(γt/2)/(2cosh(t/2))^γ, the binary
Rényi entropy at logit t is h_γ(t) = (ℓ(γt) − γℓ(t))/(1 − γ). K and Z are the same as in the Shannon case: with
w = Σⱼ aⱼAⱼ, K = exp(ℓ(w) − Σⱼ aⱼℓ(Aⱼ)) and H_γ(Z) = h_γ(w). So the structure of Part III of NOTE.md (§6) applies once
the following two facts hold for h_γ.

- (i) h_γ is even and nonincreasing on [0, ∞): h_γ′(t) = γ(ℓ′(γt) − ℓ′(t))/(1 − γ) ≤ 0 for t ≥ 0, because ℓ′ is
  increasing, so the sign of ℓ′(γt) − ℓ′(t) is the sign of γ − 1. Also h_γ ≥ 0, since it is nonincreasing and
  tends to 0.
- (ii) Δ_γ(A, B) := h_γ′(A) − h_γ′(B) + 2h_γ(A)(ℓ′(A) − ℓ′(B)) ≥ 0 for A ≥ B ≥ 0.

*Step 1 (absolute values).* Given (i) and (ii), Ω_γ(t) = 4cosh²(t/2) h_γ(t) is even with
Ω_γ′(t) = 4cosh²(t/2) Δ_γ(t, 0) ≥ 0 on t ≥ 0 (use h_γ′(0) = ℓ′(0) = 0). The right side of (R_γ) is
exp(−2Σⱼ aⱼℓ(Aⱼ)) Ω_γ(w). Replacing every Aⱼ by |Aⱼ| leaves the left side and exp(−2Σⱼ aⱼℓ(Aⱼ)) unchanged, and
Σⱼ aⱼ|Aⱼ| ≥ |w|, so it does not decrease the right side. So we may take all Aⱼ ≥ 0.

*Zero weights.* Drop every j with aⱼ = 0. With 0⁰ = 1 such an X⁽ʲ⁾ changes neither z (hence K and Z) nor the left
side, and the remaining weights still sum to 1. So below every aⱼ > 0.

*Step 2 (descent, all m).* Now all Aⱼ ≥ 0, and w = Σ aⱼAⱼ is fixed, so Z is fixed. Put L = Σ aⱼ h_γ(Aⱼ) and
Q := L/K² = L·exp(2Σⱼ aⱼℓ(Aⱼ))/(4cosh²(w/2)). Group equal logits. Let A be the largest value (total weight α) and B
the smallest (weight β), with A > B. Move A down and B up with α dA + β dB = 0, so that w stays fixed, until A meets
the second-largest value or B the second-smallest (or A = B when only two values remain). With A(s) = A − s/α and
B(s) = B + s/β,

  dL/ds = −(h_γ′(A) − h_γ′(B)),  d/ds [2Σⱼ aⱼℓ(Aⱼ)] = −2(ℓ′(A) − ℓ′(B)),

so dQ/ds = −c(φ_L(A) − φ_L(B)) with c = exp(2Σⱼ aⱼℓ(Aⱼ))/(4cosh²(w/2)) > 0 and φ_L = h_γ′ + 2Lℓ′. Every logit lies
in [B, A] ⊂ [0, ∞), so L ≥ h_γ(A) by (i), and ℓ′(A) ≥ ℓ′(B). Hence φ_L(A) − φ_L(B) ≥ Δ_γ(A, B) ≥ 0 by (ii), and Q
does not increase. Each move reduces the number of distinct values by at least one, so after at most m − 1 moves
all Aⱼ = w, where K = 1 and Q = h_γ(w) = H_γ(Z). Hence the starting value Q = Σⱼ aⱼH_γ(X⁽ʲ⁾)/K² is at least H_γ(Z).
For m = 2 this is the two-point path of NOTE.md §6, Step 2.

It remains to prove (ii).

**Lemma R3 (reduction of (ii) to B = 0).** ρ(t) := −h_γ″(t)/ℓ″(t) = (γ/(1 − γ))[1 − γ cosh²(t/2)/cosh²(γt/2)] is
nonincreasing on [0, ∞). Hence, for fixed A, ∂Δ_γ/∂B = ℓ″(B)[ρ(B) − 2h_γ(A)] changes sign at most once on [0, A], from
+ to −. So Δ_γ(A, ·) attains its minimum over [0, A] at B = 0 or at B = A, and Δ_γ(A, A) = 0.

*Proof.* h_γ″ = γ(γℓ″(γt) − ℓ″(t))/(1 − γ) gives the formula. R(t) = cosh(t/2)/cosh(γt/2) has
(log R)′ = (tanh(t/2) − γ tanh(γt/2))/2, which is > 0 for γ < 1 and < 0 for γ > 1 (t > 0), because b ↦ b tanh(bt/2)
is increasing in b > 0 (a product of positive increasing functions). For γ < 1, ρ = (γ/(1 − γ))(1 − γR²) with R
increasing; for γ > 1, ρ = (γ/(γ − 1))(γR² − 1) with R decreasing. Both are nonincreasing. ∎

**Lemma R4 (B = 0).** Δ_γ(A, 0) ≥ 0 for all A ≥ 0, when 0 < γ < 1 or 1 < γ ≤ 2 log 2.

*Reduction.* A = 0 is trivial. Let A > 0, r = e^{−A} ∈ (0, 1), x = r^γ and f(y) = log(1 + y)/log(1/y) on (0, 1).
Since ℓ(t) = t/2 + log(1 + e^{−t}), we have ℓ(γA) − γℓ(A) = log(1 + x) − γ log(1 + r), tanh(A/2) = (1 − r)/(1 + r)
and tanh(γA/2) = (1 − x)/(1 + x), so

  (1 − γ)(1 + r) Δ_γ(A, 0) = γ(r − x)/(1 + x) + (1 − r)[log(1 + x) − γ log(1 + r)].

Multiplying by A = log(1/r) and using γA = log(1/x),

  (1 − γ)(1 + r) A Δ_γ(A, 0) = log(1/x) · W_r(x),  W_r(x) := (1 − r) log(1/r) (f(x) − f(r)) − (x − r)/(1 + x)

(checked to 10⁻³⁸ by `numerics/multi/renyi_n2_lemmas.py`, (I1)). So we need W_r(x) ≥ 0 for x ∈ (r, 1) (this is
γ < 1) and W_r(x) ≤ 0 for x ∈ [r^c, r) (this is 1 < γ ≤ c, with c = 2 log 2).

*f is convex on (0, 1).* With y = e^{−s}, f = φ(s) = log(1 + e^{−s})/s and f″ = (φ″ + φ′)/y², so it suffices that
e^s φ′(s) = −(sig(s)/s + u(s)/s²) is nondecreasing, where sig(s) = e^s/(1 + e^s) and u(s) = e^s log(1 + e^{−s}).
First, (sig/s)′ = sig·(s/(1 + e^s) − 1)/s² < 0. Second, (u/s²)′ = (s(u − sig) − 2u)/s³ with u′ = u − sig. With
w = e^{−s}, u − sig = log(1 + w)/w − 1/(1 + w) ≤ w/2 (the function log(1 + w) − w/(1 + w) − w²/2 vanishes at 0 and
has derivative w/(1 + w)² − w ≤ 0), so s(u − sig) ≤ s e^{−s}/2 ≤ 1/(2e). And u ≥ log 2, because u(s) =
log(1 + w)/w with w ∈ (0, 1) and log(1 + w)/w is decreasing in w. So s(u − sig) ≤ 1/(2e) < 2 log 2 ≤ 2u. Hence both
terms decrease. ∎

*Case γ < 1.* W_r is convex on [r, 1) (f is convex, and −(x − r)/(1 + x) = −1 + (1 + r)/(1 + x) is convex),
W_r(r) = 0, and

  W_r′(r) = (1 − r) log(1/r) f′(r) − 1/(1 + r) = [(1 − r²) log(1 + r) − r² log(1/r)] / (r(1 + r) log(1/r)) ≥ 0,

because k(r) = (1 − r²) log(1 + r) + r² log r satisfies k(0+) = 0 = k(1) and k′(r) = 1 − 2r log(1 + 1/r) is
decreasing (r log(1 + 1/r) is increasing: its derivative is log(1 + 1/r) − 1/(1 + r) > 0). So k increases and then
decreases, and k ≥ 0. Hence W_r is nondecreasing on [r, 1) and W_r ≥ 0 there.

*Case 1 < γ ≤ c.* Now E_r(x) := −W_r(x) = (1 − r) log(1/r)(f(r) − f(x)) − (r − x)/(1 + x) has
E_r′(x) = −(1 − r) log(1/r) f′(x) + (1 + r)/(1 + x)², which is decreasing (f′ is increasing). So E_r is concave on
[r^c, r] with E_r(r) = 0, and E_r ≥ 0 on [r^c, r] if and only if E_r(r^c) ≥ 0. Up to a positive factor this is the
single-variable inequality

  E(r) := (1 − r)[log(1 + r) − log(1 + r^c)/c] − (r − r^c)/(1 + r^c) > 0  for r ∈ (0, 1), c = 2 log 2,

so the whole range 1 < γ ≤ c follows from γ = c.

*Proof that E > 0* (analytic; due to the Astra 6.2 referee, `reviews/multi-r1/astra.md` §3). Put F(r) = E(r)/(1 − r)
on (0, 1). For r = e^{−A} (A > 0), direct simplification gives

  F(e^{−A}) = ℓ(A) − ℓ(cA)/c − ½(tanh(cA/2)/tanh(A/2) − 1),

which is even in A and extends analytically through A = 0. So F(r) = F(1/r), and

  F(e^{−A}) = (c − 1)(log 2/c − ½) + (c − 1)(c² + c − 3)A²/24 + O(A⁴).

At c = 2 log 2 the constant vanishes, and the A² coefficient is positive (4/3 < c < 2). So F(1) = 0 and F′ < 0 just
left of 1. Differentiating and clearing denominators,

  P(r) := r(1 + r)(1 + r^c)²(1 − r)² F′(r) = r³ − 3r² + (1 − r)[c(1 + r)² − (1 − r)²] r^c + (3r − 1) r^{2c},

a sum of 8 distinct real powers of r (exponents 2, 3, c, c + 1, c + 2, c + 3, 2c, 2c + 1), with P(r) ~ (c − 1)r^c > 0
as r → 0+. A nonzero sum of k distinct real powers has at most k − 1 positive zeros counted with multiplicity
(divide by the lowest power, differentiate, apply Rolle's theorem, and induct). So P has at most 7 positive zeros.
The zero at r = 1 accounts for at least 3 (F′(1) = 0 and the factor (1 − r)²). Zeros in (0, 1) and in (1, ∞)
correspond with equal multiplicity, because F(r) = F(1/r) gives F′(1/r) = −r²F′(r). Hence P has at most 2 zeros in
(0, 1), counted with multiplicity. Since P > 0 near 0 and P < 0 near 1, the count is odd, so P changes sign exactly
once. Thus F increases and then decreases on (0, 1), with F(0+) = 0 = F(1), so F > 0 and E = (1 − r)F > 0. ∎ (Lemma
R4, hence Theorem R2.)

`numerics/multi/renyi_E_analytic_check.py` checks the identity for P (relative error 6·10⁻⁵¹), the formula for F
in A, F(r) = F(1/r), one sign change of P on a grid of (0, 1), E > 0 on that grid, and the distinctness of the eight
exponents.

*Cross-check (computer-assisted, not relied on).* An earlier version of the proof established E > 0 by interval
arithmetic (`numerics/multi/renyi_E_rigorous.py`, mpmath `iv` at 30 digits, output `out/renyi_E_rigorous.out`):
(a) E(1) = E′(1) = E″(1) = 0, which also follows from the expansion above; (b) E‴ < 0 on [0.98, 1] (63 boxes);
(c) E > 0 on [0.001, 0.98] (498,377 boxes); (d) for 0 < r ≤ 0.001, E ≥ (1 − 1/c)r^c − (3/2)r² > 0, using
(r − r^c)/(1 + r^c) ≤ r − r^c, log(1 + r) ≥ r − r²/2 and log(1 + r^c) ≤ r^c.

*Notes.* E(1 − e) ~ 0.00496 e³: E has a zero of order three at r = 1, matching the vanishing
of the second-order coefficient of Ω_γ at γ = 2 log 2. For γ > 2 log 2 the analogue of Lemma R4 fails near A = 0
(Δ_γ(A, 0) ~ (2 log 2 − γ)A/4), consistent with the threshold.

### Map to the Lean proof (Theorem R2)

The Lean statement (`FriedanMulti.TheoremR2` in `FriedanMulti/R2Main.lean`) takes probability vectors X⁽ʲ⁾ on
`Fin 2`, weights aⱼ ≥ 0 with Σⱼ aⱼ = 1, a real order g with 0 < g, g ≠ 1 and g ≤ 2 log 2, and K > 0, and states
K² H_g(Z) ≤ Σⱼ aⱼ H_g(X⁽ʲ⁾) with H_g(P) = log(Σᵢ Pᵢ^g)/(1 − g) (`FriedanMulti.renyi`, natural logarithm; real
powers, so 0^g = 0 inside H_g since g > 0, and 0⁰ = 1 in zᵢ = ∏ⱼ (X⁽ʲ⁾ᵢ)^{aⱼ} when aⱼ = 0). `scripts/CheckR2.lean` restates it with the two-point sums written out (`check_theoremR2`).

| Section | Lean declaration (`FriedanMulti/`) |
| --- | --- |
| §5.2 logits, h_γ, Δ_γ, Ω_γ; (i) | `hg`, `hg1`, `hg2`, `Dg`, `Omg`, `hg1_nonpos`, `hg_anti` (`R2Basic.lean`) |
| Lemma R3 (ρ nonincreasing; reduction to B = 0) | `rho_anti`, `Dg_nonneg_of` (`R2Basic.lean`) |
| Step 1 (Ω_γ monotone, absolute values) | `Omg_mono`, `Omg_abs` (`R2Basic.lean`) |
| Step 2 (descent, all m) | `merge_step`, `descent` (`R2Descent.lean`, stated for an abstract h satisfying (i) and (ii)) |
| f convex; k ≥ 0 | `ff2_nonneg`, `ff1_mono`, `kk_nonneg` (`R2Analytic.lean`) |
| Lemma R4, case γ < 1 and case 1 < γ ≤ c | `Dg_eq_W`, `Dg0_lt1`, `Dg0_gt1`, `Dg_nonneg` (`R2Delta.lean`) |
| E ≥ 0, which suffices (in the variable s = −log r; strict positivity is only in the paper proof) | `Gs_nonneg` (`R2G.lean`), from `S_N` (`R2E.lean`) |
| logit translation, zero weights, zero entries by perturbation | `FriedanR2.theoremR2 : FriedanMulti.TheoremR2` (`R2Main.lean`) |

*Where the Lean route differs.* The Lean proof needs only E ≥ 0, and it does not use the generalized Descartes rule. It writes
F = E/(1 − r) in s = −log r as `Gs`, with Gs′ = −K(s)·S(s), K(s) > 0 and

  S(s) = (c − 1) sinh(3s/2) + (c + 3) sinh(s/2) − 3 sinh((c − ½)s) − sinh((3/2 − c)s),

and the sum of powers P of the paper proof is P(r) = 2r^{c+3/2} S(−log r). S(0) = S′(0) = S″(0) = 0 and S⁗ ≥ 0 on [0, ∞), term by
term with the bounds 1.3862 < c < 1.3863, so S changes sign at most once, from − to + (`S_N`, by the mean value
theorem). With Gs → 0 as s → 0⁺ (this is where c = 2 log 2 enters) and as s → ∞, Gs ≥ 0 on (0, ∞). This route was
suggested by Fable 5.2. Zero entries are handled by the perturbation X ↦ (1 − e)X + e/2 and continuity as e → 0⁺.

### 5.3 Relation to a known additive bound

Balsubramani (arXiv:2606.25042, §2.3) studies the "Rényi pooling gap" Σⱼ aⱼH_q(X⁽ʲ⁾) − H_q(Z) of the normalized
geometric mixture Z, notes that it can take either sign, and writes (1 − q)Δ as a Hölder bracket plus q log K.
Rearranged, Hölder's inequality gives, for 0 < q < 1,

  Σⱼ aⱼ H_q(X⁽ʲ⁾) ≥ H_q(Z) − (q/(1 − q)) log(1/K),

and for q > 1 only an upper bound on the gap. This additive bound is not of our K² form, and the two are
incomparable: it is stronger near K = 1 when q/(1 − q) < 2H_q(Z), it tends to −∞ as K → 0, and it degenerates as
q → 1. It is the only lower bound on the Rényi pooling gap of several distributions that we found. Theorem M bounds the Shannon gap: Σⱼ aⱼH(X⁽ʲ⁾) − H(Z) ≥ −(1 − K²)H(Z).

### 5.4 Numerical observations (not proved)

- **n = 3, 4.** Global searches (`renyi_glob3.py`, output `out/renyi_glob3.out`) find no violation of (R_γ) for
  γ ≤ 1.386 and a violation at γ = 1.387, and, in a run that is not archived, the local threshold on 3 points was minimized at (0, ½, ½). So the
  threshold appears to be 2 log 2 for n = 3 and 4 as well. For n = 2 the global search (`renyi_glob2.py`) agrees
  with Theorem R2.
- **γ < 1, n ≥ 3.** No violation was found (global searches for n ≤ 4, the local condition for n ≤ 5, the dust
  family). Whether (R_γ) holds for 0 < γ < 1 and n ≥ 3 is **open**.
- **Local condition.** At X = Y = P, along the tilt family that keeps Z = P, D/(t²a(1 − a)) → D₂/2 + Var_P(s)H_γ(P)
  as t → 0, with D₂ = (γ/(1 − γ))[γVar_{P_γ}(s) − Var_P(s)] and P_γ the escort law P^γ/ΣP^γ (`renyi_loc2.py`). At
  the uniform law on n points this gives the threshold 2 log n (QUANTUM.md §6).
- **Index of the Rényi analogue of g.** S(x)² H_γ(softmax x) also has Hessian index ≤ 1 numerically
  (`index_renyi.py`, γ = 0.3, 0.7, 1.2; n ≤ 6). If that holds in general, the proof of §3 would extend any
  two-distribution Rényi result to all m.

## 6. Literature and novelty

Search on 27 November 2026, recorded so that it can be repeated: web search (22 queries); OpenAlex (8 queries,
including 88 "geometric mixture" hits screened); the arXiv API (abstracts); zbMATH Open (11 queries); Google and
Google Scholar (10 queries each, through the owner's browser). The papers cited below were read in full at the
cited places.

- **Theorem M (m ≥ 3): new as far as we searched.** It contains the two-distribution case, for which the only earlier proof
  at an interior weight that we found is fedja's a = ½ case (README), so no earlier proof can exist unless that
  case was also proved somewhere we missed. We found no
  statement of the m-distribution inequality, even as a conjecture.
- **The quantities are known.** K is the multi-distribution Hellinger transform (Chernoff–Matusita affinity), and
  −log K = min_R Σⱼ aⱼ D(R‖X⁽ʲ⁾), attained at R = Z (Balsubramani, arXiv:2606.25042, Thm 2.1 and eq. (4); the m = 2
  case is van Erven–Harremoës 2014, Thm 30). The gap Σⱼ aⱼH(X⁽ʲ⁾) − H(Z) is studied there, without a lower bound on this Shannon gap.
- **Index Lemma: new as far as we searched.** We found no statement about the Hessian signature of
  (Σ e^{xᵢ})² H(softmax x), or of a similar entropy-times-partition-function quantity.
- **The reduction technique is standard** (Harvey–Lawson 2009, see §3; also Bettiol–Kummer–Mendes 2024,
  Prop. 3.1, for the quadratic case: a quadratic whose Hessian has d negative eigenvalues attains its maximum over
  a compact convex set in a face of dimension ≤ d). g is not quasiconvex (numerically, Hess g is not positive
  semidefinite on ∇g^⊥ at about 25% of sampled points, `quasiconvex_check.py`), so the Index Lemma does not follow
  from the quasiconvexity criteria (Ferland 1981).
- **Rényi results: new as far as we searched.** We found no Rényi or Tsallis analogue of Friedan's inequality and no
  geometric-mixture entropy inequality with a sharp order threshold. The nearest results are Balsubramani's remark
  that the Rényi pooling gap has no fixed sign (a weaker statement, without the K² factor) and the additive Hölder
  bound of §5.3. Proposition R1 is elementary, and someone may have noticed it informally; we found no record.
- **Our searches found no publication citing MathOverflow 138395 or 138275** (web search and Google Scholar).

**Limitations.** We had no MathSciNet access, and Semantic Scholar was rate-limited. OpenAlex and the arXiv API
search abstracts only. A multi-point entropy bound could exist under statistical-mechanics phrasing ("Gibbs state of
a convex combination of Hamiltonians") or in the expert-aggregation literature; physics phrasings were tried in web
search only. The Index Lemma could exist as an unnamed computation. Pointers to earlier work are welcome.

**References** (DOIs checked on Crossref and arXiv IDs on the arXiv API, 27 November 2026; no retraction notices)

- A. Balsubramani, Information from coincidences, arXiv:2606.25042 (v1, 2026).
- R. G. Bettiol, M. Kummer, R. A. E. Mendes, Geography of pinched four-manifolds, *Comm. Anal. Geom.* 32(5) (2024)
  1255–1310, doi:10.4310/CAG.241120233719, arXiv:2106.02138.
- J. A. Ferland, Matrix-theoretic criteria for the quasiconvexity of twice continuously differentiable functions,
  *Linear Algebra Appl.* 38 (1981) 51–63, doi:10.1016/0024-3795(81)90007-0.
- F. R. Harvey, H. B. Lawson Jr., Dirichlet duality and the nonlinear Dirichlet problem, *Comm. Pure Appl. Math.*
  62(3) (2009) 396–443, doi:10.1002/cpa.20265.
- T. van Erven, P. Harremoës, Rényi divergence and Kullback–Leibler divergence, *IEEE Trans. Inf. Theory* 60(7)
  (2014) 3797–3820, doi:10.1109/TIT.2014.2320500.

## 7. Credits

- **Ours** (developed with AI assistance, Claude): the Index Lemma (Lemma 2, found through a numerical search for
  the Hessian index of g, `numerics/multi/index.py`, `index2.py`), Theorem M and its proof, its Lean formalization,
  the assembly of Theorem R2, and (v1.3.0) its Lean formalization.
- **Gemini 4 Neon** (brainstorming for this release): the elementary construction of Proposition R1, and the
  observation that Part III of the Shannon proof carries over to Rényi entropy on two points as soon as (ii) holds,
  which became the structure of Theorem R2.
- **Astra 6.2** (referee of the draft): the analytic proof that E > 0 in Lemma R4, which replaced the
  interval-arithmetic step, and the shortened small-r bound in the cross-check. As referee of v1.1 it also gave the
  case 2q = ½ of the Proposition R1 family (QUANTUM.md §6).
- **Fable 5.2:** the prediction that (R_γ) fails for every γ > 1 at large n (the dust family), the short n = 2
  proof of Remark 3, two referee passes on earlier drafts, and (v1.3.0) the sinh-sum route to E > 0 used in the
  Lean proof of Theorem R2.
- **Referees of the draft** (`reviews/multi-r1/`): Fable 5.2, Astra 6.2 and Gemini 4 Neon judged Theorem M, the
  Index Lemma and Proposition R1 correct. Two of them found a fixable gap in Theorem R2 (the interval-arithmetic
  step and the dropping of zero weights). Both were addressed: the zero-weight step is written out, and the interval
  step is replaced by Astra's analytic proof. These are AI referees, not human peer review.
  The reports cite the draft's numbering: its §5 is §5.1 and §5.4 here, its §6 is §5.2, and its Lemmas R1 and R2
  are Lemmas R3 and R4 here.

## 8. Numerical checks (`numerics/multi/`)

Python 3 with numpy, scipy, sympy and mpmath. Run a script from its folder as `python3 -I <script> [args]`
(`renyi_loc_lt1*.py` read `renyi_loc2.py` from the current folder). Outputs are in `numerics/multi/out/`. None of
these checks is part of a proof. The files not listed are dead ends kept for the record (`tangent.py`, `condC*.py`,
`Bconvex.py`, `psi_n2.py`).

| Script | Precision | What it checks | Result |
| --- | --- | --- | --- |
| `index_check.py` | 50 digits | Lemma 2: the Hessian formula against finite differences, the rewriting identity, homogeneity, Lemma 1 on random and targeted vectors | errors ≤ 3.1·10⁻²⁴; 0 violations of Lemma 1 (`out/index_check.txt`) |
| `index.py`, `index2.py` | float | Number of negative Hessian eigenvalues of g (700,000 points, n = 2–40) | never more than one |
| `thmM_random.py` | 40 digits | Theorem M on 20,000 random and structured configurations (m = 3–8, n = 2–8) | min D = 5.6·10⁻¹¹ > 0 (`out/thmM_random.txt`) |
| `multi_glob.py` | float, 60-digit recheck | Global search for Theorem M | no violation (`out/multi_glob.out`) |
| `envelope.py` | LP | Remark 2 | 3- and 4-point envelope supports |
| `quantum_m3.py` | float | Remark 5 (log-Euclidean, m = 3–5) | min D/(1 − K) = 0.1375 |
| `quantum_m.py <seed> <trials> <digits>` | 50 and 100 digits | Quantum Theorem M (QUANTUM.md §10.6): LE and product means, m = 3–5, n = 2–5 | no violation of the inequality; min deficit 1.7·10⁻⁷ (`out/quantum_m.out`, `out/quantum_m_dps100.out`) |
| `quasiconvex_check.py` | float | g is not quasiconvex (§6) | Hess g not PSD on ∇g^⊥ at ~25% of points |
| `renyi_n2.py` | 40 digits | (ii) on grids, ρ decreasing (Lemma R3), the Proposition R1 examples | as quoted (`out/renyi_n2.txt`) |
| `renyi_n2_lemmas.py` | 50 digits | Lemma R4: the identity (I1), convexity of f, k ≥ 0, the sign of W_r | (I1) error 8.8·10⁻³⁹ (`out/renyi_n2_lemmas.txt`) |
| `renyi_E_analytic_check.py` | 50 digits | Astra's proof that E > 0 (identity for P, F(r) = F(1/r), one sign change) | all asserts pass (`out/renyi_E_analytic_check.txt`) |
| `renyi_E_rigorous.py` | mpmath `iv`, 30 digits | The interval cross-check (a)–(d) | all asserts pass (`out/renyi_E_rigorous.out`) |
| `renyi_n2multi.py` | 40 digits | Theorem R2 for m = 3–6: D ≥ 0, the flip step, the descent | no violation (`out/renyi_n2multi.txt`) |
| `renyi_dust.py`, `renyi_nthr.py` | 60 digits | The dust family of §5.1; its threshold order | as quoted (`out/renyi_dust.txt`) |
| `renyi_glob2.py`, `renyi_glob3.py` | float, 60-digit recheck | Global searches for n = 2 and n = 3, 4 (§5.4) | `out/renyi_glob3.out` |
| `renyi_loc.py`, `renyi_loc2.py`, `renyi_loc_lt1*.py` | 40 digits | The local condition (§5.4) | `out/renyi_loc2.out` (only the n = 2 result is archived: the polish step then stopped with a root-bracketing error on a near-degenerate law, as the traceback shows; the n = 3 minimizer quoted in §5.4 comes from an unarchived run) |
| `index_renyi.py` | float | Hessian index of the Rényi analogue of g | ≤ 1 at every sampled point |
| `n2multi.py` | 40 digits | A third n = 2 proof route (descent at fixed Z) | 0 increases |
