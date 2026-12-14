module

public import Lobachevsky.Orbit
public import Lobachevsky.Integral
public import Mathlib.FieldTheory.AlgebraicClosure
public import Mathlib.LinearAlgebra.Matrix.Nondegenerate
public import Mathlib.NumberTheory.Padics.PadicNumbers
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-! 周期路线中从全体嵌入回到指定嵌入的条件推导。 -/

@[expose] public section

noncomputable section

namespace Lobachevsky

/-- 每对互为相反数的可逆剩余类只取较小的正代表。 -/
def indices (N : ℕ) : Finset ℕ :=
  (Finset.range N).filter fun a => 0 < a ∧ 2 * a < N ∧ Nat.Coprime a N

abbrev Index (N : ℕ) := ↥(indices N)

def value (N a : ℕ) : ℝ := Λ (Real.pi * a / N)

/-- 猜想 B 在固定分母 N 处的陈述。 -/
def MilnorAt (N : ℕ) : Prop := LinearIndependent ℚ (fun a : Index N => value N a)

def MilnorB : Prop := ∀ N : ℕ, 3 ≤ N → MilnorAt N

/-- 稿件 §4 的完整调节子。行是嵌入，列是单位根的标号。 -/
def regulator (N : ℕ) : Matrix (Index N) (Index N) ℝ :=
  Matrix.of fun b a => 2 * value N (a.val * b.val)

variable {N : ℕ}

def identityIndex (hN : 3 ≤ N) : Index N :=
  ⟨1, Finset.mem_filter.mpr
    ⟨Finset.mem_range.mpr (lt_of_lt_of_le (by decide : 1 < 3) hN),
      Nat.one_pos, hN, Nat.coprime_one_left _⟩⟩

/-- 每个代表都落在正的半周期内。 -/
theorem value_pos (a : Index N) : 0 < value N a :=
  have ha := Finset.mem_filter.mp a.property
  have hx : 0 < (a.val : ℝ) := Nat.cast_pos.mpr ha.2.1
  have hn : 0 < (N : ℝ) := Nat.cast_pos.mpr (ha.2.1.trans (Finset.mem_range.mp ha.1))
  have hlt : 2 * (a.val : ℝ) < N := by exact_mod_cast ha.2.2.1
  Λ_pos (div_pos (mul_pos Real.pi_pos hx) hn)
    ((div_lt_div_iff₀ hn two_pos).mpr (by
      linarith only [mul_lt_mul_of_pos_left hlt Real.pi_pos]))

/-- 只有一个代表时，正性已足够，无需周期判据。 -/
theorem milnorAt_of_singleton (hN : 3 ≤ N) (hs : ∀ a b : Index N, a = b) : MilnorAt N :=
  letI : Subsingleton (Index N) := ⟨hs⟩
  LinearIndependent.of_subsingleton (identityIndex hN) (value_pos _).ne'

theorem small_denominators : MilnorAt 3 ∧ MilnorAt 4 ∧ MilnorAt 6 :=
  ⟨milnorAt_of_singleton (by decide) (by decide),
    milnorAt_of_singleton (by decide) (by decide),
    milnorAt_of_singleton (by decide) (by decide)⟩

/-- 按 (6)、(10) 的系数取每一行的周期。 -/
def period (q : Index N → ℚ) (b : Index N) : ℂ :=
  2 * Complex.I * ((regulator N).mulVec (fun a => (q a : ℝ)) b : ℝ)

abbrev Alg := ↥(algebraicClosure ℚ ℂ)
abbrev Evaluation := (Alg × Alg) →ₗ[Alg] ℂ

/-- 指定嵌入的系数为 4i，保持原题的有理系数。 -/
theorem period_identity (hN : 3 ≤ N) (q : Index N → ℚ) :
    period q (identityIndex hN) = 4 * Complex.I * ((∑ a, q a • value N a : ℝ) : ℂ) :=
  let r := ∑ a, q a • value N a
  have he : (regulator N).mulVec (fun a => (q a : ℝ)) (identityIndex hN) = 2 * r := by
    simp [regulator, Matrix.mulVec, dotProduct, identityIndex, r, Rat.smul_def,
      Finset.mul_sum, mul_comm, mul_left_comm, mul_assoc]
  calc
    period q (identityIndex hN) = 2 * Complex.I * ((2 * r : ℝ) : ℂ) :=
      congrArg (fun x : ℝ => 2 * Complex.I * (x : ℂ)) he
    _ = 2 * Complex.I * (2 * (r : ℂ)) := by simp
    _ = 4 * Complex.I * (r : ℂ) := by ring

/-- 在稿件的有理标记基 (1, f_q) 中，商的标准提升有固定坐标。 -/
def marked : Alg × Alg := (0, 1)

/-- 所需的外部数据。两个求值映射的源使用同一组分次坐标。
    conjugate 只在有理标记向量上取复共轭。split_eq 依赖实现的单射性和比较的自然性。 -/
structure PeriodData (G : Type*) [Group G] (hN : 3 ≤ N) (q : Index N → ℚ) where
  rep : Extension G ℚ_[2]
  w : ℚ_[2]
  eval : Index N → Evaluation
  evalNeg : Index N → Evaluation
  compare : ∀ b, eval b marked = period q b
  conjugate : ∀ b, evalNeg b marked = star (eval b marked)
  split_eq : rep.Splits → ∀ b, eval b = evalNeg b
  fixed_line :
    (∀ (H : Subgroup G) [H.FiniteIndex],
      Submodule.span ℚ_[2] (Set.range fun g : H => rep.row w g) = ⊤) →
    ∀ v, eval (identityIndex hN) v = 0 → v = 0

namespace PeriodData

variable {G : Type*} [Group G] {hN : 3 ≤ N} {q : Index N → ℚ}
  (D : PeriodData G hN q)

/-- 共轭嵌入上的两次求值之差，取虚部再除以 2。 -/
def extensionRegulator (b : Index N) : ℝ :=
  (D.eval b marked - D.evalNeg b marked).im / 2

/-- 稿件 §4.1 的系数 2 来自同一有理标记的反对称化。 -/
theorem extensionRegulator_eq (b : Index N) :
    D.extensionRegulator b = 2 * (regulator N).mulVec (fun a => (q a : ℝ)) b :=
  have him : (D.eval b marked).im =
      2 * (regulator N).mulVec (fun a => (q a : ℝ)) b := by
    simp [D.compare, period, Complex.mul_im]
  calc
    _ = ((D.eval b marked).im - -(D.eval b marked).im) / 2 := by
      simp [extensionRegulator, D.conjugate]
    _ = (D.eval b marked).im := by ring
    _ = _ := him

/-- 全部共轭对的差若同时为零，则由调节子单射性推出原有理列为零。 -/
theorem nonsplit (hR : (regulator N).det ≠ 0) (hq : q ≠ 0) : ¬ D.rep.Splits :=
  fun hs =>
    have hr : (regulator N).mulVec (fun a => (q a : ℝ)) = 0 :=
      funext fun b =>
        have hz : D.extensionRegulator b = 0 := by
          simp [extensionRegulator, D.split_eq hs b]
        (mul_eq_zero.mp ((D.extensionRegulator_eq b).symm.trans hz)).resolve_left two_ne_zero
    have hc := Matrix.mulVec_injective_of_det_ne_zero hR
      (hr.trans (Matrix.mulVec_zero _).symm)
    hq (funext fun a => Rat.cast_eq_zero.mp (congrFun hc a))

include D in
/-- 轨道张成和外部判据把非零性带回指定嵌入。 -/
theorem period_ne_zero (hR : (regulator N).det ≠ 0) (hq : q ≠ 0) :
    period q (identityIndex hN) ≠ 0 :=
  fun hz =>
    have hf : marked = 0 :=
      D.fixed_line (D.rep.orbit_span (D.nonsplit hR hq) D.w) marked
        ((D.compare _).trans hz)
    one_ne_zero (congrArg Prod.snd hf : (1 : Alg) = 0)

end PeriodData

/-- 单个分母的条件结论。 -/
theorem milnorAt_of_periods {G : Type*} [Group G] (hN : 3 ≤ N)
    (hR : (regulator N).det ≠ 0)
    (data : ∀ q, q ≠ 0 → Nonempty (PeriodData G hN q)) : MilnorAt N :=
  Fintype.linearIndependent_iff.mpr fun q hq =>
    have hzero : period q (identityIndex hN) = 0 :=
      (period_identity hN q).trans (by simp only [hq, Complex.ofReal_zero, mul_zero])
    have he : q = 0 := Classical.byContradiction fun hn =>
      (data q hn).elim fun D => D.period_ne_zero hR hn hzero
    fun a => congrFun he a

/-- 猜想 B 的条件归约。调节子行列式及各方向的相容周期数据仍是前提。 -/
theorem milnorB_of_periods {G : ℕ → Type*} [∀ n, Group (G n)]
    (hR : ∀ N, 3 ≤ N → (regulator N).det ≠ 0)
    (data : ∀ N (hN : 3 ≤ N) q, q ≠ 0 → Nonempty (PeriodData (G N) hN q)) : MilnorB :=
  fun N hN => milnorAt_of_periods hN (hR N hN) (data N hN)

end Lobachevsky
