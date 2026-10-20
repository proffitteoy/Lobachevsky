# Cauchy 滤波器在单项式基中的真实约消

> 阅读维护：2026-10-20。来源：[逐字节原件](../notes-filter-integrality.md)。本页保留完整正文，仅规范数学分隔符和迁移链接；证明与历史复核的归属不变。缺附件的链接指向本路线的交付边界，不代表附件已经提供。


日期：2026-10-18。本文证明一个发生在实际多项式中的全阶算术抵扣。对象是 notes-filter-analysis.md 的单个滤波器，而不是尚未求出的最终分母理想。完整源误差与外点约束仍须在同一个最终辅助数上核算。

## 1. 对象与结论

令 $m\ge1,M\ge0,D=m+2M$，并记

$$
k_j=m+2j,\quad x_j=k_j^2,\quad
t_l=(l+\tfrac12)^2,\quad
P(z)=\prod_{l<M}(z-t_l),\quad
Q(z)=\prod_{j=0}^{M}(z-x_j).
$$


取

$$
a_j=(-1)^m\frac{P(x_j)}{Q'(x_j)},\qquad
r(y)=\sum_{j=0}^M a_jT_{k_j}(2y-1).
\tag{1}
$$


这里不需要额外假设 $m>M$；该不等式是在全根分布和后续解析积分中使用的。所有 $x_j$ 都不同，故式 (1) 总是定义良好的有理多项式。

记 $\operatorname{odd}(b)=b/2^{v_2(b)}$，$s_2(d)$ 为正整数 $d$ 的二进制数字和。对 $M\ge1$，以下整数清整实际多项式 $r$：

$$
\boxed{
\widehat C_{m,M}
=2^{2M-1}\operatorname{odd}
\left((2M+1)\binom{m+2M}{2M+1}\right).
}
\tag{2}
$$


此前清整全部 Chebyshev 权重 $a_j$ 的证书为
$64^M(2M+1)\binom{m+2M}{2M+1}$。
式 (2) 的改进源于不同 Chebyshev 项在单项式基中的精确约消，不能从逐项清整得到。

还有一个稍粗但适合与逆算子衔接的证书：

$$
\boxed{2^{2M-1}\operatorname{odd}(L_D)\,r\in\mathbb Z[y],\qquad
L_D=\operatorname{lcm}(1,\ldots,D).}
\tag{3}
$$


$M=0$ 时 $r=(-1)^mT_m(2y-1)$ 本来就是整系数多项式，应直接使用清整量 $1$。

## 2. 分差消掉了表面上的全部平方差分母

定义

$$
\mathcal H(t)=
\frac{\prod_{l<M}(1-t_lt)}
{\prod_{j=0}^M(1-x_jt)}
=\sum_{\nu\ge0}h_\nu t^\nu.
\tag{4}
$$


由 $P/Q$ 的部分分式在无穷远展开，

$$
\sum_{j=0}^M\frac{P(x_j)x_j^\nu}{Q'(x_j)}=h_\nu
\quad(\nu\ge0).
\tag{5}
$$


式 (5) 是有理函数恒等式，故没有收敛或渐近方面的附加条件。
若 $e_s$ 表示初等对称多项式，$H_t$ 表示完全齐次对称多项式，则

$$
h_\nu
=\sum_{s=0}^{\min(M,\nu)}
(-1)^s e_s(t_0,\ldots,t_{M-1})
H_{\nu-s}(x_0,\ldots,x_M).
\tag{6}
$$


全部 $x_j$ 是整数，且每个 $t_l$ 是四分之一整数。因此

$$
4^{\min(M,\nu)}h_\nu\in\mathbb Z.
\tag{7}
$$


这一步在完整求和之后进行，已经消去了式 (1) 中的平方差分母；不能把它解释为每个 $a_j$ 本来都具有相同的小分母。

## 3. 实际多项式的二进制分母

令

$$
F_d(z)=\prod_{l=0}^{d-1}(z-l^2)
=\sum_{\nu=0}^d c_{d,\nu}z^\nu\in\mathbb Z[z].
$$


Chebyshev 多项式的端点导数公式给

$$
[y^d]T_k(2y-1)
=(-1)^{k+d}\frac{4^d}{(2d)!}F_d(k^2).
\tag{8}
$$


当 $d>k$ 时，右侧因为含有因子 $k^2-k^2$ 而为零，所以式 (8) 也覆盖这个情形。$d=0$ 的空积等于 $1$。

将 (8) 代入 (1)，同奇偶频率的符号与 $a_j$ 中的 $(-1)^m$ 抵消。再用 (5)，得到完整系数恒等式

$$
\boxed{
[y^d]r
=(-1)^d\frac{4^d}{(2d)!}
\sum_{\nu=0}^d c_{d,\nu}h_\nu.
}
\tag{9}
$$


由 (7) 和 $v_2((2d)!)=2d-s_2(d)$，对 $d\ge1$ 有

$$
\begin{aligned}
v_2([y^d]r)
&\ge2d-v_2((2d)!)-2\min(M,d)\\
&=s_2(d)-2\min(M,d)\\
&\ge1-2M.
\end{aligned}
\tag{10}
$$


常数项是 $r(0)=1$。因此 $2^{2M-1}r$ 的全部系数在 $2$ 处整。

这个二进制估计在主指数上已经准确。取 $d=M$，式 (9) 的和在乘以 $4^M$ 后为奇整数：唯一可能在模 $2$ 下留下的项是

$$
(-1)^M4^Me_M(t_0,\ldots,t_{M-1})
=(-1)^M\prod_{l<M}(2l+1)^2,
$$

其余项都含有额外的 $4$。故

$$
\boxed{
v_2([y^M]r)=-v_2((2M)!)=s_2(M)-2M.
}
\tag{11}
$$


若 $H(r)$ 是 $r$ 的最小正整数系数清分母，则

$$
2M-s_2(M)\le v_2(H(r))\le2M-1.
\tag{12}
$$


因此单个实际滤波器的二进制清分母对数为
$2M\log2+O(\log(M+1))$，而不是权重证书给出的
$6M\log2+O(\log D)$。

## 4. 奇素数与完整证书

notes-even-arithmetic.md 的逐项二项式恒等式证明

$$
C_{m,M}=64^M(2M+1)\binom D{2M+1}
$$

清整全部 $a_j$。因为 $T_k(2y-1)\in\mathbb Z[y]$，在每个奇素数处，其奇数部分也清整 $r$。
将这个结论与 (10) 合并即得式 (2)；没有忽略任何奇素数。

对 $1\le k\le D$，还有

$$
k\binom Dk\mid L_D.
\tag{13}
$$


确实，对每个素数 $p$，

$$
v_p\left(k\binom Dk\right)
=\sum_{a\ge1}
\left(\left\lfloor\frac D{p^a}\right\rfloor
-\left\lfloor\frac{k-1}{p^a}\right\rfloor
-\left\lfloor\frac{D-k}{p^a}\right\rfloor\right).
$$

由于 $(k-1)+(D-k)=D-1$，每个括号只能为 $0$ 或 $1$，且 $p^a>D$ 后全部为零。其和不超过 $v_p(L_D)$，证明了 (13)，从而得到 (3)。

当 $M/m\to\varepsilon>0$ 时，(2) 的明确渐近费率是

$$
\begin{aligned}
\lim_{m\to\infty}\frac{\log\widehat C_{m,M}}m
={}&\varepsilon\log4+(1+2\varepsilon)\log(1+2\varepsilon)\\
&-2\varepsilon\log(2\varepsilon).
\end{aligned}
\tag{14}
$$


这里删除整数二项式的二进制部分只改变 $O(\log D)$：由 (13)，该赋值至多 $\lfloor\log_2D\rfloor$。当 $\varepsilon\downarrow0$，(14) 是

$$
2\varepsilon\log(1/\varepsilon)+2\varepsilon+O(\varepsilon^2).
\tag{15}
$$


这是同一个实际 $r$ 的完整标量证书，不是只针对指定方向的数值实验。

## 5. 逆算子与尚未支付的步骤

偶化算子

$$
\mathcal A_e[y^j]=(2j+1)y^{j+1}-2jy^j
$$

在每个有限次数空间中，以奇整数为最高次三角对角元。因此

$$
\mathcal A_e:\mathbb Z_{(2)}[y]_{\le D-1}
\longrightarrow\{g\in\mathbb Z_{(2)}[y]:g(0)=0,\ \deg g\le D\}
$$

是可逆的模同态。若
$P_{\rm raw}=\mathcal A_e^{-1}(r-1)$，则 $P_{\rm raw}$ 与
$r-1$ 的最小二进制系数清分母完全相同。
所以式 (12) 也适用于这个未修复外点的 $P_{\rm raw}$。

在奇素数处，逆算子还可能引入 odd LCM；需要在实际 $P_{\rm raw}$ 中证明相应的两层约消，不能仅凭 (3) 删除它。对于 $N=12$，随后相邻滤波器的凸混合还要除以真实的外点差
$P_{m,M}(4/3)-P_{m+1,M}(4/3)$。这个分子的全部新素数，以及最终普通积分的分母，仍然属于实际辅助数的费用。

特别地，式 (12) 是原始单个滤波器的分母结论。它不是最终凸混合的下界，也不是
$N\mathfrak d(\widehat\beta_{m,M}(q))$ 的下界。
要从本定理达到原猜想，还须把完整源的带符号误差、外点修复和最终分母理想放在同一对象上比较。
