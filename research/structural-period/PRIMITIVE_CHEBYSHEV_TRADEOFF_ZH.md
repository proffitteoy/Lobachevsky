# 降 degree 的实侧代价：峰高分裂与最终变号

相关：[Chebyshev实代价](PRIMITIVE_CHEBYSHEV_TRADEOFF_ZH.md)、[审定](PRIMITIVE_CHEBYSHEV_TRADEOFF_REVIEW_ZH.md)、[峰高resultant](PRIMITIVE_CRITICAL_RESULTANT_ZH.md)、[审定](PRIMITIVE_CRITICAL_RESULTANT_REVIEW_ZH.md)。

2026-09-30。独立补充，已通过独立全参数审读，见 [PRIMITIVE_CHEBYSHEV_TRADEOFF_REVIEW_ZH.md](PRIMITIVE_CHEBYSHEV_TRADEOFF_REVIEW_ZH.md)；不修改已审 `PRIMITIVE_ANGELESCO_ANALYSIS_ZH.md`。本稿依赖其中已经完整写出的固定维 Angelesco/Laplace 系数极限；这里给额外的全 M 结构结论，不做有限参数扫描。

## 1. 加权 Chebyshev 对照

令 $f=f_M$ 首一、degree $R$，$W=(4-X^2)f^2$，每个零点间区间的峰高为 $M_i$。置
\[
\mu_{\min}=\min_iM_i,\qquad\mu_{\max}=\max_iM_i.
\]
标准首一对照是 $U_R(X/2)$。由第二类 Chebyshev 恒等式
\[
\sqrt{4-X^2}\,U_R(X/2)=2\sin((R+1)\theta),\quad X=2\cos\theta,
\]
其绝对值不超过2，并有 $R+1$ 个交错极值点。

对照来源为 [NIST DLMF 18.5.2](https://dlmf.nist.gov/18.5.E2)；以下 extremal 论证直接给出。

## 2. 所有 lobe 峰高的精确夹定

### 定理 1

\[
\boxed{\mu_{\min}\le4\le\mu_{\max}.}
\tag{2.1}
\]
任一等号成立当且仅当 $f=U_R(X/2)$；否则两边均严格。

证明最小峰侧：假设每个 $M_i\ge4$，在各自峰点 $x_i$，
\[
\sqrt{4-x_i^2}\,f(x_i)=(-1)^{R-i}\sqrt{M_i}.
\]
令 $p=f-U_R(X/2)$，degree $\le R-1$。因为对照绝对值至多2，
\[
(-1)^{R-i}p(x_i)\ge0.
\]
而插值多项式的最高次系数为0，故
\[
0=\sum_{i=0}^R\frac{p(x_i)}{\prod_{j\ne i}(x_i-x_j)}.
\]
分母符号也是 $(-1)^{R-i}$，所以各项非负，必须逐项为零。$p$ 在 $R+1$ 点为零，故 $p=0$。

最大峰侧类似：若所有 $W(X)\le4$，在 $U_R$ 的 $R+1$ 个交错极值点上，$p=f-U_R$ 有反向的弱交错符号。相同的最高次插值系数恒等式迫使 $p=0$。反过来 $f=U_R$ 时每个峰高恰为4。

## 3. 哪些 M 没有峰高分裂

全部 $f_M$ 根属于 $2L$ 次根的实网格，$L=M/\gcd(M,2)$，其最大根为 $2\cos(\pi/L)$。而 $U_R(X/2)$ 的最大根是 $2\cos(\pi/(R+1))$。所以
\[
f_M=U_R(X/2)\quad\Longleftrightarrow\quad R+1=L.
\]
结合
\[
R=\varphi(M)/2\ (4\mid M),\qquad R=\varphi(M)\ (4\nmid M),
\]
等号类恰为：$M$ 是奇素数、奇素数的2倍，或 $M=4$。

在这些类中，角坐标 $\theta$ 下的区间等长且 $W(2\cos\theta)=4\sin^2(L\theta)$，moment 条件直接给
\[
S_n=\binom{2n}{n}^{-1},\quad
F_n=H_L^{2n}/b_n,
\quad b_n=\binom{2n}{n}/4^n.
\]
因此本原权重恰回到原正幂族的真实 period 系数归一化。

所有真正降低 degree 的情形 $R+1<L$ 都满足
\[
\boxed{\mu_{\min}<4<\mu_{\max}.}
\tag{3.1}
\]
所以其系数归一化的真实率 $\mu_{\min}^{-1}$ 严格大于均匀网格的 $1/4$。这是一项必须与有限处 degree 收益一起记账的真实代价。

## 4. 圆周权重的真实爆发率

由实分析主稿，
\[
\frac{\mu_{\min}^n}{\sqrt n}S_n\to S_*\ne0
\]
按系数收敛。因 $Q_n=W^nS_n$，显然有
\[
\limsup\|Q_n\|_{[-2,2]}^{1/n}\le\mu_{\max}/\mu_{\min}.
\]
取任何接近最大峰的固定 $X$，且避开非零多项式 $S_*$ 的有限零点，则对应点值的 $n$ 次根趋于 $W(X)/\mu_{\min}$。再令 $X$ 趋近最大峰，得到
\[
\boxed{\lim_{n\to\infty}\|Q_n\|_{[-2,2]}^{1/n}
=\mu_{\max}/\mu_{\min}.}
\tag{4.1}
\]
即使 $S_*$ 在峰点本身为零，也不能把指数爆发消掉；任意近峰且非零的固定点已经给同一极限。

## 5. degree-saving 权重必须最终变号

圆周三角多项式 $q_n(\theta)=Q_n(2\cos\theta)$ 的平均值恰为1，频率至多 $d_n=O_M(n)$。如果 $q_n\ge0$，其每个 Fourier 系数的模至多常数项1，故
\[
\|q_n\|_\infty\le2d_n+1=O_M(n).
\]
但在所有 $R+1<L$ 的情形，(4.1) 的右边严格大于1。因此
\[
\boxed{Q_n(2\cos\theta)\text{ 对每个充分大的 }n\text{ 必取负值}.}
\tag{5.1}
\]
由于它平均为正，也取正值。这不是个别 M 的数值现象，而是全部真正 degree-saving 情形的无限定理。

本结论不等于本原三角形积分必为负，也不否定已证可正化：三角形的径向抑制可以改变积分的符号和大小。它只排除了“较低 degree 的本原权重会自动成为最终非负角权”这一未经证明的期待。

正化仍需把新增代数矩、正化常数及所有嵌入的实成本放回同一个完整净量。真实有符号三角形积分的精确抵消仍待研究。
