# 实际 dense remainder 的 Frobenius top layer 与原 q 分母定理

状态：已独立审读通过。使用已审完整五状态与原ν权重。这里证明一个真正的finite-field/Lucas identity及其actual scalar-denominator后果；另外精确限定primary p-adic polylog theorem能做什么。没有把一个实period关系运输成p-adic关系。

## 1. Primary Frobenius input的准确边界

读取 A. Besser, Finite and p-adic polylogarithms, arXiv:math/0006051，Proposition2.1与Corollary2.2，https://arxiv.org/pdf/math/0006051 。对p>3、非平凡prime-to-p root α且α、1−α均为unit，Coleman Li₂满足

Li₂,p(α)∈p²W，
p^−2Li₂,p(α)≡−li₂(σ(α))/(1−α) modp，
li₂(x)=Σ_(k=1)^(p−1)x^k/k²，σ为inverse Frobenius。

其Proposition2.1的integral purified function是Li₂,p(z)−p^−2Li₂,p(z^p)。这些是p-adic函数/有限polylog的结果，不是关于任一complex数值关系的comparison theorem。

我们的actual partial-fraction identity在|z|_p<1由收敛series成立，之后作Coleman continuation，给E_p=Q Li₂,p+B。以z与z^−1的evaluation作与原实projection同型的组合，可定义Ξ_p=(Li₂,p(z)−Li₂,p(z^−1))/(z−z^−1)，并得到真实的E_p^real=WΞ_p+D。p∤M时Ξ_p∈p²W；所以结论是E_p^real≡D modp²，而不是D∈p²W。

这个区别在本系统内可直接检验：N0的D₂=−1/V是unit；更一般，已审Plücker theorem在p>6N+1保证完整D state至少有一个unit坐标。因此从root-of-unity period的p²-integrality推整个remainder state的额外p²-content是错误的。

另外核读 Besser–Buckingham–de Jeu–Roblot, arXiv:0707.3682v2，Proposition4.17、Remark4.18，https://arxiv.org/pdf/0707.3682 。其中确有已证明的Abelian Artin-motive regulator/L-value comparison部分；它们不是“一个指定Archimedean regulator坐标为0即可在p处同样为0”的定理。原Ξ_q=0只是一个坐标条件，不是已经证明的motivic零关系，不能作为该运输的假设。

## 2. 一个无需period comparison的完整Lucas identity

以下完全在实际integer residues与finite harmonic tails上工作。取p>3、p∤M，N=pn+r，n≥1，r≥0，并假设

5r<p，5n<p。

于是4N<p²。令a_(N,k)=(-1)^k binom(4N,k)binom(N+k,N)²binom(5N−k,N)²，a范围0≤k≤4N。Lucas theorem给

a_(N,pJ+j)≡a_(n,J)a_(r,j) modp，0≤j≤4r，0≤J≤4n，

而其它low digits j>4r的coefficient为0 modp。证明中没有carry：r+j≤5r<p，5r−j在[r,5r]内；binom(4N,pJ+j)先强制j≤4r。p为奇数使(-1)^(pJ+j)=(-1)^(J+j)。

记实际centered gauged coefficient与完整complex algebraic remainder为Q_(N,s)^g(z)、B_(N,s)^g(z)，s=0,…,4。因为2N−(pJ+j)≡2r−j modp，得到

Q_(N,s)^g(z)≡Q_(r,s)^g(z) Q_(n,0)^g(z^p) mod𝔭。 (QF)

对于B，乘p²后只有harmonic index k=pℓ存活，因为4N<p²。此时ℓ≤J且ℓ<p，所以剩下的denominator ℓ²是unit。全部polynomial-tail coefficients是integers，p∤M保证其fixed conductor denominator为unit，因此乘p²后该完整tail为0 mod𝔭。于是

p²B_(N,s)^g(z)≡Q_(r,s)^g(z) B_(n,0)^g(z^p) mod𝔭。 (BF)

这两个式子对每个𝔭|p同时成立；没有只取一个embedding或漏掉odd state。B_(n,0)没有polynomial part，但B_(N,s)的polynomial part已完整记账。

## 3. 真实原-period projection的Frobenius因子

设z=ζ^a，X=z+z^−1，X_p=z^p+z^−p，δ=z−z^−1，并令

ν_p(z)=(z^p−z^−p)/(z−z^−1)。

此量在p∤M处为unit。even/odd的δ-normalization与前置相同。由于Q_(n,0)^g(z^p)=H_n(X_p)在K中，(QF)下降为

W_(N,s)(X)≡W_(r,s)(X)H_n(X_p) mod𝔭。

(BF)的真实projection却还有δ_p/δ因子，不能删掉：

p²D_(N,s)(X)≡W_(r,s)(X)ν_p(z)D_(n,0)(X_p) mod𝔭。 (RealF)

因此整个moving double-pole layer与period coefficient vector是rank-one aligned。特别所有actual pair minors满足

p²[W_(N,i)D_(N,j)−W_(N,j)D_(N,i)]≡0 mod𝔭。

这比仅有L² denominator certificate多出一个明确top-layer cancellation，但不能误读为每个D自身少一个p分母。

## 4. 对任何p-integral period-one row的强制 residue

固定n，并排除Norm(H_n(X_a))的有限prime support，使每个H_n(X_p)都是unit。设b_N=(b_(N,0),…,b_(N,4))∈K⁵，在所有𝔭|p均integral，且

Σ_s b_(N,s)W_(N,s)(X_1)=1。

通过原实场conjugates σ_a，它就在每个原angle给period coefficient1。由(RealF)，无论选择哪个这样的row，均有

p²Σ_s σ_a(b_(N,s))D_(N,s)(X_a)
≡ν_p(ζ^a)D_(n,0)(X_pa)/H_n(X_pa) mod𝔭。 (Forced)

注意要求row在全部𝔭|p integral，这保证其全部σ_a-conjugates在当前local branch integral。这里只要求period preservation，没有假设rows来自特定inverse/cofactor公式。

## 5. 原ν权重、所有q与整段素数的actual denominator

固定原非零rational q，先清其固定rational denominator。定义

F_n(q)=Σ_a q_aν_a D_(n,0)(X_a)/H_n(X_a)∈K。

已审DENSE_CRITICAL_BLOCK_INDEPENDENCE说明F_n(q)不可能最终为固定代数数，故可固定一个n≥1使F_n(q)≠0。此n在随后N→∞过程中不改变。

原period-one scalar auxiliary的实际代数部分是

A_N(q;b_N)=Σ_a q_aν_a Σ_s σ_a(b_(N,s))D_(N,s)(X_a)。

设ψ_p∈Gal(K/Q)为ζ↦ζ^p的restriction。原ν权重恰给

ν_a ν_p(ζ^a)=ν_(pa)=ν_p(ζ)ψ_p(ν_a)。

所以(Forced)求和后不是换了q的近似式，而是精确的原q Frobenius residue：

p² A_N(q;b_N)≡ν_p(ζ)ψ_p(F_n(q)) mod𝔭。 (OriginalQ)

再排除固定非零Norm(F_n(q))的numerator/denominator primes及先前固定bad primes，右侧在每个𝔭|p为unit。故

v_𝔭(A_N(q;b_N))=−2

在每个branch都成立。p∤M无ramification。

对任意充分大的N，选全部primes

N/(n+1/5)<p≤N/n。

它们自动使N=pn+r且5r<p，5n<p；固定bad primes最终均不在interval内。若所选row b_N在这整段primes处integral，则actual scalar denominator ideal满足

log Norm den(A_N(q;b_N))
≥2h[1/n−1/(n+1/5)]N+o(N)。 (DenLower)

这是对所有充分大的N的linear lower bound，不是只在单prime子列获得O(logN)。PNT也保证该interval最终非空，因此这些实际auxiliaries在原Ξ_q=0假设下对所有充分大N本身非零。

primitive normalization R_N/g_N不改变此forced ratio：period和remainder同时除同一个g_N，且在该digit window中a_(N,0) modp=a_(n,0)a_(r,0)为unit，故g_N亦为unit。

## 6. 这条定理不能覆盖什么

若row在moving primes有coefficient poles，(Forced)的modp乘法不合法，可能利用lower layers调整或取消top pole；其global coefficient height必须另算。本稿没有声称(DenLower)无条件适用于所有height-optimal rows，也没有把它变成主conjecture的反证。

相反，它明确识别了一种实际arithmetic obstruction：在显示digit window内，所有p-integral原-period-preserving五行filters都继承同一个完整Li₂ remainder pole。有限/p-adic polylog theorem不会自动将其取消。要避开它，必须给出并支付moving coefficient poles，或采用真正不同的auxiliary机制。

## 阅读导航

[独立审读与准确范围](BISECTOR_DENSE_FROBENIUS_REMAINDER_REVIEW_ZH.md)；[本轮综合结论](ACTIVE_PROOF_MAP_ZH.md#15-r36实际frobenius层字段门槛与条件carry递归)。
