# Cyclotomic-ideal univariate auxiliary：原 period、exterior error 与精确 cofactor ideal

2026-10-01。已独立审读通过。此处更换辅助空间；原M、K、整数q与Ξ_q不变。矩阵维数为D+1，不能沿用旧D²维Gram的预算。本稿不声称已经获得胜出的算术不等式。

## 1. 无新增 period 的 compact integral

原normalized triangle period具有精确表示

I(α)=∫₀¹(−log y)/[1+(α−2)y+y²]dy。

可从已证Stieltjes表示通过 z=4s²/(1−s²)、s=(1−y)/(1+y)得到；等价地展开quadratic kernel后逐项积分。设原primitive angles为θ，wθ=qθνθ，αθ=2−2cosθ。令

Φ(y)=Φ_M(y)=∏_θ[y²−2cosθ·y+1]∈Z[y]，d₀=degΦ=2r，
Q_q(y)=Σ_θ wθ Φ(y)/[y²−2cosθ·y+1]∈K[y]。

则degQ≤d₀−2，且

Ξ_q=∫₀¹(−log y)Q_q(y)/Φ(y)dy。                       (1)

q≠0时Q≠0（不同quadratic poles的partial fractions唯一）。Φ在[0,1]严格为正，所有roots均在该interval外。固定整数可清除Q的全部系数分母。

这里没有新pole，也没有log2项。作为对照，仅取y^{Mi}会把quotient evaluation压到x=y^M的endpoint1；本稿不作这种限制。

## 2. 新整数空间及任意产品的精确 period reduction

选J≥0为M的倍数，取

f₀(y)=y^J，
f_i(y)=y^J Φ(y)y^(i−1)，1≤i≤D。

这些是整数多项式。记signed measure dμ_q=(−log y)Q_q(y)/Φ(y)dy，定义G为其Gram。

由于Φ整除y^(2J)−1，且所有涉及f_i、i≥1的产品都含Φ，严格有

G=Ξ_q e₀e₀ᵗ+A， A∈Mat_(D+1)(K)。                    (2)

写A=[[a,vᵗ],[v,C]]，则

a=∫₀¹(−log y) [(y^(2J)−1)Q_q(y)/Φ(y)]dy，
v_i=∫₀¹(−log y)Q_q(y)y^(2J+i−1)dy，
C_(i,j)=∫₀¹(−log y)Φ(y)Q_q(y)y^(2J+i+j−2)dy。        (3)

(3)的三个被积numerators都是实际polynomial。每个monomial integral恰为1/(n+1)²，因此全部entry明确属于K。更一般地，任何同一空间中的f=y^J(c+Φp)、g=y^J(c′+Φp′)都满足fg≡cc′ modΦ，其period coefficient恰为cc′；没有只检查单独basis后遗漏交叉产品。

## 3. signed nonzero Schur error与所有嵌入

对每个实嵌入σ，Qσ为固定非零实polynomial；在足够靠近y=1的interval内其符号恒定。Φ>0、−logy>0，故μσ在那里符号恒定，density只有固定阶vanishing。

取J=M ceil(κD/M)。存在仅依赖固定q,M的κ_*，使所有固定κ>κ_*、充分大D时，Gσ在全部嵌入上定号。

证明：负号部分支撑在[0,a]，选择正号subinterval[b,c]⊂(a,1)。degree≤D+d₀−1 polynomial在[b,c]的Gram最小特征值至少exp(−CD)，而[0,a]上sup至多exp(C′D)乘coefficient norm。公共y^(2J)给比率(a/b)^(2J)，κ足够大使负贡献小于正贡献的一半。这同时适用于本空间及其C子空间，有限多个σ可统一κ_*。

因此Cσ均非奇异。定义

z=C⁻¹v，s=a−vᵗz，Eσ=σ(s)+Ξσ，
Ξσ:=∫dμσ。

Eσ恰为Gσ的Schur complement。令εσ∈{±1}使εσGσ正定，则严格有

εσEσ=min_(deg p≤D−1) ∫₀¹ y^(2J)(1−Φ(y)p(y))² εσdμσ(y)。       (4)

故Eσ≠0。这里Ξσ是实际对应实integral，不对未知period relation作代数共轭。

令ρ_*>1是[0,1]的Bernstein ellipses中首次遇到Φ roots的参数。对任意1<ρ<ρ_*，1/Φ在闭ellipse Eρ内解析，Chebyshev approximation给degree≤D−1的实p使

sup_[0,1]|1−Φp|≤Cρ^(−D)。

代入(4)、使用total variation与y^(2J)≤1，得

0<|Eσ|≤Cσρ^(−2D)。                                  (5)

这是exterior-root interpolation误差，不是endpoint Christoffel误差。若designated Ξ_q=0，则s=E_id≠0，从而detA≠0。其它嵌入满足σ(s)=Eσ−Ξσ：若Ξσ≠0，它趋于非零常数；若Ξσ=0，它按(5)趋零。因此在至少一个原relation嵌入下

|Norm(s)|≤Cρ^(−2D)。                                 (6)

可保留多个zero embeddings作更强bound，但本稿不假设其个数。

## 4. 精确 arithmetic cancellation：growing block determinant全部消失

令新的实际最大可积格

Γ={x∈K^(D+1):Ax∈O_K^(D+1)，x₀∈O_K}。

它正是rank-one period stack的格。本文covol严格采用相对归一化：covol(Γ)=covol_Minkowski(Γ)/covol_Minkowski(O_K^(D+1))，所以基准O_K^(D+1)的covol为1。假设detA≠0，令fractional ideal

𝔍=O_K+sO_K+Σ_(i=1)^D z_iO_K。                        (7)

则有精确恒等式

|Norm(detA)|·covol(Γ)=|Norm(s)|/Norm(𝔍)。              (8)

证明：A⁻¹的第0行是s⁻¹(1,−zᵗ)。令y=Ax，则Γ映为O_K^(D+1)中满足s⁻¹(y₀−zᵗy′)∈O_K的子格。像的有限商是

𝔐/O_K， 𝔐=O_K+s⁻¹O_K+Σs⁻¹z_iO_K=s⁻¹𝔍。

其index为Norm(𝔐)⁻¹=|Norm(s)|/Norm(𝔍)。再乘A的相对covolume因子即得(8)。该证明在Dedekind ideal语言下成立，不假设O_K为PID。

因此detC的D²-scale capacity与其共同arithmetic content在(8)中精确取消。不能再把detC的衰减算作免费优势。真正仍需控制的，是(7)的cofactor denominator ideal：若Δ=detC、u=adj(C)v，则

𝔍=O_K+Σ(u_i/Δ)O_K+(a−vᵗu/Δ)O_K。                  (9)

dividing byΔ可能带入entry-denominator之外的新prime；(9)完整保留它们。要由(6)得到矛盾，必须证明−logNorm(𝔍)<2Dlogρ+O(1)的严格足够上界，而不是只清除moment entries。

## 5. 实际 growing block 的 Cauchy-square / Christoffel 结构

置W(y)=Φ(y)Q_q(y)，degW=d固定，系数W_j∈K。则

C_(i,j)=Σ_(a=0)^d W_a/[2J+i+j+a−1]²，1≤i,j≤D。      (10)

base moment functional是正测度y^(2J)(−logy)dy，其moment matrix

H_D^(2)=(1/[2J+i+j+1]²)_(0≤i,j<D)

非退化。Borchardt精确恒等式给

det H_D^(2)=det(1/[2J+i+j+1])·perm(1/[2J+i+j+1])。    (11)

前者是显式Cauchy product；后者不能自动当作unit或取消。

更具体地，设W=w_d∏_(a=1)^d(y−β_a)，P_n为base正measure的monic orthogonal polynomials。Christoffel determinant identity给

detC=w_d^D detH_D^(2)·(-1)^(Dd)
      det(P_(D+j−1)(β_i))_(1≤i,j≤d) /
      ∏_(i<j)(β_j−β_i)。                             (12)

重根取标准confluent limit。这里d固定、base全部norm严格非零，所以该定理的实际假设成立；与旧growing-degree Cartier perturbation不同。(12)不等于Smith定理，也不控制(9)中共同cofactor content。

一手来源：Krattenthaler, Advanced Determinant Calculus, Eq.(3.9), https://arxiv.org/pdf/math/9902004 ；Krattenthaler, Hankel determinants of linear combinations of moments of orthogonal polynomials, II, Theorem1, https://doi.org/10.1007/s11139-021-00514-8 。

## 6. 可验证的基线与剩余关键问题

(3)中除一个corner外，全部entry-denominators位于短interval[2J+1,2J+2D+O_M(1)]，不再有M步长。长prefix只需付一个坐标，故对fixedκ的D²主阶没有影响。这是原新矩阵的实际结构优势，但不替代(9)。

目前的精确目标是：利用(10)–(12)证明cofactor ideal𝔍的linear-in-D高度与明确常数，或证明这个新family也存在足以阻碍(6)的实际cofactor成本。未完成此目标之前，不宣称新的period不等式已胜出，也不以generic row LCM重复旧D²预算。

## 阅读导航

[独立审读与准确范围](BROWN_CYCLOTOMIC_IDEAL_RANK_ONE_AUXILIARY_REVIEW_ZH.md)；[本轮综合结论](ACTIVE_PROOF_MAP_ZH.md#12-r33真实渐近受限排除与cofactor理想)。
