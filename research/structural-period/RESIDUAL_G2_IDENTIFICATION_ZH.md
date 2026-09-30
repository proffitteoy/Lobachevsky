# 同一 2-adic Euler 极限的规范识别与非零极限

相关：[求和后2部](RESIDUAL_SUM_DYADIC_ZH.md)、[G₂同对象识别](RESIDUAL_G2_IDENTIFICATION_ZH.md)、[完整dyadic矩阵](RESIDUAL_MATRIX_DYADIC_SMITH_ZH.md)、[大素数真实tail](RESIDUAL_TRUE_TAIL_LARGE_PRIMES_ZH.md)、[真实termwise gcd](RESIDUAL_TRUE_TERMWISE_GCD_ZH.md)。各稿有对应独立审定。

2026-09-30。状态：已经独立逐式审读通过，见 [RESIDUAL_G2_IDENTIFICATION_REVIEW_ZH.md](RESIDUAL_G2_IDENTIFICATION_REVIEW_ZH.md)。识别的是 RESIDUAL_SUM_DYADIC_ZH.md 定义的G₂，不是通过同名直接套用结论。

## 0. 结论

对奇2-adic参数c，定义
\[
E(c)=\frac12\sum_{k\ge0}k!
\frac{\sum_{l=0}^k(c+2l)^{-1}}{\prod_{l=0}^k(c+2l)}.
\]
在同一个rigid closed disk c∈1+2Z₂上，严格有
\[
\boxed{E(c)=-\frac18\Theta_2(c/2).}
\tag{0.1}
\]
因此
\[
\boxed{G_2=E(1)=-\Theta_2(1/2)/8=\zeta_2(2)\notin\mathbb Q}
\tag{0.2}
\]
其中最后的ζ₂是Beukers Appendix的Kubota–Leopoldt规范，不是“奇character χ₄的L₂(2,χ₄)”的误用。

所以对固定假想有理实值G=a/q，κ=v₂(a−qG₂)是有限整数。对所有整数shift t≥0，同时有
\[
\boxed{v_2\left(\sum_{i=0}^m(-1)^i\binom mi qT_{t+i+1}\right)=m+\kappa}
\tag{0.3}
\]
当m充分大时成立；阈值只依赖固定a,q，**不依赖t**。

(0.3)只是单tail完整差分的精确赋值，不是S×S residual determinant的精确赋值。把它用于B,n,S共同增长仍需真实矩阵条件数/Smith控制。

## 1. 一手PDF与实际印刷问题

已下载并逐页核对：

- F. Beukers, *Irrationality of some p-adic L-values*, January 23, 2007，[作者原文](https://webspace.science.uu.nl/~beuke106/padicL.pdf)
- F. Calegari–V. Dimitrov–Y. Tang, ICM文章§5，特别(5.9)–(5.11)，[作者原文](https://math.uchicago.edu/~fcale/papers/ICM.pdf)

已目视核对Beukers作者PDF印刷第7、9页。

有两处确实是PDF本身的印刷不一致，不只是OCR：

1. p.7 Corollary4.5(4)印为Θ(x)=R(x/2)−R(x/2+1/2)，缺少1/2。由其定义Θ=R(x/2)−2R(x)和4R(x)=R(x/2)+R(x/2+1/2)，正确式是
   Θ(x)=[R(x/2)−R(x/2+1/2)]/2
2. p.9 Proposition5.1(1)陈述Θ₂(1/2)=−8ζ₂(2)，但证明末行把−8(H₁+H₃)误写成+8ζ₂(2)。Appendix明确ζ₂=H₁+H₃，因此命题陈述的负号正确

下文从定义和Appendix重建规范，不以误印行作为推理依据。Cor4.5(3)的Θ(x+1)+Θ(x)=−2/x²与定义相符，没有该问题。

## 2. Euler级数在整个共同Tate disk解析

写c=1+2z，|z|₂≤1。每个c+2l=1+2(z+l)在Tate代数Q₂⟨z⟩中可逆，逆的Gauss范数为1。因此第k个Euler项的Gauss范数至多2^(1−v₂(k!))→0。

故E(c)作为Q₂⟨z⟩中的级数收敛，在**整个单一闭盘**1+2Z₂上rigid analytic。不只是分别在1 mod4和3 mod4两个小盘上局部解析。

令r_i(c)=(c+2i)^−2，rhat_k(c)=Σ_(i≤k)(−1)^i binom(k,i)r_i(c)。精确有限差分恒等式给
\[
\widehat r_k(c)=2^kk!\frac{\sum_{l=0}^k(c+2l)^{-1}}{\prod_{l=0}^k(c+2l)},
\quad E(c)=\sum_{k\ge0}\widehat r_k(c)/2^{k+1}.
\]
又rhat_k(c+2)=rhat_k(c)−rhat_(k+1)(c)。有限部分和望远镜后，剩余端点rhat_m(c)/2^m的Gauss范数趋0，得到整个Tate disk上的恒等式
\[
\boxed{E(c)+E(c+2)=c^{-2}.}
\tag{2.1}
\]

## 3. Beukers Laurent级数在同一盘解析

Beukers定义
\[
\Theta(x)=\sum_{n\ge0}t_n(-1/x)^{n+1},
\quad t_n=(2^{n+1}-2)B_n.
\tag{3.1}
\]
由von Staudt–Clausen，n偶且n≥2时v₂(B_n)=−1；n=1时t₁=−1，n=0或奇n≥3项为0。因此t_n∈Z₂。标准分母性质可核于 [DLMF 24.10(i)](https://dlmf.nist.gov/24.10.i)。

在x=c/2、c=1+2z上，(3.1)各项的Tate范数至多2^(−n−1)，所以Θ₂(c/2)在同一个Q₂⟨z⟩中一致收敛。

由已核的函数方程Θ(x+1)+Θ(x)=−2/x²，函数F(c)=−Θ₂(c/2)/8满足
\[
F(c)+F(c+2)=c^{-2}.
\tag{3.2}
\]
形式Laurent恒等式可在这里合法代入，因为所有相关级数在同一盘的Tate范数都收敛。

## 4. 唯一性：必须使用整个盘的解析性

令H(c)=E(c)−F(c)。由(2.1)–(3.2)，H(c+2)=−H(c)，所以H(c+4)=H(c)。固定c₀∈1+2Z₂，则H(c₀+4·2^r)−H(c₀)=0对所有r≥0成立，这些不同零点积聚于c₀。

把H(c)−H(c₀)看作同一Tate disk上的函数，Strassmann定理（或该盘上的解析identity theorem）迫使它恒为零。因此H在整个盘上是常数。再用H(c+2)=−H(c)及特征0得H=0，证明(0.1)。

仅有连续函数方程不够：χ₄(c)乘任意常数就是连续的反周期解。上面两个级数在**同一个Tate disk**内解析，才排除这种分支自由度。

## 5. 规范与已知无理性

从Beukers的R(x/2)−2R(x)定义，正确地有
\[
\Theta_2(1/2)=\frac{R_2(1/4)-R_2(3/4)}2.
\]
其§5和Appendix给
\[
R_2(a/4)=-16\omega(a)^{-1}H_2(2,a,4),
\quad\omega(1)=1,\quad\omega(3)=-1.
\]
于是
\[
\Theta_2(1/2)=-8[H_2(2,1,4)+H_2(2,3,4)]=-8\zeta_2(2).
\tag{5.1}
\]
这独立核准了Proposition5.1陈述的规范和负号。

Beukers Theorem7.2在a=1、F=p=2时的条件化为1<2log2，故Θ₂(1/2)无理；其Corollary7.3也直接列出ζ₂(2)无理。因此(0.2)使用的是同一个已经严格识别的对象。

与Calegari–Dimitrov–Tang(5.11)的规范也一致：其D(0)=−(1/4)Σ_(n≥0)(n!/(3/2)_n)²，于Q₂收敛；G₂=−2D(0)=(1/2)Σ(n!/(3/2)_n)²。Beukers Proposition4.1在x=1/2给同一个−Θ₂(1/2)/8。此级数在实数处不以相同方式收敛，不能借此传递实无理性。

## 6. 对真实有限差分的精确后果：uniform shift

固定有理G=a/q。由SUM_DYADIC的递推，
\[
\frac{y_m^{(t)}}{2^m}=qT_{t+1}-qE(2t+3)
+\frac q2\sum_{k\ge m}k!
\frac{\sum_{l=0}^k(2l+2t+3)^{-1}}{\prod_{l=0}^k(2l+2t+3)}.
\]
共同极限为
\[
qT_{t+1}-qE(2t+3)=(-1)^{t+1}(a-qG_2).
\tag{6.1}
\]
尾误差的赋值统一不低于
\[
v_2(q)-1+v_2(m!),
\tag{6.2}
\]
与t无关。G₂无理保证κ=v₂(a−qG₂)有限。选m₀使(6.2)>κ，则对全部m≥m₀和全部t≥0，主项不能被尾误差消掉，得到(0.3)。

这关闭的是“有理G的单tail极限可能等于零”的分支；它没有自动给含B增长多项式权、S增长矩阵的det上界。后者须另控A⁻¹R(G₂)，不能把entrywise的小量直接除以病态矩阵。

## 7. 为什么这仍不是实Catalan无理性

Calegari–Dimitrov–Tang原文(5.10)的实连接公式包含额外的π²齐次解项，而(5.11)的2-adic连接公式没有该项。本文只使用已知2-adic无理性来排除a/q=G₂；从未把它识别为实Catalan常数。

实有理性假设G=a/q与2-adic对象G₂≠a/q完全相容。要得到实整数矛盾，仍须全嵌入大小和完整有限处分母的同对象净量估计。
