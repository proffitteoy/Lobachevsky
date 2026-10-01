# 齐次化 pole-budget 空间：精确 tensor period、移动素数 Smith 与实际负层

2026-10-01。已独立审读通过。以下是新的整数多项式辅助空间；不把旧矩阵的压缩视为 unimodular 等价。

## 1. 新空间与原 period

固定原 L、M、q、K。D≥1，T 为偶数且 D≤T≤2D，4J≥T。取

f_(i,j)=R^{L(D−j)}W^{J+j}X^{i−T/2}
       =R^{L(D−j)}V^{J+j}X^{2J+2j+i−T/2}，0≤i,j≤D。

右式所有指数非负，所以仍是原变量中的整数多项式。记 s=D+1，N=s²。每对乘积的齐次 numerator 为

F=R^hW^n，n=2J+j+l，h=L(2D−j−l)，m=Ln+h=2L(J+D)，
有效 pole t=T−i−k，I=∫F/X^(t+1)。

m 与全部行列索引无关。直接有效 pole 公式给实际 period coefficient

B̃_(ij,kl)=(-1)^(T−i−k)binom(m,T−i−k) binom(2n,n)，
其中负下标二项式取0。因此严格地

B̃=K_(m,T)⊗H，
K_(i,k)=(-1)^(T−i−k)binom(m,T−i−k)，
H_(j,l)=binom(2(2J+j+l),2J+j+l)。                     (1)

仍有 G̃=B̃Ξ_q+Ã，使用原同一 q 与 period。

顶点收敛由原多项式形式以及 4J≥T 保证；例如总权重 R^(2LD)W^(2J)X^(−T)=R^(2LD)W^(2J−T/2)V^(T/2) 有界。可在原有限测度下积分。用 Y=W/R^L=4sin²(Lφ) 表示时，原 basis 为公共因子 R^(LD)W^JX^(−T/2) 乘 X^iY^j；该有理坐标只用于分析，实际 f 始终是上面的整数多项式。

## 2. 全局 determinant

令 q₀=T−D，0≤q₀≤D。去掉行列符号并反转径向列，K 等价于 s×s Toeplitz minor

C_s(m,q₀)=(binom(m,q₀−i+k))_(0≤i,k<s)。

其 determinant 为

P_s(m,q₀)=∏_(i=0)^D [(m+i)! i! /((q₀+i)!(m−q₀+i)!)]
         =∏_(i=0)^D [i!/(q₀+i)!]∏_(r=0)^(q₀−1)(m+i−r)。 (2)

这是 binomial Toeplitz determinant；可由 Desnanot–Jacobi 的
P_s(q)P_(s−2)(q)=P_(s−1)(q)^2−P_(s−1)(q−1)P_(s−1)(q+1)
及 s=1、q=0 初值得证，右边乘积直接满足该递推，继而作多项式恒等延拓。此处 m≫q₀+s，factorial 写法合法。

H 的已审 central-binomial Selberg determinant 给

|det B̃|=P_s(m,q₀)^s det(H)^s。                        (3)

所以所有 primes 上实际 stack 的全部正内容仍有这一完全显式的全局上界。

若 J/D→κ、q₀/D→η∈[0,1]，μ=2L(κ+1)，则新 radial 因子贡献

D⁻³ log(P_s^s)→∫₀¹[(μ+x)log(μ+x)+xlogx
 −(η+x)log(η+x)−(μ−η+x)log(μ−η+x)]dx。               (4)

另加已审 C_Hankel(κ)。

## 3. 大素数上的完整 radial Smith profile

取 p>2D。若 m mod p 不落在整数集合 {−D,…,q₀−1} 的模 p 像内，则 K 为 p-unit。该集合各元素互异。

否则唯一 a∈{−D,…,q₀−1} 满足 m≡a mod p，令

c(a)=#{(i,r):0≤i≤D，0≤r<q₀，a+i−r=0}，
v=v_p(m−a)。

则 K 的 Smith 指数恰为

0 重复 s−c(a) 次，v 重复 c(a) 次。                  (5)

证明如下。

(甲) (2) 中小阶 factorial 分母在 p 处为单位，所有根互异模 p，故 determinant 的 valuation 为 c(a)v。

(乙) 在整数根 m=a≥0 时，binom(a,q₀−i+k) 在 q₀−i+k>a 时为0，而边界值为1。由阶梯矩阵直接得到 rank=s−(q₀−a)=s−c(a)，且有单位 maximal minor。

(丙) 在 a=−b、1≤b≤D 时，使用大小 s+q₀ 的单位上三角 Toeplitz 矩阵 U，符号 (1+z)^m。C_s 是其前 s 行、后 s 列的 minor。U⁻¹ 的符号为 (1+z)^(−m)。由 complementary-minor/nullity identity，C_s 的 nullity 等于 q₀×q₀ 矩阵

(binomial(−m,s+j−i))_(0≤i,j<q₀)

的 nullity。在 m=−b 时其 coefficients 来自次数 b 的 (1+z)^b；同样的阶梯 cutoff 给 nullity=min(q₀,s−b)=c(−b)，maximal minor为1。这是对完整单位矩阵应用精确补余恒等式，不是假定任意压缩保持 Smith。

(丁) 在 Z_(p)[m] 中选取根 m=a 处的上述单位 maximal minor 作 Schur elimination；局部 unit pivot denominator 在 m≡a 时仍为单位。剩余 c×c Schur entries 在 m=a 全为0，所以都含因子 m−a。代入实际整数 m 后每个剩余 Smith 指数≥v，而 determinant valuation 总和恰为 cv，迫使它们全部等于v。这证明 (5)，也控制了 specialization 的分母。

当 p>4J+2D 时 H 为 p-unit。因此 (5) 的每个指数在 B̃ 中重复 s 次；这是 period matrix 的完整局部 Smith profile。

## 4. 选择 T=2D：真正低 rank 的移动窗口

现在 T=2D，J≥D/2，q₀=D。若

m=Hp−b，1≤b≤D，p>4(J+D)，                            (6)

且 p²>2[m+4(J+D)]+2，则 (5) 给

B̃：0 指数重复 ρ=bs 次，1 指数重复 N−ρ 次。           (7)

原因是 c(−b)=s−b，且 v_p(m+b)=v_p(Hp)=1：由 p²>m+D 可知 H<p。这里 H 是窗口整数，不是 Hankel 矩阵。

固定 H、κ 且 2L(κ+1)/H≥4(κ+1)，即 L≥2H，则 (6) 对应长度 D/H 的移动素数区间 (m/H,(m+D)/H]。取 b≤εD 给 rank比例 ρ/N≤ε+o(1)，区间仍长 εD/H。L=2H 时左端正好是4(J+D)，所有 b>0 仍满足严格 p>4(J+D)。这一低 rank 不是 fixed-D 现象。

## 5. 同一窗口的实际 A 顶层对齐

使用原已审 scalar leading residue。原标量展开参数 h,n 如 §1，d=2n−t≥0，而 0≤t≤2D。展开 X^d 后 homogeneous indices 为 m+u，0≤u≤d，原 scalar pole 2n<p。

因 m=Hp−b 且 d≤2n<p，floor((m+u)/p) 只可能为 H−1 或 H。若 u≥b，跨界后的低 digit 为 u−b<2n，所以 Lucas 恒等式给

binom(m+u,2n)≡binom(u−b,2n)=0 mod p。

因此跨界 c_H 的全部项严格为零，只有 c_(H−1) 存活。整数有限差分恒等式

Σ_(u=0)^d(−1)^u binom(d,u)binom(m+u,2n)
=(−1)^t binom(m,t)

遂给实际同余

p² Ã ≡ γ_(H−1,p) B̃ mod𝔭，
γ_(H−1,p)=−ν_pσ_p(c_(H−1)(q))。                     (8)

没有将不同 Frobenius blocks 的系数强行合并。若 c_(H−1)(q)≠0，排除其固定坏素数后 γ 为单位，实际 stack 的 −2 指数数目恰为 ρ=bs。其余指数只能在 {−1,0,1}：p²Ã 整且 reduction rankρ 给下界−1；stack 包含 B̃ 的 rows 与 (7) 给上界1。

故不需要假设 A₁ 可逆，就有实际正 tail 的明确界：任何 δ 个最大正指数之和≤δ，并且所有正指数均为1。实际局部净 covolume 指数 g=−Σλ_i 满足

3ρ−N ≤ g ≤ N+ρ。                                     (9)

如果 H=1，则 c₀=0，(8) 仍成立并说明没有 −2 层；这里不宣称 (9) 的含ρ下界。

## 6. 不假设 A₁ unit 的窗口总成本

固定 H≥2、c_(H−1)(q)≠0、L≥2H，并取 0<ε≤1。对 1≤b=Hp−m≤εD 的窗口，排除有限坏素数，PNT 与分部求和将 (9) 变为

r/H ·(3ε²/2−ε) D³+o(D³)
 ≤ 窗口对 log covol Γ̃ 的实际贡献
 ≤ r/H ·(ε+ε²/2) D³+o(D³)，r=[K:Q]。                (10)

这里既包括负层，也包括可能正层；完整正 tail 已由 (7) 控制，没有隐藏高指数。该窗口之外的贡献尚未估计，故 (10) 不是全局 Γ 上界。

## 7. 下一步与边界

此构造交付了新的原同 period 整数空间、精确 tensor determinant、完整大素数 B Smith、低移动 rank、实际 A 顶层对齐及不依赖 A₁ unit 的局部净成本。它没有计算实际 A₁，也没有完成所有有限位与所有嵌入的最终预算。

原角 W 的严格最大值排序仍可用于 κ 足够大时 signed localization：新权重多了 R^(2LD)，固定主导 regular rectangle 上只付 exp(O(D))，其余区域 R≤1；basis Y≤4。必须重新支付这些 norm constants，不能把上一 balanced family 的 capacity 数值直接移植。

一手背景：Krattenthaler, Advanced Determinant Calculus, https://arxiv.org/abs/math/9902004 的 binomial Toeplitz determinant；Stanley, The Smith normal form of a specialized Jacobi–Trudi matrix, https://math.mit.edu/~rstan/papers/jtsnf.pdf 。Stanley 的 Q[n] Smith 结果不能直接替代本稿 §3 的 Z_p specialization 证明。

## 阅读导航

[独立审读与准确范围](BROWN_HOMOGENIZED_POLE_TENSOR_SMITH_REVIEW_ZH.md)；[本轮综合结论](ACTIVE_PROOF_MAP_ZH.md#9-r30精确局部分母与新矩阵边界)。
