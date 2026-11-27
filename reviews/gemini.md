# gemini (349 s)

# Pre-Publication Referee Report

## Summary by Review Criterion

1. **Statement faithfulness.** `FriedanEntropy/Statement.lean` (`OMA.S_mo_138395.MainStatement`) faithfully formalizes the classical probability-vector inequality of MathOverflow 138395, and matches `NOTE.md` §1. Quantifying over `n : ℕ` in Lean vs. `n ≥ 1` in `NOTE.md` is logically equivalent because `∑ i : Fin 0, X i = 1` simplifies to `0 = 1`. The hypothesis `0 < K` faithfully reflects Friedan's "so that $Z := \frac{1}{K} X^\alpha Y^{1-\alpha}$ is also a probability measure". `scripts/Check.lean` provides a genuine independent restatement (`friedan_check`): it unfolds `entropy` and `Real.negMulLog` completely to `-∑ i, P i * Real.log (P i)` and introduces `K` and `Z` by their defining equations, while the first `example` verifies exact definitional equality with the Left to Solve signature. One gap is in the metadata (`CITATION.cff`, `.zenodo.json`), which claim to "answer MathOverflow question 138395" without noting that Friedan's follow-up question for non-commuting Hamiltonians is left open (see Finding 1).

2. **Vacuity and junk values.** No vacuity or soundness loophole was found:
   - `n = 0` is impossible under `∑ i, X i = 1`, not a vacuous loophole.
   - For `0 < α < 1`, both exponents `α` and `1 - α` are strictly positive, so `0 ^ α = 0` and `0 ^ (1 - α) = 0` with no ambiguity; `X i, Y i ≥ 0` and `K > 0` ensure no negative bases are ever passed to `Real.rpow` or `Real.log`.
   - For `α ∈ {0, 1}`, Mathlib's `0 ^ 0 = 1` yields `K = 1` and `Z = Y` (resp. `Z = X`), giving equality. The alternative limit reading (`0 ^ 0 = 0`, restricting to the common support) also holds trivially by grouping (`H(X) ≥ K H(Z) ≥ K² H(Z)`), as noted in `Statement.lean` and `notes/paper-proof.md`.
   - Excluding `K = 0` is harmless: `K = 0` occurs only for `0 < α < 1` with disjoint supports, where `K² H(Z)` is naturally `0 ≤ α H(X) + (1 - α) H(Y)`.
   - In `friedan_check`, `0 * Real.log 0 = 0` holds in `ℝ` regardless of `Real.log 0`'s junk value.

3. **Soundness hygiene and reproducibility.** `FriedanEntropy/Proof.lean` and `FriedanEntropy/Statement.lean` contain no `sorry`, `admit`, `axiom`, `native_decide`, `unsafe`, `@[implemented_by]`, or `@[extern]`. The sole `set_option` is a scoped `set_option maxHeartbeats 1000000 in` on `Q3core`, which does not affect soundness. `OMA.S_mo_138395.main` has exact type `OMA.S_mo_138395.MainStatement` (and `Friedan.main_proof` matches it syntactically), depending only on `[propext, Classical.choice, Quot.sound]`. `lefttosolve/` is outside the `FriedanEntropy` library target so `lake build` does not compile the `sorry`'d statement file. However, `lake-manifest.json` was not included in the review bundle and `VERIFICATION.txt` item 3 reused an existing compiled Mathlib rather than testing a clean `lake exe cache get && lake build` (see Finding 4).

4. **Mathematical correctness of `NOTE.md` and alignment with `Proof.lean`.** I re-derived every identity, derivative, sign, and inequality in `NOTE.md` §§1–6 (and `notes/paper-proof.md`):
   - §2: `K² H(z/K) = K Σ η(z_i) + K² log K` checks out.
   - §3: Continuity of `Φ` at `e = 0` (using `K > 0`), strong induction on `|S|`, `kernel_exists`, and the multiplicative descent family `X_i(1 + s u_i), Y_i(1 + s u_i)` check out; `(X(s), Y(s))` remains good on `[-s₂, s₁]` and strictly drops support at both endpoints.
   - §4 (Part I): `Φ(X(s), Y(s)) = Σ [c_i η(v_i) + v_i E_i] - K² log K` with `c_i = w_i - K z_i ≥ w_i - z_i ≥ 0` checks out. (Note that Lean's `partI_concave` applies Jensen directly at the two endpoints rather than proving `ConcaveOn`, which is equivalent for the reduction.)
   - §5 (Part II): `(d²/ds²) Σ η(P_i(1 + s u_i)) = -Σ P'_i t_i²`, `(K² log K)'' = k²(2 log K + 3)`, and `-ψ''(s) = Q = Σ (w'_i - K z'_i) t_i² - 2k Σ z'_i t_i l_i + k²` all have the right signs. In Lemma A, expanding `K(1 - K) Q` matches the sum of the three brackets term-by-term (`-K k² - (1 - K)² k² + k² = K(1 - K) k²`, `P` and `K R - P²` terms cancel), and each bracket is nonnegative (`K = 1` forces `k = 0` and `Q = G ≥ 0`). In Lemma B, `(2 + L²/4)² = 2 L² + (2 - L²/4)² ≥ 2 L²` gives `2 p q (log p - log q)² ≤ (p + q)²`, and summing over the 3 pairs gives `K R - P² ≤ Σ z_i² + Σ_{i<j} z_i z_j = K² - Σ_{i<j} z_i z_j ≤ K²`.
   - §6 (Part III): `ℓ' = σ - 1/2`, `σ' = σ(1 - σ)`, `h' = -t σ(1 - σ)`, `(★)`, Lemma C (`d''(p) = 2 log((1 - p)/p) ≤ 0` on `(1/2, 1)`, `d(1/2) = d(1) = 0`), `Ω' = e^{2ℓ} Δ₀` with `Δ₀(t) = d(σ(t))`, `|w| ≤ α|A| + (1 - α)|B|`, the path `A(u), B(u)` with `q'(u)` and the reduction `L ≥ h(A)`, and Lemma D (`∂Δ/∂b = σ(b)(1 - σ(b)) φ(b)` with `φ` nonincreasing and the sign split at `φ(B)`) all check out completely.
   - §7: Every single Lean declaration named in `NOTE.md` §7 exists in `FriedanEntropy/Proof.lean` under `namespace Friedan` (except `Friedan.main_proof`, explicitly qualified) and performs the exact role stated.

5. **Factual claims across docs/metadata vs. code.** Line count (`1,387` lines vs. "about 1,400 lines"), Mathlib commit `0df444a360eaa60ab8c11dca51a86af692955474`, Lean toolchain `v4.33.1`, axiom output, `Statement.lean` diff, and the `numerics/` file inventory all match `VERIFICATION.txt`. Two factual inaccuracies need fixing: the `lefttosolve/mo-138395.proof.lean` diff claim in `README.md` (Finding 3) and the unqualified "fails for every α ≠ 1/2" claim for fedja's reduction (Finding 2).

6. **Novelty wording, credits, and AI disclosure.** `README.md` and `NOTE.md` §9 hedge novelty appropriately ("we found no earlier proof..." plus an honest limitations list matching `LITERATURE.md`). Credits and AI disclosure (Claude, Gemini 4 Neon, model referees, author responsibility) are clear and prominent. The main novelty/scope overclaims are in `CITATION.cff` and `.zenodo.json` (Finding 1), plus minor endpoint hedging nits.

---

## Findings

### Should-Fix

1. **[should-fix] `CITATION.cff` (`abstract`) and `.zenodo.json` (`description`) — unqualified "answers MathOverflow question 138395" omits the open quantum follow-up**
   - **Problem:** Both files state: *"This answers MathOverflow question 138395 (D. Friedan, 2013)."* However, `mo-138395-question.html` asks two highlighted questions: the classical probability inequality (equivalently commuting Hamiltonians) and a second blockquoted question (*"Does the inequality hold without the assumption that $H_0$ and $H_1$ commute, i.e. in quantum statistical mechanics?"*). `README.md` and `NOTE.md` §1 carefully disclaim the quantum question, but the citation/Zenodo metadata (which are indexed and read standalone) do not.
   - **Fix:** Replace *"This answers MathOverflow question 138395 (D. Friedan, 2013)"* in both `CITATION.cff` and `.zenodo.json` with *"This proves the classical (commuting) inequality of MathOverflow question 138395 (D. Friedan, 2013); Friedan's follow-up question for non-commuting Hamiltonians is not addressed."*

2. **[should-fix] `README.md` ("Literature and novelty"), `NOTE.md` §8 and §9 — "fails for every α ≠ 1/2" is false at `α ∈ {0, 1}` and overstates numerical checks as a universal theorem**
   - **Problem:** `README.md` writes *"fedja's coordinatewise reduction fails for every α ≠ 1/2 (`numerics/coord*.py`)"*, and `NOTE.md` §8–§9 repeat *"fails for α ≠ 1/2"* / *"fails for every α ≠ 1/2"*. First, at `α ∈ {0, 1}` (which satisfy `α ≠ 1/2`), fedja's coordinatewise inequality holds with equality (`K_max = 1`). Second, for `α ∈ (0, 1) \ {1/2}`, neither `NOTE.md` nor Lean contains a proof that the reduction fails for *every* such `α`; the claim cites only numerical scripts (`numerics/coord*.py`), blurring the line between machine-checked/proved results and numerical evidence.
   - **Fix:** Restrict the domain to `α ∈ (0, 1) \ {1/2}`, and either (a) state accurately what the numerics actually show (e.g., *"numerical searches (`numerics/coord.py`, `numerics/coord2.py`) find counterexamples to fedja's coordinatewise reduction across α ∈ (0, 1) \ {1/2} (for instance x = 0.98680, y = 0.0015171, α = 0.077897)"*), or (b) add a short analytic proof in `NOTE.md` if one is known.

3. **[should-fix] `README.md` ("Lean formalization") — inaccurate diff claim for `lefttosolve/mo-138395.proof.lean`**
   - **Problem:** `README.md` states: *"`lefttosolve/mo-138395.proof.lean` is the single-file Left to Solve submission. It imports `OMAStatements.S_mo_138395` and is otherwise identical to `FriedanEntropy/Proof.lean`."* Per `VERIFICATION.txt` item 5, there is a second difference at the end of the file (lines 1386–1387): `lefttosolve/mo-138395.proof.lean` ends with `theorem OMA.solution : type_of% @OMA.S_mo_138395.main := Friedan.main_proof`, whereas `FriedanEntropy/Proof.lean` ends with `/-- ... -/ theorem OMA.S_mo_138395.main : OMA.S_mo_138395.MainStatement := Friedan.main_proof`.
   - **Fix:** Update the sentence in `README.md` to say: *"It differs from `FriedanEntropy/Proof.lean` only in line 1 (`import OMAStatements.S_mo_138395`) and the final wrapper declaration (`theorem OMA.solution : type_of% @OMA.S_mo_138395.main := Friedan.main_proof`)."*

4. **[should-fix] `lake-manifest.json` / `README.md` ("Build") / `VERIFICATION.txt` item 3 — clean-checkout reproducibility not verified**
   - **Problem:** `VERIFICATION.txt` item 3 notes `lake build (reusing a compiled Mathlib 0df444a)`, and `lake-manifest.json` was not included in the review bundle. A third party following `README.md` will run `lake exe cache get`, `lake build`, and `lake env lean scripts/Check.lean` from a fresh clone. Without a clean run, two reproducibility risks remain untested: (i) accidental local path entries in `lake-manifest.json`, and (ii) whether the Mathlib olean cache actually serves commit `0df444a360eaa60ab8c11dca51a86af692955474` on `v4.33.1`.
   - **Fix:** Inspect `lake-manifest.json` to confirm all entries point to public remote URLs, and run the exact three commands from `README.md` in a fresh temporary clone (without reusing `.lake`) before tagging the release and minting the Zenodo DOI.

---

### Nits

5. **[nit] `FriedanEntropy/Statement.lean` (lines 38–39) and `README.md` ("Lean formalization") — stale "No proof … is known to us" in `Statement.lean` header**
   - **Problem:** `FriedanEntropy/Statement.lean` preserves the header docstring from PR #1491 verbatim, including *"No proof or counterexample for general `α` is known to us (November 2026)."* Readers inspecting the proof repository may find this jarring.
   - **Fix:** Keep `Statement.lean` unchanged to preserve the minimal diff against `lefttosolve/mo-138395.statement.lean`, and add one parenthetical sentence in `README.md` right below the diff explaining that the header comment in `Statement.lean` is kept verbatim from PR #1491 (written before the proof was found).

6. **[nit] `README.md` ("Lean formalization" and "Literature and novelty"), `CITATION.cff`, `.zenodo.json` — minor phrasing and endpoint hedges**
   - **Problem:**
     - `README.md`: *"It uses only Mathlib (about 1,400 lines)"* places the line count next to `Mathlib` instead of `Proof.lean` (1,387 lines).
     - `README.md`: *"So we claim only that we found no earlier proof for α ≠ 1/2."* (And similarly `CITATION.cff` *"only the case a = 1/2 ... was known to us"*, `.zenodo.json` *"other a"*.) The endpoints `α ∈ {0, 1}` are trivial and excluded in `NOTE.md` §9.
   - **Fix:** Reword to *"`FriedanEntropy/Proof.lean` (about 1,400 lines) proves ... using only Mathlib"*, and write *"for α ∈ (0, 1) \ {1/2}"* (or add *"besides the trivial endpoints α ∈ {0, 1}"*) consistently across `README.md`, `CITATION.cff`, and `.zenodo.json`.

7. **[nit] `FriedanEntropy/Proof.lean` (Part III section comments `/-! Lemma 5 in probability form. -/` and `/-! Lemma 6. -/`) — paper-proof lemma numbering**
   - **Problem:** These comments use the numbering from `notes/paper-proof.md` (`Lemma 5`, `Lemma 6`) rather than `NOTE.md` (`Lemma C`, `Lemma D`), which can briefly trip a reader following the map in `NOTE.md` §7. Also `NOTE.md` §7 omits `case2` (which bridges `Good` with `|S| = 2` to `two_point`).
   - **Fix:** Optionally update the two comments to `Lemma C` / `Lemma D` (syncing `lefttosolve/mo-138395.proof.lean` if modified), and add `case2` to the `§6 Part III` row of `NOTE.md` §7.

8. **[nit] `FriedanEntropy/Proof.lean` (header, lines 11–12) — "Original proof" without Part III / AI note**
   - **Problem:** The file header states *"Original proof; no external library beyond Mathlib"* without noting AI assistance or the adaptation of Gemini 4 Neon's Part III argument, unlike `README.md`, `NOTE.md`, `.zenodo.json`, and `notes/paper-proof.md`.
   - **Fix:** Add a brief phrase (e.g., *"Developed with AI assistance; see README/NOTE for details"*), keeping `lefttosolve/mo-138395.proof.lean` in sync.

9. **[nit] `README.md` (Proof sketch item 4, Credits) and `NOTE.md` (intro, §1, §8) — minor precision improvements**
   - **Problem:**
     - `README.md` Proof sketch item 4 says *"needs the varentropy bound `Var_Z(log Z) < 1`"* — Lemma A only needs `≤ 1` (and Lemma B proves `< 1` on three positive points).
     - `README.md` and `NOTE.md` say *"Fable, Astra 6.2 and Gemini 4 Neon checked the proof as separate referees"* without stating (as `notes/paper-proof.md` does) that these were informal AI referee passes rather than human peer review.
     - `NOTE.md` §8 mentions a counterexample to fiber concavity at `n = 7` in the bullet for `hess.py, fib3.py, fiber2c.py`, while `notes/paper-proof.md` lists those three scripts only for `n = 3..6`; it is unclear which script produces the `n = 7` counterexample.
     - `scripts/Check.lean` line 8 says *"(Mathlib's `Real.log 0 = 0` gives the convention `0 log 0 = 0`)"* — in fact `0 * Real.log 0 = 0` holds in `ℝ` regardless of `Real.log 0`.
     - `README.md` Credits could also name Amir Parvardi as the asker of Math.SE 41340 alongside Naslund and fedja; and in `.zenodo.json`, `"relation": "references"` is more idiomatic than `"isSupplementTo"` for a MathOverflow URL.
   - **Fix:** Apply these small wording cleanups where convenient.

---

## Overall Verdict

**READY AFTER FIXES**

The theorem statement, mathematical proof (`NOTE.md`), and Lean 4 formalization (`FriedanEntropy/Proof.lean`, `scripts/Check.lean`) are sound, faithful, and well-matched, with no blockers. Addressing the four **should-fix** items—disclaiming the open quantum follow-up in `CITATION.cff` and `.zenodo.json`, accurately qualifying the numerical counterexamples to fedja's coordinatewise reduction, correcting the `lefttosolve/mo-138395.proof.lean` diff description in `README.md`, and verifying a clean `lake exe cache get && lake build` from scratch—will make the repository and Zenodo deposit ready for publication.

