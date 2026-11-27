# fable (255 s)

**Referee report on `proof-clean.md` (hand-checked only; nothing was run, and the scripts' outputs were not attached)**

Theorem M and its Index Lemma are correct as written, conditional on the m = 2 theorem. The Rényi counterexample for γ > 1 is correct, and the two-point Rényi theorem is fully proved by hand for γ < 1. For 1 < γ ≤ 2 log 2 it reduces correctly to one inequality, E > 0 on (0,1), whose computer-assisted part on [0.001, 1] I could not confirm and which is not Lean-ready.

## 1. Step-by-step check

### Section 1 (log coordinates)
- H(P(x)) = log S − T/S, so g = S² log S − S·T. Correct.
- The homogeneity g(x + c1) = e^{2c} g(x) and the translation of Theorem M into g(Σ a_j x_j) ≤ Σ a_j g(x_j) on M are correct.

### Section 2, Lemma 1 (at most one big atom)
Correct. I recomputed η(1/e) = 0.3679 and η(1 − 1/e) = 0.2899, so H > 0.57, against H < 1 − log 2 = 0.307.

A numerics-free proof that is easier in Lean:
- H ≥ log(1/P_max), so e^{H−1} ≥ 1/(e·P_max).
- A big atom i therefore has P_i·P_max > 1/e.
- If i is not the argmax, then P_i·P_max ≤ 1/4 < 1/e, a contradiction.
- So the only possible big atom is the argmax.

### Section 2, Lemma 2 (Hessian formula and index)
I recomputed everything:
- **Partials:** f_S, f_T, f_SS = 2 log S + 3, f_ST = −1, f_TT = 0 are right. At S = 1: T = −H, f_S = 1 + H, S_i = P_i, T_i = P_i(1 − lam_i), T_ii = P_i(2 − lam_i).
- **Diagonal:** (1 + H)P_i − P_i(2 − lam_i) = P_i(H + lam_i − 1) = P_i d_i. Correct.
- **Rank-two part:** 3PPᵀ − (Ptᵀ + tPᵀ) with t = P(1 − lam) equals PPᵀ + P(P lam)ᵀ + (P lam)Pᵀ. Correct.
- **Rewriting:** q = E[d y²] + 2c E[d y] + (3 − 2H)c², and E d = 2H − 1 gives 3 − 2H − E d = 4(1 − H). With v = y + c1, (Ev)² = 4c², so q = E[d v²] + (1 − H)(Ev)². Correct.
- **Sanity checks:** n = 1 gives q = −v² + v² = 0, matching g ≡ 0. Uniform n = 2 gives d = 2 log 2 − 1 > 0, so q is positive definite.
- **Sign of d_i:** d_i < 0 iff P_i > e^{H−1}, so Lemma 1 applies exactly.
- **Case A (all d_i ≥ 0):** q ≥ 0 on the hyperplane {Ev = 0}. Every 2-plane meets it nontrivially.
- **Case B (one d_i < 0, H < 1):** q ≥ 0 on {v_i = 0}. Same conclusion.

"Not negative definite on any 2-plane" is the form used later, so no eigenvalue language is needed. The homogeneity reduction Hess g(x + c1) = e^{2c} Hess g(x) is valid, and it matters because x(a) = Σ a_j x_j has S = K ≤ 1 and is generally not on M.

### Section 3 (no interior maximum; induction)
The argument is valid. Answering your specific questions:
- **Function and set:** phi(a) = g(Σ a_j x_j) − Σ a_j g(x_j), maximized over the compact simplex Δ_{k−1}, with x_j ∈ M fixed.
- **Smoothness:** the x_j are finite vectors, so phi is real-analytic on the whole affine plane. This is exactly why the positivity reduction is done first.
- **Second derivative:** along a + sb with Σ b_j = 0 it equals q_{x(a)}(Jb), because the second term of phi is affine.
- **The eps|a|² perturbation is necessary and correctly used.** Without it one only gets q(Jb) ≤ 0, which does not contradict index ≤ 1 (J may be non-injective, or q may vanish). With it, q(Jb) ≤ −2 eps|b|² < 0 for b ≠ 0, which forces J injective on V0 and q negative definite on a subspace of dimension k − 1 ≥ 2. That contradicts Lemma 2.
- **Final chain:** phi ≤ phi(a*) + eps|a*|² ≤ eps, using |a*|² ≤ 1. Correct.
- **Boundary faces:** a_j = 0 gives literally the phi of the remaining k − 1 points, so C(k−1) applies.
- **Case m = 2:** dim V0 = 1 and Lemma 2 says nothing there. It is correctly taken as the base case from the assumed theorem.
- **Well-foundedness:** C(k) is quantified over all k-tuples in M for fixed n and uses only C(k−1). The induction is sound.
- **Reductions:** dropping a_j = 0 (0⁰ = 1), K = 0, and the (1 − e)X + e·u continuity step with all remaining a_j > 0 are all fine.

### Remarks in Section 3
- **Remark 1:** correct; it is what the proof shows.
- **Remark 3:** I verified it. psi'(s) = t/(2 sinh t) in the logit t, and s decreases in t, so psi is convex. Also |w| ≤ t* follows from K ≤ 1, so the exponent b exists.
- **Remark 4 (quantum):** the Ky Fan direction is right, but it rests on Theorem Q in a file I was not given. Not verified.
- **Remark 2:** an LP observation, not a proof.

### Section 4 (sharpness)
Correct.

### Section 5 (Rényi, γ > 1)
- **Elementary counterexample:** correct. K = 1 − 2q, Z is uniform on N points, and H_γ(X) < (γ/(γ−1)) log(1/(2q)).
- **Numbers recomputed:** γ = 1.35 gives 4.885 < 5.181; γ = 1.2 gives 8.70 < 10.32.
- **Positive versions:** follow because H_γ is continuous on the closed simplex.
- **Dust family:** I recomputed one value (γ = 1.2, M = 1e8) and got D ≈ −0.0059, matching.
- **Local-coefficient "proof sketch":** unverified, and not needed.
- **Variational formula in item 4:** correct.

### Section 6 (two-point Rényi)
All reductions check out:
- **h_γ formula, (i), Ω_γ' identity:** Ω_γ' = 4cosh²(t/2)·Δ_γ(t, 0) is correct.
- **Step 1:** correct.
- **Step 2 (descent):** the derivative signs, L ≥ h_γ(A), and termination at all A_j = w are correct for all m.
- **Lemma R1:** correct.
- **W_r identity:** I rederived it by hand.
- **Convexity of f:** correct, including u − sig ≤ w/2 and 2u ≥ 2 log 2 > 1/(2e).
- **Case γ < 1:** fully analytic and correct. I rechecked W_r'(r) and k'(r) = 1 − 2r log(1 + 1/r).
- **Case 1 < γ ≤ c:** the concavity reduction to the single endpoint x = r^c, i.e. to γ = c, is correct.
- **Part (a):** provable by hand, with no sympy. E = ((c−1)/c)(1 + r)·Δ_c(A, 0) with A = −log r, and Δ_c(A, 0) = (log 2/2 − c/4)A + [c(c² + c − 3)/48]A³ + …. I confirmed the cubic coefficient (0.008898) and E(1 − e) ≈ 0.00496 e³.
- **Part (d):** I rederived the bound by hand; the margin is 0.2282.
- **Spot values:** E(0.5) ≈ 9.5e−4 and E(0.1) ≈ 3.1e−3, both positive.
- **Failure for γ > 2 log 2:** the expansion Ω_γ = 4 log 2 + (log 2 − γ/2)A² is correct.

### The interval-arithmetic script
The logic is sound and the coverage is complete: (0, 0.001] by hand, [0.001, 0.98] for E, and [0.98, 1] for E‴ plus the Taylor remainder.
- **Bisection:** uses hulls [a.a, m.b] and [m.a, b.b], so there are no gaps.
- **Constant c:** enters as an enclosing interval in both E and E‴. That is legitimate, since the exact vanishing at r = 1 is handled separately.
- **Box count:** 498377 is what I would expect. Naive evaluation needs width about E/L ≈ (1 − r)³/400, giving roughly 5e5 boxes.
- **Margins:** not delicate. The smallest E is about 4e−8 against 30-digit precision, and E‴(1) ≈ −0.030.

Caveats:
- **Directed rounding:** mpmath `iv` rounds outward, but it is not a certified library, and its exp/log are not proven correctly rounded. Given the margins this is a formality, but it is not a proof by your standard.
- **Sympy pipeline:** E‴ comes through `lambdify`. It relies on `exp(C*log(r))` not being rewritten to `r**C` (true for symbolic C, as far as I recall), and on integer interval powers.
- **Heuristic call:** `nsimplify` in (a) is a numerical guess; replace it with the hand argument above.
- **Hygiene:** `fE`, `f3` and `E3iv` are dead code. The comment on (d) says "2 r²" while the code uses 7/2. There is no assert or exit code.
- **Lean:** 5e5 boxes cannot be done without `native_decide`, which your axiom policy forbids. Lean needs a different proof of E > 0, for example a series or sign argument for Δ_c(A, 0) in A, or Taylor models that cut the box count by orders of magnitude.

## 2. Missing cases

- **Zero entries, a_j = 0, K = 0:** covered. In Lean, check that the statement's conventions match: `0 ^ 0 = 1` for `Real.rpow`, and Z = z/0 = 0 gives a right side of 0 automatically.
- **K = 1:** needs no separate treatment in Section 3 (phi = 0 when all x_j coincide).
- **Boundary weights:** handled by the induction.
- **"Threshold g*(n)" for n ≥ 3:** this presupposes that the valid set of γ is an interval, which is not shown. What is rigorous:
  - failure for every γ > 2 log 2 at each n ≥ 2 (pad with zeros);
  - failure for each γ > 1 at large n.

  The claims "g*(3) = g*(4) = 2 log 2" and validity for γ < 1 with n ≥ 3 are numerical only, as the text admits.

## 3. Verdicts

| Claim | Verdict |
|---|---|
| Lemma 1, Lemma 2 (Hessian formula, index ≤ 1) | CORRECT |
| Theorem M, all n and m (given m = 2) | CORRECT |
| Sharpness of K² | CORRECT |
| Remark 3 | CORRECT |
| Remark 4 (quantum) | Not verifiable from the supplied files |
| Rényi fails for every γ > 1 at suitable n | CORRECT (elementary counterexample; the local sketch is unverified and unnecessary) |
| R2 for 0 < γ < 1, all m | CORRECT, fully by hand |
| R2 fails for γ > 2 log 2 | CORRECT |
| R2 for 1 < γ ≤ 2 log 2 | FIXABLE GAP |

On the fixable gap: the mathematics reduces correctly to E > 0 on (0,1), and I believe it. Parts (a) and (d) are hand-provable. Parts (b) and (c) rest on an uncertified interval run. To fix it, archive the output, add asserts, and cross-check with Arb or a second implementation. For Lean, replace it with an analytic or Taylor-model proof.

## 4. Literature

- I do not know the m-distribution inequality, the index-≤-1 lemma for g, or the 2 log 2 Rényi threshold from the literature, and I cannot cite a source for them.
- The Section 3 mechanism is the textbook weak-maximum-principle proof (the eps|a|² perturbation), applied to a function whose Hessian has a nonnegative direction in every 2-plane. The method is standard; the application looks new to me.
- Ky Fan's eigenvalue majorization (Remark 4) and the Gibbs variational formula (Section 5, item 4) are standard.

