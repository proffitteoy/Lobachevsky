# 无截断的全源有符号误差：正交零点、两割线与 Hilbert 主值

> 阅读维护：2026-10-20。来源：[逐字节原件](../notes-signed-kernel.md)。本页保留完整正文，仅规范数学分隔符和迁移链接；证明与历史复核的归属不变。缺附件的链接指向本路线的交付边界，不代表附件已经提供。


日期：2026-10-18。本稿接续 [notes-filter-analysis.md](notes-filter-analysis.md)，保留同一实际 Cauchy 频带与有理正凸修复。现已完成完整源的全局 Laplace 表示、两条割线、全部核零点的显式位置，以及正割线 Hilbert 主值和真实无穷尾部的无截断估计。最终全源界见 §15 的 (S56)；N=12 的合法重选源在 $0<\varepsilon\le1/10$ 上达到 §16 的明确正指数率。结合 [notes-source-reduction.md](notes-source-reduction.md) §§7–10 的源重选，同一率函数也适用于一般固定 N 的指定嵌入，其中允许的 $\varepsilon_N$ 同时计入全部共轭和外点修复。本稿保留此前 Peano 与有限阶截断的证明作为推导过程；最终主项不再支付截断常数或滤波系数的 $\ell^1$ 损失。完整整数范数负预算仍未建立。

## 1. 固定频带与正交函数

固定整数 $m>M\ge1$，令

$$
k_j=m+2j,\quad
P(z)=\prod_{\ell=0}^{M-1}(z-(\ell+\tfrac12)^2),\quad
Q(z)=\prod_{j=0}^M(z-k_j^2),
$$

$$
a_j=(-1)^m\frac{P(k_j^2)}{Q'(k_j^2)},\qquad
A(u)=\sum_{j=0}^M a_ju^j,\qquad
r_{m,M}(y)=\sum_{j=0}^M a_jT_{k_j}(2y-1).
$$


使用上述配套稿已经证明的两个事实：

- $A$ 在 $(0,1)$ 恰有 $M$ 个不同单零点；
- 对每个次数小于 $M$ 的多项式 $F$，

$$
\mathscr L_{m,M}(F):=
\int_0^\infty e^{-mv}A(e^{-2v})\sinh(v/2)F(\cosh v)\,dv=0.
\tag{S1}
$$


第二个身份来自半整数谱值 $\lambda_\ell=\ell+1/2$ 上的 Cauchy 消去。
全部积分收敛，因为 $m>M$。

## 2. Peano 核的精确有符号质量

令 $u_1,\ldots,u_M$ 为 $A$ 的零点，
$v_i=-\frac12\log u_i>0$，$x_i=\cosh v_i>1$，并设
$Q_M(x)=\prod_i(x-x_i)$。

**命题 1。** 对每个 $F\in C^M([1,\infty))$，若
$\|F^{(M)}\|_\infty<\infty$ 且以下积分存在，则

$$
\boxed{
|\mathscr L_{m,M}(F)|
\le \frac{\|F^{(M)}\|_\infty}{M!}\,
\frac{(2M+1)!}
 {2^{M+1}\prod_{j=0}^M(k_j^2-(M+\tfrac12)^2)}.}
\tag{S2}
$$


本稿应用中的 $F$ 为紧支撑函数，所以存在性没有额外条件。

**证明。** 在不同节点 $x_i$ 上对 $F$ 作次数至多 $M-1$ 的 Lagrange 插值，记为 $I_F$。对任意 $x\ge1$，

$$
|F(x)-I_F(x)|\le
\frac{\|F^{(M)}\|_\infty}{M!}|Q_M(x)|.
$$


由于 $v\mapsto e^{-2v}$ 严格递减，而 $v\mapsto\cosh v$ 严格递增，
$A(e^{-2v})Q_M(\cosh v)$ 在整个正实轴上具有固定符号。
由 (S1)，

$$
\int_0^\infty e^{-mv}\sinh(v/2)
 |A(e^{-2v})Q_M(\cosh v)|\,dv
=|\mathscr L_{m,M}(x^M)|.
\tag{S3}
$$


这里 $Q_M$ 的首项系数为 1，其他项均由正交性消去。积分收敛的最坏指数为
$e^{-(m-M-1/2)v}$，而 $m\ge M+1$。

最后精确求 (S3)。多项式

$$
\frac{\sinh((M+\tfrac12)v)}{\sinh(v/2)}
=1+2\sum_{\ell=1}^M T_\ell(\cosh v)
$$


的次数为 $M$，首项系数为 $2^M$。因此

$$
\mathscr L_{m,M}(x^M)
=2^{-M}\sum_j a_j\frac{M+\tfrac12}{k_j^2-(M+\tfrac12)^2}.
$$


使用部分分式
$\sum_j a_j/(z-k_j^2)=(-1)^mP(z)/Q(z)$，以及

$$
P((M+\tfrac12)^2)
=\prod_{\ell=0}^{M-1}(M-\ell)(M+\ell+1)=(2M)!,
$$


得到带符号的精确式

$$
\boxed{
\mathscr L_{m,M}(x^M)
=(-1)^{m+M}
\frac{(2M+1)!}
 {2^{M+1}\prod_{j=0}^M(k_j^2-(M+\tfrac12)^2)}.}
\tag{S4}
$$


将其代入插值余项界即得 (S2)。证毕。

这一步无需知道 $x_i$ 是否集中在端点附近。全部零点在 $(1,\infty)$ 及其单纯性已足够；也没有对 $\sum_j a_j$ 逐项取绝对值。

## 3. 完整源的矩形轮廓表示

使用 [notes-even-band.md](notes-even-band.md) 的原周期源

$$
g_q(\theta)=f_q^{\rm ev}(\cos^2(\theta/2))
=\frac{H_q(\theta)}{2\cos(\theta/2)},\quad
H_q'(\theta)=-\tfrac12R_q(\cos(\theta/2)),\quad H_q(\pi)=0.
$$


该函数在 $[0,\pi]$ 的某个固定复邻域解析；$\theta=\pi$ 为可去奇点。
对全部实嵌入可同时选择这个邻域和 $C_N\|q\|_1$ 上界。
取固定且足够小的 $V>0$，使矩形 $[0,\pi]+i[0,V]$ 位于该邻域。

对 $I_k(q)=\int_0^\pi g_q(\theta)\cos(k\theta)\,d\theta$，沿矩形上移
$g_q(\theta)e^{ik\theta}$ 的积分，得到

$$
I_k(q)=
\int_0^V e^{-kv}\{-\operatorname{Im}g_q(iv)
+(-1)^k\operatorname{Im}g_q(\pi+iv)\}\,dv
+\mathcal H_k(q),
\tag{S5}
$$


其中

$$
|\mathcal H_k(q)|\le C_N\|q\|_1e^{-kV}.
$$


令

$$
D_{\epsilon,q}(v)=
-\operatorname{Im}g_q(iv)+\epsilon\operatorname{Im}g_q(\pi+iv),
\qquad \epsilon\in\{1,-1\}.
$$


实系数源满足 Schwarz 对称性，故 $D_{\epsilon,q}$ 是一个奇解析函数在实轴的限制。商
$D_{\epsilon,q}(v)/\sinh(v/2)$ 为偶解析函数。将它写成

$$
D_{\epsilon,q}(v)=\sinh(v/2)F_{\epsilon,q}(\cosh v).
\tag{S6}
$$


通过适当减小 $V$，$F_{\epsilon,q}$ 在 $[1,\cosh V]$ 的某个固定复邻域解析。
可选固定 $\rho>0$ 和 $C_N$，使

$$
\sup_{x\in[1,\cosh V]}
|F_{\epsilon,q}^{(j)}(x)|
\le C_N\|q\|_1 j!\rho^{-j}
\quad(j\ge0),
\tag{S7}
$$


同时适用于两个 $\epsilon$ 和全部实嵌入。这里没有把 $y=1$ 的局部 Taylor 级数扩展到整个原积分区间。

固定频带的所有 $k_j$ 同奇偶，因此 (S5) 给出同一源的精确分解

$$
\int_0^1f_q^{\rm ev}(y)r_{m,M}(y)
 \frac{dy}{\sqrt{y(1-y)}}
=
\int_0^V e^{-mv}A(e^{-2v})D_{(-1)^m,q}(v)\,dv
+\mathcal H_{m,M}(q),
\tag{S8}
$$


且

$$
|\mathcal H_{m,M}(q)|
\le C_N\|q\|_1\left(\sum_j|a_j|\right)e^{-mV}.
$$


## 4. 有限阶截断及其完整导数费用

不能假定存在固定的、同时解析又紧支撑的截断函数。
这里为每个 $M$ 选择一个仅要求 $C^M$ 的函数，并逐项支付导数费用。

固定
$a=\cosh(V/2)$、$b=\cosh V$、$\Delta=b-a>0$。令

$$
\chi_M(t)=
\begin{cases}
1,&t\le0,\\
1-c_M\displaystyle\int_0^t u^M(1-u)^M\,du,&0\le t\le1,\\
0,&t\ge1,
\end{cases}
\quad c_M=\frac{(2M+1)!}{(M!)^2}.
\tag{S9}
$$


则 $0\le\chi_M\le1$，且 $\chi_M\in C^M(\mathbb R)$；两端的
$1,\ldots,M$ 阶导数均为零。在 $0\le t\le1$ 上对
$\chi_M'=-c_Mt^M(1-t)^M$ 使用 Leibniz 公式，可得对 $1\le j\le M$，

$$
\|\chi_M^{(j)}\|_\infty
\le c_M(2M)^{j-1}
\le6^M(2M)^j.
\tag{S10}
$$


$j=0$ 也满足最后的宽松界，因为 $\|\chi_M\|_\infty\le1$。

定义

$$
\widetilde F_{\epsilon,q,M}(x)=
\begin{cases}
F_{\epsilon,q}(x),&1\le x\le a,\\
\chi_M((x-a)/\Delta)F_{\epsilon,q}(x),&a\le x\le b,\\
0,&x\ge b.
\end{cases}
\tag{S11}
$$


它在整个 $[1,\infty)$ 属于 $C^M$。由 (S7)、(S10) 和 Leibniz 公式，

$$
\frac{\|\widetilde F_{\epsilon,q,M}^{(M)}\|_\infty}{M!}
\le C_N\|q\|_1\,6^M\rho^{-M}
\sum_{j=0}^M\frac{(2M\rho/\Delta)^j}{j!}
\le C_N\|q\|_1 B_N^M,
\tag{S12}
$$


例如可以取
$B_N=\max\{1,6\rho^{-1}\exp(2\rho/\Delta)\}$。
这完整证明了指数级的导数费用，未将一个随 $M$ 增长的额外阶乘藏入常数。

(S11) 只是分析中使用的比较函数，不改变实际代数辅助数，
也不添加新的代数系数或有限处费用。

## 5. 新的全源有符号定理

**定理 2。** 对每个固定 $N$，存在常数 $C_N>0$、$B_N\ge1$、
$\eta_N>0$，使对所有整数 $m>M\ge1$、全部有理方向 $q$，
以及全部实嵌入，同时有

$$
\boxed{
\left|
\int_0^1 f_q^{\rm ev}(y)r_{m,M}(y)
\frac{dy}{\sqrt{y(1-y)}}
\right|
\le C_N\|q\|_1\left[
B_N^M\frac{(2M+1)!}
 {2^{M+1}\prod_{j=0}^M((m+2j)^2-(M+\tfrac12)^2)}
+\frac{e^{-\eta_Nm}}{M!}
 \left(\frac{(m+2M)^2}{2m}\right)^M
\right].}
\tag{S13}
$$


**证明。** 在 (S8) 中用 (S11) 替换 $F$，从而将竖边积分换成
$\mathscr L_{m,M}(\widetilde F)$。替换仅发生在 $v\ge V/2$；由于
$0\le\chi_M\le1$，其绝对误差至多
$C_N\|q\|_1(\sum_j|a_j|)e^{-mV/2}$。水平边项具有更强的指数衰减。
对 $\mathscr L(\widetilde F)$ 使用命题 1 和 (S12)，再用配套稿的精确系数界

$$
\sum_j|a_j|\le\frac1{M!}
\left(\frac{(m+2M)^2}{2m}\right)^M,
$$


即可取 $\eta_N=V/2$ 得到 (S13)。证毕。

对 N=12 的实际相邻奇偶凸混合
$\widehat r_{m,M}=\lambda r_{m,M}+(1-\lambda)r_{m+1,M}$，
$0<\lambda<1$，结论同样成立，只需将尾项的 $m+2M$ 换成
$m+2M+1$。主项仍使用 $m$ 的分母：第二个频带的各个分母因子只会更大。
因此 (S13) 是同一合法辅助数 $\widehat\beta_{m,M}$ 的全源误差界。

## 6. 精确指数率与尚未支付的算术费用

取 $M=\lfloor\varepsilon m\rfloor$，$0<\varepsilon<1$，定义

$$
I(\varepsilon)=
\int_0^\varepsilon
\log\{(1+2t)^2-\varepsilon^2\}\,dt,
$$


$$
\gamma_{\rm signed}(\varepsilon)
=2\varepsilon\{1-\log(2\varepsilon)\}
+\varepsilon\log2-\varepsilon\log B_N+I(\varepsilon),
\tag{S14}
$$


$$
\ell(\varepsilon)
=\varepsilon\{1-\log(2\varepsilon)
+2\log(1+2\varepsilon)\}.
$$


Stirling 与分母的 Riemann 和直接给

$$
\limsup_{m\to\infty}\frac1m\log
|\xi_q-\widehat\beta_{m,M}(q)|
\le
-\min\{\gamma_{\rm signed}(\varepsilon),
\eta_N-\ell(\varepsilon)\}.
\tag{S15}
$$


对足够小的 $\varepsilon$，第一项成为较小的正率，且

$$
\boxed{\gamma_{\rm signed}(\varepsilon)
=2\varepsilon\log(1/\varepsilon)
+\{2-\log(2B_N)\}\varepsilon+O(\varepsilon^2).}
\tag{S16}
$$


这比先前将全部频带逐项取绝对值的完整源界，严格恢复了一项
$\varepsilon\log(1/\varepsilon)$。不同于首个未消半权矩的形式渐近，
(S13)–(S16) 处理完整源和全部实嵌入；外点凸混合也没有损失该率。

若仍原样使用配套稿的权重分母证书
$64^M(2M+1)\binom{m+2M}{2M+1}$，其率为

$$
c(\varepsilon)=\varepsilon\log64+
(1+2\varepsilon)\log(1+2\varepsilon)
-2\varepsilon\log(2\varepsilon).
$$


这一证书仍大于本定理的保证率。事实上

$$
I(\varepsilon)\le
2\int_0^\varepsilon\log(1+2t)\,dt
=(1+2\varepsilon)\log(1+2\varepsilon)-2\varepsilon,
$$


故

$$
c(\varepsilon)-\gamma_{\rm signed}(\varepsilon)
\ge\varepsilon\log(32B_N)>0.
\tag{S17}
$$


(S17) 只比较这个具体旧证书与 (S13) 的保证率；它不是新辅助数真实分母的下界。
这个旧证书已被后续的单项式清整计算改进：一个新清整因子为
$2^{2M-1}\operatorname{odd}((2M+1)\binom{m+2M}{2M+1})$，其中
$\operatorname{odd}$ 表示奇数部分。因此 (S17) 只保留为旧证书的对照，
不将 $64^M$ 视为当前最好的算术费用。
新证书的宽松增长率在小 $\varepsilon$ 时为
$2\varepsilon\log(1/\varepsilon)+2\varepsilon+O(\varepsilon^2)$；
它与本定理保证率的首阶差仍为 $\varepsilon\log(2B_N)$。
这依旧是具体证书与误差上界的比较，不能转述为真实分母下界。
单项式基中的进一步约消和更精确的全源核估计仍可以改变此比较。
在同一对象的完整有限处费用及全部共轭范数预算完成之前，
不能将有符号解析改进称为整数范数已经闭合。


## 7. 无截断的全局 Laplace 表示

有限矩形不是全局解析延拓的极限。本节给出一个可以严格取无限高度的表示。
固定一个实嵌入；以下所有系数均取在该嵌入下。圆分源是实有理函数

$$
R(x)=\frac12\sum_a\frac{q_aU_a}{1-c_ax},\qquad |c_a|<1.
$$


其全部有限极点为实数，且不落在 $[-1,1]$；$c_a=0$ 项只产生常数。
在开半条带 $0<\Re\theta<\pi$、$\Im\theta>0$ 内，

$$
\Im\cos(\theta/2)=-\sin(\Re\theta/2)\sinh(\Im\theta/2)<0.
$$


因此 $R(\cos(\theta/2))$ 没有极点。取由原实区间延拓所得的
$H'=-R(\cos(\theta/2))/2$、$H(\pi)=0$，则
$g=H/(2\cos(\theta/2))$ 在此半条带全纯。

**命题 3。** 对每个整数 $k\ge0$，

$$
\boxed{
I_k(q)=\int_0^\infty e^{-kv}
 \{D_{1,q}(v)+(-1)^kD_{2,q}(v)\}\,dv,}
\tag{S18}
$$


其中几乎处处定义的实函数为

$$
D_{1,q}(v)=
\frac{1}{4\cosh(v/2)}
 \operatorname{PV}\int_0^v R_q(\cosh(u/2))\,du,
\tag{S19}
$$


$$
D_{2,q}(v)=
\frac{1}{4\sinh(v/2)}
 \int_0^v\Im R_q(-i\sinh(u/2))\,du.
\tag{S20}
$$


积分 (S18) 绝对收敛。$\operatorname{PV}$ 只在路径跨过正实极点时需要；
其上限恰等于极点位置的有限个值可以忽略。

**证明。** 先在 $[\delta,\pi]+i[0,V]$ 上使用 Cauchy 定理，
其中 $\delta>0$。沿右边界有

$$
H(\pi+iv)=-\frac i2\int_0^vR(-i\sinh(u/2))\,du.
$$


由于 $R(x)$ 在无穷远为常数加 $O(1/x)$，
$H(\pi+iv)=O_{N,q}(1+v)$。在充分高的水平线段上
$|\cos((u+iV)/2)|\ge\sinh(V/2)$，$R$ 一致有界；
水平延拓 $H$ 仅增加 $O_{N,q}(1)$。所以

$$
\sup_{0\le u\le\pi}|g(u+iV)|
 =O_{N,q}((1+V)e^{-V/2}).
$$


这证明水平边在 $V\to\infty$ 时消失，包括 $k=0$。
右边界的 $\cos((\pi+iv)/2)=-i\sinh(v/2)$ 给出 (S20)。

令 $\delta\downarrow0$。左边界可能遇到的有限个奇点为

$$
\nu_a=2\operatorname{arcosh}(1/c_a)>0
\quad(c_a>0\text{ 且相应留数非零}).
$$


$H$ 在每个 $\nu_a$ 的边界奇性均为对数型。
在其固定小邻域可以一致用
$C_{N,q}(1+|\log|v-\nu_a||)$ 控制 $|g(\delta+iv)|$；
无穷远的上界仍是 $C_{N,q}(1+v)e^{-v/2}$。
故可以对竖边积分应用支配收敛。

由半条带内部趋近左边界时，$x=\cos(\theta/2)$ 从下半平面趋近
$x=\cosh(v/2)$。在每个实简单极点附近，有理函数的边界分布可写成

$$
R(x-i0)=\operatorname{PV}R(x)
 +i\pi\operatorname{Res}_{x=s}R\ \delta_s(x).
$$


而 $dH(iv)/dv=-iR(\cosh(v/2)-i0)/2$。
留数项因此只改变 $H$ 的实部；它不改变
$\Im H(iv)$。初值 $H(0)$ 为实数，故

$$
-\Im H(iv)=\frac12
 \operatorname{PV}\int_0^vR(\cosh(u/2))\,du.
$$


除以实数 $2\cosh(v/2)$ 即得 (S19)。轮廓的方向与 (S5) 相同，
取实部得到 (S18)。所有对数奇点可积，两端的估计也证明绝对收敛。证毕。

这里分布式仅是局部对数原函数边界值的简写，也可以直接使用
$\log(v-\nu_a-i0)$ 验证：跨过极点产生的实常数跳跃不贡献左边界虚部。

若写 $R(x)=A(x^2)+xB(x^2)$，则 (S20) 的被积函数直接等于

$$
\Im R(-i\sinh(u/2))
 =-\sinh(u/2)B(-\sinh^2(u/2)).
\tag{S21}
$$


(S19)–(S21) 完全由有理源决定，没有把 $H(0)$ 或新的周期常数当作代数系数。
$k=0$ 的特例给出
$\xi_q=\int_0^\infty(D_{1,q}+D_{2,q})\,dv$。
假设 $\xi_q=0$ 只给这一项实际积分约束，不能无证明地将
整个 $D_{1,q}+D_{2,q}$ 置零。

对固定频带，令 $\epsilon=(-1)^m$，并在 $x>1$ 上定义

$$
F_{\epsilon,q}(x)=
\frac{D_{1,q}(\operatorname{arcosh}x)
 +\epsilon D_{2,q}(\operatorname{arcosh}x)}
 {\sinh(\operatorname{arcosh}x/2)}.
$$


则有完全无水平余项的身份

$$
\boxed{
\int_0^1 f_q^{\rm ev}(y)r_{m,M}(y)
 \frac{dy}{\sqrt{y(1-y)}}
 =\mathscr L_{m,M}(F_{(-1)^m,q}).}
\tag{S22}
$$


$F$ 在 $x=1$ 可去且解析；在无穷远为
$O_{N,q}((1+\log x)/x)$。其可能的正轴内点奇性位于

$$
s_a=\cosh\nu_a=2/c_a^2-1>1,
\tag{S23}
$$


且均为可积的对数奇性。与 (S7) 的局部解析函数相比，
(S22) 是同一函数的真实全局边界延拓，不能假设它在 (S23) 仍有有界高阶导数。

## 8. N=12 的精确全局密度及不可忽略的内点奇性

令

$$
a=\frac{q_1+q_5}{2},\quad
b=\frac{\sqrt3(q_1-q_5)}4,\quad
R_q(x)=\frac{a+bx}{1-\frac34x^2}.
$$


对 $v>0$ 设 $w=\sinh(v/2)$、$z=\cosh(v/2)$、$t=\tanh(v/2)$。
直接换元 $t=\tanh(u/2)$ 和 $w=\sinh(u/2)$ 给

$$
\operatorname{PV}\int_0^v
 \frac{du}{1-\frac34\cosh^2(u/2)}
 =2\log\left|\frac{1+2t}{1-2t}\right|,
$$


$$
\operatorname{PV}\int_0^v
 \frac{\cosh(u/2)\,du}{1-\frac34\cosh^2(u/2)}
 =\frac4{\sqrt3}
  \log\left|\frac{1+\sqrt3w}{1-\sqrt3w}\right|.
\tag{S24}
$$


右边界则有

$$
\int_0^v\Im R_q(-i\sinh(u/2))\,du
=-\frac{8b}{\sqrt3}
 \{\arctan(\sqrt3z)-\pi/3\}.
\tag{S25}
$$


因而对于 $x>1$，记

$$
L_A(x)=
\log\left|
\frac{1+2\sqrt{(x-1)/(x+1)}}
     {1-2\sqrt{(x-1)/(x+1)}}\right|,
\quad
L_B(x)=
\log\left|
\frac{1+\sqrt{3(x-1)/2}}
     {1-\sqrt{3(x-1)/2}}\right|,
$$


得到

$$
\boxed{\begin{aligned}
F_{\epsilon,q}(x)
={}&\frac{aL_A(x)}{\sqrt{x^2-1}}
 +\frac{2bL_B(x)}{\sqrt3\sqrt{x^2-1}}\\
&-\epsilon\frac{4b}{\sqrt3(x-1)}
 \left\{\arctan\sqrt{\frac{3(x+1)}2}-\frac\pi3\right\}.
\end{aligned}}
\tag{S26}
$$


这些商在 $x=1$ 的极限均存在，并有解析延拓。
在唯一的正实源奇点 $s=5/3$ 处，
$L_A(x)=-\log|x-s|+O(1)$、
$L_B(x)=-\log|x-s|+O(1)$，
而 $\sqrt{s^2-1}=4/3$。由于
$a+2b/\sqrt3=q_1$，有精确主奇性

$$
\boxed{
F_{\epsilon,q}(x)
=-\frac{3q_1}{4}\log|x-\tfrac53|+O_{q}(1).}
\tag{S27}
$$


它与频带奇偶 $\epsilon$ 无关。另一个实嵌入将
$\sqrt3$ 换为 $-\sqrt3$，所以系数变为 $-3q_5/4$。
这也说明：对两个频带取凸组合虽然能满足真实的外点余项约束，
不能仅因奇偶不同而宣称全局源的内点对数奇性相消。

N=12 的外点约束在这里也可精确对照。
令 $s_y=4/3$、$\nu=\log3$。由逆算子公式

$$
\sqrt{s_y-1}\,P(s_y)
 =\int_1^{s_y}
   \frac{r(y)-1}{2y\sqrt{y-1}}\,dy
 =\int_0^\nu
   \frac{r(\cosh^2(v/2))-1}{2\cosh(v/2)}\,dv.
\tag{S28}
$$


其中

$$
r(\cosh^2(v/2))
=\frac12\{e^{mv}A(e^{2v})+e^{-mv}A(e^{-2v})\}.
$$


因此 $P(s_y)=0$ 约束同时涉及增长与衰减两个分量；
它并不直接断言 (S22) 中的对数奇性项为零。

## 9. 正测度的二类 Cauchy 核

令 $Q_M$ 如 §2，$\varsigma=(-1)^{m+M}$，并定义正测度

$$
d\mu_{m,M}(v)=
\varsigma e^{-mv}A(e^{-2v})Q_M(\cosh v)\sinh(v/2)\,dv\ge0.
\tag{S29}
$$


由 (S4)，其总质量为

$$
\mu_{m,M}([0,\infty))
=\frac{(2M+1)!}
 {2^{M+1}\prod_j(k_j^2-(M+\frac12)^2)}
=:\mathcal M_{m,M}.
\tag{S30}
$$


**命题 4。** 对 $z\in\mathbb C\setminus[1,\infty)$，

$$
\boxed{
\mathscr L_{m,M}\!\left(\frac1{z-x}\right)
=\frac{\varsigma}{Q_M(z)}
 \int_0^\infty\frac{d\mu_{m,M}(v)}{z-\cosh v}.}
\tag{S31}
$$


因而

$$
\left|\mathscr L_{m,M}\!\left(\frac1{z-x}\right)\right|
\le\frac{\mathcal M_{m,M}}
 {|Q_M(z)|\operatorname{dist}(z,[1,\infty))}.
\tag{S32}
$$


**证明。** 有恒等分解

$$
\frac1{z-x}
=\frac{Q_M(z)-Q_M(x)}{Q_M(z)(z-x)}
 +\frac{Q_M(x)}{Q_M(z)(z-x)}.
$$


第一项作为 $x$ 的函数为次数至多 $M-1$ 的多项式，故被 (S1) 消去。
第二项代入 (S29) 得 (S31)，正测度及总质量再给 (S32)。证毕。

还可定义上半平面的对数二类函数

$$
J_{m,M}(z)=\mathscr L_{m,M}(\log(z-x)),\qquad \Im z>0,
$$


使用 $\Im(z-x)>0$ 的对数分支。其导数为 (S31)，且
$J_{m,M}(iT)\to0$ 当 $T\to\infty$：
减去常数 $\log(iT)$ 后使用支配收敛及 $\mathscr L(1)=0$ 即可。
因此

$$
J_{m,M}(z)=
-\varsigma\int_z^{i\infty}
 \frac1{Q_M(t)}
 \left\{\int_0^\infty\frac{d\mu_{m,M}(v)}{t-\cosh v}\right\}dt.
\tag{S33}
$$


路径取在上半平面内。实部边界值给
$\mathscr L(\log|s-x|)$，包括 $s>1$；原积分的对数奇性可积。

(S31)–(S33) 是不损失 $\ell^1$ 的全局精确式，但 (S32)
不能直接取 $z=s+i0$ 且 $s>1$。此时
$\operatorname{dist}(z,[1,\infty))\to0$，
还必须控制二类函数的主值边界与 $Q_M$ 的真实行为。
当 $s$ 恰是 $Q_M$ 的零点时，(S31) 的分母零点由分子相应消去：
分子在 $s$ 的主值为
$\varsigma\mathscr L(Q_M(x)/(s-x))=0$，
因为商是次数 $M-1$ 的多项式。
这解释了代数公式本身没有凭空产生新极点，却不提供统一的定量下界。

对于实际 (S26)，系数 $1/\sqrt{x^2-1}$ 和反正切项也必须与
对数项一起纳入全源估计。只估计一个抽出的 $\log|x-5/3|$
不能代替估计原辅助数。本节建立了合法的全局二类核接口，
没有声称已完成其内割线的指数界。

## 10. 一般 N 的实际凸修复接口

[notes-general-filter.md](notes-general-filter.md) 的全局外点修复定理
给出一般固定 N≥3 的有限个频带的有理正凸组合；
频带数只依赖 N。它精确满足全部外点约束，使
$1-\widehat r=A_{\rm ev}[EH]$，从而得到原固定数域的真实辅助数
$\widehat\beta=\int_0^1U_q^{\rm ev}(x)H(x^2)\,dx$。

(S13) 对每个频带和全部实嵌入成立，故对该正凸组合直接取加权和，
无需乘以凸系数的绝对值总和以外的额外解析因子；该总和恰为 1。
一般 N 因而得到同样首项为
$2\varepsilon\log(1/\varepsilon)$ 的实际全源保证率。
最高次数与公共基准阶的比值仅为依赖 N 的常数。
凸权重的全部有限处费用仍须在同一对象上计入。


## 11. 常数源的无截断 Stieltjes 定理

这一节对完整源 $R(x)=C$ 给出比 (S13) 更强、没有未知指数常数的结论。
此时 (S19)–(S20) 为
$D_1(v)=Cv/(4\cosh(v/2))$、$D_2(v)=0$，所以

$$
F(x)=\frac{C\,\operatorname{arcosh}x}{2\sqrt{x^2-1}}
=\frac C2\int_1^\infty
 \frac{dt}{\sqrt{t^2-1}(t+x)}.
\tag{S34}
$$


第二个身份由 $t=\cosh u$ 后直接积分得到，对 $x>1$ 成立并在 $x=1$ 连续。

**定理 5。** 对所有整数 $m>M\ge1$，若 $C\ne0$，则完整源误差满足

$$
\boxed{
0<\frac{(-1)^m}{C}\,
 \mathscr L_{m,M}(F)
\le
\frac{(M!)^2}
 {4\prod_{j=0}^M((m+2j)^2-(M+\tfrac12)^2)}.}
\tag{S35}
$$


**证明。** 由 (S31)，对每个 $t\ge1$，

$$
\mathscr L_{m,M}\!\left(\frac1{t+x}\right)
=(-1)^m
\frac{\displaystyle\int_0^\infty
 \frac{d\mu_{m,M}(v)}{t+\cosh v}}
 {\displaystyle\prod_{i=1}^M(t+x_i)}.
\tag{S36}
$$


分子严格为正，故 (S34) 给出 (S35) 的严格符号。
使用 $x_i>1$、$\cosh v\ge1$，再用 (S30)，有

$$
|\mathscr L(F)|
\le\frac{|C|}{2}\mathcal M_{m,M}
 \int_1^\infty
 \frac{dt}{\sqrt{t^2-1}(t+1)^{M+1}}.
$$


令 $t=\cosh u$，并使用基本 beta 积分，可得

$$
\int_1^\infty
 \frac{dt}{\sqrt{t^2-1}(t+1)^{M+1}}
=\frac{2^M(M!)^2}{(2M+1)!}.
\tag{S37}
$$


将 (S30) 代入即得右端系数 $1/4$。所有交换积分都由绝对收敛保证。证毕。

若 $M=\lfloor\varepsilon m\rfloor$，(S35) 的保证率为

$$
\gamma_{\rm const}(\varepsilon)
=2\varepsilon(1-\log\varepsilon)+I(\varepsilon).
\tag{S38}
$$


它恰等于 (S14) 形式上取 $B=1/2$ 的率。
这里 $B=1/2$ 是从完整 Stieltjes 源实际证明出来的，并非把
(S12) 中的截断常数擅自改小。对于 N=4，$C=q/2$ 且源周期为
$2CG$，其中 $G=\sum_{n\ge0}(-1)^n/(2n+1)^2$。
因此 (S35) 也给出该 Catalan 源的全部阶数非零误差与定量界。
一般 N 的非零原方向通常不能使 $R_q$ 成为常数，
不能将这一个源族的结论冒充一般 N 的完整估计。

## 12. 全部圆分源的两条割线表示

(S34) 的负轴 Stieltjes 结构可以扩展到全部有理源；
正轴部分则必须保留主值边界。下面给出单个简单分式的完整公式，
因而能够线性相加处理任意原方向。

取 $R(x)=C/(1-cx)$，其中 $C,c$ 为实数、$0<|c|<1$。设

$$
r=|c|,\quad s=\sqrt{1-c^2},\quad \delta_c=\operatorname{sgn}(c),
\quad b_c=2/c^2-1.
$$


对 $t>1$ 定义

$$
\ell_c(t)=
\log\left|
 \frac{s+r\sqrt{(t-1)/2}}{s-r\sqrt{(t-1)/2}}
 \right|.
$$


固定频带奇偶 $\epsilon$。定义实密度

$$
\rho_{+,c}(t)=
\begin{cases}
\displaystyle\frac{C}{s\sqrt{t^2-1}},&c>0,\ t>b_c,\\
0,&\text{其他情况},
\end{cases}
\tag{S39}
$$


$$
\begin{aligned}
\rho_{-,c,\epsilon}(t)
={}&-\frac{C}{2s\sqrt{t^2-1}}
 \left\{1+\frac{2\delta_c}{\pi}
  \arctan\!\left(\frac r s\sqrt{\frac{t+1}{2}}\right)\right\}\\
&+\epsilon\frac{C\delta_c}{2\pi s(t+1)}\,\ell_c(t).
\end{aligned}
\tag{S40}
$$


若 $c=0$，则直接定义 $\rho_{+,0}=0$、
$\rho_{-,0,\epsilon}(t)=-C/(2\sqrt{t^2-1})$。

**命题 6。** $F_{\epsilon}$ 在 $x=1$ 附近的解析元素，具有如下
Cauchy 表示：

$$
\boxed{
F_\epsilon(z)=
\int_1^\infty\frac{\rho_{+,c}(t)}{t-z}\,dt+
\int_1^\infty\frac{\rho_{-,c,\epsilon}(t)}{-t-z}\,dt.}
\tag{S41}
$$


当 $c>0$ 时，其定义域去掉 $[b_c,\infty)$ 与 $(-\infty,-1]$；
当 $c<0$ 时，正割线消失。对于实际 $x>1$ 的全局源 (S22)，
应取 (S41) 从上半平面趋近的实部。

**证明。** 写
$R(x)=C(1+cx)/(1-c^2x^2)$，按 (S24)–(S25) 的相同换元。
设 $W=\sqrt{(z-1)/2}$、$Z=\sqrt{(z+1)/2}$，
在 $z=1$ 附近取一致分支，并令 $\sqrt{z^2-1}=2WZ$。得到

$$
\begin{aligned}
F_\epsilon(z)
={}&\frac{C}{2s\sqrt{z^2-1}}
 \left\{
 \log\frac{s+W/Z}{s-W/Z}
 +\delta_c\log\frac{s+rW}{s-rW}
 \right\}\\
&-\epsilon\frac{C\delta_c}{s(z-1)}
 \left\{\arctan(rZ/s)-\arctan(r/s)\right\}.
\end{aligned}
\tag{S42}
$$


所有在 $z=1$ 的表面奇点都可去。对 $t>b_c$，
两个对数从上半平面取边界值时的虚部均为 $\pi$；
反正切项为实数。因此正割线的跳跃除以 $2\pi i$ 正是
(S39)：$c<0$ 时两个跳跃严格相消。

对 $z=-t+i0$，有
$\sqrt{z^2-1}=-\sqrt{t^2-1}$，
$W=i\sqrt{(t+1)/2}$、$Z=i\sqrt{(t-1)/2}$。
第一对数的虚部为 $\pi$，第二对数为纯虚数
$2i\arctan((r/s)\sqrt{(t+1)/2})$。
此外

$$
\Im\arctan\!\left(i\frac r s\sqrt{\frac{t-1}{2}}+0^+\right)
=\frac12\ell_c(t).
$$


故负割线的上边界虚部除以 $\pi$ 等于 (S40)。
负割线端点只有可积的平方根奇性，$\pm b_c$ 处只有可积的
对数奇性；无穷远为 $O(\log|z|/|z|)$。
对围住两条割线的截断 Cauchy 轮廓取极限，所有小圆与大圆项消失，
遂得 (S41)。$c=0$ 是 (S34) 的直接重写。证毕。

令

$$
K_{m,M}(z)=\mathscr L_{m,M}((z-x)^{-1}).
$$


(S41) 给出同一个完整源的精确二类积分：

$$
\boxed{\begin{aligned}
\mathscr L_{m,M}(F_\epsilon)
=\lim_{\delta\downarrow0}\Re\bigg\{&
\int_1^\infty\rho_{+,c}(t)K_{m,M}(t-i\delta)\,dt\\
&+\int_1^\infty\rho_{-,c,\epsilon}(t)
 K_{m,M}(-t-i\delta)\,dt\bigg\}.
\end{aligned}}
\tag{S43}
$$


先固定 $\delta>0$，Fubini 由绝对收敛成立；
再使用原源的局部可积对数上界取边界极限。
(S43) 有意保留这个明确顺序，未将两层相交主值积分任意交换。

正割线在原圆分源中还有更简单的表达。原项为
$C_a=q_aU_a/2$、$c_a=\cos(2\pi a/N)$。
在指定嵌入下，$a\in I_N$ 给
$\sqrt{1-c_a^2}=\sin(2\pi a/N)>0$，所以

$$
\boxed{
\rho_{+,q}(t)=
\frac{1}{2\sin(2\pi/N)\sqrt{t^2-1}}
 \sum_{\substack{a\in I_N,\ c_a>0\\2/c_a^2-1<t}}q_a.}
\tag{S44}
$$


这是分段常数除以 $\sqrt{t^2-1}$ 的真实跳跃密度。
该式在其他实嵌入下应先作用于源的全部代数系数再重新取实平方根；
不能把指定嵌入的三角正号约定当作周期的 Galois 作用。

负割线已经可以获得不含截断常数的全部阶界。

**推论 7。** 对每个固定圆分源族，存在 $C_N>0$，对全部方向、
全部实嵌入和全部 $m>M\ge1$，

$$
\left|
\int_1^\infty\rho_{-,q,(-1)^m}(t)K_{m,M}(-t)\,dt
\right|
\le C_N\|q\|_1\,\mathcal M_{m,M}
 \frac{2^{-M}}{\sqrt{M+1}}.
\tag{S45}
$$


**证明。** 由 (S36)，

$$
|K_{m,M}(-t)|\le
\frac{\mathcal M_{m,M}}{(t+1)^{M+1}}.
$$


(S40) 在 $t=1$ 附近为 $O_{N,q}((t-1)^{-1/2})$；
其余有限奇点为可积对数型，且
$\int_1^\infty|\rho_-(t)|(t+1)^{-2}dt<\infty$。
选择固定小 $\eta>0$，使 $[1,1+\eta]$ 不含这些内点奇性。
这一段上有

$$
\int_1^{1+\eta}
 \frac{(t-1)^{-1/2}}{(t+1)^{M+1}}dt
\le
2^{-M-1/2}B(1/2,M+1/2)
\le C\,2^{-M}(M+1)^{-1/2}.
$$


其余一段可以取出
$(2+\eta)^{-(M-1)}$ 并使用上述带权可积性；
几何衰减吸收 $\sqrt{M+1}$，得到同样的上界。证毕。

因此未知的高阶费用现在可以精确定位到 (S43) 的正割线主值，
而不是把完整源的所有部分统一放进一个较大的 $B_N^M$。
若给定源根本没有正割线，(S45) 已经是它的完整无截断界。
若存在正割线，必须继续估计这一实际主值，不能省去它。

## 13. N=12 的合法分布重选源

Lobachevsky 函数的绝对收敛 Fourier 级数直接给分布身份

$$
\sum_{j=0}^{d-1}\Lambda(\theta+j\pi/d)
=\frac1d\Lambda(d\theta).
\tag{S46}
$$


取 $\theta=\pi/12$、$d=2,3$，并用
$\Lambda(\pi-\theta)=-\Lambda(\theta)$，得到

$$
\Lambda(\pi/12)-\Lambda(5\pi/12)
=\frac12\Lambda(\pi/6),
$$


$$
\Lambda(\pi/12)+\Lambda(5\pi/12)
=\frac43\Lambda(\pi/4)=\frac23G.
\tag{S47}
$$


因此原 N=12 的同一个归一化周期为

$$
\xi_q=4\{q_1\Lambda(\pi/12)+q_5\Lambda(5\pi/12)\}
=\frac43(q_1+q_5)G+(q_1-q_5)\Lambda(\pi/6).
$$


$R=1/2$ 的源周期是 $G$，
$R=1/(2(1-x/2))$ 的源周期是 $4\Lambda(\pi/6)/\sqrt3$。
故可将原源合法地改写为

$$
\boxed{
R_q^*(x)=\frac23(q_1+q_5)
+\frac{\sqrt3(q_1-q_5)}{8(1-x/2)}.}
\tag{S48}
$$


这是使用已证明的分布式改变积分表示，没有对一个未知的实周期关系施加
Galois 共轭。共同多项式现在可以取

$$
E^*(y)=1-y/4,\quad
U_q^*(x)=\frac23(q_1+q_5)(1-x^2/4)
 +\frac{\sqrt3(q_1-q_5)}8(1+x/2).
\tag{S49}
$$


于是相同的逆算子、真实代数配对和有理外点凸修复均可应用，
外点从 $4/3$ 改为 $4$。正割线阈值从 $5/3$ 改为 $7$，
而负割线依旧始于 $-1$。每个实际辅助数仍属于 $\mathbb Q(\sqrt3)$。

在两个实嵌入下，新的周期极限分别为

$$
\frac43(q_1+q_5)G
 \mathbin{\pm}(q_1-q_5)\Lambda(\pi/6).
$$


关于 $(q_1+q_5,q_1-q_5)$ 的两行矩阵行列式为
$-\frac83G\Lambda(\pi/6)\ne0$。
由全部嵌入上的实际逼近，充分大阶的代数映射依旧可逆，
从而全部非零方向同时非零。这里仅使用两个单周期的正性。

(S48) 改善了真实源的割线位置，(S45) 完整控制其负割线部分。
剩余正割线的二类主值与新外点修复的全部有限处费用仍必须计算；
不能把阈值变大直接等同于整数范数预算已经闭合。


## 14. 全部核零点的显式局限区间

本节把 §1 的定性实根定理加强为一个足以分开正割线的定量结论。
仍令 $u_i=e^{-2v_i}$、$x_i=\cosh v_i$。

**定理 8。** 若 $m>5M$，则

$$
\boxed{
1<x_i< b_{m,M}:=\frac{m-M}{m-5M}
\quad(1\le i\le M).}
\tag{S50}
$$


**证明。** 写 $t=e^{-v}$、$t_i=e^{-v_i}$。直接代数计算给

$$
\frac{t^2-t_i^2}{x-x_i}
=-\frac{2tt_i(t+t_i)}{1-tt_i}
=:-h_i(v),\qquad x=\cosh v.
$$


因此

$$
A(e^{-2v})=(-1)^M a_M Q_M(x)\prod_i h_i(v).
$$


(S1) 表明 $Q_M$ 是 $[1,\infty)$ 上的普通正交多项式，
其正权为

$$
\omega(x)=
\frac{e^{-mv}}{2\cosh(v/2)}\prod_{i=1}^M h_i(v),
\qquad x=\cosh v.
\tag{S51}
$$


虽然这个权使用了已经存在的零点，它是一个固定的正权，
而正交性是由 (S1) 直接得出的，故没有反向假设零点位置。
各因子满足

$$
\frac{d}{dv}\log h_i(v)
=-1-\frac{t}{t+t_i}-\frac{tt_i}{1-tt_i}<-1.
$$


设 $\alpha=m+M$，参考权为 $\omega_0(x)=x^{-\alpha}$。
由于 $d(\log x)/dv=\tanh v$，有

$$
\frac d{dv}\log\frac{\omega(x)}{\omega_0(x)}
<
-\alpha(1-\tanh v)-\frac12\tanh(v/2)<0.
\tag{S52}
$$


这里 $m>5M$ 保证参考权具有所需的 $2M$ 阶矩。

为完整说明 (S52) 的零点含义，考虑
$\omega_\lambda=\omega_0\exp(\lambda\psi)$，
$\psi=\log(\omega/\omega_0)$、$0\le\lambda\le1$。
其 $M$ 次首一正交多项式记为 $p_\lambda$，第 $j$ 个零点记为
$x_j(\lambda)$。令
$q_j(x)=p_\lambda(x)/(x-x_j(\lambda))$。
对正交身份求导，并使用次数 $2M-2$ 的高斯求积身份，
或者直接使用 Lagrange 基的正交性，得到

$$
x_j'(\lambda)=
\frac{\displaystyle\int
 (x-x_j)q_j(x)^2
 \{\psi(x)-\psi(x_j)\}\omega_\lambda(x)\,dx}
 {\displaystyle\int q_j(x)^2\omega_\lambda(x)\,dx}.
\tag{S53}
$$


一种直接核查是：
$\int p_\lambda q_j\omega_\lambda=0$；
$\partial_\lambda p_\lambda$ 的次数至多 $M-1$；
其与 $q_j$ 的内积只取出在 $x_j$ 的值
$-p_\lambda'(x_j)x_j'$，归一化恰给分母
$\int q_j^2\omega_\lambda$。减去常数 $\psi(x_j)$ 不改变分子。
由于 $\psi$ 严格递减，(S53) 严格为负。
在无穷远 $\psi(x)=O(1+\log x)$，而 $m>5M$ 保证参考权的
$2M$ 阶矩及其含这个对数的导数均可积；原点端 $x=1$ 没有奇性。
故上述矩可微和零点变分均合法。
因此 $Q_M$ 的各个零点严格小于参考权的对应零点。

现在估计参考零点。置 $u=1-1/x$。
若 $p_M^{(0)}(x)$ 是参考首一多项式，则
$(1-u)^M p_M^{(0)}((1-u)^{-1})$ 对权

$$
(1-u)^\beta\,du,\qquad 0<u<1,\quad
\beta=\alpha-2M-1=m-M-1>0
$$


正交于全部次数小于 $M$ 的多项式。
这是因为参考测试项 $x^j$ 变成
$(1-u)^{M-1-j}$ 乘上该公共权。

为避免只引用未知的 Jacobi 零点界，直接使用其递推矩阵。
多项式

$$
p_k(u)=\frac{(-1)^k}{k!}(1-u)^{-\beta}
 \frac{d^k}{du^k}\{u^k(1-u)^{k+\beta}\}
$$


由分部积分正交，首项系数为
$\binom{2k+\beta}{k}$，平方范数为
$(2k+\beta+1)^{-1}$。
最后一个身份也可直接验证：把 $k$ 阶导数转移到 $p_k$，
得到首项系数乘以 $B(k+1,k+\beta+1)$。
其首一形式的次项系数为 $-k^2/(2k+\beta)$。
由首项和次项系数计算，标准正交递推的对角、次对角系数为

$$
B_k=\frac12\left\{1-\frac{\beta^2}
 {(2k+\beta)(2k+\beta+2)}\right\},
$$


$$
A_k=\frac{k(k+\beta)}
 {(2k+\beta)\sqrt{(2k+\beta-1)(2k+\beta+1)}}\quad(k\ge1).
$$


它们满足

$$
B_k\le\frac{2k+1}{\beta+1},\qquad
A_k<\frac{k}{\beta+1}.
$$


$M$ 阶 Jacobi 矩阵的每个行和均小于 $4M/(\beta+1)$。
其特征多项式就是该 $M$ 次正交多项式，故其最大零点满足

$$
u_{\max}<\frac{4M}{\beta+1}=\frac{4M}{m-M}<1.
$$


换回 $x=(1-u)^{-1}$，并使用严格的零点比较，得到 (S50)。证毕。

(S50) 给出 $x_{\max}=1+O(M/m)$，或
$v_{\max}=O(\sqrt{M/m})$。
它没有断言正测度 $\mu$ 的支撑缩到这个区间：
$\mu$ 的支撑仍然延伸至无穷远。下一节独立支付这部分尾部。

## 15. 全正割线的 Hilbert 主值估计

设完整源的正割线起于固定 $s_0>1$，且

$$
|\rho_+(s)|\le\frac{C_N\|q\|_1}{\sqrt{s^2-1}}\,
 \mathbf1_{\{s\ge s_0\}}.
$$


这包含 (S44) 的所有阶梯密度。令 $m>5M$，并选择

$$
b_{m,M}\le b_*<B<s_0,
$$


其中 $b_*,B$ 可以固定在所考察的阶数子族上。

**定理 9。** (S43) 的全部正割线部分 $\mathcal E_+$ 满足

$$
\boxed{\begin{aligned}
|\mathcal E_+|
\le C_{N,b_*,B,s_0}\|q\|_1\,(s_0-b_*)^{-M}
\bigg\{\mathcal M_{m,M}
+\frac{\sum_j|a_j|}{2^M\sqrt{m-M}}\,
 e^{-(m-M)\operatorname{arcosh}B}\bigg\}.
\end{aligned}}
\tag{S54}
$$


它估计整个正割线的真实主值，不需要逐点控制该 Hilbert 变换。

**证明。** 将 (S29) 推前为 $x=\cosh v$ 上的正测度。
其密度为

$$
f_\mu(x)=
\frac{\varsigma e^{-mv}A(e^{-2v})Q_M(x)}
 {2\cosh(v/2)}\ge0.
$$


将 $\mu$ 分为 $x\le B$ 的主体与 $x>B$ 的尾部。
对 $s\ge s_0$，主体的 Cauchy 变换没有奇性，且

$$
\left|\int_{1}^{B}\frac{d\mu(x)}{s-x}\right|
\le\frac{\mathcal M_{m,M}}{s-B}.
$$


(S50) 还给出 $Q_M(s)\ge(s-b_*)^M$。
故主体对 (S43) 的贡献至多

$$
C_N\|q\|_1\mathcal M_{m,M}(s_0-b_*)^{-M}
 \int_{s_0}^\infty
 \frac{ds}{\sqrt{s^2-1}(s-B)}.
$$


最后一个积分有限并与 $m,M$ 无关。

尾部必须另外估计。因为 $x>B>b_{m,M}>x_i>1$，
有 $0<Q_M(x)\le(x-1)^M$。因此

$$
f_\mu(x)\le
\frac{\sum_j|a_j|}{2\cosh(v/2)}
 e^{-mv}(\cosh v-1)^M.
$$


使用 $\cosh v-1\le e^v/2$ 及
$\sinh v/\cosh^2(v/2)=2\tanh(v/2)\le2$，
可直接平方积分得

$$
\boxed{
\|f_\mu\mathbf1_{\{x>B\}}\|_{L^2(dx)}
\le
\frac{\sum_j|a_j|}{2^{M+1}\sqrt{m-M}}\,
 e^{-(m-M)\operatorname{arcosh}B}.}
\tag{S55}
$$


另一方面，

$$
\left\|\frac{\rho_+(s)}{Q_M(s)}
 \mathbf1_{\{s\ge s_0\}}\right\|_2
\le C_{N,s_0}\|q\|_1(s_0-b_*)^{-M}.
$$


把两个函数以零延拓到实轴。
主值算子 $Hf(s)=\operatorname{PV}\int f(x)/(s-x)\,dx$
在 $L^2(\mathbb R)$ 上的范数为 $\pi$：
在 Fourier 侧，其乘子是 $-i\pi\operatorname{sgn}(\xi)$，
由 Plancherel 得到该界。其带虚部的正则化同样一致有界，
实部收敛于 $Hf$。对 (S43) 的尾部应用这个 $L^2$ 界与
Cauchy–Schwarz，再用 (S55)，即可得到 (S54) 的第二项。
这里 $Q_M$ 的全部零点与 $[s_0,\infty)$ 保持正距离，且
$|Q_M(s-i\delta)|\ge Q_M(s)>0$。因此
$g_\delta(s)=\rho_+(s)/Q_M(s-i\delta)$ 在 $L^2$ 中趋于实函数
$g(s)=\rho_+(s)/Q_M(s)$。尾部的正则 Cauchy 变换同时在 $L^2$ 中
趋于 $Hf_\mu+i\pi f_\mu$。两者的积分乘积因而趋于
$\int gHf_\mu+i\pi\int gf_\mu$，取实部只留下
$\int gHf_\mu$，不存在漏掉的实留数项。
这同时证明所用主值极限存在，而非只作形式估计。证毕。

结合 (S45)，对一般固定源的同一个频带，完整误差现在满足

$$
\boxed{\begin{aligned}
|\mathscr L_{m,M}(F_{(-1)^m,q})|
\le C\|q\|_1\bigg\{&
\mathcal M_{m,M}
 \left[\frac{2^{-M}}{\sqrt{M+1}}+(s_0-b_*)^{-M}\right]\\
&+\frac{\sum_j|a_j|}{2^M\sqrt{m-M}}\,
 (s_0-b_*)^{-M}
 e^{-(m-M)\operatorname{arcosh}B}\bigg\}.
\end{aligned}}
\tag{S56}
$$


若正割线不存在，后两项直接删去。
(S56) 包括全部内点对数奇性、全部负割线，以及正测度的真实无穷尾部。
它没有有限阶截断的导数费用，也没有在主项支付 $\ell^1$。

## 16. N=12 重选源的明确全阶解析率

将 §13 的实际源 $R_q^*$ 代入 (S56)。此时 $s_0=7$。
取 $M=\lfloor\varepsilon m\rfloor$、$0<\varepsilon\le1/10$，
在充分大阶 $M\ge1$ 时有
$b_{m,M}\le9/5$。固定 $b_*=9/5$、$B=4$，
则 $s_0-b_*=26/5>2$。

所以 (S56) 的正割线主体比负割线主体更快。
尾部的衰减率至少为

$$
(1-\varepsilon)\operatorname{arcosh}4
+\varepsilon\log\{2(26/5)\}-\ell(\varepsilon).
$$


该尾率在整个 $0<\varepsilon\le1/10$ 中也严格大于
$\gamma_{\rm const}(\varepsilon)$。
一个完全初等的宽松核查为：
$\ell(\varepsilon)<17/50$，
$\operatorname{arcosh}4>\log7>3/2$，因而尾率大于 $101/100$；
而 $I(\varepsilon)\le2\varepsilon^2$、
$\log10<3$ 给
$\gamma_{\rm const}(\varepsilon)<41/50$。
两侧只是方便阅读的有理宽松界，指数率本身仍使用精确公式。
此外 $I(\varepsilon)\ge\varepsilon\log(1-\varepsilon^2) \ge-2\varepsilon^3$，所以该范围内
$\gamma_{\rm const}(\varepsilon)>0$，确实得到指数衰减。

因此得到实际源的完整结论。

**定理 10。** 对每个 $0<\varepsilon\le1/10$，
N=12 的重选源 (S48) 以及全部实嵌入满足

$$
\boxed{
\limsup_{m\to\infty}\frac1m
 \log\left|
 \int_0^1f_{q,*}^{\rm ev}(y)r_{m,\lfloor\varepsilon m\rfloor}(y)
 \frac{dy}{\sqrt{y(1-y)}}
 \right|
\le-\gamma_{\rm const}(\varepsilon),}
\tag{S57}
$$


其中

$$
\gamma_{\rm const}(\varepsilon)
=2\varepsilon(1-\log\varepsilon)
+\int_0^\varepsilon
 \log\{(1+2t)^2-\varepsilon^2\}\,dt.
$$


对在真实外点 $y=4$ 修复的相邻奇偶有理凸组合，
(S57) 仍成立；两个频带都满足同一界，凸系数之和等于 1。
因此这是合法固定数域辅助数
$\widehat\beta^*_{m,M}(q)$ 的实际全源误差率，
不是某个形式主项或替换函数的率。

该结论在两个实嵌入上均成立，结合 §13 的非退化极限矩阵，
充分大阶的辅助数也对全部非零有理方向同时非零。
然而 $\gamma_{\rm const}$ 还没有支付新的外点修复、
原逆算子的真实分母和完整整数范数成本。
证明 (S57) 完成的是一项此前缺失的全局有符号解析定理；
它本身不构成 Milnor 猜想 B 的无条件证明。




