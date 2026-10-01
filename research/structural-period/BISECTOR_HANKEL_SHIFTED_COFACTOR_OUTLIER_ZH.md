# 实际移位 Hankel 的正定、一次 cofactor 与线性 outlier 收益

2026-10-01。独立续稿，已独立审定通过，见 BISECTOR_HANKEL_SHIFTED_COFACTOR_OUTLIER_REVIEW_ZH.md；依赖本目录已审 BISECTOR_HANKEL_ANALYTIC_ZH.md 的真实Cramer分布表示与distinct λ证明。这里不假定signed分布满足一般positive-measure Green定理，而先证明实际有限维正定。旧full-grid Γ与新族分母均不在本文被替换或默认。

## 0. 真正结果及算术缺口

固定非零q，整体变号使最大λ角的系数为正。令j_n=J_n(q)、a_n=A_n(q)，所以j_n=a_n+Ξ_q，a_n∈K。存在固定K₀(q,M)，使对任意K>K₀、m_N=ceil(KN)，实际矩阵

G_N=(j_(m_N+i+k))_(i,k=0)^(N−1)

在所有充分大N正定。令

b_N=det H_(N−1)(∆²j_(m_N+n))∈K，
p_N=−det H_N(a_(m_N+n))∈K。

则b_N>0，且精确有

**Ξ_q−p_N/b_N=1/𝒦_N>0， 𝒦_N=1ᵗG_N^−1 1。**             (Approx)

对某固定0<a<λ=λ_q<1，有显式指数夹逼

c(N+1)^−4 λ^(−m_N) Φ_[0,λ](1)^(2N)
 ≤𝒦_N≤C(N+1)^2 a^(−m_N) Φ_[a,λ](1)^(2N)。             (Kernel)

这里Φ_[u,v](x)=z+√(z²−1)，z=(2x−u−v)/(v−u)，x>v。

因此真实误差为e^(−Θ(N))，det与cofactor的N² archimedean部分在比值中精确消掉；这不同于错误期待rank1原子改变N²容量。所有共轭比值也有界。仍缺p_N/b_N的真实有限处分母理想，不能由b_N代数、正或很大推出height小。

## 1. 最大λ左侧不是抽象分布，而是正解析密度

先固定单角U。主稿Cramer measureν_U在最大phase附近有

dν_U(x)=[a_U(λ_U−x)+O((λ_U−x)²)]dx， a_U>0，             (νEnd)

并且括号在左侧是实解析函数。

证明细节：circle中央峰用z=u²，原measure变成在u≥0上的偶解析非零密度；outer峰为普通内点Gaussian。triangle峰ρ=1、w=±1/√3的幅度分母不为0。用ρ的解析endpoint坐标r=−6logρ≥0，以及两Gaussian的解析Morse坐标，归一phase成为x/λ=exp(−r−u²−v²)。所有峰幅度严格正，中央半Gaussian的幅度保持u偶性。

对r+u²+v²=t的pushforward density等于在半/全圆盘u²+v²≤t上的解析幅度积分。奇Gaussian项消失，首项为正数乘t，其余为整数幂解析级数。t=−log(x/λ)再转回x即(νEnd)。若两branch rate相同（U=1），两项正首项相加。

Beta乘积measureμ在1附近有正解析密度m(t)，并且

m(1)=Γ(3/2)²/[Γ(2/3)Γ(4/3)]=3√3/8=:d₀。

可直接在Beta乘积密度积分中置u=t+(1−t)s；两个endpoint指数和为1，剩余积分在t=1附近解析。

于是η=μ *_Mellin ν_U在λ左侧的密度为

w(x)=d₀a_U(λ−x)²/(2λ)+O((λ−x)³)。

主稿的Euler分布𝒯=4∂²(x²η)−8∂(xη)+η，在这一端的密度恰为

4x²w''+8xw'+w=4λd₀a_U+O(λ−x)>0。                   (TEnd)

由于w及w′在λ为0，零延拓后没有遗漏的δ_λ或δ'_λ。原T在其它点仍只要求有限order≤2。

对q使用最大λ唯一性：其它角support严格更低，所以在最大λ的邻域只有一个角。按开头变号后，T_q有正解析非零密度。这一步并未宣称T_q在整个区间是正测度。

## 2. 以真实矩移位压制低support的有限阶部分

选0<b<a<λ，使T_q在[b,λ]附近具有上述正密度。用smooth cutoff可写

T_q=μ_++R，

μ_+为有限正measure且在[a,λ]密度≥c₀>0；R为固定有限阶分布，其support位于[0,b]（可稍微放大b而仍小于a）。

对degree<N的任意复系数polynomialp，定义

Q_(N,m)(p)=⟨T_q,x^m|p(x)|²⟩。

正部分≥c₀a^m∫_a^λ|p|²。固定区间的Markov估计给

|⟨R,x^m|p|²⟩|≤C(m+2N+1)^4 b^m ||p||_[0,b]²。

若分布分解采用稍高固定阶，4改成另一个固定指数，不影响以下结论；本对象order2可直接用4。

一变量Remez/Legendre norm比较给固定C₀>1和C₁，使

||p||_[0,b]²≤C₁(N+1)² C₀^(2N)∫_a^λ|p|²。

取K>2logC₀/log(a/b)，并令m=m_N=ceil(KN)，则负部分/正下界≤polynomial(N)·exp(−cN)。所以全部充分大N及所有复系数p同时有

Q_(N,m_N)(p)≥(c₀/2)a^(m_N)∫_a^λ|p|²>0。

这证明原G_N最终正定，不是只检查单个j_n为正。

另一方面，对完整order2分布在[0,λ]用Markov，有

0<Q_(N,m_N)(p)≤C'(N+1)^4 λ^(m_N)||p||_[0,λ]²。         (Form)

## 3. 现在可以合法使用有限维Christoffel变分

因为G_N正定，纯线性代数给

𝒦_N=1ᵗG_N^−1 1
=sup_(0≠p,degree<N) |p(1)|²/Q_(N,m_N)(p)。

下界：取[0,λ]上sup为1的degree N−1 Chebyshev polynomial，其在1的值至少固定常数乘Φ_[0,λ](1)^N；再用(Form)上界。

上界：用§2正下界，并以[a,λ]上的Legendre basis或Bernstein–Walsh估计

|p(1)|²≤C(N+1)² Φ_[a,λ](1)^(2N)∫_a^λ|p|²。

即得(Kernel)。其中所有常数固定于q、M、K及所选a,b；没有随N变化的隐含指数常数。此处不声称精确Green极限存在，但确实得到非零、有限的线性N outlier指数。

## 4. 实际cofactor与原K线性形式

用首一整basis{1,(x−1),(x−1)x,...}同时变行列。下右Gram block是∆²j的Hankel，故其det就是b_N。正定性给b_N>0。∆²j=∆²a∈K，所以b_N∈K；p_N本来也在K。

rank1 matrix determinant lemma精确给

b_N=detG_N·𝒦_N，
detH_N(a)=detG_N−Ξ_q b_N。

这就是(Approx)。若Ξ_q=0，则p_N/b_N=−1/𝒦_N为实际非零小代数数；若Ξ_q≠0，则

|detH_N(a)/detG_N|=|1−Ξ_q𝒦_N|∼|Ξ_q|𝒦_N。

因此relation有无确实在这一实际矩阵上产生e^(Θ(N))区别，但两种情形仍有同一N²容量。

若q原来最高角系数为负，只要整体乘−1即可；这不改变关系问题。其它embedding可各自以其leading sign归一，其kernel为正而原ratio多一个明确±符号。

## 5. 所有共轭与真正height验收

有限多个embedding均有distinct rates和唯一最高λ_σ。取K大于这些有限个正定阈值，所有对应shifted Gram均最终定号。代数嵌入恒等式给

σ(p_N/b_N)=Ξ_σ−ε_σ/𝒦_(σ,N)，

ε_σ是该signed sequence的最高端点符号，𝒦_(σ,N)>0并满足相应(Kernel)。所以所有共轭都趋于各自固定真实period组合，因而bounded。没有共轭任何指定的未知数值关系。

但这不自动给高度小：p_N和b_N可能各有N²量级的有限处费用，在比值中是否有足够共同content仍未证明。真正的新算术对象是

r_N=p_N/b_N∈K，及其最小denominator ideal {d∈O_K:dr_N∈O_K}。

关键实际height提醒：除以b_N会引入它的numerator的全新大素数，不能把这些素数限制在原A_n共同分母的p≤6n窗口。若用同一个非零integral clearing d_N使p̃_N=d_Np_N、b̃_N=d_Nb_N都在O_K，则真实denominator ideal精确为

(b̃_N)/((p̃_N)+(b̃_N))，

也就是逐𝔭取max{0,v_𝔭(b̃_N)−v_𝔭(p̃_N)}；这里必须保留完整ideal gcd及所有新素数。原fixed-prime或moving-small-prime共同content只是一部分输入。

若要利用(Approx)在指定Ξ_q=0下反证，需要此理想的norm增长在N尺度低于(Kernel)给出的实际误差指数，并同时保留其它bounded共轭。当前没有这样的证明，不能从archive中的任一旧Γ或row-LCM格推得。

这给的是可接原∆J Beta/circle行的真实cofactor/ratio任务；不是已完成的原猜想证明。


## 文献定位（不增加数学主张）

Timothy Ferguson, *Rational Approximations via Hankel Determinants*, arXiv:2003.10616v1，印刷p2 Theorem 1：在positive functional/Hilbert条件下，已用Hankel cofactor与投影构造对零次moment的逼近；引言明确指出这些逼近尚不足研究相应常数的算术性质。原文：https://arxiv.org/abs/2003.10616 。因此本文不把一般cofactor或Hilbert投影公式称为新机制。本题需另外核验的是原bisector signed finite-order distribution、随N移位后的统一有限维正定、同一原K及全部嵌入；这些假设不能由该文固定全局positive functional条件自动得到。
