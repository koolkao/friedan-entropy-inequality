# gemini (366 s)

# Pre-Publication Referee Report — `friedan-entropy-inequality` v1.2.0

## Summary of Verification by Review Area

### 1. Lean statements vs. claims

All formal statements in `quantum-lean/FriedanQ/Check.lean`, `quantum-lean/main-statements.lean`, `FriedanMulti/Statement.lean`, and `scripts/CheckMulti.lean` are mathematically faithful to the claimed theorems, with no junk-value traps and only the standard axioms `[propext, Classical.choice, Quot.sound]`:

- **Entropy & functional calculus (`vN`, `Check.lean`):** For Hermitian `A`, `vN_eq` proves `vN A = -(trace (A * cfc Real.log A)).re`. Because `Real.log 0 = 0` and `Real.negMulLog 0 = 0` in Mathlib, and `spectrum ℝ A` is finite (`fin_cont`), this matches $-\mathrm{tr}(A \log A)$ with $0 \log 0 = 0$ for all positive semidefinite matrices.
- **`friedan_question_check` (`FriedanQ/Check.lean`):** Faithful transcription of MathOverflow 138395 as described in `QUANTUM.md` §1 (`[NeZero n]` enforces $n \ge 1$, so $Z(H) = \mathrm{tr}\,e^{-H} > 0$ strictly; $H_a = (1-a)H_0 + aH_1$; $K = Z(H_a)/(Z(H_0)^{1-a} Z(H_1)^a)$; RHS $(1-a)S(H_0) + aS(H_1)$). Using `cfc Real.exp (-H)` matches the matrix exponential on Hermitian matrices and is explicitly documented.
- **`alphaZ_psd_check` / `friedan_alphaZ_psd`:** `hρ1 : ρ.trace = 1` automatically rules out $n = 0$. For $0 < a < 1$ and $z > 0$, all three exponents $a/(2z)$, $(1-a)/z$, $z$ are strictly positive, so the formula matches the $\varepsilon \to 0^+$ limit of Corollary B. At $a = 1$ (resp. $a = 0$), `Real.rpow_zero` (`0 ^ (0 : ℝ) = 1`) makes `cfc (x ↦ x ^ 0) σ = 1` even on singular states, so $M = \rho$ (resp. $M = \sigma$). When $K = 0$, $K^2 S(K^{-1} \bullet M) = 0 \cdot S(0) = 0$, matching Corollary B's convention.
- **`kuboAndo_check` / `friedan_KA`:** `M = σ^{1/2} (σ^{-1/2} ρ σ^{-1/2})^a σ^{1/2}` has weight $a$ on $\rho$ and $1 - a$ on $\sigma$, matching $a S(\rho) + (1-a) S(\sigma)$; `PosDef` ensures all spectra are strictly positive and $K > 0$.
- **`friedan_LE`, `friedan_petz`, `friedan_sandwiched`:** Hypotheses (`PosDef`, `trace = 1`, $0 \le a \le 1$, and $0 < a \le 1$ for sandwiched) and orderings (displayed $\sigma \cdots \rho \cdots \sigma$ for sandwiched) match `QUANTUM.md` §9 and `quantum-lean/README.md`.
- **`check_theoremM`, `check_m2`, `FriedanMulti.TheoremM`:** `∑ j, a j = 1` enforces $m \ge 1$, which with `∀ j, ∑ i, X j i = 1` enforces $n \ge 1$. `Real.rpow` gives $0^0 = 1$, `0 < K` is assumed, `Real.negMulLog` gives $0 \log 0 = 0$, and `check_m2` derives `OMA.S_mo_138395.MainStatement` directly from `FriedanMulti.theoremM`.

Three issues were found here (Findings 1, 3, and 4 below): a mathematical slip in `quantum-lean/README.md`'s explanation of how `alphaZ_psd_check` specializes to the sandwiched mean, a missing `#print axioms Friedan.main_proof` check in `build-and-axioms.txt`, and leftover internal draft references in both Check files.

### 2. Licensing and notices of reused code

- **Vendored `atlas-lean` (`FriedanQ/Vendor/KyFan.lean`):** The upstream copyright header is retained; every single change in `KyFan-diff-vs-upstream-atlas-44517525.diff` (module syntax removal, added `Mathlib.Analysis.Matrix.Spectrum` import, dropping `private` on 9 helper lemmas, adding `ky_fan_eigenvalues₀`) is accurately listed in the header. (The apparent extra `exact add_le_add hAle hBle` at hunk line 500 is just standard `diff` alignment matching the last line of the new theorem against the last line of the original theorem.)
- **Upstream ML notice:** `"Codebase is not intended for use to train, fine-tune, distill, evaluate, or otherwise develop ML models"` is reproduced verbatim in `FriedanQ/Vendor/KyFan.lean`, `quantum-lean/README.md`, and `README.md` (and paraphrased in `CHANGELOG.md`), without misrepresenting its legal status.
- **Gaps:** See Finding 2 (`KyFan.lean`'s retained upstream header points to `"the LICENSE file in the root directory of this source tree"`, which in this repo lacks Meta's ML notice; also verify whether upstream `atlas-lean` at `44517525` has a `NOTICE` file under Apache-2.0 §4(d)) and Finding 10 (metadata-only consumers reading `CITATION.cff`/`.zenodo.json` see pure `Apache-2.0` with no mention of the upstream preamble).
- **`physlib` and manifest pins:** `quantum-lean/lakefile.toml` and `quantum-lean/lake-manifest.json` are completely consistent: exact 40-char SHAs for `Physlib` (`edc607c...`) and `mathlib` (`fc4f59e...`), and all 8 inherited dependencies use public GitHub URLs and exact SHAs. Credits and Apache-2.0 notices are consistent across files.

### 3. Novelty wording

Hedging (`"new as far as we searched"`) is consistent across `README.md`, `MULTI.md` §6, `CITATION.cff`, and `.zenodo.json` for Theorem M, the Index Lemma, and the Rényi results. The maximum-principle reduction is properly attributed to Harvey–Lawson (2009) and explicitly disclaimed. Balsubramani (`arXiv:2606.25042`) is accurately described and placed next to the Rényi results in `MULTI.md` §5.3 and `README.md`. Limitations from `LITERATURE-multi-internal.md` are faithfully summarized in `MULTI.md` §6 and `README.md`. Minor tightening items are in Findings 9 and 10.

### 4. Credits

Contributions of Gemini 4 Neon (elementary Rényi family; Part III carry-over to two-point Rényi; Theorem 1 Part III), Astra 6.2 (analytic proof of $E > 0$ and small-$r$ bound; v1.1 $2q = 1/2$ case), Fable 5.2 (dust family prediction; Remark 3 short $n = 2$ proof), and Claude (development) are credited consistently across `README.md`, `MULTI.md`, `QUANTUM.md`, `CHANGELOG.md`, `CITATION.cff`, and `.zenodo.json`, and the non-human-peer-review disclaimer is clear in the main docs and metadata. However, `quantum-lean/README.md` omits AI-assistance disclosure altogether, and `QUANTUM.md`'s header still reflects only the v1.1 paper proof (Finding 5).

### 5. Paper-vs-Lean labelling

Unmistakable in `README.md`, `MULTI.md`, `QUANTUM.md`, `NOTE.md`, `CHANGELOG.md`, `CITATION.cff`, and `.zenodo.json` that Theorems 1, M, and 2 (faithful states for all five means; PSD states for $\alpha$-$z$) are Lean-checked, while the Rényi results (Proposition R1, Theorem R2), Corollary B for non-faithful log-Euclidean and Kubo–Ando states, and all remarks are paper proofs only. All v1.1 `"not machine-checked"` notices for Theorem 2 have been updated without rewriting the v1.1.0 entry in `CHANGELOG.md`. One minor omission in `README.md`'s bottom `"Machine checking"` bullet is noted in Finding 7.

### 6. Mathematics spot checks

All checked arguments are sound:
- **`MULTI.md` Lemma 1:** Verified ($e^{-1} \approx 0.3679$, $\eta(1 - e^{-1}) \approx 0.2899 > 0.28$, so $H > 0.56 > 1 - \log 2$).
- **`MULTI.md` Lemma 2:** Chain rule for $g(x) = S^2 \log S - ST$ at $S = 1$ gives diagonal $P_i(H + \lambda_i - 1)$ and rank-two $(Ey)^2 + 2(Ey)E[\lambda y]$. Substituting $\lambda_i = d_i + (1 - H)$, $E[d] = 2H - 1$, and $v = y + (Ey)\mathbf{1}$ (invertible via $y = v - (Ev/2)\mathbf{1}$, $Ev = 2Ey$) yields $q = E[dv^2] + (1 - H)(Ev)^2$ exactly. Both cases (A) and (B) forbid negative definiteness on any 2-plane.
- **`MULTI.md` §3 maximum argument:** Perturbation $\varphi_\varepsilon(a) = \varphi(a) + \varepsilon |a|^2$ forces $q_{x(a^*)}(Jb) \le -2\varepsilon|b|^2 < 0$ for all $b \in V_0 \setminus \{0\}$, which implies injectivity of $J$ on $V_0$ and negative definiteness on $J(V_0)$ of dimension $k - 1 \ge 2$, contradicting Lemma 2. (Tiny nit: note $|a^*|^2 \le 1$ on $\Delta_{k-1}$; Finding 11.)
- **`MULTI.md` Proposition R1:** Verified; $K^2 H_\gamma(Z) = (1 - 2q)^2 \log N \to \infty$ while $H_\gamma(X) = H_\gamma(Y) < \frac{\gamma}{\gamma - 1}\log\frac{1}{2q}$ for $\gamma > 1$.
- **`MULTI.md` Lemma R4 analytic proof of $E > 0$:** Verified step by step by hand:
  - $F(e^{-A}) = \ell(A) - \ell(cA)/c - \frac{1}{2}(\tanh(cA/2)/\tanh(A/2) - 1)$ is exact, even in $A$, and analytic through $A = 0$, giving $F(r) = F(1/r)$ and $F'(1/r) = -r^2 F'(r)$.
  - Expansion at $A = 0$: constant $(c-1)(\log 2/c - 1/2)$ vanishes at $c = 2\log 2$, and $A^2$ coefficient $(c-1)(c^2+c-3)/24 > 0$ since $c > 4/3$, so $F(1) = F'(1) = 0$ and $F' < 0$ on $(1-\delta, 1)$.
  - $P(r) := r(1+r)(1+r^c)^2(1-r)^2 F'(r) = r^3 - 3r^2 + (1-r)[c(1+r)^2 - (1-r)^2]r^c + (3r-1)r^{2c}$ is exact.
  - Because $1 < c < 3/2$, the 8 exponents are strictly ordered $c < 2 < c+1 < 2c < 3 < c+2 < 2c+1 < c+3$, with leading term $(c-1)r^c > 0$ as $r \to 0^+$.
  - Rolle induction gives $\le 7$ positive zeros with multiplicity; $r = 1$ accounts for $\ge 3$ (2 from $(1-r)^2$, 1 from $F'(1)=0$); $r \mapsto 1/r$ pairs zeros in $(0,1)$ and $(1,\infty)$ with equal multiplicity, leaving $\le 2$ in $(0,1)$; sign change from $+$ to $-$ forces odd multiplicity, hence exactly 1 simple zero. Thus $F > 0$ and $E > 0$ on $(0,1)$.
  - The interval cross-check small-$r$ bound $E \ge (1 - 1/c)r^c - \frac{3}{2}r^2 > 0$ on $(0, 0.001]$ also checks out.
- **`MULTI.md` §5.3 Hölder rearrangement:** Verified. Hölder gives $\sum_i z_i^q \le \prod_j (\sum_i (X_i^{(j)})^q)^{a_j}$, hence $(1 - q)\Delta \ge q \log K$, yielding $\sum_j a_j H_q(X^{(j)}) \ge H_q(Z) - \frac{q}{1-q}\log(1/K)$ for $0 < q < 1$ and an upper bound on $\Delta$ for $q > 1$; near $K = 1$ the linear coefficient comparison is $q/(1-q)$ vs $2H_q(Z)$.
- **`MULTI.md` §4 Remark 3:** Verified ($\psi'(s) = t / (2\sinh t)$ with $t = \log((1-q)/q)$ is strictly increasing in $s$, so $\psi$ is convex; $z_1 + z_2 = K \le 1$ gives $z_1^2 - z_1 + q^*(1-q^*) = z_1(K - 1) \le 0$, so $z_1 \in [q^*, 1-q^*]$ and $b \in [0, 1]$ exists). Minor scoping nit in Finding 11.

---

## Findings

### Should-Fix

1. **[should-fix] `quantum-lean/README.md` ("What is proved" → "Statement check", paragraph after bullet list)**
   - **Problem:** To justify not restating the sandwiched theorem in `Check.lean`, the text says: *"the sandwiched theorem uses the isospectral ordering σ…ρ…σ, and the α-z formula at z = a with ρ and σ swapped gives it."* That is mathematically false as written: swapping $\rho$ and $\sigma$ in $\mathrm{azM}(a, z, \rho, \sigma) = (\rho^{a/(2z)} \sigma^{(1-a)/z} \rho^{a/(2z)})^z$ at $z = a$ gives $(\sigma^{1/2} \rho^{(1-a)/a} \sigma^{1/2})^a$ (weight $a$ on $\sigma$, wrong exponents), not $(\sigma^{(1-a)/(2a)} \rho \sigma^{(1-a)/(2a)})^a$. To obtain the displayed sandwiched mean you must swap $\rho \leftrightarrow \sigma$ **and** replace $a$ by $1 - a$ (keeping $z = a$, for $0 < a \le 1$).
   - **Concrete fix:** Replace *"with ρ and σ swapped gives it"* with *"at z = a with ρ and σ swapped and a replaced by 1 − a gives it (for 0 < a ≤ 1)"*.

2. **[should-fix] `quantum-lean/FriedanQ/Vendor/KyFan.lean` (header, lines 1–18) and Apache-2.0 §4(d) check**
   - **Problem:** The retained upstream header states *"This source code is licensed under the license found in the LICENSE file in the root directory of this source tree."* In this repository, the root `LICENSE` is a plain Apache-2.0 file without Meta's first-line ML notice, whereas the upstream license copy lives at `FriedanQ/Vendor/LICENSE-atlas-lean` — and the second comment block does not state that path. Separately, none of the docs confirm whether upstream `facebookresearch/atlas-lean` at commit `44517525f25d2f7ce7a99e1bce7567d9583c9c4f` contains a `NOTICE` file (required to be carried forward under Apache-2.0 §4(d) if present).
   - **Concrete fix:** Keep the original Meta header intact, and add one line to the second comment block in `KyFan.lean`: *"A verbatim copy of the upstream LICENSE file is at `FriedanQ/Vendor/LICENSE-atlas-lean` (not the repository root `LICENSE`)."* Before tagging v1.2.0, check whether `atlas-lean` at `44517525` has a `NOTICE` file and, if so, include its attribution notices in `FriedanQ/Vendor/`.

3. **[should-fix] `quantum-lean/FriedanQ/Check.lean` (line 4) and `scripts/CheckMulti.lean` (line 3)**
   - **Problem:** Both public check files contain leftover internal development references: `Check.lean` line 4 has `# Statement check (STRATEGY rule 14)`, and `scripts/CheckMulti.lean` line 3 refers to `(from proof.md, Statement)` (the file is `MULTI.md` in the public repository).
   - **Concrete fix:** Change `Check.lean` line 4 to `# Statement check`, and change `proof.md` to `MULTI.md` in `scripts/CheckMulti.lean` line 3.

4. **[should-fix] `quantum-lean/README.md` ("What is proved") vs. `build-and-axioms.txt`**
   - **Problem:** `quantum-lean/README.md` asserts: *"`#print axioms` gives the same three axioms for `friedan_LE`, `friedan_hamiltonian`, `friedan_alphaZ`, `friedan_petz`, `friedan_sandwiched`, `friedan_alphaZ_psd`, `friedan_KA` and the classical `Friedan.main_proof`."* In `build-and-axioms.txt`, the scratch script `QAx.lean` checked the seven `FriedanQ.friedan_*` theorems and then failed with `Unknown constant OMA.S_mo_138395.main` instead of printing `Friedan.main_proof`. (While `friedan_LE` depends on `Friedan.main_proof`, the logged command did not actually print `Friedan.main_proof`.)
   - **Concrete fix:** Run `#print axioms Friedan.main_proof` in `quantum-lean/` (or add it to `FriedanQ/Check.lean`) before release so the claim is directly backed by the build log.

5. **[should-fix] `quantum-lean/README.md` (missing AI disclosure) and `QUANTUM.md` (header status block)**
   - **Problem:** `quantum-lean/README.md` is a standalone README for a separate Lake project and states *"Everything else in `FriedanQ/` is ours"*, with no AI-assistance disclosure or pointer to the root README's Credits section. Meanwhile, `QUANTUM.md`'s header still only says *"The proof was developed with AI assistance (Claude). Automated AI referees checked it..."* (from v1.1.0), without covering the v1.2 Lean formalization and `reviews/v1.2/`.
   - **Concrete fix:** Add a brief "Credits and AI assistance" sentence to `quantum-lean/README.md` noting that `FriedanQ/` was developed with AI assistance (Claude), checked by automated AI referees (not human peer review), and linking to `../README.md#credits-and-license`. Update the AI/review paragraph in `QUANTUM.md`'s header to cover the v1.2 formalization and `reviews/v1.2/`.

6. **[should-fix] `README.md` ("Theorem 2 (quantum; Lean-checked)" → "Lean" build snippet)**
   - **Problem:** The build snippet shows `$ cd quantum-lean && lake build` without `lake exe cache get`. A user running that command on a fresh clone will trigger a full source build of Mathlib v4.36.0 (hours), unlike the root project snippet above it and `quantum-lean/README.md`, both of which include `lake exe cache get`.
   - **Concrete fix:** Change the command in `README.md` to `cd quantum-lean && lake exe cache get && lake build` (or explicitly note to run `lake exe cache get` first, pointing to `quantum-lean/README.md`).

### Nits

7. **[nit] `README.md` ("Credits and license" → "Machine checking" bullet)**
   - **Problem:** Says *"The Rényi results and the remarks are not machine-checked"*, omitting Corollary B for non-faithful log-Euclidean and Kubo–Ando states (which is explicitly listed as paper-proof-only in the top `"What is machine-checked and what is not"` list).
   - **Concrete fix:** Change to *"The Rényi results, Corollary B for the log-Euclidean and Kubo–Ando means on non-faithful states, and the remarks are not machine-checked."*

8. **[nit] `README.md` ("Theorem 1" → "**Palomar.**" note)**
   - **Problem:** Refers to *"Registration of these proofs with Palomar"* without explaining what Palomar is or linking to it, which will be opaque to external GitHub/Zenodo readers.
   - **Concrete fix:** Add a brief appositive and/or URL (or remove the remark if it is internal roadmap context).

9. **[nit] `README.md` ("Literature and novelty" → "Theorem M and the Rényi results") and `MULTI.md` §6 (first bullet)**
   - **Problem:** Both write *"which was open except at α = ½"* (resp. `a = ½`), phrasing openness as an unqualified fact rather than matching the hedged wording used elsewhere (*"we found no earlier proof for any other interior weight in the sources searched"*).
   - **Concrete fix:** Change to *"for which we found no earlier proof except at α = ½"* (resp. `a = ½`).

10. **[nit] `CITATION.cff` and `.zenodo.json` (`abstract` / `description`)**
    - **Problem:** Two minor compressions in the metadata: (i) *"An additive Hoelder-type lower bound of a different form is due to Balsubramani (arXiv:2606.25042)"* omits the $0 < \gamma < 1$ restriction and slightly compresses the fact that the bound is a rearrangement of Balsubramani's Hölder identity; (ii) both declare `license: Apache-2.0` and mention the vendored `atlas-lean` file without flagging its upstream ML-training preamble for metadata-only readers.
    - **Concrete fix:** Change the Balsubramani sentence to *"For 0 < gamma < 1, an additive Hoelder-type lower bound of a different form follows from Balsubramani's Hoelder identity (arXiv:2606.25042)."* Optionally add a brief parenthetical after `atlas-lean` noting its upstream non-ML-training license notice.

11. **[nit] `MULTI.md` §3 and §4 Remark 3 (minor exposition details)**
    - **Problem:** In §3, `φ(a*) + ε|a*|² ≤ ε` silently uses $|a^*|^2 \le 1$ on $\Delta_{k-1}$. In §4 Remark 3 (Fable 5.2's $n = 2$ proof), $\log(X_1^{(j)} X_2^{(j)})$ assumes positive vectors (boundary $z_1 z_2 = 0$ is trivial since $H(Z) = 0$) and the existence of $b \in [0, 1]$ relies on $z_1 + z_2 = K \le 1$ forcing $z_1 \in [q^*, 1 - q^*]$.
    - **Concrete fix:** Add `(|a*|² ≤ 1 on Δ_{k−1})` in §3, and add one parenthetical in Remark 3 noting positive vectors and that $z_1 + z_2 = K \le 1$ puts $z_1 \in [q^*, 1 - q^*]$, giving $b \in [0, 1]$.

12. **[nit] Release checklist (`CHANGELOG.md`, `README.md`, `MULTI.md`)**
    - **Problem:** All three files already point to `reviews/v1.2/` and `REVIEW-RESPONSES.md` (with v1.2 responses) by Astra 6.2 and Gemini 4 Neon.
    - **Concrete fix:** Ensure `reviews/v1.2/` and the v1.2 section of `REVIEW-RESPONSES.md` are committed and match the actual referee reports before tagging `v1.2.0`.

---

## Overall Verdict

**READY AFTER FIXES.** The mathematics, Lean formalizations, axiom hygiene, paper-vs-Lean separation, and literature attribution are solid; address the six **should-fix** items above (especially Finding 1's sandwiched specialization slip, Finding 2's `KyFan.lean` license-path clarification and upstream `NOTICE` check, and Finding 6's missing `lake exe cache get`) before tagging v1.2.0.

