# astra (328 s)

**Theorem 2 and Proposition A are correct.** The reduction uses the right spectral order and normalizes each spectrum by its own trace. Corollary B is also correct on the parameter domains in the table. Its proof makes one false range assertion at the endpoints, which a restriction to \(0<a<1\) fixes.

The most consequential error is in the Rényi side remarks. The purported open interval for the dimension-independent inequality can be settled by an explicit counterexample for **every \(\gamma>1\)**, including \(\gamma=1.2\). This has no bearing on the Shannon or von Neumann theorem.

## Findings requiring changes

**1. Blocker — QUANTUM.md §6, item 1, “The exact threshold in \((1.2,2\log 2]\) is open.”** The negative search at \(n=2\) supplies no lower bound on a threshold. For unrestricted dimension, the claim is false. Take \(a=\tfrac12\) and, on \(m+2\) atoms, put
\[
 X=\left(\tfrac12,0,\underbrace{\tfrac1{2m},\ldots,\tfrac1{2m}}_{m}\right),
 \qquad
 Y=\left(0,\tfrac12,\underbrace{\tfrac1{2m},\ldots,\tfrac1{2m}}_{m}\right).
\]
Then \(K=\tfrac12\) and \(Z\) is uniform on the last \(m\) atoms. For every \(\gamma>1\),
\[
 H_\gamma(X)=H_\gamma(Y)
 =\frac{\gamma\log 2-\log(1+m^{1-\gamma})}{\gamma-1}
 <\frac{\gamma}{\gamma-1}\log 2,
 \qquad K^2H_\gamma(Z)=\tfrac14\log m.
\]
Choosing \(m>2^{4\gamma/(\gamma-1)}\) gives a strict violation. Small positive perturbations preserve it if faithful examples are desired. Replace the open-threshold sentence with this construction. Retain \(2\log 2\) as the **binary local threshold for the stated perturbation**. If the intended open question concerns binary laws alone, say that the search leaves validity at \(\gamma=1.2\) unresolved even there. The weaker failure claim in the README, changelog and metadata is true.

**2. Should-fix — QUANTUM.md §4, LE bullet, and §2, Corollary B endpoint wording.** The LE bullet concludes without qualification that the range is \(\operatorname{supp}\rho\cap\operatorname{supp}\sigma\). At \(a=0\) the range is \(\operatorname{supp}\sigma\), and at \(a=1\) it is \(\operatorname{supp}\rho\). Start the LE bullet with “Assume \(0<a<1\).” In Corollary B write “At \(a=1\) every mean equals \(\rho\). At \(a=0\) each mean defined in the table equals \(\sigma\).” Distinct pure-state supports already illustrate the warning about the order of limits for LE. The interior LE limit is zero for every interior weight, whereas setting \(a=0\) first gives \(\sigma\).

**3. Should-fix — QUANTUM.md §6, item 3, README side findings, and CHANGELOG.md §1.1.0.** The heading claims failure throughout \(2<\gamma<3\), while the text reports 999 grid points. The interval claim admits a short proof. Multiply the stated quadratic coefficient by the positive factor \(2^\gamma(\gamma-1)/4\). The result is
\[
 f(\gamma)=2^\gamma-2-\gamma(\gamma-1).
\]
It vanishes at \(1,2,3\), and \(f'''(s)=(\log 2)^3 2^s>0\). The quadratic interpolation remainder gives
\[
 f(\gamma)=\frac{f'''(\xi)}{6}(\gamma-1)(\gamma-2)(\gamma-3)<0
 \quad(2<\gamma<3).
\]
Insert this argument and the heading can stand. The grid then serves as a check. On the binary midpoint family the deficit is identically zero at both endpoints of this interval, since \(T_2(p,1-p)=2p(1-p)\) and \(T_3(p,1-p)=\tfrac32p(1-p)\).

**4. Should-fix — QUANTUM.md §6 opening, §8 `side_remarks.py` row, and `out/side_remarks.txt`.** The script does not “reproduce every number in items 1–3 at 50 and at 100 digits.” It has no general-weight sweep, no \(n=3,4,8\) sweep and no evaluation of the Rényi search points giving \(6.52\cdot10^{-10}\) and \(-1.44\cdot10^{-12}\). Those come from the separately named scripts. Also, the embedded 100-digit output omits the grid-maximum line that the script unconditionally prints in both passes. Narrow the reproducibility sentence to the midpoint examples, coefficient grid and rounded-input Tsallis-10 point. Regenerate the archived output or identify the excerpt as abridged.

**5. Should-fix — `chain.py`, the `sl = min(...)` line, and QUANTUM.md §8, `chain.py` row.** The code ranges over `range(1, n)`. It checks the proper partial products and skips the determinant equality, despite the code comment “and det equality.” Thus “all minima \(>0\)” accurately describes the printed numbers, but cannot describe the slack in all of (W). At \(k=n\) the exact slack is zero. Report the minimum for \(1\le k<n\) and separately compute the maximum absolute log-determinant residual. Check positivity of **every** computed eigenvalue first. In particular, `g_vec` silently skips a nonpositive eigenvalue in its entropy sum while including it in \(K\).

**6. Should-fix — `qmp.py`, `mpow` and `mean`, and QUANTUM.md §8, precision pitfall.** `mean(...,'sw')` computes the \(\rho\)-outer ordering. Its spectrum suffices for `chain.py` and `D`, but the returned matrix generally differs from the sandwiched matrix in §1. Implement the displayed ordering for `'sw'`, or document the function as returning an isospectral representative. This matters especially for anyone using it to check the *matrix* limit as \(a\downarrow0\).

The fixed eigenvalue floor in `mpow` can also hide loss of precision before the outer power is taken. For example, a spectral ratio of \(10^{-12}\) raised to \((1-a)/a=49\) becomes \(10^{-588}\). A dense eigensolve at 250 decimal digits need not resolve that scale. Describe 250 digits as the working precision for the reported run. For this check, a nonpositive intermediate eigenvalue on faithful input should trigger a higher-precision retry or a reported failure. The determinant residual from finding 5 provides an independent diagnostic. The specific \(a=0.017\) recovery has no corresponding output in the supplied bundle, and `chain.py` samples \(a\ge0.02\).

**7. Should-fix — README.md, Theorem 2 proof idea and literature bullets, and QUANTUM.md §7.** “The new lemma,” “What is new is …,” and “The only place the quantum question appears” exceed the documented search. Use “We found no earlier statement of this lemma or reduction” and “The only occurrence we found was Friedan’s question.” The limitations in §7 are substantive and consistent with the search record. For precision, describe the Friedan full-text search as covering the nine post-2017 arXiv papers identified in the search. **“Answers Friedan’s quantum question affirmatively” is justified.** It describes the mathematical conclusion, and §1 identifies exactly the LE mean that Friedan asked about.

## Proof audit

| Location | Referee check |
|---|---|
| §1 and §3 Step 1, LE | Substitution of the Gibbs states gives the displayed scalar partition-function factor with weight \(a\) on \(H_1\). Fan’s variational principle gives the upper sums in the required direction. Taking the trace of the logarithm gives equality at \(k=n\). |
| §3 Step 1, Petz, sandwiched and fixed \(z>0\) | \(RT^2R=(RT)(RT)^*\). Horn’s bound on the top singular-value product survives squaring and raising to \(z>0\), yielding \(\prod_{i\le k}p_i^a q_i^{1-a}\). The opposite ordering uses \((RT)^*(RT)\) and has the same spectrum. |
| §3 Step 1, KA | The weight on the second input of \(\sigma\#_a\rho\) is correct. Joint monotonicity gives the \(k=1\) bound. Exterior powers preserve the define-by-congruence formula on faithful matrices, and the largest eigenvalue on \(\Lambda^k\) is the top-\(k\) product. The alternative via Ando–Hiai has the same direction. |
| §3 Steps 2–3 | Differentiating \(-KE+K^2\log K\) gives \(K\mu_i[H(Z)-\log Z_i]\). Subtracting the \(j\)-derivative gives the stated \(t\coth t\) term. In the binary case I obtain \(2(2y-1)B_2=-4y^2\log y+4(1-y)^2\log(1-y)=4d(y)\). At a tie, \(t\coth t\to1\). For the remaining atoms, merging them lowers entropy, and the stated \(\Delta\) bound follows from \(-\log w\ge1-w\) and \(H_2(y)\le\log2<1\). |
| §3 Step 4 | Subtracting the total-sum defect from **the last** coordinate of \(y\) preserves decreasing order and all proper upper sums. Thus \(x\prec v\) and \(v\le y\). Applying \(g\) gives exactly \(K^2H(\mu/K)\le K_c^2H(c/K_c)\), to which Theorem 1 applies. Replacing only the zero tail by \(\varepsilon\le\min(\mu_r,c_n)\) preserves (W), including when the rank-\(r\) product is tight. |
| §4, interior limits | Positive powers give continuity for the three product formulas. The decreasing bounded KA regularizations converge in finite dimension. The projection bounds for KA put its range in both supports. For LE, the kernel perturbation in Hiai–Petz and the paper’s \(\varepsilon I\) perturbation differ in the exponent by \(O(\varepsilon)\) in norm. The upper bound \(A_\varepsilon\le0\) suffices for the stated Duhamel estimate even though the lower spectrum can diverge. The compressed exponential has full range on the intersection. |
| §2 and §4, vanishing trace and endpoints | For the product means at interior weights, trace zero is equivalent to \(RT=0\), which is equivalent to orthogonality of the supports. Distinct nonorthogonal pure states correctly distinguish LE and KA from these means. At \(K=0\), the bound \(0\le K^2S\le K^2\log n\) proves continuity. The normalized regularizations introduce only the common scalar \(1/(1+n\varepsilon)\). For the faithful sandwiched matrix in the displayed ordering, the two Löwner bounds in §1 both tend to \(\sigma\) as \(a\downarrow0\). |

The five remarks in §5 follow with minor wording qualifications below. In particular, I recover the sharpness asymptotic in Remark 2. With \(b=\min(a,1-a)<1/2\) and \(d=1-2b\), one has \(K\sim e^b\) and \(H(Z)\sim d\,e^d\log(1/e)\), where \(e\) is the paper’s small probability. This gives the stated sign and coefficient of the correction to 2. At the midpoint \(Z\) is uniform and the additional \(\log\log(1/e)\) term gives slower convergence.

## Side calculations, citations and release wording

- **Verified — QUANTUM.md §6.** The binary Rényi coefficient is \(8a(1-a)(2\log2-\gamma)\). At the \(n\)-point uniform law, swapping \(1/n\pm e\) at the midpoint gives \(K^2=1-2ne^2+O(e^4)\), \(H_\gamma(X)=\log n-\gamma n e^2+O(e^4)\), and \(H_\gamma(Z)=\log n+O(e^4)\). This proves the stated local threshold \(2\log n\). At Rényi order 2 the closed form, the strict chord inequality \(\log(1+u)>u\log2\), and the value at \(e=1/4\) all agree. The Tsallis midpoint coefficient also checks. The reported Tsallis-10 and Tsallis-2.5 deficits match the displayed outputs. The small difference between the two Tsallis-10 outputs is properly attributed to rounding the search inputs.
- **Should-fix — QUANTUM.md §6 item 2 and the release summaries, if presenting Tsallis-10 as a proved counterexample.** Agreement at 50 and 100 digits is ample for the reported *numerical* sign, but mpmath supplies no certified enclosure. Either label this a numerical counterexample consistently or certify the example cheaply. Since \(a=199/200\), each \(z_i\) is the positive 200th root of the rational \(X_i^{199}Y_i\). Rational bisection followed by interval evaluation of \(T_{10}\) suffices to enclose \(D\) strictly below zero.
- **Nit — QUANTUM.md §§1, 3 and 7, citation precision.** The theorem numbers, pages and DOIs agree with the supplied full-text audit. Fan’s Theorem 1 supplies the variational principle and MOA 9.G.1 the resulting spectral inequality. The attribution to the *proof* of Horn’s Theorem 3 and to MOA 9.H.1 is precise. Ando–Hiai Theorem 2.1’s proof, Lemma 1.3, Corollary 2.3 and p. 118 have the indicated roles. Hiai–Petz Theorem 4.3 gives the stated trace chain at \(p=1\). MOA 3.A.4, 3.A.8 and 5.A.2.b match their uses. Kubo–Ando is appropriately credited for the mean. One distinction worth editing is that Audenaert–Datta (2)–(6) describe the traced quantities and orderings, and (28) states a divergence limit. Attribute the **matrix** limit to the Lie–Trotter product formula underlying (28). My bibliographic comparison is with the supplied audit, without independent DOI resolution.
- **Nit — QUANTUM.md §5 Remarks 2 and 4, and §8 table.** Change the numerical “sup” to “largest value found.” The analytic supremum in the sharpness argument is 2. Qualify the Schur-convexity threshold as dimension-independent, with failure already in dimension two, since \(g_\beta\equiv0\) in dimension one. State Remark 4 for positive vectors when displaying their logarithms, with the entropy comparison extended by continuity to zeros. In the qubit-grid row, the output reports the absolute \(D\) **at the minimizer of \(D/\mathrm{LHS}\)**. It does not establish a separate minimum of absolute-scale \(D\) across the grid. The other quoted rounded extrema agree with the supplied output. In `chain.py`, construct `mp.mpf('0.4')` after setting precision if the row is to use decimal \(0.4\) exactly to working precision. The output exposes the current default-precision rounding.
- **Release status and credits.** README, NOTE, QUANTUM, CHANGELOG, the CFF abstract and the Zenodo description clearly identify Theorem 2 as a paper proof. The checked inputs are identified by name, and the axiom claim is scoped to the classical Lean proof. “In progress separately” makes a present-status claim with no promised completion date or deliverable. The credits distinguish Friedan’s question, fedja’s classical midpoint result, the AI contribution and author responsibility. **Nit — QUANTUM.md opening and README credits.** At publication, make the past-tense claims about completed release reviews and answered reports match the reports actually archived. This review used only the supplied text and did not rerun Lean or the numerical scripts.

**Overall verdict: READY AFTER FIXES.**

