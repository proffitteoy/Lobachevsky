# bisector degree-2 族的真实 Hankel 桥：紧支撑分布、原子 correction 与无限非零

2026-10-01。新独立analytic稿，已独立审定通过，见 BISECTOR_HANKEL_ANALYTIC_REVIEW_ZH.md。输入源为 PRIMITIVE_BISECTOR_HERMITE_ZH.md（终源f5226691…，已独立审定并提交R26）；本文明确重建同一Cramer矩表示，不移用旧full-grid Γ或分母。本文自足给出分布计算，并把它接到实际新族。

## 0. 实际结果与尚缺部分

对每个原角θ，真实J_n(θ)恰为[0,λ_θ]上的order≤2紧支撑分布的矩，其中

λ_θ=max{U²/16,V³/432}<1， U=2+2cosθ，V=4−U。

对任意非零原有理方向q，leading Hankel D_N(J(q))在无穷多个N非零。若原指定关系Ξ_q=0，则这些D_N是原K中的非零代数数。

每个其它嵌入的完整代数correction不是丢掉，而是同一区间分布加一个固定δ₁原子。因此所有嵌入均有真正Hankel上界

limsup N^−2 log|σ det H_N(A(q))|≤log(λ_σ/4)。          (Arch)

原子不把N²容量放大到[0,1]，因为其rank恰1。更重要的是，这个N²上界对代数序列A(q)无条件已成立；统一严格负的leading N² complete-denominator预算会无条件矛盾，不能作为利用Ξ_q=0的机制。真正关系收益只能来自rank1 outlier/cofactor的次阶，或新的relation-sensitive结构。已知row格的13.5[K:Q]只是粗成本。

## 1. 同一个Cramer解的固定measure表示

记

W(z)=(4−z)(z−U)²， I₀=(0,U)，I₁=(U,4)，
dμ(z)=dz/√(z(4−z))， ℓ₀=π−θ，ℓ₁=θ。

圈矩为a_i(n)=∫_(I_i)W(z)^n dμ，b_i(n)=∫_(I_i)zW(z)^n dμ。原S_n=s₀+s₁z解

a_i s₀+b_i s₁=ℓ_i。

已审一般even Dixon公式在r=1的专化给

D_n=a₀b₁−a₁b₀=π√(UV)τ_n，
τ_n=U^(2n)V^(3n)((2n)!)²/[n!(3n+1)!]。

对应旧一般公式见 PRIMITIVE_RELATIVE_EVEN_ZH.md §2；这里U是新角参数，不声称新的√UV在K。

对原triangle坐标ρ∈[0,1]、w∈[−1,1]，置

q(w)=U/4+Vw²/4， z_*(w)=U/q(w)，
Ψ(ρ,w)=ρ⁶·(U²V³/16)w²(1−w²)²，
dω=½ ρ³q(w)/(1−ρ²q(w)) dρdw。

原物理积分为J_n=s₀T₀(n)+s₁T₁(n)，其中T_k=∫Ψ^n z_*^k dω。Cramer精确给

J_n=(1/D_n){ℓ₀∫_(I₁×triangle)(z−z_*)W(z)^nΨ^n dμdω
            +ℓ₁∫_(I₀×triangle)(z_*−z)W(z)^nΨ^n dμdω}。 (Cramer)

所有幅度在此不依赖n。注意第一项允许变号，不能偷换成全正measure。

置M₀=4U²，M₁=4V³/27，P_+=M₀M₁=16U²V³/27。把两项分别经

(z,ρ,w)↦x=W(z)Ψ(ρ,w)/P_+

pushforward，并把常数ℓ_i/(π√UV)及显示振幅并入，得到固定signed measureν_U。由于

τ_n/P_+^n=(1/2)_n²/[(2/3)_n(4/3)_n]，

便有

**J_n(θ)=r_n∫x^n dν_U(x)， r_n=(2/3)_n(4/3)_n/(1/2)_n²。** (Moment)

这对n=0也成立：这里采用自然延拓P₀=0、Q₀=S₀=1、固定m=1，J₀=Ξ(θ)−1/2。

## 2. ν_U确为有限measure，且support正确

circle measure的两个端点奇性均可积。z,z_*∈[0,4]，振幅有界。triangle只在ρ=1,w=±1有分母零；附近

1−ρ²q(w)≥c_U[(1−ρ)+(1−|w|)]

且二变量1/(s+t)局部可积。因此ν_U的总变差有限。

Ψ最大值G=U²V³/108。两circle区间最大值分别M₀,M₁。故outer I₁项的support≤G/M₀=V³/432，central I₀项≤G/M₁=U²/16。整个ν_U support在[0,λ_U]，没有负phase或被删掉的端点。

## 3. inverse Dixon是真实有限阶分布，不只是形式矩乘子

令U_B~Beta(2/3,5/6)、V_B~Beta(4/3,1/6)独立，μ为乘积U_BV_B的概率分布。则

r_n=(2n+1)²∫t^n dμ(t)。

对η_U=μ *_Mellin ν_U，定义

⟨𝒯_U,f⟩=∫[4x²f''+8xf'+f]dη_U。

于是𝒯_U=4∂²(x²η_U)−8∂(xη_U)+η_U，order≤2，support⊂[0,λ_U]，矩恰为J_n。此分布等式保留全部端点delta及导数；不只在开区间内求导。

对原固定q，𝒯_q=Σq_aν_a𝒯_(U_a)，ν_a=sinθ_a/sinθ₁。其support⊂[0,λ_q]，λ_q=max_(q_a≠0)λ_a。

## 4. 每个角的负一次幂主项及全q非有理性

此处可以直接从(Cramer)重证原稿的非零首阶：circle峰为z₀=0及z₁=(8+U)/3；triangle峰为ρ=1、w=±1/√3。在后两点z_*=6U/(U+2)，且

z_*−z₀>0， z₁−z_*=(4−U)²/[3(U+2)]>0。

故每个达到最大phase的Cramer振幅严格正。circle峰贡献n^−1/2，triangle的一个endpoint与一个Gaussian方向贡献n^−3/2。于是ν_U的矩具有正的λ_U^n n^−2首项；若两个rate相同，两项正首项相加。r_n∼(3√3/2)n，得到

J_n(θ)∼C_θ λ_θ^n/n， C_θ>0。

对于本原角，λ两分支各严格单调。跨分支相等会给27U_a²=V_b³；对原K的这个纯代数等式取norm，得

27^[K:Q]·Φ_M(−1)²=Φ_M(1)³。

圆分在±1的标准整数值只允许M=3，而它只有一个上半本原角。因此不同角的λ两两不同。这里取norm的是代数U,V等式，不是未知period关系。

任何非零q支持中有唯一最大λ角，故

J_n(q)∼C_q λ_q^n/n， C_q≠0。                          (Asympt)

一个有理生成函数的系数最终是有限个polynomial(n)α^n之和，不能有这个非零n^−1首项。因此∑J_n(q)z^n非有理。也可用紧支撑分布的多项式矩唯一性把它等价为𝒯_q不是有限点支撑分布。

Kronecker给无穷多个leading Hankel非零；无需声称所有N非零或全分布正。原文定位：Bakan–Berg, arXiv:1605.01196v2 §2 Theorem A、式(2.1)–(2.2)，印刷p4，已核原PDF。

## 5. 全嵌入的Hankel容量，rank1原子完整保留

有限阶分布版Andréief是多项式展开的精确式：

D_N(𝒯)=(1/N!)⟨𝒯^(⊗N), VDM_N(x)²⟩。

每个变量degree≤2(N−1)，区间Markov把每变量至多二阶导数控制为C N⁴倍sup。于是

|D_N(𝒯)|≤(C N⁴)^N/N!·t_N([0,λ])²，

得到limsup N^−2log|D_N|≤log(λ/4)。

其它实嵌入严格使用原代数恒等式

σA_n(q)=J_(σ),n−Ξ_(σ)，

其中J_(σ),n=Σq_aσ(ν_a)J_n(θ_(σa))。这是新的实际signed sequence，其𝒯_σ仍order≤2、support≤λ_σ<1。Ξ_σ是该嵌入对应的真实固定period组合，不被假设为0。

矩阵correction等价于𝒯_σ−Ξ_σδ₁。VDM在两个变量同时为1时为0，因此只有一次原子项：

D_N(𝒯+cδ₁)=D_N(𝒯)
+c/(N−1)!⟨𝒯^(⊗(N−1)),VDM_(N−1)²∏(1−x_i)²⟩。

第二项同样受区间[0,λ]的Markov和Vandermonde控制，log增量仅O(NlogN)。遂证明(Arch)，而不是把support粗包成[0,1]。

## 6. 精确一次period结构及新ordinary接口

同一方向H_N(J(q))=H_N(A(q))+Ξ_q·11ᵗ，因此其det在Ξ_q中至多一次。

可显式用首一整basis

1，(x−1)，(x−1)x，...，(x−1)x^(N−2)

同时作行列变换，det变化为1。period原子只留下(0,0)位；下右块恰是

H_(N−1)((E−1)²J_n(q))，

其中E是n→n+1。其entries都已在K，因为period常数被二阶差分精确消去。因此period系数为这个明确Hankel minor。

新原稿的ΔJ=β_n×有理circle-dual行、β_n/τ_n=4/binom(6n+2,3n+1)，可以直接进入该block的真实分母/content计算。这里没有原full-grid高次数B矩阵，也没有把旧Γ带来。

## 7. 必须保留的结构性sanity：N²容量本身不探测关系

无论Ξ_q是否为0，A_n(q)=J_n(q)−Ξ_q本来就在K。其生成函数是J(q)生成函数减Ξ_q/(1−z)，所以仍非有理。Kronecker因此无条件给无穷多个N的d_N=detH_N(A(q))∈K×。

同时§5的全部嵌入N²容量界也无条件成立：每个σA对应紧区间分布减固定δ₁。故任何真正清同一d_N的正规化，如果对所有充分大N给

limsup_N [log denominator_cost_N/N²]+Σσlog(λ_σ/4)<0，

其中denominator_cost_N>0是使代数norm整数性成立的乘法正规化费用。这样的不等式都会在无条件非零子列上违反该整数性。这不是一个尚可期待改善分母来达到的leading阈值，而是必须通过的sanity约束。

准确量词是‘所有充分大N’，或一条已知d_N无条件非零的子列。若未来另选一条仅知detH_N(J)非零、而detH_N(A)可能全为0的特殊子列，那已经额外使用relation-sensitive零点信息，本文不提供也不排除这种新机制；不能称它来自leading容量本身。

原源共同整数D_n=2T L_(3n+1)L_(6n+1)满足logD_n=9n+o(n)。逐row按i+N−1清分母只给

log∏_(i=0)^(N−1)D_(i+N−1)^[K:Q]/N²→(27/2)[K:Q]。

这与analytic bound配对的显示常数至少[K:Q](27/2−log64)>0，当然未给负阈值；但更精确content的任务也不能再表述成‘把同一个统一leading N²常数降到负’。

## 8. 真正下一步是一次cofactor和outlier次阶

记C_N=detH_(N−1)(∆²J)。由§6，精确有

D_N(J)=D_N(A)+Ξ_q C_N。

当H_N(J)可逆时，矩阵det lemma还给

C_N/D_N(J)=1ᵗ H_N(J)^−1 1。

这是纯代数恒等式，没有正性假设。若要用positive-measure Christoffel kernel或Green函数的O(N) outlier渐近，必须先核当前signed order2 distribution是否满足相应假设，不能直接借用正测度定理。

有希望的验收对象是：实际清分母后N²共同部分的精确抵消，以及C_N与D_N(A)剩余O(NlogN)/O(N)量，或一个使Ξ_q=0改变非polar support的另一矩阵。rank1原子消失可能在这一较低尺度产生收益，但不改变已经核准的leading N²容量。

旧full-grid的高rank period矩阵与联合CT域确实可能在领先容量上区分关系；本新族的ones矩阵不能借用该结论。有限处仍须从新∆J的Beta/circle接口独立计算。
