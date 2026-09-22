# 基本恒等式与易混淆点

记录日期：2026-09-22。以下是对基础公式的本地推导，不作为新的研究成果。

## 1. Fourier、Clausen 和二重对数

由 $-\log(2\sin\theta)$ 在 $0<\theta<\pi$ 的 Fourier 展开积分，并连续延拓，得到

$$
\Lambda(\theta)=\frac12\sum_{n=1}^{\infty}\frac{\sin(2n\theta)}{n^2}
=\frac12\operatorname{Cl}_2(2\theta)
=\frac12\operatorname{Im}\operatorname{Li}_2(e^{2i\theta}).
$$

右侧级数绝对收敛。因子 $1/2$ 和变量中的 $2\theta$ 都不能省略。

对正整数 $m$，利用

$$
\sum_{j=0}^{m-1}e^{2\pi i n j/m}=
\begin{cases}m,&m\mid n,\\0,&m\nmid n,\end{cases}
$$

得到

$$
\sum_{j=0}^{m-1}\Lambda(\theta+j\pi/m)
=\frac1m\Lambda(m\theta).
$$

这直接核对了分布关系的系数和方向。负整数情形由奇性及剩余类重排得到。

## 2. 非零性与平凡情形

$\Lambda(0)=\Lambda(\pi/2)=0$，且

$$
\Lambda'(\theta)=-\log(2\sin\theta),\qquad 0<\theta<\pi/2.
$$

导数在 $(0,\pi/6)$ 为正，在 $(\pi/6,\pi/2)$ 为负。故 $\Lambda$ 先从 0 严格增加，再严格减少至 0，在整个开区间 $(0,\pi/2)$ 上均为正。

对 $N=3,4,6$，$I_N=\{1\}$。单个非零实数在 $\mathbb Q$ 上线性无关，因此这些情形立即成立。

若 $G=\sum_{m\geq0}(-1)^m/(2m+1)^2$ 为 Catalan 常数，则

$$
\Lambda(\pi/4)=\frac G2.
$$

于是 $N=4$ 的猜想与 $G$ 的无理性不是同一问题。把 $1$ 加入数族会改变问题。

## 3. 模 3 特殊值的归一化

因为 $\sin(2\pi n/3)=(\sqrt3/2)\chi_{-3}(n)$，

$$
\Lambda(\pi/3)=\frac{\sqrt3}{4}L(2,\chi_{-3}).
$$

分布关系还给出

$$
\Lambda(\pi/6)=\frac32\Lambda(\pi/3).
$$

注意方向：原始讲义的例子是 $\Lambda(\pi/3)=\frac23\Lambda(\pi/6)$。这也说明不同分母之间存在必需先消去的关系。

## 4. 与 Hurwitz zeta 的 Fourier 联系

将绝对收敛级数按模 $N$ 的剩余类分组，对整数 $a$ 有

$$
\Lambda(\pi a/N)
=\frac1{2N^2}\sum_{r=1}^{N}
\sin\left(\frac{2\pi ar}{N}\right)\zeta(2,r/N).
$$

配对 $r$ 与 $N-r$ 后：

$$
\Lambda(\pi a/N)
=\frac1{2N^2}\sum_{1\leq r<N/2}
\sin\left(\frac{2\pi ar}{N}\right)
\left[\zeta(2,r/N)-\zeta(2,1-r/N)\right].
$$

这个式子包含**所有** $1\leq r<N/2$，不只互素指标。变成只含互素指标的公式还需要约化论证。正弦系数为代数数，通常不是有理数。

因此不能从有关 Hurwitz zeta 差值的 $\mathbb Q$-维数结论直接得出 $V_N$ 的同一维数结论。一个简单反例说明原因：$(1,\sqrt2)$ 在 $\mathbb Q$ 上线性无关；可逆代数矩阵 $\operatorname{diag}(1,1/\sqrt2)$ 将其变成 $(1,1)$，后者有理线性相关。

## 5. 数值与形式代数的边界

已知关系生成的形式商空间有预期维数，只说明候选关系系统的结构；实际求值仍可能有额外核。浮点矩阵秩或 PSLQ 未发现小系数关系也不排除大系数关系。后续笔记需要分别标注这三个层次。
