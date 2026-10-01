# 原 period relation 对 first nonzero residue 的支持敏感限制

2026-10-01。已独立审读通过。此处是原同一 q 与基本 triangle period 的实分析定理；不假设任何未知 Milnor relation 存在，也不从它推断有限域 A₁ 的rank。

## 1. 原 normalization 与严格完全单调性

原 upper-half angles为θ，αθ=2−2cosθ∈(0,4)，νθ=sinθ/sinθ₁>0。令

I(αθ)=(1/sinθ)∫_(Δθ) dxdy/(1−R)，
Ξ_q=Σθ qθνθ I(αθ)。

在triangle的radial/chord参数中 Rθ(v)=1−αv(1−v)，所以

I(α)=1/2∫₀¹ [-log(αv(1−v))/(1−αv(1−v))]dv
    =1/2∫₀¹∫₀¹ ds dv/[1−s+sαv(1−v)]。              (1)

原顶点log singularity可积。对任意integer j≥0，在任意compact α-subinterval⊂(0,4)上可逐次微分，得到

(-1)^j I^(j)(α)
=j!/2∫₀¹∫₀¹ [s v(1−v)]^j
 /[1−s+sαv(1−v)]^(j+1) ds dv >0。                   (2)

端点附近先对s积分可给统一可积控制；j≥1时 v^j 与denominator积分的v^(−j)相消，j=0是log情形。因此I严格完全单调，所有阶导数均不为0。

## 2. residue moments 是全次数三角基

沿用原已审

μ_j(α)=(1/sinθ)∫_(Δθ)R^j dxdy
       =[2(j+1)]⁻¹∫₀¹(1−αv(1−v))^j dv，
c_H(q)=Σθ qθνθ Σ_(j=0)^(H−1) μ_j(αθ)，c₀=0。

μ_j为精确degree-j多项式，其leading coefficient是

(-1)^j (j!)²/[2(j+1)(2j+1)!]≠0。                    (3)

所以c₁,…,c_t同时为0，等价于Σθqθνθ αθ^j=0（0≤j≤t−1）。这里是原代数数的等式，不是只在某个prime的约化。

## 3. 支持敏感定理

设q非零，非零支撑有k个角，α₁,…,α_k互异，w_i=q_iν_i≠0。若

c₁(q)=…=c_(k−1)(q)=0，                               (4)

则 Ξ_q≠0。

证明：由(3)，w annihilates所有degree≤k−2多项式。Vandermonde rank给唯一一维kernel，故

w_i=C/∏_(j≠i)(α_i−α_j)，C≠0。

于是

Ξ_q=C·I[α₁,…,α_k]
   =C·I^(k−1)(ξ)/(k−1)!，                            (5)

其中ξ位于这些α之间。由(2)，(5)非零。k=1时是I>0的直接情形，不需任何vanishing条件。

因此，如果同一原非零q确有 Ξ_q=0，则k≥2，且其first nonzero c_H必满足

H≤k−1≤r−1，r=φ(M)/2。                               (6)

这把先前无relation条件的安全上界H≤r严格推进一阶；没有给出原period的完整线性无关性。

## 4. 对已审prime partition的具体后果

原L=M/gcd(M,2)的r满足r≤L/2（L为奇数时r≤(L−1)/2）。因此r−1≤floor((L−1)/2)。在任何真正的非零relation方向上，旧高prime区间中至少一个已知χ_h=1，不能把全部χ₁,…,χ_floor((L−1)/2)都设为0来寻求免费预算。

这只限制原代数residue系数的零模式；它不决定 Γ_a 在新p>4D Lucas block内是否非零，也不证明actual A₁或其Cartier deformation非退化。q若不满足 Ξ_q=0，则不可无条件把(6)应用于它。

## 阅读导航

[独立审读与准确范围](BROWN_RELATION_CONDITIONED_FIRST_RESIDUE_REVIEW_ZH.md)；[本轮综合结论](ACTIVE_PROOF_MAP_ZH.md#11-r32abel完整格exchange残差与4d素数分层)。
