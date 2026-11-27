# Friedan's generalized entropy inequality: a proof for all weights

Ming-Chih Kao (Stanford University). 27 November 2026.

The proof and its Lean 4 formalization were developed with AI assistance (Claude). The argument for the two-point case
(Part III) adapts one proposed by Gemini 4 Neon. Automated AI referees checked the earlier paper proof (Fable,
Astra 6.2, Gemini 4 Neon) and this package (Astra 6.2, Gemini 4 Neon); these are not human peer review. The author is responsible for the content. The Theorem is checked by the Lean kernel
(`FriedanEntropy/Proof.lean`, theorem `OMA.S_mo_138395.main`), and the proof below is the one formalized there. §7 maps the sections of this note to the
Lean declarations. The note follows the formalized route. An earlier informal write-up, the "paper proof"
([`notes/paper-proof.md`](notes/paper-proof.md)), takes a slightly different route in places; the remarks headed
"Relation to the paper version" say where.

## 1. Statement

Let n ≥ 1, let X, Y be probability vectors on {1, …, n} and let 0 ≤ α ≤ 1. Put

  z_i = X_i^α Y_i^(1−α),  K = Σ_i z_i,  Z = z / K  (when K > 0),

and let H(P) = −Σ_i P_i log P_i be the Shannon entropy, with 0 log 0 = 0.

**Theorem.** If K > 0, then α H(X) + (1 − α) H(Y) ≥ K² H(Z).

This is the inequality asked about by Daniel Friedan on MathOverflow
([138395](https://mathoverflow.net/q/138395), "An Entropy Inequality (generalized)", 2013). It generalizes the case
α = 1/2, H(X) + H(Y) ≥ 2K² H(Z), asked by Eric Naslund
([MathOverflow 138275](https://mathoverflow.net/q/138275)) and proved there by fedja (answer 139166, 2013).

**Conventions.** They are those of the Left to Solve statement `mo-138395` (PR #1491 of
`GuillaumeBAUD-coder/open-math-agents`), which the Lean theorem proves verbatim:

- The logarithm is natural. Any base b > 1 gives an equivalent inequality, since both sides are linear in H
  and K does not involve the logarithm.
- X_i^α is the real power with 0^0 = 1 (Mathlib's `Real.rpow`). This matters only for α ∈ {0, 1}. There
  K = 1 and Z = Y (resp. Z = X), and the two sides are equal.
- K > 0 is a hypothesis, because the source says that Z is a probability vector. K = 0 happens only when
  0 < α < 1 and X, Y have disjoint supports. There Z is undefined, the product K² H(Z) has the natural value 0,
  and the inequality is trivial.
- Friedan also restates the inequality for commuting Hamiltonians (it is the same inequality with full
  supports), and asks whether it extends to non-commuting ones. This note does not treat that quantum question.
  [QUANTUM.md](QUANTUM.md) answers it (Theorem 2, machine-checked in `quantum-lean/` since v1.2.0), using the Theorem and Lemma C below. [MULTI.md](MULTI.md) extends the Theorem to m distributions (Theorem M, Lean-checked).

Write η(t) = −t log t (η(0) = 0), which is concave on [0, ∞). Recall η(xy) = x η(y) + y η(x).

## 2. The deficit without division

For nonnegative X, Y with K = Σ z_i > 0, the identity Σ_i z_i = K gives

  K² H(z/K) = K Σ_i η(z_i) + K² log K.

So the Theorem says that

  Φ(X, Y) := α Σ η(X_i) + (1 − α) Σ η(Y_i) − K Σ η(z_i) − K² log K ≥ 0.

From now on 0 < α < 1; the endpoint cases were settled in §1. Two facts are used throughout:

- z_i = 0 if and only if X_i = 0 or Y_i = 0.
- (Weighted AM–GM) z_i ≤ w_i := α X_i + (1 − α) Y_i. Summing gives K ≤ 1.

## 3. Part 0: reduction to positive vectors, then to "good" pairs

**Continuity.** For e ∈ (0, 1) put X^e = (1 − e) X + e/n and Y^e = (1 − e) Y + e/n. These are strictly positive
probability vectors, and X^e → X, Y^e → Y as e → 0⁺. Since t ↦ t^α and t ↦ t^(1−α) are continuous on
[0, ∞), K is continuous in e. Since K(X, Y) > 0, Φ is continuous at e = 0 (the term log K is continuous
there). So it suffices to prove Φ ≥ 0 for strictly positive pairs.

**Good pairs.** Call (X, Y) *good* if X, Y are probability vectors with X_i = 0 ⟺ Y_i = 0 for every i. Let
S = {i : X_i ≠ 0} be the common support. Strictly positive pairs are good. For a good pair z_i > 0 exactly on S,
so K > 0. We prove Φ ≥ 0 for all good pairs by strong induction on |S|.

- |S| = 1: X = Y is a point mass. Then z = X, K = 1 and Φ = 0. (More generally Φ(X, X) = 0.)
- |S| = 2: Part III (§6).
- |S| = 3: Part II (§5).
- |S| ≥ 4: Part I (§4).

**The descent family.** Parts I and II move along the family

  X(s)_i = X_i (1 + s u_i),  Y(s)_i = Y_i (1 + s u_i),

where u is supported on S, is not identically 0, and satisfies Σ X_i u_i = Σ Y_i u_i = 0. Such a u exists
whenever we pick k ≤ |S| coordinates of S and ask for k − 1 linear conditions: the k × k matrix of the
conditions, padded with a zero row, has determinant 0, so it has a nonzero kernel vector.

- X(s), Y(s) sum to 1 for every s. Because Σ X_i u_i = 0 and X_i > 0 on S, u takes both signs on S. So there are
  s₁, s₂ > 0 such that 1 + s u_i ≥ 0 for all i exactly when s ∈ [−s₂, s₁], and at each endpoint some coordinate
  of S is killed. For s in that interval the pair (X(s), Y(s)) is good. At the two endpoints its support is
  strictly smaller than S.
- Since (X_i v)^α (Y_i v)^(1−α) = z_i v for v ≥ 0, the geometric means scale the same way: z(s)_i =
  z_i (1 + s u_i) and K(s) = Σ z_i (1 + s u_i), which is affine in s.
- Let ψ(s) = Φ(X(s), Y(s)) on [−s₂, s₁]. If ψ is concave there, then
  Φ(X, Y) = ψ(0) ≥ min(ψ(−s₂), ψ(s₁)) ≥ 0, by the induction hypothesis at the endpoints.

So in Parts I and II it remains to choose u and show that ψ is concave.

## 4. Part I: four or more atoms (K constant)

Pick four coordinates of S and choose u supported on them with

  Σ X_i u_i = Σ Y_i u_i = Σ z_i u_i = 0

(three conditions, four unknowns). Then K(s) = K is constant. Write v_i = 1 + s u_i ≥ 0. By η(xy) = x η(y) + y η(x),

  Φ(X(s), Y(s)) = Σ_i [ c_i η(v_i) + v_i E_i ] − K² log K,

with constants

  c_i = α X_i + (1 − α) Y_i − K z_i,  E_i = α η(X_i) + (1 − α) η(Y_i) − K η(z_i).

Here c_i ≥ 0 because z_i ≤ w_i and K ≤ 1. Since η is concave and v_i is affine in s, ψ is concave.

*Relation to the paper version.* With W_i = Z_i v_i (i ∈ S) this is the concavity of the paper's function F(W) on
the polytope {W ≥ 0, Σ W = 1, Σ W X/Z = 1, Σ W Y/Z = 1} (sums over i ∈ S); the coefficient c_i here is Z_i times the paper's
c_i = α p_i + (1 − α) q_i − K². The Lean proof uses this
explicit descent, one line at a time, instead of extreme points of the polytope.

## 5. Part II: three atoms (K varies)

Let S = {1, 2, 3} (after relabelling). Choose u ≠ 0 supported on S with Σ X_i u_i = Σ Y_i u_i = 0. The
ratios X_i/Y_i (i ∈ S) stay fixed along the family, while K(s) is affine in s and may vary. We show ψ'' ≤ 0 on (−s₂, s₁). Since ψ is
continuous on [−s₂, s₁] (K(s) > 0 there), ψ is then concave.

**Second derivative.** Fix s in the open interval and write X′ = X(s), Y′ = Y(s), z′ = z(s), K = K(s),
w′ = α X′ + (1 − α) Y′, t_i = u_i/(1 + s u_i) and k = K′(s) = Σ z′_i t_i. For any P,
(d/ds) Σ η(P_i(1 + s u_i)) = −Σ P′_i t_i (log P′_i + 1) and (d²/ds²) Σ η(P_i(1 + s u_i)) = −Σ P′_i t_i². Also
(K² log K)″ = k² (2 log K + 3). Collecting terms,

  −ψ″(s) = Q := Σ_i (w′_i − K z′_i) t_i² − 2k Σ_i z′_i t_i l_i + k²,  where l_i = log(z′_i / K) ≤ 0.

The data satisfy 0 < z′_i ≤ w′_i, Σ w′_i = 1 and Σ w′_i t_i = α Σ X_i u_i + (1 − α) Σ Y_i u_i = 0.

**Lemma A (three-point quadratic form).** Let z_1, z_2, z_3 > 0, K = z_1 + z_2 + z_3, l_i = log(z_i/K), and
let w_i ≥ z_i, Σ w_i = 1, Σ w_i t_i = 0. Then Q = Σ (w_i − K z_i) t_i² − 2k Σ z_i t_i l_i + k² ≥ 0, with
k = Σ z_i t_i.

*Proof.* Put G = Σ (w_i − z_i) t_i², S₂ = Σ z_i t_i², S₁ = Σ z_i t_i l_i, P = Σ z_i l_i and R = Σ z_i l_i². Then
Q = G + (1 − K) S₂ − 2k S₁ + k², and the following identity is checked by expanding both sides:

  K(1 − K) Q = K [ (1 − K) G − k² ]
              + [ (1 − K)² (K S₂ − k²) − 2(1 − K) k (K S₁ − k P) + k² (K R − P²) ]
              + k² [ 1 − 2(1 − K) P − (K R − P²) ].

Each bracket is ≥ 0.

1. Σ (w_i − z_i) = 1 − K and Σ (w_i − z_i) t_i = −k (from Σ w_i t_i = 0). By Lagrange's identity,
   (1 − K) G − k² = Σ_{i<j} (w_i − z_i)(w_j − z_j)(t_i − t_j)² ≥ 0.
2. K times the second bracket equals Σ_i z_i [ (1 − K)(K t_i − k) − k (K l_i − P) ]² ≥ 0.
3. P ≤ 0 because every l_i ≤ 0. And K R − P² ≤ K² by Lemma B. So the third bracket is ≥ 1 − K² ≥ 0.

If K < 1, divide by K(1 − K) > 0. If K = 1, then bracket 1 says −k² ≥ 0, so k = 0 and Q = G ≥ 0. ∎

**Lemma B (pairwise varentropy bound).** For p, q > 0, 2pq (log p − log q)² ≤ (p + q)². Hence, for three
positive numbers z_i with sum K, K R − P² = Σ_{i<j} z_i z_j (log z_i − log z_j)² ≤ K².

*Proof.* Let L = log p − log q, so p = q e^L and (p + q)² = q² e^L (2 cosh(L/2))². From cosh x ≥ 1 + x²/2,
2 cosh(L/2) ≥ 2 + L²/4, and (2 + L²/4)² = 2L² + (2 − L²/4)² ≥ 2L². So (p + q)² ≥ 2 q² e^L L² = 2pq L². For
the second claim, the identity K R − P² = Σ_{i<j} z_i z_j (l_i − l_j)² is Lagrange's identity again, and
l_i − l_j = log z_i − log z_j. On three points,
Σ_{i<j} (z_i + z_j)²/2 = Σ z_i² + Σ_{i<j} z_i z_j = K² − Σ_{i<j} z_i z_j ≤ K². ∎

*Relation to the paper version.* With Z = z′/K, m = E_Z[t] = k/K, H = H(Z) = −P/K and the varentropy
V(Z) = Var_Z(log Z) = (K R − P²)/K², for 0 < K < 1 dropping the first two (nonnegative) brackets of the identity gives

  Q ≥ (K m² / (1 − K)) [ 1 + 2K(1 − K) H(Z) − K² V(Z) ],

which is Lemma 3 of the paper proof. Lemma B gives V(Z) ≤ 1 − Σ_{i<j} Z_i Z_j < 1 on three points. This replaces the
paper's Lagrange-multiplier proof of Lemma 4 (numerically, max V ≈ 0.7618 on three points). The pairwise inequality
holds for any two numbers, but the deduction of the uniform bound V ≤ 1 uses n = 3: on four points V can exceed 1,
e.g. Z = (17, 1, 1, 1)/20 has V = (51/400)(log 17)² ≈ 1.0235.

The Lean route also differs from the paper's Part II in two smaller ways. The fiber is parametrized
multiplicatively (as in §3), so no merging of equal ratios is needed. And the case K = 1 is handled by Lemma A
itself rather than excluded in advance.

## 6. Part III: two atoms

Let X = (x, 1 − x) and Y = (y, 1 − y) with 0 < x, y < 1. Use logits A = log(x/(1 − x)), B = log(y/(1 − y)), and set

  ℓ(t) = log(e^{t/2} + e^{−t/2}),  σ(t) = e^{t/2} / (e^{t/2} + e^{−t/2}),  h(t) = ℓ(t) − t (σ(t) − 1/2).

Then σ(A) = x, and h(t) = η(σ(t)) + η(1 − σ(t)) is the binary entropy of the law with logit t. Also ℓ′ = σ − 1/2,
σ′ = σ(1 − σ) and h′(t) = −t σ(1 − σ). So h and ℓ are even, and h is decreasing on [0, ∞). With w = αA + (1 − α)B,

  z = (e^{w/2}, e^{−w/2}) · exp(−α ℓ(A) − (1 − α) ℓ(B)),  K = exp(ℓ(w) − α ℓ(A) − (1 − α) ℓ(B)),  H(Z) = h(w).

So the Theorem for two atoms reads

  exp(2[ℓ(w) − α ℓ(A) − (1 − α) ℓ(B)]) h(w) ≤ α h(A) + (1 − α) h(B).   (★)

**Lemma C.** d(p) = p η(p) − (1 − p) η(1 − p) ≥ 0 on [1/2, 1].

*Proof.* d is concave on [1/2, 1]: d′(p) = 2[η(p) + η(1 − p)] − 1 and d″(p) = 2 log((1 − p)/p) ≤ 0. Also
d(1/2) = d(1) = 0. ∎

**Step 1 (reduction to A, B ≥ 0).** Let Ω(t) = e^{2ℓ(t)} h(t). Then Ω′(t) = e^{2ℓ(t)} Δ₀(t) with
Δ₀(t) = 2(σ(t) − 1/2) h(t) − t σ(t)(1 − σ(t)) = d(σ(t)), and σ(t) ≥ 1/2 for t ≥ 0. So Ω is even and nondecreasing
on [0, ∞) by Lemma C. The left side of (★) is exp(−2[αℓ(A) + (1 − α)ℓ(B)]) Ω(w). Since
|w| ≤ α|A| + (1 − α)|B|, replacing (A, B) by (|A|, |B|) does not decrease the left side, and it leaves the right
side unchanged (ℓ and h are even). So we may take A, B ≥ 0. The symmetry (A, B, α) ↔ (B, A, 1 − α) leaves (★)
unchanged, so we may also take A ≥ B ≥ 0.

**Step 2 (a monotone path).** Let A ≥ B ≥ 0 and δ = A − B. For u ∈ [0, 1] put A(u) = w + (1 − α) u δ and
B(u) = w − α u δ. Then α A(u) + (1 − α) B(u) = w, A(0) = B(0) = w, A(1) = A, B(1) = B, and
A(u) ≥ B(u) ≥ B ≥ 0. Let L(u) = α h(A(u)) + (1 − α) h(B(u)) and

  q(u) = L(u) · exp(−2[ℓ(w) − α ℓ(A(u)) − (1 − α) ℓ(B(u))]).

Then q(0) = h(w), and (★) is q(1) ≥ q(0). Differentiating,

  q′(u) = exp(⋯) · α(1 − α) δ · [ −A σ(A)(1 − σ(A)) + B σ(B)(1 − σ(B)) + 2 L (σ(A) − σ(B)) ],

with A = A(u), B = B(u). Write L = h(A) + (1 − α)(h(B) − h(A)). Since h(B) ≥ h(A) and σ(A) ≥ σ(B), the bracket is
at least Δ(A, B), where

  Δ(A, b) = −A σ(A)(1 − σ(A)) + b σ(b)(1 − σ(b)) + 2 h(A) (σ(A) − σ(b)).

**Lemma D.** Δ(A, B) ≥ 0 for A ≥ B ≥ 0.

*Proof.* ∂Δ/∂b = σ(b)(1 − σ(b)) · φ(b), where φ(b) = 1 − b(2σ(b) − 1) − 2h(A). Here b(2σ(b) − 1) is
nondecreasing on [0, ∞), so φ is nonincreasing there.
- If φ(B) ≥ 0, then φ ≥ 0 on [0, B], so Δ(A, ·) is nondecreasing there and Δ(A, B) ≥ Δ(A, 0) = Δ₀(A) ≥ 0
  (Lemma C).
- If φ(B) < 0, then φ < 0 on [B, A], so Δ(A, ·) is nonincreasing there and Δ(A, B) ≥ Δ(A, A) = 0. ∎

So q′ ≥ 0 on [0, 1], q(1) ≥ q(0), and (★) holds. This completes the induction and the proof. ∎

*Relation to the paper version.* Step 1 in the paper flips the sign of one logit; the Lean proof replaces both
logits by their absolute values at once, using |w| ≤ α|A| + (1 − α)|B|. Lemma C is proved by concavity of d
instead of a sign-change argument for d′. Lemma D uses the sign split above in place of the "at most one sign
change" argument.

## 7. Map to the Lean proof

| Note | Lean (`FriedanEntropy/Proof.lean`, namespace `Friedan`) |
| --- | --- |
| §2 deficit Φ, K² H(z/K) identity | `Phi`, `ent_div` |
| §1 endpoint cases α ∈ {0, 1} | `Friedan.main_proof` (first two cases) |
| §3 continuity | `phi_nonneg` |
| §3 good pairs, induction | `Good`, `good_nonneg`, `case1`, `case2` |
| §3 descent family, kernel vector | `scaled_good`, `descent`, `endpoint`, `kernel_exists`, `Phi_scale` |
| §4 Part I | `partI`, `partI_concave`, `Phi_expand` |
| §5 Part II, ψ″ | `partII`, `psi`, `psi1`, `psi2`, `hasDerivAt_psi`, `hasDerivAt_psi1`, `psi2_ident`, `psi2_nonpos` |
| §5 Lemma A | `Q3core`, `Q3` |
| §5 Lemma B | `two_pt`, `cosh_ge` |
| §6 Part III, (★) | `two_point`, `n2_logit` |
| §6 Lemma C, Ω monotone | `dd_concave`, `dd_nonneg`, `Δ0_eq`, `Om_mono` (Lean comment: "Lemma 5", the paper's numbering) |
| §6 Step 2, Lemma D | `path_ineq`, `Δ_nonneg` (Lean comment: "Lemma 6") |

## 8. Numerical checks

The `numerics/` folder holds the scripts used while the proof was developed (Python 3 with numpy, scipy and
mpmath). None of them is needed for the proof, which is checked by Lean.

- `replay.py`: end-to-end 50-digit replay of the reduction chain of the paper version (n = 4..7, 150 cases,
  0 failures).
- `checkQ.py`: the second-derivative formula of Part II against 50-digit finite differences (relative error
  ≈ 6e−18), the Lemma 3 lower bound, and maximal varentropy on 2, 3, 4, 5 and 10 points.
- `red3.py`: Part I in the polytope form, on 3000 random configurations. In 3 of them every vertex was skipped
  as ill-conditioned, which the script reports as an exception.
- `hess.py`, `fib3.py`, `fiber2c.py`: concavity along fixed-ratio fibers for n = 3..6. (Fiber concavity can fail for
  larger n: a numerical counterexample at n = 7 was found during development, which is why Part I reduces to three
  atoms first.)
- `part3.py`, `n2claims.py`, `n2.py`: Part III (Lemma D on a grid, Lemma C, monotonicity of Ω, the sign flip and
  the path monotonicity).
- `coord.py`, `coord2.py`: fedja's coordinatewise reduction for α = 1/2 fails numerically at every sampled interior
  weight in [0.05, 0.39] (hence also at 1 − α, by symmetry).
- `convex.py`, `convex2.py`: K² H(Z_α) is not convex in α.
- `exploration/`: superseded attempts (a Lagrange-multiplier relaxation and a one-dimensional reduction).

## 9. Literature

The case α = 1/2 is fedja's (MathOverflow answer 139166 to question 138275, 2013). Its
two-variable lemma was later reproved by Iosif Pinelis (MathOverflow, 2016) and River Li (MathOverflow, 2023). We
found no proof, counterexample or partial result for any α other than 1/2 (and the trivial α ∈ {0, 1}). The
search covered the MathOverflow and Math.SE threads with their comments, zbMATH Open, arXiv (abstracts), OpenAlex,
and Google / Google Scholar. fedja's coordinatewise route does not extend directly: it fails numerically at the
interior weights α ≠ 1/2 we sampled. The
README lists the limitations of this search.

For 0 < α < 1 and K > 0, the identity −log K = α D(Z‖X) + (1 − α) D(Z‖Y) (van Erven and Harremoës, IEEE Trans. Inform. Theory 60 (2014),
Theorem 30; doi:10.1109/TIT.2014.2320500) gives context but is not used in the proof.
