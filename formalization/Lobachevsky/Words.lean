module

public import Mathlib.Algebra.Ring.Basic

/-! 三字环路恢复二字坐标的系数恒等式。字母是标号，系数取自交换环。 -/

@[expose] public section

namespace Lobachevsky.Words

variable {α K : Type*} [CommRing K]

/-- 非交换级数用各字的系数表示。按左因子所取前缀的长度依次切分。 -/
def product (p q : List α → K) : List α → K
  | [] => p [] * q []
  | i :: w => p [] * q (i :: w) + product (fun v => p (i :: v)) q w

def IsInverse (p q : List α → K) : Prop :=
  p [] = 1 ∧ ∀ w, product q p w = if w = [] then 1 else 0

theorem IsInverse.constant {p q : List α → K} (h : IsInverse p q) : q [] = 1 := by
  simpa [product, h.1] using h.2 []

variable [DecidableEq α]

def letter (i : α) (w : List α) : K := if w = [i] then 1 else 0

/-- H = q eᵢ p，其中 q 是 p 的逆。 -/
def loop (i : α) (p q : List α → K) : List α → K :=
  product q (product (letter i) p)

/-- 稿件 (8a)。z、o 分别标记 0 和 1，η 是异于二者的单位根标号。 -/
theorem recover {z o η : α} (hzo : z ≠ o) (hηz : η ≠ z) (hηo : η ≠ o)
    {p₀ q₀ p₁ q₁ : List α → K} (h₀ : IsInverse p₀ q₀) (h₁ : IsInverse p₁ q₁) :
    product p₁ q₀ [z, η] = loop o p₁ q₁ [o, z, η] - loop z p₀ q₀ [z, z, η] +
      loop o p₁ q₁ [o, z] * loop z p₀ q₀ [η, z] :=
  have hi : p₀ [z, η] + (q₀ [z] * p₀ [η] + q₀ [z, η]) = 0 := by
    simpa [product, h₀.constant, h₀.1] using h₀.2 [z, η]
  have hz : loop z p₀ q₀ [z, z, η] = -q₀ [z, η] := by
    simpa [loop, product, letter, hηz, h₀.constant, add_assoc] using
      eq_neg_of_add_eq_zero_left ((add_assoc _ _ _).trans hi)
  have ho : loop o p₁ q₁ [o, z, η] = p₁ [z, η] := by
    simp [loop, product, letter, hzo, hηo, h₁.constant]
  have hoz : loop o p₁ q₁ [o, z] = p₁ [z] := by
    simp [loop, product, letter, hzo, h₁.constant]
  have hη : loop z p₀ q₀ [η, z] = q₀ [η] := by
    simp [loop, product, letter, hηz, h₀.1]
  by simp [ho, hz, hoz, hη, product, h₀.constant, h₁.1, add_comm, add_left_comm]

end Lobachevsky.Words
