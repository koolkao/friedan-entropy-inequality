import FriedanQ.KAMain

/-!
# Statement check

Friedan's question restated from the MO 138395 text with fresh, literal definitions:
`Z(H) = tr e^{-H}`, `ρ_H = e^{-H}/Z(H)`, `S(H) = -tr(ρ_H log ρ_H)`,
`H_a = (1-a) H₀ + a H₁`, `K = Z(H_a)/(Z(H₀)^{1-a} Z(H₁)^a)`; claim `(1-a) S(H₀) + a S(H₁) ≥ K² S(H_a)`.
Matrix exponential/logarithm are the (real) continuous functional calculus on Hermitian matrices.
-/

open Real Matrix
open scoped ComplexOrder

namespace FriedanQ

/-- `-tr(A log A)` equals our `vN A` for Hermitian `A`. -/
lemma vN_eq {d : Type*} [Fintype d] [DecidableEq d] {A : Matrix d d ℂ} (hA : A.IsHermitian) :
    vN A = -(trace (A * cfc log A)).re := by
  have h1 : A * cfc log A = cfc (fun x => x * log x) A :=
    (congrArg (· * cfc log A) (cfc_id' ℝ A hA).symm).trans
      (cfc_mul (fun x => x) log A (fin_cont _ _) (fin_cont _ _)).symm
  have h2 : cfc negMulLog A = -cfc (fun x => x * log x) A :=
    (cfc_congr (fun x _ => by simp [negMulLog])).trans (cfc_neg (fun x => x * log x) A)
  rw [vN, h1, h2, trace_neg, Complex.neg_re]

theorem friedan_question_check (n : ℕ) [NeZero n] (H₀ H₁ : Matrix (Fin n) (Fin n) ℂ)
    (h₀ : H₀.IsHermitian) (h₁ : H₁.IsHermitian) (a : ℝ) (ha0 : 0 ≤ a) (ha1 : a ≤ 1) :
    let Z : Matrix (Fin n) (Fin n) ℂ → ℝ := fun H => (trace (cfc Real.exp (-H))).re
    let ρ : Matrix (Fin n) (Fin n) ℂ → Matrix (Fin n) (Fin n) ℂ :=
      fun H => (Z H)⁻¹ • cfc Real.exp (-H)
    let S : Matrix (Fin n) (Fin n) ℂ → ℝ := fun H => -(trace (ρ H * cfc Real.log (ρ H))).re
    let Ha := (1 - a) • H₀ + a • H₁
    let K := Z Ha / (Z H₀ ^ (1 - a) * Z H₁ ^ a)
    K ^ 2 * S Ha ≤ (1 - a) * S H₀ + a * S H₁ := by
  intro Z ρ S Ha K
  have hHa : Ha.IsHermitian := (h₀.smul_real _).add (h₁.smul_real _)
  have hS : ∀ H : Matrix (Fin n) (Fin n) ℂ, H.IsHermitian → S H = vN (gibbs H) := by
    intro H hH
    rw [vN_eq (gibbs_posDef hH).1]
    rfl
  rw [hS Ha hHa, hS H₀ h₀, hS H₁ h₁]
  exact friedan_hamiltonian H₀ H₁ h₀ h₁ ha0 ha1

/-- PSD α-z statement restated inline (no scoped norm instances open in this file). -/
theorem alphaZ_psd_check {n : ℕ} (ρ σ : Matrix (Fin n) (Fin n) ℂ) (hρ : ρ.PosSemidef)
    (hσ : σ.PosSemidef) (hρ1 : ρ.trace = 1) (hσ1 : σ.trace = 1) (a z : ℝ) (ha0 : 0 ≤ a)
    (ha1 : a ≤ 1) (hz : 0 < z) :
    let M := cfc (fun x : ℝ => x ^ z)
      (cfc (fun x : ℝ => x ^ (a / (2 * z))) ρ * cfc (fun x : ℝ => x ^ ((1 - a) / z)) σ *
        cfc (fun x : ℝ => x ^ (a / (2 * z))) ρ)
    let S : Matrix (Fin n) (Fin n) ℂ → ℝ := fun A => -(trace (A * cfc Real.log A)).re
    let K := (trace M).re
    K ^ 2 * S (K⁻¹ • M) ≤ a * S ρ + (1 - a) * S σ := by
  intro M S K
  have hM0 : M.IsHermitian := cfc_predicate _ _
  have hM : (K⁻¹ • M).IsHermitian := hM0.smul_real _
  simp only [S]
  rw [← vN_eq hM, ← vN_eq hρ.1, ← vN_eq hσ.1]
  exact friedan_alphaZ_psd ρ σ hρ hσ hρ1 hσ1 ha0 ha1 hz

/-- Kubo–Ando statement restated inline: `M = σ^{1/2} (σ^{-1/2} ρ σ^{-1/2})^a σ^{1/2}`. -/
theorem kuboAndo_check {n : ℕ} (ρ σ : Matrix (Fin n) (Fin n) ℂ) (hρ : ρ.PosDef)
    (hσ : σ.PosDef) (hρ1 : ρ.trace = 1) (hσ1 : σ.trace = 1) (a : ℝ) (ha0 : 0 ≤ a)
    (ha1 : a ≤ 1) :
    let sq := cfc (fun x : ℝ => x ^ (1 / 2 : ℝ)) σ
    let isq := cfc (fun x : ℝ => x ^ (-(1 / 2) : ℝ)) σ
    let M := sq * cfc (fun x : ℝ => x ^ a) (isq * ρ * isq) * sq
    let S : Matrix (Fin n) (Fin n) ℂ → ℝ := fun A => -(trace (A * cfc Real.log A)).re
    let K := (trace M).re
    K ^ 2 * S (K⁻¹ • M) ≤ a * S ρ + (1 - a) * S σ := by
  intro sq isq M S K
  have hM : (K⁻¹ • M).IsHermitian := (kaM_posDef hσ hρ a).1.smul_real _
  simp only [S]
  rw [← vN_eq hM, ← vN_eq hρ.1, ← vN_eq hσ.1]
  exact friedan_KA ρ σ hρ hσ hρ1 hσ1 ha0 ha1

end FriedanQ

#print axioms FriedanQ.friedan_question_check
#print axioms FriedanQ.alphaZ_psd_check
#print axioms FriedanQ.kuboAndo_check
