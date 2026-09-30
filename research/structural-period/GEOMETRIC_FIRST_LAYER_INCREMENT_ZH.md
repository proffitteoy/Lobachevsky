# simple-pole 第一份分母：全 M 的确切 n-递推及一个完整单层窗口

本组属于原 H_L^(2n) 正幂族：[第一层增量](GEOMETRIC_FIRST_LAYER_INCREMENT_ZH.md)、[M4端点有限和](GEOMETRIC_FIRST_LAYER_ENDPOINT_ZH.md)。不与另一 primitive W^nS_n 的实率交叉拼成范数证书。

2026-09-30。独立新稿，已通过独立审读，见 [GEOMETRIC_FIRST_LAYER_INCREMENT_REVIEW_ZH.md](GEOMETRIC_FIRST_LAYER_INCREMENT_REVIEW_ZH.md)。最终对象仍是未除 b_n 的同一 A_n 与 a_n(q)；归一化只用于严格恒等式的推导，不隐去其素数因子。

## 0. 结果范围

全 M 的 simple-pole 代数项有一个 period-free 的 n-增量公式，增量是纯多项式面积/弦 Beta 矩。M=4 时它完全化成单个 hypergeometric 和，并给出正密度移动素数窗口中 raw A 的真实赋值−1。

这个首例不解决一般 M 的第一层，也不把有限域残余泛称非零。M4的原单值独立性本来平凡；其用途是验证一条控制完整求和的算术机制。

## 1. 全 M 的精确 n-递推

设 H=Im(z^L)，U=Re(z^L)，T=x²+y²，g=1−T，V=−y∂x+x∂y。则

V(H)=LU，V(U)=−LH，U²+H²=T^L，
V(UH^{2n+1})=L(2n+1)T^LH^{2n}−L(2n+2)H^{2n+2}。

在原三角形归一化积分中，径向两边的H为0，顶点小弧也消失。因

d[−P dT/(2g)]=V(P)dxdy/g，

弦 v∈[0,1] 上 −dT/(2g)=(1−2v)dv/[2v(1−v)]。定义两个完全代数的矩

M_{n,j,a}=s_a^{-1}∫_{T_a}T^jH^{2n}dxdy，0≤j<L，
C_{n,a}=(2s_a)^{-1}∫₀¹ U(v)H(v)^{2n+1}(1−2v)dv/[v(1−v)]。

H在两端至少一阶零，故C的被积式在整体上是多项式；除以s_a后系数在K。所有M也用标准simplex factorial矩精确计算，不含未知period。

令 b_n=binom(2n,n)/4^n，则 b_{n+1}/b_n=(2n+1)/(2n+2)。利用T^L/g=1/g−Σ_{j<L}T^j，得到

**A_{n+1,a}/b_{n+1}−A_{n,a}/b_n
 =−b_n^{-1}[Σ_{j=0}^{L−1}M_{n,j,a}+C_{n,a}/(L(2n+1))]。** (Inc)

A_{0,a}=0，故完整A_n/b_n是这些增量的有限和。关系方向按−Σq_aν_a求和即可，不需要任何period共轭。

## 2. M4：精确 single-sum 而非只作近似

此时L=2、s=1、H=2xy、U=x²−y²。记

I_n=2^{2n}(2n)!²/(4n+2)!。

直接beta矩给

M_{n,0}=I_n，M_{n,1}=(2n+1)I_n/(4n+3)，
C_n=2(2n+1)I_n/(4n+3)。

代入(Inc)并保留所有常数，精确化为

**A_{n,0}/b_n=−Σ_{j=0}^{n−1}D_j，
D_j=16^j(2j)!(j!)²(6j+5)/(4j+3)!。**                 (M4sum)

例如n1给−5/6，与原同一F₁=4x²y²归一化一致。该核对不承担全参数证明。

## 3. 第一份 raw p 分母的完整正密度窗口

取充分大奇p，满足

(p+1)/2≤n≤ceil((3p−3)/4)，p²>4n+2。                  (Window)

所有j<n都小于p。若忽略只会增加valuation的线性分子6j+5，D_j的赋值为

floor(2j/p)−floor((4j+3)/p)。

在(Window)下，唯一达到−2的下标是

j₀=(p−1)/2。

低于j₀时只有0或−1；高于j₀且j<n时，2j含一p、4j+3不足3p，所以同样至少−1。j₀处分子6j₀+5=3p+2是单位，因此这唯一双层不可能被其余项抵消。

Wilson分块精确给

p²D_{j₀}≡(-1)^{(p−1)/2} modp。

又(Window)使n<p、2n≥p+1，所以v_p(b_n)=1。因此完整raw代数数满足

**p A_{n,0}≡−(-1)^{(p−1)/2}(b_n/p) modp，
v_p(A_{n,0})=−1。**                                (Exact1)

这是先合成完整hypergeometric和、再乘回实际b_n得到的 raw 结论；未把归一化的−2误报给原A。

对固定非零整数q，排除p|q后同样v_p(a_n(q))=−1。

## 4. Prime 密度及准确边界

对固定n，(Window)的素数范围为

(4/3)n+O(1)≤p≤2n+O(1)。

PNT给这些实际单层分母的log成本

Σ_{p满足Window}logp=(2/3)n+o(n)。

这补出一段真实第一份分母，不能与第二层误作重复计数：该窗口中央carry使已审raw p^{-2}首层为0，而(Exact1)证明剩下一层。

它不要求任何Wieferich或p-adic L特殊值非零分布。一般M的(Inc)则为有限Beta多和，其完整prime块首项还需证明；不可从这个M4窗口推断全部其它角或关系方向都不相消。

## 5. mod p² lift 尚可能引入什么

对一般M，若直接把Dwork0提升一阶，线性因子z(v)=1+(ζ−1)v的Frobenius缺陷为

[z(v)^p−z^{σ_p}(v^p)]/p
 ≡ L_p(1−ζ)v^p−L_p((1−ζ)v) modp，
L_p(X)=Σ_{j=1}^{p−1}X^j/j。

这是真正出现的finite logarithm项；它们在完整A中是否取消，需要继续合并，不能只因在中间表达式出现就宣称剩余问题必然是Wieferich型。

如果最终首层恰等价于某个Fermat quotient或有限polylog非零，必须单独给出其所需无限素数命题。目前本稿只对第3节给出严格无分布假设的非零机制；其余部分仍保持完整模p²判据，不默认填满single层。
