# Lobachevsky 研究：可复核推导与研究入口

日期：2026-09-22。

本文对应对 `proffitteoy/Lobachevsky` 的研究调查。下文分清三个层次：引用的既有定理、本轮独立推导、计算检验。这里没有证明 Milnor 有理角值线性无关猜想。几何部分以 Chesebro 等人的 drum 体积公式为输入，给出进一步推导；这些推导尚未经过独立审稿，首创性亦未完成穷尽性核查。

## 1. 记号及来源

采用 $\Lambda(x)=-\int_0^x\log|2\sin u|\,du$，因此 $\Lambda(x)=\frac12\Im\operatorname{Li}_2(e^{2ix})$。记 $G=L(2,\chi_{-4})$，$L_{-d}=L(2,\chi_{-d})$。

所用主要来源：

- [M] Milnor, *Computation of volume*, Thurston 讲义第 7 章，§7.1，印刷页 159：猜想 A/B、分布关系、附加候选基。
- [D] Chesebro–Lanier–McQuire–Morgan–Purcell–Segerman, *Volumes of ideal hyperbolic drums*, arXiv:2602.22389v1，Theorem 1、§3。下面的 $z_2,z_3$ 和体积起始公式来自该文。
- [FG] Futer–Guéritaud, *From angled triangulations to hyperbolic structures*, arXiv:1004.0440v2，Lemmas 5.1、5.3：理想四面体体积及角变量上的严格凹性。
- [LL] Lai–Li, *A partial result towards the Chowla–Milnor conjecture*, arXiv:2505.12687v2，Theorem 1.5。其 Hurwitz zeta 下界不能直接移作本项目的有理维数下界。
- [CDT] Calegari–Dimitrov–Tang, *The linear independence of 1, ζ(2), and L(2,χ−3)*, arXiv:2408.15403v2，Theorem A。
- [B] Ben Barber, *Small sums of five roots of unity*, arXiv:2104.15057v2，§6，Theorem 8 及其后推论；该处引用 Lam–Leung 对最小单位根零和的分类。

## 2. 小分母的精确算术约化

### 2.1 N=8

设 $A=\Lambda(\pi/8)$，$B=\Lambda(3\pi/8)$。由二倍分布关系及奇性，$A-B=G/4$。在 Fourier 级数中配对奇数指标，得到

$$
A+B=\frac{\sqrt2}{2}L_{-8},\qquad
A=\frac G8+\frac{\sqrt2}{4}L_{-8},\quad
B=-\frac G8+\frac{\sqrt2}{4}L_{-8}.
$$

因此 Milnor 猜想的 N=8 情形等价于 $G$ 与 $\sqrt2L_{-8}$ 在 $\mathbb Q$ 上线性无关，也等价于 $\sqrt2L_{-8}/G\notin\mathbb Q$。这不等同于 Catalan 常数的无理性。

### 2.2 N=12

设 $A=\Lambda(\pi/12)$，$B=\Lambda(5\pi/12)$。二倍关系给出 $A-B=\Lambda(\pi/6)/2=3\sqrt3L_{-3}/16$。另一组合的 Fourier 系数在偶数处为零，在奇数处为 $\chi_{-4}(m)(1-3\mathbf1_{3\mid m})$，故

$$
A+B=\frac23G,\qquad
A=\frac G3+\frac{3\sqrt3}{32}L_{-3},\quad
B=\frac G3-\frac{3\sqrt3}{32}L_{-3}.
$$

于是 N=12 等价于 $G$ 与 $\sqrt3L_{-3}$ 的有理线性无关性。CDT 的 $1,\pi^2,L_{-3}$ 无关性没有提供这两种周期之间的比较。

供同时逼近方法使用的积分表示为

$$
G=-\int_0^1\frac{\log x}{1+x^2}\,dx,\quad
L_{-3}=-\int_0^1\frac{\log x}{1+x+x^2}\,dx,\quad
L_{-8}=-\int_0^1\frac{(1+x^2)\log x}{1+x^4}\,dx.
$$

积分中的代数归一化仍须保留；这些表示自身不证明有理线性无关。

### 2.3 全共轭矩阵不能代替单坐标无关性

对于 N=5，设 $A=\Lambda(\pi/5)$，$B=\Lambda(2\pi/5)$。全共轭值矩阵为

$$
\begin{pmatrix}A&B\\B&-A\end{pmatrix},\qquad\det=-(A^2+B^2)\ne0.
$$

即使假设 $A/B$ 是有理数，矩阵依然可逆。因此“调节子矩阵可逆”和“第一行在有理数上无关”逻辑上不同。不能未经证明将数值等式施以所谓圆分 Galois 作用。

## 3. Drum：形状关系与半扭角下最优高度

取 $n\ge3$，$t=\pi/n$，$r=e^d>1$，$0\le\theta\le t$。令

$$
a=e^{2it},\quad b=re^{i\theta},\quad
z=z_2=\frac{b-a}{1-a},\quad
z_3=\frac{ab-a}{b-a}=a\left(1-\frac1z\right).
$$

这里 $z_3=a(1-1/z)$ 是将两个形状联系起来的关键。以 Bloch–Wigner 函数 $D(z)=\Im\operatorname{Li}_2(z)+\log|z|\arg(1-z)$ 记体积，[D] 给出 $\mathcal V_n(d,\theta)=n[D(z)+D(z_3)]$。$D$ 是有符号函数；$z_3$ 在下半平面时不能取绝对值。

当 $\theta=t$，置 $s=\sin t$、$c=\cos t$、$Q=r^2-2rc+1$，有 $z=1/2+i(r-c)/(2s)$，且 $|z_3|=1$。Bloch–Wigner 的微分恒等式为

$$
dD(z)=\log|z|\,d\arg(1-z)-\log|1-z|\,d\arg z.
$$

分别求导，得到

$$
\frac{\partial D(z)}{\partial r}=-\frac{s}{Q}\log\frac{Q}{4s^2},\qquad
\frac{\partial D(z_3)}{\partial r}=\frac{s}{Q}\log\frac{4r^2s^2}{Q}.
$$

所以

$$
\frac1n\frac{\partial\mathcal V_n(\log r,t)}{\partial r}
=\frac{2s}{Q}\log\frac{4rs^2}{Q}.
$$

因为 $r+r^{-1}$ 在 $r>1$ 严格增加，导数恰好一次由正变负。半扭角子族唯一最优高度为

$$
\boxed{d_n^*=\operatorname{arcosh}\left(\cos\frac\pi n+2\sin^2\frac\pi n\right).}
$$

例如 $n=3$ 时 $r^*=2+\sqrt3$；$n=5$ 时 $r^*=(3+\sqrt5)/2$。数值检查与 [D] Table 1 所列所有 n 对应吻合；证明依赖上面的导数计算，不依赖数值吻合。

## 4. 全局最大值的角变量证明草稿

本节给出基于 [D] 公式的完整论证链，供独立复核，不能仅以“对称性”替代。

### 4.1 正向区域的上界

由参数范围，$\Im z>0$。设形状 $z$ 的三个角为 $A,B,C>0$，$A+B+C=\pi$，其中 $A=\arg z$、$B=-\arg(1-z)$。则 $\arg(1-1/z)=C$。

当 $0<C<\pi-2t$ 时，$z_3$ 也在上半平面，它的一个角是 $C+2t$，另外两个角之和为 $\pi-C-2t$。

固定一个角，另两个角相等时理想四面体体积唯一最大。这可由 [FG] 的严格凹性得出，也可直接对 $\Lambda(x)+\Lambda(S-x)$ 求二阶导数：结果是 $-\sin S/(\sin x\sin(S-x))<0$。

故

$$
\frac{\mathcal V_n}{n}\le F_t(C)
=2\Lambda\left(\frac{\pi-C}{2}\right)+\Lambda(C)
+\Lambda(C+2t)+2\Lambda\left(\frac{\pi-C-2t}{2}\right).
$$

第一个四面体的等号条件 $A=B$ 等价于 $\Re z=1/2$。利用
$\Re z=1/2-r\sin(\theta-t)/(2\sin t)$，在给定参数域内它等价于 $\theta=t$。这时 $|z_3|=1$，第二个四面体的等号条件也自动满足。上界的等号条件可由实际 drum 实现。

直接求导得

$$
F_t'(C)=-\log\left[4\sin\frac C2\sin\left(\frac C2+t\right)\right].
$$

括号中的乘积在 $0<C<\pi-2t$ 严格增加，左端极限为 0，右端极限为 $4\cos t\ge2$。因此 $F_t$ 有唯一极大点

$$
C_*(t)=\arccos(\cos t-1/2)-t,
$$

即 $\cos(C_*+t)=\cos t-1/2$。将 $r=\cos t+\sin t\cot(C_*/2)$ 代回，得到第 3 节的 $d_n^*$。

### 4.2 排除负向和退化区域

当 $C+2t\ge\pi$，$z_3$ 位于实轴或下半平面，于是 $D(z_3)\le0$，故 $\mathcal V_n/n\le D(z)\le v_3$，其中 $v_3=3\Lambda(\pi/3)$ 是正则理想四面体体积。

需要证明上节的可达到最大值严格大于 $v_3$。记 $H(t)=F_t(C_*(t))$，$0<t\le\pi/3$。由于 $C_*\le\pi/3$，并且 $4\sin(C_*/2)\sin(C_*/2+t)=1$，有

$$
H'(t)=-2\log\left[2\sin(C_*/2+t)\right]<0.
$$

所以 $H(t)\ge H(\pi/3)=4G/3>v_3$。最后一个严格不等式可用简单级数尾界证明：$G>8/9$；写 $L_{-3}=\sum_{m\ge0}g(m)$，$g(x)=(3x+1)^{-2}-(3x+2)^{-2}$ 递减，故
$L_{-3}<3/4+9/400+1/60=947/1200$，从而 $v_3<947\sqrt3/1600<32/27<4G/3$。

因此负向区域不可能产生全局最大值。结合正向区域的唯一等号条件，得到在给定 congruence 参数域内唯一的全局最大值候选，并完成上述公式输入下的证明链：

$$
\theta_n^*=\pi/n,\qquad d_n^*=\operatorname{arcosh}(\cos(\pi/n)+2\sin^2(\pi/n)),
\qquad M_n=nF_{\pi/n}(C_*(\pi/n)).
$$

本结论的优先权尚待专门检索。[D] v1 §3 将唯一性、半扭角最优列为数值观察。这里没有声称已联系作者或已获得他们认可。

## 5. 大 n 渐近、极限形状与长高度退化

### 5.1 最大体积的渐近

设 $u(t)=C_*(t)+t=\arccos(\cos t-1/2)$。它在 $t=0$ 附近是偶解析函数，$u(0)=\pi/3$、$u(t)=\pi/3+t^2/\sqrt3+O(t^4)$。将它代入

$$
H(t)=2\Lambda((\pi-u(t)+t)/2)+2\Lambda((\pi-u(t)-t)/2)
+\Lambda(u(t)-t)+\Lambda(u(t)+t)
$$

并使用 $\Lambda'=-\log(2\sin)$、$\Lambda''=-\cot$，得到

$$
H(t)=2v_3-\frac{\sqrt3}{2}t^2+\frac{\sqrt3}{12}t^4+O(t^6).
$$

因此

$$
M_n=2nv_3-\frac{\sqrt3\pi^2}{2n}+\frac{\sqrt3\pi^4}{12n^3}+O(n^{-5}),
\qquad d_n^*=\frac{\sqrt3\pi}{n}-\frac{\pi^3}{\sqrt3n^3}+O(n^{-5}).
$$

特别地，$M_n/n\to2v_3$ 且 $M_{n+1}-M_n\to2v_3$。注意：一般而言，前一个极限单独并不蕴含后一个；这里通过更强的余项控制同时得到两者。

即使暂不使用全局唯一性，第一个极限仍有更短的证明：任意 $D(z_2),D(z_3)\le v_3$ 给出 $M_n\le2nv_3$；在 $d=\sqrt3\pi/n,\theta=\pi/n$ 的族上，两个形状都趋于 $e^{i\pi/3}$，给出匹配下界。严格凹性和二阶 Taylor 估计进一步给出 $2nv_3-M_n=O(1/n)$，也足以得到相邻增量极限。

### 5.2 极限形状作为更大的研究方向

取 $d=x/n,\theta=y/n$，其中 $x>0,0\le y\le\pi$ 固定。则

$$
z_2\longrightarrow1-\frac{y}{2\pi}+i\frac{x}{2\pi},\qquad
z_3\longrightarrow\frac{x+iy}{x+i(y-2\pi)}.
$$

这给出完整的归一化体积极限函数，而不只是最大值常数。$(x,y)=(\sqrt3\pi,\pi)$ 对应两个正则理想四面体。后续可研究局部一致收敛、带导数的收敛、近最大体积蕴含的形状接近性，以及对非正则底边扰动的稳定性。

### 5.3 固定 n 的长高度退化

固定 n 后，$d\to\infty$ 时 $z_2\to\infty$、$z_3\to a$。由 $D(\infty)=0$、$D(e^{2it})=2\Lambda(t)$，

$$
\mathcal V_n(d,\theta)\longrightarrow2n\Lambda(\pi/n).
$$

利用 $D(w)=\Im w(1-\log|w|)+O(|w|^2|\log|w||)$ 和 $D(1/w)=-D(w)$，可进一步导出在 $0\le\theta\le t$ 上一致的展开

$$
\mathcal V_n(d,\theta)=2n\Lambda(t)
+2n\sin t\cos(t-\theta)e^{-d}\bigl[d+1-2\log(2\sin t)\bigr]
+O_n(de^{-2d}).
$$

此处 n 固定；若同时令 n 增大，需要另外控制隐含常数。

## 6. 有理角参数的分类与 N=5 的几何重述

下面只讨论上述自然四面体分解中的角参数，不断言排除所有其他分解或所有其他有理角体积恒等式。

最优形状的角都是 $\pi$ 的有理倍数，当且仅当 $u=\arccos(\cos(\pi/n)-1/2)$ 是 $\pi$ 的有理倍数。因为 $t=\pi/n$ 已有理，条件等价于 $C_*=u-t$ 有理。

若 u 为有理角，等式 $2\cos u-2\cos t+1=0$ 变成五个单位根的零和：

$$
e^{iu}+e^{-iu}-e^{it}-e^{-it}+1=0.
$$

[B] §6 的分类说明，五个单位根的零和由旋转后的正五边形给出，或分成正三角形与一对相反点。在 $0<t\le\pi/3$、$\pi/3<u\le\pi/2$ 的范围，正五边形情形给出 $t=\pi/5,u=2\pi/5$；相反点只能是 $e^{iu}$ 与 $e^{-iu}$，于是 $u=\pi/2,t=\pi/3$。

因此上述特定分解中最优角参数全为有理角的 n 恰为 3 和 5。该分类由引用的单位根分类及上面的推导得到；其作为 drum 应用的新颖性仍待核查。

n=5 时 $C_*=\pi/5$，故

$$
M_5=5\bigl[3\Lambda(\pi/5)+\Lambda(2\pi/5)\bigr].
$$

正则理想五边形悬挂所得双锥体的体积为 $B_5=10\Lambda(\pi/5)$，因此

$$
\frac{M_5}{B_5}=\frac32+\frac12\frac{\Lambda(2\pi/5)}{\Lambda(\pi/5)}.
$$

Milnor 的 N=5 情形恰等价于 $M_5/B_5$ 无理。这建立了极值几何与该特殊值猜想之间的精确桥梁；等价改写本身不证明无理性。

## 7. 连续候选基的精确形式实验

`check_formal_bases.py` 采用奇性后留下 $x_1,\ldots,x_{\lfloor(N-1)/2\rfloor}$，对每个素因子 $p\mid N$ 加入

$$
x_{pa}-p\sum_{j=0}^{p-1}x_{a+jN/p}=0\qquad(0\le a<N/p),
$$

指标按模 N、奇性约化。使用有理数上的精确行消元，计算商空间维数，以及互素指标集合和前 $\varphi(N)/2$ 个连续指标在商中的秩。

本轮完整运行 **3≤N≤400，共398个分母**，三个维数均等于 $\varphi(N)/2$。逐项结果保存在 `formal_basis_results.json`。这证明这些有限矩阵的秩事实，不证明函数求值映射单射，也没有单靠实验解决跨任意更高分母产生的形式关系问题。

研究目标可以是：给出连续候选基转换矩阵在一般 N 上非奇异的结构证明，进而证明在 Milnor B 成立的前提下附加候选基猜测也成立。素数幂族和含两个不同素因子的族可以分步处理。通用 Kubert 模块相关内容必须先查 Milnor 1983 原文，不能直接把这一方向宣称为未研究领域。

## 8. 方法方向的精确边界

### 8.1 有理线性形式而非代数矩阵换基

若 $H_a=\zeta(2,a/N)-\zeta(2,1-a/N)$，有限 Fourier 变换的系数通常在圆分扩域 K 内。一般只能由 $H\subset K V$ 得到
$\dim_{\mathbb Q}\langle H\rangle\le[K:\mathbb Q]\dim_{\mathbb Q}V$。当域次数随 N 增长时，LL 的对数下界会被这一损失抵消。

真正需要构造的是整数系数形式 $A_{0,m}+\sum_{j\in I_N}A_{j,m}\Lambda(\pi j/N)$，并同时控制非零性、系数增长和误差衰减；或者建立额外的下降结构，使代数系数可以转回有理系数。直接对真实周期“取迹”不自动合法。

### 8.2 有界高度证书

定义 $\delta_N(H)=\min_{0\ne c\in\mathbb Z^{I_N},\|c\|_\infty\le H}|\sum c_j\Lambda(\pi j/N)|$。有限 H 可通过完备枚举/格枚举和严格区间误差得到真正的无关系证书。PSLQ 未输出关系不属于这类证书。

固定支持集合和固定高度 H 时，小角展开能够证明当 N 足够大无关系：若 $\sum c_jj\ne0$，首项由 $\log N$ 控制；若它为零，检查 $\sum c_jj\log j$；仍为零则依次检查奇次矩。有限不同正整数指标的 Vandermonde 矩阵保证不可能所有奇次矩为零。此定性结论较容易，研究价值在于让 H 和支持大小随 N 增长并获得有效阈值。

## 9. 计算文件说明

- `formal_basis_results.json`：3≤N≤400 的精确有理矩阵结果。
- `numerical_checks.json`：65 位小数工作精度下的公式核验；包含 N=8/12 约化、半扭角导数、极值公式、渐近系数、N=5 几何公式、60 个随机参数比较。
- `verify_reductions_and_drums.py`：重算数值结果。
- `check_formal_bases.py`：重算指定范围的精确形式秩。

数值部分没有使用区间算术，不能称为严格浮点误差证书。它用于发现归一化与符号错误；数学论证见正文。
