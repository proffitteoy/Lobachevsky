# Odd 第二层的超几何接口、精确退化因子与适用边界

同一 Catalan residual：[奇素数Gram模型](RESIDUAL_ODD_PRIME_BLOCK_MODEL_ZH.md)、[精确退化因子](RESIDUAL_ODD_HYPERGEOMETRIC_BOUNDARY_ZH.md)、[无限边缘unit子族](RESIDUAL_ODD_EDGE_UNIT_ZH.md)。一般Q(1)、高层Smith及二次规模奇部收益仍未证明。

状态：全文已通过独立逐式审定；审稿见 [RESIDUAL_ODD_HYPERGEOMETRIC_BOUNDARY_REVIEW_ZH.md](RESIDUAL_ODD_HYPERGEOMETRIC_BOUNDARY_REVIEW_ZH.md)。本稿不修改已经冻结的同一 Catalan minor、termwise gcd 或 dyadic Smith 结果。主猜想仍未证明。

## 1. 可以直接使用的结论

在 `RESIDUAL_ODD_PRIME_BLOCK_MODEL_ZH.md` 的干净窗口

\[
B\ge20,\quad 1\le S\le B/20,\qquad
(4B+4S-1)/3<p<2B,
\]

设

\[
h=(p-1)/2,\quad d=B-h,\quad n=h-d=p-B-1,
\quad\gamma=h-2d+1,
\quad\alpha=\gamma-2S\ge0,
\]

以及

\[
\Omega(t)=(t+S+1)_\alpha(n-t+1)_d,
\qquad L=\alpha+d=n+1-2S.
\]

目标第二层 unit 问题恰是

\[
D=\det\left[\sum_{t=0}^n\binom nt\Omega(t)t^{u+v}\right]_{0\le u,v<S}
\ne0\quad\text{in }\mathbb F_p.
\tag{1.1}
\]

本稿得到以下全参数恒等式，而未证明 (1.1)：置

\[
\Delta(z)=\det\left[\sum_{t=0}^n\binom nt\Omega(t)t^{u+v}z^t\right]_{u,v<S},
\quad K=S(S-1)/2.
\]

则

\[
\boxed{\Delta(z)=z^K(1+z)^{S^2}Q(z),\qquad
\deg Q=SL,\quad Q(0)Q(-1)\ne0.}
\tag{1.2}
\]

Q 的最高次系数也非零。所有结论均在同一个 \(\mathbb F_p\) 中成立。特别，\(-1\) 的退化阶**恰为** \(S^2\)，但目标为 \(z=1\)，故

\[
D=2^{S^2}Q(1).
\tag{1.3}
\]

还没有控制 \(Q(1)\) 的零、秩亏或高层 Smith 数据。(1.2) 不能降低当前 odd 求和后内容预算。

## 2. 三重 binomial 和截断 3F2 的准确归一化

令 \(A=\gamma-S=S+\alpha\)。清分母前的共同权为

\[
w_0(t)=\frac{(-1)^t(t+A)!}
{(t+h)!\,t!\,(t+S)!\,(n-t)!^2}.
\]

Wilson 反射给

\[
w_0(t)=\frac{(-1)^{h+1}}{n!}\binom nt\Omega(t)
\quad\text{in }\mathbb F_p.
\tag{2.1}
\]

因此若 \(F(z)=\sum_{t=0}^n\binom nt\Omega(t)z^t\)，则

\[
F(z)=\frac{(-1)^{h+1}A!}{h!S!n!}\,
{}_3F_2\left(\begin{matrix}-n,-n,A+1\\h+1,S+1\end{matrix};-z\right)_{0\le t\le n}
\quad\text{in }\mathbb F_p.
\tag{2.2}
\]

这里就是普通阶乘定义的有限和；不能把右侧记号直接当成 Greene 的乘法字符超几何函数。

另置

\[
N_1=p-1-A,\qquad N_2=n+S,\qquad N_3=n+h.
\]

则

\[
\binom nt\Omega(t)=
\frac{(-1)^{A+h}n!}{N_1!N_2!N_3!}
\binom{N_1}{t}\binom{N_2}{t+S}\binom{N_3}{t+h}.
\tag{2.3}
\]

证明只需对 \((t+A)!(p-1-t-A)!\) 用 Wilson。全部 \(N_i,t+h,t+A,t+S,n\) 均处在 \([0,p-1]\)，所以式中常数和被清的阶乘是 p 单位。三重 binomial 的外部符号为常数；没有可直接用 Dixon 交错求和的 \((-1)^t\)。

## 3. 精确退化因子的证明

本节实际适用于任何 \(n<p\)、\(2S-1\le n\)，以及次数恰为

\[
L=n+1-2S
\]

的 \(\Omega\in\mathbb F_p[t]\)，只要 \(\Omega(0),\ldots,\Omega(n)\) 均非零。

### 3.1 F 在 −1 的阶恰为 2S−1

写 \(\theta=z\,d/dz\)，则

\[
F(z)=\Omega(\theta)(1+z)^n.
\]

设 \(a_L\ne0\) 是 \(\Omega\) 的最高次系数，\(r=n-L=2S-1\)。在 \(y=z+1\) 处展开：

\[
F(-1+y)=c\,y^r+O(y^{r+1}),\qquad
c=a_L(-1)^L(n)_{\underline L}\ne0.
\tag{3.1}
\]

这是因为 \(\theta=(-1+y)d/dy\)，最高次 \(\theta^L\) 给最低 y 次，且 \(n<p\) 保证下降阶乘为单位。

### 3.2 完整 Hankel 行列式的阶，而非逐 entry 下界

矩阵 entry 是 \(\theta^{u+v}F\)，故

\[
\theta^{u+v}F(-1+y)=
c(-1)^{u+v}(r)_{\underline{u+v}}y^{r-u-v}
+O(y^{r-u-v+1}).
\]

从第 u 行提取 \(y^{S-u}\)，第 v 列提取 \(y^{S-1-v}\)，总指数恰为 \(S^2\)。剩余常数矩阵的 determinant 为

\[
c^S\det[(r)_{\underline{u+v}}]_{u,v<S}
=c^S(-1)^K F_S\prod_{u=0}^{S-1}(r)_{\underline u}\ne0,
\tag{3.2}
\]

其中 \(F_S=\prod_{u=0}^{S-1}u!\)。最后等式来自
\((r)_{\underline{u+v}}=(r)_{\underline u}(r-u)_{\underline v}\)
以及单项式最高系数为 1 的 Vandermonde determinant。所有因子小于 p，故不消失。

这证明 \(\operatorname{ord}_{z=-1}\Delta=S^2\)，没有以逐 entry 估计代替矩阵结论。

### 3.3 两个端点与次数

离散 Andréief / Cauchy–Binet 恒等式为

\[
\Delta(z)=\sum_{0\le t_1<\cdots<t_S\le n}
\left(\prod_{a=1}^S\binom n{t_a}\Omega(t_a)\right)
\left(\prod_{a<b}(t_b-t_a)^2\right)z^{\sum_at_a}.
\tag{3.3}
\]

最低次 \(K\) 只由 \(\{0,\ldots,S-1\}\) 贡献；最高次 \(Sn-K\) 只由 \(\{n-S+1,\ldots,n\}\) 贡献。两项系数均为 p 单位，故

\[
\operatorname{ord}_{z=0}\Delta=K,\qquad\deg\Delta=Sn-K.
\]

除掉 \(z^K(1+z)^{S^2}\) 即得 (1.2)。并有可核的具体数值

\[
Q(-1)=c^S F_S\prod_{u=0}^{S-1}(2S-1)_{\underline u}\ne0.
\tag{3.4}
\]

在本任务中 \(a_L=(-1)^d\)，所以

\[
c=(-1)^{d+L}\frac{n!}{(2S-1)!}.
\]

(3.3) 在实数上的每项正性不能用于 \(\mathbb F_p\)；这里只用两个唯一极端项，未把中间各项宣称为同号单位和。

## 4. 已读一手文献，及为什么暂不能宣布 unit

### Greene 1987

J. Greene, *Hypergeometric functions over finite fields*, Transactions AMS 301 (1987), 77–101。
作者原文：<https://www.d.umn.edu/~jgreene/papers/Hypergeometric_Trans.pdf>。

已读其定义及 §§3–4 的变换和求和，尤其 Theorems 4.35、4.37。该文的参数是乘法字符，binomial 符号是归一化 Jacobi sum。(2.2) 的参数为依赖 p、B、S 的普通阶乘参数。要用其有限域 Dixon / Saalschütz 类公式，须先给出准确字符选择、模素理想归约、Gauss/Jacobi 归一化和 carry 条件。当前未建立这些桥；仅有相同的 3F2 名称不足以调用。

### Evans–Greene 2009

R. Evans and J. Greene, *Evaluations of hypergeometric functions over finite fields*, Hiroshima Math. J. 39 (2009), 217–235。
作者原文：<https://www.d.umn.edu/~jgreene/papers/Evaluations_Hiroshima.pdf>。

已读 §§1–2 定义和 Theorem 1.4。其 −1 特值针对明确的一参数字符族，结果分 q 的同余类及字符条件，并含 Jacobi sums；不是任意截断 3F2(−1) 的统一非零定理。没有证明 (2.2) 或整个 moment determinant 落入该族，故本稿不移植任何 CM、Frobenius 或同余类结论。

### Adolphson–Sperber

A. Adolphson and S. Sperber, *A-hypergeometric series and the Hasse–Witt matrix of a hypersurface*, arXiv:1601.05127。
原文：<https://arxiv.org/abs/1601.05127>。

已读 §2，特别 Theorem 2.3、Proposition 2.11。其 Hasse–Witt entries 是 \(f_\Lambda^{p-1}\) 中 \(x^{pu-v}\) 的系数；假设下证明 determinant 在参数多项式环中不恒零。这个 generic 结论不能保证任意固定特化的非零，更不能在没有构造同一个几何矩阵时当成 (1.1)。本稿 (1.2) 的 Q 不恒零也有完全相同的特化边界。

### Varchenko 2020

A. Varchenko, *Determinant of F_p-hypergeometric solutions under ample reduction*, arXiv:2010.11275v2。
原文：<https://arxiv.org/abs/2010.11275>。

已读 §§2.3–2.6、§7 的 Theorem 7.2 和 Corollary 7.7。它确给完整有限域 hypergeometric 解基矩阵的乘积 determinant；关键条件是 ample reduction，即

\[
\left\lfloor\sum_iM_i/p\right\rfloor=m-1,
\]

以及 branch points 两两不同。在这些条件下固定无碰撞点的完整基矩阵确为 unit。当前 (1.1) 是单一离散 moment functional 的 S 阶 Hankel compression；尚未证明它同构于该完整解基矩阵，亦没有核对 ample 条件。不能把一个完整基的定理套到 principal compression。

## 5. 目前关闭和保留的接口

1. 普通 Hahn 权直接求积的接口没有成立：原权比是三阶有理式。三重 binomial / 3F2 表示尚未给乘积公式。
2. generic Hasse–Witt 可逆、完整 Krawtchouk 乘法矩阵可逆、实 Gram 正定，都不够推出目标特化 (1.1)。
3. (1.2) 是真实全参数代数结论，但 \(\deg Q=SL\) 在 S 与 B 同阶时为 \(\Theta(B^2)\)，不能用“小于 p 的根数”保证某个 \(\mathbb F_p\) 变形参数，更不能保证原参数 1。
4. 若要改变辅助构造使 moment 矩阵成为完整已知正交 Gram，必须重新证明 period 保留、实数小量、同一 scalar 的所有奇素数和 2 部账本。局部 p-依赖调参不能直接当成一套有小高度的全局整数辅助式。
5. 当前真正未解的是 Q(1) 及其更高 p-adic 层，或一个具有可控完整行列式的新辅助构造。没有据本稿减掉任何 odd 求和后预算，也没有声称真实 gcd、Catalan 无理性或一般 Milnor/Lobachevsky 独立性已经决定。
