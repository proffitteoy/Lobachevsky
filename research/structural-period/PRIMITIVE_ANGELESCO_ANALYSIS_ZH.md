# 本原 Hermite 权重的 Angelesco 实接口与真实指数率

相关：[Angelesco 实分析](PRIMITIVE_ANGELESCO_ANALYSIS_ZH.md)、[独立审定](PRIMITIVE_ANGELESCO_ANALYSIS_REVIEW_ZH.md)，前置[同一权重条件性非零](PRIMITIVE_CONDITIONAL_NONVANISHING_ZH.md)。

2026-09-30。已通过独立全参数审读，见 [PRIMITIVE_ANGELESCO_ANALYSIS_REVIEW_ZH.md](PRIMITIVE_ANGELESCO_ANALYSIS_REVIEW_ZH.md)。独立实分析续稿，未改既有几何或算术文件。这里不把一个实上界改善当作原猜想证明；新结论是所有 $M$ 的精确有限 moment 系统、系数的真实指数率，以及一个覆盖无限 $M$ 的明确收尾障碍。

## 0. 一手文献与适用范围

已下载并阅读相关部分：

- Van Assche–Coussement, [Some classical multiple orthogonal polynomials, math/0103131v1](https://arxiv.org/pdf/math/0103131v1)，§2，尤其印刷第5页 Theorem1：Angelesco 的开区间可互不相交而端点接触；type II 多重正交多项式按各区间分配简单零点
- Kozhan–Vaktnäs, [Zeros of Multiple Orthogonal Polynomials: Location and Interlacing, 2503.15122v1](https://arxiv.org/pdf/2503.15122v1)，第7页 Definition3.2/Theorem3.3、第9—10页 Proposition4.6/Corollary4.7：normality、零点及其正测度依据

本题不直接套用“正交次数随 $n$ 增长”的一般强渐近公式。正交次数 $R$ 固定，随 $n$ 改变的是权 $W^n$，可用源文的零点机制加有限维 moment 矩阵与逐区间 Laplace 法完全证明所需结论。

## 1. 同一个本原权重的精确区间 moment 条件

固定 $M\ge3$，令 $f=f_M$、$R=\deg f$，根按实数排序为
\[
-2=a_0<a_1<\cdots<a_R<a_{R+1}=2.
\]
记 $I_i=(a_i,a_{i+1})$，$0\le i\le R$，以及
\[
W(X)=(4-X^2)f(X)^2>0\quad(X\in I_i),\qquad
 d\mu(X)=\frac{dX}{\sqrt{4-X^2}}.
\]
本原 Hermite 构造有
\[
Q_n=1+\mathcal D(P_n)=W^nS_n,\qquad\deg S_n\le R,
\quad P_n(a_i)=0\ (1\le i\le R).
\]
因为
\[
\frac{\mathcal D(P)}{\sqrt{4-X^2}}
=-\frac d{dX}\bigl(\sqrt{4-X^2}P\bigr),
\]
内点与端点边界项均为零。所以
\[
\boxed{\int_{I_i}S_n(X)W(X)^n d\mu(X)=\ell_i,
\quad\ell_i=\int_{I_i}d\mu>0.}
\tag{1.1}
\]
各 $\ell_i$ 是相邻本原角的长度，均为 $\pi$ 的有理倍数。

反过来，次数 $\le R$ 的多项式若在 $R+1$ 个正测度区间上的积分都为0，每个区间至少有一个变号零点，故只能为零。因此 (1.1) 唯一刻画 $S_n$。

## 2. 固定次数 Angelesco dual basis

对每个 $i$，令 $A_{i,n}$ 为次数 $R$ 的首一多项式，满足
\[
\int_{I_j}A_{i,n}(X)W^nd\mu=0\qquad(j\ne i).
\tag{2.1}
\]
存在性与唯一性可由维数和同一个变号计数证明。每个 $j\ne i$ 的区间内恰有一个简单零点，且不存在其它零点。

因此
\[
\|A_{i,n}\|_1\le3^R
\tag{2.2}
\]
对全部 $n$ 一致成立。在缺省区间 $I_i$，$A_{i,n}$ 没有零点，符号为 $(-1)^{R-i}$。令
\[
N_{i,n}=\int_{I_i}A_{i,n}W^nd\mu\ne0.
\]
得到精确 dual 展开
\[
\boxed{S_n(X)=\sum_{i=0}^R\ell_i\frac{A_{i,n}(X)}{N_{i,n}}.}
\tag{2.3}
\]
不同项的 $N_{i,n}$ 可能相差指数倍，符号也可能不同。不能把它们当成近似相同的正归一化。

## 3. 各区间唯一峰及其非退化性

令 $\psi=\log W$。在每个 $I_i$ 内
\[
\psi''(X)=-\frac1{(2-X)^2}-\frac1{(2+X)^2}
 -2\sum_{j=1}^R\frac1{(X-a_j)^2}<0.
\tag{3.1}
\]
又 $\psi'$ 在左端趋 $+\infty$、右端趋 $-\infty$。所以每区间有唯一峰 $x_i$，它是 $W'$ 的唯一内点零点，且非退化。定义
\[
M_i=W(x_i)>0,\quad
c_i=\frac1{\sqrt{4-x_i^2}}
\sqrt{\frac{2\pi}{-\psi''(x_i)}}>0.
\]
全部 $x_i,M_i$ 是明确选定的实代数数。Laplace 法给
\[
Z_{i,n}:=\int_{I_i}W^nd\mu
=c_iM_i^n n^{-1/2}(1+O_M(n^{-1})).
\tag{3.2}
\]
端点的平方根奇性不影响此式，因为峰严格在内点且端点 $W=0$。

## 4. 真正的系数指数率

把每个正测度归一化为 $W^nd\mu/Z_{i,n}$。它弱收敛于 $\delta_{x_i}$，且固定次数多项式的 moment 有 $O(n^{-1})$ 展开。

因此 (2.1) 与 (2.2) 推出
\[
A_{i,n}(X)\longrightarrow A_i^*(X):=\prod_{j\ne i}(X-x_j)
\]
按系数收敛；进一步用归一化 moment 矩阵的可逆 Vandermonde 极限，可得误差 $O_M(n^{-1})$。于是
\[
\boxed{N_{i,n}=c_iA_i^*(x_i)M_i^n n^{-1/2}(1+O_M(n^{-1})).}
\tag{4.1}
\]
令 $L_i(X)=A_i^*(X)/A_i^*(x_i)$ 为峰点的 Lagrange 基，则
\[
\boxed{S_n(X)=\sqrt n\sum_{i=0}^R M_i^{-n}
\left(\frac{\ell_i}{c_i}L_i(X)+O_{M,\mathrm{coeff}}(n^{-1})\right).}
\tag{4.2}
\]
每个误差项相对于自己的 $M_i^{-n}$ 控制；不把不同峰高混成一个不准确的相对误差。

设 $\mu_*=\min_iM_i$。相同最小峰高必须合并：
\[
\frac{\mu_*^n}{\sqrt n}S_n\longrightarrow
S_*(X)=\sum_{M_i=\mu_*}\frac{\ell_i}{c_i}L_i(X).
\]
该多项式非零，因为在任一最小峰 $x_i$ 的值为 $\ell_i/c_i>0$。故对任一固定系数范数
\[
\boxed{\lim_{n\to\infty}\|S_n\|_{\mathrm{coeff}}^{1/n}=\mu_*^{-1}.}
\tag{4.3}
\]
这是真实指数率，而非 $\exp(O_M(n))$ 的粗高度界。它也明确保留了峰高相等时的相消问题：整体领先多项式不为零，但它在某个指定三角形鞍点处仍可能为零。

## 5. 同一三角形 period 的有限矩阵接口

设 $s_n=\deg S_n$（偶数，$s_n\le R$），$d_n=2n(R+1)+s_n$。用原极坐标，定义固定次数线性泛函
\[
\mathcal T_{a,n}[A]=\frac1{\sin\theta_a}
\int_{T_{\theta_a}}h_M(x,y)^{2n}r^{s_n}
 A(2\cos\phi)\frac{dxdy}{1-r^2},
\]
其中 $h_M=2y\,r^Rf_M(2x/r)$，$h_M^2=r^{2(R+1)}W(2\cos\phi)$。当 $A=S_n$ 时，正是原权重 $F_n$ 的完整简单极点积分：
\[
\boxed{J_{n,0}(c_a)=\mathcal T_{a,n}[S_n]
=\sum_i\ell_i\frac{\mathcal T_{a,n}[A_{i,n}]}{N_{i,n}}.}
\tag{5.1}
\]
单个 dual summand 不必是原来的代数微分形式；本式仅作为实线性分解使用，算术理想始终属于完整和。

等价地，令
\[
\mathcal M_n(i,k)=\int_{I_i}X^kW^nd\mu\quad(0\le i,k\le R),
\]
并令 $\mathcal V_{a,n}(k)=\mathcal T_{a,n}[X^k]$。则
\[
\boxed{J_{n,0}(c_a)=\mathcal V_{a,n}\mathcal M_n^{-1}\ell.}
\tag{5.2}
\]
分母 determinant 为正：用逐行积分展开，它等于有序区间上的正 Vandermonde 积分。其精确首项为
\[
\det\mathcal M_n\sim
n^{-(R+1)/2}\Bigl(\prod_i c_iM_i^n\Bigr)
\prod_{i<j}(x_j-x_i)>0.
\tag{5.3}
\]
分子是同一矩阵把一行换成三角形泛函的 Cramer 组合，符号抵消必须保留，不能套正 determinant 下界替代。

## 6. 目前可严格使用的实上界与全共轭净量

令
\[
G_a=\max_{T_{\theta_a}}h_M^2>0.
\]
$h_M$ 是固定齐次实多项式，最大值可归到弦上。$h_M$ 是实线性因子的乘积，因此弦上的 $\log|h_M|^2$ 在相邻零点之间严格凹，每段有唯一非退化峰；$G_a$ 是有限个明确实代数临界值的最大值。

由 (4.3)、固定有限维 norm 等价、$r^{s_n}\le1$ 和 $\int dxdy/((1-r^2)\sin\theta_a)<\infty$，
\[
\boxed{\limsup_{n\to\infty}|J_{n,0}(c_a)|^{1/n}\le G_a/\mu_*.}
\tag{6.1}
\]
这只是一个绝对值上界。不能无证声称它等于实际有符号积分率；多个最大弦峰及 dual summands 可能抵消。

对固定 $q$，在原指定关系假设下 $a_n(q)=-\sum q_a\nu_aJ_{n,0}(c_a)$。记每个嵌入的有效角集合按 $a\mapsto\pm ab$ 置换，并设其 $G$ 最大值为 $G_{q,b}$。其它嵌入保留未消 period 主项，故若使用[已审直接log稿](PRIMITIVE_TRUNCATED_LOG_DENOMINATOR_ZH.md)建立的简单极点有限预算 $3(R+1)r$，$r=[K:\mathbb Q]$，这一无抵消范数证书的指数是
\[
\boxed{\mathscr E_{M,q}=3(R+1)r+log(G_{q,1}/\mu_*)
+\sum_{b\ne1}\max\{0,\log(G_{q,b}/\mu_*)\}.}
\tag{6.2}
\]
严格负值才足以由这套上界推出净量衰减；只知道系数率 (4.3) 或逐坐标积分变小都不够。同一个唯一 Hermite 权重的 $t=0$ 代数辅助数，在指定嵌入假设非零方向 $\xi_q=0$ 时已由[完整Top与导子例外论证](PRIMITIVE_CONDITIONAL_NONVANISHING_ZH.md)证明最终非零；本稿继承此条件性结论，但不将它扩张到所有高极点 $t$。

## 7. 一个无限范围的否定验收：无抵消证书在大 M 不闭合

本节不否定真实分母改进或精确有符号消去，仅检验明确写出的 (6.2)。对所有 $a\in I_M$，取共同极角
\[
\phi_0=\pi/(4M).
\]
因为 $\theta_a\le\pi-\pi/M$，有
\[
R_{\theta_a}(\phi_0)\ge2/3.
\]
$f_M$ 的最小正根角至少 $\pi/M$，所以对每个根 $a_j$，
\[
2\cos\phi_0-a_j\ge
4\sin\frac{5\pi}{8M}\sin\frac{3\pi}{8M}
\ge\frac{15}{4M^2}.
\]
又 $2\sin\phi_0\ge1/M$。由 $h_M$ 的齐次次数 $R+1$ 得
\[
G_a\ge\frac4{9M^2}\left(\frac{25}{4M^4}\right)^R.
\]
而 $\mu_*\le\max_{[-2,2]}W\le4\cdot16^R$。因此
\[
\boxed{G_a/\mu_*\ge\frac1{9M^2}
\left(\frac{25}{64M^4}\right)^R.}
\tag{7.1}
\]
该下界对全部角成立，故 (6.2) 至少为
\[
3(R+1)r-(4R+2)\log M-R\log(64/25)-\log9.
\tag{7.2}
\]
逐素数可证 $\varphi(M)\ge\sqrt{M/2}$，所以 $r\ge\sqrt M/(2\sqrt2)$。由此 (7.2) 在全部 $M\ge1024$ 严格为正：除以 $R+1$ 后可下界为
\[
\frac{3\sqrt M}{2\sqrt2}-4\log M-\log(576/25),
\]
该函数在 $M\ge1024$ 递增，且在1024处已为正。

**结论：真实系数指数率加逐项绝对值、再乘当前 $3(R+1)r$ 有限分母证书，不能在任何 $M\ge1024$ 完成反证。** 这是无限范围的精确方法边界，不是有限扫描，也不是说真正的辅助数无法有更强抵消或真实分母无法更小。

## 8. 下一步必须比本稿多做什么

要取得实际净量进展，至少需要其中之一：

- 用 (5.1)/(5.2) 对同一有符号 numerator 作超出逐项绝对值的精确渐近，证明足够强的真实抵消
- 利用完整代数和的真实局部层/共同 gcd，显著降低当前有限分母指数
- 改变几何权重，使所有共轭与指定关系方向的率能共同匹配，而不是只降低某个粗系数高度

本稿已经把这三者放到同一个固定维 moment 系统上，但没有完成它们。主猜想仍未证明。
