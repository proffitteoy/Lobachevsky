# 线路 9 的高度与 Mahler 测度接口：显式构造、严格正性及正负抵消障碍

> 阅读维护：2026-10-20。来源：[逐字节原件](../route9_height_note.md)。本页保留完整正文，仅规范数学分隔符和迁移链接；证明与历史复核的归属不变。缺附件的链接指向本路线的交付边界，不代表附件已经提供。


日期：2026 年 10 月 18 日。

## 0. 本稿的结论和范围

本稿记录本轮独立推导的一个候选机制：把 Lobachevsky 值的整数线性组合编码为有理函数在单位圆短弧上的对数积分，再检查该积分能否通过 Mahler 测度和小高度刚性排除零关系。

已经完成的工作包括：

1. 对任意一般分母 $N$ 和任意整数系数向量 $q$，构造显式 $R_q\in\mathbb Q(x)$，并证明这个乘法编码没有丢失 $q$。
2. 证明指定短弧的有向积分恰好等于原 Lobachevsky 线性形式的固定倍数。
3. 证明相应的非负 Mahler 测度满足 $M_N(q)\geq\|q\|_\infty/4$，并给出 Masser 高度极限定理的准确接口。
4. 给出“有向积分为零推出非负测度为零”的实际反例；证明一类固定乘法模板不可能满足统一的反向估计。
5. 严格检验倒数对称化与正系数 Laurent 平均的短弧 Jensen 障碍，并把全圆正高度结论扩大到倒数对称化后的任意非恒定有理后复合。
6. 用单位圆根处的局部分歧进一步证明：除两个具有明显非零周期的基本向量外，对 $R_q$ 作任意非恒定的一变量有理后复合，仍然得到严格正的高度极限。

这些结果没有完成 Milnor 猜想 B。特别是，以下推导没有证明从原零关系到高度趋零的转换。本稿也不主张其中任何构造或引理在文献中首次出现；这里的“本轮推导”仅说明本次研究已经独立写出了证明。

## 1. 目标与规范化

固定整数 $N\geq 3$，记

$$
\begin{aligned}
I_N&=\{a:1\leq a<N/2,\ \gcd(a,N)=1\},\\
\lambda_a&=\Lambda(\pi a/N),\\
L_N(q)&=\sum_{a\in I_N}q_a\lambda_a,
\qquad q\in\mathbb Z^{I_N},\\
\beta_N&=2\pi/N.
\end{aligned}
$$


采用 Lobachevsky 函数的规范化

$$
\begin{aligned}
\Lambda(\theta)
&=-\int_0^\theta\log|2\sin u|\,du,\\
\Lambda(\theta)
&=\frac12\sum_{n\geq1}\frac{\sin(2n\theta)}{n^2}.
\end{aligned}
$$


Milnor 猜想 B 在这个固定分母下等价于 $L_N(q)=0\Rightarrow q=0$。把有理关系乘以公共分母即可转成整数关系，因此使用整数系数不缩小目标。

## 2. 直接位于 $\mathbb Q(x)$ 的乘法编码

### 定理 1：显式构造与注入性

定义

$$
R_q(x)=\prod_{a\in I_N}(1-x^a)^{a q_a}.
$$


那么：

1. $R_q\in\mathbb Q(x)$，且 $R_q(0)=1$。
2. 可以明确写成 $R_q=A_q/B_q$，其中 $A_q,B_q\in\mathbb Z[x]$ 互素，常数项都为 $1$，首项系数都为 $\pm1$，全部零点都是根单位。
3. $R_q=1$ 当且仅当 $q=0$。更强地，若 $q\ne0$，则 $R_q$ 不是任何 $\pm x^d$，其中 $d\in\mathbb Z$。

**证明。** 令 $\Phi_d(x)$ 为第 $d$ 个圆分多项式，并设置

$$
\begin{aligned}
F_1(x)&=1-x,\\
F_d(x)&=\Phi_d(x)\qquad(d>1),\\
b_d(q)&=\sum_{\substack{a\in I_N\\d\mid a}}a q_a.
\end{aligned}
$$


只有有限多个 $b_d(q)$ 非零。由 $1-x^a=\prod_{d\mid a}F_d(x)$，得到

$$
\begin{aligned}
R_q(x)&=\prod_dF_d(x)^{b_d(q)},\\
A_q(x)&=\prod_{b_d(q)>0}F_d(x)^{b_d(q)},\\
B_q(x)&=\prod_{b_d(q)<0}F_d(x)^{-b_d(q)}.
\end{aligned}
$$


不同的 $F_d$ 两两互素。每个 $F_d$ 的常数项为 $1$，首项系数模长为 $1$，根全部在单位圆上。这就证明了第二项，且分子、分母均为本原整数多项式。

若 $q\ne0$，取最大的 $a_*\in I_N$，使得 $q_{a_*}\ne0$。在 $b_{a_*}(q)$ 的求和中，所有严格大于 $a_*$ 的倍数对应的 $q_a$ 都为零，因此

$$
b_{a_*}(q)=a_*q_{a_*}\ne0.
$$


所以 $R_q$ 具有一个真正的单位圆零点或极点，不能恒等于 $1$。最后，$R_q$ 在 $0$ 处既没有零点，也没有极点，并且值为 $1$。若它等于 $\pm x^d$，就必须有 $d=0$ 且符号为正，这与刚才的结论矛盾。证毕。

这个构造还是群同态：$R_{q+q'}=R_qR_{q'}$，且 $R_{-q}=R_q^{-1}$。因而它给出了整数系数空间到有理函数乘法群的明确注入。

## 3. 原线性形式的精确短弧表示

### 定理 2：短弧积分恒等式

令 $H_q(t)=\log|R_q(e^{it})|$。则

$$
\boxed{\int_0^{\beta_N}H_q(t)\,dt=-2L_N(q).}
$$


**证明。** 对每个 $a\in I_N$，当 $0<t<\beta_N$ 时，$0<at/2<\pi a/N<\pi/2$，所以

$$
\begin{aligned}
\int_0^{\beta_N}\log|1-e^{iat}|\,dt
&=\int_0^{\beta_N}\log(2\sin(at/2))\,dt\\
&=\frac2a\int_0^{\pi a/N}\log(2\sin u)\,du\\
&=-\frac2a\Lambda(\pi a/N).
\end{aligned}
$$


乘以指数 $a q_a$ 后求和即得结论。端点 $t=0$ 处最多出现对数奇点，可积；有限求和与积分交换没有额外收敛问题。证毕。

这个公式直接处理正负混合的 $q$。负系数进入 $R_q$ 的分母，有向积分保留了原关系中的全部符号。

## 4. Jensen 公式给出的量及其严格正性

对第 2 节中已经约分、规范化的 $R_q=A_q/B_q$，定义

$$
\begin{aligned}
M_N(q)
&=\frac1{2\pi}\int_0^{2\pi}
\log\max\{|A_q(e^{it})|,|B_q(e^{it})|\}\,dt,\\
P_q(x,y)&=yB_q(x)-A_q(x)\in\mathbb Z[x,y].
\end{aligned}
$$


这样，$P_q(x,y)=0$ 在分母非零处给出 $y=R_q(x)$。这里的共同常数规范化不可省略：同时把 $A_q,B_q$ 乘以一个常数，会给上面的积分添加该常数模长的对数。本稿使用的常数项 $1$、互素整数表示固定了这个问题。

### 定理 3：正测度公式

记 $m(P)$ 为通常的对数 Mahler 测度。则

$$
\begin{aligned}
m(P_q)=M_N(q)
&=\frac1{2\pi}\int_0^{2\pi}\max\{0,H_q(t)\}\,dt\\
&=\frac1{4\pi}\int_0^{2\pi}|H_q(t)|\,dt,\\
M_N(q)&\geq\frac{|L_N(q)|}{\pi},\\
M_N(q)=0&\Longleftrightarrow q=0.
\end{aligned}
$$


**证明。** 因为 $A_q,B_q$ 的全部根都在单位圆上，且首项系数模长都是 $1$，一变量 Jensen 公式给出 $m(A_q)=m(B_q)=0$。因此 $\int_0^{2\pi}H_q(t)\,dt=0$。

对 $P_q(x,y)$ 先就 $y$ 使用 Jensen 公式，得到

$$
\begin{aligned}
m(P_q)
&=\frac1{2\pi}\int_0^{2\pi}
\log\max\{|A_q(e^{it})|,|B_q(e^{it})|\}\,dt\\
&=m(B_q)+\frac1{2\pi}\int_0^{2\pi}\max\{0,H_q(t)\}\,dt.
\end{aligned}
$$


由于 $H_q$ 的全圆积分为零，正部与负部的积分相等。这证明了绝对值积分公式。

第 3 节给出短弧积分 $-2L_N(q)$。补弧积分因而为 $+2L_N(q)$。分别使用积分三角不等式，得到

$$
\begin{aligned}
\int_0^{2\pi}|H_q(t)|\,dt
&\geq
\left|\int_0^{\beta_N}H_q(t)\,dt\right|
+\left|\int_{\beta_N}^{2\pi}H_q(t)\,dt\right|\\
&=4|L_N(q)|.
\end{aligned}
$$


这证明了所述下界。

若 $q\ne0$，第 2 节证明了某个圆分因子的零极点重数非零。取相应单位根 $e^{it_0}$，则在其附近

$$
H_q(t)=b\log|t-t_0|+O(1),\qquad b\ne0.
$$


若该单位根为 $1$，将邻域理解为圆周上的邻域即可。这说明 $H_q$ 不可能几乎处处为零，故其绝对值积分严格为正。$q=0$ 时 $R_q=1$，结论直接成立。证毕。

### 推论 3.1：独立于分母的定量下界

对全部整数向量 $q$，有

$$
\begin{aligned}
M_N(q)
&\geq
\max_{a\in I_N}
\frac{a^2|q_a|}
{4\sum_{d\mid a}|\mu(a/d)|d}\\
&=
\max_{a\in I_N}
\frac{a|q_a|}
{4\prod_{p\mid a}(1+1/p)}\\
&\geq\frac{\|q\|_\infty}{4}.
\end{aligned}
$$


其中 $\mu$ 为 Möbius 函数，空乘积取 $1$。特别地，非零整数 $q$ 总满足 $M_N(q)\geq1/4$。

**证明。** 对正整数 $n$ 定义余弦系数

$$
C_n=\frac1\pi\int_0^{2\pi}H_q(t)\cos(nt)\,dt.
$$


在 $L^1$ 意义下，

$$
\log|1-e^{iat}|=-\sum_{k\geq1}\frac{\cos(kat)}{k}.
$$


可以先对 $0<\rho<1$ 使用绝对收敛的 Abel 展开 $\log|1-\rho e^{iat}|=-\sum_{k\geq1}\rho^k\cos(kat)/k$，再令 $\rho\uparrow1$。当 $\rho\geq1/2$ 时，
$|1-\rho e^{iu}|^2=(1-\rho)^2+4\rho\sin^2(u/2)$ 给出了被积函数绝对值的可积控制函数，故这个极限在 $L^1$ 中成立。

由余弦正交关系，得到

$$
C_n=-\frac1n
\sum_{\substack{a\mid n\\a\in I_N}}a^2q_a.
$$


把不属于 $I_N$ 的 $q_a$ 定义为零，对约数和进行 Möbius 反演，可得

$$
a^2q_a=-\sum_{d\mid a}\mu(a/d)dC_d.
$$


另一方面，定理 3 的绝对值积分公式给出 $|C_d|\leq4M_N(q)$。因此

$$
a^2|q_a|
\leq4M_N(q)\sum_{d\mid a}|\mu(a/d)|d.
$$


约数和可以写成

$$
\sum_{d\mid a}|\mu(a/d)|d
=a\sum_{e\mid a}\frac{|\mu(e)|}{e}
=a\prod_{p\mid a}(1+1/p).
$$


这证明了所述精细下界。最后，由 $1+1/p\leq p$，有
$\prod_{p\mid a}(1+1/p)\leq\prod_{p\mid a}p\leq a$，所以每个坐标都给出 $M_N(q)\geq|q_a|/4$。证毕。

这个下界直接量化了固定乘法编码的高度成本，未使用原线性形式是否为零的任何假设。

### 原关系在这里留下的缺口

假设 $L_N(q)=0$，定理 2 只给出短弧上的正负积分相互抵消。定理 3 中的下界退化为 $M_N(q)\geq0$，并不给出 $M_N(q)\leq0$。

因此，不能把已经证明的有向积分恒等式改写成 $L_N(q)=0\Rightarrow M_N(q)=0$。后一个蕴含在本构造中恰好会证明 Milnor 猜想 B，需要独立的实质性定理。

## 5. Masser 高度极限的准确适用条件

Masser 在 *Height limits, equidistribution, and dilogarithms* 中考虑固定有理函数 $R=A/B\in\mathbb Q(x)$，其中 $A,B\in\mathbb Z[x]$ 在 $\mathbb Q[x]$ 中互素，且两者全部系数的共同最大公因数为 $1$，并使用

$$
m_{\max}(R)=\frac1{2\pi}\int_0^{2\pi}
\log\max\{|A(e^{it})|,|B(e^{it})|\}\,dt.
$$


令 $D=\max\{\deg A,\deg B\}\geq1$，令 $\ell(A),\ell(B)$ 为系数绝对值之和，并置 $\mathcal L=\ell(A)+\ell(B)$。其定理给出：对阶数为 $n$ 的根单位 $\zeta_n$，只要 $B(\zeta_n)\ne0$，便有

$$
\left|h(R(\zeta_n))-m_{\max}(R)\right|
\leq
10^{10}\mathcal L^{4D^2}
\left(\frac{\log(2n)}{\varphi(n)}\right)^{1/2}.
$$


这里 $h$ 是绝对对数 Weil 高度。公式与常数见原文第 628–629 页的定理及式 $1.5$。原文还明确区分了上述最大值积分与 $m(A)-m(B)$。[Masser 原文](https://ems.press/content/serial-article-files/52569)

对本稿的 $R_q$，固定 $N$ 和固定 $q\ne0$ 后，$A_q,B_q$ 正好满足这些规范化条件。它们的零点和极点的阶数均不超过 $\max I_N$，所以充分大 $n$ 时分母自动非零。于是

$$
\boxed{
\lim_{n\to\infty}h(R_q(\zeta_n))
=M_N(q)\geq\frac{\|q\|_\infty}{4}\geq\frac14.
}
$$


特别地，本构造已经产生了真正的圆分域代数数及可证明的高度极限。然而，原关系对应的是短弧积分，极限对应的是全圆非负积分，两者仍需额外桥接。

这里必须保持 $q$ 固定。若令 $q=q_n$ 随根单位阶数变化，则 $D$ 和 $\mathcal L$ 也随之变化，不能直接沿用这个趋零误差结论。

## 6. 一般“有向积分零推出正测度零”的实际反例

### 定理 4：同一短弧上的反例

对任意 $N\geq3$，定义

$$
S_N(x)=\frac{1-x^N}{1+x^N}.
$$


则 $S_N\in\mathbb Q(x)$，它的全部零点和极点都是根单位，并且

$$
\begin{aligned}
\int_0^{2\pi/N}\log|S_N(e^{it})|\,dt&=0,\\
m_{\max}(S_N)&=\frac{2G}{\pi}>0,
\end{aligned}
$$


其中 $G=\sum_{k\geq0}(-1)^k/(2k+1)^2$ 为 Catalan 常数。

**证明。** 在有限多个零点、极点之外，

$$
\log|S_N(e^{it})|=\log|\tan(Nt/2)|.
$$


令 $u=Nt$，短弧积分变为 $N^{-1}\int_0^{2\pi}\log|\tan(u/2)|\,du$。被积函数在平移 $\pi$ 后变号，故积分为零。

分子、分母互素，分别具有零 Mahler 测度。因此由第 4 节同样的 Jensen 计算，且利用整数倍角保持圆周平均值，得到

$$
\begin{aligned}
m_{\max}(S_N)
&=\frac1{4\pi}\int_0^{2\pi}
\left|\log|\tan(u/2)|\right|\,du\\
&=\frac1{4\pi}\cdot8
\int_0^{\pi/4}-\log(\tan v)\,dv\\
&=\frac{2G}{\pi}.
\end{aligned}
$$


最后的积分恒等式可由 $\log\sin v$、$\log\cos v$ 的 Fourier 展开积分验证；积分本身严格为正。证毕。

这是真正的反例，排除了仅凭“整数系数、根单位零极点、指定短弧的有向积分为零”就断言非负测度为零的论证。

它不是 Milnor 猜想 B 的反例。$S_N$ 的指数使用了 $N$ 及 $2N$ 所对应的因子，没有满足第 2 节中 $a\in I_N\subset(0,N/2)$ 的特定支撑要求。要挽救本稿的候选路线，必须实质性利用这个额外支撑结构，或者找到不同的非线性构造。

## 7. 根单位因子构造的零测度判据

### 定理 5：此类别中的零测度只能来自实际约消

设 $R=A/B\in\mathbb C(x)$，其中 $A,B$ 互素，各自首项系数的模长均为 $1$，全部零点都属于根单位或 $0$。则

$$
m_{\max}(R)=0
\quad\Longleftrightarrow\quad
R(x)=\xi x^d,
\qquad |\xi|=1,\ d\in\mathbb Z.
$$


在首项系数为 $\pm1$ 的有理系数情形，常数 $\xi$ 只能为 $\pm1$。

**证明。** 仍有 $m(A)=m(B)=0$，因此 $m_{\max}(R)=(4\pi)^{-1}\int|\log|R(e^{it})||\,dt$。若此积分为零，则每个单位根附近的对数奇点系数必须为零。否则该系数非零会使被积函数在一个正测度集合上非零。

于是 $R$ 在所有非零有限点处都没有零点或极点，剩余除子只能支撑在 $0$ 和无穷远处。所以 $R=\xi x^d$。首项规范化给出 $ |\xi|=1$。反向结论直接来自单位圆上 $|\xi x^d|=1$。证毕。

由根单位线性因子出发，使用乘积、比值、倒数、系数 Galois 共轭、$x\mapsto\eta x^k$ 的代入和系数域范数，仍会留在这个类别中。这里 $\eta$ 是根单位，$k$ 是非零整数，代入后可以用 Laurent 单项式调整分子、分母。

因此，在该类别中实现正测度为零，必须实现零极点除子的真实约消。范数有时能直接完成这种约消，但这也可能同时抹去原来的周期信息；附录给出了一个明确例子。

这一定理没有证明任意非线性构造都不可能成功。通过加法、一般复合、消元等方式，新的零极点可以离开根单位，届时需要重新分析。即便始终留在上述类别中，也仍然可能尝试证明某个特殊的原周期零关系强迫代数约消；本稿没有证明这个桥梁。

## 8. 固定乘法模板不可能满足统一的反向估计

### 定理 6：固定模板的范数障碍

设 $m\geq2$，固定有理函数 $R_1,\ldots,R_m$，均满足第 7 节的根单位零极点及首项规范化条件。假设它们在模去单位模长常数与 Laurent 单项式后乘法独立，即

$$
\prod_{j=1}^mR_j^{q_j}=\xi x^d,
\qquad q\in\mathbb Z^m,
\quad\Longrightarrow\quad q=0.
$$


令 $R_q=\prod_jR_j^{q_j}$，令 $L$ 是任意非零实线性形式。不存在常数 $C<\infty$，使得对所有整数向量 $q$ 都有

$$
m_{\max}(R_q)\leq C|L(q)|.
$$


**证明。** 令 $H_j(t)=\log|R_j(e^{it})|$。在实向量空间上定义

$$
\mathcal N(v)=\frac1{4\pi}\int_0^{2\pi}
\left|\sum_{j=1}^m v_jH_j(t)\right|\,dt,
\qquad v\in\mathbb R^m.
$$


对整数 $v=q$，第 4 节的 Jensen 计算给出 $\mathcal N(q)=m_{\max}(R_q)$。绝对齐次性、三角不等式与连续性直接成立。

还需证明正定性。把所有 $R_j$ 的非零有限零极点排列成一个有限列表，记录各自的整数重数，得到一个整数矩阵 $D$。模去单项式与单位模长常数后的乘法独立性等价于 $D$ 在有理数域上的列秩为 $m$，因而在实数域上的列秩也为 $m$。

若 $\mathcal N(v)=0$，则 $\sum_jv_jH_j(t)=0$ 几乎处处。考察每个零极点附近的对数奇点系数，得到 $Dv=0$，故 $v=0$。因此 $\mathcal N$ 是一个范数。

因为 $m\geq2$，可以取非零 $v\in\ker L$。对每个正整数 $k$，把 $kv$ 的每个坐标取到最近整数，得到 $q_k\in\mathbb Z^m$。写作 $q_k=kv+e_k$，则 $e_k$ 落在固定有界立方体中。因此

$$
\begin{aligned}
|L(q_k)|&=|L(e_k)|=O(1),\\
\mathcal N(q_k)
&\geq k\mathcal N(v)-\mathcal N(e_k)\\
&=k\mathcal N(v)-O(1)\longrightarrow\infty.
\end{aligned}
$$


这与任何固定 $C$ 的所述估计矛盾。证毕。

### 对本稿构造的直接应用

第 2 节的固定模板为 $R_a(x)=(1-x^a)^a$，$a\in I_N$。取最大非零指数的证明已经说明这些模板在模单项式意义下乘法独立。

所以当 $|I_N|\geq2$ 时，不可能用一个只依赖 $N$ 的常数把 $M_N(q)$ 统一上界为 $|L_N(q)|$ 的倍数。特别地，固定模板不可能满足 $M_N(q)=c_N|L_N(q)|$ 对全部整数 $q$ 成立。

这是真正的无条件限制：它不假设存在任何非零整数零关系，也不依赖 Milnor 猜想的真假。它排除统一的线性模板反向估计；它没有排除只在零关系假设下成立的特殊论证，也没有排除随 $q$ 改变的更一般非线性构造。

### 推论 6.1：加入系数增长费用时的必要指数

令 $d=|I_N|\geq2$。若存在常数 $C<\infty$ 和实数 $\alpha$，使得对每个非零整数向量 $q$ 都有

$$
M_N(q)\leq C\|q\|_\infty^\alpha|L_N(q)|,
$$


则必须有 $\alpha\geq d$。若存在非零整数零关系，则任何 $\alpha$ 都不可能满足这个估计。

**证明。** 若 $L_N(q)=0$ 且 $q\ne0$，则第 4 节的定量下界 $M_N(q)\geq\|q\|_\infty/4>0$ 立即排除所述估计。

否则 $L_N$ 在整数向量上是单射。考察盒子 $\{0,\ldots,Q\}^d$ 的 $(Q+1)^d$ 个点；其 $L_N$ 值全落在长度至多 $Q\sum_a|\lambda_a|$ 的区间内。把这些互不相同的实数排序，取相邻差最小的一对，其向量差 $q_Q\ne0$ 满足

$$
\|q_Q\|_\infty\leq Q,
\qquad
|L_N(q_Q)|\leq C_NQ^{1-d}.
$$


因为 $d\geq2$，右端趋零，而任意固定有限集合中的非零整数向量具有严格正的最小 $|L_N|$ 值。因此可以选取子列，使 $H_Q=\|q_Q\|_\infty\to\infty$。由 $H_Q\leq Q$ 且 $1-d<0$，还有

$$
|L_N(q_Q)|\leq C_NH_Q^{1-d}.
$$


代入假设的反向估计与第 4 节的定量下界，得到

$$
\frac{H_Q}{4}
\leq M_N(q_Q)
\leq CC_NH_Q^{\alpha+1-d}.
$$


当 $H_Q\to\infty$ 时，这要求 $\alpha\geq d$。证毕。

这个抽屉原理推论只给出必要条件，不说明 $\alpha=d$ 时存在这样的估计。任何对全部非零整数 $q$ 成立的上述反向估计仍然会证明 Milnor 猜想，并额外提供丢番图下界，不能把它当作一个已经更容易的接口。维数 $d=1$ 不适用这里的抽屉论证。

## 9. 倒数对称化与正系数 Laurent 平均的非线性障碍

固定乘法模板之外，还可以检验一个具体的非线性操作族。以下结论适用于任意有限个正系数的归一化 Laurent 平均。

### 定理 7：正系数平均保持严格正测度

记

$$
\begin{aligned}
r_a&=aq_a,\\
s_1&=\sum_{a\in I_N}r_a,\\
s_2&=\sum_{a\in I_N}ar_a,\\
U_q(X)
&=(-1)^{s_1}X^{-s_2}R_q(X)^2\\
&=R_q(X)R_q(X^{-1}).
\end{aligned}
$$


设 $K$ 是至少含两个不同整数的有限集合，取 $c_k\in\mathbb Q_{>0}$，满足 $\sum_{k\in K}c_k=1$，并定义

$$
\Phi(U)=\sum_{k\in K}c_kU^k,
\qquad
F_q(X)=\Phi(U_q(X)).
$$


则对每个非零 $q$：

1. 全圆的有向对数平均值严格为正：

$$
   \frac1{2\pi}\int_0^{2\pi}\log|F_q(e^{it})|\,dt>0.
$$


2. 若额外假设 $L_N(q)=0$，则原短弧上的有向对数平均值同样严格为正：

$$
   \frac1{\beta_N}\int_0^{\beta_N}\log|F_q(e^{it})|\,dt>0.
$$


3. 将 $F_q$ 写成互素整数分子、分母的规范表示后，有 $m_{\max}(F_q)>0$，所以 Masser 定理给出严格正的高度极限。

**证明。** 对整数 $a$，单位圆上有

$$
(1-e^{iat})^2=-e^{iat}|1-e^{iat}|^2.
$$


按指数 $r_a$ 相乘，得到在有限个零点、极点以外

$$
U_q(e^{it})=|R_q(e^{it})|^2=e^{2H_q(t)}>0.
$$


因此令 $g(x)=\log\Phi(e^{2x})$，便有 $\log|F_q(e^{it})|=g(H_q(t))$。
设置

$$
w_k(x)=\frac{c_ke^{2kx}}{\sum_{j\in K}c_je^{2jx}}.
$$


直接求导得到

$$
g''(x)=4\left(
\sum_{k\in K}w_k(x)k^2
-\left(\sum_{k\in K}w_k(x)k\right)^2
\right)>0.
$$


严格正性来自至少两个不同的 $k$，且每个权重始终严格为正。此外，归一化给出 $g(0)=0$；若 $K_0=\max_{k\in K}|k|$，则 $|g(x)|\leq2K_0|x|$。因此下面各个积分均收敛。

需要核查严格 Jensen 所需的非恒定性。若 $H_q$ 在短弧上恒定，则 $U_q$ 在该开弧上恒定；有理函数恒等原理遂给出 $U_q$ 恒定。对于本稿的实系数圆分因子，$R_q(X^{-1})$ 与 $R_q(X)$ 在每个单位根处具有相同的零极点重数，所以 $U_q$ 将每个重数加倍，不能在非零 $q$ 时成为常数。于是 $H_q$ 在短弧上非恒定，在全圆上也非恒定。

第 4 节给出了全圆平均 $H_q=0$。严格 Jensen 不等式因此给出全圆平均 $g(H_q)>g(0)=0$。若 $L_N(q)=0$，第 3 节又给出短弧平均 $H_q=0$，相同证明给出第二项。

最后，写 $F_q=A'/B'$，其中 $A',B'$ 是互素整数多项式。由第一项，

$$
m(A')-m(B')>0.
$$


整数多项式满足 $m(B')\geq0$，而最大值积分满足
$m_{\max}(F_q)\geq m(A')$。因此 $m_{\max}(F_q)>0$。此外，$U_q$ 和 $\Phi$ 均为非恒定有理函数，所以它们的复合 $F_q$ 也非恒定。固定 $q$ 并采用互素、系数共同最大公因数为 $1$ 的整数表示后，Masser 定理可直接应用于这个固定有理函数。证毕。

### 一个常见的对称化例子

取

$$
V_q=\frac{(1+U_q)^2}{4U_q}
=\frac14U_q+\frac12+\frac14U_q^{-1}.
$$


那么

$$
\log|V_q(e^{it})|=2\log\cosh H_q(t)\geq0.
$$


对非零 $q$，其在短弧上的积分已经严格为正，且无需假设 $L_N(q)=0$。所以这种通过倒数对称化消去符号的操作，会将原正负抵消转成严格正的量。

### 排除范围

本节严格处理了 $R_q(X)R_q(X^{-1})$ 的倒数对称化，以及随后有限正系数、系数和为 $1$ 的 Laurent 平均。它包含实质性的非线性操作，不依赖固定模板的线性范数论证。

本节的短弧严格 Jensen 结论依赖正系数及归一化，不能据此断言负系数或其他有理组合也具有短弧正积分。下面可以把全圆正高度结论扩展到任意非恒定有理后复合；其证明机制和短弧 Jensen 不同。本节没有假设或展示任何违反 Milnor 猜想 B 的 primitive 整数关系。

## 10. 倒数对称化后的任意非恒定有理后复合

### 定理 8：实值对称性排除全圆零高度

固定 $q\ne0$，仍令 $U_q(X)=R_q(X)R_q(X^{-1})$。对任意非恒定有理函数 $\Phi\in\mathbb Q(T)$，令

$$
F_q(X)=\Phi(U_q(X)).
$$


则

$$
m_{\max}(F_q)>0.
$$


这里允许 $\Phi$ 含负系数、分母和任意非零有理常数，也允许 $\Phi$ 依赖已经固定的 $q$。这个结论只论及全圆最大值积分及其高度极限。

**证明。** 第 9 节已经证明 $U_q$ 非恒定，所以非恒定有理函数的复合 $F_q$ 也非恒定。倒数对称性给出

$$
F_q(X^{-1})=F_q(X).
$$


因为 $F_q$ 的系数为实数，在没有极点的单位圆点 $e^{it}$ 处有

$$
\overline{F_q(e^{it})}
=F_q(e^{-it})
=F_q(e^{it}).
$$


所以 $F_q$ 在单位圆上取实值。

把 $F_q$ 写成互素、全部系数共同最大公因数为 $1$ 的整数多项式之比 $A/B$。两者均非零。Jensen 公式保证任意非零整数多项式的 Mahler 测度非负，因此

$$
m_{\max}(F_q)\geq m(A)\geq0,
\qquad
m_{\max}(F_q)\geq m(B)\geq0.
$$


若 $m_{\max}(F_q)=0$，则 $m(A)=m(B)=0$。函数

$$
\log\max\{|A(e^{it})|,|B(e^{it})|\}-\log|A(e^{it})|
$$


几乎处处非负且积分为零，所以它几乎处处为零。交换 $A$ 与 $B$ 后也成立，故 $|A(e^{it})|=|B(e^{it})|$ 几乎处处，即 $|F_q(e^{it})|=1$ 几乎处处。

结合实值性，得到 $F_q(e^{it})^2=1$ 几乎处处。于是有理函数 $F_q(X)^2-1$ 具有无限多个非极点零点，只能恒等于零。这迫使 $F_q$ 恒等于 $1$ 或 $-1$，与非恒定性矛盾。证毕。

因此，对于本稿的非零 $q$，先作倒数对称化，再对其值进行任何非恒定的一变量有理变换，都不能把全圆最大值测度变成零。固定这个有理函数后，Masser 定理给出的高度极限也严格为正。

这一结论没有证明相应的短弧有向积分为正；对一般负系数，短弧积分的符号没有在这里确定。它也不涵盖同时保留 $X$ 和多个其他辅助函数的任意多变量构造。

## 11. 直接编码后的任意非恒定有理后复合

倒数对称化并非产生上述限制的唯一原因。直接编码 $R_q$ 在一个可指定的单位根处，通常已经具有至少二阶的零点或极点；这足以排除任意一变量有理后复合的零高度。

### 引理 9.1：有理函数最大值测度的零值分类

设 $F\in\mathbb Q(X)$ 是非零有理函数，采用互素、全部系数共同最大公因数为 $1$ 的整数表示 $F=A/B$。则

$$
m_{\max}(F)=0
\quad\Longleftrightarrow\quad
F(X)=\pm X^d,\qquad d\in\mathbb Z.
$$


**证明。** 若 $m_{\max}(F)=0$，第 10 节的非负积分论证给出

$$
m(A)=m(B)=0,
\qquad
|A(e^{it})|=|B(e^{it})|
$$


几乎处处成立。由一变量 Jensen 公式，一个非零整数多项式的测度为零，必然意味着其首项系数为 $\pm1$，全部复根的模长都不超过 $1$。

因为系数为实数，单位圆上的模长等式还给出 Laurent 多项式恒等式

$$
A(X)A(X^{-1})=B(X)B(X^{-1}).
$$


若 $A$ 有一个非零根 $\alpha$，则 $|\alpha|\leq1$，而互素性给出 $B(\alpha)\ne0$。在上式中代入 $\alpha$，得到 $B(\alpha^{-1})=0$，于是 $|\alpha^{-1}|\leq1$。因此 $|\alpha|=1$。

此时 $\alpha^{-1}=\overline\alpha$。由于 $B$ 系数实，$B(\alpha^{-1})=0$ 又迫使 $B(\alpha)=0$，与互素性矛盾。因此 $A$ 没有非零根。交换 $A$ 与 $B$，同样得到 $B$ 没有非零根。结合首项系数条件，$A$ 和 $B$ 只能分别为带符号的单项式，故 $F=\pm X^d$。

反向结论由单位圆上 $|\pm X^d|=1$ 直接验证。证毕。

这一特殊的有理函数分类使用了完整最大值积分，不是仅由有向积分 $m(A)-m(B)=0$ 推得。证明也无需调用一般多变量零 Mahler 测度分类。

### 定理 9：直接编码的一变量有理后复合障碍

令 $e_1\in\mathbb Z^{I_N}$ 表示坐标 $1$ 处为 $1$、其他坐标为零的基本向量。对每个

$$
q\notin\{0,e_1,-e_1\}
$$


和任意非恒定 $\Phi\in\mathbb Q(T)$，都有

$$
\boxed{m_{\max}(\Phi(R_q))>0.}
$$


允许 $\Phi$ 依赖已经固定的 $q$，并允许任意有理系数、分母和缩放。

**证明。** 取最大的 $a_*\in I_N$，使 $q_{a_*}\ne0$，并取一个本原 $a_*$ 次单位根 $\alpha$。由第 2 节的圆分因子分解，$R_q$ 在 $\alpha$ 处具有非零零极点重数

$$
b_{a_*}=a_*q_{a_*}.
$$


令 $m=|b_{a_*}|$。如果 $a_*\geq2$，则 $m\geq2$。如果 $a_*=1$，则 $q$ 只有第一个坐标非零；排除 $q=\pm e_1$ 后仍有 $m=|q_1|\geq2$。

写 $F=\Phi(R_q)$。因为 $\Phi$ 和 $R_q$ 都非恒定，$F$ 也非恒定。若 $m_{\max}(F)=0$，引理 9.1 给出 $F=\pm X^d$，且非恒定性保证 $d\ne0$。

下面在 $\alpha$ 处比较局部阶数。若 $R_q$ 在该点为零，则取局部函数 $z(X)=R_q(X)$；若为极点，则取 $z(X)=1/R_q(X)$。两种情况下都有

$$
z(X)=c(X-\alpha)^m+O((X-\alpha)^{m+1}),
\qquad c\ne0.
$$


相应地，把 $\Phi$ 改写为 $z$ 的有理函数 $\Psi(z)$，即 $\Psi(z)=\Phi(z)$ 或 $\Psi(z)=\Phi(1/z)$。因为 $F=\pm X^d$ 在非零点 $\alpha$ 处有限，$\Psi$ 在 $0$ 处没有极点。非恒定性给出某个整数 $e\geq1$ 和 $c_1\ne0$，使

$$
\Psi(z)=F(\alpha)+c_1z^e+O(z^{e+1}).
$$


因此 $F(X)-F(\alpha)$ 在 $\alpha$ 处的消失阶数为 $me\geq2$，特别是 $F'(\alpha)=0$。然而单项式给出

$$
F'(\alpha)=\pm d\alpha^{d-1}\ne0.
$$


矛盾。证毕。

### 例外及准确范围

两个例外不能删去。例如 $R_{e_1}=1-X$，取 $\Phi(T)=1-T$ 后便得到 $X$，其最大值测度为零。对 $R_{-e_1}=(1-X)^{-1}$，取 $\Phi(T)=1-T^{-1}$ 也得到 $X$。

不过这两个向量本来就不能是原猜想的零关系，因为

$$
L_N(\pm e_1)=\pm\Lambda(\pi/N)\ne0.
$$


这里 $\Lambda(\theta)>0$ 对 $0<\theta<\pi/2$ 成立：由 $\Lambda'(\theta)=-\log(2\sin\theta)$，它在 $(0,\pi/6)$ 递增、在 $(\pi/6,\pi/2)$ 递减，并有端点值 $\Lambda(0)=\Lambda(\pi/2)=0$。

因此，若假设一个非零原整数零关系存在，它必定落在本定理排除零高度的范围内。任何对该固定 $R_q$ 仅作一变量非恒定有理后复合的操作，都不能成为所需的零高度转换。

该结论覆盖固定 $q$ 后才选择的任意有理函数 $\Phi_q$。它没有排除同时使用多个独立辅助函数的构造，也没有给出随采样阶数变化的 $\Phi_n$ 的统一高度极限。后一情形必须重新控制随参数变化的次数、系数与极限误差。

## 12. 目前准确留下的研究接口

现有构造产生两类彼此不同的数据：

| 对象 | 已证明的含义 | 原零关系提供的信息 |
|---|---|---|
| 指定短弧积分 | 精确等于 $-2L_N(q)$ | 有向积分为零 |
| $m(P_q)=m_{\max}(R_q)$ | 全圆对数绝对值积分；非零 $q$ 时严格正 | 尚无消失结论 |
| $h(R_q(\zeta_n))$ | 趋向上面的严格正测度 | 尚无高度趋零结论 |
| 根单位零极点除子 | 整数系数的显式注入编码 | 尚无强迫约消结论 |

因此，“$L_N(q)=0$ 推出 $m_{\max}(R_q)=0$”在本稿的固定构造中只是与目标等价的待证桥梁，不能作为新增进展。新增的可证结果是显式代数对象、精确积分恒等式、统一高度下界、实际反例、固定模板的限制、正系数非线性操作的严格 Jensen 障碍，以及直接编码或倒数对称化后的一变量有理后复合限制。

若要继续这条机制，真正需要检验的是：是否存在一个保留任意 $q$ 信息的不同构造，使零关系产生可证明的全局非负量消失，而构造本身又不通过实际约消把所有周期方向一并抹去。本轮尚未找到满足这一要求的新桥梁。

## 附录 A：固定半圆的圆分系数构造

本附录提供另一个一般 $N$ 的显式编码。它将所有原线性形式放在同一个半圆上，并能直接看见取系数域范数时的信息损失。

### A.1. 清除有理线性算子的分母

令 $V_N^-=\{u\in\mathbb Q^{\mathbb Z/N}:u_{-a}=-u_a\}$，令 $T$ 为倍增的推前算子，即 $(Tu)_b=\sum_{2a=b}u_a$。该算子保持奇子空间。在基 $e_a-e_{-a}$、$0<a<N/2$ 下，每列至多有一个非零系数 $\pm1$，故谱半径至多为 $1$。于是 $4I-T$ 可逆。

令 $D_N=|\det(4I-T)|$，行列式在 $V_N^-$ 上取。把 $q$ 奇延拓为 $\widetilde q$，并定义

$$
n=D_N(4I-T)^{-1}\widetilde q.
$$


由伴随矩阵公式，$n$ 为整数奇向量。特别地，$n_0=0$；若 $N$ 为偶数，则 $n_{N/2}=0$。而且 $q\ne0\Rightarrow n\ne0$。

### A.2. 半圆积分恒等式

记 $K=\mathbb Q(\zeta_N)$，并构造

$$
\begin{aligned}
\mathcal A_q(x)&=\prod_{n_a>0}(x-\zeta_N^a)^{n_a},\\
\mathcal B_q(x)&=\prod_{n_a<0}(x-\zeta_N^a)^{-n_a},\\
\mathcal R_q&=\mathcal A_q/\mathcal B_q,\\
\mathcal H_q(t)&=\log|\mathcal R_q(e^{it})|.
\end{aligned}
$$


两多项式互素、首一，系数在 $\mathcal O_K$ 中，且各自 Mahler 测度为零。奇性给出 $\mathcal B_q=\overline{\mathcal A_q}$，以及 $\mathcal H_q(-t)=-\mathcal H_q(t)$。上面两个强制为零的坐标保证 $1$ 和 $-1$ 都不是零点或极点。

若记 $D(t)=\sum_{k\geq1}\sin(kt)/k^2=2\Lambda(t/2)$，则 $D'(t)=-\log|1-e^{it}|$，且 $D(t)+D(t+\pi)=D(2t)/2$。所以

$$
\begin{aligned}
\int_0^\pi\log|e^{it}-\zeta_N^a|\,dt
&=D(\pi+2\pi a/N)-D(2\pi a/N)\\
&=\Lambda(2\pi a/N)-4\Lambda(\pi a/N).
\end{aligned}
$$


将此式与 $(4I-T)n=D_N\widetilde q$ 配对，得到

$$
\begin{aligned}
\int_0^\pi\mathcal H_q(t)\,dt&=-2D_NL_N(q),\\
m(y\mathcal B_q-\mathcal A_q)
&=\frac1{2\pi}\int_0^\pi|\mathcal H_q(t)|\,dt\\
&\geq\frac{D_N}{\pi}|L_N(q)|.
\end{aligned}
$$


对非零 $q$，取 $0<a<N/2$ 使 $n_a\ne0$，并观察 $t=2\pi a/N$ 附近的对数奇点，便知这个 Mahler 测度严格为正。

### A.3. 两种取范数操作的区别

因为 $\overline{\mathcal R_q}=\mathcal R_q^{-1}$，成对相乘所有复共轭立即得到

$$
N_{K/\mathbb Q}(\mathcal R_q)=1.
$$


这个范数恒等式对所有 $q$ 都成立，已经丢失全部奇方向信息。

另一方面，取多项式的系数域范数

$$
\mathcal Q_q(x,y)=\prod_{\sigma\in\operatorname{Gal}(K/\mathbb Q)}
\sigma(y\mathcal B_q(x)-\mathcal A_q(x))
$$


得到非零整数多项式。Mahler 测度的乘法可加性给出

$$
m(\mathcal Q_q)=\sum_\sigma
m\bigl(\sigma(y\mathcal B_q-\mathcal A_q)\bigr)>0
\qquad(q\ne0).
$$


每个共轭项严格为正，因为共轭只会置换非零零极点重数。由此可见：比值的范数可以通过约消让结果成为 $1$，多项式的范数则积累各个嵌入的正质量。这两种操作都没有完成原有向零关系向非负测度消失的转换。

## 参考文献与复核记录

- David Masser, *Height limits, equidistribution, and dilogarithms*, Rend. Lincei Mat. Appl. 36 (2025), 627–651，DOI 10.4171/RLM/1085。[公开全文](https://ems.press/content/serial-article-files/52569)。本稿使用的是固定有理函数的高度极限及其最大值积分定义。
- David W. Boyd, *Kronecker's theorem and Lehmer's problem for polynomials in several variables*, J. Number Theory 13 (1981), 116–121。[出版社页面](https://www.sciencedirect.com/science/article/pii/0022314X81900330)。这是多变量零 Mahler 测度分类的背景；本稿第 7 节所需的特殊类别已经给出直接证明。
- David W. Boyd and Fernando Rodriguez-Villegas, *Mahler's Measure and the Dilogarithm $I$*, Canadian J. Math. 54 (2002), 468–492。[出版社页面](https://www.cambridge.org/core/journals/canadian-journal-of-mathematics/article/mahlers-measure-and-the-dilogarithm-i/85ADE50E3B3E825FDF7B5D9C174E44FC)。其研究对象包括由圆分多项式构成的 $p(x)y-q(x)$，与本稿的 Jensen 检验机制相关。

随附的 verify_route9.py 使用整数及 fractions.Fraction 核对圆分因子分解、Fourier–Möbius 反演和相关代数归一化，实际结果见 verification.json。有限计算用于排查实现与常数错误；本稿全部一般分母结论以上述解析和代数证明为依据。
