import FriedanMulti

/-! Independent restatement of Theorem M (from MULTI.md, Statement), checked against `theoremM`. -/

theorem check_theoremM :
    ∀ (n m : ℕ) (X : Fin m → Fin n → ℝ), (∀ j i, 0 ≤ X j i) → (∀ j, ∑ i, X j i = 1) →
      ∀ a : Fin m → ℝ, (∀ j, 0 ≤ a j) → ∑ j, a j = 1 →
        0 < ∑ i, ∏ j, X j i ^ a j →
        (∑ i, ∏ j, X j i ^ a j) ^ 2 *
            (∑ i, Real.negMulLog ((∏ j, X j i ^ a j) / ∑ k, ∏ j, X j k ^ a j)) ≤
          ∑ j, a j * ∑ i, Real.negMulLog (X j i) :=
  FriedanMulti.theoremM

/-- Sanity check: the m = 2 statement of mo-138395 follows from Theorem M. -/
theorem check_m2 : OMA.S_mo_138395.MainStatement := by
  intro n X Y hX0 hXs hY0 hYs α h0 h1 hK
  have := FriedanMulti.theoremM n 2 ![X, Y] (fun j i => by fin_cases j <;> simp [hX0, hY0])
    (fun j => by fin_cases j <;> simp [hXs, hYs]) ![α, 1 - α]
    (fun j => by fin_cases j <;> simp <;> linarith) (by simp)
    (by simpa [Fin.prod_univ_two] using hK)
  simpa [Fin.prod_univ_two, Fin.sum_univ_two, FriedanMulti.entropy, OMA.S_mo_138395.entropy]
    using this

#print axioms check_theoremM
#print axioms check_m2
#print axioms FriedanMulti.theoremM
