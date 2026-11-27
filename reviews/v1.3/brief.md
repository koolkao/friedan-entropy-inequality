PRE-PUBLICATION REFEREE REVIEW OF A RELEASE UPDATE (v1.2.0 -> v1.3.0). You are one of two independent referees and will
not see the other report.

The public repository "friedan-entropy-inequality" (GitHub + Zenodo) is about the entropy inequality of MathOverflow
138395 (D. Friedan, 2013). v1.2.0 had Lean 4 proofs of Theorem 1 (classical), Theorem M (m distributions, root
project, Lean v4.33.1, Mathlib 0df444a) and Theorem 2 (quantum, two states, five means; separate Lake project
`quantum-lean/`, Lean v4.36.0, Mathlib fc4f59e577, physlib edc607c, one vendored atlas-lean file), and the Renyi
results as paper proofs. v1.3.0 adds:
 (1) a Lean proof of Theorem R2 (two-point Renyi, 0 < gamma < 1 and 1 < gamma <= 2 log 2, all m) in the root project
     (`FriedanMulti/R2*.lean`, `FriedanR2.theoremR2`, restated in `scripts/CheckR2.lean`). Its proof of the key
     inequality E > 0 uses a different route from the paper (a sinh sum with S'''' >= 0, suggested by Fable 5.2);
 (2) quantum Theorem M for m faithful density matrices (QUANTUM.md §10): a spectral theorem (Theorem QM, hypothesis
     (W_m): weak log-majorization of spec M by c_i = prod_j p^(j)_i^(a_j)) and corollaries for the log-Euclidean mean
     (with Friedan's Hamiltonian form for m Hamiltonians) and the multivariate product means (X*X)^z. These are
     Lean-checked in `quantum-lean/` (new libraries `FriedanQM` and `FriedanMulti`, a v4.36 port of the root
     project's Theorem M), with statement checks in `quantum-lean/FriedanQM/Check.lean`;
 (3) a PAPER corollary (not Lean) for the weighted Karcher mean, using Hiai-Lim, LAA 553 (2018), Thm 4.1 (and
     Hiai 2024, Thm 5.1) for (W_m), plus remarks on further means that satisfy (W_m) (Jeong-Kim 2023 Prop 3.3;
     Bhatia-Grover 2012); Step 1 (m-term Ky Fan and Horn) credited to MOA 6.A.6 / 9.H.1.b and Fan 1949;
 (4) fixes from three AI referee reports on the draft of §10 (`reviews/qm-r1/`, all CORRECT; responses in the
     REVIEW-RESPONSES.md diff).
The build logs and #print axioms outputs are embedded (06). You may assume Theorems 1, M and 2 (v1.2) are correct.

Embedded: 00 list of new/modified files; 01 diff of README, CHANGELOG, CITATION.cff, .zenodo.json, lakefiles and
quantum-lean/README.md; 02 diff of QUANTUM.md (new §10) and MULTI.md; 03 diff of REVIEW-RESPONSES.md; 04 the Lean
statements (CheckR2.lean, the R2 statement, FriedanQM/Check.lean in full, the main FriedanQM theorem statements and
definitions); 05 the diff of the v4.36 port of FriedanMulti against the root files, the vendored KyFan header and
confirmation that FriedanQ/ and the manifests are unchanged; 06 build and axioms; 07 our internal literature/novelty
report for §10 (not published); 08 verbatim excerpts (pdftotext) of Hiai-Lim 2018, Hiai 2024, Jeong-Kim 2023 and
Bhatia-Grover 2012 at the cited places.

Review as a skeptical referee and report on:
1. Lean statements vs claims (focus). Do the Check files state exactly what README, MULTI.md §5.2 ("Map to the Lean
   proof (Theorem R2)"), QUANTUM.md §10.5 and quantum-lean/README.md say is machine-checked?
   - CheckR2.lean / TheoremR2: the Renyi entropy log(sum P_i^g)/(1-g) with natural log and rpow (0^g = 0 for g > 0,
     0^0 = 1); the range 0 < g, g != 1, g <= 2 log 2; K > 0; weights a_j >= 0 summing to 1; zero entries. Junk values?
   - FriedanQM/Check.lean: hamiltonians_check (Z, Gibbs state, S, H_a, K), logEuclidean_check, product_check (the
     List.ofFn product, ordering, z > 0, m + 1 states) and product3_check. Is S(A) = -re tr(A cfc log A) the von
     Neumann entropy for these Hermitian arguments? K^{-1} smul with K = re tr M; positivity of K is not part of
     the Lean statement - is that handled correctly in the text? Is "any ordering" correctly justified by
     re-indexing? Is anything claimed as Lean-checked that is not (Karcher, §10.3 means, non-faithful states, the
     failure above 2 log 2, Proposition R1), or vice versa?
   - Is the v4.36 port of FriedanMulti (05) a faithful copy (no change to statements)?
2. The Karcher corollary's use of Hiai-Lim (focus). Using 08, check that Hiai-Lim 2018 Thm 4.1 with
   mu = sum_j a_j delta_{rho_j} gives exactly (W_m) with c_i = prod_j lambda_i(rho_j)^(a_j) (Prop 3.2), that the
   real-vs-complex issue is handled honestly (their Remark 4.2; the alternative route via Hiai 2024 Thm 5.1 (5.7)
   with p = 1 plus the LE step), that the definition of the weighted Karcher mean in §10.1 matches theirs, that
   "weak log-majorization is transitive" is used correctly, and that the m = 2 identification
   G_(1-a,a)(sigma, rho) = sigma #_a rho is right. Same for the §10.3 remarks (Jeong-Kim Prop 3.3 (3.6) with p = 1;
   Bhatia-Grover Thm 1 / Remark 1 and the p -> 0 limit; the claim that (W_m) fails for p > 0).
3. Licensing of new code. v1.3 adds no vendored file and no dependency (05). Are the new Lean files, the port and
   the copied numerics correctly described as ours under Apache-2.0? Is the atlas-lean notice still shown where
   needed? Any licence statement that is now inaccurate (e.g. "everything else in FriedanQ/ is ours")?
4. Novelty wording. Given 07, is "NOVEL AS FAR AS SEARCHED" for Theorem QM and its corollaries (m >= 3) accurately
   hedged, with limitations stated, and is Step 1 credited to the literature (MOA 6.A.6 p. 210, 9.H.1.b p. 339, Fan
   1949, Hiai-Lim 2018)? Any overclaim in README, QUANTUM.md §10.7, CHANGELOG or the metadata abstract?
5. Mathematics spot checks where cheap: §10.2 (Step 1 inductions, Step 2 normalization, Step 3, zero weights),
   §10.4 Remarks 2, 4 (factor ordering), 5 (split products), 6 (negative z), 7 (non-faithful), and the R2 Lean-route
   description in MULTI.md (P(r) = 2 r^(c+3/2) S(-log r); S(0) = S'(0) = S''(0) = 0 and S'''' >= 0 imply at most
   one sign change).
6. Consistency and labelling: README vs QUANTUM.md vs MULTI.md vs quantum-lean/README.md vs CHANGELOG vs
   CITATION.cff/.zenodo.json (identical abstracts) - what is Lean-checked and what is paper-only; credits for the AI
   models (Fable 5.2: sinh-sum route; Gemini 4 Neon: split products and negative z; Astra 6.2: the Remark 4
   correction); AI-assistance disclosure; the v1.2 history not rewritten.
7. Anything else in the diff that is false, inconsistent or unclear (build instructions, file tables, numerics).

For each finding give: severity (blocker / should-fix / nit), file and section, the problem, and a concrete fix.
End with an overall verdict: READY TO PUBLISH, READY AFTER FIXES, or NOT READY.
