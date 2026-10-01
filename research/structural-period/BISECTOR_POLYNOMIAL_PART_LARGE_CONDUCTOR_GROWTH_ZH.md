# Polynomial-part族的大conductor真实signed双saddle

2026-10-01。已独立审读通过。前置是已审 BISECTOR_POLYNOMIAL_PART_ARITHMETIC_ZH.md 和已修正 BISECTOR_POLYNOMIAL_PART_CONDUCTOR_CONTOUR_ZH.md（6bf7531296bd456625ad5f27e0aa4d7570f4fe122759d7d0efc883167d99acfd）。本稿不再优化绝对值vertical证书，而直接证明原Abel积分的两个共轭saddle渐近。

## 0. 准确结论和边界

存在绝对M₀，使每个M≥M₀、每个固定原有理方向q且q₁≠0，都有以下结论。沿

n=Mk+1，N=(M+1)k+1，τ=1+1/M，δ=N−τn=−1/M，

存在λ_M∈C、C_M≠0，ρ_M=|λ_M|，使原未除Q的Abel小量满足

E_(n,N)(q)=q₁ n^−1[C_M λ_M^n+conj(C_M λ_M^n)]
 +O_(M,q)(ρ_M^n n^−2)。 (T)

并且

ρ_M/M→ρ_∞，0.064<ρ_∞<0.066。

因此充分大M有ρ_M>1，且

limsup_(k→∞)|E_(Mk+1,(M+1)k+1)(q)|^(1/(Mk+1))=ρ_M>1。 (Growth)

同一limsup也在前稿原q的intrinsic-nonzero prime子列p≡1 modM²、n=1+ℓ(p−1)/M上成立（§7）。所以这条prime-indexed序列本身不是趋0序列。

该结论只针对这里明确的τ=1+1/M分支、q₁≠0和充分大M。它不声称每个n都增长，不排除更稀疏的进一步子列，不替代归一化后Q numerator的gcd研究，也不是原猜想的否定。尤其E/Q可能较小，Q的全部height与denominator仍必须按前稿计入。

## 1. Rescaling与limit saddle

令t=nMw。在上半平面主Fourier mode θ₁=2π/M中，phase可写成

(2τ−1)logM+ψ_M(w)，
ψ_M(w)=−1+2τ−2τlogτ
 +2∫₀^τ log(w−s/M)ds−∫₀¹log(w+s)ds+2πiw。

在本文使用的第一象限区域取连续principal logs。M→∞时，ψ_M及其任意固定阶导数在避开0的紧集上一致趋于

ψ(w)=1+2logw−∫₀¹log(w+s)ds+2πiw。

其derivative为

f(w)=ψ'(w)=2/w−log((w+1)/w)+2πi。

有唯一zero w₀于圆盘

|w−(0.049293+0.260064i)|<10^−5。 (Disk)

这是严格有理证书，不由浮点findroot保证。附带程序 certify_large_conductor_saddle.py 用Fraction算术、Machin公式及带余项的atan/log级数验证：中心处|f|<4·10^−6、Re f'>26；圆盘内|f''|<300，故

4·10^−6+150·10^−10<26·10^−5。

Rouché与线性项比较即证(Disk)恰有一个zero。该程序同时验证下文所用的有理区间不等式。

由implicit function theorem，对全部充分大M存在唯一近邻saddle w_M，ψ_M'(w_M)=0，w_M→w₀。它的实部在(0.049,0.05)，虚部在(0.259,0.261)。

## 2. 真正允许的contour deformation

取原contour的实交点x_n为接近τn/2的半整数，因此0<x_n<N+1。使用已审Exact-C，而非重新丢弃右侧边界。

上半contour改成三段：
1. 从x_n竖直到x_n+i nM/20；
2. 水平到nM Re(w_M)+i nM/20；
3. 沿Re(t)=nM Re(w_M)竖直到+i∞。

下半取共轭反向路径。变形区域位于开上下半平面，没有R或K的pole；固定n时horizontal infinity boundary由K指数衰减消失。即便main vertical的实部超过N，也没有跨过正实轴上未消去的pole。

前两段在w平面满足|w|≤r₀=√2/20，且Re(w)>0。逐项用|w+j/n|≥j/n，得到

|R_(n,N)(nMw)|
≤ [n^(2N−1)/(N!)²] M^(2N−n−1)
 ·(r₀+τ/M)^(2N)/|w|。

故它们除去M^((2τ−1)n)后的指数上界为

B_M=[e(r₀+τ/M)/τ]^(2τ)→e²/200<0.04。

路径上|w|的最小值对固定M为正，长度及其它因子至多polynomial(n)。K_q'在原半整数竖线上有统一界，水平段的虚部为nM/20更有指数衰减。因此connection portions的完整贡献均为

O(poly(n) M^((2τ−1)n) B_M^n)。 (Gap)

它们不是被省略的endpoint项。

## 3. main vertical上的唯一global modulus maximum

写w=c+iy。对limit ψ，令v(y)=−Im[2/w−log((w+1)/w)]。则

v'(y)=P_c(y²)/[(c²+y²)²((c+1)²+y²)]，
P_c(Y)=−Y²−(5c+2)Y+c⁴+3c³+2c²。

对0.049≤c≤0.05、y≥0.05，P_c(y²)<0。附带证书直接以有理数验证在Y=1/400的统一负上界；P_c之后严格递减。因此Reψ(c+iy)在y方向严格凹。

该性质传到ψ_M：在任意紧y区间使用C²一致收敛；对大y使用一致展开

ψ_M''(w)=−(2τ−1)/w²+O(|w|^−3)，

得Reψ_M''>0。于是全部充分大M的main vertical y≥1/20上，Reψ_M严格凹，唯一最大点恰为w_M。它非退化。大y还满足

Reψ_M(c+iy)≤C+(2τ−1)log|w|−2πy，

配合R的直接product bound可一致控制tails；没有遗漏更高imaginary saddle。

在limit saddle处利用f(w₀)=0，

expψ(w₀)=w₀²/(w₀+1)=:λ_∞。

有理圆盘界给0.064<|λ_∞|<0.066。因此(Gap)比main saddle严格指数小；这一gap在充分大M保持。

## 4. Fourier余项、Stirling振幅与真实signed渐近

在main vertical，Im(t)≥nM/20。已审Fourier公式给

K_q'(t)=−iπ(θ₁/sinθ₁)q₁ e^(iθ₁t)
 +O_(M,q)(e^(−2θ₁ Im(t)))。

原其它支持频率的最小正代表至少2；q₁≠0正好保证所列主mode不为0。余项相对主mode有至少exp(−πn/10)的gap。

精确Gamma式为

R_(n,N)(t)=Γ(n+1)Γ(t)²Γ(t/M)
 /[Γ(N+1)²Γ(t−N)² M^(n+1)Γ(t/M+n+1)]。

在main saddle邻域，Stirling给

R_(n,N)(nMw)=n^(−3/2) A_M(w)
 ·exp(n[(2τ−1)logM+ψ_M(w)−2πiw])·(1+O(1/n))，

A_M(w)=(2π)^−1/2 M^−1 τ^(−2δ−1)
 ·(Mw−τ)^(2δ+1)/(Mw)·[w(w+1)]^−1/2。

全部分支由第一象限连续取定；对大M，Mw−τ也在第一象限。main vertical的complex Gaussian合法，因为Reψ_M''(w_M)>0。

于是上半contour给q₁ C_M λ_M^n/n·(1+O(1/n))，其中

λ_M=M^(2τ−1)(w_M−τ/M)^(2τ)/[τ^(2τ)(w_M+1)]，
C_M= iθ₁/(2sinθ₁) ·τ^(−2δ−1)
 ·(Mw_M−τ)^(2δ+1)/(Mw_M)
 ·[w_M(w_M+1)]^−1/2 [ψ_M''(w_M)]^−1/2。

后一square root取Re>0分支。下半contour给其共轭，connection和其余Fourier mode指数小，因而得到(T)。这是additive渐近，不在cosine接近0处声称relative误差。

并有

λ_M/M→λ_∞，
C_M→C_∞=i/[2sqrt(w₀(w₀+1))sqrt(ψ''(w₀))]。

## 5. 不靠“generic phase”的limsup非消去

由ψ''(w)=−(w+2)/[w²(w+1)]，有

C_∞²=w₀/[4(w₀+2)]。

分支判定给C_∞在第一象限。附带有理证书验证

0.14<Re C_∞<0.15，0.10<Im C_∞<0.11，
−0.054<Re λ_∞<−0.052，0.036<Im λ_∞<0.039。

因此Re(C_∞λ_∞)<−0.01，进而全部充分大M满足Re(C_M λ_M)≠0。

沿n=Mk+1，令z=(λ_M/ρ_M)^M。若z²≠1，序列

C_Mλ_M z^k+conj(C_Mλ_M z^k)

的平方模Cesaro平均趋于2|C_Mλ_M|²>0。若z=±1，则Re(C_Mλ_M)≠0已经给出非零振幅。结合(T)的O(1/n)相对尺度误差，严格推出(Growth)，不需要假定相位无理或generic。

ρ_M/M→ρ_∞>0，所以ρ_M>1对全部充分大M成立。

## 6. 解释边界

这一真实signed结果说明：已证明的额外zeros与较小finite-place预算，并未使这里的未归一化auxiliary在大conductor上自动趋0。θ₁=2π/M允许Im(t)为Mn尺度，main saddle确实在那里；只看真实轴或n尺度虚部会漏掉它。

本文不把raw growth等同于period-one normalized error不小，也不把清分母上界当作最小denominator。要把该族变成原证明，仍需Q归一化的实际共同content或其它不同机制；这些尚未证明。

## 7. 同一prime-indexed内生非零子列的limsup

这里用一个标准primary-source输入，而不把全整数index的limsup直接转到primes。Bhakta等，*The elliptic sieve and Brauer groups*, Proc. London Math. Soc. (2023), DOI10.1112/plms.12520，§3.5 Lemma3.15给出任意固定无理α的log-weighted exponential sum Σ_(p≤x)(log p)e(αp)=o(x)。Dirichlet逼近中的denominator趋∞即可从该lemma的界得到此定性形式。按固定模数作additive-character过滤后，各移位频率仍无理，所以同一log-weighted o(x)在该progression上成立；再用partial summation得到unweighted o(x/log x)。最后结合PNT in progressions与Weyl判据，得到{αp}沿任一固定coprime arithmetic progression均匀分布。此处不使用该文后续额外椭圆曲线假设或有效误差。
https://londmathsoc.onlinelibrary.wiley.com/doi/full/10.1112/plms.12520

设ℓ为原u_q的最小非零index，p≡1 modM²，n=1+ℓ(p−1)/M。这确实属于n≡1 modM的(T)子列。

若β=ℓ argλ_M/(2πM)无理，上述equidistribution保证无限多这些prime使Re(C_Mλ_M exp(2πiβ(p−1)))远离0。若β有理，进一步取p≡1 mod lcm(M²,denβ)，这样的prime仍有无穷多个；相位因子为1，而Re(C_Mλ_M)≠0。故在两种情况下(T)都给出

limsup_(p≡1 modM²)|E_(n,N)(q)|^(1/n)=ρ_M>1。

删除内生pole证明排除的有限坏prime不改变结论。这里只证明该明确prime-indexed sequence不趋0；没有排除更稀疏、另行论证的子列。

## 阅读导航

[独立审读与准确范围](BISECTOR_POLYNOMIAL_PART_LARGE_CONDUCTOR_GROWTH_REVIEW_ZH.md)；[本轮综合结论](ACTIVE_PROOF_MAP_ZH.md#12-r33真实渐近受限排除与cofactor理想)。
