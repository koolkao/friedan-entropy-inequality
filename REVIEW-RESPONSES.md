# Pre-publication review: responses (friedan-entropy-inequality v1.0.0)

Two automated referee reviews were run separately on 27 November 2026, each tool-free from an empty folder and
neither seeing the other: Astra 6.2 (`codex exec … -s read-only`) and Gemini 4 Neon (`agy --mode plan`). Both used
the same brief (`reviews/brief.md`) and the whole package embedded (`tools/triad_review.py --only astra,gemini`, slug
`friedan-prepub-r1`). Reports: `reviews/{astra,gemini}.md`.

**Verdicts:** Astra: READY AFTER FIXES. Gemini: READY AFTER FIXES. Neither found a blocker. Both re-derived
the Lemma A identity, Lemma B and the Part III calculus, and found them correct. Both judged the statement faithful,
found no junk-value or vacuity issue, and judged `scripts/Check.lean` a genuine restatement.

| # | Finding (who) | Severity | Response |
|---|---|---|---|
| 1 | CITATION.cff / .zenodo.json say "answers MO 138395", but the question also asks about non-commuting Hamiltonians (both) | should-fix | **Fixed.** Both now say "proves the classical (commuting) inequality … Friedan's follow-up question for non-commuting Hamiltonians is not addressed." |
| 2 | "fedja's coordinatewise reduction fails for every α ≠ 1/2" is false at α ∈ {0,1} and only numerical for interior α (both) | should-fix | **Fixed** in README and NOTE §§8–9. The text now says it fails numerically at every weight sampled in [0.05, 0.39] (and at 1 − α by the X ↔ Y symmetry), with an example (α = 0.08, deficit ≈ −6.7·10⁻⁵). It says explicitly that this is numerical, not a proof for every α. (Re-ran `coord.py` and `coord2.py` to confirm.) |
| 3 | README: the submission file is "otherwise identical", but the final wrapper also differs (both) | should-fix | **Fixed.** README now names both differing lines (the import and the final `OMA.solution` wrapper). |
| 4 | Clean-checkout reproducibility not shown: our build reused a compiled Mathlib; disk/time figures unverified (both) | should-fix | **Partly fixed, partly answered.** The manifest has only public GitHub URLs and is the Left to Solve CI's manifest, renamed, with the Mathlib `inputRev` set to the full sha that the lakefile requires. The disk figure is now "7.5 GB in our environment" and the timing is labelled as the local compile time of our two modules. **Not done:** a fresh `lake exe cache get && lake build` in a new clone, which would download a new Mathlib (about 5–8 GB). The standing disk rule forbids that here (41 GB free, and new large downloads are barred). **Orchestrator decision:** do one clean-clone build before tagging, or publish with this caveat. |
| 5 | Lemma-3-style bound Q ≥ Km²/(1−K)[…] needs K < 1 (Astra) | should-fix | **Fixed** (NOTE §5: "for 0 < K < 1, dropping the first two brackets gives …"). |
| 6 | Decimal maxima 0.7618 and 1.023 and the n = 7 fiber counterexample are numerical (Astra) | should-fix | **Fixed.** NOTE §5 labels 0.7618 as numerical and replaces "≈ 1.023" with the exact law Z = (17,1,1,1)/20, V = (51/400)(log 17)² ≈ 1.0235 > 1. NOTE §8 calls the n = 7 example numerical. `notes/paper-proof.md` already said "Numerically". |
| 7 | Novelty wording includes the trivial endpoints ("only a = 1/2 known", "no earlier proof for α ≠ 1/2") (both) | should-fix / nit | **Fixed** in README, CITATION.cff and .zenodo.json. The claim is now: besides the trivial endpoints, α = 1/2 was proved by fedja, and we found no earlier proof for any other interior weight in the sources searched through 26 Nov 2026. |
| 8 | README "the right side is 0" at K = 0 (Astra) | nit | **Fixed:** "the product K² H(Z) has the natural value 0" (README, NOTE §1). |
| 9 | Restrict X_i/Z_i to i ∈ S; "K(s) affine and may vary"; Lemma B's n = 3 dependence is in the deduction, not in the pairwise inequality (Astra) | nit | **Fixed** (NOTE §§4–5). |
| 10 | State 0 < α < 1, K > 0 for the relative-entropy identity (Astra) | nit | **Fixed** (NOTE §9). The corresponding remark in LITERATURE.md is an internal file that is not published. |
| 11 | Stale "No proof … is known to us" in Statement.lean's verbatim header (both) | nit | **Answered and documented.** The header stays verbatim, to keep the minimal diff against the Left to Solve file. README now says that paragraph predates the proof and is historical. |
| 12 | Attribute the earlier model reviews to the draft they reviewed; say they are not human peer review (both) | nit | **Fixed** (README credits; NOTE header): the paper proof was checked by three AI referees and this package by two, and these are not human peer review. |
| 13 | "Real.log 0 = 0 gives 0 log 0 = 0" in Check.lean is imprecise (Gemini) | nit | **Fixed.** The comment now says the term `0 * Real.log 0` is 0. Re-ran `lake env lean scripts/Check.lean`; the axioms are unchanged. |
| 14 | README "uses only Mathlib (about 1,400 lines)" misplaces the line count; "Var_Z(log Z) < 1" where ≤ 1 suffices (Gemini) | nit | **Fixed.** |
| 15 | NOTE §7 should list `case2`, `hasDerivAt_psi`, `hasDerivAt_psi1` (both) | nit | **Fixed.** |
| 16 | Lean comments say "Lemma 5/6" (paper numbering); the file header says "Original proof" with no AI note (Gemini) | nit | **Answered.** The Lean files are kept byte-for-byte as checked (the standalone file differs from the accepted submission only in its first and last lines), so we did not edit comments. NOTE §7 now gives the Lean comment names next to Lemmas C and D. The AI disclosure is in README, NOTE, CITATION.cff and .zenodo.json. |
| 17 | Credit Amir Parvardi (Math.SE 41340) (Gemini) | nit | **Fixed** (README credits). |
| 18 | `.zenodo.json` relation `isSupplementTo` for the MO URL (Gemini) | nit | **Kept.** It matches our earlier records (Kimberling, Gillibert), and 138275 is listed as `references`. |
| 19 | Give the exact Left to Solve checker run (Astra) | nit | **Fixed.** README describes it as a local run of `tools/check.sh` on upstream main `e5ff8eb` plus PR #1491 head `f713b08`, not the hosted CI. |
| 20 | Add the inaccessible TechRxiv candidate to the limitations (Astra) | nit | **Not added.** LITERATURE.md judged it off-topic from its title and abstract. The README's limitations already say that the arXiv and full-text coverage is incomplete. |

## Independent verification by the packaging agent (27 Nov 2026)

- **Pinned check re-run.** `tools/pinned_check.sh` was re-run on `prepared/mo-138395.proof.lean` (sha256 `0bd9ec9e…`)
  in a fresh scratch clone of upstream main `e5ff8eb`, with `gh pr diff 1491` applied. The load was about 9 (rule:
  ≤ 16). Verdict: **accepted**, `'OMA.solution' depends on axioms: [propext, Classical.choice, Quot.sound]`, and lint
  is ok (kind open, polarity proof).
- **Statement bytes.** `statements/mo-138395.lean` at PR #1491 head `f713b08` (GitHub API), the applied diff,
  `work/friedan/lean/statement.lean` and `lefttosolve/mo-138395.statement.lean` all have sha256 `c38007f2…28f1`.
- **Standalone project.** It builds against fc-pinned's compiled Mathlib through symlinked `.lake/packages`, with no
  new download. The build was serialized with the fc-pinned lock and took 3 jobs on top of the cached Mathlib, with
  no warnings. `scripts/Check.lean` prints the three standard axioms for both `OMA.S_mo_138395.main` and
  `friedan_check`.
- **Numerics.** `replay.py` (150 cases, 0 failures), `checkQ.py`, `part3.py`, `n2claims.py`, `red3.py`, `coord.py` and
  `coord2.py` were re-run.

# Pre-publication review: responses (v1.1.0, Theorem 2)

Two automated referee reviews of the v1.1 changes were run separately on 27 November 2026. Each was tool-free, run
from an empty folder, and neither referee saw the other's report: Astra 6.2 (`codex exec … -s read-only`) and Gemini 4
Neon (`agy --mode plan`). Both used `reviews/v1.1/brief.md` (`tools/triad_review.py --only astra,gemini`, slug
`friedan-v11-prepub-r1`). The embedded files were QUANTUM.md, the diff of README/NOTE/CITATION.cff/.zenodo.json,
CHANGELOG.md, `side_remarks.py`, `chain.py`, `qmp.py`, all script outputs, the MathOverflow question and the internal
literature check. Reports: `reviews/v1.1/{astra,gemini}.md`.

**Verdicts:** Astra: READY AFTER FIXES. Gemini: READY AFTER FIXES.
- Both re-derived Steps 1–4, Proposition A and Corollary B and found Theorem 2 correct.
- Both found the paper-proof labelling unmistakable and the "in progress" wording free of promises.
- Both found the citations consistent with the full-text audit.
- Astra marked one finding as a blocker. It was in a side remark (the Rényi threshold), not in Theorem 2.

| # | Finding (who) | Severity | Response |
| --- | --- | --- | --- |
| 1 | §6: "the exact Rényi threshold in (1.2, 2 log 2] is open" is wrong. For every γ > 1 a high-dimensional family (a = ½, X = (½, 0, 1/2m, …), Y = (0, ½, 1/2m, …)) violates the Rényi analogue (Astra). The search at 1.2 gives no lower bound (both) | blocker (Astra) / should-fix (Gemini) | **Fixed.** §6 item 1 now says "false for every γ > 1", with Astra's construction, credited. Our check: the closed form and a direct evaluation of a faithful perturbation, at 50 digits (`side_remarks.py` (4); e.g. γ = 1.2, m = 2²⁵ gives D = −0.327). 2 log 2 is kept as the two-point threshold. Validity for two-point laws at γ = 1.2 is stated as open. README, CHANGELOG and the metadata were updated. |
| 2 | §4 LE bullet lacks 0 < a < 1, so its range claim is false at the endpoints; Corollary B states the sandwiched range too late; the endpoint wording should be explicit; name the operator norm (both) | should-fix | **Fixed.** The bullet is now "LE, 0 < a < 1". Corollary B fixes a in the table's range in its first sentence and says "at a = 1 every mean equals ρ, at a = 0 each mean defined there equals σ". The operator norm is named, and 0 · log σ_ε = 0 is added to the endpoint bullet. |
| 3 | §6 item 3 claims all of 2 < γ < 3 but shows only a grid; f(γ) = 2^γ − 2 − γ(γ − 1) has zeros at 1, 2, 3 and f‴ > 0 (both) | should-fix | **Fixed.** The interpolation-remainder proof was added and credited to both referees. The grid is now only a check. The T₂ and T₃ degeneracy formulas were added. |
| 4 | "side_remarks.py reproduces every number in items 1–3" overstates; the archived 100-digit output looked abridged (Astra) | should-fix | **Fixed.** The sentence now lists exactly what `side_remarks.py` reproduces, and the other numbers name their scripts. The full output is in `out/side_remarks.txt`; the embedded copy had been abridged. |
| 5 | `chain.py` checks only k < n, and its comment claims det equality; nonpositive eigenvalues are skipped silently; z = 0.4 is built at default precision (both) | should-fix / nit | **Fixed.** The script now reports the k < n slack, the maximal log-determinant residual (≤ 7.4·10⁻³³) and the number of cases with a nonpositive computed eigenvalue (0). z is converted at working precision. Re-run; the §8 row was updated. |
| 6 | `qmp.mean('sw')` returns the isospectral ρ-outer ordering, not the displayed one; the eigenvalue floor can hide precision loss; the a = 0.017 anecdote is not archived (Astra) | should-fix | **Fixed.** `qmp.mean('sw')` now computes (σ^t ρ σ^t)^a, and `qlib` documents which ordering each function uses. `chain.py`, `local2.py` and `local3.py` were re-run, with unchanged results. The precision note now calls 250 digits the working precision, names the diagnostics, and says the a = 0.017 run is not archived; its numbers were removed. |
| 7 | Unhedged novelty: "the new lemma", "What is new is", "the only place the quantum question appears"; describe the Friedan search precisely (both) | should-fix | **Fixed** (README, QUANTUM.md §7): "we found no earlier statement of it", "as far as we searched", "the only occurrence we found". The Friedan search is now "25 arXiv papers by title and abstract, full texts of the 9 since 2017". The README limitations now include the title-only screening and the physics phrasings. |
| 8 | The Tsallis γ = 10 sign is numerical (no certified enclosure) (Astra) | should-fix | **Fixed.** `side_remarks.py` (3) encloses D with mpmath interval arithmetic at 60 digits, from exact decimal inputs: D ∈ [−4.6825490691178·10⁻⁷ ± 4·10⁻⁶¹], with a negative upper end. QUANTUM.md, README and CHANGELOG say "certified by interval arithmetic". |
| 9 | Audenaert–Datta eq. (28) is a divergence limit; the matrix limit is Lie–Trotter (both) | nit | **Fixed** (§1). |
| 10 | Remark 2 "sup" should be "largest value found"; the Schur threshold needs n ≥ 2; Remark 4 needs positive vectors; the qubit-grid row misreads the absolute D (Astra, Gemini) | nit | **Fixed.** |
| 11 | CITATION.cff and .zenodo.json reference lists differ; the abstracts omit 0 ≤ a ≤ 1 and the sandwiched range (Gemini) | nit | **Fixed.** Both now list Ando–Hiai, Hiai–Petz, Audenaert–Datta and MOA, and both abstracts state the ranges. |
| 12 | §8 `lidskii.py` row leaves x, l, m undefined (Gemini) | nit | **Fixed.** We also found while re-running that the float sandwiched mean in `lidskii.py` failed at small a. It now samples a ≥ 0.5, like the other float scripts, and was re-run. |
| 13 | Confirm `Friedan.dd_nonneg` exists; commit `reviews/v1.1/` and REVIEW-RESPONSES.md (Gemini, Astra) | nit | **Checked.** `lemma dd_nonneg` is in `namespace Friedan` of `FriedanEntropy/Proof.lean` (line 182). Both files are in the v1.1 commit. |

## Verification by the packaging agent (v1.1)

- Every script in `numerics/quantum/` was run as `python3 -I <script> [args]` (Python 3.13.2, numpy 2.4.6,
  scipy 1.18.0, mpmath 1.3.0), from `/tmp` so that `-I` really excluded the working directory. `qlib.py` and
  `qmp.py` are libraries and were checked to import. The outputs are in `numerics/quantum/out/`, and every number
  quoted in QUANTUM.md §§5, 6 and 8 was read from those files.
- `maxU.py` previously seeded its generator with `hash(ver)`, which Python salts per run. It now uses `zlib.crc32`,
  so its runs are reproducible.
- No second review round was run on the fixes. The fixes either follow the referees' own suggestions (items 1, 3, 9)
  or are wording and script hygiene.
