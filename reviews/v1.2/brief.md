PRE-PUBLICATION REFEREE REVIEW OF A RELEASE UPDATE (v1.1.0 -> v1.2.0). You are one of two independent referees and will
not see the other report.

The public repository "friedan-entropy-inequality" (GitHub + Zenodo) is about the entropy inequality of MathOverflow
138395 (D. Friedan, 2013). v1.0.0 had a Lean 4-checked proof of the classical inequality (Theorem 1). v1.1.0 added
Theorem 2 (quantum, five matrix geometric means) as a PAPER PROOF. v1.2.0 adds:
 (1) a Lean 4 proof of Theorem 2 for all five means, in a separate Lake project `quantum-lean/` (Lean v4.36.0, Mathlib
     fc4f59e577, physlib edc607c as a git dependency, and a VENDORED, modified copy of atlas-lean's Ky Fan file, whose
     upstream Apache-2.0 LICENSE begins with the line "Codebase is not intended for use to train, fine-tune, distill,
     evaluate, or otherwise develop ML models");
 (2) Theorem M (m distributions), with a paper proof (MULTI.md §§1-3) and a Lean proof `FriedanMulti.theoremM` in the
     root project (Lean v4.33.1, Mathlib 0df444a);
 (3) Renyi results as PAPER PROOFS, NOT machine-checked (MULTI.md §5): failure for every order > 1 in high dimension
     (Proposition R1), and on two points validity exactly for 0 < gamma <= 2 log 2 (Theorem R2), whose key
     one-variable inequality E(r) > 0 has an analytic proof (a zero count for a sum of 8 real powers).
Three AI referees already checked the mathematics of a draft of MULTI.md (reports summarized in MULTI.md §7). The
build logs and #print axioms outputs are embedded (`build-and-axioms.txt`). You may assume Theorem 1 is correct.

Embedded: the v1.2 diff of the modified files (README.md, QUANTUM.md, NOTE.md, CITATION.cff, .zenodo.json,
CHANGELOG.md, lakefile.toml); new files in full (MULTI.md, quantum-lean/README.md, quantum-lean/FriedanQ/Check.lean,
scripts/CheckMulti.lean, FriedanMulti/Statement.lean, the quantum lakefile and manifest); excerpts of the main
quantum theorem statements; the header of the vendored KyFan.lean, its diff against upstream atlas-lean commit
44517525, and the first lines of the copied atlas LICENSE; and LITERATURE.md (our internal novelty check for Theorem M
and the Renyi results, done against filed full texts; not published).

Review as a skeptical referee and report on:
1. Lean statements vs claims. Do the Check files (quantum-lean/FriedanQ/Check.lean: friedan_question_check,
   alphaZ_psd_check, kuboAndo_check; scripts/CheckMulti.lean: check_theoremM, check_m2) state exactly what README,
   QUANTUM.md §9, MULTI.md and quantum-lean/README.md say is machine-checked? Check each definition: entropy
   -tr(A log A) via cfc, Z(H), Gibbs states, K, the means (orderings, exponents, rpow at 0 with 0^0 = 1), hypotheses
   (faithful vs positive semidefinite, 0 <= a <= 1, 0 < a for sandwiched, z > 0, n >= 1, K > 0), and junk values
   (K = 0 with Lean's 0^-1 = 0, log 0 = 0). Is anything claimed as Lean-checked that is not (e.g. LE/KA for
   non-faithful states, Petz/sandwiched/LE not restated in Check.lean, Proposition A), or vice versa? Is the
   friedan_question_check a faithful transcription of the MathOverflow question as described in QUANTUM.md §1?
2. Licensing and notices of reused code. Is the vendored atlas-lean file handled correctly under Apache-2.0 (section
   4: copy of the license, retained copyright notice, prominent notice of changes, NOTICE file if any)? Is the
   atlas-lean "not intended for use to train ... ML models" line reproduced verbatim and placed where users will see
   it (README, quantum-lean/README.md, file header)? Is anything said about it that misrepresents its legal status?
   Is physlib (a git dependency, not vendored) credited and licensed correctly? Are the manifest pins consistent with
   the lakefile (exact revs, public URLs)?
3. Novelty wording. Given LITERATURE.md, is "new as far as we searched" accurately hedged for Theorem M, the Index
   Lemma and the Renyi results, and are the limitations stated? Is the maximum-principle technique correctly
   attributed (Harvey-Lawson) and not claimed? Is Balsubramani arXiv:2606.25042 (pooling gap; additive Holder bound
   for 0 < q < 1) described accurately and placed next to the Renyi results? Any overclaim ("new", "first",
   "settles", "answers") that the evidence does not support?
4. Credits. Are the contributions of the AI models credited consistently across README, MULTI.md, QUANTUM.md,
   CHANGELOG and the metadata (Gemini 4 Neon: the elementary Renyi counterexample family and the Part III transfer
   idea; Astra 6.2: the analytic proof of E > 0, and in v1.1 the 2q = 1/2 case of the same family; Fable 5.2: the
   dust family and the n = 2 short proof; Claude: development)? Is the AI-assistance disclosure adequate, and is it
   clear that the AI referees are not human peer review?
5. Paper-vs-Lean labelling. Is it unmistakable everywhere that the Renyi results (Proposition R1, Theorem R2) and the
   remarks are NOT machine-checked, while Theorems 1, M and 2 are? Are the v1.1 statements that Theorem 2 was "not
   machine-checked" all updated, without rewriting history (v1.1 CHANGELOG entry)?
6. Mathematics spot checks where cheap: MULTI.md Lemma 2 (Hessian formula and rewriting), the §3 maximum argument,
   Proposition R1, Lemma R4's analytic step (F(r) = F(1/r), the multiplicity count for P), and §5.3's rearrangement
   of the Holder identity.
7. Anything else in the diff that is false, inconsistent between files (README vs MULTI.md vs QUANTUM.md vs metadata),
   or unclear (e.g. the toolchain split, build instructions, the Palomar remark, file tables).

For each finding give: severity (blocker / should-fix / nit), file and section, the problem, and a concrete fix.
End with an overall verdict: READY TO PUBLISH, READY AFTER FIXES, or NOT READY.
