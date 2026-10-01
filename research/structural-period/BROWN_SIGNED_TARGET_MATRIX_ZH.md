# Brown 多参数入口：保同一 q 的 signed Gram 矩阵与原 K 分母格

2026-10-01。新稿，已通过独立几何及算术审读，见 [BROWN_SIGNED_TARGET_MATRIX_GEOMETRY_REVIEW_ZH.md](BROWN_SIGNED_TARGET_MATRIX_GEOMETRY_REVIEW_ZH.md) 与 [BROWN_SIGNED_TARGET_MATRIX_ARITHMETIC_REVIEW_ZH.md](BROWN_SIGNED_TARGET_MATRIX_ARITHMETIC_REVIEW_ZH.md)。本文明确改用 full-grid H_L 高极点 Mellin 扩大族，**不是**把 primitive W^nS_n 的真实率或分母理想移植过来。给出可验的单一目标矩阵及其精确算术格；没有证明 transfinite-diameter / 全 norm 阈值。

## 0. 实质结论与量词

固定 M≥3，L=M/gcd(M,2)，原实圆分域 K；固定非零整数方向 q=(q_a)（有理方向先清固定分母），明确设 θ_a=2πa/M，Λ_a在本文表示已经除sinθ_a的基本triangle period：Λ_a=Cl₂(θ_a)/sinθ_a=2Λ_Lob(πa/M)/sinθ_a。又ν_a=sinθ_a/sin(2π/M)，所以 Ξ_q=Σ_aq_aν_aΛ_a=[2/sin(2π/M)]Σ_aq_aΛ_Lob(πa/M)。它恰为原有理q关系的固定非零倍数，未把q换成一个新的代数系数方向；假定relation仅为指定嵌入下Ξ_q=0。

1. 存在一个明确的两参数乘法闭合 Mellin 代数，使每个 Gram entry 精确为

G_q(D)=B(D) Ξ_q+A_q(D)， B(D)∈Mat_N(Z)， A_q(D)∈Mat_N(K)。

没有附加未控制的log或其它period，且 B(D)不是零矩阵。
2. 对每个M、每个非零q，可选整数多项式基和 J(D)=O_(M,q)(D)，N=(D+1)²，使 sign(q_*)G_q(D) 对全部非零实、复系数向量都正定。证明用同一 H_L 族自己的已审κ=2严格角率排序，不借 primitive signed率。
3. 原K的 coefficient lattice Λ_D 与整数指数 I_D=[O_K^N:Λ_D]可以精确定义并用整数Smith算法计算。在假设Ξ_q=0下，非退化给

**I_D · |Norm_(K/Q) det A_q(D)| ≥1。** (Arithmetic)

其余嵌入必须按§6另行界定，不能共轭未知period relation。尚没有证明左侧解析上界趋于0。

## 1. Brown 原文的准确适用点

已读 Francis Brown, *Mellin transforms, transfinite diameter and rational approximations of integrals*, arXiv:2604.20741，§§2–3、7，尤其Theorem7.2及§1.5。
https://arxiv.org/pdf/2604.20741

本文借其 Gram/Vandermonde 和 denominator-lattice 思路。Brown原型在Q上；这里signed measure及K算术的断言由本文另行证明，未直接扩大其定理的假设。原文的 irrationality criterion 本身不提供指定q的线性无关结论，且明确把该推广留待以后。这里必须另证所有 entries 落在同一KΞ_q+K、signed矩阵非退化、以及原K全部嵌入的账目。以下逐项做这三件事；不把Brown定理直接称为已经证明本问题。

既有 primitive 条件只针对每个 W^nS_n 的 angular primitive jets；没有证明这些权重在乘积下闭合。因此不直接将它们作为Gram基函数后继续假定相同period约束。本稿使用下一节可直接核验的替代闭合代数。

## 2. 真正闭合且只含同一目标的 Mellin 代数

在实(x,y)平面置

R=x²+y²， H_L(x,y)=Im(x+iy)^L，
V=4H_L(x,y)²/(1−R)²。

取顶点0、1、e^(iθ_a)的原triangle Δ_a，0<θ_a<π，Lθ_a∈πZ；Λ_a=Cl₂(θ_a)/sinθ_a是上述normalized simple-pole基本period，ν_a=sinθ_a/sinθ_1∈O_K。定义

I_a(i,j)=1/sinθ_a ∫_(Δ_a) R^i V^j dxdy/(1−R)， i,j≥0。

这是原 high-pole polynomial积分：numerator=4^j R^iH_L^(2j)，degree 2m，m=Lj+i；pole order=2j+1，即 t=2j。顶点零阶≥2j，故全部积分收敛，包括 t=2j 的边界值。近顶点总体径向阶为−1、面积Jacobian补一阶，确可积。

simple-pole圆周平均为4^j b_j=binom(2j,j)，其中b_j=binom(2j,j)/4^j。full-grid angular primitive在所有目标角为0，故log槽消去。已审Euler高pole恒等式给

**I_a(i,j)=β(i,j)Λ_a+α_a(i,j)，**

**β(i,j)=binom(2j,j) binom(Lj+i,2j)∈Z， α_a(i,j)∈K。** (Period)

2j≤Lj+i，故没有负上标或未定义binomial。对j=0同样β=1。该式是原high-pole评价的精确同对象应用，并未对归一化 b_j 后的其它族偷换分母。

令L_q(T)=Σ_a q_aν_a I_a(T)，按R,V的多项式T线性延伸。则

L_q(T)=β(T)Ξ_q+α_q(T)， β(T)∈Z、α_q(T)∈K， T∈Z[R,V]。

因此对任意整数多项式基f_1,…,f_N∈Z[R,V]，矩阵

G_q=(L_q(f_if_j))

确实具有所需BΞ_q+A形式。乘法闭合已经验证，不能与只对单个权重成立的primitive约束混同。

在标准simplex坐标s,t中，R_a=s²+X_ast+t²∈O_K[s,t]，

4H_L²=−[(s+ζ_a t)^L−(s+ζ_a⁻¹t)^L]²∈O_K[s,t]。

所以所有α_a都在原K，σ(α_a)按相应角的代数评价置换；构造没有把sinθ_a本身强加进K。

## 3. 几何条件与二维 ancillary image

V≥0，且在每个triangle上有有限essential supremum。其精确角排序来自已审 CYCLOTOMIC_GEOMETRY_NONVANISHING_PRIMITIVE_ZH.md §2 的κ=2结论：若θ_a<θ_b，则

S_a:=ess sup_(Δ_a)V > S_b。

这里V较该文相位多一个固定因子4，排序不变。所有σ与角都固定，不依赖D。

R,V在triangle内部的某个开集Jacobian非零：极坐标下R=r²，V=4r^(2L)sin²(Lφ)/(1−r²)²，只需r>0、sin(2Lφ)≠0。故其Zariski image是A²，所选不同R,V单项式没有隐藏代数关系。

顶点的表观pole可在原K上具体处理。在simplex坐标定义

P_a(s,t)=[(s+ζ_at)^L−(s+ζ_a⁻¹t)^L]/(ζ_a−ζ_a⁻¹)∈O_K[s,t]。

整数性来自(ζ^k−ζ^−k)/(ζ−ζ⁻¹)=U_(k−1)(X_a/2)。取h=1−R_a，则V=(4−X_a²)(P_a/h)²。每个圆顶点处，full-grid零线与circle横截，故(h,P_a)为原K的étale局部坐标。blow-up图P_a=hτ上，V regular，dsdt/h成为regular二维form；实triangle的τ有界。可去掉不接触实链的strict pole transform。这具体满足Brown§2.1的边界blow-up要求，没有加入sinθ_a扩域。

对固定q，定义有限signed measure

μ_q=Σ_a q_aν_a·(normalized triangle measure)_a。

在共同实(x,y)坐标中，它等于 [Σ_a q_a 1_(Δ_a)] dxdy/[sinθ_1(1−R)]。该等式只用于本嵌入的符号/几何证明；原域系数由§2的simplex表示控制。

## 4. J=O(D) 的统一 signed Gram 非退化

令a_*为q_a≠0中最小的θ_a，ε=sign q_(a_*)。则S_*最大且唯一。若有其它支持角，取

S=max_(a≠a_*,q_a≠0)S_a < S_*。

选S<V_-<V_+<S_*及一个小闭矩形

Ω=[r_-,r_+]×[V_-,V_+]

包含于该角的一个局部逆函数分支的image中；可以取全部端点有理。此矩形只来自a_*，该分支的positive Jacobian measure有连续正density下界c_*>0，因而εμ_q的pushforward支配c_*倍Lebesgue measure。无需假设整个多分支pushforward处处连续。若无其它支持角，矩阵原已定号，不需要下面压制步骤。

为显式覆盖所有系数向量，写每个坐标区间为[(A−B)/C,(A+B)/C]，A∈Z，B,C∈Z_(>0)。定义整数多项式

ℓ_i(t)=(2B)^i P_i((Ct−A)/B)，

其中P_i为标准Legendre多项式。由2^iP_i的整数系数公式，ℓ_i∈Z[t]；其矩形内L² norms为

∫ℓ_iℓ_j dt=δ_ij (2B)^(2i)·(2B/C)/(2i+1)。

对R,V两坐标取这种基，p_(i,j)=ℓ_i(R)ℓ_j(V)，0≤i,j≤D，N=(D+1)²。因为2B≥2，存在固定c₀>0，使任何复系数列z满足

∫_Ω |Σ z_(i,j)p_(i,j)|² dR dV
 ≥c₀(2D+1)^(-2) ||z||²。

整个image闭包有界。Legendre递推给固定C₀≥1，使其上 |p_(i,j)|≤C₀^(2D)。于是所有其它角的总variation质量C₁给负部分上界

C₁ N C₀^(4D) S^(2J)||z||²。

现在先用证明用的辅助基

**fhat_(i,j)=V^J p_(i,j)， J=J(D)。**

独占矩形给正部分下界 c₂ V_-^(2J)(2D+1)^(-2)||z||²。选择一个固定整数K大于 2logC₀/log(V_-/S)，再加有限J₀，使

J(D)=KD+J₀

对全部D保证正下界大于负上界。这样

辅助Gram对每个非零复系数列均定号。最终算术对象改回原单项式基

**f_(i,j)=V^J R^iV^j，0≤i,j≤D。** (FinalBasis)

两基在同一实函数空间内相差一个实可逆、实际为整数三角的矩阵T_D。Ghat=T_D^t G T_D，Bhat=T_D^t B T_D，Ahat=T_D^t A T_D必须同时变换。因而最终单项式矩阵也满足

**ε z*G_q(D)z>0，所有非零z∈C^N。** (Definite)

T_D通常非幺模；这里重新以(FinalBasis)定义A、B和后面的lattice，不把某个非幺模det因子单独约掉而声称免费改善净量。特别detG_q≠0，这就是同一个q关系方向矩阵，不是无关正定矩阵。

量词是∀M、∀固定非零q，存在上述有限数据与K,J₀；不宣称常数对M有统一数值。固定M时可对有限个可能a_*先选矩形，并将其它支持角上界放宽为下一较小的全部角上界，故K可取仅依M；J₀可依q调整。模块shift的代价必须计入后续容量和分母，不能把localization当免费操作。Legendre整尺度只用于证明全向量下界，未被不必要地加入最终算术module。

由于f_(0,0)=V^J，B的对应对角元为β(0,2J)>0。并且G、A、B实对称、G定号，所以G⁻¹B相似于实对称矩阵，其非零eigenvalues个数恰为rankB。故

**det(A+T B)=detG·det[I+(T−Ξ_q)G⁻¹B]**

是T的非恒定多项式，degree恰rankB。这个结论确认det确实保留target，仍不等于任何未知relation已被否定。一般不可把rankB预设为小；例如有无近似的表达

β(i,j)=CT_(t,z)[(1+t)^i((1+t)^L(1+z)²/(t²z))^j]，

以及在整径向基(R−1)^i下的矩阵公式

B_(i,j;k,l)=binom(2n,n)binom(Ln,2n−i−k)，n=2J+j+l；下标负数或大于上标的binomial均取0。

这些式子只提供后续实际rank/flag计算入口，未证明全N rank或低rank。

## 5. 原K coefficient lattice 与精确整数指数

设G_q=BΞ_q+A。定义

Λ_D={c∈O_K^N : Ac∈O_K^N，Bc∈O_K^N}。

因B整数，第二条件自动成立。Λ_D是O_K^N中的满格，其有限指数

I_D=[O_K^N:Λ_D]

是实际矩阵分母/content对象，不等于逐entry分母的粗乘积。

可有效计算这个对象：取整数D_*清A的全部entries，C=D_*A∈Mat_N(O_K)。在固定O_K整数基下，把C的乘法表示成整数矩阵ρ(C)，令其整数Smith factors为s_1,…,s_(rN)，r=[K:Q]。则

**I_D=∏_(i=1)^(rN) D_*/gcd(D_*,s_i)，** (Index)

零Smith factor按gcd(D_*,0)=D_*。这是映射 C:O_K^N→(O_K/D_*)^N 的image大小，因此不依赖所选common denominator或整数基。它保留跨entries、跨columns的真实共同content；没有扫描有限prime就猜净量。

在原指定嵌入假设Ξ_q=0时，G_q=A，(Definite)迫detA≠0。于是AΛ_D⊂O_K^N也是满格，covolume恒等式给

[O_K^N:AΛ_D]=I_D·|Norm_(K/Q)detA|∈Z_(≥1)，

即(Arithmetic)。这是一个合法的same-q relation检验：若能给该乘积严格小于1的全norm解析上界，才产生矛盾。非退化本身不产生这个不等式。

## 6. 其余嵌入与容量界必须怎样进入

绝不从Ξ_q=0推出其它嵌入的period关系。对每个σ:K→R，定义由对应角置换及σ(ν_a)得到的几何矩阵G_(q,σ)和实period组合Ξ_(q,σ)。它们只是明确的新实数，不是声称对未知period值有代数Galois作用。逐项代数评价给

**σ(A)=G_(q,σ)−B Ξ_(q,σ)。** (Conjugates)

主嵌入才可在假设下使用G_q=A。对其它嵌入，必须同时控制右边两项，不能把σ(A)的det擅自换成另一个正定Gram的det。

signed Andréief恒等式及total variation给

|detG_q|≤||μ_q||^N/N!·t_(M_D)(K_q)^2，

t_(M_D)(K_q)=sup_(z_1,…,z_N∈K_q)|det(f_i(z_j))|。

这里模块M_D采用最终单项式基并包含V^J shift，其代价全部在t中。由于J随D增加，M_D通常不嵌套；当前只使用每个有限module的Vandermonde不等式。未来若使用Brown的递增filtration / supremal transfinite-diameter极限，必须另证适用，不能机械套用。其它σ可先用(Conjugates)的entry bounds和Hadamard，或未来更强的矩阵估计；B的binomial整数高度也必须计入。于是一个真实而尚待证明的目标是

I_D · [||μ_q||^N/N!] t_(M_D)(K_q)^2
 ·∏_(σ≠id)|det(G_(q,σ)−B Ξ_(q,σ))| <1。

这不是只压主嵌入误差的条件。尚未证明它对任何一般M,q成立，更没有算定I_D的渐近或该模块容量。

## 7. 与既有primitive主线的边界

本稿完成了一个可验的signed Gram/ideal对象：它确实保留单一q目标，且可证明非退化。它没有解决primitive W^nS_n的乘积闭合；没有把该族的signed真实率、local Cartier密度或分母ideal移到full-grid高pole矩阵；也没有从Brown本来的irrationality结论直接跳成线性独立。

下一实际验收是(Index)的全参数局部分解与(Conjugates)的全norm容量界，并检查其严格阈值。若这些失败，仍只是这个明确module选择失败。不能再将“矩阵非零/正定”说成已探测到原relation为假。
