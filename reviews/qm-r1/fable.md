# fable

**VERDICT: CORRECT** — for the stated scope (faithful states, Theorem QM and both corollaries). No mathematical error found and nothing silently uses m = 2; the issues below are minor and expository. I worked from the text alone: no tools, no Lean or script inspection.

**What I re-derived**

- **m-term Ky Fan.** The top-k eigenvalue sum is a maximum of linear functionals, so it is subadditive over any number of summands. Since a_j ≥ 0, the spectrum of a_j log rho_j is a_j log p^(j) in the same decreasing order. A zero weight contributes the zero matrix and is harmless.
- **m-term Horn.** The induction on (Y_1…Y_{m−1})·Y_m is valid, because the two-factor inequality holds for arbitrary matrices. The bound is symmetric in the factors, so "any ordering" is justified. Scaling by 1/z and then the z-th power is right, and a zero weight gives the factor I.
- **Sorting.** c is decreasing as a product of positive decreasing sequences with nonnegative exponents, so (W_m) is exactly log mu ≺_w log c. Theorem M is applied only to the tuple (p^(1),…,p^(m)), which is a legitimate input, so no rearrangement argument is needed for m ≥ 3.
- **Steps 2–3 of Theorem Q.** I rechecked:
  - the gradient formula ∂_i g = K mu_i [H(Z) − log Z_i];
  - the pair derivative with the t coth t bracket;
  - the two-atom identity 2(2y−1)B_2 = 4d(y), where the coefficients of log y and log(1−y) come out as −4y² and 4(1−y)²;
  - the bound Delta ≥ (1−w)(1−H_2).
  
  All hold and none involves the number of states. MOA 3.A.8 is used in the correct direction.
- **Hamiltonian form.** log rho_{H_j} = −H_j − log Z_j, so M = e^{−H_a}/∏ Z_j^{a_j}, K = Z(H_a)/∏ Z_j^{a_j}, and M/K = rho_{H_a}. Gibbs states are faithful, and every faithful state is Gibbs, so the two forms are equivalent.
- **mu^e trick.** For k > r, e^{k−r} ≤ ∏_{r<i≤k} c_i since e ≤ c_n. Sortedness holds since e ≤ mu_r.
- **Remark (2).** Generalized Hölder with exponents 1/a_j gives sum c_i ≤ 1, after dropping zero-weight indices.

**Issues (all minor)**

1. **Imprecise citation in Step 2.** "Exactly Steps 2–4 of quantum-proof.md" is not quite right: the last sentence of Step 4 there invokes the classical two-state theorem. Only Steps 2–3 plus the weak-majorization half of Step 4 are m-free. Say so, and confirm that the Lean lemma is stated for an arbitrary positive vector c (g(log mu) ≤ g(log c) whenever log mu ≺_w log c), not specialised to c = p^a q^{1−a}. If it is specialised, the "Lean-checked" claim does not transfer.

2. **Zero weights in Theorem M.** Step 3 needs Theorem M with a_j ≥ 0, not a_j > 0. If the Lean statement requires strictly positive weights, add a line: dropping zero-weight indices changes neither c nor the left side, and the remaining weights still sum to 1.

3. **Where sum a_j = 1 is used.** It is used only in Theorem M and in Hölder (K ≤ 1), not in Step 1, Step 2 or the Hamiltonian identity. Worth stating once.

4. **Non-faithful states (outside the theorem proper).**
   - The m-term LE limit is asserted "by Hiai–Petz-type arguments". It is true: sum_j a_j log(rho_j + e) = (log e)·C + D_e with C = sum_j a_j(1 − P_j) ≥ 0 and D_e convergent, so the exponential converges to the compression onto the intersection of the supports of the positive-weight states. But it is unproved here; either prove it or mark the non-faithful LE case as conditional.
   - With a_j = 0 and singular rho_j, the perturbation yields rho_j^0 = I, not the support projection. State this convention.
   - The K = 0 convention and the "limits in a and e need not commute" caveat from the m = 2 file should be repeated.

5. **"Sandwiched (z = a)" is ambiguous for m weights.** With X = rho_1^{a_1/2z} rho_2^{a_2/2z}, X*X = rho_2^{a_2/2z} rho_1^{a_1/z} rho_2^{a_2/2z}, so the sandwiched mean is z = a_1 (the weight of the inner state) and needs a_1 > 0. Also note that for m ≥ 3 different orderings give different spectra, unlike m = 2, so each ordering is a different mean; the theorem covers all of them.

6. **Sorting remark is slightly overstated.** Sortedness of log c is not actually needed in Step 2, since unsorted partial sums are dominated by sorted ones. It is harmless, but the text reads as if it were essential.

7. **Remark (1) scope.** "Maximal at the commuting aligned configuration" is proved only for M satisfying (W_m), not for arbitrary multivariate means. Add that qualifier.

8. **Remark (3), sharpness for m ≥ 3.** Justify it in one line: set a_3 = … = a_m = 0, or duplicate states, to reduce to the m = 2 example.

9. **Karcher/ALM.** Correctly marked as not claimed. The needed direction (Karcher ≺_log LE, then transitivity with the LE bound) is the plausible one, but keep it out of the statement until a source is checked. Nothing comparable is known to me for ALM.

10. **Numerics.** No figures are reported ("see the output file"). Include the minimum deficit and minimum (W_m) slack. Given the m = 2 sandwiched precision artifact, state the precision used for small a_j/z exponents.

**Summary.** The reduction QM ⇐ (W_m) + monotone Schur-convex g + classical Theorem M is sound, and the m-term Ky Fan and Horn extensions are valid. Required fixes are items 1–2 (confirm the form of the cited lemmas) and item 4 (prove or downgrade the non-faithful LE claim).
