# 新bisector原余项的moving-prime双层：完整ideal及Hankel rank1首层

2026-10-01。独立审定稿，见 [BISECTOR_MOVING_PRIME_DOUBLE_LAYER_REVIEW_ZH.md](BISECTOR_MOVING_PRIME_DOUBLE_LAYER_REVIEW_ZH.md)。以下直接从本目录已审基本稿(3.2)推导，作用于新的angle-adapted余项A_n，不搬用旧全本原degree-R权重的未核预算。

## 1. 单角的全参数双层公式

取n≥1、m=3n+1、T=2M。设p为rational prime，满足

2n<p≤3n+1，p∤2T，p²>6n+1。 (1.1)

在O_K⊗Z_(p)中，基本稿的P_n系数p整，因为2T L_(2n)清其系数且p>2n。相应第二项polynomial integral degree≤2m−2，其积分分母至多含一个p，由p²>2m−1保证。因此乘p²后，全部非径向项mod p为0。

径向项是

−½Σ_(j=1)^m j^−1∫₀¹q(v)^(j−1)dv，q(v)=1−Vv(1−v)。

m<2p，所以只有j=p同时带外部p分母。q^(p−1)的degree为2p−2，积分中也只有v^(p−1)产生一个p分母。因此

p² A_n(U) ≡ −½[v^(p−1)]q(v)^(p−1) mod p。 (1.2)

其它j既没有外部p，也没有p²积分分母，均消失。这证明整个A_n的首层，不只是某个moment。

在Fp[[v]]中，q(v)^p在degree<p的部分等于1，故所取coefficient等于q(v)^−1的v^(p−1) coefficient。若r₁,r₂是q=(1−r₁v)(1−r₂v)的两个formal roots，则

[v^(p−1)]q^−1=(r₁^p−r₂^p)/(r₁−r₂)
≡(r₁−r₂)^(p−1)=(−UV)^((p−1)/2)。

这是polynomial identity，最后式即使先在quadratic splitting ring推导，也已在原K，不需要为算术扩域。于是

p² A_n(U) ≡ −½(−UV)^((p−1)/2) mod p。 (1.3)

p∤2M时U,V在每个𝔭|p均为units，右侧非零，所以每个𝔭|p都恰有v_𝔭(A_n)=−2（p在K unramified）。单角不是只有一个指定embedding或一个selected prime有双层。

## 2. 任意原方向的Frobenius首层

记θ₁=2π/M，d_a=ζ_M^a−ζ_M^(−a)，ν_a=d_a/d₁=sinθ_a/sinθ₁∈O_K。给固定有理q_a，排除其分母primes，置

A_n(q)=Σq_aν_a A_n(U_a)，B₁(q)=Σq_aν_a∈K。

因为−U_aV_a=d_a²，(1.3)给

p² A_n(q)≡−½ d₁^−1 Σq_a d_a^p
=−½ ν_p σ_p(B₁(q)) mod p。 (2.1)

σ_p是原圆分Galois Frobenius在K上的限制；ν_p=d_p/d₁为unit。推导可在完整圆分ring里作Freshman's dream，等式两边均落原实域，未将未知period关系共轭。

若B₁(q)≠0，再排其固定非零norm的prime因子，则右侧在每个𝔭|p均为unit。因此原A_n(q)的最小denominator ideal在p处精确含p²O_K，norm贡献p^(2h)，h=[K:Q]。

因而在该方向上

log Norm den(A_n(q)) ≥ (2h+o(1))n， (2.2)

由区间2n<p≤3n+1的prime number theorem得到。这里是一个已定位窗口的真实下界，未说其它prime也只有这两层，更未把一个方向的结论当作全部q。

## 3. 全2幂中B₁ kernel的精确conductor含义

M=4R=2^k≥8。取小半区的odd a=1,3,…,R−1，补角a'=2R−a。ν_(a')=ν_a，且这些小半区ν_a形成K₀=Q(2cos(4π/M))的Q-basis：它们是2cos(2π/M)的even monic Chebyshev polynomials，依次degrees0,2,…,R−2，恰覆盖degree R/2的subfield。

因此

B₁(q)=0 ⇔ q_(2R−a)=−q_a 对每个小半区a。 (3.1)

对这样的方向，Clausen identity给

Cl₂(θ)−Cl₂(π−θ)=½Cl₂(2θ)，

故其原period关系正好降到conductor M/2。这仅是已知函数恒等式的代数重写，没有把未知关系作Galois作用。

所以若存在一个最小2幂conductor的非零原关系（M4的单值非零已排），其B₁必非零，双层窗口确适用。用当前只有principal衰减、其它embedding bounded的norm证书时，成本2h已经超过最佳principal gain log16（h≥2）；这说明现有这套线性证书仍不能闭合。它不排额外已证明的embedding关系、更精细矩阵方法或别的family。

## 4. shifted Hankel中的rank1首层定位

固定m₀≥0、N≥1。若p满足

2(m₀+2N−2)<p≤3m₀+1，
p²>6(m₀+2N−2)+1， (4.1)

且避开§2固定坏primes，则所有entry indicesn=m₀+i+j（0≤i,j<N）都处于(1.1)窗口。

式(2.1)的右侧与n无关，记为非零C_p(q)。因此

p² H_N(A(q)_(m₀+n)) mod p = C_p(q)·11^T，rank=1。 (4.2)

采用前置content稿的整数首一basis1,(x−1),(x−1)x,…，这一p^−2首层完全移动到(0,0)。所有first-difference/second-difference entries的valuation至少−1：constant双层已精确取消。

这里与period coefficient同处一个rank1 slot，但不能直接宣布cofactor/ratio的最小分母只有p²。下一层的lower Hankel block可能有额外Smith缺秩，其inverse又可引入新p-poles；也可能发生bordered cancellation。需要真实next-layer、最末Smith层及完整cofactor gcd。

如果m₀≈KN且K>4，(4.1)有正长度moving-prime区间，因而是Hankel内容的无限结构输入，而非一个小N表。它尚未完成ratio den(b)/(a,b)，尤其没有控制b numerator产生的区间外新大primes。

## 5. 与前后工作的界限

本稿首层与基本稿共同格兼容：在2n<p≤3n+1，2T L_m L_(2m−1)确含p²，而(1.3)/(2.1)说明通常不能少掉它。第二项没有隐藏半角或geometric vertex分母，故其至多single-p判断确基于完整原余项。

固定prime正content、此moving-prime rank1首层、analytic Hankel cofactor收益是不同账目。只有把它们作用于同一p_N/b_N的完整ideal并控制新的numerator primes后，才可作最终norm判断。没有原猜想或Hankel反证结论。
