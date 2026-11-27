# Friedan's generalized entropy inequality: classical (Lean-checked) and quantum proofs

This repository has two results on the inequality of [MathOverflow 138395](https://mathoverflow.net/q/138395)
(Daniel Friedan, 2013).

| Result | Statement | Status |
| --- | --- | --- |
| **Theorem 1** (classical) | α H(X) + (1 − α) H(Y) ≥ K² H(Z) for probability vectors, all n and α ∈ [0, 1] | **Machine-checked in Lean 4** ([NOTE.md](NOTE.md), `FriedanEntropy/Proof.lean`) |
| **Theorem 2** (quantum, non-commuting) | the same with density matrices, for five non-commutative geometric means, including Friedan's own exp(a log ρ + (1 − a) log σ) | **Paper proof, not machine-checked** ([QUANTUM.md](QUANTUM.md)); a Lean formalization is in progress separately |

Theorem 2 answers Friedan's quantum question affirmatively, on paper: the inequality holds without the assumption
that the Hamiltonians H₀ and H₁ commute.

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
    lake build                  # builds FriedanEntropy (its two modules compiled in about 20 s here)
    lake env lean scripts/Check.lean

## Theorem 2 (quantum; paper proof, not machine-checked)

Full statement and proof: [QUANTUM.md](QUANTUM.md). **This proof is not checked by Lean.** It uses Theorem 1 and
Lemma C of NOTE.md (both Lean-checked) together with standard matrix inequalities that are cited, not formalized.
A Lean formalization is in progress separately and is not part of this release.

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
   Schur-convex on ℝⁿ. Its two-point case is
   Lemma C of NOTE.md. So the right side is at most its value at the commuting pair with aligned eigenbases.
3. Theorem 1 at that pair finishes the proof.

As a byproduct, the aligned commuting configuration is the worst case for fixed spectra.

**Side findings (remarks, not theorems; QUANTUM.md §6).**
- The analogue with Rényi entropy H_γ is false for every γ > 1 in high dimension. The construction is due to the
  Astra 6.2 referee of this release.
- For two-point laws, the Rényi analogue is false for every γ > 2 log 2, with a closed-form counterexample at
  order 2.
- The Tsallis analogue is false at γ = 10, at an explicit point whose sign is certified by interval arithmetic.
- The Tsallis analogue is also false for every 2 < γ < 3, by a local expansion near the uniform law.
- `numerics/quantum/side_remarks.py` reproduces these numbers.

## Files

| Path | Content |
| --- | --- |
| `FriedanEntropy/Statement.lean` | The statement (Left to Solve `mo-138395`, as a `def`) |
| `FriedanEntropy/Proof.lean` | The proof |
| `scripts/Check.lean` | Independent restatements and `#print axioms` |
| `lefttosolve/` | The Left to Solve statement (byte-identical to PR #1491) and the single-file submission |
| `NOTE.md` | The mathematical write-up of the formalized proof (Theorem 1) |
| `QUANTUM.md` | Theorem 2 (quantum case): statement, paper proof, remarks, literature (not machine-checked) |
| `notes/paper-proof.md` | The earlier informal proof |
| `numerics/` | Python scripts (numpy, scipy, mpmath) used during development. They are not needed for the proof. See NOTE.md §8 |
| `numerics/quantum/` | Numerical checks for Theorem 2 and the side findings, with their outputs in `out/` (QUANTUM.md §8) |
| `reviews/` | The pre-publication referee reports (Astra 6.2, Gemini 4 Neon) and their brief; `reviews/v1.1/` for this release |
| `REVIEW-RESPONSES.md` | How each review finding was fixed or answered (v1.0 and v1.1) |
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

## Credits and license

- **Author:** Ming-Chih Kao (Stanford University).
- **Source of the problem:** Daniel Friedan (MathOverflow 138395), including the quantum question. The α = 1/2 case and the question behind it are
  due to Eric Naslund and fedja (MathOverflow 138275), and earlier to Amir Parvardi (Math.SE 41340).
- **AI assistance:** the proof and the formalization were developed with AI assistance (Claude). The two-point
  argument (Part III) adapts one proposed by Gemini 4 Neon. The earlier paper proof (`notes/paper-proof.md`) was
  checked by three automated AI referees (Fable, Astra 6.2, Gemini 4 Neon), and this package by two (Astra 6.2,
  Gemini 4 Neon; `reviews/`, answered in `REVIEW-RESPONSES.md`). The quantum proof (Theorem 2) was developed with
  AI assistance (Claude) and checked by Fable, Astra 6.2 and Gemini 4 Neon, and the v1.1 release by Astra 6.2 and
  Gemini 4 Neon (`reviews/v1.1/`). These are not human peer review. The author is responsible for the content.
- **Machine checking:** every step of Theorem 1 is checked by the Lean kernel. Theorem 2 is not machine-checked.
- **License:** Apache-2.0 (see LICENSE). Mathlib is used under its Apache-2.0 license. The statement file
  was written by the author and submitted to Left to Solve as PR #1491.
