# CT 联合域、最大 coefficient lattice 与真正全 norm 阈值

2026-10-01。独立续稿，已独立审定通过（见 BROWN_CT_FULL_NORM_AND_CONTENT_REVIEW_ZH.md 及 BROWN_CT_ROW_CLEARING_AUDIT_ZH.md）；不改变已冻结 SIGNED_TARGET_MATRIX。仍是同一 full-grid/high-pole R,V 家族、同一整数q、原K与最终单项式basis。本文给全嵌入容量对象和最大column-content格；未证明严格阈值。

## 0. 结果

1. 每个其它嵌入的 Aσ=Gσ−ΞσB 可精确写成同一函数基在“几何链 ⊔ CT torus”上的 complex Gram。未知Ξσ只进入固定测度总变差，log代价为O(N)，不必用exp(O(DN))的period矩阵entry粗界代替。
2. 允许fractional column系数、但保持A与B输出都整的最大格Γ，其相对covolume Δ_D 可以小于1。一个矩形整数stack的Smith因子给精确Δ_D；这比仅允许整数column的冻结稿Λ更充分地记录共同content。
3. 在假定Ξ_q=0下，Δ_D·|Norm detA|是正整数。结合CT联合域给§4的真实充分阈值；不共轭未知relation。
4. 可以严格算出当前安全row-clearing的D³主项，但它只是Δ_D的上界。真实Smith净量和真正联合域容量尚未算出。

## 1. 全部归一化保留的 CT Gram

沿用最终基 f_(i,j)(R,V)=V^J R^iV^j，0≤i,j≤D，N=(D+1)²。所有变化后的G、A、B同时使用这一基。

记

F_CT(t,z)=(1+t,(1+t)^L(1+z)²/(t²z))， t,z≠0。

由二项式定理，精确有

β(i,j)=CT_(t,z)[(1+t)^i((1+t)^L(1+z)²/(t²z))^j]。

因此对任何ρ>0，

**B_αβ=∫_(|t|=ρ,|z|=1) f_α(F_CT)f_β(F_CT)
              dt/(2πit)·dz/(2πiz)。** (CTGram)

绕数和两个2πi归一均为1。基函数已包含V^J，不另漏掉公共shift。上述是bilinear Gram，不是把复杂函数误当Hermitian正定。CT measure在圆参数下总变差为1。

定义完整紧像

K_CT(ρ)={F_CT(t,z): |t|=ρ, |z|=1}⊂C²。

保留全部fibers，不选某个分支。由于t,z不为0，Laurent分母没有path pole。1+t可以为0，但本模块只有非负R,V次幂，不产生新的pole。

也可将|t|=ρ改为任何分段光滑闭轮廓γ⊂C×，绕0指数1。积分仍是同一CT，测度总变差为

m_γ=∫_γ |dt|/(2π|t|)，

是固定有限常数。一般轮廓的全部像K_CT(γ)必须保留，不能只用某个最小V fiber代替它。

## 2. 其它嵌入的共同complex Gram

对每个σ:K→R，已审代数评价给

σ(A)=G_(q,σ)−B Ξ_(q,σ)。

这里Ξ_(q,σ)由相应角置换及σν定义；不对指定关系Ξ_q=0作Galois共轭。G_(q,σ)仍由原R,V多项式基在其带signed权的几何链上积分。

给CT torus赋复测度 −Ξ_(q,σ) dt/(2πit)dz/(2πiz)，与几何链作disjoint union。其Gram恰为σ(A)。故可取

K_σ(γ)=K_(geom,σ)∪K_CT(γ)，

M_σ=||μ_(geom,σ)||+|Ξ_(q,σ)|m_γ。

在主嵌入及假设Ξ_q=0下，不加入CT部分，取K_id=K_(geom,id)、M_id=||μ_q||。

complex-measure Andréief 恒等式依然成立，并给

**|detσ(A)|≤M_σ^N/N! · t_(M_D)(K_σ(γ))²。** (Joint)

理由是外积展开为(1/N!)∫det(f_i(x_j))²dμ^⊗N，然后取总变差；无需positive measure，也无需detGσ非零。固定M,q和固定γ时，未知period仅使log M_σ^N=O_(M,q,γ)(N)。在主指数DN、D→∞下，N=o(DN)，因此它不改变领先常数；若q或轮廓随D无界变化，就不能再这样说。

## 3. 最大 simultaneous coefficient lattice

冻结稿Λ只允许c∈O_K^N，因此未用尽可能的column content。本稿定义

**Γ_D={c∈K^N : Ac∈O_K^N 且 Bc∈O_K^N}。** (MaxLattice)

它保留整数period输出，同时允许fractional coefficients。stack[A;B]在K上列满rank：若Ac=Bc=0，则在指定实嵌入Gc=0；已审G定号迫c=0。因此Γ是一个满fractional O_K-lattice，不需先假设detA或detB非零。

固定O_K的整数基，r=[K:Q]，用ρ_K表示乘法的restriction of scalars。取整数d_*清A全部entries，形成整数矩形矩阵

C_*=[d_*ρ_K(A); d_*ρ_K(B)]，大小2rN×rN。

令其非零整数Smith factors为s_1,…,s_(rN)。由U C_* V=[diag(s_i);0]可得

**Δ_D:=covol(Γ_D)/covol(O_K^N)=∏_(i=1)^(rN) d_*/s_i。** (Smith)

Δ_D为正有理数，可小于1；不依赖d_*或整数基。它等价于d_*^(rN)除以该stack全部最大minors的gcd。这里不把Smith factor和单个entry分母混为一谈。

在Ξ_q=0下，A=G可逆，AΓ_D⊂O_K^N。因此

**Δ_D·|Norm_(K/Q)detA|=[O_K^N:AΓ_D]∈Z_(≥1)。** (Integral)

相比冻结稿，Γ∩O_K^N=Λ，故Δ_D≤I_D。该扩张是定义并重新计算真实coefficient lattice，不是只从det中擅自约掉一个非幺模因子。原域未知period关系没有被增加。

## 4. 同对象的全 norm 充分条件

结合(Joint)与(Integral)，若在某个D有

Δ_D ·∏_σ [ M_σ^N/N! · t_(M_D)(K_σ)² ] <1，

则Ξ_q≠0。主嵌入K_id不加CT，其余K_σ必须加完整CT像；也可为不同σ选择各自固定合法γ_σ。

若J(D)/D→κ≥0、N=(D+1)²，固定M,q、固定轮廓，则一个充分的渐近条件是

**liminf_(D→∞) [ logΔ_D +2Σ_σ log t_(M_D)(K_σ) ]/(DN) <0。** (Threshold)

因为测度质量及N!总共仅贡献O(N logN)=o(DN)。这是有限模块不等式沿一列D的直接后果，不需要假设M_D嵌套，也不调用Brown标准filtration极限的未核前提。

(Threshold)同时记录same-q探测、原K所有嵌入和真实column content。它不是已经成立的结论；尚缺Δ_D的真实增长与各联合域的真实模块容量。

## 5. 可严格结算的安全row-clearing主项

本节只给Δ_D的显式上界，不能把它当最小格等式。对entry I_a(i,n)，m=Ln+i、t=2n，4^n已在V^n中吸收。旧full-grid高pole证明按实际m逐项适用：simple-pole最多L_(2m)²，boundary最多L_(2m)α^t、Euler系数最多2L_t，而L_t|L_(2m)。所以

**2 L_(2m)² α^(2n) α_a(i,n)∈O_K，α=2−ζ_M−ζ_M⁻¹。** (EntryClear)

这里α_a(i,n)是代数余项，不与固定元素α混淆。额外R^i只增加实际degree，不改变angular frequency、顶点零阶2n或log消去。所有α_a/α为单位，故原方向q也由同一个理想清分母。

若p∤2M且m<p≤2m，t≤m<p，frequency分母与Euler分母都是p单位，径向没有双p位置，因此这个外侧窗口最多单层。定义

E(m)=L_(2m)² / ∏_(m<p≤2m,p∤2M)p。

则2E(m)α^(2n)清同一entry，且log E(m)=3m+o(m)。固定坏素数仍保留原指数，未丢掉α的线性ramified成本。

行(i,j)与列(k,l)满足n=2J+j+l、m=Ln+i+k。令

n_row=2J+j+D，m_row=L n_row+i+D。

δ_(i,j)=2E(m_row)α^(2n_row)清该行全部A entries；这是逐prime检查，不需要E(m)随m满足整除链。于是

Δ_D≤I_D≤∏_(i,j) Norm(δ_(i,j))。

Normα=Φ_M(1)，所以J/D→κ时

**limsup logΔ_D/(DN)
 ≤ C_row(M,κ)
 =(3rL+2logΦ_M(1))(2κ+3/2)+(9/2)r。** (RowGrowth)

计算使用Σ n_row=N(2J+3D/2)、Σm_row=LΣn_row+3DN/2。PNT误差在0≤m≤C_MD范围一致为o(D)，求N行仍为o(DN)。q固定整数，额外q、ν不增加这一共同格。

真正共同content正是(Smith)中最大minor gcd；(RowGrowth)没有证明这些gcd可忽略。后续任何净量必须用真实Δ或明确更强的全参数上界。

## 6. 轮廓优化不能退化为只压V的sup

在圆轮廓上，|z|=1使(1+z)²/z∈[0,4]，故CT像更准确写成

{R=1+ρe^(it)， V=R^L/(R−1)²·s，0≤s≤4}。

这是完整二维联合几何，而不是独立圆盘的乘积。对L>2，仅最小化sup|V|会给ρ=2/(L−2)与值

C_L=L^L/(L−2)^(L−2)。

一般绕0轮廓也不能把这个单一sup降得更小：

binom(Ln,2n)=∫_γ [(1+t)^L/t²]^n dt/(2πit)

且Stirling给其n次根趋C_L/4，所以任何固定γ都有sup_γ |(1+t)^L/t²|≥C_L/4；再取z=1得到sup|V|≥C_L。L=2的下确界为4，可由ρ→∞逼近，但R坐标同时发散，不能忽略。

这只排除“改变轮廓即可免费降低Vsup”的捷径，不排除优化真正二变量module容量。真实应优化(Threshold)中K_geom∪K_CT(γ)的Vandermonde；R-V相关性、所有fibers和V^J均不能删除。

## 7. 一个可严格判定的粗证书失败，及其范围

若把主嵌入image只包在[0,1]×[0,S_*]，单项式矩形module的Chebyshev–Hadamard界给

limsup 2log t_(M_D)/(DN)≤(2κ+1)log S_*−log16。

其它联合域若又退回包含它们的原点中心polydisc |R|≤R_σ、|V|≤V_σ，取R_σ≥1、V_σ≥C_L≥4，则其显示领先上界 logR_σ+(2κ+1)logV_σ非负。本段只判定这一个明确的粗包围域证书，不把任意优化中心或真正联合容量都说成非负。全grid端点极限给

S_*≥L²cot²(θ_*/2)≥L²tan²(π/(2L))≥π²/4>1。

所以把(RowGrowth)与上述简单包围域上界相加，所得显示certificate常数始终至少

(9/2)rL+(9/2)r+log(π²/64)>0， L≥2。

因此**这一具体“安全row-LCM + rectangle/polydisc”证书对所有M、κ≥0都不能验证负阈值**。这不是对真实Δ、真实联合容量或整个Brown路线的no-go；它只表明已知最粗组合不能被误报为进展完成。要过阈值，必须真正利用矩阵Smith content、联合域几何，或另选模块，而非改几个有限数字。
