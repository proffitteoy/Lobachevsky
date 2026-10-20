# 同奇偶 Cauchy 滤波器的全局结构与实际误差

> 阅读维护：2026-10-20。来源：[逐字节原件](../notes-filter-analysis.md)。本页保留完整正文，仅规范数学分隔符和迁移链接；证明与历史复核的归属不变。缺附件的链接指向本路线的交付边界，不代表附件已经提供。


日期：2026-10-18。本文接续 `notes-even-band.md` 的偶化体积源。这里保留了滤波和的真实符号，证明首个非零半权矩的精确公式、全部零点在区间内，以及 N=12 全阶合法的相邻奇偶凸混合。没有把旧的同奇偶混合测试数据移到新对象。

## 1. 精确频带与其范数费用

取整数 m>M≥0，令

$$
k_j=m+2j\quad(0\le j\le M),\qquad
\lambda_l=l+\tfrac12\quad(0\le l<M),
$$


$$
a_j=(-1)^m
\frac{\prod_{l=0}^{M-1}(k_j^2-\lambda_l^2)}
{\prod_{i\ne j}(k_j^2-k_i^2)},\qquad
A(u)=\sum_{j=0}^M a_j u^j,
\quad r_{m,M}(y)=\sum_{j=0}^M a_jT_{k_j}(2y-1).
\tag{1}
$$


设 P(z)=∏_{l<M}(z−λ_l²)、Q(z)=∏_{j≤M}(z−k_j²)。部分分式恒等式

$$
(-1)^m\frac{P(z)}{Q(z)}
=\sum_{j=0}^M\frac{a_j}{z-k_j^2}
\tag{2}
$$


给 Σa_j=(−1)^m、Σa_j/(k_j²−λ_l²)=0。因而 r(0)=1、r(1)=(−1)^m，且 r 正交于 arcsine 权下全部次数小于 m 的多项式。

分母的乘积有精确简化

$$
\left|\prod_{i\ne j}(k_j^2-k_i^2)\right|
=4^Mj!(M-j)!\prod_{i\ne j}(m+j+i).
$$


所以有无需渐近的界

$$
\boxed{
\sum_{j=0}^M|a_j|
\le\frac1{M!}\left\{\frac{(m+2M)^2}{2m}\right\}^{M}
\le\left\{\frac{e(1+2\varepsilon)^2}{2\varepsilon}\right\}^{M},
\quad\varepsilon=M/m.
}
\tag{3}
$$


最后一步对 M≥1 使用 M!≥(M/e)^M；M=0 时左端等于 1。式 (3) 明确记录了取绝对值将损失的 M log(m/M) 项。

## 2. 全部半权矩和首个未消项

对整数 h≥0，记

$$
J_{h,k}=\int_0^1\frac{y^hT_k(2y-1)}{\sqrt{1-y}}dy.
$$


余弦积分的 Beta 公式，或从 h=0 的直接积分递推，给

$$
\boxed{
J_{h,k}=(-1)^{k+h+1}\frac{(2h+1)!}
{2^{2h+1}\prod_{l=0}^{h}(k^2-(l+1/2)^2)}.
}
\tag{4}
$$


h=0 时它是 (−1)^{k+1}/[2(k²−1/4)]；h→h+1 的比值为 −(h+1)(2h+3)/[2(k²−(h+3/2)²)]，足以独立验证全式。

由 (2)、(4) 及部分分式分解，r_{m,M} 对两端各 M 个半权矩严格正交：

$$
\int_0^1\frac{y^h r_{m,M}(y)}{\sqrt{1-y}}dy=0,
\quad
\int_0^1\frac{(1-y)^h r_{m,M}(y)}{\sqrt y}dy=0,
\quad 0\le h<M.
\tag{5}
$$


第二个身份由 y↔1−y 和全部频率同奇偶得到。首个未消矩完全可算：

$$
\boxed{
\int_0^1\frac{y^M r_{m,M}(y)}{\sqrt{1-y}}dy
=-\frac{(2M+1)!}
{2^{2M+1}\prod_{j=0}^M((m+2j)^2-(M+1/2)^2)}.
}
\tag{6}
$$


式 (6) 恒为负；另一端的 (1−y)^M/√y 矩是式 (6) 的 (−1)^m 倍。这是实际带符号抵消：式 (6) 中没有式 (3) 的 M log(m/M) 损失。

更一般地，当 M≤h 且 h+1/2<m 时，普通分差的导数形式给

$$
\left|\int_0^1\frac{y^h r_{m,M}(y)}{\sqrt{1-y}}dy\right|
\le\frac{(2h+1)!}{2^{2h+1}}
\binom hM\{m^2-(h+1/2)^2\}^{-h-1}.
\tag{7}
$$


证明要点：约去 P 后，整个矩为 (−1)^{h+1}C_h 乘函数 ∏_{l=M}^{h}(z−λ_l²)^{-1} 在 k_0²,…,k_M² 的 M 阶分差，其中 C_h=(2h+1)!/2^{2h+1}。其 M 阶导数除以 M! 的符号为 (−1)^M，故该范围内矩的符号为 (−1)^{h+M+1}；所有分母大于 m²−(h+1/2)²，完全齐次函数的项数为 binom(h,M)。特别 h=M 时，两个 (−1)^M 因子约去后首矩恒为负，m 的奇偶不会残留在式 (6) 中。

局部源 Taylor 的收敛半径仍须遵守，不能仅凭 (6)、(7) 将终点级数扩展到整个区间；N=12 的一个相关半径为 1/3。

## 3. 滤波多项式 A 的全部零点在 (0,1)

### 定理 1

A 恰有 M 个单零点，全部位于 (0,1)。

**证明。** 对 0<λ<m，

$$
\frac1{k^2-\lambda^2}=\frac1\lambda
\int_0^\infty e^{-kv}\sinh(\lambda v)dv.
$$


代入 (2) 的消去式，并用

$$
\frac{\sinh((l+1/2)v)}{\sinh(v/2)}
=1+2\sum_{j=1}^lT_j(\cosh v)=:\mathcal P_l(\cosh v),
$$


得到

$$
\int_0^\infty e^{-mv}A(e^{-2v})\sinh(v/2)
\,\mathcal P_l(\cosh v)dv=0,\quad l<M.
\tag{8}
$$


\mathcal P_l 的次数为 l、首项系数非零，故 (8) 对任意次数小于 M 的普通多项式 \mathcal P 同样成立。权为严格正；m>M 保证所需积分收敛。

若 A(e^{-2v}) 在 (0,∞) 少于 M 次变号，取在其所有变号点 cosh v_i 为零的多项式 \mathcal P，次数小于 M，则 A(e^{-2v})\mathcal P(cosh v) 在整个区间有固定非零符号，违反 (8)。A 的次数恰为 M，故必须在 (0,1) 有恰 M 个不同变号零点；每个都是单根。证毕。

因此若这些零点为 u_i，便有

$$
A(u)=(-1)^m\prod_{i=1}^M\frac{u-u_i}{1-u_i}.
\tag{9}
$$


这给出真实的全局正交结构，而不是形式上的局部矩消去。

## 4. 实际 r 的全部零点也在原区间内

### 定理 2

r_{m,M}(y) 的 m+2M 个零点全部单纯落在 (0,1)。因而对 y>1，

$$
(-1)^m r_{m,M}(y)>1.
\tag{10}
$$


**证明。** 写 2y−1=(z+z^{-1})/2，令 A^*(w)=w^M A(w^{-1})。则

$$
2z^{m+2M}r_{m,M}(y)
=z^{2m+2M}A(z^2)+A^*(z^2).
\tag{11}
$$


由定理 1，A 的全部零点在单位圆内，且不为零。函数

$$
\Phi(z)=z^{2m+2M}\frac{A(z^2)}{A^*(z^2)}
=z^{2m+2M}\prod_i\frac{z^2-u_i}{1-u_i z^2}
$$


是有限 Blaschke 乘积。在 z=e^{iθ} 上，其辐角导数为

$$
2m+2M+2\sum_i\frac{1-u_i^2}{|e^{2i\theta}-u_i|^2}>0.
$$


故 Φ(z)=−1 恰有 2m+4M 个单根，全部在单位圆上；它们就是 (11) 右侧多项式的全部根。z=±1 均不为根，因 Φ(±1)=1。共轭根两两对应 y=(1+cosθ)/2∈(0,1)，得到 r 的 m+2M 个单根。

r(0)=1、r(1)=(−1)^m。因此若其零点为 ξ_i，则

$$
(-1)^m r(y)=\prod_i\frac{y-\xi_i}{1-\xi_i}>1\quad(y>1).
$$


这证明 (10)。证毕。

## 5. N=12 的新外点修复：相邻奇偶的凸混合

令 P_{m,M}∈Q[y] 为

$$
r_{m,M}=1+\mathcal A_{\rm ev}[P_{m,M}].
$$


对 s>1，偶化积分因子给

$$
\sqrt{s-1}\,P_{m,M}(s)
=\int_1^s\frac{r_{m,M}(y)-1}{2y\sqrt{y-1}}dy.
\tag{12}
$$


定理 2 表明 P_{m,M}(s) 的符号严格为 (−1)^m。N=12 只有 s=4/3 一个约束。令 p=P_{m,M}(4/3)、p'=P_{m+1,M}(4/3)，则它们异号。取

$$
\lambda=\frac{-p'}{p-p'}\in(0,1),\qquad
\widehat r_{m,M}=\lambda r_{m,M}+(1-\lambda)r_{m+1,M}.
\tag{13}
$$


它满足 r(0)=1、全部两端 M 个半权矩消去、全部次数小于 m 的 Chebyshev 正交，以及 P(4/3)=0。两个权重有理且形成凸组合。因此这个新对象对所有 m>M≥0 都合法，且不会在外点修复中再放大式 (3) 的费用。

这是起点 m 与 m+1 的混合。此前算术有限核验的起点 m 与 m+2 混合是另一个对象，其实际分母数值不能直接移到这里。

由 P(4/3)=0，存在 H∈Q[y] 使 1−\widehat r=A_ev[E H]。定义新实际辅助数

$$
\widehat\beta_{m,M}(q)=\int_0^1U_q^{\rm ev}(x)H(x^2)dx\in K.
\tag{14}
$$


没有添加源 Taylor 数字；它们在误差分析中因精确矩消去而自动配对为零。

## 6. 同一凸混合对象的全源正指数界

沿用 `notes-even-band.md` 的双端源展开和 θ 解析延拓。在分析中从 f_q^{ev} 减去两端前 M 个半整数项，得到 F；(5) 保证该减法对 (14) 的精确误差没有任何改变。

存在 N=12 的固定 C,B≥1，使 F 的 θ 表达在固定复邻域有上界 C||q||_1 A^M，且两端奇导数 1,3,…,2M−1 全部消失。对余弦系数分部积分 2M 次，再用 (3) 和凸组合 (13)，得到

$$
\boxed{
|\xi_q-\widehat\beta_{m,M}(q)|
\le C\|q\|_1 B^M\frac{(2M)!}{M!}
\frac{(m+2M+1)^{2M}}{2^M m^{3M}}.
}
\tag{15}
$$


此式对全部实嵌入同时成立；M≥1，m>M。它不使用局部 Taylor 在整个区间收敛这一错误假设。

M=floor(εm)、0<ε<1 时，Stirling 给合法率

$$
\boxed{\gamma_{\rm filt}(\varepsilon)
=\varepsilon\{1-\log(2B\varepsilon(1+2\varepsilon)^2)\}.}
\tag{16}
$$


ε 充分小时它严格为正。这证明全部嵌入收敛；原 regulator 矩阵的极限论证于是给 (14) 在所有充分大 m 上对每个非零有理方向同时非零。这里的最后外点修复定理当前仅对一个外点的情形给出；不把它自动推广到任意多个外点。

## 7. 完整范数仍需实际约消

算术支已证明一个同时清整 (1) 全部权重的整数为

$$
\mathcal C_{m,M}=64^M(2M+1)\binom{m+2M}{2M+1}.
\tag{17}
$$


其对数在 M/m→ε 时为

$$
c(\varepsilon)m+o(m),\quad
c(\varepsilon)=\varepsilon\log64+(1+2\varepsilon)\log(1+2\varepsilon)
-2\varepsilon\log(2\varepsilon).
$$


当 ε→0，c(ε)=2εlog(1/ε)+O(ε)，而当前完整全源估计 (16) 为 εlog(1/ε)+O(ε)。实际上 B≥1、0<ε<1 时，

$$
c(\varepsilon)-\gamma_{\rm filt}(\varepsilon)
=\varepsilon\{\log(32B)-1-\log\varepsilon\}
 +(1+4\varepsilon)\log(1+2\varepsilon)>0.
$$


因此若不证明真实约消，仅原样搬运证书 (17)，当前使用 ℓ¹ 的全源界连这个证书本身都支付不了，更不用说固定外点修复和最终普通矩。这只是一项旧证书与旧 majorant 的比较：本轮后续工作已在单项式基中把 r 本身的清整数改进为 2^{2M−1}·odd((2M+1)binom(m+2M,2M+1))，并在 `notes-signed-kernel.md` 中证明了更强的完整源带符号界。不能用本节排除更新后的对象。

式 (6) 显示的真实抵消已由该配套稿提升到全源。一般 N 的全部外点现又由 `notes-general-filter.md` 的正有理凸修复放在同一个实际辅助数上。完整范数仍须按最新清整和最新解析界重新逐项核算；这里没有把未证的最终抵扣记入预算。

## 8. Cauchy 频带的精确 Gegenbauer–Rodrigues 身份

本节始终取 M≥1、m>M。C_m^M 是标准 Gegenbauer 多项式，归一化为

$$
\sum_{m\ge0}C_m^M(t)z^m=(1-2tz+z^2)^{-M},\qquad
C_m^M(1)=\frac{(2M)_m}{m!}.
$$


令 Q(z)=∏_{j=0}^M(z−(m+2j)²)，并写

$$
B_{m,M}(\theta)=\sum_{j=0}^M
\frac{\cos((m+2j)\theta)}{Q'((m+2j)^2)}.
$$


则有完全精确的多项式身份

$$
\boxed{
B_{m,M}(\theta)=
\frac{(-1)^M m!}{2M(m+2M-1)!}
\sin^{2M}\theta\,C_m^M(\cos\theta).
}
\tag{18}
$$


**证明。** 右侧去掉常数后是 cosθ 的 m+2M 次多项式，奇偶性为 m。对 k<m，其第 k 个余弦系数正比于

$$
\int_{-1}^1(1-t^2)^{M-1/2}C_m^M(t)T_k(t)dt=0
$$


（Gegenbauer 正交性）。所以仅剩频率 m,m+2,…,m+2M。sin^{2M}θ 因子使其在两端消失到 2M 阶，因此这些 M+1 个频率的系数 b_j 满足 ∑_j b_j(m+2j)^{2l}=0，0≤l<M。该 Vandermonde 核是一维，由 1/Q'((m+2j)²) 张成。

C_m^M 的首项是 2^m(M)_m t^m/m!；因此 sin^{2M}θ C_m^M(cosθ) 的最高余弦系数为 (−1)^M(M)_m/(2^{2M−1}m!)。另一方面，

$$
Q'((m+2M)^2)=4^M M!(m+M)_M.
$$


比较最高系数即得 (18) 的常数。M=1 时它专门化为 (T_{m+2}(cosθ)−T_m(cosθ))/(4m+4)，也可直接核对归一化。

定义常系数算子

$$
\mathcal L_M=
\prod_{l=0}^{M-1}\left(-\partial_\theta^2-(l+\tfrac12)^2\right).
$$


由 (1) 的权重定义，

$$
\boxed{
r_{m,M}(\cos^2(\theta/2))=(-1)^m\mathcal L_M B_{m,M}(\theta).
}
\tag{19}
$$


这不是逐项绝对值估计：全部 Cauchy 权重共同成为一个带权正交多项式的微分。

## 9. 对原始全源的两次精确 Rodrigues 转移

记 H_q(θ)=h_q(cos(θ/2))，并取

$$
f_q(\theta)=f_q^{\rm ev}(\cos^2(\theta/2))
=\frac{H_q(\theta)}{2\cos(\theta/2)}.
$$


它在 [0,π] 的一个固定复邻域解析。确实 H_q'=−R_q(cos(θ/2))/2，固定 N 的全部 R_q 极点都与原区间分离。θ=π 时 H_q(π)=0，而 cos(θ/2) 有单零点，故商的奇点可去；用 h_q(x)=R_q(0)x+O(x²) 直接得到 f_q(π)=R_q(0)/2。全部嵌入有共同的解析邻域。

令

$$
\mathscr E_{m,M}(q)
=\int_0^\pi f_q(\theta)r_{m,M}(\cos^2(\theta/2))d\theta.
$$


B_{m,M} 在两端消失到 2M 阶；因此把 (19) 中每个不超过 2M 阶的偶导数全部分部积分，边界项全为零。得到

$$
\boxed{
\mathscr E_{m,M}(q)=
\frac{(-1)^{m+M}m!}{2M(m+2M-1)!}
\int_0^\pi\sin^{2M}\theta\,C_m^M(\cos\theta)
\,\mathcal L_M f_q(\theta)d\theta.
}
\tag{20}
$$


再用精确 Gegenbauer Rodrigues 公式

$$
C_m^M(t)=\frac{(2M)_m}{(M+\tfrac12)_m}
\frac{(-1)^m}{2^m m!}(1-t^2)^{1/2-M}
\frac{d^m}{dt^m}(1-t^2)^{m+M-1/2},
$$


便得第二个全源身份

$$
\boxed{
\mathscr E_{m,M}(q)=
\frac{(-1)^{m+M}}{2^m(2M)!(M+\tfrac12)_m}
\int_{-1}^1(1-t^2)^{m+M-1/2}
\frac{d^m}{dt^m}
\left[\mathcal L_M f_q(\arccos t)\right]dt.
}
\tag{21}
$$


**第二次分部积分的端点合法性。** 任一 θ 解析函数在 t=±1 都有“解析函数加 √(1∓t) 乘解析函数”的展开。因此其 j 阶 t 导数至多为有界解析项加 O((1∓t)^{1/2−j})。第 m−1−j 阶权导数在该端点为 O((1∓t)^{M+1/2+j})。乘积的非解析部分是 O((1∓t)^{M+1})；解析部分同样趋零。全部 m 次分部积分边界项消失。最终被积函数的非解析部分是 O((1∓t)^M)，故绝对可积。这也证明 (21) 没有偷偷使用 t 变量的端点全纯性。

式 (20)、(21) 对全部嵌入分别成立；N=12 的凸混合误差由相邻 m 的这两个精确积分作同一凸组合得到。它们本身尚未给出足以关闭范数的新数值率。

## 10. 精确算子分解，以及仍然存在的原函数项

把 θ 算子视为 y=cos²(θ/2) 上的算子。则

$$
\boxed{
\mathcal L_M F(y)=(-1)^M\sqrt{1-y}\,
D_y^M\left[
y^{M+1/2}(1-y)^{M-1/2}
D_y^M\left(\frac{F(y)}{\sqrt y}\right)
\right].
}
\tag{22}
$$


**证明。** 两边最高阶系数都是 (−1)^M y^M(1−y)^M D_y^{2M}。左边的核由 cos((l+1/2)θ)、sin((l+1/2)θ)，0≤l<M 张成，即

$$
\{\sqrt y\,p(y),\ \sqrt{1-y}\,p(y):\deg p<M\}.
$$


右边显然消去第一组。对第二组，Leibniz 公式表明

$$
y^{M+1/2}(1-y)^{M-1/2}
D_y^M\left[\sqrt{(1-y)/y}\,p(y)\right]
$$


是多项式。其次数至多 M−1：在无穷远展开 √((1−y)/y)p(y)，多项式部分次数小于 M，M 阶导数消去它；余部始于 O(y^{−1})，求导后为 O(y^{−M−1})，再乘前因子 O(y^{2M}) 得 O(y^{M−1})。所以外层 M 阶导数也消去它。这 2M 个核函数线性无关，最高系数相同的两个 2M 阶常微分算子因而相等（其差阶数至多 2M−1，不能有 2M 维解空间）。在 (0,1) 上最高系数非零，故该论证合法。

不过，(22) 不会自动把原源变为有理函数。精确地，

$$
\mathcal L_M\sec(\theta/2)
=\frac{(-1)^M(2M)!}{4^M}\sec^{2M+1}(\theta/2),
$$


由 (−∂²−p²/4)sec^p(θ/2)=−p(p+1)sec^{p+2}(θ/2)/4 逐步得到。因此

$$
\boxed{
\mathcal L_M f_q(\theta)
=\frac{(-1)^M(2M)!}{2\cdot4^M}
H_q(\theta)\sec^{2M+1}(\theta/2)
 +\mathcal R_{M,q}(\theta),
}
\tag{23}
$$


其中 \mathcal R_{M,q} 是 sin(θ/2)、cos(θ/2) 的有理函数，系数为代数数：它仅使用 H_q 的至少一阶导数。第一项的 H_q 仍然存在。

将 (23) 放入 (20)，H_q 项恰好等于

$$
\int_0^\pi f_q(\theta)\,p_{m,M}(\cos^2(\theta/2))d\theta,
\quad
p_{m,M}(y)=
\frac{(-1)^m m!(2M-1)!}{(m+2M-1)!}
(1-y)^M C_m^M(2y-1).
\tag{24}
$$


这里 p_{m,M}(0)=1，但 p_{m,M} 不是常数。原关系 ξ_q=∫f_q dθ=0 只允许把 (24) 中 p_{m,M} 换成 p_{m,M}−1；它不使 (24) 为零。由于 1−p_{m,M}=A_ev[Q] 对某一 Q∈Q[y] 成立，这一步等价于另一个有理积分 −∫R_q(x)Q(x²)dx，通常还带有 R_q 的外部极点。只有对实际 r 的完整 E 整除约束，所有这些外部极点才已被合法消去。不能仅凭 H_q′ 有理或原周期关系就丢弃 (23) 的第一项。

公式 (18)–(24) 因而给出了可继续研究的精确带符号全源结构，同时准确保留了仍需支付的原函数与外部极点。
