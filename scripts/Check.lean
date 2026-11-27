import FriedanEntropy

/-!
Independent check. Run with `lake env lean scripts/Check.lean` after `lake build`.

1. The proved theorem has exactly the type of the Left to Solve statement `mo-138395`
   (restated here verbatim from `lefttosolve/mo-138395.statement.lean`).
2. The same inequality restated from the MathOverflow text with `H(P) = -∑ P i * log P i`
   written out (the term `0 * Real.log 0` is `0`, which is the convention `0 log 0 = 0`).
3. The axioms used.
-/

open OMA.S_mo_138395 in
example :
    ∀ (n : ℕ) (X Y : Fin n → ℝ), (∀ i, 0 ≤ X i) → ∑ i, X i = 1 → (∀ i, 0 ≤ Y i) → ∑ i, Y i = 1 →
      ∀ α : ℝ, 0 ≤ α → α ≤ 1 →
        0 < ∑ i, X i ^ α * Y i ^ (1 - α) →
        (∑ i, X i ^ α * Y i ^ (1 - α)) ^ 2 *
            entropy (fun i => X i ^ α * Y i ^ (1 - α) / (∑ j, X j ^ α * Y j ^ (1 - α))) ≤
          α * entropy X + (1 - α) * entropy Y :=
  OMA.S_mo_138395.main

/-- Friedan's inequality `α H(X) + (1 - α) H(Y) ≥ K² H(Z)`, with `H` written out. -/
theorem friedan_check (n : ℕ) (X Y : Fin n → ℝ) (hX : ∀ i, 0 ≤ X i) (hX1 : ∑ i, X i = 1)
    (hY : ∀ i, 0 ≤ Y i) (hY1 : ∑ i, Y i = 1) (α : ℝ) (h0 : 0 ≤ α) (h1 : α ≤ 1)
    (K : ℝ) (hK : K = ∑ i, X i ^ α * Y i ^ (1 - α)) (hKpos : 0 < K)
    (Z : Fin n → ℝ) (hZ : ∀ i, Z i = X i ^ α * Y i ^ (1 - α) / K) :
    K ^ 2 * (-∑ i, Z i * Real.log (Z i)) ≤
      α * (-∑ i, X i * Real.log (X i)) + (1 - α) * (-∑ i, Y i * Real.log (Y i)) := by
  have h := OMA.S_mo_138395.main n X Y hX hX1 hY hY1 α h0 h1 (hK ▸ hKpos)
  have hZ' : Z = fun i => X i ^ α * Y i ^ (1 - α) / (∑ j, X j ^ α * Y j ^ (1 - α)) := by
    funext i; rw [hZ i, hK]
  subst hZ' hK
  simpa [OMA.S_mo_138395.entropy, Real.negMulLog, Finset.sum_neg_distrib, neg_mul] using h

#print axioms OMA.S_mo_138395.main
#print axioms friedan_check
