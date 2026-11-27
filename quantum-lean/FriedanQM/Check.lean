import FriedanQM.HamiltonianM
import FriedanQM.ProductM

/-!
# Statement check: quantum Theorem M (QUANTUM.md §10)

Restated with fresh literal definitions: `S(A) = -tr(A log A)`, `Z(H) = tr e^{-H}`,
`ρ_H = e^{-H}/Z(H)`; matrix exp/log/powers are the real continuous functional calculus.
-/

open Real Matrix
open scoped ComplexOrder

namespace FriedanQMCheck

open FriedanQ

lemma vN_eq' {d : Type*} [Fintype d] [DecidableEq d] {A : Matrix d d ℂ} (hA : A.IsHermitian) :
    vN A = -(trace (A * cfc log A)).re := by
  have h1 : A * cfc log A = cfc (fun x => x * log x) A :=
    (congrArg (· * cfc log A) (cfc_id' ℝ A hA).symm).trans
      (cfc_mul (fun x => x) log A (fin_cont _ _) (fin_cont _ _)).symm
  have h2 : cfc negMulLog A = -cfc (fun x => x * log x) A :=
    (cfc_congr (fun x _ => by simp [negMulLog])).trans (cfc_neg (fun x => x * log x) A)
  rw [vN, h1, h2, trace_neg, Complex.neg_re]

/-- Friedan's inequality for `m` Hamiltonians. -/
theorem hamiltonians_check (n m : ℕ) [NeZero n] (H : Fin m → Matrix (Fin n) (Fin n) ℂ)
    (hH : ∀ j, (H j).IsHermitian) (a : Fin m → ℝ) (ha0 : ∀ j, 0 ≤ a j) (has : ∑ j, a j = 1) :
    let Z : Matrix (Fin n) (Fin n) ℂ → ℝ := fun H => (trace (cfc Real.exp (-H))).re
    let ρ : Matrix (Fin n) (Fin n) ℂ → Matrix (Fin n) (Fin n) ℂ :=
      fun H => (Z H)⁻¹ • cfc Real.exp (-H)
    let S : Matrix (Fin n) (Fin n) ℂ → ℝ := fun H => -(trace (ρ H * cfc Real.log (ρ H))).re
    let Ha := ∑ j, a j • H j
    let K := Z Ha / ∏ j, Z (H j) ^ a j
    K ^ 2 * S Ha ≤ ∑ j, a j * S (H j) := by
  intro Z ρ S Ha K
  have hHa : Ha.IsHermitian := herm_sum Finset.univ (fun j => a j • H j) (fun j => (hH j).smul_real _)
  have hS : ∀ H : Matrix (Fin n) (Fin n) ℂ, H.IsHermitian → S H = vN (gibbs H) := by
    intro H hH
    rw [vN_eq' (gibbs_posDef hH).1]
    rfl
  rw [hS Ha hHa]
  simp only [hS _ (hH _)]
  exact friedan_hamiltonian_multi H hH a ha0 has

/-- Log-Euclidean mean of `m` faithful states. -/
theorem logEuclidean_check (n m : ℕ) (ρ : Fin m → Matrix (Fin n) (Fin n) ℂ)
    (hρ : ∀ j, (ρ j).PosDef) (hρ1 : ∀ j, (ρ j).trace = 1) (a : Fin m → ℝ) (ha0 : ∀ j, 0 ≤ a j)
    (has : ∑ j, a j = 1) :
    let M := cfc Real.exp (∑ j, a j • cfc Real.log (ρ j))
    let S : Matrix (Fin n) (Fin n) ℂ → ℝ := fun A => -(trace (A * cfc Real.log A)).re
    let K := (trace M).re
    K ^ 2 * S (K⁻¹ • M) ≤ ∑ j, a j * S (ρ j) := by
  intro M S K
  have hM0 : M.IsHermitian := cfc_predicate _ _
  have hM : (K⁻¹ • M).IsHermitian := hM0.smul_real _
  simp only [S]
  rw [← vN_eq' hM]
  simp only [← vN_eq' (hρ _).1]
  exact friedan_LE_multi ρ hρ hρ1 a ha0 has

/-- Product mean of three states, written out: `X = ρ₀^{a₀/2z} ρ₁^{a₁/2z} ρ₂^{a₂/2z}`,
`M = (Xᴴ X)^z`. -/
theorem product3_check (n : ℕ) (ρ : Fin 3 → Matrix (Fin n) (Fin n) ℂ)
    (hρ : ∀ j, (ρ j).PosDef) (hρ1 : ∀ j, (ρ j).trace = 1) (a : Fin 3 → ℝ) (ha0 : ∀ j, 0 ≤ a j)
    (has : a 0 + a 1 + a 2 = 1) (z : ℝ) (hz : 0 < z) :
    let P : Fin 3 → Matrix (Fin n) (Fin n) ℂ := fun j => cfc (fun x : ℝ => x ^ (a j / (2 * z))) (ρ j)
    let X := P 0 * P 1 * P 2
    let M := cfc (fun x : ℝ => x ^ z) (Xᴴ * X)
    let S : Matrix (Fin n) (Fin n) ℂ → ℝ := fun A => -(trace (A * cfc Real.log A)).re
    let K := (trace M).re
    K ^ 2 * S (K⁻¹ • M) ≤ a 0 * S (ρ 0) + a 1 * S (ρ 1) + a 2 * S (ρ 2) := by
  intro P X M S K
  have hM0 : M.IsHermitian := cfc_predicate _ _
  have hM : (K⁻¹ • M).IsHermitian := hM0.smul_real _
  simp only [S]
  rw [← vN_eq' hM, ← vN_eq' (hρ 0).1, ← vN_eq' (hρ 1).1, ← vN_eq' (hρ 2).1]
  have h := friedan_product_multi (m := 2) ρ hρ hρ1 a ha0 (by rw [Fin.sum_univ_three]; exact has) hz
  dsimp only at h
  rw [Fin.sum_univ_three] at h
  exact h

/-- The ordered product of `FriedanQ.prodF` is the list product `R 0 * R 1 * ⋯ * R m`. -/
lemma prodF_eq_prod {d : Type*} [Fintype d] [DecidableEq d] :
    ∀ (m : ℕ) (R : Fin (m + 1) → Matrix d d ℂ), prodF m R = (List.ofFn R).prod
  | 0, R => by simp [prodF]
  | m + 1, R => by
    rw [prodF, prodF_eq_prod m]
    conv_rhs => rw [List.ofFn_succ', List.concat_eq_append, List.prod_append, List.prod_singleton]

/-- Product mean of `m + 1` states in the order given by the index, with the product written as a
list product: `X = ρ₀^{a₀/2z} ρ₁^{a₁/2z} ⋯ ρ_m^{a_m/2z}`, `M = (Xᴴ X)^z`, any `z > 0`. Every other
ordering is the same statement for a re-indexed family `(ρ ∘ σ, a ∘ σ)`. -/
theorem product_check (n m : ℕ) (ρ : Fin (m + 1) → Matrix (Fin n) (Fin n) ℂ)
    (hρ : ∀ j, (ρ j).PosDef) (hρ1 : ∀ j, (ρ j).trace = 1) (a : Fin (m + 1) → ℝ)
    (ha0 : ∀ j, 0 ≤ a j) (has : ∑ j, a j = 1) (z : ℝ) (hz : 0 < z) :
    let X := (List.ofFn fun j => cfc (fun x : ℝ => x ^ (a j / (2 * z))) (ρ j)).prod
    let M := cfc (fun x : ℝ => x ^ z) (Xᴴ * X)
    let S : Matrix (Fin n) (Fin n) ℂ → ℝ := fun A => -(trace (A * cfc Real.log A)).re
    let K := (trace M).re
    K ^ 2 * S (K⁻¹ • M) ≤ ∑ j, a j * S (ρ j) := by
  intro X M S K
  have hM0 : M.IsHermitian := cfc_predicate _ _
  have hM : (K⁻¹ • M).IsHermitian := hM0.smul_real _
  simp only [S]
  rw [← vN_eq' hM]
  simp only [← vN_eq' (hρ _).1]
  have h := friedan_product_multi ρ hρ hρ1 a ha0 has hz
  dsimp only at h
  rw [prodF_eq_prod] at h
  exact h

end FriedanQMCheck

#print axioms FriedanQMCheck.hamiltonians_check
#print axioms FriedanQMCheck.logEuclidean_check
#print axioms FriedanQMCheck.product3_check
#print axioms FriedanQMCheck.product_check
#print axioms FriedanQ.friedan_product_multi
#print axioms FriedanQ.friedan_LE_multi
#print axioms FriedanQ.friedan_hamiltonian_multi
