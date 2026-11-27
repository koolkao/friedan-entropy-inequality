# quantum-lean: Lean 4 proofs of Theorem 2 and of quantum Theorem M (quantum Friedan inequality)

This folder is a separate Lake project. It machine-checks Theorem 2 of [../QUANTUM.md](../QUANTUM.md): for faithful
density matrices ρ, σ and 0 ≤ a ≤ 1 (0 < a ≤ 1 for the sandwiched mean), a S(ρ) + (1 − a) S(σ) ≥ K² S(M/K) with
K = tr M, for the five weighted geometric means M of QUANTUM.md, including Friedan's own question (MathOverflow
138395) in its finite-dimensional Hamiltonian form. For the α-z family (Petz and sandwiched included) it also covers
positive semidefinite, not necessarily faithful, states.

Since v1.3.0 it also machine-checks quantum Theorem M of [../QUANTUM.md](../QUANTUM.md) §10 for m faithful
states: the log-Euclidean mean (with Friedan's Hamiltonian form for m Hamiltonians) and the multivariate product
means (X*X)^z, X = ρ₁^{a₁/2z} ⋯ ρ_m^{a_m/2z}, any z > 0 (library `FriedanQM`, below; in Lean the states are
indexed by `Fin (m + 1)`, i.e. ρ₀, …, ρ_m).

It uses Lean v4.36.0, Mathlib `fc4f59e577feb1a4956671bc04ac18aaaf8cd842` (tag v4.36.0) and
[physlib](https://github.com/leanprover-community/physlib) at `edc607c2e6cbcc2f9c40c750e5c10a8490d32470`. The main
project at the repository root (Theorem 1, Theorem M and Theorem R2) uses Lean v4.33.1 and an older Mathlib. Compiled Mathlib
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

## Quantum Theorem M: m states (`FriedanQM`, v1.3.0)

Declarations in namespace `FriedanQ` (theorems) and `FriedanQMCheck` (statement checks). Weights aⱼ ≥ 0 with
Σⱼ aⱼ = 1; states faithful density matrices (positive definite, trace 1).

| Result (QUANTUM.md §10) | Theorem | File |
| --- | --- | --- |
| Theorem QM, log form, positive spectra, m spectra | `sortedQM`, `vecQM` | `FriedanQM/VecQM.lean` |
| log-Euclidean mean exp(Σⱼ aⱼ log ρⱼ), m states | `friedan_LE_multi` | `FriedanQM/MatrixLEM.lean` |
| Friedan's form for m Hamiltonians: Σⱼ aⱼ S(Hⱼ) ≥ K² S(H_a) | `friedan_hamiltonian_multi` | `FriedanQM/HamiltonianM.lean` |
| product mean (X*X)^z, X = ρ₀^{a₀/2z} ⋯ ρ_m^{a_m/2z}, any z > 0, m + 1 states | `friedan_product_multi` | `FriedanQM/ProductM.lean` |

The product theorem is stated for the order of the index; every other ordering is the same theorem for a
re-indexed family. The m-term Ky Fan inequality (`kyfan_pref_multi`) and the m-factor Horn inequality
(`horn_log_multi`) are proved by induction from the two-term versions used for Theorem 2 (`ky_fan_eigenvalues₀`,
vendored; `horn_subset`, from physlib's Horn inequality). Theorem M enters through `FriedanMulti/`, a port of
`../FriedanMulti/{Statement,Calc,Induction,Main}.lean` to Lean v4.36: `Statement` and `Calc` are unchanged;
`Induction` imports `FriedanQ.Classical` instead of `FriedanEntropy.Proof` and spells out one continuity proof;
`Main` spells out one continuity proof with explicit `f :=` arguments. The Rényi files of `../FriedanMulti` are not
ported. Not formalized: the Karcher-mean corollary, the remarks of QUANTUM.md §§10.3–10.4 and non-faithful states.

**Statement check** (`FriedanQM/Check.lean`, built with the library). With S(A) = −re tr(A · cfc log A),
Z(H) = re tr e^{−H} and ρ_H = Z(H)⁻¹ e^{−H} written out:

- `hamiltonians_check`: m Hermitian H₁, …, H_m on ℂⁿ (n ≥ 1), H_a = Σⱼ aⱼHⱼ, K = Z(H_a)/∏ⱼ Z(Hⱼ)^{aⱼ}:
  K² S(ρ_{H_a}) ≤ Σⱼ aⱼ S(ρ_{Hⱼ}) (in the file, the local `S H` denotes S(ρ_H)).
- `logEuclidean_check`: M = exp(Σⱼ aⱼ log ρⱼ), K = re tr M: K² S(K⁻¹M) ≤ Σⱼ aⱼ S(ρⱼ).
- `product_check`: m + 1 states, X the list product `(List.ofFn fun j => ρⱼ^{aⱼ/2z}).prod`, M = (Xᴴ X)^z;
  `product3_check`: three states with X = ρ₀^{a₀/2z} ρ₁^{a₁/2z} ρ₂^{a₂/2z} written out.

The conclusions do not assert K > 0, and need not: the hypotheses (trace one, Σ aⱼ = 1) force n ≥ 1 and m ≥ 1, and
M is positive definite (the exponential of a Hermitian matrix, or a positive power of Xᴴ X with X invertible), so
K = re tr M = tr M > 0 and K⁻¹ • M = M/tr M; Lean's 0⁻¹ = 0 never enters.

    $ lake build
    'FriedanQMCheck.hamiltonians_check' depends on axioms: [propext, Classical.choice, Quot.sound]
    'FriedanQMCheck.logEuclidean_check' depends on axioms: [propext, Classical.choice, Quot.sound]
    'FriedanQMCheck.product3_check' depends on axioms: [propext, Classical.choice, Quot.sound]
    'FriedanQMCheck.product_check' depends on axioms: [propext, Classical.choice, Quot.sound]
    'FriedanQ.friedan_product_multi' depends on axioms: [propext, Classical.choice, Quot.sound]
    'FriedanQ.friedan_LE_multi' depends on axioms: [propext, Classical.choice, Quot.sound]
    'FriedanQ.friedan_hamiltonian_multi' depends on axioms: [propext, Classical.choice, Quot.sound]

`FriedanMulti.theoremM` (the port) has the same three axioms (`../reviews/v1.3/build-and-axioms.txt`).

## Files

Files are in `FriedanQ/` unless marked "(from `quantum-lean/`)" or starting with `FriedanQM/`.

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
| `FriedanMulti/*.lean` (from `quantum-lean/`) | Theorem M (m distributions), port of the root project's `FriedanMulti/` | ours; changes listed in the section above |
| `FriedanQM/VecQM.lean`, `MatrixLEM.lean`, `HamiltonianM.lean`, `ProductM.lean` | quantum Theorem M (m states) | ours, using the vendored Ky Fan and physlib's Horn inequality as for Theorem 2 |
| `FriedanQM/Check.lean` | statement checks for quantum Theorem M and `#print axioms` | ours |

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
- Everything else in `FriedanQ/`, `FriedanMulti/` and `FriedanQM/` is ours, under the Apache License 2.0 of this
  repository (`../LICENSE`). `FriedanQM/` and `FriedanMulti/` vendor no further code. `FriedanQM/` uses the same
  vendored Ky Fan file and the same physlib dependency as `FriedanQ/`; `FriedanMulti/` uses only Mathlib and
  `FriedanQ.Classical`.

## AI assistance and review

`FriedanQ/`, `FriedanMulti/` and `FriedanQM/` were developed with AI assistance (Claude). The v1.2 release
(`FriedanQ/`) and the v1.3 release (`FriedanMulti/`, `FriedanQM/`) were each reviewed by two automated AI referees,
Astra 6.2 and Gemini 4 Neon, separately (`../reviews/v1.2/`, `../reviews/v1.3/`, answered in
`../REVIEW-RESPONSES.md`); this is not human peer review. Credits for each contribution are in the root README
(`../README.md`, "Credits and license"). The author is responsible for the content.

## Build

Requirements: [elan](https://github.com/leanprover/elan) (it installs `leanprover/lean4:v4.36.0` from
`lean-toolchain`) and git. `lake-manifest.json` pins every dependency (Mathlib, physlib and Mathlib's own
dependencies, all public GitHub URLs).

    cd quantum-lean
    lake exe cache get    # download the prebuilt Mathlib for v4.36.0
    lake build            # builds FriedanQ, FriedanMulti, FriedanQM and the physlib modules they import,
                          # and prints the axioms of the Check files

In our environment the build reused an already compiled Mathlib at the same commit (through symlinked
`.lake/packages`) and compiled the `FriedanQ` modules in about 2 minutes. They have about 3,000 lines of our own (1,391 of them the
classical port) plus 539 vendored lines. `FriedanMulti/` (738 lines) and `FriedanQM/` (597 lines) add about 1.5
minutes. For v1.3.0 a fresh clone of the repository was also built, with the already compiled packages copied into
its `.lake/packages` (no download; log at the end of `../reviews/v1.3/build-and-axioms.txt`). `lake exe cache get`
itself was not exercised.
