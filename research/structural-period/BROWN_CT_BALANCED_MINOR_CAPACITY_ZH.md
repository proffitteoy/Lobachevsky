# CT 联合像的平衡 Laurent minor：任意圆半径的严格容量下界

2026-10-01。独立新稿，已独立审定通过，见 BROWN_CT_BALANCED_MINOR_CAPACITY_REVIEW_ZH.md。对象严格沿用已审 SIGNED_TARGET_MATRIX 与 CT_FULL_NORM_AND_CONTENT 的 full-grid R,V 矩阵。本稿不改变任何冻结源，也不使用 primitive W^nS_n 的分母。

## 0. 实际结论及边界

对 N=(D+1)^2 个函数 f_(i,j)=R^i V^(J+j)，若 2J≥ceil(D/2)，则每个圆轮廓半径 ρ>0 的完整 CT 联合像满足一个显式整数 minor 下界。它不是坐标 Vsup 下界，而是原 N 维 module 的 Vandermonde 下界，并且在 J/D→κ≥1/4 时给严格正的 D³ 领先常数。

因此单独调整圆半径不能把其它嵌入中的 CT 联合容量压成负领先指数。此结论尚未推广任意非圆绕0轮廓；亦不能推出全 norm 阈值失败，因为指定主嵌入没有 CT 支路，且真实 coefficient content 可能产生抵消。本稿不把 Γ 称为一切 determinant 算术正规化的极限。

## 1. 原 module 的 Laurent 系数

令

F(t,z)=(1+t, (1+t)^L(1+z)^2/(t²z)),  |t|=ρ, |z|=1,

并取完整 image K_CT(ρ)=F(S¹_ρ×S¹)。所有 fibers 保留。记 n_j=J+j，则

f_(i,j)∘F=(1+t)^(Ln_j+i)t^(-2n_j)(1+z)^(2n_j)z^(-n_j).       (1)

各 Laurent 系数均为整数；ρ 只改变 torus 上各 character 的范数。

选整数 h_j，如下：D 偶时所有 h_j=D/2；D 奇时各一半取 (D−1)/2 与 (D+1)/2。故

Σ_(j=0)^D h_j=D(D+1)/2,   0≤h_j≤ceil(D/2)≤2J.

对每 j 取 D+1 个 character

e_(k,j)=t^(k−h_j)z^(n_j),  0≤k≤D.                      (2)

这些 character 互异，且它们的 t 指数总和为0。

## 2. 一个非零整数系数 minor 的完整计算

把 (1) 的 N 个函数作为行，把 (2) 的 N 个 character 作为列，得到系数方阵 C。若函数的角指标 j' 小于列指标 j，则该函数的 z 最高指数 n_(j')<n_j，故该块为零。按 j 升序排序，C 是块下三角（转置惯例只改变上下）。

第 j 个对角块的 z 最高系数为1，因此是

C_j(i,k)=binom(Ln_j+i, 2n_j+k−h_j),  0≤i,k≤D.

设 a=Ln_j、b=2n_j−h_j。L≥2 及上述 h_j 保证 0≤b≤a。逐行提出 (a+i)!/(a+i−b)!，逐列提出 1/(b+k)!，剩下 (a+i−b)_(falling k)。这些是首一 k 次多项式，在连续节点 a−b+i 上的 determinant 是 Vandermonde ∏_(k=0)^D k!。故

c_j:=det C_j=∏_(k=0)^D [(Ln_j+k)! k! / ((2n_j−h_j+k)! ((L−2)n_j+h_j+k)!)] >0.       (3)

这里 falling factorial 在小非负整数处为0，公式仍合法；没有出现负 factorial。c_j 同时是整数矩阵的 determinant，所以 c_j 是正整数。

C_D:=det C=∏_j c_j≥1.                                  (4)

## 3. Parseval/Cauchy–Binet 给真正 module 容量下界

只在本节的辅助估计中取 Haar Hermitian Gram

H_(αβ)(ρ)=∫_(|t|=ρ,|z|=1) (f_α∘F) overline(f_β∘F) dt/(2πit) dz/(2πiz).

这不是原 period 的双线性 B；它仅用于估计同一 image 上的 Vandermonde。Parseval 把 H 写成 Laurent 系数矩阵与对角 character norm 的乘积。有限 Cauchy–Binet 求和各项非负；选取 (2) 对应的项，权为

ρ^(2Σ_(j,k)(k−h_j))=1.

所以 det H(ρ)≥C_D²，对所有ρ>0，甚至允许ρ随D变动。

Andréief（总 Haar 质量1）给

det H=(1/N!)∫ |det(f_α(F(t_β,z_β)))|².

若 t_(M_D)(K) 表示该原 module 的 Vandermonde 最大绝对值，则

**t_(M_D)(K_CT(ρ))² ≥ N! C_D².**                         (5)

因此其它嵌入 K_geom,σ∪K_CT(ρ) 也有同一下界。整个推导没有把 R 与 V 的 sup 分开；(3) 正是其 Laurent 关联的使用。

## 4. 全参数严格正 D³ 主项

固定 L≥2，令 J/D→κ≥1/4，并始终满足2J≥ceil(D/2)。写 F(x)=x log x，F(0)=0，定义

C(L,κ)=∫₀¹∫₀¹ [F(L(κ+y)+x)+F(x)
 −F(2(κ+y)−1/2+x)
 −F((L−2)(κ+y)+1/2+x)] dx dy.                         (6)

由 (3)、Stirling 及 Riemann 和（边界0使用F连续性）可得

log C_D / D³ → C(L,κ).

由于 N/D²→1、log N!/(DN)→0，(5) 给统一于所有圆半径的下界

**liminf 2log t_(M_D)(K_CT(ρ_D))/(DN) ≥ 2C(L,κ)>0.**    (7)

严格正的证明无需数值：令 a=L(κ+y)，b=2(κ+y)−1/2，c=(L−2)(κ+y)+1/2，则 a=b+c，b≥0,c>0。被积函数为

F(b+c+x)+F(x)−F(b+x)−F(c+x)
 =∫₀ᵇ log((c+x+u)/(x+u))du.

它非负，并在 b>0 时严格正；b>0 对 y>0 成立，故双积分严格正。x=u=0 的对数奇点可积。D 偶奇 h_j 的 O(1) 差异不改变领先项。

## 5. 对真实阈值能说什么

(7) 是实际 CT image module 容量的下界，不是某个 Hadamard 上界证书过粗导致的假障碍。它约束所有圆轮廓优化，包括 D 依赖半径；对其它嵌入加几何域只会增大容量。

但主嵌入在原 Ξ_q=0 假设下没有 CT 支路，可能有负容量贡献。有限处 Δ 或更强的 det(A+TB) coefficient content 也可能有负成本。因此本稿没有证明总阈值非负，没有排除 Brown 路线，也没有求非圆轮廓的最优容量。

下一明确接口是：把 (6) 与主嵌入真实有权容量、以及同一矩阵真实 arithmetic content 放在同一个 DN 尺度比较。若尝试用非圆轮廓避开 (7)，必须另证其 Vandermonde 估计与 fixed contour 质量，不能沿用本节圆周 character 正交证明。
