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

# Pre-publication review: responses (v1.2.0: Lean proof of Theorem 2, Theorem M, Rényi results)

Two automated referee reviews of the v1.2 changes were run separately on 27 November 2026, each tool-free from an
empty folder, neither referee seeing the other's report: Astra 6.2 (`codex exec … -s read-only`) and Gemini 4 Neon
(`agy --mode plan`). Both used `reviews/v1.2/brief.md` (`tools/triad_review.py --only astra,gemini`, slug
`friedan-v12-prepub-r1`). The embedded files were the v1.2 diff of README/QUANTUM/NOTE/CITATION.cff/.zenodo.json/
CHANGELOG/lakefile, MULTI.md, `quantum-lean/README.md`, both Check files, `FriedanMulti/Statement.lean`, excerpts of
the quantum theorem statements, the quantum lakefile and manifest, the vendored KyFan header with its diff against
upstream atlas-lean `44517525`, the first lines of the copied atlas LICENSE, the build and axiom logs, and the
internal literature check for MULTI.md. Reports: `reviews/v1.2/{astra,gemini}.md`.

**Verdicts:** Astra: READY AFTER FIXES. Gemini: READY AFTER FIXES. Neither found a blocker. Both judged the Check
files faithful to the claims (including `friedan_question_check` against the MathOverflow question), found no
junk-value issue, re-derived the Index Lemma, the §3 maximum argument, Proposition R1, the zero count in Lemma R4
and the Hölder rearrangement of MULTI.md §5.3, and found them correct.

| # | Finding (who) | Severity | Response |
| --- | --- | --- | --- |
| 1 | `quantum-lean/README.md`: "the α-z formula at z = a with ρ and σ swapped" gives the wrong exponents and weights; the correct specialization is (ρ, σ, a, z) ↦ (σ, ρ, 1 − a, a). The opening paragraph omits "faithful" and 0 < a for sandwiched (both) | should-fix | **Fixed.** The substitution is stated as (σ, ρ, 1 − a, a), 0 < a ≤ 1, which is how `friedan_sandwiched` is proved from `friedan_alphaZ`; the unswapped z = a case is named as the isospectral ordering. The opening paragraph now says faithful states (0 < a ≤ 1 for sandwiched) and adds the positive semidefinite α-z family. |
| 2 | README: "the gap has no interior maximum" is false (all xⱼ equal gives φ ≡ 0); what is used is that the maximum is attained on the relative boundary; cite Harvey–Lawson Prop. 2.4 (Astra) | should-fix | **Fixed** in both README passages: the maximum over a face is attained on its relative boundary, and the ε-perturbed φ has no interior maximum. Harvey–Lawson is cited as Def. 2.1–Prop. 2.4 (README, MULTI.md §3). The MULTI.md Lean-map row now reads "no interior maximum of φ_ε". |
| 3 | The axiom audit ended with an error (`OMA.S_mo_138395.main` unknown in `quantum-lean/`), so the README's claim for `Friedan.main_proof` had no log (both) | should-fix | **Fixed.** The classical theorem in the quantum project is `Friedan.main_proof`; the query was corrected and re-run after the final edits. `reviews/v1.2/build-and-axioms.txt` archives the full final run of both projects, with exit codes: three axioms for all 5 root-project names and all 11 quantum names, including `Friedan.main_proof`. `quantum-lean/README.md` points to it. |
| 4 | Corollary B is stated for an ε-limit, but Lean checks the direct formula; Theorem 2's "K > 0" is not a Lean statement; Proposition A is formalized only for positive spectra (Astra) | should-fix | **Fixed.** QUANTUM.md (Corollary B label and §9 table) and `quantum-lean/README.md` now say that `friedan_alphaZ_psd` checks the direct formula and that its identification with the regularized mean (§4) is a paper argument. `quantum-lean/README.md` explains why K > 0 (each mean of faithful states is positive definite, and trace one forces n ≥ 1). Proposition A is labelled "log form, positive spectra" in QUANTUM.md §9 and the quantum file table. |
| 5 | Novelty: "No work cites MO 138395 or 138275" and "was open except at a = ½" are categorical (both) | should-fix / nit | **Fixed** (README, MULTI.md §6): "Our searches found no publication citing …" and "the only earlier proof at an interior weight that we found was fedja's a = ½ case". |
| 6 | Licence handling: the retained upstream header points to a root LICENSE that here lacks the ML line; confirm the full LICENSE copy and whether atlas-lean has a NOTICE file (Apache §4(d)); "it applies to the vendored file" reads as a legal conclusion (both) | should-fix | **Fixed and checked.** We fetched upstream `LICENSE` and `NOTICE` at commit `44517525` with the GitHub API: our `LICENSE-atlas-lean` is byte-identical (`cmp`), and `NOTICE` exists but has no entry for `KyFan.lean` (so §4(d) requires nothing for this file). The KyFan header now names `FriedanQ/Vendor/LICENSE-atlas-lean` as the LICENSE its upstream header refers to, and records the NOTICE check (comment-only change; rebuilt). "It applies to the vendored file" was removed from both READMEs; `quantum-lean/README.md` now says we reproduce upstream's statement of intended use and draw no further legal conclusion. |
| 7 | Metadata: Theorem M is stated without its hypotheses; R2 "for any number of distributions, exactly for …" can be misread; the Balsubramani bound lacks 0 < γ < 1; metadata readers do not see the atlas ML line (Astra, Gemini) | should-fix / nit | **Fixed** in CITATION.cff and .zenodo.json (identical abstracts): hypotheses of Theorem M, "holds for every number of distributions when 0 < γ ≤ 2 log 2, and fails above 2 log 2 already for two", "for 0 < γ < 1 … follows from the Hölder identity of Balsubramani", and the atlas-lean LICENSE statement in the parenthesis about the vendored file. |
| 8 | MULTI.md §5.3 calls the Hölder bound a "lower bound for the Rényi entropy of a geometric mixture"; it is a lower bound on the pooling gap; say "no lower bound on the Shannon gap" (Astra) | nit | **Fixed** (MULTI.md §§5.3, 6; README). |
| 9 | CHANGELOG suggests the γ > 1 failure is new in v1.2, but v1.1's 2q = ½ family already proved it; add "via the positive dust family" to the Fable credit (Astra) | nit | **Fixed.** The CHANGELOG now says v1.1 already showed it (Astra's family), v1.2 states it as Proposition R1 with Gemini's general family, and the new result is Theorem R2. README credit updated. |
| 10 | Reproducibility details: the "10–20 s" timing; source and date the Palomar claim; "no scoped instances" should be "no scoped norm instances"; `CheckMulti.lean` cites `proof.md`; `Check.lean` cites "STRATEGY rule 14" (Astra, Gemini) | nit / should-fix | **Fixed.** Timing now "under 10 s" per FriedanMulti module (recorded 4.6–7.7 s); Palomar is explained ("a registry of Lean formalizations"; minimum Lean v4.35.0-rc2 when we checked on 27 Nov 2026); wording fixed; both Check-file comments fixed and the files re-run (axioms unchanged). A fresh-clone build remains unverified, as stated in both READMEs (it would need a new Mathlib download). |
| 11 | README quantum build snippet lacks `lake exe cache get` (Gemini) | should-fix | **Fixed.** |
| 12 | `quantum-lean/README.md` has no AI disclosure; QUANTUM.md header covers only v1.1 reviews (Gemini) | should-fix | **Fixed.** Added an "AI assistance and review" section to `quantum-lean/README.md`; the QUANTUM.md header now covers the v1.2 formalization and `reviews/v1.2/`. |
| 13 | README "Machine checking" bullet omits Corollary B for LE/KA (Gemini) | nit | **Fixed.** |
| 14 | MULTI.md §3 uses |a*|² ≤ 1 silently; Remark 3 needs positive vectors and the reason b ∈ [0, 1] exists; "vanishes to second order with a cubic term" is unclear (Gemini, Astra) | nit | **Fixed.** |
| 15 | Commit `reviews/v1.2/` and this section before tagging (Gemini, Astra) | nit | **Done** in the v1.2 commit. |
| 16 | "Finite-dimensional Hamiltonian formulation of MO 138395" is the wording the packet supports (Astra) | nit | **Adopted** in `quantum-lean/README.md`. README and QUANTUM.md say "as written on MathOverflow"; the question itself is about n × n matrices, so we kept that wording. |

## Independent verification by the packaging agent (27 Nov 2026)

- **Builds.** Both projects build with no `sorry` and no errors, reusing compiled packages through symlinked
  `.lake/packages` (no new Mathlib download): the root project against an existing compiled Mathlib `0df444a`, and
  `quantum-lean/` against an existing compiled Mathlib `fc4f59e577` and the existing physlib checkout `edc607c` (both clean
  checkouts at the manifest revisions; the manifest URLs match their remotes). Log: `reviews/v1.2/build-and-axioms.txt`.
- **Sources.** The four `FriedanMulti/` files are byte-identical to those of the development project, and
  `scripts/CheckMulti.lean` differs only in its comment. `FriedanQ/` is identical to its development project except
  the KyFan header comment and the Check-file title. (The development project has since gained draft Lean files for
  Theorem R2; they are not part of this release, and Theorem R2 remains a paper proof.) The vendored KyFan body was diffed
  against upstream at `44517525`: the only changes are those listed in its header.
- **Numerics.** `renyi_E_analytic_check.py`, `index_check.py`, `thmM_random.py`, `renyi_n2.py`,
  `renyi_n2_lemmas.py`, `renyi_dust.py` and `renyi_n2multi.py` were re-run under `python3 -I` (outputs in
  `numerics/multi/out/`). `renyi_E_rigorous.out` is the archived output of the earlier run (498,377 boxes) and was not
  re-run.
- **Citations.** Harvey–Lawson, Bettiol–Kummer–Mendes, van Erven–Harremoës and Ferland were checked on Crossref
  (no update notices); Ferland's title and volume were corrected from Crossref (LAA 38, not 40). arXiv:2606.25042 was
  checked on the arXiv API.

# Referee reports on the draft of QUANTUM.md §10 (quantum Theorem M): responses

Three automated referees read the draft of §10 separately on 27 November 2026, from the text alone: Fable 5.2
(`reviews/qm-r1/fable.md`), Astra 6.2 (`astra.md`) and Gemini 4 Neon (`gemini.md`). In the Astra and Gemini
reports, `proof-clean.md` is the draft of §10 and `quantum-m2.md` is QUANTUM.md as of v1.2 (the draft called it
`quantum-proof.md`). **Verdicts: all three CORRECT**, with minor issues only.

| # | Finding (who) | Response |
| --- | --- | --- |
| 1 | Remark 4: "for m ≥ 3 different orderings give different spectra" is false as written; the spectrum *can* depend on the ordering, and reversing the whole order preserves it (X ↦ X*, each factor Hermitian) (Astra; Gemini: at most 3 distinct spectra for m = 3) | **Fixed** (§10.4, Remark 4). The sentence came from a suggestion in Fable's report (its item 5); it now reads as Astra proposes. |
| 2 | Step 2 cites "Steps 2–4" although the last sentence of Step 4 uses the two-state theorem; confirm that the Lean lemma is stated for arbitrary sorted vectors (Fable) | **Fixed** in the draft before Astra and Gemini read it, and kept in §10.2. `G_le` is stated for arbitrary sorted x ≺_w y; `vecQM` applies it with y = Σⱼ aⱼ log p⁽ʲ⁾. |
| 3 | Zero weights; where Σ aⱼ = 1 is used (Fable) | **Done** (§10.2, "Zero weights"). `FriedanMulti.theoremM` allows aⱼ ≥ 0. |
| 4 | Non-faithful LE: the limit is a compression onto the common support *of the positive-weight states*; state ρ⁰ = I for the product means and the K = 0 convention (Fable, Astra, Gemini) | **Fixed** (§10.4, Remark 7). Non-faithful states remain not claimed for LE and Karcher; for the product means the argument is a paper sketch, and only faithful states are formalized. |
| 5 | "Sandwiched (z = a)" needs a₁ > 0 and the inner-state convention (Fable, Gemini) | **Fixed** (Corollary QM-P and Remark 4). |
| 6 | Sortedness of log c is convenient, not essential (Fable) | **Kept** as stated in §10.2 ("log c is then sorted"); the text no longer suggests it is essential. |
| 7 | Remark 1 holds only for M satisfying (W_m) (Fable) | **Fixed** (§10.4, Remark 1). |
| 8 | Sharpness for m ≥ 3 in one line (Fable) | **Done** (Remark 3). |
| 9 | Karcher mean: keep it out of the statement until a source is checked (Fable); the direction Karcher ≺_log LE is right (Gemini) | **Resolved with a source.** Hiai–Lim 2018, Theorem 4.1 (arXiv v1, read in full; Remark 4.2 for complex matrices) and Hiai 2024, Theorem 5.1 give the log-majorization, so the Karcher case is now Corollary QM-K, labelled as a paper proof that cites them. We checked the quoted statements against the filed full texts. |
| 10 | Report the numbers and the precision (Fable) | **Done** (§10.6), and both outputs were re-run and reproduced byte for byte. |
| 11 | State n, m ≥ 1 explicitly (Gemini) | **Done** (§10.1). |
| 12 | Golden–Thompson wording is loose for m ≥ 3 (Gemini) | **Fixed**: the products are described as those of Araki–Lieb–Thirring-type log-majorizations, and the text says they are not the expressions in Sutter–Berta–Tomamichel's multivariate Golden–Thompson inequality. We make no claim about the naive m-matrix Golden–Thompson inequality. |
| 13 | Split/interleaved products and negative z are covered by the same argument (Gemini) | **Added** as Remarks 5 and 6 of §10.4, credited, not formalized. We checked both: Horn for L factors gives the same c, and (X*X)^{−w} = (YY*)^w with Y = X^{−1}. |
| 14 | The Lean build is on v4.36, not the pinned v4.33.1 CI revision (Astra, Gemini) | **As intended**: quantum Theorem M lives in `quantum-lean/` (v4.36, like Theorem 2), not in the root project. Nothing here is submitted to Left to Solve. |
| 15 | Horn for m factors must not assume Hermitian partial products in Lean (Gemini) | **Confirmed**: `horn_log_multi` applies `horn_subset` (any two square matrices) to the partial product `Y` and the next factor; it assumes only that the factors are invertible, which holds because each ρⱼ^{aⱼ/2z} is positive definite. |
| 16 | (W_m) for the Karcher mean also follows directly by the Λᵏ method (Gemini) | **Noted.** This is how Hiai (2024) and Hiai–Petz (2012) prove it (Yamazaki's inequality plus antisymmetric tensor powers); we cite it and do not re-prove it. |

# Pre-publication review: responses (v1.3.0: Theorem R2 in Lean, quantum Theorem M, Karcher corollary)

Two automated referee reviews of the v1.3 changes were run separately on 27 November 2026, each tool-free from an
empty folder, neither referee seeing the other's report: Astra 6.2 (`codex exec … -s read-only`) and Gemini 4 Neon
(`agy --mode plan`), with the brief `reviews/v1.3/brief.md` (`tools/triad_review.py --only astra,gemini`, slug
`friedan-v13-prepub-r1`). Embedded: the list of new and modified files; the v1.3 diffs of the documentation,
metadata, lakefiles and REVIEW-RESPONSES.md; the Lean statements (`scripts/CheckR2.lean`, the R2 statement,
`quantum-lean/FriedanQM/Check.lean` in full, the main `FriedanQM` statements and definitions); the diff of the v4.36
port of `FriedanMulti`; the vendored KyFan header and confirmation that `FriedanQ/` and both manifests are
unchanged; the build and axiom log; our internal literature report for §10; and verbatim excerpts of Hiai–Lim
2018, Hiai 2024, Jeong–Kim 2023 and Bhatia–Grover 2012 at the cited places. Reports: `reviews/v1.3/{astra,gemini}.md`.

**Verdicts:** Astra: READY AFTER FIXES. Gemini: READY AFTER FIXES. Both judged `check_theoremR2` and the four
`FriedanQMCheck` theorems faithful and free of junk values, the port unchanged in its statements, the use of
Hiai–Lim 2018 (Theorem 4.1, Proposition 3.2, Remark 4.2) and of Hiai 2024 (Theorem 5.1) correct, the §10.3
citations correct, the licensing correct (no new vendored code or dependency), and the R2 Lean route correct
(both re-expanded P(r) = 2r^{c+3/2} S(−log r)).

| # | Finding (who) | Severity | Response |
| --- | --- | --- | --- |
| 1 | `CITATION.cff`: the bump changed `cff-version` (the format version) to 1.3.0 (both) | blocker | **Fixed**: `cff-version: 1.2.0`, `version: 1.3.0`. |
| 2 | §10 opening (and README) say Theorem QM is machine-checked; Lean has only the vector log form for positive output spectra; singular M with tr M > 0 is a paper extension (both) | should-fix | **Fixed** in QUANTUM.md §10 (opening and §10.5 table), README (both lists), CHANGELOG and the abstracts. |
| 3 | Abstracts and CHANGELOG: state K = tr M > 0 as a hypothesis of Theorem QM (M = 0 satisfies (W_m)) (Astra) | should-fix | **Fixed** (identical abstracts in CITATION.cff and .zenodo.json; CHANGELOG). |
| 4 | "No inequality … of any form and for any mean" is too broad (concavity for the arithmetic mixture is textbook); say that the novelty is the entropy bound for m ≥ 3 (both) | should-fix | **Fixed** in QUANTUM.md §10.7, README and the abstracts: for m ≥ 3 we found no earlier upper bound K² S(M/K) ≤ Σⱼ aⱼ S(ρⱼ), or any upper bound by Σⱼ aⱼ S(ρⱼ) for a normalized non-arithmetic mean; the log-majorizations used are published. |
| 5 | Remark 1 suggests every §10.3 mean attains g(log c) on aligned commuting inputs (Astra) | should-fix | **Fixed**: g(log c) is a common upper bound; the LE, product and Karcher means attain it on aligned commuting inputs, the negative-order quasi-arithmetic means can stay below it. |
| 6 | The Lean route proves E ≥ 0 (`Gs_nonneg`), not E > 0; "every step of Theorem R2" overstates, since Theorem R2 includes the failure above 2 log 2 (Astra) | should-fix | **Fixed**: MULTI.md (Lean map and text), README and CHANGELOG say the Lean proof uses E ≥ 0, which suffices, and that strictness is only in the paper proof; the machine-checking bullet now says "the positive-range assertion of Theorem R2". |
| 7 | The release text says the v1.3 reviews are filed and answered, but `reviews/v1.3/` held only the build log (Astra, Gemini) | should-fix | **Done**: both reports are in `reviews/v1.3/` and answered here, in the v1.3 commit. |
| 8 | §10.3 item 3: the equality condition "unless all p⁽ʲ⁾ coincide" is false for commuting, non-aligned states, e.g. diag(3/4, 1/4) and diag(1/4, 3/4) (both) | should-fix (Gemini) / nit (Astra) | **Fixed**: the bound is written in the common eigenbasis, with equality only if all ρⱼ with aⱼ > 0 coincide. |
| 9 | `quantum-lean/README.md`: m states but factors indexed 0…m; `S(H_a)` notation in the statement-check list (both) | nit | **Fixed**: ρ₁ … ρ_m in prose, with a note that Lean indexes by `Fin (m + 1)`; the Hamiltonian check is written with Gibbs states S(ρ_H). |
| 10 | `quantum-lean/README.md` file-table paths; the licence sentence says `FriedanMulti/` uses Ky Fan and physlib (it uses only Mathlib and `FriedanQ.Classical`); the build timing covers only `FriedanQ` (Gemini) | nit | **Fixed** (all three). |
| 11 | README: numerics row, Palomar qualifier (the v4.36 port of Theorem M exists in `quantum-lean/`, R2 is not ported), Astra's ordering correction in the credits (Astra) | nit | **Fixed** (all three). |
| 12 | Disclose that Jeong–Kim 2023 and Bhatia–Grover 2012 were also read in arXiv versions (Gemini) | nit | **Fixed** (QUANTUM.md §10.7, README). |
| 13 | MULTI.md Lean map: 0^g = 0 inside H_g (g > 0) and 0⁰ = 1 only in zᵢ; `theoremR2` vs `FriedanR2.theoremR2` (Gemini) | nit | **Fixed** (conventions). On the name: the theorem is declared in namespace `FriedanR2` in `R2Main.lean` and proves the proposition `FriedanMulti.TheoremR2`; there is no `FriedanMulti.theoremR2` and nothing is re-exported. The table now gives `FriedanR2.theoremR2 : FriedanMulti.TheoremR2`. |
| 14 | Explain why the Check conclusions need not assert K > 0 (Gemini; Astra confirmed there is no 0⁻¹ loophole) | nit | **Added** to `quantum-lean/README.md` (statement check). |
| 15 | The numerics script and outputs were not in the packet, so §10.6 was checked for internal consistency only (both) | — | **Noted.** The packaging agent re-ran `quantum_m.py` (seeds 1–3, 150 trials, 50 digits; seed 1 at 100 digits) and both outputs matched the archived files byte for byte (`cmp`). The flagged lines have W slack below −10⁻⁴⁰ and a positive deficit; that they occur at k = n follows from the determinant identity, which makes (W_m) an equality there, and the 100-digit run has no flagged line. |

## Independent verification by the packaging agent (27 November 2026)

- **Builds.** Both projects build with no errors and no `sorry`, reusing compiled packages through symlinked
  `.lake/packages` (Mathlib `0df444a` for the root project; Mathlib `fc4f59e577` and physlib `edc607c` for
  `quantum-lean/`; all clean checkouts at the manifest revisions). `#print axioms` gives only propext,
  Classical.choice and Quot.sound for all 7 root-project names and all 16 quantum names, including the 4 new Check
  theorems and the ported `FriedanMulti.theoremM`; a scratch file importing both `FriedanQ` and `FriedanQM` shows
  there are no name clashes. Log: `reviews/v1.3/build-and-axioms.txt`. A source scan finds no `sorry`, `admit`,
  `native_decide`, `axiom`, `unsafe`, `implemented_by` or `extern` in our Lean files.
- **Fresh clone.** See the end of `reviews/v1.3/build-and-axioms.txt`: the committed tree was cloned into scratch,
  the compiled packages were copied in (APFS clones, `cp -cR`; nothing downloaded), and both projects were built
  and checked there.
- **Sources.** `FriedanMulti/R2*.lean` are the development files with comment-only changes (lemma numbers aligned
  with MULTI.md, internal file references removed); `scripts/CheckR2.lean` differs only in its comment.
  `quantum-lean/FriedanQM/` is the development project's code with comment-only changes, plus `prodF_eq_prod` and
  `product_check` (the general m-state product check, new in this release) and two extra `#print axioms` lines in
  `Check.lean`. `quantum-lean/FriedanMulti/` differs from the root files only as listed in `quantum-lean/README.md`.
  `FriedanQ/` is unchanged since v1.2.
- **Citations.** The quoted statements of Hiai–Lim 2018 (Theorem 4.1, Proposition 3.2, Remark 4.2), Hiai 2024
  (§5, eq. (5.1), Theorem 5.1), Jeong–Kim 2023 (Proposition 3.3, Remark 3.4) and Bhatia–Grover 2012 (Theorem 1,
  §3 Remarks 1–2) were checked by the packaging agent against the filed arXiv full texts. The DOIs of these four
  and of Lim–Pálfia 2012 and Sutter–Berta–Tomamichel 2017 were checked on Crossref (no update or retraction notice).
