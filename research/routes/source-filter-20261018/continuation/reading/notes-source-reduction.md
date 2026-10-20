# 全 N 的源重选：精确分布关系、全共轭身份与实际范数接口

> 阅读维护：2026-10-20。来源：[逐字节原件](../notes-source-reduction.md)。本页保留完整正文，仅规范数学分隔符和迁移链接；证明与历史复核的归属不变。缺附件的链接指向本路线的交付边界，不代表附件已经提供。


日期：2026-10-18。这是对本轮 `notes-signed-kernel.md` 源重选的独立核验，继续使用同一目标周期和同一偶化算子；不另开路线。所有比较均针对明确显示的完整清整证书，不把证书高度误作真实最小分母的下界。

## 1. 分布关系的完整证明

使用绝对收敛 Fourier 级数

$$
\Lambda(\theta)=\frac12\sum_{n\ge1}\frac{\sin(2n\theta)}{n^2}.
$$


对任意正整数 d，有限根单位求和给

$$
\sum_{j=0}^{d-1}\Lambda(\theta+j\pi/d)
=\frac1d\Lambda(d\theta).
\tag{R1}
$$


同一级数还给 π 周期性和 Λ(π−θ)=−Λ(θ)。Catalan 常数 G=∑_{j≥0}(−1)^j/(2j+1)² 满足 Λ(π/4)=G/2。

令 L_1=Λ(π/12)、L_5=Λ(5π/12)、L_6=Λ(π/6)。在 (R1) 中先取 d=2、θ=π/12，得到

$$
L_1+\Lambda(7\pi/12)=\tfrac12L_6,
\qquad
\boxed{L_1-L_5=\tfrac12L_6.}
\tag{R2}
$$


再取 d=3、θ=π/12，得到

$$
L_1+L_5+\Lambda(3\pi/4)=\tfrac13\Lambda(\pi/4),
\qquad
\boxed{L_1+L_5=\tfrac23G.}
\tag{R3}
$$


因此原目标线性形式严格等于

$$
\boxed{
\xi_q=4(q_1L_1+q_5L_5)
=\tfrac43(q_1+q_5)G+(q_1-q_5)L_6.
}
\tag{R4}
$$


## 2. 新有理源表示的是完全相同的周期

对有理源 R 定义原积分泛函

$$
\mathcal T(R)=\int_0^1\frac{h_R(x)}{x\sqrt{1-x^2}}dx,
\qquad h_R(x)=\int_0^x\frac{R(t)}{\sqrt{1-t^2}}dt.
$$


对 c=cosφ、0<φ<π，交换积分并作 v=tan(t/2) 换元，得到

$$
\mathcal T\left(\frac1{1-cx}\right)
=-2\int_0^1\frac{\log v}{1-2cv+v^2}dv
=\frac2{\sin\phi}\sum_{n\ge1}\frac{\sin(n\phi)}{n^2}
=\frac4{\sin\phi}\Lambda(\phi/2).
\tag{R5}
$$


中间的级数积分可绝对交换，因为 ∫_0^1(−log v)v^{n−1}dv=1/n² 且 |sin(nφ)|≤1。特别地，

$$
\mathcal T(1)=2G,\qquad
\mathcal T\left(\frac1{1-x/2}\right)=\frac8{\sqrt3}L_6.
$$


故取

$$
\boxed{
R_q^*(x)=C_q+\frac{D_q}{1-x/2},\quad
C_q=\frac23(q_1+q_5),\quad
D_q=\frac{\sqrt3}{8}(q_1-q_5),
}
\tag{R6}
$$


便有 T(R_q^*)=ξ_q。偶化多项式可取

$$
E^*(y)=1-y/4,\qquad \overline E^*(y)=4-y.
$$


新正实源割线的起点为 2/(1/2)²−1=7；旧源正实割线起点为 5/3。

这个变化并未把原周期关系进行 Galois 共轭。我们对实际代数源系数取共轭 σ(√3)=−√3；c=1/2 和 C_q 保持不变、D_q 变号。于是

$$
\mathcal T(\sigma R_q^*)
=\tfrac43(q_1+q_5)G-(q_1-q_5)L_6
=4(q_1L_5+q_5L_1),
\tag{R7}
$$


恰好也是旧实际源的共轭积分。两种源的整个 regulator 矩阵逐项相同：

$$
\begin{pmatrix}
\frac43G+L_6&\frac43G-L_6\\
\frac43G-L_6&\frac43G+L_6
\end{pmatrix},
\qquad
\det=\frac{16}{3}G L_6>0.
\tag{R8}
$$


这里 G>0 来自交错级数；L_6>0 也直接来自 Λ(π/6)=−∫_0^{π/6}log(2sin t)dt，因为该区间内部 2sin t<1。因此新的辅助数只要全嵌入收敛，便仍有充分大阶统一非零性。

## 3. M=0 的新外点归一化有精确整数序列

令 t_m(y)=T_m(2y−1)，Q_m 为

$$
\mathcal A_e[Q_m]=t_m-(-1)^m,
\qquad \mathcal A_e[Q]=yQ-2y(1-y)Q'.
$$


写 S_m(y)=U_{2m}(√y)∈Z[y]。配套算术稿已独立证明

$$
Q_m+Q_{m+1}=\frac{2S_m}{2m+1},\quad
Q_m=2\sum_{j=0}^{m-1}\frac{(-1)^{m-1-j}S_j}{2j+1}.
\tag{R9}
$$


也可直接在外区间令 y=cosh²u，积分 t_m+t_{m+1}，得到一般外点公式

$$
Q_m(s)+Q_{m+1}(s)
=\frac{2\sinh((2m+1)\operatorname{arcosh}\sqrt s)}
{(2m+1)\sqrt{s-1}}
=\frac{2U_{2m}(\sqrt s)}{2m+1}.
\tag{R10}
$$


在新外点 s=4，令 w_m=Q_m(4)、S_m^*=S_m(4)=U_{2m}(2)，则

$$
\boxed{\Delta_m^*=w_m+w_{m+1}=\frac{2S_m^*}{2m+1}.}
\tag{R11}
$$


若 η=7+4√3=(2+√3)²，则

$$
\boxed{
S_m^*=\frac{(2+\sqrt3)^{2m+1}-(2-\sqrt3)^{2m+1}}{2\sqrt3}
\in\mathbb Z_{>0},\qquad
\lim_{m\to\infty}\frac1m\log S_m^*=\log\eta.
}
\tag{R12}
$$


整性既由 U_{2m}∈Z[x] 得到，也可由 S_{m+1}^*=14S_m^*−S_{m-1}^*、S_0^*=1、S_1^*=15 得到。η 是 K 的范数 1 单位，但 S_m^* 是有理整数；不能据此把 S_m^* 的归一化费用当作一个可免费消去的单位。

## 4. 该同一对象的完整基础证书

定义合法的相邻频带

$$
r_m^*=a_mt_m+b_mt_{m+1},\quad
a_m=\frac{(-1)^mw_{m+1}}{\Delta_m^*},\quad
b_m=-\frac{(-1)^mw_m}{\Delta_m^*}.
$$


由 (R9) 可把逆像写成

$$
\boxed{
P_m^*:=\mathcal A_e^{-1}(1-r_m^*)
=(-1)^m\left\{\frac{w_m}{S_m^*}S_m(y)-Q_m(y)\right\}.
}
\tag{R13}
$$


它在 y=4 取零，故被 primitive 多项式 4−y 整除。

令 O_m=lcm(1,3,…,2m−1)。由 (R9)，O_mQ_m∈Z[y] 且 O_mw_m∈Z。因此

$$
S_m^*O_m P_m^*,\quad S_m^*O_m r_m^*,\quad
S_m^*O_m\frac{P_m^*}{4-y}\in\mathbb Z[y].
\tag{R14}
$$


最后一个整性只使用 Gauss 引理，不添加第二个 odd LCM。

取 H_m^*=P_m^*/(4−y)，同一实际辅助数为

$$
\beta_m^*(q)=\int_0^1(4-x^2)R_q^*(x)H_m^*(x^2)dx.
\tag{R15}
$$


注意

$$
(4-x^2)R_q^*(x)
=C_q(4-x^2)+D_q(4+2x),
$$


其全部系数由固定整数 12 清整，对所有整数方向 q 同时有效。H_m^* 次数至多 m−1，所以普通积分分母只到 2m+1。一个完整基础清整证书因此是

$$
\boxed{A_m^*=12S_m^*O_mL_{2m+1},\qquad
L_k=\operatorname{lcm}(1,2,\ldots,k).}
\tag{R16}
$$


这个公式同时保留归一化新素数和最终普通矩费用；没有把 (R11) 的实数大小单独拿来代表完整分母。

## 5. 与旧证书的准确比较

旧 s=4/3 对象的完整基础证书是

$$
A_m^{\rm old}=D_mO_mL_{2m},\qquad D_m=3^{2m+1}-1.
$$


其归一化整数 D_m 的增长率为 2log3。新对象 S_m^* 的增长率为 logη。由于 L_{2m+1}/L_{2m} 介于 1 与 2m+1 之间，两套显示证书满足精确的指数比较

$$
\boxed{
\lim_{m\to\infty}\frac1m\log\frac{A_m^*}{A_m^{\rm old}}
=\log(7+4\sqrt3)-2\log3
\approx0.436691216>0.
}
\tag{R17}
$$


不需要质数定理即可得到这个差值。若直接把 scalar 证书用于二次数域整数范数，则新增的范数成本率为上述差值的两倍。

所以，**移动源割线确实改善了可用的解析几何，但本节这套同一 M=0 归一化证书的算术成本反而增加。** 新源并没有仅靠割线从 5/3 移到 7 就赢得整数范数。

同时，(R17) 不是实际最小分母或真实分母理想的下界。若想证明新的实际对象优于旧对象，可以通过真正的共同因子或理想抵扣来改进 (R16)，或者给出足够强的新全源解析收益；这些都必须在相同辅助数上证明。这里未证明任何指数级归一化退款。

## 6. 原关系没有自动删除新源的端点奇性

新源满足

$$
R_q^*(1)=\frac23(q_1+q_5)+\frac{\sqrt3}{4}(q_1-q_5)\ne0
\quad(q\in\mathbb Q^2\setminus\{0\}).
$$


因而其 θ 源 g_q(θ)=h_{R_q^*}(cos(θ/2))/(2cos(θ/2)) 有

$$
g_q'(0)=-R_q^*(1)/4\ne0.
$$


这说明割线远移并没有自动使原源成为两端偶的解析函数；移动滤波器的实际端点消去机制仍然必需。原关系 ξ_q=0 对 (R4) 施加一项积分约束，不能无证明地把这个代数端点系数或新源正割线密度置零。

## 7. 对全部实参数成立的源分布身份

### 引理 1（逐个实嵌入均合法的源重选）

对每个 −1<c<1，记 T_c=T((1−cx)⁻¹)。当 c≠0 时，

$$
\boxed{T_c=cT_{2c^2-1}+T_{-c}.}
\tag{R18}
$$


当 c=0 时，将右侧第一项直接删除，所得身份仍成立。这里删除的是零系数项；不定义端点参数 −1 上的 0·T_{−1}。

**证明。** 令 φ=arccos c∈(0,π)、s=sinφ>0。由 (R1) 的二倍分布关系和反射，

$$
\Lambda(\phi/2)=\tfrac12\Lambda(\phi)
 +\Lambda((\pi-\phi)/2).
\tag{R19}
$$


当 c>0 时，φ<π/2，arccos(2c²−1)=2φ，故 (R5) 给

$$
cT_{2c^2-1}=\frac{2\Lambda(\phi)}{s}.
$$


当 c<0 时，φ>π/2，arccos(2c²−1)=2π−2φ；此时
Λ(π−φ)=−Λφ、sin(2π−2φ)=−2sc，所以仍有完全相同的公式。
另一方面 T_{−c}=4Λ((π−φ)/2)/s。用 (R19) 相加即得 (R18)。c=0 的删项版本是 T_0=T_0。证毕。

引理的关键是其参数范围包含负 c。一个指定实嵌入下的正参数，在别的实嵌入下可以变负；(R18) 仍适用，因而不需要对原周期关系施加 Galois 作用。

## 8. 一般 N 的有限源重选与共同有理外点多项式

固定 N≥3，令 K=Q(cos(2π/N))、s_N=sin(2π/N)>0，并沿用原实际源

$$
c_a=\cos(2\pi a/N),\qquad
U_a=\frac{\sin(2\pi a/N)}{s_N}\in K,
$$


$$
R_q(x)=\frac12\sum_{a\in I_N}\frac{q_aU_a}{1-c_ax},
\qquad
\xi_q=\mathcal T(R_q)
=\frac2{s_N}\sum_{a\in I_N}q_a\Lambda(\pi a/N).
\tag{R20}
$$


对于 θ=πa/N≥π/6，不改写该分式，此时指定参数 c_a≤1/2。
对于 θ<π/6，取最小的 k≥1，使

$$
\theta_k=2^k\theta\ge\pi/6.
$$


则 θ_k<π/3；对 0≤j<k，有 θ_j=2^jθ<π/6。置

$$
c_j=\cos(2\theta_j),\qquad c_{j+1}=2c_j^2-1,
\qquad p_j=\prod_{i=0}^{j-1}c_i,\quad p_0=1.
$$


重复应用 (R18)，给出一个明确的有理源

$$
\boxed{
\widetilde R_{c_a}(x)
=\sum_{j=0}^{k-1}\frac{p_j}{1+c_jx}
 +\frac{p_k}{1-c_kx},\qquad
\mathcal T(\widetilde R_{c_a})=T_{c_a}.
}
\tag{R21}
$$


若 k=0，将右侧解释为原分式。终端 c_k=0 的分式就是常数 p_k。
定义

$$
R_q^*(x)=\frac12\sum_{a\in I_N}q_aU_a\widetilde R_{c_a}(x)\in K(x).
\tag{R22}
$$


全部数据仅依赖 N，与滤波器阶数无关。对于指定嵌入，每个新增补角参数 −c_j<−1/2，终端参数 c_k∈(−1/2,1/2]；未经改写的参数也≤1/2。因此，**指定嵌入下全部实际正参数都≤1/2，全部正 Laplace 割线都从 7 或更远处开始。** 这里正割线起点仍为 2/c²−1。

现在核对全部实嵌入。K 是全实 Galois 数域；每个 σ(c_j) 仍由余弦的倍角递推得到，位于 [−1,1]。一个非零 c_j 的共轭不能等于 0 或 ±1：否则 c_j 的不可约最小多项式含有有理根，从而 c_j 本身就是该有理数。上述实际角度已经排除了 ±1；c_j=0 的项已经单独作为常数处理。所以每个非零参数的全部共轭都严格属于 (−1,1)\{0}。对 σ 后的每一步使用 (R18)，得到

$$
\boxed{\mathcal T(\sigma R_q^*)=\mathcal T(\sigma R_q)
\quad\text{对全部 }\sigma:K\hookrightarrow\mathbb R.}
\tag{R23}
$$


这是一组分别证明的真实积分身份；它没有使用未证的“周期有理关系可取 Galois 共轭”。

为使外点修复对所有方向和嵌入同时合法，取所有基方向重选源出现的非零参数，以及它们的全部 K 共轭，得到有限集合 $\mathcal D_N$。将平方后的重复取值去掉，定义

$$
\boxed{
E_N^*(y)=\prod_{u\in\{d^2:d\in\mathcal D_N\}}(1-uy)\in\mathbb Q[y].
}
\tag{R24}
$$


其有理性来自集合的 Galois 稳定性；全部根互异且严格大于 1。若没有非零参数，取 E_N^*=1。该多项式与 q 无关，且

$$
U_q^*(x):=E_N^*(x^2)R_q^*(x)\in K[x].
\tag{R25}
$$


不能只保留指定嵌入下的正参数来定义 (R24)：负参数和其他嵌入的参数也必须进入相同的分母清除与外点修复。指定正割线从 7 开始，不意味着 (R24) 的全部根都≥4。

## 9. 同一实际辅助数上的全 N 指定嵌入理想解析率

### 定理 2（有限源重选、正凸修复和全共轭收敛）

固定 N。令 h=deg E_N^*，按 `notes-general-filter.md` 的定义对 (R24) 的外点计算 D_N、Δ_N；当 h≥2 时，固定整数 κ_N>4hD_N/Δ_N。

存在 ε_N∈(0,1/10]，具有如下性质。固定 0<ε≤ε_N，令 n 趋于充分大的偶整数，M=⌊εn⌋。h≥2 时取

$$
L_n=2\left\lceil\frac{\kappa_N M}{2}\right\rceil+1,
\qquad m_j=n+jL_n\quad(0\le j\le h).
\tag{R26}
$$


h=1 时取 m_0=n、m_1=n+1；h=0 时只取 m_0=n。存在正有理凸权重 λ_{n,j}，使

$$
\widehat r_{n,M}=\sum_j\lambda_{n,j}r_{m_j,M},
\quad \sum_j\lambda_{n,j}=1,
\quad
1-\widehat r_{n,M}=\mathcal A_{\rm ev}[E_N^*H_{n,M}],
\quad H_{n,M}\in\mathbb Q[y].
\tag{R27}
$$


其中 m_j≥n、m_{max}=n+O_N(M)，最高频率为 n+O_N(M)。定义**同一个实际代数辅助数**

$$
\boxed{
\beta_{n,M}^*(q)=\int_0^1U_q^*(x)H_{n,M}(x^2)dx\in K.
}
\tag{R28}
$$


它在指定嵌入满足

$$
\boxed{
\limsup_{\substack{n\to\infty\\n\in2\mathbb N}}
\frac1n\log|\xi_q-\beta_{n,\lfloor\varepsilon n\rfloor}^*(q)|
\le-\gamma_{\rm const}(\varepsilon),
}
\tag{R29}
$$


$$
\gamma_{\rm const}(\varepsilon)
=2\varepsilon(1-\log\varepsilon)
 +\int_0^\varepsilon\log\{(1+2t)^2-\varepsilon^2\}\,dt>0.
\tag{R30}
$$


对每个其他实嵌入也存在正率 δ_{N,σ}(ε)，使

$$
\left|\mathcal T(\sigma R_q)-\sigma\beta_{n,M}^*(q)\right|
\le \|q\|_1\exp\{-\delta_{N,\sigma}(\varepsilon)n+o_N(n)\}.
\tag{R31}
$$


所以整个辅助数嵌入矩阵趋于原可逆 regulator 矩阵，且对全部充分大的偶 n，映射 q↦β_{n,M}^*(q) 同时对所有非零有理方向非零。

**证明。** (R27) 是配套稿一般外点正凸定理及其推论 3，应用于新的共同多项式 E_N^*。其最高频界和有理性均保留。原积分的精确分部积分身份给

$$
\mathcal T(\sigma R_q)-\sigma\beta_{n,M}^*(q)
=\int_0^1\frac{h_{\sigma R_q^*}(\sqrt y)}{2\sqrt y}
\widehat r_{n,M}(y)\frac{dy}{\sqrt{y(1-y)}}.
\tag{R32}
$$


这里用了 (R23)，而 H_{n,M} 和全部凸权重均为有理数。

指定嵌入下使用 `notes-signed-kernel.md` 的完整源定理 (S56)，取 b_*=9/5、B=4、s_0=7。由于 M/m_j≤M/n≤1/10，全部滤波器根界给 b_{m_j,M}≤9/5。精确质量

$$
\mathcal M_{m,M}=
\frac{(2M+1)!}{2^{M+1}
\prod_{j=0}^M\{(m+2j)^2-(M+\tfrac12)^2\}}
$$


对 m 单调递减，故全部质量≤$\mathcal M_{n,M}$。负割线主体为
$O_N(\|q\|_1\mathcal M_{n,M}2^{-M}/\sqrt{M+1})$，
其准确指数率是 (R30)。正割线主体至多
$O_N(\|q\|_1\mathcal M_{n,M}(26/5)^{-M})$，率更大。

还必须控制完整正割线的无穷尾部。由权重的精确上界

$$
\sum_j|a_{m,M,j}|\le
\frac1{M!}\left\{\frac{(m+2M)^2}{2m}\right\}^M,
\tag{R33}
$$


以及 m_{max}=n+O_N(M)，其对数除以 n 为 O_N(εlog(1/ε))，当 ε→0 时趋于零。(S56) 中尾部指数率因此趋于 arcosh4>0，而 (R30) 趋于零。缩小 ε_N 后，全部尾部的衰减率严格大于 (R30)。所有凸权重为正且和为 1，所以 (R29) 对同一实际修复源成立。没有将未修复滤波器的估计冒充最终辅助数的估计。

对其他嵌入，实际正参数仍严格小于 1，故若正割线存在，其统一最小起点 s_{0,σ} 仍严格大于 1。选固定

$$
1<b_\sigma<B_\sigma<s_{0,\sigma}.
$$


进一步缩小 ε_N，可使全部 b_{m_j,M}≤b_σ；此时 (S56) 可逐个嵌入使用。设 a_σ=s_{0,σ}−b_σ>0，则正割线主体的率为至少

$$
\gamma_{\rm const}(\varepsilon)
 +\varepsilon\log(a_\sigma/2),
$$


其首项仍是 2εlog(1/ε)，故充分小 ε 时为正。其尾部率趋于 arcosh B_σ>0。负割线主体已经具有率 (R30)。若没有正割线，直接删除正割线项。嵌入数有限，故可用一个 ε_N 使所有嵌入同时具有正率，得到 (R31)。

最后，(R23) 使极限矩阵逐项等于原源的 regulator 矩阵；配套的一般 N regulator 可逆性定理因而原样适用。行列式的连续性给全部充分大阶的统一可逆性，从而给出同时非零性。证明中从未推断 ξ_q=0 会导致其他真实周期坐标为零。证毕。

这里 ε_N 的缩小包括新 E_N^* 的 h、κ_N 和全部其他实嵌入的割线几何；没有声称一般 N 可以统一使用整个 0<ε≤1/10 区间。指定嵌入的率函数 (R30) 本身不带这些常数，是因为同一个 M 在全部 m_j≥n 的正凸组合中保持不变。

## 10. 这个全 N 定理尚需支付的准确范数成本

定理 2 无条件完成了指定嵌入的完整源指数衰减、全部实嵌入收敛、实际辅助数的代数性与充分大阶同时非零性。若假设一个非零有理关系 ξ_q=0，便得到

$$
0<|\beta_{n,M}^*(q)|
\le\exp\{-\gamma_{\rm const}(\varepsilon)n+o_N(n)\},
\qquad
|\sigma\beta_{n,M}^*(q)|=O_{N,q}(1)
$$


对 σ≠id 成立。

令 d(β) 为真实分母理想。要从这里得到整数范数矛盾，仍须在同一个无限子列上证明

$$
\boxed{
\log N_{K/\mathbb Q}\mathfrak d(\beta_{n,M}^*(q))
\le\{\gamma_{\rm const}(\varepsilon)-\eta\}n
\quad\text{某个 }\eta>0.
}
\tag{R34}
$$


若改用有理整数 scalar A_n 使 A_nβ 整，则充分条件是 [K:Q]log A_n<(γ_const−η)n。不能丢掉这个数域次数。

所有重选参数与共同 E_N^* 都必须留在 (R34) 的实际对象内：外点数 h、新的间距 hκ_N、全部有理凸权重的 Cramer 行列式新素数、逆算子的分母以及最终普通积分矩都须计入。现有指数级清整定理只给 exp(O_N(n))，尚未给出小于 (R30) 的完整系数。§5 甚至展示了 N=12 的 M=0 源重选可使一套完整显示证书更贵。

因此 (R18)–(R34) 是一项严格的全 N 组合定理及其单一具体收尾命题；它没有把该收尾命题当作已证明，也没有声称 Milnor 猜想 B 已经由本稿解决。
