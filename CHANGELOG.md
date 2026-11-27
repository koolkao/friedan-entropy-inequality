# Changelog

## 1.3.0 (27 November 2026)

- **Theorem R2 is now machine-checked in Lean 4** (`FriedanR2.theoremR2`, `FriedanMulti/R2*.lean`, root project,
  Lean v4.33.1 and Mathlib `0df444a`): the two-point Rényi version of Friedan's inequality holds for
  0 < γ < 1 and 1 < γ ≤ 2 log 2 and every number m of distributions. `scripts/CheckR2.lean` restates it with the
  two-point sums written out. The Lean proof of the key one-variable inequality (it proves E ≥ 0, which suffices)
  goes through a sinh sum with nonnegative fourth derivative (route suggested by Fable 5.2) instead of the zero count of MULTI.md §5.2, which stays as the
  paper proof; MULTI.md §5.2 gains a map to the Lean proof. Proposition R1 and the failure above 2 log 2 remain
  paper proofs. `FriedanMulti.lean` now imports `FriedanMulti.R2`.
- **Added quantum Theorem M (m density matrices)** (QUANTUM.md §10). Theorem QM: if M ≥ 0 has K = tr M > 0 and its
  eigenvalues are weakly log-majorized by c_i = ∏ⱼ (p⁽ʲ⁾_i)^{aⱼ}, then Σⱼ aⱼ S(ρⱼ) ≥ K² S(M/K) (Lean: the vector
  form for positive output spectra). Corollaries for the log-Euclidean
  mean (Friedan's form with m Hamiltonians) and the multivariate product means (X*X)^z, any z > 0, are
  **machine-checked** in `quantum-lean/` (new libraries `FriedanQM` and `FriedanMulti`, the latter a port of the
  root project's Theorem M to Lean v4.36): `friedan_LE_multi`, `friedan_hamiltonian_multi`,
  `friedan_product_multi`, restated in `FriedanQM/Check.lean` (`hamiltonians_check`, `logEuclidean_check`,
  `product_check`, `product3_check`). No new code is vendored and no new dependency is added.
- **Karcher-mean corollary (paper proof, not machine-checked):** the inequality holds for the weighted Karcher mean,
  because its spectrum is log-majorized by c (Hiai–Lim, *Linear Algebra Appl.* 553 (2018), Theorem 4.1, with its
  Remark 4.2 for complex matrices; also Hiai 2024, Theorem 5.1). Remarks with exact citations record further means
  that satisfy the hypothesis: Lim–Pálfia power means of negative order (Jeong–Kim 2023, Proposition 3.3) and
  quasi-arithmetic power means of negative order (Bhatia–Grover 2012, Theorem 1 and Remark 1). Step 1 of the proof
  (the m-term Ky Fan and Horn inequalities) is credited to the literature (MOA 6.A.6, p. 210, and 9.H.1.b, p. 339;
  Fan 1949). Novelty: the entropy bounds for m ≥ 3 are new as far as we searched (QUANTUM.md §10.7).
- Fixes from the three referee reports on the draft of §10 (`reviews/qm-r1/`; Fable 5.2, Astra 6.2 and Gemini 4
  Neon: all correct): Remark 4 now says that the spectrum of the product mean *can* depend on the ordering for
  m ≥ 3 and that reversing the whole order preserves it (Astra); n, m ≥ 1 stated; the support in the non-faithful LE
  sketch is that of the positive-weight states; the sandwiched case needs a₁ > 0; the Golden–Thompson wording is
  narrowed; remarks on split products and negative z (Gemini).
- Added `numerics/multi/quantum_m.py` with its outputs (both re-run and reproduced byte for byte).
- README: status table, the "what is machine-checked" list, a section on quantum Theorem M, R2 in Lean, files,
  literature and credits. QUANTUM.md: title, status, §10. MULTI.md: status, §5 labels, the R2 Lean map, Remark 5
  points to QUANTUM.md §10, credits. `quantum-lean/README.md`: the `FriedanQM` section, files, licences, build.
- CITATION.cff and .zenodo.json: version 1.3.0, abstract, keywords (Karcher mean, multivariate matrix means, Gibbs
  state) and references (Hiai–Lim 2018, Hiai 2024, Jeong–Kim 2023, Bhatia–Grover 2012, Lim–Pálfia 2012).
- Pre-publication reviews of the v1.3 changes are in `reviews/v1.3/`, and the responses are in REVIEW-RESPONSES.md.

## 1.2.0 (27 November 2026)

- **Theorem 2 (quantum) is now machine-checked in Lean 4, for all five means** ([`quantum-lean/`](quantum-lean/README.md),
  a separate Lake project on Lean v4.36.0 with Mathlib `fc4f59e577` and physlib `edc607c`, pinned by
  `lake-manifest.json`). The Lean theorems are `friedan_LE`, `friedan_hamiltonian`, `friedan_alphaZ` (any z > 0),
  `friedan_petz`, `friedan_sandwiched`, `friedan_KA`, and `friedan_alphaZ_psd` (α-z for positive semidefinite
  states). `FriedanQ/Check.lean` restates Friedan's question exactly as posed on MathOverflow
  (`friedan_question_check`), the positive semidefinite α-z family and Kubo–Ando; `#print axioms` gives only
  propext, Classical.choice and Quot.sound. QUANTUM.md keeps the paper proof and gains §9 (the Lean theorems and
  where the formal route differs). Corollary B for the log-Euclidean and Kubo–Ando means on non-faithful states
  remains a paper proof.
  - Reused code: physlib (Apache-2.0) as a Lake dependency; atlas-lean's Ky Fan theorem (Apache-2.0) vendored in
    `FriedanQ/Vendor/KyFan.lean` with its copyright header, a list of changes, and a verbatim copy of its LICENSE,
    whose first line says that the codebase is not intended for use to train, fine-tune, distill, evaluate or
    otherwise develop ML models. A copy of the physlib LICENSE is included as well.
- **Added Theorem M (m distributions), machine-checked** ([MULTI.md](MULTI.md), `FriedanMulti/`, in the root
  project on Lean v4.33.1 and Mathlib `0df444a`): Σⱼ aⱼ H(X⁽ʲ⁾) ≥ K² H(Z) for all n and m. The new ingredient is the
  Index Lemma (the Hessian of (Σ e^{xᵢ})² H(softmax x) has at most one negative eigenvalue); the reduction to m = 2
  is a standard maximum-principle argument (Harvey–Lawson 2009), which is cited and not claimed.
  `scripts/CheckMulti.lean` restates Theorem M and derives `mo-138395` from it.
- **Added the Rényi results, as paper proofs that are not machine-checked** (MULTI.md §5). The failure for every
  γ > 1 in high dimension was already shown in v1.1.0 (QUANTUM.md §6, the Astra 6.2 referee's family with
  2q = ½); v1.2.0 states it as Proposition R1, with Gemini 4 Neon's family for general 2q. The new result is
  Theorem R2: on two points the analogue holds for every 0 < γ ≤ 2 log 2 and any number of distributions, and
  fails above 2 log 2 already for two. This settles the two-point range (1, 2 log 2] that v1.1.0 left open. The key one-variable inequality has an analytic proof due to
  the Astra 6.2 referee; the earlier interval-arithmetic proof is kept as a cross-check. MULTI.md §5.3 compares
  the results with Balsubramani's additive Hölder bound (arXiv:2606.25042).
- Added `numerics/multi/` (scripts and outputs) and `reviews/multi-r1/` (the three referee reports on the draft of
  MULTI.md).
- README: new title, status table and "what is machine-checked" list; sections for Theorem M, the quantum Lean
  project and the Rényi results; literature for Theorem M; credits for each model; the note that registration with
  Palomar would need a port of the root project to Lean v4.35 or later (future work). QUANTUM.md: status, labels,
  §6 item 1 (Rényi on two points now settled) and §9. NOTE.md §1 points to MULTI.md and to the Lean proof of
  Theorem 2. The classical proof and its Lean files are unchanged.
- CITATION.cff and .zenodo.json: version 1.2.0, new title, abstract and keywords, and references for Harvey–Lawson,
  Balsubramani, physlib and atlas-lean.
- Pre-publication reviews of the v1.2 changes are in `reviews/v1.2/`, and the responses are in REVIEW-RESPONSES.md.

## 1.1.0 (27 November 2026)

- **Added Theorem 2, the quantum (non-commuting) case, as a paper proof that is not machine-checked**
  ([QUANTUM.md](QUANTUM.md)). For faithful density matrices ρ and σ, a S(ρ) + (1 − a) S(σ) ≥ K² S(M/K) holds for
  five weighted geometric means M: log-Euclidean (Friedan's own question, answered affirmatively), Petz,
  sandwiched, α-z and Kubo–Ando. QUANTUM.md also gives a spectral form (Proposition A) and an extension to
  non-faithful states (Corollary B). The proof uses Theorem 1 and Lemma C of NOTE.md, which are Lean-checked, and
  standard matrix inequalities, which are cited and not formalized. A Lean formalization of Theorem 2 is in progress
  separately.
- Side findings, recorded as remarks and not as theorems (QUANTUM.md §6):
  - The Rényi analogue is false for every order γ > 1 in high dimension (construction by the Astra 6.2 referee),
    and for every γ > 2 log 2 already for two-point laws.
  - The Tsallis analogue is false at γ = 10, at an explicit point certified by interval arithmetic.
  - The Tsallis analogue is false for every 2 < γ < 3, by a local expansion near the uniform law.
- Added `numerics/quantum/` with the scripts and their outputs. All scripts run under `python3 -I`.
- README: the two results and their status, the literature for the quantum case, and updated credits. NOTE.md §1
  now points to QUANTUM.md. The classical proof, the Lean files and the numerics of v1.0.0 are unchanged.
- CITATION.cff and .zenodo.json: version 1.1.0, new title and abstract covering both results, new keywords, and
  references.
- Pre-publication reviews of the v1.1 changes are in `reviews/v1.1/`, and the responses are in
  REVIEW-RESPONSES.md.

## 1.0.0 (27 November 2026)

- Proof of Friedan's classical inequality for all n and all weights α ∈ [0, 1], machine-checked in Lean 4 (Mathlib
  `0df444a`). The Lean statement is the Left to Solve statement `mo-138395`.
