# 线路 8 续篇：一般 N 的全源有符号逼近与完整算术审查

日期：2026-10-18。研究基线为 proffitteoy/Lobachevsky 的提交 c1415b65b05e3f5e670587fd0ad5226419b377ad。

**证明状态：一般 Milnor–Lobachevsky 猜想 B 仍未证明。本续篇没有把辅助定理或条件性范数终点登记为猜想证明。**

这次继续完成了上一版尚未完成的全局解析工作，并进一步取得全阶算术约消。最主要的结果是：对每个固定 N，可以在原实圆分域中构造同一个真实辅助数，证明指定嵌入的完整有符号误差具有明确的正指数率，证明全部其他嵌入收敛、充分大阶统一非零，并给出包含全部归一化素数的指数级清分母证书。

最后的整数范数比较仍未闭合。本文既写出已经完成的定理，也给出当前证书不能闭合的严格比较。后一个结论仅针对显示证书，绝不是实际最小分母的下界，更不是对所有可能证明路线的不可能性定理。

## 1. 本次实际完成了什么

本续篇的主构造将以下机制用在同一个对象上：

- 体积路线的有理源及其精确周期配对；
- Lobachevsky 分布恒等式给出的合法源重选；
- 同奇偶 Chebyshev 频带及半整数 Cauchy 消去；
- 正交多项式的零点比较和完整两割线积分；
- 相邻逆像的超几何恒等式、局部素数约消和整数范数。

没有把 Bézout–Mellin 的二次解析率移植给这里的辅助数；没有把不同对象的最小费用拼成一个不存在的证书。固定域与全部实嵌入始终保持一致。

主要证明文件如下。

| 结果 | 完整证明 |
|---|---|
| 精确滤波器、半权矩、全部零点、相邻正凸修复 | [notes-filter-analysis.md](notes-filter-analysis.md) |
| 全局轮廓、两割线密度、正测度、全部主值及尾部 | [notes-signed-kernel.md](notes-signed-kernel.md) |
| 一般 N 的多个外点正有理凸修复 | [notes-general-filter.md](notes-general-filter.md) |
| N=12 与一般 N 的合法源重选 | [notes-source-reduction.md](notes-source-reduction.md) |
| 单项式基中的真实二进制约消 | [notes-filter-integrality.md](notes-filter-integrality.md) |
| 大奇素数的两层约消与完整有限处 | [notes-filter-arithmetic.md](notes-filter-arithmetic.md) |
| 相邻逆像差、完整归一化整数及一般 N 的短差矩阵 | [notes-contiguous-arithmetic.md](notes-contiguous-arithmetic.md) |
| 最后预算、普通积分剩余判据与精确局部反例 | [notes-filter-budget.md](notes-filter-budget.md) |

此前的 [REPORT_ROUTE8_ZH.md](REPORT_ROUTE8_ZH.md) 保留为第一阶段报告。其“尚缺全源有符号误差”的状态由本续篇更新；其中的旧 Gram 构造和旧数值数据没有被冒充为本次新滤波器的数据。

## 2. 原问题与固定域

固定 N≥3，记

\[
I_N=\{a:0<a<N/2,\ (a,N)=1\},\qquad
r=\varphi(N)/2,\qquad
K=\mathbb Q(\zeta_N+\zeta_N^{-1}).
\]

对整数向量 q，设

\[
s_N=\sin(2\pi/N),\quad
c_a=\cos(2\pi a/N),\quad
U_a=\frac{\sin(2\pi a/N)}{s_N}\in K,
\]

\[
\Xi_q=\sum_{a\in I_N}q_a\Lambda(\pi a/N),\qquad
\xi_q=\frac{2\Xi_q}{s_N}.
\]

引入真正表示这个周期的有理源

\[
R_q(x)=\frac12\sum_a\frac{q_aU_a}{1-c_ax}.
\]

对任意这样的实有理源，定义

\[
h_R(x)=\int_0^x\frac{R(t)}{\sqrt{1-t^2}}\,dt,
\]

\[
\mathcal T(R)
=\int_0^1\frac{h_R(x)}{x\sqrt{1-x^2}}\,dx
=\int_0^1R(x)
 \frac{\operatorname{arcosh}(1/x)}{\sqrt{1-x^2}}\,dx.
\]

交换积分的端点绝对可积性在配套稿中逐项证明。其归一化为

\[
\mathcal T\left(\frac1{1-cx}\right)
=\frac4{\sin\phi}\Lambda(\phi/2),
\qquad c=\cos\phi,\quad0<\phi<\pi.
\tag{1}
\]

因而 \(\mathcal T(R_q)=\xi_q\)。这一步没有引入未知周期的代数关系。

## 3. 一般 N 的源重选：把指定嵌入的正割线统一推到 7 以后

令 \(f_c(x)=(1-cx)^{-1}\)。本次使用的基本身份是

\[
\boxed{\mathcal T(f_c)
=\mathcal T\bigl(c f_{2c^2-1}+f_{-c}\bigr),
\qquad -1<c<1.}
\tag{2}
\]

当 c=0 时，零系数项直接删去。

### 3.1 身份的证明及其共轭合法性

Fourier 级数绝对收敛，故根单位求和给

\[
\sum_{j=0}^{d-1}\Lambda(\theta+j\pi/d)
=\frac1d\Lambda(d\theta).
\]

取 d=2，并用 \(\Lambda(\pi-\theta)=-\Lambda(\theta)\)，得到

\[
\Lambda(\theta)
=\frac12\Lambda(2\theta)
+\Lambda(\pi/2-\theta).
\tag{3}
\]

将 (1) 代入即可得 (2)。当 c<0 时，\(\arccos(2c^2-1)\) 应取
\(2\pi-2\arccos c\)；Lobachevsky 函数和正弦同时改变符号，故同一身份仍成立。这个分支核查是必要的。

因此，对实际代数源中的 c 取任意实嵌入后，仍可重新应用同一个实泛函身份 (2)。这证明新旧源的全部嵌入周期逐项相同。它没有对一个未知的实周期关系直接施加 Galois 作用。

### 3.2 有限倍增过程

若原角 \(\theta=\pi a/N\ge\pi/6\)，不需要改写，此时
\(\cos(2\theta)\le1/2\)。

若 \(0<\theta<\pi/6\)，反复使用 (3)，直到

\[
2^k\theta\in[\pi/6,\pi/3).
\]

在停止以前出现的补角 \(\pi/2-2^j\theta\) 都大于 \(\pi/3\)，对应的 c 为负数；最后一个角对应的 c 不超过 1/2。等价地，设

\[
c_0=c,\qquad c_{j+1}=2c_j^2-1,
\]

则 \(\mathcal T(f_c)\) 等于以下实际有理源的泛函值：

\[
\mathcal T\left(
\sum_{j=0}^{k-1}
 \left(\prod_{\ell<j}c_\ell\right)f_{-c_j}
+\left(\prod_{\ell<k}c_\ell\right)f_{c_k}
\right).
\tag{4}
\]

所有系数仍属于 K。对所有原方向同时执行这个固定有限过程，得到 \(R_q^\dagger\)。

在指定嵌入下，\(R_q^\dagger\) 的每个正 c 都不超过 1/2。其全局正割线的起点

\[
2/c^2-1
\]

因而不小于 7。负 c 没有正割线，c=0 是常数源。

必须同时保留新分母的全部 K 共轭。令 \(\mathcal C_N^\dagger\) 为这些非零 c 的平方及其共轭组成的去重集合，取

\[
E^\dagger(y)=\prod_{u\in\mathcal C_N^\dagger}(1-uy)\in\mathbb Q[y].
\tag{5}
\]

全部 u 位于 (0,1)，所以全部外点根都大于 1。其次数 h 只依赖 N。新外点的数量与算术费用并未被删除。

## 4. 真正的代数辅助数

置

\[
f_q^\dagger(y)=\frac{h_{R_q^\dagger}(\sqrt y)}{2\sqrt y},
\qquad
d\tau(y)=\frac{dy}{\sqrt{y(1-y)}},
\]

\[
\mathcal A_e[Q]=yQ-2y(1-y)Q'.
\]

直接分部积分给出精确配对

\[
\int_0^1 f_q^\dagger\,\mathcal A_e[Q]\,d\tau
=\int_0^1R_q^\dagger(x)Q(x^2)\,dx.
\tag{6}
\]

如果一个有理多项式 \(\widehat r\) 满足

\[
1-\widehat r=\mathcal A_e[E^\dagger H],
\qquad H\in\mathbb Q[y],
\tag{7}
\]

则定义

\[
\boxed{
\beta(q)=\int_0^1
 E^\dagger(x^2)R_q^\dagger(x)H(x^2)\,dx\in K.
}
\tag{8}
\]

右侧被积函数是 K 系数多项式，因此 \(\beta(q)\) 确为代数数。它与原周期的实际误差恰为

\[
\boxed{
\xi_q-\beta(q)=
\int_0^1 f_q^\dagger(y)\widehat r(y)\,d\tau(y).
}
\tag{9}
\]

后文的误差、清分母、归一化和非零性全部针对 (8)，没有换对象。

## 5. Cauchy 滤波器与真实符号消去

取整数 m>M≥1，定义

\[
k_j=m+2j,\qquad
a_j=(-1)^m
\frac{\prod_{\ell=0}^{M-1}(k_j^2-(\ell+\tfrac12)^2)}
{\prod_{i\ne j}(k_j^2-k_i^2)},
\]

\[
r_{m,M}(y)=\sum_{j=0}^M a_jT_{k_j}(2y-1),
\qquad A(u)=\sum_{j=0}^M a_ju^j.
\tag{10}
\]

部分分式身份立即给 \(r(0)=1\)，并精确消掉两端各 M 个半权矩。首个未消掉的矩也完全可算：

\[
\int_0^1\frac{y^Mr_{m,M}(y)}{\sqrt{1-y}}\,dy
=
-\frac{(2M+1)!}
{2^{2M+1}
 \prod_{j=0}^M((m+2j)^2-(M+\tfrac12)^2)}.
\tag{11}
\]

它恒为负，没有把各个滤波系数取绝对值所造成的损失。

定义

\[
\mathscr L_{m,M}(F)=
\int_0^\infty e^{-mv}A(e^{-2v})
 \sinh(v/2)F(\cosh v)\,dv.
\]

该泛函消去次数小于 M 的全部多项式。正权的变号论证证明 A 的 M 个根 \(u_i\) 全部单纯位于 (0,1)。进一步的单位圆论证证明 \(r_{m,M}\) 的全部 \(m+2M\) 个根都在 (0,1)。

令

\[
x_i=\cosh\left(-\tfrac12\log u_i\right),
\quad Q_M(x)=\prod_i(x-x_i),
\quad \varsigma=(-1)^{m+M}.
\]

则

\[
d\mu(v)=
\varsigma e^{-mv}A(e^{-2v})
 Q_M(\cosh v)\sinh(v/2)\,dv
\]

是正测度，其质量精确为

\[
\boxed{
\mathfrak m_{m,M}
=\frac{(2M+1)!}
 {2^{M+1}\prod_{j=0}^M((m+2j)^2-(M+\tfrac12)^2)}.
}
\tag{12}
\]

核心二类核身份为

\[
\boxed{
\mathscr L_{m,M}\left(\frac1{z-x}\right)
=\frac{\varsigma}{Q_M(z)}
 \int_0^\infty\frac{d\mu(v)}{z-\cosh v},
\qquad z\notin[1,\infty).
}
\tag{13}
\]

它来自一次多项式除法和精确正交。主项不再支付 \(\sum|a_j|\)。

## 6. 全局割线、零点局限与主值积分均已完成

### 6.1 全源表示

将角变量的积分轮廓上移到整个上半条带，横边因指数衰减消失。实际误差得到 \(\mathscr L_{m,M}(F_q)\) 的精确全局表示。

每个简单源 \(C/(1-cx)\) 的 F 只有两类割线：

- 负割线 \((-\infty,-1]\)；
- c>0 时的正割线 \([2/c^2-1,\infty)\)。

完整跳跃密度和分支符号在 notes-signed-kernel.md 的 (S39)–(S43) 中逐项写明。正割线密度是

\[
\rho_{+,c}(t)
=\frac{C}{\sqrt{1-c^2}\sqrt{t^2-1}}\,
 \mathbf1_{\{c>0,\ t>2/c^2-1\}}.
\tag{14}
\]

负割线已经有全阶上界

\[
|\mathcal E_-|
\le C_N\|q\|_1\,
 \mathfrak m_{m,M}\frac{2^{-M}}{\sqrt{M+1}}.
\tag{15}
\]

这里包含负割线上的全部平方根及对数奇性。

### 6.2 全部核零点的定量位置

若 m>5M，则

\[
\boxed{
1<x_i<\frac{m-M}{m-5M}.
}
\tag{16}
\]

证明首先将 \(Q_M\) 识别为一个明确正权下的普通正交多项式。该权相对参考权 \(x^{-(m+M)}\) 的比值严格递减。对权的连续变形直接微分零点，得到

\[
x_j'=
\frac{\int(x-x_j)q_j(x)^2
       [\psi(x)-\psi(x_j)]\omega(x)\,dx}
     {\int q_j(x)^2\omega(x)\,dx}<0.
\]

参考多项式在 \(u=1-1/x\) 下成为权
\((1-u)^{m-M-1}\) 的 Jacobi 多项式。其显式三对角递推给
\(u_{\max}<4M/(m-M)\)，从而得到 (16)。全部矩可微和端点条件已在详细证明中核对。

### 6.3 正割线的全部主值

若正割线始于 \(s_0>1\)，选择固定数

\[
\frac{m-M}{m-5M}\le b_*<B<s_0.
\]

把正测度分成 \(x\le B\) 的主体与 \(x>B\) 的尾部。主体没有奇性。尾部密度满足

\[
\left\|f_\mu\mathbf1_{\{x>B\}}\right\|_2
\le
\frac{\sum|a_j|}{2^{M+1}\sqrt{m-M}}\,
e^{-(m-M)\operatorname{arcosh}B}.
\tag{17}
\]

Hilbert 主值算子的 \(L^2\) 范数为 \(\pi\)，由 Fourier 乘子和 Plancherel 直接得到。结合 (13)、(16)、(17)，正割线的完整贡献满足

\[
|\mathcal E_+|
\le C\|q\|_1(s_0-b_*)^{-M}
\left\{
\mathfrak m_{m,M}
+\frac{\sum|a_j|}{2^M\sqrt{m-M}}\,
e^{-(m-M)\operatorname{arcosh}B}
\right\}.
\tag{18}
\]

边界极限没有交换两个未经控制的主值。证明先保留虚部参数，再在 \(L^2\) 中取极限；出现的 \(i\pi f_\mu\) 在最终取实部时没有留下遗漏项。

这完成了整个原源的估计。现在没有把“局部半权矩的主项”代替完整函数，也没有省略正测度的无穷尾部。

## 7. 一般 N 的全部外点约束可以正凸修复

记原始逆像

\[
P_{m,M}=\mathcal A_e^{-1}(r_{m,M}-1).
\]

对每个外点 s>1，全部根定理给

\[
\operatorname{sgn}P_{m,M}(s)=(-1)^m.
\]

当 h=1 时，相邻 m、m+1 的逆像取值异号，所以存在唯一正有理凸组合满足外点约束。

当 h=0 时没有外点约束，直接取单个 \(r_{n,M}\)；N=4 属于此情形。当 h≥2 时，取充分大偶数 n、\(M=\lfloor\varepsilon n\rfloor\)，以及

\[
m_j=n+jL_n,\qquad
L_n=2\left\lceil\kappa_NM/2\right\rceil+1,
\qquad 0\le j\le h.
\tag{19}
\]

常数 \(\kappa_N\) 根据全部外点的固定间距选择。外点增长界证明正值矩阵的所有最大子式均为正：有序排列的主指数严格压过其他排列。余子式给出正权重，奇偶交替把外点值的符号恰好补偿。

将外点取零条件写成除以 \(E^\dagger\) 的有理余式条件，唯一性又证明权重为有理数。因此

\[
\widehat r_{n,M}=\sum_{j=0}^h\lambda_{n,j}r_{m_j,M},
\quad
\lambda_{n,j}>0,\quad
\sum_j\lambda_{n,j}=1
\]

精确满足 (7)。最高次数为

\[
D=n+O_N(M).
\tag{20}
\]

正凸组合不会增加解析估计的绝对值系数总和。权重分母的全部算术费用另行保留。

## 8. 本次的主要一般 N 定理

### 定理

对每个固定 N≥3，存在 \(\varepsilon_N\in(0,1/10]\)。任取
\(0<\varepsilon<\varepsilon_N\)，令 \(M=\lfloor\varepsilon n\rfloor\)，n 沿充分大偶数趋于无穷。按照 (4)–(10)、(19) 构造 (8) 的实际辅助数
\(\beta_{N,n,\varepsilon}(q)\)。则：

1. \(\beta_{N,n,\varepsilon}\) 是从 \(\mathbb Q^{I_N}\) 到 K 的有理线性映射。
2. 在指定嵌入下，
   \[
   \limsup_{n\to\infty}\frac1n
   \log|\xi_q-\beta_{N,n,\varepsilon}(q)|
   \le-\gamma(\varepsilon),
   \]
   其中
   \[
   \boxed{
   \gamma(\varepsilon)
   =2\varepsilon(1-\log\varepsilon)
    +\int_0^\varepsilon
      \log\bigl((1+2t)^2-\varepsilon^2\bigr)\,dt
   }
   \tag{21}
   \]
   也即
   \[
   \gamma(\varepsilon)=
   \frac12\bigl[(1+3\varepsilon)\log(1+3\varepsilon)
              -(1-\varepsilon)\log(1-\varepsilon)\bigr]
   -2\varepsilon\log\varepsilon>0.
   \]
3. 全部其他实嵌入收敛到各自真实的源周期，且有正指数率；这些极限不被假定为零。
4. 存在只依赖 N、\(\varepsilon\) 的阶数阈值，使此后每个非零有理向量 q 都给出非零辅助数。
5. 存在共同整数清分母 \(A_{N,n,\varepsilon}\)，对全部整数方向同时满足
   \[
   A_{N,n,\varepsilon}\beta_{N,n,\varepsilon}(q)\in\mathcal O_K,
   \qquad \log A_{N,n,\varepsilon}=O_{N,\varepsilon}(n).
   \]
   本项没有声称这个指数常数小于 (21)。

### 解析率的证明

指定嵌入下 \(s_0\ge7\)。先限制 \(\varepsilon\le1/10\)，在 (18) 中取
\(b_*=9/5\)、B=4。于是 \(s_0-b_*\ge26/5>2\)，正割线主体比 (15) 更快。

各频带 \(m_j\ge n\)，所以 \(\mathfrak m_{m_j,M}\le\mathfrak m_{n,M}\)。又由 (20)，

\[
\log\sum|a_{m_j,M,\ell}|
=O_N(\varepsilon\log(1/\varepsilon)n).
\]

当 \(\varepsilon\downarrow0\) 时，(18) 尾部的衰减率趋于
\(\operatorname{arcosh}4>0\)，而 \(\gamma(\varepsilon)\to0\)。进一步缩小
\(\varepsilon_N\)，全部尾部均更快。因此决定上界的是
\(\mathfrak m_{n,M}2^{-M}/\sqrt{M+1}\)。Stirling 公式直接给出 (21)。

其他实嵌入的正割线起点仍严格大于 1。对有限多个嵌入分别在根界与正割线之间选择 B，再统一缩小 \(\varepsilon_N\)，(18) 同样给正指数收敛。这里没有把 N=12 的明确 \(\varepsilon\le1/10\) 范围无条件外推到一般 N。

### 非零性的证明

把全部实嵌入及原方向组成的辅助矩阵记为 \(B_n\)。其极限是原完整 regulator 矩阵。该矩阵的非退化性来自原项目已经证明的奇特征分解与相应 \(L(2,\chi)\) 非零性；源重选在每个嵌入上保留了同一个矩阵。

因此 \(\det B_n\) 在充分大阶非零。如果某个非零有理 q 给
\(\beta_n(q)=0\)，则全部嵌入同时给 \(B_nq=0\)，矛盾。

这证明的是辅助数统一非零，不是单个实嵌入下原周期的有理线性无关性。两者不能混淆。

## 9. 已经发生在实际对象中的算术约消

### 9.1 二进制分母从权重层降到单项式层

本小节取 \(M\ge1\)；\(M=0\) 的基础公式在第 10.1 节单独处理。对单个实际滤波器，完整系数身份给

\[
v_2([y^d]r_{m,M})
\ge s_2(d)-2\min(M,d).
\]

在 d=M 时甚至有精确值

\[
\boxed{v_2([y^M]r_{m,M})=s_2(M)-2M.}
\tag{22}
\]

所以其真实二进制分母的主指数为 \(2M\log2\)，而逐项清整全部滤波权重原先支付的是 \(6M\log2\)。

一个包含全部奇素数的证书为

\[
2^{2M-1}
\operatorname{odd}\left((2M+1)
 \binom{m+2M}{2M+1}\right).
\tag{23}
\]

三角算子 \(\mathcal A_e\) 的最高次对角元均为奇数，所以原始逆像
\(P_{m,M}\) 与 \(r_{m,M}-1\) 的二进制分母完全相同。这个结论只用于原始对象；没有把原始对象的下界擅自移给最终凸组合。

### 9.2 大奇素数不重复支付 Cauchy 层与逆算子层

若 p 为奇素数，且

\[
p>2M,\qquad p^2>2(m+2M)-1,
\]

则

\[
\boxed{pP_{m,M}\in\mathbb Z_p[y].}
\tag{24}
\]

证明发现平方节点模 p 的碰撞只能成不交配对。配对的 Chebyshev 差在特征 p 中落入 \(\mathcal A_e\) 的模像，故原本可能叠成 \(p^{-2}\) 的两层分母约为至多一层。这包含实际 Cauchy 权重被 p 除的情况。

记

\[
L_u=\operatorname{lcm}(1,\ldots,u),\qquad O_u=\operatorname{odd}(L_u).
\]

所有最高频不超过 D、共享 M≥1 的原始逆像可以由同一个整数清整：

\[
\boxed{
B_{D,M}=
2^{2M-1}O_{2D-1}
\prod_{\substack{p\ {\rm odd},\,p\le D\\
p\le2M\ {\rm or}\ p^2\le2D-1}}
p^{\lfloor\log_pD\rfloor}.
}
\tag{25}
\]

小素数及其高次幂全部保留。

### 9.3 相邻逆像的低频部分精确消失

令

\[
S_t(y)=1+2\sum_{k=1}^tT_k(2y-1),
\qquad J_{m,M}=P_{m,M}-P_{m+1,M}.
\]

完整逆算子展开证明

\[
\boxed{J_{m,M}=\sum_{\ell=0}^{2M}\eta_\ell S_{m+\ell}.}
\tag{26}
\]

全部 \(S_0,\ldots,S_{m-1}\) 消失。每个 \(\eta_\ell\) 都有明确的半整数双二项式公式，见 notes-contiguous-arithmetic.md 的 (9)、(10)。对应超几何部分和的清分母恒等式已在 \(\mathbb Q[m,M,j]\) 中精确验证为零，没有代入任何有限参数。

一个完整清整量为

\[
E_{m,M}
=2^{\max(0,2M-1)}
 \operatorname{odd}\left(
 (2m+2M+1)\frac{(m+2M)!}{m!(M!)^2}
 \right),
\]

\[
\boxed{E_{m,M}J_{m,M}\in\mathbb Z[y].}
\tag{27}
\]

当 M/m→ε 时，(27) 的对数率为

\[
2\varepsilon\log2+
(1+2\varepsilon)\log(1+2\varepsilon)
-2\varepsilon\log\varepsilon.
\]

它没有原始低频 odd LCM 的常数基线。这个改进作用在实际逆像差中。

## 10. 归一化新素数已经具体化，尚未自动消失

### 10.1 N=12 的实际整数

原源的外点为 4/3。合法分布重选后可取

\[
R_q^*(x)=
\frac23(q_1+q_5)
+\frac{\sqrt3(q_1-q_5)}{8(1-x/2)},
\qquad E^*(y)=1-y/4.
\tag{28}
\]

这是结合二倍与三倍分布得到的 N=12 专用重选源，具体有理函数与 §3 的纯二倍算法不同。以下 N=12 的误差、外点与分母全部同时使用 (28) 及 \(E^*(y)=1-y/4\)。

它的外点为 4；正割线存在时，在指定及另一个实嵌入均始于 7。这里的 (21) 对
\(0<\varepsilon\le1/10\) 已有明确范围的证明。

令 \(P_0=P_{m,M}\)、\(P_1=P_{m+1,M}\)，取
\(B=B_{m+2M+1,M}\)、\(V_0=BP_0\in\mathbb Z[y]\)。把
\(E_{m,M}(P_0-P_1)\) 的系数公因子除去，得到 primitive 整数多项式 U。定义

\[
W^*=U(4)\ne0,\qquad z^*=V_0(4)\in\mathbb Z.
\]

最终多项式就是

\[
\boxed{
P=\frac{z^*U-W^*V_0}{BW^*},
\qquad H=\frac{P}{4-y}.
}
\tag{29}
\]

整数分子在 y=4 取零，Gauss 引理保证除以 \(4-y\) 后仍为整数系数。只支付一份原始 B，归一化的新素数精确保留在 \(W^*\) 中。

若 \(G=z^*U-W^*V_0\)，则 P 及 H 的最小正整数系数清分母恰为

\[
H_P=\frac{B|W^*|}
{\gcd(B|W^*|,\operatorname{content}G)}.
\tag{30}
\]

实际辅助数是

\[
\beta(q)=\int_0^1(4-x^2)R_q^*(x)H(x^2)\,dx.
\tag{31}
\]

若 n=m+2M，则 \(12H_PL_{2n+1}\) 清整 (31) 的全部系数。这里保留了最终普通积分的费用。

原外点 4/3 的同类整数为 \(W=3^nU(4/3)\)。M=0 时，它精确恢复

\[
W=(-1)^m(3^{2m+1}-1)/2.
\]

新外点 4 的 M=0 归一化整数的绝对值则是 \(U_{2m}(2)\)，其增长率为
\(\log(7+4\sqrt3)\)。这比原 \(3^{2m+1}-1\) 的增长率更大。移动源奇点取得的解析收益没有免费免除外点成本。

### 10.2 一般 N 只保留一份原始 B

将各 \(P_{m_j,M}-P_{m_0,M}\) 先望远镜成 (26) 的短差，取对应 primitive 整数多项式 \(U_i\)。由全部外点的有理余式构成 h×h 整数矩阵 C，令 \(\delta=\det C\ne0\)。

令 \(r_0\) 为 \(V_0=BP_{m_0,M}\) 的共同清整余式，则

\[
\boxed{
P=\frac1B
\left(\sum_{i=1}^hU_i(C^{-1}r_0)_i-V_0\right).
}
\tag{32}
\]

原正凸构造的唯一性保证这是同一个最终 P。矩阵 C 不再含原始 B。因此
\(B|\delta|\) 清整 P 及其除以 primitive 外点多项式的商。相邻短差的共享清整量在
\(m_j-m_0=O_N(M)\) 的真正 moving 范围内也有完整证明，不依赖固定 M 或固定频带宽度的外推。

\(\delta\) 的全部新素数以及最终普通矩的 LCM 仍须保留。

## 11. 为什么当前证书仍然不能证明猜想

本节的 n 恢复为第 8 节的基准起点，\(M=\lfloor\varepsilon n\rfloor\)；第 10.1 节的 \(n=m+2M\) 仅表示该节的多项式次数。

设某个固定非零整数方向满足原关系 \(\Xi_q=0\)。则本次已证明

\[
0<|\beta_n(q)|
\le \exp(-\gamma(\varepsilon)n+o(n)),
\]

并且全部其他实嵌入有界。定义真实分母理想

\[
\mathfrak d(\beta)=\{a\in\mathcal O_K:a\beta\in\mathcal O_K\}.
\]

非零性给真正的整数范数下界

\[
\boxed{
1\le
N\mathfrak d(\beta_n(q))
\prod_\sigma|\sigma(\beta_n(q))|.
}
\tag{33}
\]

因此，只要对同一个对象及同一个无限子列证明

\[
\boxed{
\limsup\frac1n\log N\mathfrak d(\beta_n(q))
<\gamma(\varepsilon),
}
\tag{34}
\]

就能反证这个方向的关系。当前还没有证明 (34)。

### 11.1 现有显示证书不足：一个全参数严格比较

对所有 0<ε<1，直接积分上界给

\[
\gamma(\varepsilon)
\le(1+2\varepsilon)\log(1+2\varepsilon)
-2\varepsilon\log\varepsilon
\le(1+2\varepsilon)\log3.
\tag{35}
\]

最后一步是三个正数 \(1,\varepsilon,\varepsilon\) 的熵上界。

另一方面，(25) 明确包含 \(O_{2D-1}\)。以下完全初等的估计已足够比较，无需质数定理：

\[
k\binom{k-1}{j-1}\mid L_k.
\]

取最大二项式，并用一行二项式之和为 \(2^{k-1}\)，得到
\(L_k\ge2^{k-1}\)。又因为 \(2^{v_2(L_k)}\le k\)，

\[
O_k\ge\frac{2^{k-1}}k.
\]

对于 \(D\ge n+2M\)，这给

\[
\liminf\frac1n\log O_{2D-1}
\ge2(1+2\varepsilon)\log2
=(1+2\varepsilon)\log4
>(1+2\varepsilon)\log3.
\tag{36}
\]

所以，仅 (25) 的这一项，就超过当前保证的完整解析率。还没有乘上数域次数、外点归一化整数或最终积分 LCM，显示证书已经不足以产生范数矛盾。

**(36) 只是显示证书中一个因子的下界，绝不是实际分母理想的下界。** 真正的共同因子或理想抵扣仍可能降低 (30)、(32) 的成本；只是本次没有证明它们足够达到 (34)。

### 11.2 普通积分的第二层也不能直接删掉

notes-filter-budget.md 给出完整 Cartier 型剩余判据，并精确计算一个合法的
m=2、M=1、N=12、外点 4 的辅助数。结果为

\[
25\beta(q)\equiv\sqrt3(q_1-q_5)\pmod5.
\tag{37}
\]

当 \(q_1-q_5\not\equiv0\pmod5\) 时，普通积分带来的第二层 5 确实保留。5 在
\(\mathbb Q(\sqrt3)\) 中惯性，所以对应分母理想的局部范数为 \(5^4\)。

这个例子排除“端点恒等式自动在所有阶消掉普通积分第二层”的断言。它不位于
\(\varepsilon\le1/10\) 的解析子族内，也不排除某个 moving 无限子列上发生足够大的指数级约消；本文没有把它外推成渐近下界。

## 12. 圆分体积的全共轭分支也已完成本轮核查

[notes-trace-fusion.md](notes-trace-fusion.md) 对实际整化圆分对象作了固定域迹和二次 Gauss 下降。Gauss 因子的除法是精确整数除法，不是忽略有限处分母。

该分支建立了固定 n 时“大共轭只能位于有限多个有理尖点邻域”的定理，随后构造合法素数同余子列，使这些大共轭具有同一二次特征符号。在该子列上，普通迹及所考察的二次 Gauss 投影均指数增长，不能产生所需收缩。

该结论严格限定于固定 n 和所构造的合法子列。它没有证明所有素数或双参数移动选择均不可能；也没有把不利子列当作有利子列不存在的证据。因此本分支没有提供能够填入 (34) 的算术补偿。

## 13. 验证范围与当前数学边界

本续篇的主要结论以全参数证明为依据：

- Cauchy 部分分式、全半权矩及全部根分布；
- 全局条带延拓、完整割线密度与主值边界；
- 正权零点变分、Jacobi 递推和 Hilbert 尾部；
- 原数域上的源重选、一般 N 的正有理凸修复；
- 单项式二进制赋值、大奇素数模像、相邻超几何恒等式；
- 全部归一化素数、普通积分分母和严格证书预算。

精确有限计算用于检查具体实现或验证 (37) 这样的单个反例；浮点结果均不被当作区间证书或无限阶证明。旧 endpoint-filter 数据使用过不同的混合方式，未用于证明新的相邻正凸定理。独立符号脚本在多项式环中检查的恒等式则对全部参数成立，其性质不同于有限代入。

这里没有完成 Lean 形式化，也没有把外部 Catalan 稿件的可访问性称为本地形式验证。原项目证明链没有被改写或提交到远端。

**现在准确缺少的是 (34) 或一个足以替代它的同对象全范数定理。** 这次已经证明了完整全局解析优势，并将剩余分母具体化为真实系数公因子、外点整数或余式行列式及最终积分剩余类。现有显示证书严格不足，不能将“全源指数衰减已证明”写成“Milnor 猜想 B 已证明”。

