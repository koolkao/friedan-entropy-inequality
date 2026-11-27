# Changelog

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
