import FriedanMulti.R2

/-! Independent restatement of Theorem R2 (MULTI.md §5.2), checked against `theoremR2`. -/

theorem check_theoremR2 :
    ∀ (m : ℕ) (X : Fin m → Fin 2 → ℝ), (∀ j i, 0 ≤ X j i) → (∀ j, X j 0 + X j 1 = 1) →
      ∀ a : Fin m → ℝ, (∀ j, 0 ≤ a j) → ∑ j, a j = 1 →
      ∀ g : ℝ, 0 < g → g ≠ 1 → g ≤ 2 * Real.log 2 →
        0 < (∏ j, X j 0 ^ a j) + ∏ j, X j 1 ^ a j →
        ((∏ j, X j 0 ^ a j) + ∏ j, X j 1 ^ a j) ^ 2 *
            (Real.log (((∏ j, X j 0 ^ a j) / ((∏ j, X j 0 ^ a j) + ∏ j, X j 1 ^ a j)) ^ g +
              ((∏ j, X j 1 ^ a j) / ((∏ j, X j 0 ^ a j) + ∏ j, X j 1 ^ a j)) ^ g) / (1 - g)) ≤
          ∑ j, a j * (Real.log (X j 0 ^ g + X j 1 ^ g) / (1 - g)) := by
  intro m X hX0 hXs a ha0 has g hg0 hg1 hgc hK
  have := FriedanR2.theoremR2 m X hX0 (fun j => by rw [Fin.sum_univ_two]; exact hXs j) a ha0 has g
    hg0 hg1 hgc (by rw [Fin.sum_univ_two]; exact hK)
  simpa [FriedanMulti.renyi, Fin.sum_univ_two] using this

#print axioms check_theoremR2
#print axioms FriedanR2.theoremR2
