# quantum-lean: Lean 4 proof of Theorem 2 (quantum Friedan inequality)

This folder is a separate Lake project. It machine-checks Theorem 2 of [../QUANTUM.md](../QUANTUM.md): for faithful
density matrices ρ, σ and 0 ≤ a ≤ 1 (0 < a ≤ 1 for the sandwiched mean), a S(ρ) + (1 − a) S(σ) ≥ K² S(M/K) with
K = tr M, for the five weighted geometric means M of QUANTUM.md, including Friedan's own question (MathOverflow
138395) in its finite-dimensional Hamiltonian form. For the α-z family (Petz and sandwiched included) it also covers
positive semidefinite, not necessarily faithful, states.

It uses Lean v4.36.0, Mathlib `fc4f59e577feb1a4956671bc04ac18aaaf8cd842` (tag v4.36.0) and
[physlib](https://github.com/leanprover-community/physlib) at `edc607c2e6cbcc2f9c40c750e5c10a8490d32470`. The main
project at the repository root (Theorem 1 and Theorem M) uses Lean v4.33.1 and an older Mathlib. Compiled Mathlib
works only with the Lean version it was built for, so the two projects are built separately.

## What is proved

All declarations are in namespace `FriedanQ`. Entropy is `vN A = re tr(cfc negMulLog A)`, i.e. −tr(A log A) with
0 log 0 = 0. Matrix functions are the continuous functional calculus `cfc` on Hermitian matrices, and real powers
are `Real.rpow` (so 0⁰ = 1).

| Mean M | Theorem | States |
| --- | --- | --- |
| log-Euclidean exp(a log ρ + (1 − a) log σ) | `friedan_LE` (`MatrixLE.lean`) | faithful |
| Friedan's form: (1 − a) S(H₀) + a S(H₁) ≥ K² S(H_a), Gibbs states of Hermitian H₀, H₁ | `friedan_hamiltonian` (`Hamiltonian.lean`) | all Hermitian H₀, H₁ |
| α-z (ρ^{a/2z} σ^{(1−a)/z} ρ^{a/2z})^z, any z > 0 | `friedan_alphaZ` (`MatrixAZ.lean`) | faithful |
| Petz ρ^{a/2} σ^{1−a} ρ^{a/2} (z = 1) | `friedan_petz` (`Corollaries.lean`) | faithful |
| sandwiched (σ^{(1−a)/2a} ρ σ^{(1−a)/2a})^a (z = a, 0 < a ≤ 1) | `friedan_sandwiched` (`Corollaries.lean`) | faithful |
| α-z, any z > 0 | `friedan_alphaZ_psd` (`PSD.lean`) | positive semidefinite (not necessarily faithful) |
| Kubo–Ando σ #_a ρ = σ^{1/2}(σ^{−1/2} ρ σ^{−1/2})^a σ^{1/2} | `friedan_KA` (`KAMain.lean`) | faithful |

The non-faithful cases of Corollary B of QUANTUM.md for the log-Euclidean and Kubo–Ando means are **not**
formalized; they remain paper proofs. For the α-z family (Petz and sandwiched included) `friedan_alphaZ_psd` covers
positive semidefinite states, with the mean given by the formula itself (the direct functional-calculus formula
evaluated at ρ and σ). In the convention 0⁰ = 1 this formula equals ρ at a = 1 and σ at a = 0. For 0 < a < 1,
QUANTUM.md §4 identifies it with the ε-limit of Corollary B; that identification is a paper argument and is not
formalized. When K = 0 the Lean expression K² S(K⁻¹M) is 0, since Lean's 0⁻¹ is 0.

Theorem 2 also says K > 0. The Lean theorems state only the inequality; K > 0 holds because each mean of faithful
states is positive definite (e.g. `kaM_posDef`, `cfc_posDef`) and n ≥ 1, which the trace-one hypothesis forces.

**Statement check** (`FriedanQ/Check.lean`, built with the library). Three theorems restate the results with
fresh, literal definitions and no scoped norm instances, and close them with the theorems above:

- `friedan_question_check`: MathOverflow 138395 as written. For Hermitian H₀, H₁ on ℂⁿ (n ≥ 1) and 0 ≤ a ≤ 1, with
  Z(H) = tr e^{−H}, ρ_H = e^{−H}/Z(H), S(H) = −tr(ρ_H log ρ_H), H_a = (1 − a)H₀ + aH₁ and
  K = Z(H_a)/(Z(H₀)^{1−a} Z(H₁)^a): K² S(H_a) ≤ (1 − a) S(H₀) + a S(H₁).
- `alphaZ_psd_check`: the α-z version for positive semidefinite density matrices, any z > 0, with
  S(A) = −tr(A log A) spelled out.
- `kuboAndo_check`: the Kubo–Ando version for faithful density matrices, with the mean written out.

The log-Euclidean, Petz and sandwiched theorems are not restated separately in `Check.lean`: Petz is the case z = 1 of
`alphaZ_psd_check`, and the displayed sandwiched mean (σ^{(1−a)/2a} ρ σ^{(1−a)/2a})^a is its case
(ρ, σ, a, z) ↦ (σ, ρ, 1 − a, a) for 0 < a ≤ 1 (this is how `friedan_sandwiched` is proved from `friedan_alphaZ`;
the case z = a without the swap gives the isospectral ordering ρ…σ…ρ), and the log-Euclidean theorem is the step from
which `friedan_question_check` is derived.

    $ lake build
    'FriedanQ.friedan_question_check' depends on axioms: [propext, Classical.choice, Quot.sound]
    'FriedanQ.alphaZ_psd_check' depends on axioms: [propext, Classical.choice, Quot.sound]
    'FriedanQ.kuboAndo_check' depends on axioms: [propext, Classical.choice, Quot.sound]

`#print axioms` gives the same three axioms for `friedan_LE`, `friedan_hamiltonian`, `friedan_alphaZ`,
`friedan_petz`, `friedan_sandwiched`, `friedan_alphaZ_psd`, `friedan_KA` and the classical
`Friedan.main_proof` (output archived in `../reviews/v1.2/build-and-axioms.txt`). There is no `sorry`, no `native_decide` and no added axiom in `FriedanQ/`. (Some physlib
files contain `sorry`, in declarations this project does not use; `#print axioms` would show `sorryAx` if any
were used.)

## Files

| File | Content | Origin |
| --- | --- | --- |
| `Classical.lean` | Theorem 1 (classical), the proof of `../FriedanEntropy/Proof.lean` | ours; ported to v4.36 unchanged except that the statement-file import is replaced by a local definition of `entropy` |
| `Pair.lean` | pair lemma (the Schur–Ostrowski condition, QUANTUM.md Step 3) | ours |
| `Schur.lean` | `G_le`: g increasing and Schur-convex preserves weak majorization (Steps 2 and 4) | ours |
| `VecQ.lean` | `sortedQ`, `vecQ`: Proposition A in log form, for positive spectra (no zero eigenvalues) | ours |
| `MatrixLE.lean`, `Hamiltonian.lean` | log-Euclidean mean, Friedan's Hamiltonian form | ours |
| `MatrixAZ.lean`, `Corollaries.lean`, `PSD.lean` | α-z, Petz, sandwiched; positive semidefinite states | ours, using physlib's Horn inequality |
| `KuboAndo.lean`, `KAMain.lean` | Kubo–Ando mean: Löwner–Heinz bound and compound matrices | ours, using Mathlib's Löwner–Heinz and physlib's compound matrices |
| `Vendor/KyFan.lean` | Ky Fan's maximum principle | vendored from atlas-lean (below) |
| `Check.lean` | statement checks and `#print axioms` | ours |

The Lean route differs from the paper in Steps 2–4 of QUANTUM.md. Step 3 uses a sharper core inequality
(`pair_core`: for 0 < v ≤ u and u + v ≤ 1, (1 − u + v) η(v) ≤ (1 + u − v) η(u)) in place of B ≥ B₂ + Δ. Step 4
replaces the citation of MOA 3.A.8 and Schur–Ostrowski by a direct argument: move along the segment from x to y and
sum by parts (`abel_nonneg`, `G_le`). Zero eigenvalues of M do not occur for faithful states, and the positive
semidefinite α-z case is obtained by perturbing the states, ρ_t = (ρ + tI)/(1 + nt), and passing to the limit.

## Reused code and licences

- **physlib** (leanprover-community/physlib, Apache License 2.0; a copy of its licence is in
  `FriedanQ/Vendor/LICENSE-physlib`) is a Lake dependency, not vendored. Used: `Matrix.IsHermitian.cfc_eigenvalues`,
  Horn's inequality `horn_weak_log_majorization` and the singular-value lemmas of
  `QuantumInfo/ForMathlib/Majorization.lean`, the compound-matrix lemmas `compoundMatrix_*` and
  `HermitianMat.compoundHermitian_eigenvalues`, and `Matrix.cfc_conj_isometry`.
- **atlas-lean** (facebookresearch/atlas-lean, commit `44517525f25d2f7ce7a99e1bce7567d9583c9c4f`, Apache License
  2.0): `FriedanQ/Vendor/KyFan.lean` is a modified copy of `MathlibExt/Analysis/InnerProductSpace/KyFan.lean`
  (copyright Meta Platforms, Inc. and affiliates). Its header keeps the upstream copyright notice and lists our
  changes (module syntax removed, one import added, `private` dropped, `ky_fan_eigenvalues₀` added). The upstream
  LICENSE file, including its first line, is copied verbatim to `FriedanQ/Vendor/LICENSE-atlas-lean`; the upstream
  header's reference to "the LICENSE file in the root directory" means that copy here. atlas-lean also has a NOTICE
  file; at that commit it contains no notice for `KyFan.lean`, so none is reproduced.
  **Notice from atlas-lean, reproduced from the first line of its LICENSE: "Codebase is not intended for use to
  train, fine-tune, distill, evaluate, or otherwise develop ML models".** We reproduce this statement of intended
  use as upstream gives it, and draw no further legal conclusion from it. Our copy of the LICENSE was compared
  byte for byte with the upstream file at that commit.
- **Mathlib** (Apache License 2.0). Used among others: the continuous functional calculus on matrices, the
  Löwner–Heinz inequality `CFC.rpow_le_rpow`, eigenvalue and trace lemmas.
- Everything else in `FriedanQ/` is ours, under the Apache License 2.0 of this repository (`../LICENSE`).

## AI assistance and review

`FriedanQ/` was developed with AI assistance (Claude). The v1.2 release, including this project, was reviewed by
two automated AI referees, Astra 6.2 and Gemini 4 Neon (`../reviews/v1.2/`, answered in
`../REVIEW-RESPONSES.md`); this is not human peer review. Credits for each contribution are in the root README
(`../README.md`, "Credits and license"). The author is responsible for the content.

## Build

Requirements: [elan](https://github.com/leanprover/elan) (it installs `leanprover/lean4:v4.36.0` from
`lean-toolchain`) and git. `lake-manifest.json` pins every dependency (Mathlib, physlib and Mathlib's own
dependencies, all public GitHub URLs).

    cd quantum-lean
    lake exe cache get    # download the prebuilt Mathlib for v4.36.0
    lake build            # builds FriedanQ and the physlib modules it imports, and prints the axioms

In our environment the build reused an already compiled Mathlib at the same commit (through symlinked
`.lake/packages`) and compiled the `FriedanQ` modules in about 2 minutes. They have about 3,000 lines of our own (1,391 of them the
classical port) plus 539 vendored lines. A fresh clone was not built, because that would download a new Mathlib.
