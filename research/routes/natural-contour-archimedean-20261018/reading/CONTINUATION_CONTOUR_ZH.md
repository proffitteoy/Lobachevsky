# 线路④续推：整体虚轴积分与精确的 $\log16$ 解析率

> 阅读维护：2026-10-20。来源：[逐字节原件](../CONTINUATION_CONTOUR_ZH.md)。本页保留完整正文，仅规范数学分隔符和迁移链接；证明与历史复核的归属不变。缺附件的链接指向本路线的交付边界，不代表附件已经提供。


日期：2026-10-18。原矩阵基线：Lobachevsky 提交 c1415b65b05e3f5e670587fd0ad5226419b377ad。结论作用于原自然矩阵，不把新的分母下界当作上界；主猜想仍未闭合。

## 1. 结论

固定 $N\ge3$，$0\ne q\in\mathbb R^{I_N}$，令 $s_N=\sin(2\pi/N)>0$、$u(k)=\sum_aq_a\sin(2\pi ak/N)/s_N$，以及

$$
\mathcal M_n(i,j)=\sum_{k\ge1}\frac{u(k)}{(k+Ni)(k+Nj)},\qquad 0\le i,j<n.
$$


记 $a_* =\min\{a\in I_N:q_a\ne0\}$。本稿证明

$$
\boxed{\limsup_{n\to\infty}n^{-2}\log|\det\mathcal M_n|
\le-c(a_*),\qquad
c(a)=\log4+(a+1)\log(a+1)-a\log a.}
\tag{1}
$$


$c(a)$ 严格递增，因此对全部方向统一有 $c(a_*)\ge c(1)=\log16$。
在指定实嵌入的原关系成立时，$\mathcal M_n=A_n$，所以同一结论直接用于原代数辅助数。

## 2. 整个周期和的虚轴表示

定义偶亚纯函数

$$
F_q(z)=-\frac\pi{s_N}\sum_{a\in I_N}q_a
\frac{\sin((\pi-2\pi a/N)z)}{\sin\pi z}.
\tag{2}
$$


它在每个正整数 $k$ 的留数为 $u(k)$；留数为零时对应极点可去。原点也是可去点。定义偶实权

$$
\mu_q(y)=\frac1{s_N}\sum_{a\in I_N}q_a
\frac{\sinh((\pi-2\pi a/N)y)}{\sinh\pi y},
\qquad F_q(iy)=-\pi\mu_q(y).
\tag{3}
$$


原点按连续延拓解释。对 $y>0$，每一项满足

$$
0<\frac{\sinh((\pi-\theta)y)}{\sinh\pi y}
=e^{-\theta y}\frac{1-e^{-2(\pi-\theta)y}}{1-e^{-2\pi y}}
\le e^{-\theta y}\quad(0<\theta<\pi).
$$


所以令 $Q=\sum_a|q_a|$、$\theta_*=2\pi a_*/N$，有全局界
$|\mu_q(y)|\le(Q/s_N)e^{-\theta_*|y|}$。

对于任意正实数 $x_i,x_j$，在右半平面给 $F_q(z)/((z+x_i)(z+x_j))$ 作矩形围道积分。右边界取半整数，水平边界先趋于上下无穷，再使右边界趋于正无穷。$F_q$ 在这些边界沿虚方向指数下降，右边界积分由二次分母趋零。右半平面仅有正整数处的留数。因此

$$
\boxed{\sum_{k\ge1}\frac{u(k)}{(k+x_i)(k+x_j)}
=\frac12\int_{\mathbb R}
\frac{\mu_q(y)}{(x_i+iy)(x_j+iy)}\,dy.}
\tag{4}
$$


这一步在取绝对值之前处理了整个周期和。它没有逐项分开圆分极点颜色。
式 (4) 只在 $x_i,x_j>0$ 使用；下标零将在第 7 节通过有限次展开单独处理。

## 3. 单重 Cauchy 积分

先取正下标主块 $x_i=N i$，$1\le i\le m$。Andréief 恒等式给

$$
\det\mathcal M_{[1,m]}
=\frac1{2^m m!}\int_{\mathbb R^m}
\prod_{j=1}^m\mu_q(y_j)
\det\left[\frac1{x_i+iy_j}\right]_{i,j=1}^m{}^2\,dy.
\tag{5}
$$


积分绝对收敛。Cauchy 公式给

$$
\left|\det[(x_i+iy_j)^{-1}]\right|^2
=\frac{\Delta(x)^2\Delta(y)^2}
{\prod_{i,j}(x_i^2+y_j^2)}.
$$


故令

$$
Z_m(a)=\frac{\Delta(N,2N,\ldots,mN)^2}{2^m m!}
\int_{\mathbb R^m}
\frac{\Delta(y)^2e^{-(2\pi a/N)\sum_j|y_j|}}
{\prod_{i,j}((Ni)^2+y_j^2)}\,dy,
\tag{6}
$$


便有 $|\det\mathcal M_{[1,m]}|\le(Q/s_N)^mZ_m(a_*)$。

这是一次整体围道变换之后的绝对值证书；式 (5) 内的实际复相位仍可能带来额外收缩。本文准确求解式 (6)，没有将它称为实际有符号行列式的准确渐近。

## 4. 化为一维加权能量

作变量替换 $y_j=Nm t_j$，并使用
$\Delta(N,\ldots,mN)^2=N^{m(m-1)}\prod_{j=1}^{m-1}(j!)^2$。
Stirling 求和后，所有尺度因子的二次项为 $-3m^2/2$。

相应外场为

$$
V_a(t)=\int_0^1\log(s^2+t^2)\,ds+2\pi a|t|
=\log(1+t^2)-2+2|t|\arctan(1/|t|)+2\pi a|t|,
\tag{7}
$$


其中 $V_a(0)=-2$。令

$$
\mathcal F(a)=\sup_{\nu\in\mathcal P(\mathbb R)}
\left\{\iint\log|t-u|\,d\nu(t)d\nu(u)-\int V_a\,d\nu\right\}.
\tag{8}
$$


则

$$
\lim_{m\to\infty}m^{-2}\log Z_m(a)=-\frac32+\mathcal F(a).
\tag{9}
$$


说明式 (9) 的上下界：对数相互作用先从下方截断，使用去对角经验测度及加权 Fekete 极值。线性外场使这些极值配置紧致；在积分上界中保留任意小的 $\varepsilon m\sum|t_j|$ 作为可积余量，剩余外场以 $a-\varepsilon/(2\pi)$ 处理，然后让 $\varepsilon\downarrow0$。离散外场 $m^{-1}\sum_{i=1}^m\log((i/m)^2+t^2)$ 与式 (7) 的积分项相差 $O(\log m/m)$，且对全实轴一致：在 $|t|\le1/m$ 单独比较首区间与 $\log s^2$，其余区间使用单调 Riemann 和；在 $|t|>1/m$ 同一比较直接成立。

积分下界可取任意紧支撑有界密度概率测度，使用乘积测度与 Jensen 不等式。密度上界、阶乘和测度质量只贡献 $O(m\log m)$。把平衡测度先截去零点及端点附近，再平滑，即可逼近其能量。这也证明上下界使用的是同一个外场极值。

加权能量的变分条件与加权 Fekete 极值背景可参见 E. B. Saff, [Logarithmic Potential Theory with Applications to Approximation Theory, §6](https://pages.cs.wisc.edu/~deboor/sat/papers/14/14.pdf)。本文的外场、平衡密度和常数在下一节显式计算。

## 5. 平衡测度的显式解

以下允许任意实参数 $a>0$。记

$$
c=2a+1,\qquad A=(c^2-1)^{-1/2},\qquad R=\sqrt{1+A^2}=cA.
$$


平衡测度支撑于 $[-A,A]$，密度为

$$
\rho_a(t)=\frac1\pi\left[
c\log\frac{A+\sqrt{A^2-t^2}}{|t|}
-\operatorname{arctanh}\frac{\sqrt{A^2-t^2}}R
\right],\qquad 0<|t|<A.
\tag{10}
$$


### 5.1 正性、质量及变分条件

为核对式 (10)，先将它写成

$$
\rho_a(t)=\frac{2a}{\pi}\log\frac{A+\sqrt{A^2-t^2}}{|t|}
+\int_0^1\frac{s\sqrt{A^2-t^2}}{\pi\sqrt{s^2+A^2}(t^2+s^2)}\,ds.
\tag{11}
$$


两个部分均正。第一部分的质量为 $2aA$，第二部分的质量为
$\int_0^1(1-s/\sqrt{s^2+A^2})ds=1+A-R$。
总质量为 $1+(2a+1)A-R=1$。

第一部分是弧正弦密度的连续叠加；在支撑内部，其对数势导数的两倍为 $2\pi a\operatorname{sgn}t$。
对第二部分中固定 $s>0$ 的密度，其 Cauchy 变换为

$$
G_s(z)=\frac{z-(s/\sqrt{s^2+A^2})\sqrt{z^2-A^2}}{z^2+s^2},
$$


平方根在无穷远与 $z$ 同支。在 $\pm is$ 的表观极点可去；边界值与无穷远质量确定上述密度。
所以在 $(-A,A)$ 内，$2\Re G_s(t)=2t/(t^2+s^2)$。
把两部分相加即得 $2U^{\rho_a}(t)-V_a(t)$ 在支撑上为常数。这里 $U$ 采用 $\log|t-u|$ 的符号约定。

在 $t>A$，第一部分给
$V'_{a,0}(t)-2(U^{\rho_{a,0}})'(t) =2\pi a-4a\arcsin(A/t)>0$。
固定 $s$ 的第二部分给
$2s\sqrt{t^2-A^2}/(\sqrt{s^2+A^2}(t^2+s^2))>0$。
故 $V_a-2U^{\rho_a}$ 在右侧严格增大；左侧由偶性得到相同结论。这核对了全实轴的变分不等式。

这些条件确定能量极大值。等价地，将任意概率测度与 $\rho_a$ 的差记为零质量有符号测度 $\eta$，则 $I(\eta)\le0$；配合刚证明的变分不等式，直接得到其能量不超过 $\rho_a$ 的能量。

### 5.2 极值常数

式 (10) 的一次绝对矩可以直接积分：

$$
\int|t|\rho_a(t)dt
=\frac1\pi\operatorname{arctanh}(1/c)
=\frac1{2\pi}\log\frac{a+1}a.
\tag{12}
$$


例如使用
$\int_0^At\log((A+\sqrt{A^2-t^2})/t)dt=A^2/2$
及
$\int_0^At\operatorname{arctanh}(\sqrt{A^2-t^2}/R)dt =RA/2-\operatorname{arctanh}(A/R)/2$
即可得到式 (12)。

把 $\rho_a$ 与 $\rho_{a+h}$ 分别代入两个变分问题，得到左右差商夹逼；由式 (12) 连续性，

$$
\mathcal F'(a)=-2\pi\int|t|\rho_a(t)dt=-\log\frac{a+1}a.
$$


积分常数由 $a\to\infty$ 确定：缩放 $x=at$ 后，外场趋于 $2\pi|x|-2$，支撑趋于 $[-1/2,1/2]$。其平衡密度是 $s\in[0,1/2]$ 上弧正弦概率密度的均匀平均，因此势在零点为
$2\int_0^{1/2}\log(s/2)ds=-\log4-1$，一次绝对矩为
$2\int_0^{1/2}(2s/\pi)ds=1/(2\pi)$。变分常数为 $-2\log4$，故能量为 $1/2-\log4$。这直接给
$\mathcal F(a)+\log a\to1/2-\log4$。
亦可把式 (11) 缩放后逐项积分取得此极限；对数奇点可由 $1+|\log|x||$ 及其平方作共同可积控制。
因此

$$
\boxed{\mathcal F(a)=a\log a-(a+1)\log(a+1)+\frac32-\log4.}
\tag{13}
$$


式 (9)、(13) 得 $\lim m^{-2}\log Z_m(a)=-c(a)$。

## 6. 缺一个节点的子式具有同一二次上界

后文需要从 $\{1,\ldots,m+1\}$ 中删去任意一个节点，且行、列删去位置可以不同。对纯 Hermitian Gram 行列式，Cauchy 积分仍为式 (6) 的同型式。

先考察行列使用相同节点集的情形。与 $\{1,\ldots,m\}$ 相比，至多用节点 $m+1$ 替换某个 $1\le r\le m$。Vandermonde 的比值是 $\binom m{r-1}$，故其对数为 $O(m)$，统一于删除位置；删除 $m+1$ 时比值为 $1$。外场差由
$m^{-1}\log(((1+1/m)^2+t^2)/((r/m)^2+t^2))$
给出，绝对值不超过 $O(\log m/m)$，同样统一于 $t\in\mathbb R$ 和 $r$。

因此所有这样的主 Gram 子式都满足 $-c(a)m^2+o(m^2)$ 的统一对数上界。
行列删除位置不同时，对式 (5) 使用 Cauchy–Schwarz，得到对应两个主 Gram 行列式几何平均的上界。所以全部所需交叉子式也满足同一统一二次上界。

## 7. 返回原来含下标零的矩阵

记 $\mathcal M_n=\begin{pmatrix}\xi&b^{\mathsf T}\\b&T\end{pmatrix}$，其中 $T$ 使用下标 $1,\ldots,n-1$。无须假设 $T$ 可逆，精确展开为

$$
\det\mathcal M_n=\xi\det T-b^{\mathsf T}\operatorname{adj}(T)b.
$$


$\xi$ 与各 $b_j$ 都有只依赖固定 $N,q$ 的统一绝对值上界。
$\det T$ 使用第 3–5 节；伴随矩阵的每个元素使用第 6 节。至多 $(n-1)^2+1$ 项以及固定系数只贡献 $o(n^2)$。
这就得到原首主块的式 (1)，并且完全避免了在虚轴积分中错误地使用 $x_0=0$。

## 8. 与完整范数合账

对于 $N=12$ 的任何可能非零有理关系，$q_1\ne0$，所以 $a_*=1$。本稿把同一自然矩阵的指定实处保证率从 $239/100$ 提高到 $\log16$。

结合已知真实分母下界，仍有

$$
\frac{48}{13}-\log16>0.
$$


配套《非零周期嵌入的精确行列式渐近》证明另一嵌入没有二次指数费用或收缩。因此，本稿的虚轴绝对值证书仍不能得到整数范数小于 $1$。式 (13) 已给出该指数权虚轴包络的准确能量值，继续只优化这个外场不会提高该包络的二次率。

配套《覆盖原首主块的精确相位分解》进一步把 $N=12$ 原行列式分成此准确 Gram 因子与一个实对称压缩的行列式；其后者仍未被定量控制到足够强的全阶尺度。完整分母上界也未达到所需门槛。本文不声称完成 Milnor 猜想 B。

## 9. 证据与范围

配套程序在 $N=3,5,8,12$、包含变号方向的十二个矩阵元素上，以 Arb 球积分核对式 (4) 与原有限和／周期定义。无限积分尾部使用
$(Q/s_N)e^{-\theta_*T}/(\theta_*T^2)$ 控制。
有限检查只核对归一化与恒等式；式 (1) 的一般量词和精确常数由以上证明承担。

