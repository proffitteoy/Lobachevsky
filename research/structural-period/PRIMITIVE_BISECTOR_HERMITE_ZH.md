# 角平分线上的固定 degree-2 Hermite 族：全M原period、小量、原域格与Beta接口

2026-10-01。新的辅助族，已通过独立审定，见 [PRIMITIVE_BISECTOR_HERMITE_REVIEW_ZH.md](PRIMITIVE_BISECTOR_HERMITE_REVIEW_ZH.md)。此族按角适配f，不能由原degree-R族作固定阶过滤得到；此前原族的GL/Ext阻碍不自动适用。本文先给同一period、完整原K代数余项、全部共轭与全参数真实率；最后明确当前整数格未赢norm，并给精确Beta-content入口。

## 0. 原域和新的固定齐次规范

固定M≥3，K=Q(ζ_M+ζ_M^−1)，h=[K:Q]=φ(M)/2。取本原上半角θ=2πa/M∈(0,π)，令

c=cosθ，C=cos(θ/2)，S=sin(θ/2)，U=4C²=2+2c，V=4−U=4S²。

U,V∈O_K，且0<U<4。C,S各自可能不在K，后面全部代数式会显式消去它们。旋转原triangle到角平分线后，两个单位顶点是(C,±S)。

定义新的角适配多项式

f_U(X)=X²−U，W_U(X)=(4−X²)(X²−U)²。

对每个n≥1固定m=3n+1，以degree 2m齐次化。这是本新family的明确选择：即使某个参数的S_n次数降为0，也仍保留此固定径向r²因子；不冒称它是旧actual-degree family的早期项。

## 1. 完整μ_(2M)截断log给所有角同一rational源

令T=2M（偶数），L_N=lcm(1,…,N)，

log_\[2n\](y)=Σ_(j=1)^(2n)(−1)^(j+1)y^j/j，X=z+z^−1。

先在Laurent环定义

P̃_(n,T)(X)=½{−log_\[2n\](z^T−1)/[T(z−z^−1)]
−log_\[2n\](z^(−T)−1)/[T(z^−1−z)]}。

每个numerator都在z=±1为0，故除z−z^−1后仍是Laurent polynomial；inverse-symmetry使它属于Q[X]，z↦−z使其为奇多项式。并且

2T L_(2n) P̃_(n,T)∈Z[X]。

记D(P)=XP−(4−X²)P′。纯代数微分给

1+D(P̃)=½[(z^T−1)^(2n)+(z^(−T)−1)^(2n)]。 (1.1)

这里使用完整μ_T grid；M奇且a偶时e^(iθ/2)不是primitive 2M根也完全覆盖，绝不用只含primitive roots的global源替代。

令P_n(U;X)为P̃除以首一even modulus

(X²−U)^(2n+1)(X²−4)^n

的余式。则P_n奇，degree≤6n+1=2m−1，f_U|P_n，且

Q_n=1+D(P_n)=W_U(X)^n S_n(U;X)，deg S_n≤2，S_n even。 (1.2)

理由：(1.1)在±√U的z-jets至少2n阶，P̃本身在那里为0；X=±2有二次ramification，故Q̃至少n阶。D作用于被取掉的modulus倍数只分别降低内点一阶、在±2不降低所需n阶。次数给(1.2)。

首一除法在O_K中不引入分母，所以

D_P P_n,D_P Q_n,D_P S_n∈O_K[X]，D_P=2T L_(2n)。 (1.3)

最后一个除法用W_U^n的unit leading coefficient，亦不引入新prime。源P̃只依赖M、n；Galois作用只把U送Uσ，所以P_n、Q_n、S_n整体covariant。

## 2. 原period coefficient精确为1，且新F在K中

令旋转角ψ∈[−θ/2,θ/2]，X=2cosψ。因为

D(P)(2cosψ)=2 d/dψ[sinψ P(2cosψ)]，

Q_n的圆周平均是1。两端X=2C=√U有P_n=0，故端点angular primitive亦为0。定义

F_n(x,y)=r^(2m)Q_n(2x/r)，r²=x²+y²，
J_n(θ)=(sinθ)^−1 ∫_(rotated triangle) F_n(x,y)/(1−r²) dxdy。 (2.1)

这里的旋转x,y仅作几何说明。实际代数用固定simplex坐标s,t≥0、s+t≤1：

x=C(s+t)，y=S(t−s)，r²=s²+t²+2cst。

若Q_n=Σq_(2k)X^(2k)，则

F_n=Σq_(2k)U^k(s+t)^(2k)(s²+t²+2cst)^(m−k)∈K[s,t]。

因此半角根未扩域；由(1.3)，D_P F_n∈O_K[s,t]。旋转triangle的Jacobian是sinθ，恰被(2.1)的归一消去。

下一节直接证明

J_n(θ)=Ξ(θ)+A_n(U)，Ξ(θ)=Cl₂(θ)/sinθ=2Λ(θ/2)/sinθ，A_n(U)∈K。 (2.2)

故原period coefficient是精确1，而不是只剩一个小积分却把period一起消去。

## 3. 无半角、无vertex denominator的完整代数余项

沿边界弦置w=2v−1，0≤v≤1，

q(v)=C²+S²w²=1−2(1−c)v(1−v)∈O_K[v]。

写P_n=Σ_(k=0)^(m−1)p_(2k+1)X^(2k+1)，定义

R_n(v)=Σ_(k=0)^(m−1)p_(2k+1) U^k q(v)^(m−k−1)。 (3.1)

由f_U|P_n得Σ p_(2k+1)U^k=0，所以R_n(0)=R_n(1)=0。以下有精确公式

A_n(U)=−½Σ_(j=1)^m (1/j)∫₀¹q(v)^(j−1)dv
−∫₀¹ (2v−1)² R_n(v)/[v(1−v)]dv。 (3.2)

**证明。** 径向积分记F_m(q)=½∫₀^q t^m/(1−t)dt，F_m=F_0−½Σ_(j=1)^m q^j/j。把Q=1+2∂ψ(sinψ P)代入角积分，边界P=0乘log仍为0，得到基准J₀以及两个余项。

边界参数满足tanψ=(S/C)w、dψ=(sinθ)/(2q)dw。于是radial余项给(3.2)第一项。设L(ψ)=sinψ P(2cosψ)，奇P精确给

L/(sinθ)=Σ p_(2k+1)U^k w/q^(k+1)。

又dF_m=q^m dq/[2(1−q)]，dq=2S²w dw、1−q=S²(1−w²)。所有S²及sinθ因此消去，角分部余项成为−2∫_(-1)^1 w²R_n(w)/(1−w²)dw。换回v，1−w²=4v(1−v)、dw=2dv，恰为(3.2)第二项。没有残留√U、√V或U、V的逆幂。

基准simple-pole旋转不变，即Ξ(θ)，所以(2.2)成立。

R_n/[v(1−v)]是K多项式；若先乘D_P，它通过leading coefficient ±1的整系数除法属于O_K[v]。第二项被积polynomial的degree≤2m−2，第一项各polynomial degree≤2j−2。

## 4. 全prime共同格与所有共轭

对degree≤2m−2的O_K polynomial，0到1积分由L_(2m−1)清分母。第一项另有2j，j≤m；第二项的系数由D_P=2T L_(2n)清分母，且L_(2n)|L_m。故整个A_n由同一个整数

D_n=2T L_m L_(2m−1)，m=3n+1，T=2M (4.1)

清分母：D_n A_n(U)∈O_K。

这是所有primes同时成立的完整格，不是只处理odd primes或只算单个moment。特别

v₂(D_n)=1+v₂(T)+floor(log₂m)+floor(log₂(2m−1))，

没有隐藏的exponential 2-adic或半角vertex预算。该格未声称最小。

公式(3.2)只含U、c和同一rational global remainder，因此对每个σ∈Gal(K/Q)，

σ A_n(U_a)=A_n(U_(σa))，

其中σa按cos的±同一类取上半角代表。它的period分解是相应真实J_n(θ_b)−Ξ(θ_b)，而不是把某个未知period关系Galois共轭。

## 5. 新真实phase：固定odd cubic

用s=ρ(1−w)/2、t=ρ(1+w)/2，0≤ρ≤1、−1≤w≤1，simplex measure为ρdρdw/2。ρ是相对弦边界的径向坐标。

定义h=2y r² f_U(2x/r)。在边界x=C、y=Sw，直接化简为

h=8C²S³w(1−w²)，
H_U(w)=h²=κ_U w²(1−w²)²，κ_U=U²V³/16。 (5.1)

原J_n因此精确写为

J_n=½∫_(-1)^1∫₀¹ [ρ⁶H_U(w)]^n
·ρ³ q(w) S_n(U;2C/√q(w))/(1−ρ²q(w)) dρdw。 (5.2)

所有n依赖除了S_n都已吸入phase。两个最大点是ρ=1、w=±1/√3，曲率−(logH)″=18，最大值

G_U=U²V³/108。 (5.3)

不会把这个新fixed cubic ordinary系统误套成旧degree-R generic GL族。

## 6. 两圈峰与dominant振幅严格非零

物理偶变量z=X²。圈moment两区间为(0,U)、(U,4)，weight

z^(−1/2)(4−z)^(−1/2)[(4−z)(z−U)²]^n dz。

两峰分别为

z₀=0，M₀=4U²；z₁=(8+U)/3，M₁=4V³/27。

两种峰的circle mass均为positive constant×M_i^n n^(−1/2)：中央是z^(−1/2)的非退化单侧Laplace，外峰为普通Gaussian。令其mass为a_i(n)、归一一阶moment为μ_i(n)，则μ₀→0、μ₁→z₁。原moment右端为ℓ₀=π−θ、ℓ₁=θ，均正。

S_n(z)是满足a_i(n)[s₀+s₁μ_i(n)]=ℓ_i的唯一linear polynomial，故精确Lagrange形式为

S_n(z)= (ℓ₀/a₀)(μ₁−z)/(μ₁−μ₀)+(ℓ₁/a₁)(z−μ₀)/(μ₁−μ₀)。 (6.1)

若M₀<M₁，dominant polynomial为positive constant×(z₁−z)/z₁；若M₁<M₀，则为positive constant×z/z₁。每项带√n M_min^(−n)。

triangle最大点的z值为

z*=U/q(1/√3)=6U/(U+2)，
z₁−z*=(4−U)²/[3(U+2)]>0，z*>0。 (6.2)

因此两个分支在两个最大点上的dominant振幅都严格正，不存在signed最高phase取消。

M₀=M₁等价于U=1，因为V³−27U²=−(U−1)(U+8)²。这时θ=2π/3、M=3。W=4sin²3ψ的三个circle区间角长相同，故S_n=1/binom(2n,n)，仍为positive √(πn)4^(−n)。固定m=3n+1的径向规范依旧合法。

把(6.1)(6.2)与(5.2)的endpoint/Gaussian Laplace合并，所有θ严格得到

J_n(θ)∼π b_θ λ_θ^n/n，b_θ>0为实代数数， (6.3)

λ_θ=G_U/min(M₀,M₁)
=max{U²/16，V³/432}
=max{cos⁴(θ/2)，4sin⁶(θ/2)/27}。 (6.4)

两镜像最大点振幅同号，故相加不抵消。此为真正signed积分的非零首阶，不只是绝对值upper bound。

所有0<θ<π都有1/16≤λ_θ<1，等号λ=1/16只在θ=2π/3。每个J_n最终为正且趋0，故全部A_n共轭都趋于有限常数−Ξ(θ_b)。

## 7. 不同本原角的rate全M两两不同

λ的两分支在U>1、U<1各严格单调，所以同分支的不同角不等rate。跨分支若U_a²/16=V_b³/432，对K取norm，使用

N_(K/Q)(U_a)=Φ_M(−1)，N_(K/Q)(V_b)=Φ_M(1)

得到必要条件

3^(3h) Φ_M(−1)²=Φ_M(1)³。 (7.1)

此norm恒等式来自U=(1+ζ)(1+ζ^−1)、V=(1−ζ)(1−ζ^−1)，全圆分norm为实域norm的平方，正值确定平方根符号。

Φ_M(1)若为1，(7.1)不可能。若M是odd prime power p^k，则Φ_M(1)=p、Φ_M(−1)=1，故p=3^h，只有p=3、h=1，即M=3。若M是2的幂，两个Φ值均为2，亦不可能。以上Φ值由x^M−1的圆分分解在x=1取极限/Möbius反演直接得到。

M=3只有一个本原上半角，所以没有不同角的cross equality。结论：所有M≥3的本原上半角rate两两不同。

## 8. 原任意关系方向、最终非零与norm边界

用θ₁=2π/M，ν_a=sinθ_a/sinθ₁∈O_K，它是2cosθ₁的整数Chebyshev polynomial值；不要求sinθ_a本身在K。对任意非零有理q=(q_a)，置

J_n(q)=Σ_a q_aν_a J_n(θ_a)，A_n(q)=Σ_a q_aν_a A_n(U_a)。

若原Σq_a Cl₂(θ_a)=0成立于指定embedding，则J_n(q)=A_n(q)。由§7的distinct rates及§6的positive首阶，q支持中最大λ的唯一角主导，所以J_n(q)最终非零，真实指数为max_(q_a≠0)λ_a<1。

清q的一个固定整数分母后，(4.1)清A_n(q)的全部finite places。每个其它embedding的A_n(q)均bounded，因为各σA_n(U_a)都由§6趋于固定period常数。这里保留所有其它embedding的period组合，不将指定关系共轭。

当前共同格满足logD_n=9n+o(n)。因此使用这个非最小整数格的直接norm证书有成本9h，而principal衰减最多log16；它尚未给出负净量，也未证明实际最小分母理想不能更小。新族提供的是全M同一period的小量、最终非零和bounded conjugates，而不是原猜想证明。

## 9. 固定Beta ordinary：下一步真实content接口

whole chord关于w反射，所有实际F及增量振幅为even。对g(w)=w(1−w²)，定义

β_n(U)=∫_(-1)^1 H_U(w)^n dw
=κ_U^n B(n+1/2,2n+1)。

其even moments精确满足

∫w^(2j)H^n dw / β_n = (n+1/2)_j/(3n+3/2)_j，

特别j=1的ratio恰为1/3。odd moments为0。因此新physical ordinary只剩一条明确rank1超几何线，不能继承旧generic ordinary GL_R阻碍。

Beta duplication进一步给全n闭式

β_n=4 U^(2n)V^(3n)((2n)!)²(3n+1)!/[n!(6n+2)!]。 (9.1)

圈偶determinant为D_n^+=π√(UV)τ_n，

τ_n=U^(2n)V^(3n)((2n)!)²/[n!(3n+1)!]，

因此同一对象的精确比率为

β_n/τ_n=4/binom(6n+2,3n+1)。 (9.2)

没有π或半角field残留。β_n的scalar factorial部分在2处赋值为1−s₂(n)，仅log级；U,V的实际ideal valuations仍按(9.1)完整保留。

原inverse circle CRT加角IBP把ΔJ_n写为β_n times一个K(n,U)-有理行作用于原二分量s_n；odd部分由whole-domain反射严格消掉。该row可由degree≤6的even chord polynomial及上面的j≤3 Beta ratios直接求得。下一项算术工作应在此精确rank1×circledual系统中算真实content/累加分母，而不是把(4.1)非最小格当作最终答案。
