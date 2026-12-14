module

public import Mathlib.GroupTheory.Index
public import Mathlib.LinearAlgebra.Span.Basic

/-! 上三角二维扩张在有限指数子群上的行轨道。 -/

public section

namespace Lobachevsky

variable {G K : Type*} [Group G] [Field K]

/-- 对角元为 1 和 s 的上三角表示。u 是右作用约定下的非对角元。 -/
structure Extension (G K : Type*) [Group G] [Field K] where
  s : G →* Kˣ
  u : G → K
  mul : ∀ g h, u (g * h) = u h + (s h : K) * u g

namespace Extension

variable (E : Extension G K)

/-- 商基有特征为 s 的提升 (c, 1)。 -/
def Splits : Prop := ∃ c : K, ∀ g, E.u g = c * ((E.s g : K) - 1)

/-- (1, w) 右乘表示矩阵得到的行坐标。 -/
def row (w : K) (g : G) : K × K := (1, E.u g + (E.s g : K) * w)

/-- 归一化行在非零纯平移下改变第二坐标。 -/
theorem row_snd_ne (w : K) {g : G} (hs : E.s g = 1) (hu : E.u g ≠ 0) :
    (E.row w g).2 ≠ w := by
  simpa [row, hs] using hu

theorem u_one : E.u 1 = 0 :=
  have h : E.u 1 = E.u 1 + E.u 1 := by simpa using E.mul 1 1
  add_left_cancel (h.symm.trans (add_zero _).symm)

/-- 若核上的平移全为零，则 u 只依赖于 s。 -/
private theorem u_eq_of_s_eq (hz : ∀ k, E.s k = 1 → E.u k = 0)
    {a b : G} (h : E.s a = E.s b) : E.u a = E.u b :=
  have hk : E.s (a * b⁻¹) = 1 := by simp [h]
  calc
    E.u a = E.u (a * b⁻¹ * b) := congrArg E.u (inv_mul_cancel_right a b).symm
    _ = E.u b + (E.s b : K) * E.u (a * b⁻¹) := E.mul _ _
    _ = E.u b := by simp [hz _ hk]

/-- 比较 gt 和 tg 的非对角元，在原域上构造分裂。 -/
theorem splits_of_zero_on_ker (hz : ∀ k, E.s k = 1 → E.u k = 0) : E.Splits :=
  Classical.byCases (p := ∀ g, E.s g = 1)
    (fun hall => ⟨0, fun g => (hz g (hall g)).trans (zero_mul _).symm⟩)
    (fun h => (not_forall.mp h).elim fun t ht =>
      have hs : (E.s t : K) - 1 ≠ 0 := sub_ne_zero.mpr (fun he => ht (Units.ext he))
      ⟨E.u t / ((E.s t : K) - 1), fun g =>
        have he : E.u (g * t) = E.u (t * g) :=
          E.u_eq_of_s_eq hz (by simp [mul_comm])
        have hc := (E.mul g t).symm.trans (he.trans (E.mul t g))
        calc
          E.u g = E.u t * ((E.s g : K) - 1) / ((E.s t : K) - 1) :=
            (eq_div_iff hs).mpr (by
              simpa only [mul_sub, mul_one, one_mul, sub_eq_sub_iff_add_eq_add,
                mul_comm, add_comm] using hc)
          _ = _ := mul_div_right_comm _ _ _⟩)

/-- 特征核上的幂对应加法群中的整数倍。 -/
theorem u_pow {k : G} (hk : E.s k = 1) (n : ℕ) : E.u (k ^ n) = n * E.u k :=
  Nat.rec (motive := fun i => E.u (k ^ i) = i * E.u k)
    (by simp [E.u_one])
    (fun i ih => by simp [pow_succ, E.mul, hk, ih, Nat.cast_succ, add_mul, add_comm]) n

variable [CharZero K]

/-- 即使 H 不正规，也含有一个非零纯平移。 -/
theorem exists_translation (h : ¬ E.Splits) (H : Subgroup G) [H.FiniteIndex] :
    ∃ k : H, E.s k = 1 ∧ E.u k ≠ 0 :=
  have h0 : ∃ k, E.s k = 1 ∧ E.u k ≠ 0 :=
    Classical.byContradiction fun hn =>
      h (E.splits_of_zero_on_ker fun k hk =>
        Classical.byContradiction fun hne => hn ⟨k, hk, hne⟩)
  h0.elim fun k hk =>
    (Subgroup.exists_pow_mem_of_index_ne_zero H.index_ne_zero k).elim fun n hn =>
      have hs : E.s (k ^ n) = 1 := by simp [hk.1]
      have hu : E.u (k ^ n) ≠ 0 := fun he =>
        mul_ne_zero (Nat.cast_ne_zero.mpr hn.1.ne') hk.2 ((E.u_pow hk.1 n).symm.trans he)
      ⟨⟨k ^ n, hn.2.2⟩, hs, hu⟩

/-- 非分裂性限制到有限指数子群仍成立。 -/
theorem nonsplit_on (h : ¬ E.Splits) (H : Subgroup G) [H.FiniteIndex] :
    ¬ ∃ c : K, ∀ g : H, E.u g = c * ((E.s g : K) - 1) :=
  fun ⟨_, hc⟩ => (E.exists_translation h H).elim fun k hk =>
    hk.2 (by simpa [hk.1] using hc k)

/-- 归一化行的轨道在每个有限指数子群上都张成整个二维对偶。 -/
theorem orbit_span (h : ¬ E.Splits) (w : K) (H : Subgroup G) [H.FiniteIndex] :
    Submodule.span K (Set.range fun g : H => E.row w g) = ⊤ :=
  (E.exists_translation h H).elim fun k hk =>
    let P := Submodule.span K (Set.range fun g : H => E.row w g)
    have mem (g : H) : E.row w g ∈ P := Submodule.subset_span ⟨g, rfl⟩
    have e : ((1 : K), w) ∈ P := by simpa [row, E.u_one] using mem 1
    have v : ((0 : K), E.u k) ∈ P := by
      simpa [row, hk.1, Prod.mk_sub_mk] using P.sub_mem (mem k) e
    Submodule.eq_top_iff'.mpr fun z =>
      let a := (z.2 - z.1 * w) / E.u k
      have he : z.1 • ((1 : K), w) + a • ((0 : K), E.u k) = z :=
        Prod.ext (by simp) (by simp [a, div_mul_cancel₀ _ hk.2])
      he ▸ P.add_mem (P.smul_mem z.1 e) (P.smul_mem a v)

end Extension

end Lobachevsky
