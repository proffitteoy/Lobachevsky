# 一般 N 的 Cauchy 滤波器：多个外点的正凸修复与完整源指数逼近

> 阅读维护：2026-10-20。来源：[逐字节原件](../notes-general-filter.md)。本页保留完整正文，仅规范数学分隔符和迁移链接；证明与历史复核的归属不变。缺附件的链接指向本路线的交付边界，不代表附件已经提供。


日期：2026-10-18。本文接续 `notes-filter-analysis.md` 的全部根分布定理和 `notes-signed-kernel.md` 的完整源有符号估计。它补齐多个外点同时修复的分析桥梁：通过拉开有限个频带的起点，得到正有理凸组合，精确满足一般 N 的全部偶化余式约束；§7 将最高频收窄至 n+O_N(M)。证明不依赖数值实验，也不假设相邻滤波器具有尚未证明的交错性。

本定理仍需对同一个实际辅助数证明足够好的完整分母界，才可关闭整数范数。它建立的是一般 N 的无条件辅助构造、全嵌入指数逼近和充分大阶非零性。

## 1. 固定数据和已有的单频带定理

固定 N≥3，使用 `notes-even-band.md` 的记号：

$$
E(y)=\prod_{u\in\mathcal C_N}(1-uy)\in\mathbb Q[y],\qquad
\mathcal C_N=\{c_a^2:c_a\ne0\},\quad h=\deg E,
$$


其中集合自动去重。若 h≥1，将 E 的不同实根排序为 1<s_1<⋯<s_h，并令

$$
z_i=2s_i-1+2\sqrt{s_i(s_i-1)}>1.
$$


对整数 m>M≥1，取 Cauchy 滤波器

$$
r_{m,M}(y)=\sum_{j=0}^M a_{m,M,j}T_{m+2j}(2y-1),
$$


$$
a_{m,M,j}=(-1)^m
\frac{\prod_{\ell=0}^{M-1}((m+2j)^2-(\ell+\tfrac12)^2)}
{\prod_{i\ne j}((m+2j)^2-(m+2i)^2)}.
\tag{G1}
$$


以下三个事实已在配套稿中完整证明：

1. r_{m,M}(0)=1；对 arcsine 权正交于全部次数小于 m 的多项式，并精确消去两端各 M 个半权多项式矩。
2. A_{m,M}(u)=∑_j a_{m,M,j}u^j 的 M 个根 u_\ell 全部单纯位于 (0,1)，且

$$
(-1)^m A_{m,M}(u)=
\prod_{\ell=1}^M\frac{u-u_\ell}{1-u_\ell}.
\tag{G2}
$$


3. r_{m,M} 的 d=m+2M 个根全部单纯位于 (0,1)。故

$$
\widetilde r_{m,M}(s):=(-1)^m r_{m,M}(s)>1\quad(s>1).
\tag{G3}
$$


唯一多项式 P_{m,M}∈Q[y] 定义为

$$
r_{m,M}=1+\mathcal A_{\rm ev}[P_{m,M}],
\qquad \mathcal A_{\rm ev}[P]=yP-2y(1-y)P'.
\tag{G4}
$$


积分因子给出

$$
\sqrt{s-1}P_{m,M}(s)
=\int_1^s\frac{r_{m,M}(y)-1}{2y\sqrt{y-1}}dy.
\tag{G5}
$$


所以 P_{m,M}(s) 的符号严格为 (−1)^m。

## 2. 外点增长的统一两侧界

定义正数

$$
C_{m,M}=\prod_{\ell=1}^M(1-u_\ell)^{-1}.
$$


### 引理 1

对每个固定 s>1，记 z=2s−1+2√(s(s−1))。对全部 m>M≥1，

$$
\widetilde r_{m,M}(s)=
\frac{C_{m,M}}2 z^{m+2M}
\prod_{\ell=1}^M(1-u_\ell z^{-2})(1+\rho_{m,M}(s)),
\quad |\rho_{m,M}(s)|\le z^{-2m}.
\tag{G6}
$$


令 b_{m,M}(s)=(−1)^mP_{m,M}(s)>0。对所有充分大 m（阈值仅依赖 s），

$$
\frac{\widetilde r_{m,M}(s)}{8e s(m+2M)}
\le b_{m,M}(s)\le2\widetilde r_{m,M}(s).
\tag{G7}
$$


这里“充分大”对所有 1≤M<m 同时有效。

**证明。** 使用 T_k((z+z^{-1})/2)=(z^k+z^{-k})/2 和 (G2)。第二项与第一项的绝对值之比为

$$
z^{-2m}\prod_{\ell=1}^M
\frac{|z^{-2}-u_\ell|}{z^2-u_\ell}\le z^{-2m},
$$


因为 z²−u>|z^{−2}−u| 对 0<u<1、z>1 成立。这证明 (G6)。

对 (G7)，由 r 的根 ξ_\ell∈(0,1)，

$$
\widetilde r_{m,M}(y)
=\prod_{\ell=1}^{d}\frac{y-\xi_\ell}{1-\xi_\ell},\quad
\widetilde r_{m,M}(s)\ge s^d,
\quad
\frac{d}{dy}\log\widetilde r_{m,M}(y)
\le\frac{d}{y-1},
\qquad d=m+2M.
$$


在 (G5) 中乘 (−1)^m，被积函数分子变为 \widetilde r(y)−(−1)^m。单调性和
∫_1^s(2y√(y−1))^{-1}dy=arctan√(s−1)≤√(s−1) 给上界。

对下界，限制到 y∈[s−(s−1)/(2d),s]。在这个区间，
\widetilde r(y)≥e^{-1}\widetilde r(s)。当 s^m≥2e 时，
\widetilde r(y)−(−1)^m≥\widetilde r(s)/(2e)。
再使用 (2y√(y−1))^{-1}≥(2s√(s−1))^{-1}，积分区间长度为 (s−1)/(2d)，便得 (G7)。

特别地，若 m=O_N(n)、M=O_N(n)，可写

$$
\log b_{m,M}(s_i)=
\log C_{m,M}+(m+2M)\log z_i+\delta_{m,M,i}+O_N(\log n),
$$


$$
-M D_N\le\delta_{m,M,i}\le0,\qquad
D_N=\max_i\{-\log(1-z_i^{-2})\}>0.
\tag{G8}
$$


这一步只用全部根在原区间内；不需要随 m 移动的根分布极限。

## 3. 拉开的 h+1 个频带具有正余子式

先设 h≥2，定义

$$
\Delta_N=\min_{1\le i<h}\log(z_{i+1}/z_i)>0,
\qquad
0<\varepsilon<\min\{1/2,\Delta_N/(4hD_N)\}.
\tag{G9}
$$


取 n 为趋于无穷的偶整数，M=⌊εn⌋，并定义交替奇偶的起点

$$
m_j=(j+1)n+j,\qquad 0\le j\le h.
\tag{G10}
$$


考虑 h×(h+1) 的正实矩阵

$$
\mathcal B_{ij}=(-1)^{m_j}P_{m_j,M}(s_i)
=b_{m_j,M}(s_i)>0.
\tag{G11}
$$


### 引理 2

所有充分大偶 n 上，\mathcal B 的每个 h×h 最大子式（行列保持递增顺序）均严格为正。

**证明。** 从任意所选 h 列中提出对应 C_{m_j,M}，再从第 i 行提出 z_i^{2M}。由 (G8)，该子式任一排列项的主指数为

$$
\sum_{i=1}^h m_{j_{\pi(i)}}\log z_i,
$$


每项对这个主指数的修正落在 [−hMD_N−O_N(log n), O_N(log n)]。重排不等式表明恒等排列唯一最大。更具体地，把一个非恒等排列中的相邻逆序交换，每次主指数至少增加

$$
(n+1)\Delta_N,
$$


因为所选起点之间的差至少为 n+1，邻接 log z_i 的差至少为 Δ_N。因此任何非恒等排列项与对角项的比值至多

$$
\exp\{-n\Delta_N+hMD_N+O_N(\log n)\}
\le\exp\{-\tfrac12n\Delta_N\}
$$


对所有充分大 n 成立。固定有限个非恒等排列的绝对值之和严格小于正对角项，故整个行列式为正。共有 h+1 个最大子式，可同时选择阈值。

## 4. 一般 N 的正有理凸修复

### 定理 1

对每个固定 N，存在 ε_N>0，使任取 0<ε<ε_N，在所有充分大偶 n 上，可以在 (G10) 的 h+1 个实际滤波器之间选出唯一的正有理凸权重

$$
\lambda_{n,j}\in\mathbb Q_{>0},\qquad
\sum_{j=0}^h\lambda_{n,j}=1,
$$


使

$$
\widehat r_{n,M}(y)
=\sum_{j=0}^h\lambda_{n,j}r_{m_j,M}(y)
$$


满足全部偶化余式约束

$$
1-\widehat r_{n,M}=\mathcal A_{\rm ev}[E H_{n,M}],
\qquad H_{n,M}\in\mathbb Q[y].
\tag{G12}
$$


它仍对全部次数小于 n 的普通多项式满足 arcsine 正交，并精确消去两端各 M 个半权多项式矩。

**证明。** 对 h≥2，令 D_j>0 为 \mathcal B 删除第 j 列所得的最大子式，取

$$
\lambda_{n,j}=\frac{D_j}{\sum_{\ell=0}^hD_\ell}.
\tag{G13}
$$


余子式身份给 ∑_j(−1)^j D_j\mathcal B_{ij}=0。由于 n 偶而 m_j≡j mod 2，故 ∑_j λ_{n,j}P_{m_j,M}(s_i)=0，对每个外点 s_i 成立。E 无重根，所以它整除 ∑_j λ_jP_{m_j,M}；取 H 为这个商的负值得到 (G12)。

虽然 (G13) 暂时用实根写出，但权重实际上有理。把“在 h 个不同根取零”换成“除以有理 E 的 h 个余式系数均为零”，再加 ∑λ_j=1，是一个有理系数的 h+1 阶线性系统。引理 2 给秩 h，且正零向量的坐标和不为零，因此该有理系统有唯一解。

h=1 时，无需引理 2：两个起点 m_0=n、m_1=2n+1 的外点 P 值异号，直接用正凸组合修复，唯一性和有理性同上。h=0 时，E=1，无外点约束，直接取唯一的 r_{n,M} 即可。最后所有正交条件对 r 线性，每个起点都至少为 n，因此被凸组合保留。

## 5. 同一实际辅助数的全嵌入正指数逼近

定义

$$
\beta_{n,M}(q)=
\int_0^1U_q^{\rm ev}(x)H_{n,M}(x^2)dx\in K.
\tag{G14}
$$


由原周期精确配对身份，

$$
\xi_q-\beta_{n,M}(q)=
\int_0^1 f_q^{\rm ev}(y)\widehat r_{n,M}(y)
\frac{dy}{\sqrt{y(1-y)}}.
\tag{G15}
$$


### 定理 2

令 C_N,B_N,η_N 是 `notes-signed-kernel.md` 的全源常数，m_h=(h+1)n+h。缩小 ε_N 使 ε_N<1/2。对任意固定 0<ε<ε_N 及所有充分大偶 n，

$$
\boxed{
|\xi_q-\beta_{n,M}(q)|\le C_N\|q\|_1\left[
B_N^M\frac{(2M+1)!}
{2^{M+1}\prod_{\ell=0}^M((n+2\ell)^2-(M+\tfrac12)^2)}
 +\frac{e^{-\eta_N n}}{M!}
\left(\frac{(m_h+2M)^2}{2m_h}\right)^M
\right].
}
\tag{G16}
$$


此式对全部实嵌入同时有效。

**证明。** 每个单频带使用全源定理 (S13)。主项分母的每个因子随起点增加而增加，所以统一由起点 n 的主项控制。由于 M≤n/2，函数 x↦(x+2M)²/(2x) 在 x≥n 上递增，故全部尾项的系数统一由最大起点 m_h 控制；其指数 e^{−η_Nm_j}≤e^{−η_Nn}。最后使用 (G13) 的正凸性。整个证明没有对外点权重添加任何指数放大，也没有改变实际辅助数。

令 H=h+1，并定义

$$
\ell_H(\varepsilon)=
\varepsilon\left[1-\log(2\varepsilon)
+2\log(H+2\varepsilon)-\log H\right],
$$


$$
\gamma_{\rm signed}(\varepsilon)=
2\varepsilon\{1-\log(2\varepsilon)\}
+\varepsilon\log2-\varepsilon\log B_N
+\int_0^\varepsilon\log\{(1+2t)^2-\varepsilon^2\}dt.
$$


则

$$
\limsup_{n\to\infty,\ n\in2\mathbb N}
\frac1n\log|\xi_q-\beta_{n,M}(q)|
\le-\min\{\gamma_{\rm signed}(\varepsilon),
\eta_N-\ell_H(\varepsilon)\}.
\tag{G17}
$$


对所有充分小的正 ε，右侧是一个严格负常数；首个率的展开为

$$
\gamma_{\rm signed}(\varepsilon)
=2\varepsilon\log(1/\varepsilon)
 +\{2-\log(2B_N)\}\varepsilon+O_N(\varepsilon^2).
$$


## 6. 非零性、完整算术接口及准确的证明范围

(G16) 对全部实嵌入一致，且 H_{n,M} 为有理多项式。因此 q↦β_{n,M}(q) 的全嵌入矩阵趋于原周期的可逆 regulator 矩阵。固定 ε 后，存在 n_0(N,ε)，使每个充分大偶 n 上这个 Q 线性映射都是 Q^{I_N}→K 的同构。于是全部非零有理方向在同一个充分大阶范围内都满足 β_{n,M}(q)≠0。

这是原周期关系与代数非零性的合法接口；没有对单个实周期关系进行 Galois 共轭。

完整清整仍可在指数级完成：每个滤波器的频率和次数为 O_N(n)，其全部有理系数有指数级高度；A_ev 的逐项逆所需奇整数最小公倍数、固定 E 的多项式除法、以及固定 h+1 阶有理系统的 Cramer 行列式都只有 exp(O_N(n)) 高度和清分母费用。对 (G14) 的普通多项式矩再加入线性阶的最小公倍数即可。所有 Cramer 行列式的新素数必须完整保留。

但是，§§3–5 的初始构造最高频约为 (h+1)n，完整外点修复与原数域范数的实际费用尚未被 (G17) 的正率支付。§7 会进一步减少该次数，但不会自动消去这些费用。若 ξ_q=0，则 (G16) 确实使指定嵌入的 β_{n,M}(q) 指数小，其他嵌入有界、辅助数非零；最后仍须证明同一个无限子列上的真实分母理想范数增长严格小于 (G17) 的保证衰减率，或建立更强的联合估计。本文不把 exp(O_N(n)) 的存在性误当作这个严格数值不等式。

因此本文补齐的具体桥梁是：**对每个固定 N，Cauchy 双端消矩、全部外点修复、全源带符号指数收益与全 regulator 非零性可以放在同一个实际代数辅助数上，无需未证的关系传播假设。** 剩余需要突破的是这个明确对象的完整算术—解析预算。

## 7. 收窄到 n+O_N(M) 的实际频带

以上采用间距约 n，仅为使主定理的重排比较直观。相同证明给出更经济的实际构造。

### 推论 3（与消去阶数成比例的起点间距）

设 h≥2，固定任意正整数

$$
\kappa_N>4hD_N/\Delta_N.
$$


仍令 n 偶、M=⌊εn⌋，但用下列起点替换 (G10)：

$$
L_n=2\left\lceil\frac{\kappa_N M}{2}\right\rceil+1,
\qquad m_j=n+jL_n,\quad 0\le j\le h.
\tag{G18}
$$


对每个固定 0<ε<1/2，所有充分大偶 n 上，全部 h×h 最大子式仍严格为正，故存在唯一正有理凸权重满足 (G12)。最高实际频率为

$$
d_n=m_h+2M
=n+(h\kappa_N+2)M+O_N(1).
\tag{G19}
$$


它满足同样的全源定理 (G16)，仅将 m_h 改为 (G18) 的实际值。因此当 ε 足够小时，指定嵌入和全部嵌入的误差率仍为

$$
\gamma_{\rm signed}(\varepsilon)
=2\varepsilon\log(1/\varepsilon)
 +\{2-\log(2B_N)\}\varepsilon+O_N(\varepsilon^2),
\tag{G20}
$$


其前两项不因一般 N 的多外点修复而改变。

**证明。** L_n 为奇数，故各列的符号继续交替。在引理 2 的同一个子式比较中，任何非恒等排列的主指数损失现在至少为

$$
L_n\Delta_N\ge\kappa_N M\Delta_N.
$$


整个根因子的最坏修正仍至多为 hMD_N+O_N(log n)。因此比值至多

$$
\exp\{-(\kappa_N\Delta_N-hD_N)M+O_N(\log n)\}\longrightarrow0.
$$


这里 ε 固定为正，故 M∼εn 足以吸收 O(log n)。其余正性、有理性及完整源证明逐字成立。最大起点比 n 的极限现在为

$$
H_\varepsilon=1+h\kappa_N\varepsilon,
$$


所以尾项率中的函数为

$$
\ell_{H_\varepsilon}(\varepsilon)
=\varepsilon\{1-\log(2\varepsilon)}
 +O_N(\varepsilon^2).
$$


η_N−\ell 仍趋于正数 η_N，而主率 (G20) 趋于零但为正。因此对充分小 ε，主率仍是较小项。

h=1 时直接使用两个相邻起点 n,n+1，正凸性对所有 n>M 成立；此时最高频 n+2M+1。h=0 时使用单一起点 n，最高频 n+2M。因而全部固定 N 都存在最高频 n+O_N(M) 的同一类实际辅助数。

这个收窄改进减少实际多项式次数及其普通矩费用；它不免除正凸权重的完整有理分母，也不预先消去其中的 Cramer 新素数。
