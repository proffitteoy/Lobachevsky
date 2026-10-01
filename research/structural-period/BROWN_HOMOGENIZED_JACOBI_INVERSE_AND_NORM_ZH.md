# 齐次化 T=2D 的 formal Jacobi 分解与新矩阵全部嵌入界

2026-10-01。已独立审读通过。只处理 BROWN_HOMOGENIZED_POLE_TENSOR_SMITH_ZH.md 的新空间，T=2D、J≥D/2。

## 1. 精确 formal orthogonal diagonalization

同时反转径向行列，K 变为 M=(μ_(i+k))，μ_r=(-1)^r binom(m,r)=(-m)_r/r!，m=2L(J+D)。反转为整正交矩阵，不改变 Smith 或实 operator norm。

令 P₀=1，d≥1 时令 monic polynomial

P_d(x)=Σ_(k=0)^d c_(d,k)x^k，
c_(d,k)=(-1)^(d+k) binom(d,k)(d)_k(-m+k)_(d−k)/(d)_d。

这里 (a)_r 是 rising factorial。其 norm 为

h₀=1，h_d=d!(-m)_d(m+1)_d/[(2d)!(d)_d]，d≥1。         (1)

若 P 为系数下三角矩阵，则严格有

P M Pᵗ=diag(h₀,…,h_D)。                               (2)

证明可先把 −m 替换为 a∈(0,1)，使用归一化 beta(a,1−a) moment (a)_r/r!。Jacobi hypergeometric 公式及 norm 给上述恒等式。清除固定 d 的分母后，两边是 a 的多项式恒等式，故延拓至 a=−m。因为 m≥2D，各 h_d≠0。这里没有声称负参数对应正测度，也没有用未证明的 quasi-definiteness。

P 的所有分母只来自 (d)_d=(2d−1)!/(d−1)!，所以在任何 p>2D 处 P 为单位下三角矩阵。这在 T=2D 情形直接重新证明完整径向 Smith：当 m≡−b、1≤b≤D 时，h_d 对 d<b 为单位，对 d≥b 的 valuation 均为 v_p(m+b)。小素数不能无条件使用此整等价。

Jacobi 公式来源：NIST DLMF §18.5.7 与 §18.3 的 norm 表，https://dlmf.nist.gov/18.5#E7 、https://dlmf.nist.gov/18.3 。实际 specialization 合法性由上面的多项式延拓与显式分母控制给出。

## 2. 已支付的 inverse norm

因为 m≥2D，

|c_(d,k)|≤binom(d,k)(2d)^k m^(d−k)/(d)_d，
|h_d|≥d!(m²/2)^d/[(2d)!(d)_d]。

利用 (2d)!/[d!(d)_d]=2，得到

|c_(d,k)|²/|h_d|
≤2·2^d binom(d,k)²(2d/m)^(2k)。                       (3)

由 (2)，M⁻¹=Pᵗdiag(h_d⁻¹)P。逐个 rank-one summand 用 triangle inequality，并用 Σ_k binom(d,k)²=binom(2d,d)≤4^d，得

||K⁻¹||₂=||M⁻¹||₂
≤1+Σ_(d=1)^D 2·8^d ≤3·8^D。                          (4)

该 bound 对 m、J、κ 一致；没有把 rational Jacobi basis 当成免费的整数变换。

## 3. 新空间全部嵌入的实际 norm 控制

记 S 为全部原角的最大 W，0<S<4；V̄=max(1,sup V)。选择 S<a<b<4，使用此前已审 central-binomial H inverse bound，写其指数部分为

||H⁻¹||≤poly(D) C_ab^D a^(−2J)，
C_ab=64 max(1,(1+a)/(b−a))²。

结合 (4) 与 B̃=K⊗H，

||B̃⁻¹||≤poly(D)(8C_ab)^D a^(−2J)。                   (5)

对新 basis X^iY^j，Y=W/R^L∈[0,4]，新权重满足

R^(2LD)W^(2J)X^(−2D)
=R^(2LD)W^(2J−D)V^D ≤ S^(2J−D)V̄^D。

故每个固定实嵌入 σ 的 signed Gram 有

||G̃σ||≤Cσ N S^(2J−D)V̄^D16^D。

令 J/D→κ，若

η_new(κ)=128 C_ab V̄ S⁻¹ (S/a)^(2κ)<1，              (6)

则 ||B̃⁻¹G̃σ||→0，对全部有限多个 σ 同时成立。因为 S<a，所有充分大的固定 κ 均满足 (6)。原角的 signed localization 也须另外满足其新 R^(2LD) 和 Y basis 的已支付常数；不能只由 (6) 推出定号。

## 4. 指定零 period 嵌入与 mixed norm

设 designated Ξ_q=0，且新空间 signed localization 已确保 G̃_q 定号。令 S_q 为 q 支撑上最大的 W。对 X∈[0,1]、Y∈[0,4] 使用 monic Chebyshev tensor basis：该实三角变换 determinant 为1。X 方向每阶容量1/4；Y 方向容量1。Hadamard 给

limsup D⁻³ log|det Ã_q|
≤C_new(κ,q):=(2κ−1)log S_q+log V̄−log4。             (7)

其余每个嵌入仍严格使用 σ(Ã)=G̃σ−Ξσ B̃，不对未知 period relation 作共轭。在 (6) 下，不论 Ξσ 是否为0，都有

log|det σ(Ã)|≤log|det B̃|+O(N)。

记新 period determinant rate C_B=C_Hankel+C_K，C_K 为 tensor-Smith 稿 (4)。于是

limsup D⁻³ log|Norm(det Ã)|
≤C_new+(r−1)C_B。                                    (8)

## 5. 范围

(2) 提供了专属新径向矩阵的分母可控 exact diagonalization；(4) 使新空间有具体且已支付的全部嵌入 budget。(8) 尚须与同一新 Γ 的全部有限位净内容配合。移动素数窗口已被 tensor-Smith 稿控制，窗口以外不能忽略。本稿不宣称找到最终可行 κ。

## 阅读导航

[独立审读与准确范围](BROWN_HOMOGENIZED_JACOBI_INVERSE_AND_NORM_REVIEW_ZH.md)；[本轮综合结论](ACTIVE_PROOF_MAP_ZH.md#9-r30精确局部分母与新矩阵边界)。
