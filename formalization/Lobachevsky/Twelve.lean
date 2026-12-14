module

public import Lobachevsky.Periods
public import Mathlib.NumberTheory.Real.Irrational
import Mathlib.Tactic.Linarith

/-! 稿件 §6 的十二分角代数约化和该分母的调节子正性。 -/

public section

open Real

namespace Lobachevsky

private def index12 : Fin 2 ≃ Index 12 where
  toFun := ![⟨1, by decide⟩, ⟨5, by decide⟩]
  invFun a := if a.val = 1 then 0 else 1
  left_inv := by decide
  right_inv := by decide

/-- 按定义枚举十二分角的两个代表。 -/
theorem milnorAt_twelve_iff_pair :
    MilnorAt 12 ↔ LinearIndependent ℚ ![value 12 1, value 12 5] :=
  have h : (fun a : Index 12 => value 12 a) ∘ index12 = ![value 12 1, value 12 5] :=
    funext (Fin.forall_fin_two.mpr ⟨rfl, rfl⟩)
  (linearIndependent_equiv index12 (R := ℚ) (f := fun a : Index 12 => value 12 a)).symm.trans
    (by rw [h])

/-- 有理系数的二元变换，正向同时排除分母为零。 -/
theorem irrational_ratio_iff (A B : ℝ) :
    LinearIndependent ℚ ![A, B] ↔ Irrational (6 * (A + B) / (4 * (A - B))) :=
  ⟨fun h ⟨q, hq⟩ =>
    have hn : A ≠ B := fun he =>
      (linearIndependent_fin2.mp h).2 1 ((one_smul ℚ B).trans he.symm)
    have he : (q : ℝ) * (4 * (A - B)) = 6 * (A + B) :=
      (eq_div_iff (mul_ne_zero (by norm_num) (sub_ne_zero.mpr hn))).mp hq
    have hr : (4 * q - 6) • A + (-4 * q - 6) • B = 0 :=
      calc
        _ = (4 * (q : ℝ) - 6) * A + (-4 * (q : ℝ) - 6) * B := by simp [Rat.smul_def]
        _ = (q : ℝ) * (4 * (A - B)) - 6 * (A + B) := by ring
        _ = 0 := sub_eq_zero.mpr he
    have hc := h.eq_zero_of_pair hr
    by linarith only [hc.1, hc.2],
  fun h =>
    have aux (a b : ℚ) (x : ℝ) (ha : A = (a : ℝ) * x) (hb : B = (b : ℝ) * x) : False :=
      have hx : x ≠ 0 := fun hz => h ⟨0, by simp [ha, hb, hz]⟩
      h ⟨6 * (a + b) / (4 * (a - b)), calc
        _ = 6 * ((a : ℝ) + b) / (4 * ((a : ℝ) - b)) := by simp
        _ = 6 * ((a : ℝ) + b) * x / (4 * ((a : ℝ) - b) * x) :=
          (mul_div_mul_right _ _ hx).symm
        _ = _ := by simp only [ha, hb, ← add_mul, ← sub_mul, ← mul_assoc]⟩
    linearIndependent_fin2.mpr
      ⟨fun hb => aux 1 0 A (by simp) (by simpa using hb),
        fun q he => aux q 1 B ((Rat.smul_def q B).symm.trans he).symm (by simp)⟩⟩

/-- 按稿件中的两个体积表达式作代数约化。此处不使用几何体积公式。 -/
theorem milnorAt_twelve_iff_irrational :
    MilnorAt 12 ↔ Irrational (6 * (value 12 1 + value 12 5) / (4 * (value 12 1 - value 12 5))) :=
  milnorAt_twelve_iff_pair.trans (irrational_ratio_iff _ _)

/-- 倍角公式给出两个值的严格次序。 -/
theorem twelve_values : 0 < value 12 5 ∧ value 12 5 < value 12 1 :=
  have ha : value 12 1 = Λ (π / 12) := by simp [value]
  have hb : value 12 5 = Λ (π / 2 - π / 12) :=
    congrArg Λ (by ring : π * (↑(5 : ℕ) : ℝ) / ↑(12 : ℕ) = π / 2 - π / 12)
  have hp : 0 < π / 12 := by linarith [pi_pos]
  have hd := Λ_double hp.le (by linarith [pi_pos])
  have hz := Λ_pos (mul_pos two_pos hp) (by linarith [pi_pos])
  ⟨lt_of_lt_of_eq (Λ_pos (by linarith [pi_pos]) (by linarith [pi_pos])) hb.symm,
    by linarith only [ha, hb, hd, hz]⟩

/-- 十二分角无需假定一般分母的谱公式。 -/
theorem regulator_twelve_pos : 0 < (regulator 12).det :=
  have hc : value 12 25 = value 12 1 :=
    calc
      _ = Λ (π / 12 + π + π) :=
        congrArg Λ (by ring : π * (↑(25 : ℕ) : ℝ) / ↑(12 : ℕ) = π / 12 + π + π)
      _ = _ := by simp [Λ_periodic _, value]
  have hd : (regulator 12).det =
      4 * (value 12 1 - value 12 5) * (value 12 1 + value 12 5) :=
    calc
      _ = (Matrix.reindex index12.symm index12.symm (regulator 12)).det :=
        (Matrix.det_reindex_self _ _).symm
      _ = 2 * value 12 1 * (2 * value 12 25) - 2 * value 12 5 * (2 * value 12 5) :=
        Matrix.det_fin_two _
      _ = 2 * value 12 1 * (2 * value 12 1) - 2 * value 12 5 * (2 * value 12 5) :=
        by rw [hc]
      _ = _ := by ring
  have hb := twelve_values.1
  have hba := twelve_values.2
  lt_of_lt_of_eq (mul_pos (mul_pos (by norm_num) (sub_pos.mpr hba))
    (add_pos (hb.trans hba) hb)) hd.symm

/-- 十二分角的周期路线只需补入各有理方向的相容数据。 -/
theorem milnorAt_twelve_of_periods {G : Type*} [Group G]
    (data : ∀ q, q ≠ 0 → Nonempty (PeriodData G (by decide : 3 ≤ 12) q)) : MilnorAt 12 :=
  milnorAt_of_periods (by decide) regulator_twelve_pos.ne' data

end Lobachevsky
