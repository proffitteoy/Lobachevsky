# 实际 signed Hankel 的精确 Jacobi outlier 指数

2026-10-01。独立续稿，已独立审定通过，见 BISECTOR_HANKEL_EXACT_JACOBI_OUTLIER_REVIEW_ZH.md；以前一稿 BISECTOR_HANKEL_SHIFTED_COFACTOR_OUTLIER_ZH.md 的最高端正解析密度和真实移位为输入。本稿不需要假设整个原分布是正测度，也不套用未核的signed Green渐近。

## 0. 精确结论

固定M。存在只依赖M的K₀(M)，使对任意固定非零有理方向q（按前稿整体变号使最高λ<1的端点密度为正）、每个固定K>K₀(M)、m_N=ceil(KN)，都有

**lim_(N→∞) (1/N)log𝒦_N=g_K(λ)，**                    (Exact)

其中𝒦_N=1ᵗH_N(J_(m_N+n))^−1 1，且

g_K(λ)=−(K+2)logλ
 +2max_(0≤s≤1){H(s)+(K+1)H(s/(K+1))+s log(1−λ)}，     (g)

H(s)=−slog s−(1−s)log(1−s)，H(0)=H(1)=0。最大点唯一，属于(0,1)，由

**(1−λ)(1−s)(K+1−s)=s²**                              (Root)

确定。故指数是原λ和K的显式实代数根及其log组合。

同一原K近似r_N=p_N/b_N满足

lim (1/N)log|Ξ_q−r_N|=−g_K(λ)。

这只关闭了真实O(N)误差指数。r_N分母会含b_N numerator的新大素数，完整ideal gcd仍未控制，故没有原关系反证。

## 1. 比粗Remez更强：与Jacobi参考矩阵的uniform Loewner比较

前稿已证明原T在[λ−ε,λ]有正解析非零密度。选固定

0<a₀<a₁<λ

均在该正密度区间。把

T=w(x)1_[a₀,λ]dx+R

理解为分布分解；w在[a₀,λ]有常数0<c≤w≤C，R为support⊂[0,a₀]的固定order≤2分布（如需可将support上界微调而仍小于a₁）。

令参考正form

Q_ref(p)=∫₀^λ x^(m_N)|p(x)|²dx， degree p<N。

Remez/Legendre norm比较给

||p||_[0,a₀]²≤C₁(N+1)² C₀^(2N)∫_(a₁)^λ|p|²。

Markov对R给polynomial(N)·a₀^(m_N)||p||_[0,a₀]²的上界；参考measure在[0,a₀]的积分也有同型界。高区参考form至少a₁^(m_N)∫_(a₁)^λ|p|²。

因此只要K>2logC₀/log(a₁/a₀)，低区两个误差均≤e^(−cN)倍高区参考form，统一于所有complex coefficients p。结合w的上下界，存在固定0<c_*<C_*<∞（不随N）使

**c_* Q_ref(p)≤⟨T,x^(m_N)|p|²⟩≤C_* Q_ref(p)。**        (Loewner)

证明只需T在最高端光滑；低端及内部奇性全部留在R的有限阶seminorm内，没有要求左侧density正或光滑。

取矩阵逆及在1的评价向量，得到

C_*^−1 𝒦_ref,N≤𝒦_N≤c_*^−1 𝒦_ref,N。                  (Compare)

所以实际outlier的指数与参考Jacobi kernel完全相同，误差甚至只有O(1)的log常数。

量词加强：各本原角的λ有限且两两不同。对每个可能最高角a，选择a₀,a₁同时处于T_a的正解析端区且高于所有更小λ；这些区间仅依赖M及a。于是C₀与Remez指数阈值可按有限角catalog取最大，得到同一K₀(M)。q只进入低区分布seminorm、最高端密度常数以及最终N₀(q,M,K)，不进入此指数阈值。全部实嵌入只是同一catalog及固定系数的运输，所以同一K₀(M)适用；N₀可再对有限嵌入取最大。本断言不容许q随N变化，也不声称Loewner常数或N₀在所有q上一致。

## 2. 参考Jacobi kernel的精确有限公式

在[0,λ]上权x^m dx的正交多项式为

P_j^(0,m)(2x/λ−1)，

平方范数为λ^(m+1)/(m+2j+1)。直接核准：其Rodrigues式是

q_j(x)=[j!λ^j x^m]^−1 ∂_x^j[x^(m+j)(x−λ)^j]。

分部积分j次，边界项因显示零阶全部消失；q_j的leading coefficient为λ^−j binom(m+2j,j)。所以平方范数为

λ^−2j binom(m+2j,j)∫₀^λ x^(m+j)(λ−x)^j dx
=λ^(m+1)/(m+2j+1)。

故

𝒦_ref,N=λ^(−m_N−1)
 Σ_(j=0)^(N−1)(m_N+2j+1)[P_j^(0,m_N)(2/λ−1)]²。        (Jacobi)

所需Jacobi值还有完全正项的binomial式

P_j^(0,m)(2/λ−1)
=λ^−j Σ_(l=0)^j binom(j,l)binom(j+m,l)(1−λ)^l。         (Positive)

对固定m≥0、λ<1，该值随j递增，各norm前因子亦递增。因此(Jacobi)的和在最后一项与N倍最后一项之间。

## 3. 全参数Stirling，得到唯一代数驻点

设j=N−1、m=m_N、l/N→s。正项(Positive)的log/N趋于

−logλ +H(s)+(K+1)H(s/(K+1))+slog(1−λ)。

阶乘Stirling误差在所有0≤l≤j一致为O(logN)，有限求和再只付O(logN)。故取连续最大值合法，不存在交错和消去。加上(Jacobi)的λ^−m前因子及平方，得到(g)。

最大化函数的导数是

log[(1−λ)(1−s)(K+1−s)/s²]。

它严格递减，在0与1两端分别趋+∞、−∞，所以(Root)给唯一最大点。等价地

λs²+(1−λ)(K+2)s−(1−λ)(K+1)=0，

取唯一(0,1)根即可。再用(Compare)得到实际(Exact)，而不是只对参考measure成立。

校准：K=0时形式上g₀=2logΦ_[0,λ](1)，但实际signed模型仍只在K>K₀时获得(Compare)，不能据此把未移位模型升级成正测度。

另固定λ时，K→∞可由(Root)直接得

g_K(λ)=Klog(1/λ)+2logK+2+2log((1−λ)/λ)+o(1)。

这精确区分了原矩移位的Klog(1/λ)与额外Hankel outlier放大。

## 4. 所有嵌入与实际arith验收

对有限个嵌入取统一充分大的K；各自用leading sign规范化后，(Exact)给g_K(λ_σ)。纯代数比值的嵌入恒等式仍是

σr_N=Ξ_σ−ε_σ/𝒦_(σ,N)，

因此所有共轭有界。这里没有给未知Ξ_q选Galois共轭，也没有由指定Ξ_q=0推出其它Ξ_σ=0。

假定指定Ξ_q=0，则r_N非零且|r_N|=exp(−g_K(λ_q)N+o(N))。若其真实最小denominator ideal 𝔡_N满足

limsup (1/N)log Norm 𝔡_N < g_K(λ_q)，

再结合其它bounded共轭，才会给norm矛盾。

必须按同一integral clearing后的完整理想

𝔡_N=(b̃_N)/((p̃_N)+(b̃_N))

计账，包括b̃_N numerator新出现的大素数；原moment的LCM窗口或fixed-prime公共N²content均不能替代它。本文没有证明上述height不等式。


## 5. 同一参考矩阵还给实际determinant的精确N²主项

参考矩阵的entry为λ^(m+i+j+1)/(m+i+j+1)。Cauchy determinant精确给

D_ref,N=λ^(mN+N²)
 ·[∏_(j=0)^(N−1)(j!)²]/[∏_(i,j=0)^(N−1)(m+i+j+1)]。   (Cauchy)

分子是两个连续整数节点Vandermonde的乘积；所以这里没有仅凭渐近猜测的归一常数。由(Loewner)，

c_*^N D_ref,N≤det G_N≤C_*^N D_ref,N，

故实际det与reference的log差只O_(q,M,K)(N)。令m=ceil(KN)，Stirling和二维Riemann和直接得

**lim N^−2log detG_N=F_K(λ)，**                         (DetRate)

F_K(λ)=(K+1)logλ
 −(1/2)[(K+2)²log(K+2)−2(K+1)²log(K+1)+K²logK]。

也可先写为(K+1)logλ−3/2−∫₀¹∫₀¹log(K+x+y)dxdy，再对积分求原函数。当前K>K₀(M)>0，没有K=0边界积分问题；形式K=0采用0log0=0时恢复log(λ/4)。

cofactor满足b_N=detG_N·𝒦_N，因此

log b_N−log detG_N=g_K(λ)N+o(N)。

原代数detH_N(A_m)=detG_N(1−Ξ_q𝒦_N)：若Ξ_q≠0，它与detG_N的log差为g_K(λ)N+o(N)；若Ξ_q=0则完全相等。其它嵌入按其leading sign取绝对值同理。

所以这次计算同时明确了N²共同部分和relation-sensitive的线性部分，完全吻合主稿的无条件leading sanity。它没有证明有限处也以相同精度抵消；尤其(Cauchy)只是analytic参考矩阵的公式，不是实际代数cofactor的分母/分子因式分解，不能把Jacobi参考矩阵的整数性质移植到p_N或b_N。
