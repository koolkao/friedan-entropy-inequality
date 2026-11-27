PRE-PUBLICATION REFEREE REVIEW (you are one of two independent referees; you will not see the other report).

We are about to publish a GitHub repository + Zenodo record "Friedan's generalized entropy inequality: proof for all
weights, with a Lean 4 formalization". It claims a proof, machine-checked in Lean 4 / Mathlib (Lean v4.33.1, Mathlib
0df444a), of the inequality of MathOverflow 138395 (D. Friedan, 2013) for all n and all alpha in [0,1]:
alpha H(X) + (1-alpha) H(Y) >= K^2 H(Z), z_i = X_i^alpha Y_i^(1-alpha), K = sum z_i, Z = z/K. Only alpha = 1/2 was
known (fedja, MO 138275). All package files are embedded below (Proof.lean is split into two parts only for
embedding), plus the MathOverflow question text, the literature-check notes (LITERATURE.md) and a log of the checks we ran
(VERIFICATION.txt).

Please review the WHOLE package as a skeptical referee and report on:
1. Statement faithfulness: Lean statement (FriedanEntropy/Statement.lean, identical to the Left to Solve statement
   mo-138395 up to turning the sorry'd theorem into a def) vs the NOTE.md statement vs the MathOverflow question.
   Are the hypotheses (probability vectors on Fin n, 0 <= alpha <= 1, K > 0) and the conclusion exactly the question?
   Any weakening or strengthening? Is scripts/Check.lean a genuine independent restatement?
2. Vacuity and junk values: Real.rpow with 0^0 = 1 (and 0^alpha for alpha > 0), the K > 0 hypothesis, Lean's x/0 = 0
   and log 0 = 0, n = 0. Could any convention make the Lean theorem easier than the math question, or vacuous?
3. Soundness hygiene: sorry/axioms/native_decide/set_option, whether OMA.S_mo_138395.main really has type
   MainStatement, whether the final theorem depends on anything suspicious; anything in the lakefile/manifest that would
   stop a third party from reproducing the build.
4. Mathematical correctness of NOTE.md as a write-up of the formalized proof (Parts 0-III, Lemmas A-D, the identity
   K(1-K)Q = ..., the pairwise varentropy bound, the logit calculus). Check the identities and signs yourself. Does
   NOTE.md accurately describe what the Lean code does (compare with the declarations it names in section 7)?
5. README/NOTE/CITATION.cff/.zenodo.json claims vs code: every factual claim (line counts, axioms, build steps,
   disk, file list, what is checked by Lean vs numerics, Left to Solve status) must be true.
6. Novelty wording: given LITERATURE.md, is "we found no earlier proof for alpha != 1/2" accurately hedged? Any
   overclaim (e.g. "answers", "first", "open") or missing limitation? Are credits and the AI disclosure adequate?

For each finding give: severity (blocker / should-fix / nit), file and line or section, the problem, and a concrete fix.
End with an overall verdict: READY TO PUBLISH, READY AFTER FIXES, or NOT READY.
