# Balanced-pole：整数 Toeplitz 分解与全部嵌入的独立 determinant 上界

2026-10-01。已独立审读通过；不修改已冻结的新 family 定义或实际负层窗口。D 偶、4J≥D，记 s=D+1、N=s²、K₀≥1。

## 1. 完整整数等价，而不只是 determinant

令 H=[binom(2(2J+j+l),2J+j+l)]_(0≤j,l≤D)，m₀=2(L+K₀)J。将新 B̃ 的 radial 列块逆序，所得 B̃P 的 (i,k) 块在 k<i 时为 0，在 k≥i 时为

C_(k−i)[j,l]=(−1)^(k−i) binom(2(2J+j+l),2J+j+l)
                         binom(m₀+L(j+l),k−i)。

因此其 block generating symbol 是

C(z)=(1−z)^m₀ D(z) H D(z)，
D(z)=diag((1−z)^(Lj))_(j=0)^D。                         (1)

令 S 为 s×s 上移 nilpotent 矩阵，S^s=0；对 matrix series A(z)=ΣA_rz^r 定义

T_D(A)=Σ_(r=0)^D S^r⊗A_r。

它满足 T_D(A)T_D(B)=T_D(AB mod z^(D+1))，其中系数相乘的次序保持不变。因此

B̃P=T_D((1−z)^m₀D(z)) · (I_s⊗H) · T_D(D(z))。           (2)

两侧 Toeplitz 因子都为 integer block unitriangular，常数块 I_s。其逆由相应负整数 binomial power 的 truncated series 给出，仍为整数矩阵。因此

B̃ ~_(GL_N(Z)×GL_N(Z)) I_s⊗H。                          (3)

若 H 的实际整数 Smith factors 是 d₁|…|d_s，则 B̃ 的 factors 是每个 d_i 重复 s 次。局部指数也同样重复。此处不将 Jacobi 的有理 monic norms 误认作 H 的整数 Smith factors；(3) 是精确的降维识别，H 的全部 invariant-factor 闭式仍需另证。

## 2. 逆矩阵及变基成本

(1) 的逆 symbol 为

C(z)^−1=(1−z)^−m₀ D(z)^−1 H^−1 D(z)^−1。

因此其第 r 个 coefficient 的 (j,l) entry 恰为

(H^−1)_(jl) binom(m₀+L(j+l)+r−1,r)，0≤r≤D。             (4)

所以 inverse entries 对 K₀ 的 degree≤D，而不是与 N 成比例的 degree。整数等价 (3) 并不表示解析变基免费；(4) 精确记录其 binomial growth。

给一个不依赖 J 的粗而有效估计。H 是 z^(2J) dz/[πsqrt(z(4−z))] 在 [0,4] 上的 monomial Gram。在 [1,2] 上该 density≥1/(2π)。用 shifted Legendre 基 sqrt(2k+1)P_k(2z−3)，其 coefficient ℓ¹ norm≤sqrt(2k+1)(k+1)16^k，可得

||H^−1||₂ ≤2π(D+1)³(2D+1)256^D。                       (5)

例如该 coefficient bound 直接由
P_k(2x−1)=Σ_(m=0)^k (−1)^(k−m)binom(k,m)binom(k+m,m)x^m
及 x=z−1 得到。正交基到 coefficient 基的 Frobenius norm 平方至多 (D+1)³(2D+1)256^D，给 (5)。

置 m_max=m₀+2LD。由 (4)，

||B̃^−1||₂ ≤N ||H^−1||₂ binom(m_max+D−1,D)
           ≤poly(D)[256e(m_max+D)/D]^D。                (6)

这同时说明 K₀ 的变基成本是 exp(O(D log(K₀+1)))，没有从整数等价中抹掉它。

## 3. 原几何矩阵在所有嵌入的对角界

对每个代数嵌入 σ，使用原已定义的独立实几何矩阵 G̃_σ 和其基本实 period 组合 Ξ_(q,σ)，满足

σ(Ã)=G̃_σ−Ξ_(q,σ)B̃。

这不是共轭一个未知实 period 关系。令 V̄=max(1,maxθ ess sup_Δθ V)，并令 Cσ 为相应 signed base measure 的 total variation，均与 D,J,K₀ 无关。

第 (i,j) 个对角项的绝对-measure 上界为

Cσ V̄^(2J+2j) max_(0≤X≤1) (1−X)^(2K₀J) X^aij，
aij=4J−D+2i+4j≥0。

用 1−X≤e^(−X) 得

≤ Cσ V̄^(2J+2j) [aij/(2eK₀J)]^aij，                    (7)

aij=0 时右因子按 1 解释。signed Gram 由 absolute-measure Gram 控制；在后者正定时以共轭压缩算子 norm≤1 得 |det G̃σ|≤det G_abs，再用 Hadamard。退化情形由正则化极限得到同一不等式。

于是 J/D→κ≥1/4、K₀ 固定时，

limsup D^(−3)log|det G̃_σ| ≤ C_G(κ,K₀)，

C_G=(2κ+1)log V̄
 +∫₀¹∫₀¹ (4κ−1+2u+4v)
   log[(4κ−1+2u+4v)/(2eκK₀)] du dv。                  (8)

它是直接由本新 family 推得的真实上界，不是旧 full-grid 容量的移植。特别

C_G(κ,K₀)=−(4κ+2)log K₀+O_(M,κ)(1)。                  (9)

(8) 仍是 diagonal/Hadamard 上界，未称为最优 transfinite capacity。

## 4. 非目标嵌入的 mixed determinant 可以明确控制

给一个完全显式的充分条件。令

Tκ=max{1,(4κ+5)/(2eκ)}，
η(κ,K₀)=256e[2(L+K₀)κ+2L+1]
         ·V̄^(2κ+2) Tκ^(4κ+5) K₀^(1−4κ)。              (10)

由 (7) 的最大对角界、||G̃σ||₂≤N max diag(G_abs)，以及 (6)，若 η<1，则对每个 σ，

||B̃^−1G̃σ||₂→0

随 D 指数衰减。多项式 D 因子和固定 Cσ 不影响严格 η<1 的结论。当 κ>1/2 固定时，η=O(K₀^(2−4κ))，故足够大且固定的 K₀ 满足此条件。

因而

|det σ(Ã)|=|det B̃|·|det(B̃^−1G̃σ−Ξ_(q,σ)I)|
 ≤|det B̃|(|Ξ_(q,σ)|+o(1))^N，                         (11)

必要时将右侧常数放大为 max(1,|Ξ_(q,σ)|+1)，以统一包含 Ξ_(q,σ)=0 的情形。于是每个非目标嵌入都贡献

log|det σ(Ã)|≤log|det B̃|+O_(M,q)(D²)。                 (12)

## 5. relation 假设下的独立全 norm 上界与尚缺成本

在唯一指定嵌入假设 Ξ_q=0，并取前稿保证 signed definiteness 的 J(D)，则该嵌入 Ã=G̃ 且 det Ã≠0。若另满足 (10)，合并 (8)、(12) 得

limsup D^(−3)log|Norm_(K/Q)det Ã|
 ≤ C_G(κ,K₀)+([K:Q]−1)C_Hankel(κ)。                    (13)

这保留了全部嵌入，没有将一个 period 关系错误地扩散至其它嵌入。

(13) 不是最终矛盾。还必须给同一新 Γ̃ 的足够好的 denominator/covolume **上界** 并与它相加；已审的新实际 double-pole 窗口反而给出随 K₀ 线性增长的不可忽略成本。因此 (9) 的 log K₀ 衰减不能被称为 free localization。也不能把 arithmetic 下界与 analytic 上界相加后就宣称整个 family 失败。

## 阅读导航

[独立审读与准确范围](BROWN_BALANCED_POLE_INTEGRAL_FACTOR_AND_NORM_REVIEW_ZH.md)；[本轮综合结论](ACTIVE_PROOF_MAP_ZH.md#8-r29整滤波有限行与新辅助族)。
