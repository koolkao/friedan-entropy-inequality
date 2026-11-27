# Changelog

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
