# gemini (322 s)

### Pre-Publication Referee Report (`v1.2.0` → `v1.3.0`)

Overall, the Lean formalizations (`FriedanR2.theoremR2`, `FriedanQM`, and the v4.36 port of `FriedanMulti`), the Karcher-mean proof via Hiai–Lim (2018) and Hiai (2024), the sinh-sum proof route for `E > 0`, and the licensing posture are solid. I found **1 blocker** (broken `CITATION.cff` schema version), **3 should-fix** issues (one false equality condition for commuting states in §10.3, one overly broad novelty sentence, and one slight overstatement of how much of Theorem QM is formalized), and **6 nits**.

---

### Findings

#### Blocker

1. **[Blocker] Invalid `cff-version: 1.3.0` in `CITATION.cff`**
   - **File & section:** `CITATION.cff`, line 1.
   - **Problem:** The diff changes `cff-version: 1.2.0` to `cff-version: 1.3.0` along with the release `version: 1.3.0`. `cff-version` specifies the Citation File Format schema version, whose latest version is `1.2.0`; there is no CFF `1.3.0` specification. This invalidates `CITATION.cff` for GitHub's citation widget, Zenodo, and `cffconvert`.
   - **Concrete fix:** Revert line 1 to `cff-version: 1.2.0` while keeping line 9 as `version: 1.3.0`.

#### Should-fix

2. **[Should-fix] False equality condition for commuting states (`p⁽ʲ⁾` vs `ρⱼ`)**
   - **File & section:** `QUANTUM.md`, §10.3, item 3.
   - **Problem:** States that for `p > 0`, "(W_m) fails in general: already for commuting states the determinant exceeds `∏ c_i` unless all `p⁽ʲ⁾` with `aⱼ > 0` coincide (power mean versus geometric mean)." Because `p⁽ʲ⁾` is defined in §10.1 as the *decreasingly sorted* spectrum of `ρⱼ`, this is false for commuting states that are not aligned. Take `ρ₁ = diag(3/4, 1/4)`, `ρ₂ = diag(1/4, 3/4)`, `a₁ = a₂ = 1/2`: here `p⁽¹⁾ = p⁽²⁾ = (3/4, 1/4)` coincide, yet `det((ρ₁ + ρ₂)/2) = 1/4 > 3/16 = ∏ c_i`. In the common eigenbasis, `det F(p) = ∏_i (∑_j a_j ρ_{j,ii}^p)^{1/p} ≥ ∏_i ∏_j ρ_{j,ii}^{a_j} = ∏_j (det ρ_j)^{a_j} = ∏ c_i`, with equality iff all `ρⱼ` with `aⱼ > 0` coincide (at every common eigenvector).
   - **Concrete fix:** Replace "unless all `p⁽ʲ⁾` with `aⱼ > 0` coincide" with "unless all `ρⱼ` with `aⱼ > 0` coincide".

3. **[Should-fix] Overly broad novelty wording ("of any form and for any mean")**
   - **File & section:** `README.md` ("Literature and novelty / Quantum Theorem M") and `QUANTUM.md`, §10.7.
   - **Problem:** Both state: "we found no inequality for the entropy of a normalized mean of several density matrices, of any form and for any mean." Literally read, "for any mean" includes the arithmetic mean `∑ aⱼ ρⱼ` (already normalized, `K = 1`), for which concavity `S(∑ aⱼ ρⱼ) ≥ ∑ aⱼ S(ρⱼ)` and the Holevo/mixing upper bound `S(∑ aⱼ ρⱼ) ≤ ∑ aⱼ S(ρⱼ) + H(a)` are textbook results.
   - **Concrete fix:** Narrow the sentence in both files to e.g. "we found no inequality bounding the entropy of a normalized non-arithmetic matrix mean `M / tr M` of several density matrices from above by `∑ⱼ aⱼ S(ρⱼ)` (of this form or any other)."

4. **[Should-fix] Overstatement of what part of Theorem QM is machine-checked**
   - **File & section:** `QUANTUM.md`, §10 opening paragraph (around line 450).
   - **Problem:** Writes "Theorem QM and its log-Euclidean, Hamiltonian and product-mean corollaries are machine-checked for faithful states (§10.5)." In `quantum-lean/FriedanQM/`, there is no matrix-level `theoremQM` for arbitrary positive semidefinite `M` (which allows zero eigenvalues of `M` when `K > 0`); `VecQM.lean` proves the *vector log-form* (`sortedQM`, `vecQM`) for strictly positive spectra (`μ = exp x > 0`), and `MatrixLEM.lean`, `HamiltonianM.lean`, `ProductM.lean` prove the three matrix corollaries. Both the top Status box of `QUANTUM.md` and the table in §10.5 already state this accurately ("Theorem QM (log form, positive spectra)").
   - **Concrete fix:** Reword the opening sentence of §10 to: "The vector log-form of Theorem QM (positive spectra) and its log-Euclidean, Hamiltonian and product-mean corollaries are machine-checked for faithful states (§10.5)."

#### Nits

5. **[Nit] `m` vs `m + 1` states mismatch in `quantum-lean/README.md` intro**
   - **File & section:** `quantum-lean/README.md`, opening section (line 11 of the updated file).
   - **Problem:** Says "for `m` faithful states: ... the multivariate product means `(X*X)^z`, `X = ρ₀^{a₀/2z} ⋯ ρ_m^{a_m/2z}`", where indices `0 … m` denote `m + 1` states (correctly written as `m + 1 states` in the table below).
   - **Concrete fix:** Change to `X = ρ₁^{a₁/2z} ⋯ ρ_m^{a_m/2z}` (matching `QUANTUM.md` and root `README.md`) or `ρ₀^{a₀/2z} ⋯ ρ_{m-1}^{a_{m-1}/2z}`.

6. **[Nit] Doubled `quantum-lean/` prefix in `quantum-lean/README.md` Files table**
   - **File & section:** `quantum-lean/README.md`, "Files" table.
   - **Problem:** The preamble says "Files are in `FriedanQ/` unless the path is given from `quantum-lean/`", but the three new rows use `quantum-lean/FriedanMulti/*.lean`, `quantum-lean/FriedanQM/VecQM.lean, MatrixLEM.lean, ...`, and `quantum-lean/FriedanQM/Check.lean`.
   - **Concrete fix:** Drop the leading `quantum-lean/` and keep paths consistent: `FriedanMulti/*.lean`, `FriedanQM/{VecQM,MatrixLEM,HamiltonianM,ProductM}.lean`, `FriedanQM/Check.lean`.

7. **[Nit] Minor imprecisions in `quantum-lean/README.md` Licensing and Build sections**
   - **File & section:** `quantum-lean/README.md`, Licensing paragraph and Build paragraph.
   - **Problem:** (a) Says "`FriedanQM/` and `FriedanMulti/` vendor no further code; they use the same vendored Ky Fan file and the same physlib dependency as `FriedanQ/`." `FriedanMulti/` does not use `KyFan.lean` or `physlib` (only Mathlib and `FriedanQ.Classical`). (b) The build-timing/line-count note right below `lake build` still mentions only `FriedanQ` (~3,000 lines, ~2 min) even though `defaultTargets` now builds `FriedanQM` (and `FriedanMulti`) too.
   - **Concrete fix:** (a) State that `FriedanQM/` uses the vendored Ky Fan file and `physlib` as `FriedanQ/` does, while `FriedanMulti/` uses only Mathlib (and `FriedanQ.Classical`). (b) Clarify that the 2-minute / ~3,000-line figure is for `FriedanQ` (or add the `FriedanQM`/`FriedanMulti` counts).

8. **[Nit] ArXiv-version disclosure omits Jeong–Kim (2023) and Bhatia–Grover (2012)**
   - **File & section:** `QUANTUM.md`, §10.2, §10.3, §10.7; `README.md` ("Quantum Theorem M" novelty).
   - **Problem:** The text candidly notes that Hiai–Lim (2018) and Hiai (2024) were read from their arXiv versions rather than the published journal versions, but the internal literature log shows Jeong–Kim (2023) (`arXiv:2307.15315v1`) and Bhatia–Grover (2012) (`arXiv:1502.04497v1`) were also read from arXiv copies.
   - **Concrete fix:** Add `Jeong–Kim (2023) (arXiv:2307.15315v1)` and `Bhatia–Grover (2012) (arXiv:1502.04497v1)` to the arXiv-version note in `QUANTUM.md §10.7` (or §10.3).

9. **[Nit] `MULTI.md §5.2` Lean map: placement of `0⁰ = 1` and `FriedanR2` vs `FriedanMulti` namespace**
   - **File & section:** `MULTI.md`, §5.2 ("Map to the Lean proof (Theorem R2)").
   - **Problem:** (a) Writes `H_g(P) = log(Σᵢ Pᵢ^g)/(1 − g) (FriedanMulti.renyi, natural logarithm, real powers with 0⁰ = 1)`. Since `g > 0`, `0^g = 0` inside `H_g`; the `0⁰ = 1` convention is actually used in `z_i = ∏_j (X_i^(j))^(a_j)` when `X_i^(j) = 0` and `a_j = 0`. (b) The map table names `theoremR2 (R2Main.lean)` (which is `FriedanMulti.theoremR2`), whereas the surrounding text and `scripts/CheckR2.lean` refer to `FriedanR2.theoremR2` (re-exported via `FriedanMulti/R2.lean`).
   - **Concrete fix:** Clarify that `0^g = 0` for `g > 0` in `H_g` and `0^0 = 1` in `X_i^(j) ^ a_j`, and mention in the table/text that `FriedanMulti/R2.lean` re-exports `FriedanMulti.theoremR2` as `FriedanR2.theoremR2`.

10. **[Nit] Explicit note on `K > 0` in `FriedanQM/Check.lean` documentation**
    - **File & section:** `quantum-lean/README.md` ("Statement check") and `QUANTUM.md §10.5`.
    - **Problem:** `logEuclidean_check`, `product_check`, and `product3_check` use `K := (trace M).re` and `K⁻¹ • M` without asserting `0 < K` in their conclusions. Because `hρ`, `hρ1`, and `has` force `n ≥ 1` and `M.PosDef`, we genuinely have `trace M ∈ ℝ` and `K > 0` (no junk `0⁻¹ = 0`), so the Lean statements are mathematically sound; a brief parenthetical in the docs noting why `K > 0` holds automatically would preempt reader skepticism.
    - **Concrete fix:** Add one sentence in `quantum-lean/README.md` (Statement check) noting that `hρ`, `hρ1`, and `has` force `n ≥ 1` and `M > 0`, so `K = (trace M).re = tr M > 0` and `K⁻¹ • M = M / tr M` has no division-by-zero edge case.

---

### Summary of Checks Across the 7 Review Areas

1. **Lean statements vs claims:**
   - `scripts/CheckR2.lean` / `FriedanMulti.TheoremR2`: Completely faithful and free of junk values. `has` forces `m ≥ 1`; `g > 0` gives `0^g = 0` and `X j 0^g + X j 1^g > 0`; `hK : 0 < z0 + z1` prevents `0/0` and ensures `Z_0^g + Z_1^g > 0`; `g ≠ 1` prevents division by `0`; `0^0 = 1` in `X j i ^ a j` matches the zero-weight convention.
   - `quantum-lean/FriedanQM/Check.lean`: All four check theorems (`hamiltonians_check`, `logEuclidean_check`, `product_check`, `product3_check`) are free of junk values. `vN_eq'` confirms `-(trace (A * cfc Real.log A)).re` equals `vN A` for Hermitian `A` (and every argument here is positive definite with trace 1; `[NeZero n]` is present in `hamiltonians_check`, and `hρ1` + `has` force `n ≥ 1, m ≥ 1` in the others). `prodF_eq_prod` matches left-to-right `List.ofFn` order; `a j = 0` yields `x^0 = 1` on the strictly positive spectrum of `ρ j`; re-indexing `(ρ ∘ σ, a ∘ σ)` validly covers every ordering. Paper-only items (Karcher, §10.3 means, non-faithful states, Prop R1, failure above `2 log 2`) are consistently distinguished (apart from Finding #4).
   - `quantum-lean/FriedanMulti/` port: `Statement.lean` and `Calc.lean` are byte-identical to root; `Induction.lean` and `Main.lean` differ only in the import of `FriedanQ.Classical` and two tactic-level continuity proofs. Statements are completely unchanged.
   - Axioms (`06`): Every checked declaration depends only on `[propext, Classical.choice, Quot.sound]`.

2. **Karcher corollary & §10.3 citations (against `08`):**
   - `QUANTUM.md §10.1` definition of `G_a` matches Hiai (2024) §5 eq. (5.1) verbatim, including `G_{(1-a, a)}(σ, ρ) = σ #_a ρ`.
   - Hiai–Lim (2018) Theorem 4.1 with `μ = ∑ a_j δ_{ρ_j}` and Proposition 3.2 gives `λ(G_a) ≺_log (∏ λ_i(ρ_j)^{a_j})_i = c`, i.e., `(W_m)` with equality at `k = n`. The real-vs-complex caveat (Remark 4.2) and the direct complex route via Hiai (2024) Theorem 5.1 (5.7) at `p = 1` + Step 1 are accurately stated.
   - Transitivity of `≺_wlog` is used correctly. Jeong–Kim (2023) Prop. 3.3 (3.6) at `p = 1` + Remark 3.4, and Bhatia–Grover (2012) Theorem 1 + §3 Remarks 1–2 (`p → 0` limit to LE), all match the verbatim excerpts. Only the equality condition in §10.3 item 3 needs correction (Finding #2).

3. **Licensing:** No new vendored code or dependencies (`FriedanQ/` and `lake-manifest.json` unchanged). The `atlas-lean` notice is preserved in all required places. New code and the `FriedanMulti` port are accurately attributed as Apache-2.0 (modulo Nit #7a).

4. **Novelty wording:** Properly hedged as "NOVEL AS FAR AS SEARCHED" with limitations and full attribution of Step 1 (MOA 6.A.6, 9.H.1.b, Fan 1949, Horn 1950, Hiai–Lim 2018), subject to Should-fix #3 and Nit #8.

5. **Mathematics spot checks:**
   - §10.2 (Step 1 inductions, Step 2 normalization, Step 3, zero weights) and §10.4 Remarks 2, 4, 5, 6, 7 all check out.
   - `MULTI.md §5.2` sinh-sum route for R2 checks out completely: `S(0) = S'(0) = S''(0) = 0` identically; `S'''(0) = 2d(1 - 3d - d^2) ≈ -0.238 < 0` for `d = c - 1`; in `S⁗(s)`, `(c - 1)(3/2)^4 > 1.955 > 1.852 > 3(c - 1/2)^4` and `(c + 3)(1/2)^4 > 0.274 > 0.0002 > (3/2 - c)^4` for `1.3862 < c < 1.3863`, with `3/2 > c - 1/2` and `1/2 > 3/2 - c`, so `S⁗ ≥ 0` term by term on `[0, ∞)`, forcing at most one `- → +` sign change of `S` and hence `Gs ≥ 0` from `Gs(0⁺) = Gs(∞) = 0`; and `2 r^{c+3/2} S(-log r)` expands to the exact 8-term power sum `P(r)`.

6. **Consistency, metadata, and credits:** `.zenodo.json` and `CITATION.cff` abstracts, keywords, and DOIs match identically (fix `cff-version` in Finding #1). AI model credits (Fable 5.2, Gemini 4 Neon, Astra 6.2) and AI-assistance disclosures are consistent across all files, and v1.2 history is preserved without rewriting.

7. **Pre-release housekeeping:** Remember to commit `reviews/v1.3/` and the v1.3 section of `REVIEW-RESPONSES.md` (already referenced in `CHANGELOG.md`, `README.md`, `MULTI.md`, `QUANTUM.md`, and `quantum-lean/README.md`) before tagging `v1.3.0`. (Note: `numerics/multi/quantum_m.py` and its `.out` files were not embedded, so the numbers in `QUANTUM.md §10.6` were verified only for internal consistency.)

---

### Overall Verdict

**READY AFTER FIXES** (fix the `CITATION.cff` blocker and the three should-fix text items; nits optional).

