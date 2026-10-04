# Stripe 实际内部范数的负二次项：一个近不变 Müntz 子空间足够

2026-10-04。新正向费用输入。全素数格与顶部清分母仍由 stripe 主稿支付。本文既不假定 stripe 是 Hilbert tensor，也不把实条件数当整数 height。

## 1. 定理

令

V_k=span{x^p y^q:0≤p,q≤Mk,p−q≡0 modM}，

dμ_A=(xy)^(A−1)dxdy，A>0固定，T_k=P_(V_k)(xy)|_(V_k)。

定义实际 N12 共轭内部矩阵

K_±=I∓√3 T_k+P_(V_k)(xy)²|_(V_k)。

则存在与 A 无关的常数 c_(1/M)>0，使

`log(detK_+detK_−)≤−c_(1/M) k²+o_(M,A)(k²)`，          (1)

其中

`c_α=−∫₀¹∫₀¹ log[1−(uv)^(2α)+(uv)^(4α)]dω(u)dω(v)`，

`dω(u)=du/[π√(u(1−u))]`，α=1/M。

N12 的实际 M=12 时，本文给完全有理证书

`c_(1/12)>4/25=0.16`。                                (2)

常数的可供探索的数值约0.189607，但本文预算只需严格(2)，不把未作区间认证的高精度小数用进结论。

(1)不是对整个 stripe 谱分布的猜测。它只提取一个 dim≈k² 的近不变子空间的负项，其余维数仅用非正上界处理。因此没有未经证明地把 full-box 的 c_*乘上stripe维数。

## 2. 真实压缩尾项仍仅 O(k)

按主稿已经独审的精确恒等式，

D_def=P_V t²P_V−T_k²=((I−P_V)tP_V)^*((I−P_V)tP_V)≥0，

rankD_def=2k+1，D_def≤I/4。

因此 Q_±(z)=1∓√3z+z² 给

`log(detK_+detK_−)≤tr f(T_k)+(2k+1)log(5/2)`，          (3)

f(z)=log(1−z²+z⁴)≤0 on[0,1]。

(3)保留实际尾项。以下专门证明 tr f(T_k) 的负 quadratic 上界。

## 3. 选择真正的子空间，不把整个 V 假装 tensor

取

U_k=span{x^(Mi)y^(Mj):0≤i,j≤k}⊂V_k，n=k+1。

在 u=x^M、v=y^M 下，参考测度是常数倍的

u^(a−1)v^(a−1)dudv，a=A/M>0，

而 t=xy=(uv)^α，α=1/M。令 P_n 为 degree<n 的单变量 polynomial projection，X为乘u，

C_n=P_n X^α P_n，E_n=P_n X^(2α)P_n，

则 **仅在此子空间上**，

`T_U=C_n⊗C_n`，

`P_U t²P_U−T_U²=E_n⊗E_n−C_n²⊗C_n²`。              (4)

记 d_n=tr(E_n−C_n²)≥0。C_n、E_n都是positive contractions，所以

`tr(P_U t²P_U−T_U²)≤2n d_n`。                       (5)

## 4. Fractional multiplication 的 defect trace 为 o(n)：无需假低rank

设 0<α<1；M=1 的 polynomial 情况更简单。取二项式截断

p_m(u)=Σ_(j=0)^m (−1)^j binom(α,j)(1−u)^j。

由于 j≥1 的各 coefficient 非正，

0≤u^α≤p_m(u)≤1，

||p_m−u^α||∞=p_m(0)=∏_(j=1)^m(1−α/j)≤(m+1)^−α。     (6)

最后一步由log(1−α/j)≤−α/j及H_m≥log(m+1)。

乘 degree-m polynomial 只使 degree<n 空间的最后m维逃逸，因此

rank((I−P_n)p_m(X)P_n)≤m，norm≤1。

余项的Hilbert–Schmidt norm²至多n||p_m−X^α||∞²。由平方三角不等式，

`d_n=||(I−P_n)X^αP_n||HS²`

`≤2m+2n(m+1)^−2α`。                                 (7)

取 m≈n^(1/(1+2α))，得到

`d_n=O_α(n^(1/(1+2α)))=o(n)`。                       (8)

这没有把 fractional defect 的rank说成O(1)或O(logn)；其rank可以全满。被控制的是实际 trace，而不是任何整数分母。

## 5. 子空间与其 stripe 正交补几乎解耦，费用 o(k²)

在 V=U⊕U^⊥ 的正交分解中写

T_k=[[T_U,B*],[B,T_W]]，T_diag=diag(T_U,T_W)。

B的Hilbert–Schmidt平方是乘t从U进入V\U的能量，因此

`||B||HS²≤tr(P_U t²P_U−T_U²)≤2n d_n=o(n²)`。          (9)

这是正交投影包含关系的准确方向；没有从V的rank-O(k) defect错误推出U的fractional defect低rank。

需要一个有限维 trace 引理。若 selfadjoint A与A+E的整个线段谱落在[0,1]，g∈C²([0,1])，则

|tr g(A+E)−tr g(A)−tr(g′(A)E)|
 ≤(1/2)||g″||∞ ||E||HS²。                            (10)

证明可在有单谱时微分trace两次：second derivative为

Σ_(i,j) g′[λ_i,λ_j]|E_ij|²，

其中g′的divided difference绝对值≤||g″||∞；重复特征值由连续性得到。再两次积分即证，不需要g为operator-convex。

这里T_diag为T的block pinching，二者都是positive contractions；整条线段同样如此。E为off-diagonal，故tr(f′(T_diag)E)=0，且||E||HS²=2||B||HS²。f在[0,1]上满足例如||f″||∞≤24。由(9)–(10)，

`tr f(T_k)≤tr f(T_U)+tr f(T_W)+24||B||HS²`

`≤tr f(C_n⊗C_n)+o(n²)`。                              (11)

最后一步只用f≤0，故**无须**知道剩余(M−1)k²维的谱极限。

## 6. 子空间的谱极限：只用连续逼近和固定 Jacobi 递推

令 J_n=P_nXP_n，对固定 a=A/M，shifted-Jacobi recurrence coefficients趋向 diagonal1/2、off-diagonal1/4，差为O_a(j^−2)。因此J_n与constant tridiagonal matrix的trace norm差为O_a(1)，其经验谱趋于arcsine测度ω。此事实也可逐个polynomial moment以trace telescoping直接证明，再用Weierstrass扩到continuous tests。

对 §4 的p_m，有

`P_n p_m(X)P_n−p_m(J_n)`

只支持在最后m行/列：degree<n−m的列在每一步都未出界。故其rank≤m、norm≤2，trace norm≤2m。同时

||C_n−P_n p_m(X)P_n||≤(m+1)^−α。

先固定m令n→∞，再令m→∞，可见C_n的经验谱趋于u↦u^α对ω的pushforward。更明确地，用trace-Lipschitz测试可把每一步误差界成O(ε_m+m/n)。

于是product经验谱给

`n^−2 tr f(C_n⊗C_n)→∫∫ f((uv)^α)dω(u)dω(v)=−c_α`。  (12)

f bounded continuous，因此不需要端点非一致strong asymptotics。结合(3)、(11)、(12)即证(1)。

## 7. 一个足以进入实际预算的完全有理下界

令 m_s=∫u^s dω(u)=Γ(s+1/2)/(√πΓ(s+1))。由于−log(1−z)>z对0<z≤1/4，

`c_α>m_(2α)²−m_(4α)²>0`。                            (13)

对α=1/12，s₁=1/6、s₂=1/3。下列方法不要求把Gamma数值当作认证。

对x>0，Gamma的midpoint log-convexity（积分Cauchy–Schwarz）给

Γ(x+1/2)²≤xΓ(x)²，

x²Γ(x)²≤(x+1/2)Γ(x+1/2)²。

置N₀=32、x_s=N₀+s+1/2、

R_s=∏_(j=0)^(N₀−1)(s+1+j)/(s+1/2+j)，

得到全为正的界

`R_s²/(πx_s)≤m_s²≤R_s²(x_s+1/2)/(πx_s²)`。           (14)

只使用223/71<π<22/7，便有严格有理下界

L₀=R_(1/6)²/[(22/7)x_(1/6)]
 −R_(1/3)²(x_(1/3)+1/2)/[(223/71)x_(1/3)²]

满足

`L₀>4/25`。                                          (15)

伴随checker用Fraction逐项验证(15)，并以Machin arctan交错级数重新认证所用π夹界。因此(2)是纯有理可重放证书，不依赖floating-point近似。

## 8. 真正完整分母的范围

每个N12 source的actual整数 U_i=δ_(A_i)detK_(A_i) 满足

`log Norm U_i≤2logδ_(A_i)−c_(1/12)k²+o(k²)`。

全部δ和顶部row clearer必须继续支付；特别当前顶部项已大于CJ门槛，所以(1)并不宣称赢。它是新stripe家族的实质负arch输入，可和未来的实际joint ideal抵扣合并。它不证明reference numerator primes消失，也不要求或暗示有小height的饱和核基。

## 9. 核验依据与精确检查

固定 Jacobi recurrence normalization与本项目已有证明一致，并核对 [DLMF18.9](https://dlmf.nist.gov/18.9)；其 trace-class Toeplitz比较的自足证明见同包 `norm-bound/CONJUGATE_CHRISTOFFEL_ARCH_GAIN_ZH.md` §4。本文 fractional trace defect、近不变子空间分块及 Gamma夹界均在文内独立证明。

`check_stripe_arch_sector.py` 已PASS：纯Fraction认证(15)与π夹界；小阶 rational fractional moment matrices验证defect恒等式；唯一M4,k1 stripe例逐项验证 offdiag能量≤完整U-defect以及rankD_def=3。它不以样本代替(8)、(11)、(12)的全阶推导。

## 10. 负 arch 项同时给出一个不可省略的整数 height 下限

非零整数 U_A=δ_A detK_A∈O_(Q√3) 的绝对 norm至少1。因此由(1)，

`liminf_(k→∞) logδ_A/k² ≥ c_(1/12)/2 > 2/25`。          (16)

这是真实 finite-place 结论；不是 δ 的所需上界。主稿的 primitive Plücker coordinate `|det(N_A)_X|=δ_A` 进一步说明饱和核的相应 exterior-coordinate height也至少具有该 quadratic 规模。

所以(1)的负arch项不是可和“δ=e^(o(k²))”同时享用的免费收益。它与投影整格费用必须在同一账本中合并；最终仍需控制实际 joint denominator，而非只追求单独的 arch 下降。
