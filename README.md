# Friedan's generalized entropy inequality: classical, multi-distribution and quantum, with Lean 4 proofs

This repository has results on the inequality of [MathOverflow 138395](https://mathoverflow.net/q/138395)
(Daniel Friedan, 2013).

| Result | Statement | Status |
| --- | --- | --- |
| **Theorem 1** (classical) | α H(X) + (1 − α) H(Y) ≥ K² H(Z) for probability vectors, all n and α ∈ [0, 1] | **Machine-checked in Lean 4** ([NOTE.md](NOTE.md), `FriedanEntropy/Proof.lean`) |
| **Theorem M** (m distributions) | Σⱼ aⱼ H(X⁽ʲ⁾) ≥ K² H(Z) with zᵢ = ∏ⱼ (X⁽ʲ⁾ᵢ)^{aⱼ}, all n and m | **Machine-checked in Lean 4** ([MULTI.md](MULTI.md), `FriedanMulti/`) |
| **Theorem 2** (quantum, non-commuting) | the same with density matrices, for five non-commutative geometric means, including Friedan's own exp(a log ρ + (1 − a) log σ) | **Machine-checked in Lean 4** for all five means ([QUANTUM.md](QUANTUM.md), [`quantum-lean/`](quantum-lean/README.md)) |
| **Quantum Theorem M** (m density matrices) | Σⱼ aⱼ S(ρⱼ) ≥ K² S(M/K) for m faithful states, for the log-Euclidean mean exp(Σⱼ aⱼ log ρⱼ) (Friedan's form with m Hamiltonians), the multivariate product means and the weighted Karcher mean | **Machine-checked in Lean 4** for the log-Euclidean and product means; **paper proof** for the Karcher mean ([QUANTUM.md](QUANTUM.md) §10) |
| **Rényi analogue** | fails for every order γ > 1 in high dimension (Proposition R1); on two points it holds exactly for 0 < γ ≤ 2 log 2 (Theorem R2) | Theorem R2 (0 < γ < 1 and 1 < γ ≤ 2 log 2, all m) **machine-checked in Lean 4**; Proposition R1 and the failure above 2 log 2 are paper proofs ([MULTI.md](MULTI.md) §5) |

Theorem 2 answers Friedan's quantum question affirmatively: the inequality holds without the assumption that the
Hamiltonians H₀ and H₁ commute. The Lean theorem `FriedanQ.friedan_question_check` restates the question as written
on MathOverflow and proves it.

**What is machine-checked and what is not.**
- Lean-checked: Theorem 1; Theorem M; Theorem R2 (two-point Rényi, 0 < γ < 1 and 1 < γ ≤ 2 log 2, all m);
  Theorem 2 (m = 2) for the log-Euclidean, Petz, sandwiched, α-z (every z > 0) and Kubo–Ando means for faithful
  states, and the α-z family (Petz and sandwiched included) for all positive semidefinite states; quantum
  Theorem M (m faithful states) for the log-Euclidean mean, Friedan's Hamiltonian form with m Hamiltonians, and the
  multivariate product means (any z > 0), with the spectral Theorem QM checked in vector form for positive output
  spectra.
- Paper proofs only: Proposition R1 and the two-point failure above 2 log 2; Corollary B of QUANTUM.md for the
  log-Euclidean and Kubo–Ando means on non-faithful states; the Karcher-mean corollary of quantum Theorem M
  (QUANTUM.md §10, from a published log-majorization of Hiai and Lim) and the further means of QUANTUM.md §10.3;
  and all remarks and side findings (QUANTUM.md §§5–6 and §10.4, MULTI.md §4 and §5.4).
- The two Lean projects use different toolchains: the root project (Theorems 1, M and R2) Lean v4.33.1 with the
  Mathlib of the Left to Solve CI, and `quantum-lean/` (Theorem 2 and quantum Theorem M) Lean v4.36.0 with
  Mathlib v4.36.0 and physlib.

## Theorem 1 (classical; Lean-checked)

Let X, Y be probability vectors on {1, …, n} and 0 ≤ α ≤ 1. Put z_i = X_i^α Y_i^(1−α), K = Σ_i z_i and
Z = z/K, and let H be the Shannon entropy (natural logarithm, 0 log 0 = 0). If K > 0, then

    α H(X) + (1 − α) H(Y) ≥ K² H(Z).

This is the inequality asked about by Daniel Friedan on [MathOverflow 138395](https://mathoverflow.net/q/138395)
(2013), "supported by a modest amount of numerical experimentation". The case α = 1/2,
H(X) + H(Y) ≥ 2K² H(Z), is [MathOverflow 138275](https://mathoverflow.net/q/138275) (Eric Naslund, 2013), proved
there by fedja. We prove the inequality for every n and every α ∈ [0, 1], and the proof is machine-checked in Lean 4.

Conventions: real powers use 0^0 = 1, which matters only for α ∈ {0, 1}, where both sides are equal. K > 0 is
assumed because the question says that Z is a probability vector. K = 0 happens only for disjoint supports, where
the product K² H(Z) has the natural value 0. Friedan's follow-up question for non-commuting Hamiltonians is
Theorem 2 below.

## Proof sketch (Theorem 1)

The full proof is in [NOTE.md](NOTE.md).

1. **Deficit.** With η(t) = −t log t, the inequality reads Φ := α Σ η(X_i) + (1 − α) Σ η(Y_i) − K Σ η(z_i) − K² log K ≥ 0.
2. **Part 0.** For 0 < α < 1, continuity reduces to strictly positive X, Y. We then use strong induction on the
   size of the common support. The descent moves along X_i(1 + s u_i), Y_i(1 + s u_i), with u in the kernel of a
   few linear constraints, to the two endpoints where a coordinate vanishes. It suffices that Φ is concave along
   the segment.
3. **Part I (≥ 4 atoms).** One more constraint keeps K fixed. Φ is then a nonnegative combination of η(1 + s u_i)
   plus an affine function, so it is concave.
4. **Part II (3 atoms).** −Φ″ is a quadratic form that is ≥ 0 by an explicit sum-of-squares identity. The identity
   needs the varentropy bound Var_Z(log Z) ≤ 1 on three points (in fact < 1). That bound follows from the pairwise inequality
   2pq(log p − log q)² ≤ (p + q)².
5. **Part III (2 atoms).** In logit coordinates the claim is one-variable calculus. First, the map
   t ↦ 4cosh²(t/2)·h(t) is nondecreasing in |t|, where h(t) is the binary entropy at logit t. This reduces to
   logits of equal sign. Then a path that keeps Z fixed is monotone.

The argument for Part III adapts one proposed by Gemini 4 Neon. Our earlier informal write-up is
[notes/paper-proof.md](notes/paper-proof.md). NOTE.md says where the formalized route differs from it: the descent
along X(1 + su), Y(1 + su) in place of a polytope and a fiber, and the pairwise varentropy bound in place of a
Lagrange-multiplier maximization.

## Lean formalization (Theorem 1)

`FriedanEntropy/Proof.lean` (about 1,400 lines) proves `OMA.S_mo_138395.main : OMA.S_mo_138395.MainStatement`.
It uses only Mathlib and contains no `sorry`, no `native_decide` and no added axioms:

    $ lake env lean scripts/Check.lean
    'OMA.S_mo_138395.main' depends on axioms: [propext, Classical.choice, Quot.sound]
    'friedan_check' depends on axioms: [propext, Classical.choice, Quot.sound]

**The statement is that of Left to Solve.** `FriedanEntropy/Statement.lean` is the Left to Solve statement
`mo-138395` (the formalization of MathOverflow 138395 submitted as PR #1491 to
[open-math-agents](https://github.com/GuillaumeBAUD-coder/open-math-agents)). A byte-identical copy is in
`lefttosolve/mo-138395.statement.lean`. The only change turns the `sorry`-stubbed theorem into a definition:

```diff
-theorem main :
+/-- The statement of `main` in Left to Solve `mo-138395`, verbatim, as a proposition. -/
+def MainStatement : Prop :=
     ∀ (n : ℕ) (X Y : Fin n → ℝ), …
-          α * entropy X + (1 - α) * entropy Y := by
-  sorry
+          α * entropy X + (1 - α) * entropy Y
```

- `entropy P = ∑ i, Real.negMulLog (P i)`. Probability vectors are written out as nonnegative entries summing to 1.
  Powers are `Real.rpow`.
- `scripts/Check.lean` restates the theorem twice. One copy is verbatim from the Left to Solve file. The other is
  written from the MathOverflow text, with H(P) = −Σ P_i log P_i spelled out. Both are closed by
  `OMA.S_mo_138395.main`.
- The module docstring of `Statement.lean` is kept verbatim from PR #1491. It was written before this proof, so
  its closing "Status" paragraph ("No proof or counterexample for general α is known to us") is historical.
- `lefttosolve/mo-138395.proof.lean` is the single-file Left to Solve submission. It shares the proof body with
  `FriedanEntropy/Proof.lean`. Only two lines differ: the first import (`import OMAStatements.S_mo_138395`) and the
  final wrapper (`theorem OMA.solution : type_of% @OMA.S_mo_138395.main := Friedan.main_proof`).
- We ran the Left to Solve checker (`tools/check.sh` of open-math-agents) locally on Lean v4.33.1 / Mathlib
  `0df444a`, against upstream main `e5ff8eb` with the statement of PR #1491 (head `f713b08`) added. It accepts this
  file, and the only axioms are propext, Classical.choice and Quot.sound. This was a local run, not the hosted CI.
  As of 27 November 2026 the statement PR #1491 is still open, so the proof has not been submitted.

### Build

Requirements: [elan](https://github.com/leanprover/elan) (it installs `leanprover/lean4:v4.33.1` from
`lean-toolchain`) and git. The prebuilt Mathlib and its dependencies need several GB of disk; they take 7.5 GB in
our environment. Mathlib is pinned at commit
`0df444a360eaa60ab8c11dca51a86af692955474`, the commit used by the Left to Solve CI (`lake-manifest.json` pins all
dependencies).

    lake exe cache get          # download the prebuilt Mathlib
    lake build                  # builds FriedanEntropy and FriedanMulti (Theorems M and R2)
    lake env lean scripts/Check.lean
    lake env lean scripts/CheckMulti.lean
    lake env lean scripts/CheckR2.lean

**Palomar.** Registering these proofs with Palomar, a registry of Lean formalizations, would need a port of the
complete root project (Theorems 1, M and R2; `quantum-lean/` already contains a v4.36 port of Theorems 1 and M,
but not of R2) to a newer Lean: when we checked on 27 November 2026, its minimum supported version
was v4.35.0-rc2. That port is future work.

## Theorem M (m distributions; Lean-checked)

Full statement and proof: [MULTI.md](MULTI.md). Let X⁽¹⁾, …, X⁽ᵐ⁾ be probability vectors on {1, …, n} and
a₁, …, a_m ≥ 0 with Σ aⱼ = 1. Put zᵢ = ∏ⱼ (X⁽ʲ⁾ᵢ)^{aⱼ}, K = Σ zᵢ and Z = z/K. If K > 0, then

    Σⱼ aⱼ H(X⁽ʲ⁾) ≥ K² H(Z).

For m = 2 this is Theorem 1. **Proof idea.** In log coordinates the claim is Jensen's inequality on the
simplex for g(x) = (Σ e^{xᵢ})² H(softmax x), restricted to log-probability vectors. The new ingredient is an
**Index Lemma**: the Hessian of g has at most one negative eigenvalue at every point (q = E[d v²] + (1 − H)(Ev)²
after a change of variables, and at most one dᵢ is negative). So on every face of dimension ≥ 2 of the weight
simplex, the maximum of the gap φ(a) = g(Σ aⱼxⱼ) − Σ aⱼ g(xⱼ) is attained on the relative boundary of the face
(the proof perturbs φ by ε|a|², which has no interior maximum, and lets ε → 0). This is the standard maximum
principle for such functions (Harvey–Lawson 2009), which we cite and do not claim. Induction on the number of weights reduces
Theorem M to the edges, which is Theorem 1.

**Lean.** `FriedanMulti/` (about 730 lines; Lean v4.33.1, Mathlib `0df444a`, in the root project) proves
`FriedanMulti.theoremM : FriedanMulti.TheoremM`, using `Friedan.main_proof` for the edges.
`scripts/CheckMulti.lean` restates the theorem with raw `Real.negMulLog` sums (`check_theoremM`) and derives the
Left to Solve statement `mo-138395` from it (`check_m2`):

    $ lake env lean scripts/CheckMulti.lean
    'check_theoremM' depends on axioms: [propext, Classical.choice, Quot.sound]
    'check_m2' depends on axioms: [propext, Classical.choice, Quot.sound]
    'FriedanMulti.theoremM' depends on axioms: [propext, Classical.choice, Quot.sound]

## Theorem 2 (quantum; Lean-checked)

Full statement and the paper proof: [QUANTUM.md](QUANTUM.md). Lean: [`quantum-lean/`](quantum-lean/README.md),
added in v1.2.0 (Theorem 2 was a paper proof in v1.1.0).

Let ρ, σ be faithful density matrices on ℂⁿ, 0 ≤ a ≤ 1, M a weighted geometric mean of ρ (weight a) and σ
(weight 1 − a), K = tr M, and S the von Neumann entropy. Then

    a S(ρ) + (1 − a) S(σ) ≥ K² S(M/K)

for each of five means: log-Euclidean exp(a log ρ + (1 − a) log σ), Petz ρ^{a/2} σ^{1−a} ρ^{a/2}, sandwiched
(σ^{(1−a)/2a} ρ σ^{(1−a)/2a})^a (0 < a ≤ 1), α-z (ρ^{a/2z} σ^{(1−a)/z} ρ^{a/2z})^z for any z > 0, and Kubo–Ando
σ #_a ρ. With ρ = e^{−H₁}/Z(H₁) and σ = e^{−H₀}/Z(H₀), the log-Euclidean case is exactly Friedan's question,
(1 − α) S(H₀) + α S(H₁) ≥ K² S(H_α), so the answer is yes for all Hermitian H₀, H₁. QUANTUM.md also extends the
inequality to non-faithful states by regularization (Corollary B).

**Proof idea.**
1. The eigenvalues of each mean are weakly log-majorized by c_i = p_i^a q_i^{1−a}, where p and q are the sorted
   spectra (Ky Fan, Horn, Ando–Hiai).
2. The key lemma (we found no earlier statement of it): g(x) = (Σ e^{x_i})² H(softmax x) is increasing and
   Schur-convex on ℝⁿ. Its two-point case is Lemma C of NOTE.md. So the right side is at most its value at the
   commuting pair with aligned eigenbases.
3. Theorem 1 at that pair finishes the proof.

As a byproduct, the aligned commuting configuration is the worst case for fixed spectra.

**Lean.** `quantum-lean/` is a separate Lake project (Lean v4.36.0, Mathlib `fc4f59e577`, physlib `edc607c`). It
proves `friedan_LE`, `friedan_hamiltonian`, `friedan_alphaZ` (any z > 0), `friedan_petz`, `friedan_sandwiched`,
`friedan_KA` and `friedan_alphaZ_psd` (α-z for positive semidefinite states). `FriedanQ/Check.lean` restates
three of them from scratch with S(A) = −tr(A log A) written out: Friedan's question exactly as posed on
MathOverflow (`friedan_question_check`), the α-z family for positive semidefinite states (`alphaZ_psd_check`),
and Kubo–Ando (`kuboAndo_check`):

    $ cd quantum-lean && lake exe cache get && lake build
    'FriedanQ.friedan_question_check' depends on axioms: [propext, Classical.choice, Quot.sound]
    'FriedanQ.alphaZ_psd_check' depends on axioms: [propext, Classical.choice, Quot.sound]
    'FriedanQ.kuboAndo_check' depends on axioms: [propext, Classical.choice, Quot.sound]

The project reuses physlib (Apache-2.0) as a Lake dependency and vendors atlas-lean's Ky Fan theorem
(facebookresearch/atlas-lean, Apache-2.0) in `FriedanQ/Vendor/KyFan.lean`, with its copyright header, a list of
our changes and a verbatim copy of its LICENSE (`FriedanQ/Vendor/LICENSE-atlas-lean`). **The atlas-lean LICENSE
begins with the notice "Codebase is not intended for use to train, fine-tune, distill, evaluate, or otherwise
develop ML models".** Details are in `quantum-lean/README.md`.

## Quantum Theorem M (m density matrices; v1.3.0)

Full statement and proof: [QUANTUM.md](QUANTUM.md) §10. Let ρ₁, …, ρ_m be faithful density matrices on ℂⁿ with
sorted spectra p⁽ʲ⁾, a₁, …, a_m ≥ 0 with Σ aⱼ = 1, and c_i = ∏ⱼ (p⁽ʲ⁾_i)^{aⱼ}. **Theorem QM:** if M ≥ 0 has
eigenvalues weakly log-majorized by c and K = tr M > 0, then Σⱼ aⱼ S(ρⱼ) ≥ K² S(M/K). This holds for

- the log-Euclidean mean exp(Σⱼ aⱼ log ρⱼ), equivalently Friedan's form with m Hamiltonians,
  Σⱼ aⱼ S(Hⱼ) ≥ K² S(Σⱼ aⱼHⱼ) with K = Z(Σⱼ aⱼHⱼ)/∏ⱼ Z(Hⱼ)^{aⱼ} (Lean-checked);
- the multivariate product means (X*X)^z, X = ρ₁^{a₁/2z} ⋯ ρ_m^{a_m/2z}, any ordering, any z > 0 (Lean-checked);
- the weighted Karcher (Riemannian) mean, because its eigenvalues are log-majorized by c (Hiai–Lim, *Linear Algebra
  Appl.* 553 (2018), Theorem 4.1; also Hiai 2024, Theorem 5.1). This corollary is a paper proof that cites
  that result; it is not machine-checked. The same applies to the further means of QUANTUM.md §10.3.

**Proof idea.** The weak log-majorization for the log-Euclidean and product means is in print (Ky Fan for m
summands, MOA 6.A.6; Horn for m factors, MOA 9.H.1.b). Steps 2–4 of Theorem 2 do not depend on m and bound
K² S(M/K) by its value at the aligned commuting configuration, and the classical Theorem M finishes the proof.

**Lean.** Library `FriedanQM` in `quantum-lean/` proves `friedan_LE_multi`, `friedan_hamiltonian_multi` and
`friedan_product_multi`; it uses a port of `FriedanMulti/` (Theorem M) to Lean v4.36. `FriedanQM/Check.lean`
restates them with S, Z and the means written out (`hamiltonians_check`, `logEuclidean_check`, `product_check`,
and `product3_check` for three states written out); all depend only on propext, Classical.choice and Quot.sound.

## Rényi analogue (Theorem R2 Lean-checked)

Details: [MULTI.md](MULTI.md) §5. Replace H by the Rényi entropy H_γ on both sides, with the same K and Z.
- **Proposition R1.** For every γ > 1 the analogue fails in high dimension, by an elementary construction
  (a = ½, X = (2q, 0, w, …, w), Y = (0, 2q, w, …, w): K² H_γ(Z) = (1 − 2q)² log N grows without bound while
  H_γ(X) = H_γ(Y) stays bounded).
- **Theorem R2.** On two points the analogue holds for every 0 < γ ≤ 2 log 2 ≈ 1.386 and any number of
  distributions, and fails for every γ > 2 log 2. The proof follows Part III of Theorem 1 and reduces to the
  one-variable inequality E(r) > 0, proved analytically by counting the zeros of a sum of eight real powers.
  **Lean (v1.3.0):** `FriedanR2.theoremR2` (`FriedanMulti/R2*.lean`, root project) proves the positive part for
  0 < γ < 1 and 1 < γ ≤ 2 log 2 and every m; there E ≥ 0 (which suffices) is proved through a sinh sum S with
  S⁗ ≥ 0 (a route suggested by Fable 5.2) instead of the zero count. `scripts/CheckR2.lean` restates the theorem with the
  two-point sums written out. Proposition R1 and the failure above 2 log 2 remain paper proofs.

      $ lake env lean scripts/CheckR2.lean
      'check_theoremR2' depends on axioms: [propext, Classical.choice, Quot.sound]
      'FriedanR2.theoremR2' depends on axioms: [propext, Classical.choice, Quot.sound]
- For γ < 1 and n ≥ 3 the question is open (no violation found).
- A different, additive lower bound for 0 < γ < 1 follows from Hölder's inequality (Balsubramani,
  arXiv:2606.25042, §2.3); it is incomparable with the K² form (MULTI.md §5.3).

The other side findings of v1.1.0 (Tsallis counterexamples, the two-point failure above 2 log 2) are in
QUANTUM.md §6.

## Files

| Path | Content |
| --- | --- |
| `FriedanEntropy/Statement.lean` | Theorem 1: the statement (Left to Solve `mo-138395`, as a `def`) |
| `FriedanEntropy/Proof.lean` | Theorem 1: the proof |
| `FriedanMulti/` | Theorem M: statement (`Statement.lean`) and proof (`Calc.lean`, `Induction.lean`, `Main.lean`); Theorem R2 (`R2Basic.lean` … `R2Main.lean`, aggregated by `R2.lean`) |
| `scripts/Check.lean`, `scripts/CheckMulti.lean`, `scripts/CheckR2.lean` | Independent restatements and `#print axioms` (Theorems 1, M and R2) |
| `quantum-lean/` | Theorem 2 (`FriedanQ/`) and quantum Theorem M (`FriedanQM/`, with the port `FriedanMulti/` of Theorem M): a separate Lake project (Lean v4.36.0), with its own README, the Check files, the vendored atlas-lean file and the licence copies |
| `lefttosolve/` | The Left to Solve statement (byte-identical to PR #1491) and the single-file submission |
| `NOTE.md` | The mathematical write-up of the formalized proof (Theorem 1) |
| `MULTI.md` | Theorem M (paper proof and map to Lean) and the Rényi results (Theorem R2 with its map to Lean; Proposition R1) |
| `QUANTUM.md` | Theorem 2 (quantum case): statement, paper proof, remarks, literature, and the map to the Lean proof (§9); quantum Theorem M for m states (§10) |
| `notes/paper-proof.md` | The earlier informal proof of Theorem 1 |
| `numerics/` | Python scripts (numpy, scipy, mpmath) used during development. They are not needed for the proofs. See NOTE.md §8 |
| `numerics/quantum/`, `numerics/multi/` | Numerical checks for Theorem 2, Theorem M, quantum Theorem M, the Rényi results and the side findings, with outputs in `out/` (QUANTUM.md §8 and §10.6, MULTI.md §8) |
| `reviews/` | The pre-publication referee reports (Astra 6.2, Gemini 4 Neon) and their briefs: v1.0 at the top level, `reviews/v1.1/`, `reviews/v1.2/`, `reviews/v1.3/`; `reviews/multi-r1/` and `reviews/qm-r1/` hold the three referee reports on the drafts of MULTI.md and of QUANTUM.md §10 |
| `REVIEW-RESPONSES.md` | How each review finding was fixed or answered (v1.0 to v1.3) |
| `CHANGELOG.md` | Release history |

## Literature and novelty

### Theorem 1 (classical)

- **α = 1/2 is known.** fedja (F. Nazarov) proved it in the accepted answer
  ([139166](https://mathoverflow.net/a/139166)) to MathOverflow 138275 (2013). His proof reduces to a two-variable
  lemma, which Iosif Pinelis (2016) and River Li (2023) later reproved on MathOverflow. The question goes back to
  Math.SE 41340 (2011), in a product form.
- **General α: we found no earlier proof, counterexample or partial result.** MathOverflow 138395 has two answers.
  Neither is a proof. fedja's coordinatewise reduction does not extend directly. At interior weights α ≠ 1/2 its
  one-coordinate inequality can fail: numerically it fails at every weight we sampled in [0.05, 0.39], and by the
  X ↔ Y symmetry at 1 − α too (`numerics/coord.py`, `numerics/coord2.py`; e.g. α = 0.08, deficit ≈ −6.7·10⁻⁵).
  These are numerical findings, not a proof that it fails for every α.
- **Sources searched (26 November 2026):** the MathOverflow and Math.SE threads with all answers and comments;
  zbMATH Open; the arXiv API (abstracts); OpenAlex; Google and Google Scholar; the AoPS thread on fedja's lemma.
  We read van Erven–Harremoës (2014) on Rényi divergence, and Carlen's notes on trace inequalities (2010), which an
  answer to 138395 pointed to.
- **Limitations of the search:**
  - We had no MathSciNet access, and Semantic Scholar's full-text search was unavailable.
  - arXiv was searched by abstract only. A paper proving the inequality as an unnamed lemma could have been missed.
  - Olympiad forums were checked only through AoPS and web search.
  - A publication in a different normalization (e.g. partition functions, or cross-entropies) might escape keyword
    search.

So we claim only this. Besides the trivial endpoints α ∈ {0, 1}, the case α = 1/2 was proved before (by fedja), and
we found no earlier proof for any other interior weight in the sources searched through 26 November 2026. Pointers
to earlier work are welcome.

### Theorem 2 (quantum)

Details are in QUANTUM.md §7.
- We found no proof, counterexample or partial result for the non-commuting inequality, for any of the five means
  and any interior weight (not even a = 1/2).
- We also found no statement that K² S(M/K) is monotone under weak log-majorization.
- MathOverflow 138395 itself has no answer to the quantum question, and it is the only occurrence of the question
  that we found.
- The ingredients of step 1 of the proof idea are classical. What is new, as far as we searched, is the
  Schur-convexity lemma and the reduction to the classical theorem.
- Search on 27 November 2026: OpenAlex citation graphs of Ando–Hiai (1994), Audenaert–Datta (2015) and Hiai–Petz
  (1993), 494 works; zbMATH Open; the arXiv API; MathOverflow and Math.SE; web search; Google and Google Scholar.
- The same limitations apply as for Theorem 1. In addition, OpenAlex citers were screened by title, physics
  phrasings were tried in web search only, and a matching lemma could exist under another name, for example in
  statistical mechanics (QUANTUM.md §7).

So we claim only that the result is new as far as we searched.

### Quantum Theorem M (m states)

Details are in QUANTUM.md §10.7. **The entropy bounds for m ≥ 3 are novel as far as we searched** (27 November
2026): we found no earlier upper bound K² S(M/K) ≤ Σⱼ aⱼ S(ρⱼ), or any other upper bound by Σⱼ aⱼ S(ρⱼ), for the
entropy of a normalized non-arithmetic mean M/tr M of several density matrices. The weak
log-majorizations used in Step 1 are in print and credited (Ky Fan and Horn for m terms, MOA 6.A.6 and 9.H.1.b;
Hiai–Lim 2018, Theorem 4.1, for the log-Euclidean and Karcher means), and so are those for the further means of
§10.3 (Jeong–Kim 2023, Bhatia–Grover 2012). The new content is the same as for Theorem 2 (Steps 2–4) together with
the classical Theorem M. The limitations are those of Theorem 2; in addition, the published versions of Hiai–Lim 2018,
Hiai 2024, Jeong–Kim 2023 and Bhatia–Grover 2012 were not seen (we read the arXiv versions).

### Theorem M and the Rényi results

Details are in MULTI.md §6 (search of 27 November 2026: web search, OpenAlex, the arXiv API, zbMATH Open, Google
and Google Scholar).
- **Theorem M (m ≥ 3): new as far as we searched.** It contains Theorem 1, for which the only earlier proof at an
  interior weight that we found was fedja's α = ½ case, and we found no statement of the m-distribution inequality, even as a conjecture.
- **Index Lemma: new as far as we searched.** We found no statement about the Hessian signature of
  (Σ e^{xᵢ})² H(softmax x).
- **The reduction technique is standard, and we do not claim it:** a function whose Hessian has a nonnegative
  eigenvalue on every 2-plane attains its maximum over a face of dimension ≥ 2 on the face's relative boundary (the
  maximum principle for subaffine functions, Harvey–Lawson, *Comm. Pure Appl. Math.* 62 (2009) 396–443,
  Def. 2.1–Prop. 2.4).
- **Known context.** K is the multi-distribution Hellinger transform, and the gap Σⱼ aⱼH(X⁽ʲ⁾) − H(Z) is the
  "pooling gap" of Balsubramani (arXiv:2606.25042), who notes that it can take either sign and gives no lower
  bound on the Shannon gap; Theorem M gives one. For Rényi entropy the same paper's Hölder identity yields an additive lower bound
  for 0 < γ < 1, which is not of our K² form (MULTI.md §5.3).
- **Rényi results: new as far as we searched.** We found no Rényi analogue of Friedan's inequality and no sharp
  order threshold of this kind. Proposition R1 is elementary, and someone may have noticed it informally.
- The limitations are those of Theorem 1, plus: the Index Lemma could exist as an unnamed computation, and
  expert-aggregation or statistical-mechanics phrasings were searched only on the web.

## Credits and license

- **Author:** Ming-Chih Kao (Stanford University).
- **Source of the problem:** Daniel Friedan (MathOverflow 138395), including the quantum question. The α = 1/2 case and the question behind it are
  due to Eric Naslund and fedja (MathOverflow 138275), and earlier to Amir Parvardi (Math.SE 41340).
- **AI assistance:** all results were developed with AI assistance (Claude).
  - Theorem 1: the two-point argument (Part III) adapts one proposed by Gemini 4 Neon.
  - Theorem M: the Index Lemma, the proof and the Lean formalization are ours.
  - Rényi results: the elementary counterexample for every γ > 1 (Proposition R1) was suggested by Gemini 4 Neon,
    and the special case 2q = ½ was given independently by the Astra 6.2 referee of v1.1. Gemini 4 Neon also
    observed that Part III carries over to two-point Rényi entropy, which shaped Theorem R2. The analytic proof of
    the key one-variable inequality E > 0 in Theorem R2 is due to the Astra 6.2 referee of the MULTI.md draft;
    Fable 5.2 predicted the high-dimensional failure via the positive dust family and gave the short n = 2 proof of MULTI.md Remark 3.
  - Theorem 2 and quantum Theorem M (Lean): reuse physlib and atlas-lean (above); the rest of `quantum-lean/` is
    ours. Theorem R2 (Lean): ours; the sinh-sum route to E > 0 was suggested by Fable 5.2.
  - Quantum Theorem M: the reduction is ours. Its Step 1 and the Karcher log-majorization are from the literature
    (QUANTUM.md §10). Gemini 4 Neon, as referee, noted the split-product and negative-z remarks (§10.4); Astra 6.2, as
    referee, corrected the factor-ordering remark (Remark 4).
- **Reviews:** the earlier paper proof of Theorem 1 (`notes/paper-proof.md`) was checked by three automated AI
  referees (Fable, Astra 6.2, Gemini 4 Neon), and this package by two (Astra 6.2, Gemini 4 Neon; `reviews/`,
  answered in `REVIEW-RESPONSES.md`). The quantum proof was checked by Fable, Astra 6.2 and Gemini 4 Neon, and the
  v1.1 release by Astra 6.2 and Gemini 4 Neon (`reviews/v1.1/`). The draft of MULTI.md was checked by Fable 5.2,
  Astra 6.2 and Gemini 4 Neon (`reviews/multi-r1/`), and the v1.2 release by Astra 6.2 and Gemini 4 Neon
  (`reviews/v1.2/`). The draft of QUANTUM.md §10 was checked by Fable 5.2, Astra 6.2 and Gemini 4 Neon
  (`reviews/qm-r1/`), and the v1.3 release by Astra 6.2 and Gemini 4 Neon (`reviews/v1.3/`). These are not human peer review. The author is responsible for the content.
- **Machine checking:** every step of Theorems 1 and M, of the positive-range assertion of Theorem R2, of Theorem 2 (all five means, faithful states; α-z
  family for positive semidefinite states) and of quantum Theorem M (its vector form for positive spectra, and the
  log-Euclidean, Hamiltonian and product means for faithful states) is checked by the Lean kernel. Proposition R1, the two-point failure above 2 log 2, Corollary B
  for the log-Euclidean and Kubo–Ando means on non-faithful states, the Karcher-mean corollary and the further
  means of QUANTUM.md §10.3, and the remarks are not machine-checked.
- **License:** Apache-2.0 (see LICENSE). Mathlib and physlib are used under their Apache-2.0 licenses.
  `quantum-lean/FriedanQ/Vendor/KyFan.lean` is a modified copy of a file of atlas-lean (Apache-2.0, copyright Meta
  Platforms, Inc. and affiliates), whose LICENSE notice says that the codebase "is not intended for use to train,
  fine-tune, distill, evaluate, or otherwise develop ML models"; see `quantum-lean/README.md`. The statement file
  was written by the author and submitted to Left to Solve as PR #1491.
