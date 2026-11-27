PRE-PUBLICATION REFEREE REVIEW OF A RELEASE UPDATE (v1.0.0 -> v1.1.0). You are one of two independent referees and will
not see the other report.

The public repository "friedan-entropy-inequality" (GitHub + Zenodo) has v1.0.0, which contains a Lean 4-checked proof of
the CLASSICAL inequality of MathOverflow 138395 (D. Friedan, 2013): a H(X) + (1-a) H(Y) >= K^2 H(Z) for probability
vectors (Theorem 1). Version 1.1.0 adds THEOREM 2, the QUANTUM (non-commuting) case, as a PAPER PROOF THAT IS NOT
MACHINE-CHECKED: for faithful density matrices, a S(rho) + (1-a) S(sigma) >= K^2 S(M/K), K = tr M, for five weighted
geometric means (log-Euclidean = Friedan's own question; Petz; sandwiched; alpha-z; Kubo-Ando), plus a spectral form
(Proposition A), a non-faithful extension (Corollary B) and side remarks on Renyi/Tsallis analogues.

Embedded below: the v1.1 diff of the modified files (README.md, NOTE.md, CITATION.cff, .zenodo.json), the new files
in full (QUANTUM.md, CHANGELOG.md, the key scripts numerics/quantum/side_remarks.py, chain.py, qmp.py, and their
outputs), the MathOverflow question text, and LITERATURE.md (our internal novelty and citation check, done against
the filed full texts; not published). You may assume Theorem 1 and Lemma C of NOTE.md (d(p) = p eta(p) - (1-p)
eta(1-p) >= 0 on [1/2, 1]) are correct; they are Lean-checked.

Review as a skeptical referee, recomputing doubtful steps by hand, and report on:
1. Claims vs proof: is every step of QUANTUM.md §3-§4 correct (Step 1 log-majorizations for each mean, with the
   right direction and ordering; Steps 2-3 derivative and pair-lemma algebra; Step 4 weak-majorization argument and
   the normalization by each side's own trace; zero eigenvalues; Corollary B: existence of each epsilon-limit,
   especially the LE limit via Hiai-Petz Lemma 4.1 plus the Duhamel remark, the KA range argument, the K = 0
   discussion, the endpoints a in {0,1}, the sandwiched a -> 0+ limit)? Does each stated result (Theorem 2,
   Proposition A, Corollary B, Remarks 1-5) say exactly what is proved, no more?
2. "Paper proof" labelling: is it unmistakable everywhere (README, QUANTUM.md, CHANGELOG, CITATION.cff,
   .zenodo.json) that Theorem 2 is NOT machine-checked and that only Theorem 1 (and Lemma C) are Lean-checked? Is the
   "Lean formalization in progress" wording free of promises?
3. Novelty wording: given LITERATURE.md, is "novel as far as we searched" accurately hedged and are the limitations
   stated? Any overclaim ("new", "first", "answers") that the search does not support? Are credits and the AI
   disclosure adequate?
4. Citation accuracy: theorem numbers, pages, DOIs, and what each cited source is claimed to contain (Fan 1949 Thm 1
   / MOA 9.G.1; Horn 1950 Thm 3 and MOA 9.H.1; Ando-Hiai 1994 Thm 2.1, Lemma 1.3, Cor 2.3, p. 118; Hiai-Petz 1993
   Lemma 4.1, Thm 4.3; Audenaert-Datta 2015 eqs (2)-(6), (28); MOA 3.A.4, 3.A.8, 5.A.2.b; Kubo-Ando 1980).
5. Side remarks (QUANTUM.md §6): are they correctly labelled as remarks, are the analytic parts (second-order
   coefficients, the closed-form Renyi-2 counterexample, log(1+u) > u log 2 on (0,1)) right, are the numbers
   consistent with the embedded script outputs, and is the stated precision adequate for each claim?
6. Anything else in the diff that is false, inconsistent between files, or unclear (e.g. statements in README vs
   QUANTUM.md, the numerics table vs the outputs).

For each finding give: severity (blocker / should-fix / nit), file and section, the problem, and a concrete fix.
End with an overall verdict: READY TO PUBLISH, READY AFTER FIXES, or NOT READY.
