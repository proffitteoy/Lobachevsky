module

public import Mathlib.Analysis.SpecialFunctions.Integrals.Log
import Mathlib.Analysis.SpecialFunctions.Trigonometric.Deriv
import Mathlib.Tactic.Linarith

/-! 积分在零点的处理及十二分角所需的符号判据。 -/

@[expose] public section

open MeasureTheory Real

namespace Lobachevsky

/-- 实 Lobachevsky 函数，按区间积分定义。 -/
noncomputable def Λ (θ : ℝ) : ℝ := -∫ t in (0 : ℝ)..θ, Real.log |2 * Real.sin t|

local notation "L" => (fun t : ℝ => log |2 * sin t|)

/-- 包含正弦零点的区间也可积。 -/
theorem intervalIntegrable_log_two_sin (a b : ℝ) :
    IntervalIntegrable (fun t => log |2 * sin t|) volume a b :=
  (analyticOnNhd_const.mul analyticOnNhd_sin).meromorphicOn.intervalIntegrable_log_norm

private theorem integral_eq_on_interior {f g : ℝ → ℝ} {a b : ℝ} (hab : a ≤ b)
    (h : Set.EqOn f g (Set.Ioo a b)) :
    ∫ t in a..b, f t = ∫ t in a..b, g t := by
  rw [intervalIntegral.integral_of_le hab, intervalIntegral.integral_of_le hab,
    integral_Ioc_eq_integral_Ioo, integral_Ioc_eq_integral_Ioo,
    setIntegral_congr_fun measurableSet_Ioo h]

/-- 在正弦为正的开区间上拆出常数项，端点无需使用 log 的乘法公式。 -/
private theorem integral_log_two_sin {x : ℝ} (hx : 0 ≤ x) (hxπ : x ≤ π) :
    ∫ t in (0 : ℝ)..x, log |2 * sin t| = x * log 2 + ∫ t in (0 : ℝ)..x, log (sin t) :=
  have hg : IntervalIntegrable (fun t => log (sin t)) volume 0 x := intervalIntegrable_log_sin
  calc
    _ = ∫ t in (0 : ℝ)..x, log 2 + log (sin t) :=
      integral_eq_on_interior hx fun t ht =>
        (log_abs _).trans (log_mul two_ne_zero
          (sin_pos_of_pos_of_lt_pi ht.1 (lt_of_lt_of_le ht.2 hxπ)).ne')
    _ = _ := by
      simp only [intervalIntegral.integral_add intervalIntegrable_const hg,
        intervalIntegral.integral_const, sub_zero, smul_eq_mul]

theorem Λ_pi_div_two : Λ (π / 2) = 0 :=
  have hz := integral_log_two_sin pi_div_two_pos.le (by linarith [pi_pos] : π / 2 ≤ π)
  neg_eq_zero.mpr (hz.trans (by linarith only [integral_log_sin_zero_pi_div_two]))

theorem Λ_periodic : Function.Periodic Λ π :=
  fun x =>
    have hz : ∫ t in (0 : ℝ)..π, L t = 0 :=
      (integral_log_two_sin pi_pos.le le_rfl).trans (by linarith only [integral_log_sin_zero_pi])
    have hshift : ∫ t in π..x + π, L t = ∫ t in (0 : ℝ)..x, L t := by
      simpa only [zero_add, sin_add_pi, mul_neg, abs_neg] using
        (intervalIntegral.integral_comp_add_right (a := 0) (b := x) L π).symm
    have hsum := intervalIntegral.integral_add_adjacent_intervals
      (intervalIntegrable_log_two_sin 0 π) (intervalIntegrable_log_two_sin π (x + π))
    congrArg Neg.neg (hsum.symm.trans (by rw [hz, zero_add, hshift]))

theorem Λ_neg (x : ℝ) : Λ (-x) = -Λ x :=
  have h : ∫ t in -x..0, L t = ∫ t in (0 : ℝ)..x, L t := by
    simpa only [neg_zero, sin_neg, mul_neg, abs_neg] using
      (intervalIntegral.integral_comp_neg (a := 0) (b := x) L).symm
  congrArg Neg.neg ((intervalIntegral.integral_symm _ _).trans (congrArg Neg.neg h))

private theorem Λ_eq_integral_to_half (x : ℝ) : Λ x = ∫ t in x..π / 2, L t :=
  neg_eq_of_add_eq_zero_right ((intervalIntegral.integral_add_adjacent_intervals
    (intervalIntegrable_log_two_sin 0 x) (intervalIntegrable_log_two_sin x (π / 2))).trans
      (neg_eq_zero.mp Λ_pi_div_two))

/-- 在 π/6 左侧从 0 积分，右侧从 π/2 反向积分。 -/
theorem Λ_pos {x : ℝ} (hx : 0 < x) (hx' : x < π / 2) : 0 < Λ x :=
  (le_total x (π / 6)).elim
    (fun h =>
      have hp : 0 < ∫ t in (0 : ℝ)..x, -L t :=
        intervalIntegral.intervalIntegral_pos_of_pos_on (intervalIntegrable_log_two_sin 0 x).neg
          (fun t ht =>
            have hs := sin_lt_sin_of_lt_of_le_pi_div_two
              (le_trans (neg_nonpos.mpr pi_div_two_pos.le) ht.1.le)
              (by linarith [pi_pos] : π / 6 ≤ π / 2) (ht.2.trans_le h)
            have hst := sin_pos_of_pos_of_lt_pi ht.1 (ht.2.trans (by linarith [pi_pos]))
            neg_pos.mpr (by
              simpa only [log_abs] using log_neg (mul_pos two_pos hst)
                (by linarith only [hs, sin_pi_div_six]))) hx
      lt_of_lt_of_eq hp (intervalIntegral.integral_neg (f := L)))
    (fun h =>
      have hp : 0 < ∫ t in x..π / 2, L t :=
        intervalIntegral.intervalIntegral_pos_of_pos_on (intervalIntegrable_log_two_sin x (π / 2))
          (fun t (ht : t ∈ Set.Ioo x (π / 2)) =>
            have hs := sin_lt_sin_of_lt_of_le_pi_div_two
              (by linarith [pi_pos] : -(π / 2) ≤ π / 6) ht.2.le (h.trans_lt ht.1)
            have hl : 1 < 2 * sin t := by linarith only [hs, sin_pi_div_six]
            by simpa only [log_abs] using log_pos hl) hx'
      (Λ_eq_integral_to_half x).symm ▸ hp)

/-- 半周期内的倍角公式。 -/
theorem Λ_double {x : ℝ} (hx : 0 ≤ x) (hu : x ≤ π / 2) :
    Λ (2 * x) = 2 * (Λ x - Λ (π / 2 - x)) :=
  let C := fun t : ℝ => log |2 * cos t|
  have hc : IntervalIntegrable C volume 0 x :=
    (analyticOnNhd_const.mul analyticOnNhd_cos).meromorphicOn.intervalIntegrable_log_norm
  have hcos : ∫ t in (0 : ℝ)..x, C t = Λ (π / 2 - x) := by
    simpa only [C, sin_pi_div_two_sub, sub_zero, Λ_eq_integral_to_half] using
      (intervalIntegral.integral_comp_sub_left (a := 0) (b := x) L (π / 2))
  have hs : ∫ t in (0 : ℝ)..x, L (2 * t) = ∫ t in (0 : ℝ)..x, L t + C t :=
    integral_eq_on_interior hx fun t ht =>
      have hsin := sin_pos_of_pos_of_lt_pi ht.1 (ht.2.trans (by linarith [pi_pos]))
      have hct := cos_pos_of_mem_Ioo ⟨by linarith [pi_pos, ht.1], ht.2.trans_le hu⟩
      have hd : 2 * sin (2 * t) = 2 * sin t * (2 * cos t) := by
        rw [sin_two_mul, mul_left_comm (2 : ℝ) (2 * sin t)]
      by simp only [C, log_abs, hd, log_mul (mul_pos two_pos hsin).ne' (mul_pos two_pos hct).ne']
  have he : (2 : ℝ)⁻¹ * (∫ t in (0 : ℝ)..2 * x, L t) =
      (∫ t in (0 : ℝ)..x, L t) + Λ (π / 2 - x) := by
    simpa only [intervalIntegral.integral_comp_mul_left L two_ne_zero, mul_zero, smul_eq_mul,
      intervalIntegral.integral_add (intervalIntegrable_log_two_sin 0 x) hc, hcos] using hs
  have hneg (z : ℝ) : Λ z = -∫ t in (0 : ℝ)..z, L t := rfl
  by linarith only [he, hneg (2 * x), hneg x]

end Lobachevsky
