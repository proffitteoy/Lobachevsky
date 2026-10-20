# 路线七：一般导子的共同解析圆盘、精确共形半径及 Wronskian 复核

2026-10-18。本文是独立推导与审读稿。证明下述一般导子共同源的真实全局解析地图、其可计算的共形半径，以及外 Wronskian 的整性和非零性。本文不证明 Milnor 猜想。几何上界只约束本文指定的两抛物元圆盘，不能用作所有其他地图的上界。

## 1. 共同源与固定归一化

设 $N\geq3$，$\zeta=\exp(2\pi i/N)$，$K=\mathbb Q(\zeta+\zeta^{-1})$，$I_N=\{1\leq a<N/2:(a,N)=1\}$。固定非零整数方向 $(q_a)_{a\in I_N}$，令

$$
U(m)=\sum_{a\in I_N}q_a\frac{\zeta^{am}-\zeta^{-am}}{\zeta-\zeta^{-1}},\qquad
\xi_U=\sum_{m\geq1}\frac{U(m)}{m^2}.
$$

$U$ 是奇 $N$ 周期的 $\mathcal O_K$ 值函数，且 $\xi_U=2\sum_aq_a\Lambda(\pi a/N)/\sin(2\pi/N)$。因此原关系等价于指定实嵌入下的 $\xi_U=0$。以下仅在这一嵌入施加关系。

取 $q=\exp(2\pi i\tau)$，

$$
b_U(\tau)=\sum_{m\geq1}\frac{U(m)q^m}{m^2(1+q^m)},\quad
x(\tau)=\frac{\lambda(2\tau)}{16}=q-8q^2+44q^3-192q^4+\cdots,
$$

$$
F(\tau)=\vartheta_3(2\tau)^2
=\sum_{n\geq0}\binom{2n}{n}^2x^n,\qquad
s=x(1-16x),\qquad D=q\frac{d}{dq}.
$$

则 $Dx=sF^2$。$x$ 是 $X_0(4)$ 的主模，三个 cusp 值为 $0,1/16,\infty$。$F$ 在上半平面无零点；$x$ 在上半平面没有极点，且作为无椭圆点曲面的主模没有临界点。

基本 theta 与 lambda 恒等式可对照 NIST DLMF §§20.7(viii)、20.9：

- https://dlmf.nist.gov/20.7.viii
- https://dlmf.nist.gov/20.9

### 1.1 模性的一项自足核对

定义绝对收敛格点和

$$
\mathfrak G_U(\tau)=\sum_{(m,n)\in\mathbb Z^2\setminus\{(0,0)\}}
\frac{U(m)}{(m\tau+n)^3}.
$$

$U(0)=0$，所以没有 $m=0$ 项。对 $\gamma\in\Gamma_1(N)$，格点换元保持 $m\bmod N$，直接给权 $3$ 模性。将 $m$ 与 $-m$ 配对，并使用

$$
\sum_{n\in\mathbb Z}(z+n)^{-3}
=-\frac{(2\pi i)^3}{2}\sum_{k\geq1}k^2e^{2\pi ikz}
\quad (\operatorname{Im}z>0),
$$

得到 $E_U=-\mathfrak G_U/(2\pi i)^3=\sum_{m,k\geq1}U(m)k^2q^{mk}$，进而

$$
D^2b_U=E_U(\tau)-8E_U(2\tau).
$$

右侧是 $\Gamma_1(2N)$ 上权 $3$ 全纯 Eisenstein 形式。所有 cusp 的全纯性也可直接把变换后的格点和按第一格点坐标展开：常数项和正 Fourier 项以外没有其他项。

### 1.2 共同有限 level

固定有限个正整数 $d_0,\ldots,d_{r-1}$，定义 $H_j=F b_U(d_j\tau)$，并取

$$
M=\operatorname{lcm}(4,2Nd_0,\ldots,2Nd_{r-1}).
$$

本稿取 $M\geq8$。对 $N\geq3$ 的上述最小公倍数已经如此；为避免特殊的小 level，也允许将 $M$ 再乘 $2$。只有在每个 $d_j\mid d_{r-1}$ 时，才可把 $M$ 简写成 $\operatorname{lcm}(4,2Nd_{r-1})$。

$D^2b_U(d_j\tau)$ 与 $F$ 都在这一共同有限 level 上模化。由两个齐次解 $F,\tau F$ 得到共同二阶算子

$$
\mathcal L=x(1-16x)\partial_x^2+(1-32x)\partial_x-4,
\qquad
\mathcal L(Fb)=\frac{D^2b}{sF^3}.
$$

右侧是有限模曲线上的代数函数。因此每个固定 $H_j$、有限个这样的函数的乘积、导数及 Wronskian 都是 $K(x)$ 上 holonomic 函数。扩大 $r$ 时，实际共同 level 和微分阶数需要重新计算。

## 2. 指定目标的全阶全纯性与群不变性

令 $S\tau=-1/\tau$。当 $t\downarrow0$ 时，支配收敛给 $b_U(id_jt)\to\xi_U/2$。在原关系 $\xi_U=0$ 下，这一极限为零。

写 $b_j=b_U(d_j\tau)$，$v_j(z)=z b_j(-1/z)$。Bol 恒等式给

$$
v_j''(z)=z^{-3}b_j''(-1/z).
$$

右侧在共同宽度 $M$ 下是收敛的非负 Fourier 级数。积分两次，$v_j$ 等于次数至多二的多项式加收敛 Fourier 级数。$b_j(-1/z)$ 的有界性使二次系数为零；其极限零再使一次系数为零。所以 $v_j$ 本身是全纯的 $e^{2\pi iz/M}$ 级数。另一方面

$$
\frac{F(-1/z)}{z}=-\frac{i}{2}\vartheta_3(z/2)^2
$$

也在这一宽度下全纯。因此 $H_j(-1/z)=[F(-1/z)/z]v_j(z)$ 是完整收敛的 cusp 级数，没有残余 $u^n\log u$ 项。

令 $T=\begin{pmatrix}1&1\\0&1\end{pmatrix}$，$U_M=\begin{pmatrix}1&0\\M&1\end{pmatrix}$。base 的 $q$ 级数给 $T$ 不变性；上述目标展开给 $ST^MS^{-1}=U_M^{-1}$ 不变性。由恒等定理，所有 $H_j$ 都在整个上半平面被

$$
G_M=\langle T,U_M\rangle
$$

固定。这里使用的是原关系带来的真实解析恒等式。

## 3. 两 cusp、一 funnel 的共同圆盘

### 定理 1

对 $M>4$，$G_M$ 自由秩为 $2$，$\mathbb H/G_M$ 的签名是亏格 $0$、两个 cusp、一个 funnel。填入两个 cusp 后得到共形圆盘 $X_M$。

**证明。** 取 Ford 域

$$
\mathcal F_M=\{\tau\in\mathbb H:|\operatorname{Re}\tau|\leq1/2,
\ |M\tau-1|\geq1,\ |M\tau+1|\geq1\}.
$$

$T$ 配对两条竖边，$U_M$ 配对两个等距圆。两个圆的半径是 $1/M$、圆心是 $\pm1/M$，仅在 $0$ 相切。$M>4$ 保证它们与竖边严格分离。由边配对定理，或对这两对外域直接使用 ping-pong，得到离散自由群，且只有两处抛物顶点循环：$\infty$ 与 $0$。无椭圆元。

域的剩余两段普通实边经端点配对形成一个边界分量。该边界的群字可取 $TU_M^{-1}$，其迹的绝对值为 $M-2>2$，故这是一个 funnel。边配对所得拓扑是有两个 puncture 的圆盘；等价地自由秩 $2$ 给 Euler 特征 $-1$，配合两个 cusp、一个 funnel 得亏格 $0$。

双曲 funnel 的度量可写成 $dt^2+\ell^2\cosh^2t\,d\theta^2$。变量 $\int_0^t(\ell\cosh u)^{-1}du$ 在 $t\to\infty$ 时有有限极限，所以该端可添入一条解析边界圆。填两个 cusp 后得到紧 bordered 圆盘的内部，因而其共形类型是单位圆盘。证毕。

这属于经典双抛物元 Schottky 边配对的实参数情形；背景可对照 Gilman–Waterman, *Classical Two-parabolic T-Schottky groups*：https://arxiv.org/abs/math/0701572 。上面的特定域、两个 cusp 和单 funnel 已直接识别。

### 定理 2：实际公共解析地图

取共形同构 $\psi:\mathbb D\to X_M$，把 $0$ 送到 base cusp，令 $\varphi_M=x\circ\psi$。则 $\varphi_M:\mathbb D\to\mathbb C$ 全纯，$\varphi_M(0)=0$、$\varphi_M'(0)\neq0$。在原关系下，全部 $H_j$ 及下文的 $B_r$ 都在同一张地图上单值全纯。

**证明。** $x$ 在上半平面无极点，且两个填入的 cusp 分别映到 $0,1/16$，故 $x$ 在 $X_M$ 全纯。第 2 节已经证明 $H_j$ 下降并在两个填入点全纯。

在目标令 $u=e^{2\pi iz/M}$、$\tau=-1/z$。有

$$
x(-1/z)=\frac{1-\lambda(z/2)}{16},\qquad
x-\frac1{16}=-u^e+O(u^{2e}),\qquad e=M/4.
$$

因此 $s/(dx/du)=-u/e+O(u^2)$。若 $h=r(r-1)/2$，则

$$
B_r=s^h W_x(H_0,\ldots,H_{r-1})
=\left(\frac{s}{dx/du}\right)^h W_u(H_0,\ldots,H_{r-1})
$$

在目标全纯。其他点没有新增极点。

若实际候选基使用 $\theta_x^kH_j$，其目标极点阶至多 $ek$。统一乘 $(1-16x)^B$，$B\geq\max k$，即可清除全部这些极点。这个乘数是常数项为 $1$ 的整数多项式，不改变 LCM 分母上界。仅由目标函数本身全纯，不能省略这一候选基检查。证毕。

对数域嵌入 $\sigma:K\hookrightarrow\mathbb R$，定义系数共轭源的实际尖点周期 $\xi_{U,\sigma}=\sum_{m\geq1}\sigma(U(m))/m^2$。当 $\xi_{U,\sigma}\neq0$ 时，可使用原 $q$ 圆盘。上述两 cusp 填充不能自动复制给其他嵌入；这里没有把 $\sigma$ 作用到一个尚未证明代数的周期数上。

## 4. 圆盘共形半径的精确级数

定义 $R_M=|\varphi_M'(0)|$。以下几何量与未知周期及关系方向无关。

### 定理 3

对整数 $M\geq8$，设 $\mathcal W_M$ 是非平凡双陪集 $\Gamma_\infty\backslash G_M/\Gamma_\infty$ 的下述唯一代表集合，其中 $\Gamma_\infty=\langle T\rangle$：

$$
W=U_M^{n_1}T^{m_1}U_M^{n_2}\cdots T^{m_{\ell-1}}U_M^{n_\ell},
\qquad n_i,m_i\in\mathbb Z\setminus\{0\}.
$$

记 $c(W)$ 为矩阵下左项。则

$$
\boxed{\log R_M=2\pi^2\sum_{W\in\mathcal W_M}\frac1{c(W)^2}.}
$$

该级数绝对收敛。

### 4.1 双陪集求和的收敛控制

令

$$
a=\frac{\pi^2}{3},\qquad
r_M=\frac{1+\sqrt{1-4/M}}2,\qquad
\lambda_M=Mr_M^2=\frac{M-2+\sqrt{M(M-4)}}2.
$$

$c(W)$ 是序列 $Mn_1,m_1,Mn_2,\ldots,m_{\ell-1},Mn_\ell$ 的 continuant。定义 $K_0=1$、$K_1=a_1$、$K_j=a_jK_{j-1}+K_{j-2}$。相邻 $|a_ja_{j-1}|\geq M$，而

$$
\left|\frac{K_j}{a_jK_{j-1}}\right|
\geq1-\frac1{M r_M}=r_M
$$

由归纳成立；初始比值是 $1$。故

$$
|c(W)|\geq M\lambda_M^{\ell-1}
\prod_{i=1}^{\ell}|n_i|\prod_{i=1}^{\ell-1}|m_i|.
$$

注意 $\sum_{n\neq0}n^{-2}=a$。依次对全部指数和词长求和，得到

$$
\frac{a}{M^2}\leq C_M:=\sum_Wc(W)^{-2}
\leq\frac{a}{M^2}\sum_{\ell\geq1}
\left(\frac{a^2}{\lambda_M^2}\right)^{\ell-1}
=\frac{a}{M^2(1-a^2/\lambda_M^2)}.
$$

$M\geq8$ 时 $\lambda_M>a$，故收敛。左侧仅保留 $\ell=1$ 的全部 $U_M^n$ 双陪集。

### 4.2 正调和函数与 base 常数项

定义

$$
E_M(\tau)=\sum_{\gamma\in\Gamma_\infty\backslash G_M}
\operatorname{Im}(\gamma\tau).
$$

每个非平凡双陪集由 $WT^k$、$k\in\mathbb Z$ 给出其左陪集；自由群的两个不相同 cusp 稳定子相交平凡，所以没有重复。若 $W$ 的下行为 $(c,d)$，则

$$
\sum_{k\in\mathbb Z}\operatorname{Im}(WT^k\tau)
=\frac1{c^2}\sum_{k\in\mathbb Z}
\frac{y}{(x+k+d/c)^2+y^2}
=\frac{\pi}{c^2}\frac{\sinh(2\pi y)}{\cosh(2\pi y)-\cos(2\pi(x+d/c))}.
$$

上一节的 $C_M<\infty$ 保证上半平面紧集上的一致收敛。故 $E_M$ 是正调和、$G_M$ 不变的函数，并且

$$
E_M(x+iy)=y+\pi C_M+O(e^{-2\pi y})
\quad (y\to\infty),
$$

余项在 $x\bmod1$ 上一致。

### 4.3 目标 cusp 没有残余极点

因为 $|c(W)|\geq M$ 且 $\gcd(c,d)=1$，每个 $d/c$ 都不是整数。对 $t\downarrow0$，每一项满足

$$
\pi t\frac{\sinh(2\pi t)}{\cosh(2\pi t)-\cos(2\pi d/c)}\longrightarrow0,
$$

并被 $\pi t\coth(\pi t)$ 一致控制。结合 $C_M<\infty$ 的支配收敛，得到 $tE_M(it)\to0$。

$E_M$ 在 $0$ cusp 的穿孔局部圆盘上是正调和函数。正调和函数的孤立奇点分解只有非负倍的 $-\log|u|$ 与可去的调和项；这里 $u=e^{2\pi iz/M}$、$\tau=-1/z$。若 log 系数非零，则 $tE_M(it)$ 有正极限。上式排除了它，所以 $E_M$ 在填入目标点后可去。这一论证没有把单个径向有限值直接当作一般全纯判据。

### 4.4 funnel 边界值为零

双陪集中的 $-d/c=W^{-1}\infty$ 是群的极限点，落在极限集中。Ford 域的普通实边的任意紧子弧与所有这些点及其整数平移有正距离。在该子弧上，前述周期 Poisson 核一致为 $O(y)$，总和被 $C_M$ 控制，故 $E_M\to0$。通过边配对，这给整个 funnel 共形边界的零边界值。

因此，填入两个 cusp 并添入 funnel 边界后，$2\pi E_M$ 在 base 以外调和，在边界为零，在 base 的主部是 $-\log|q|$。Dirichlet Green 函数的唯一性给

$$
2\pi E_M=-\log|z|,\qquad z=\psi^{-1}.
$$

base 的局部关系为 $q=R_Mz+O(z^2)$，旋转可使首系数为正。比较两式中的常数项，得到 $\log R_M=2\pi^2C_M$，从而完成定理 3 的证明。

## 5. 有效几何界与 level 成本

### 推论 4

对 $M\geq8$，

$$
\frac{2\pi^4}{3M^2}
\leq\log R_M
\leq\frac{2\pi^4}{3M^2}\frac1{1-(\pi^2/(3\lambda_M))^2}.
$$

特别

$$
\log R_M=\frac{2\pi^4}{3M^2}+O(M^{-4}),
\qquad 0<\log R_M<\frac{96}{M^2}.
$$

最后一个有理常数界可完全用有理比较核对：$\pi^2<79/8$、$\lambda_M\geq\lambda_8=3+2\sqrt2>29/5$，故乘 $M^2$ 后的上界严格小于

$$
\frac{6241}{96}\frac1{1-(79/24)^2/(29/5)^2}
=\frac{31492086}{328391}<96.
$$

下面的小数只展示上述闭式上下界，没有把它们称作对 $R_M$ 的数值积分证书。

| $M$ | $\log R_M$ 下界 | $\log R_M$ 上界 |
|---:|---:|---:|
| 8 | 1.0146780316 | 1.4891213428 |
| 12 | 0.4509680140 | 0.5069634721 |
| 16 | 0.2536695079 | 0.2686583153 |
| 24 | 0.1127420035 | 0.1153317710 |
| 48 | 0.0281855008 | 0.0283305474 |
| 96 | 0.0070463752 | 0.0070550189 |

若 $M'$ 是 $M$ 的真倍数，则 $G_{M'}\subset G_M$ 给填后圆盘之间的全纯映射，在 target 有分歧；Schwarz 引理于是给 $R_{M'}<R_M$。上面的级数界进一步量化了其衰减。

对需要闭盘邻域全纯的判据，可使用 $\varphi_M(\rho z)$，$\rho<1$。它的全部拉回函数在闭盘邻域全纯，几何特征量有限。只要 $\rho>R_M^{-1}$，仍保留正的 $\log|\rho\varphi_M'(0)|$。但它不大于 $\log R_M$，并且正值不表示已支付判据的能量与算术费用。

### 5.1 对特定直接微分模预算的后果

固定 $d\geq1$，考虑一个直接微分模方案：同一候选基有 $m$ 行，其中 $m-t$ 行有整数 Taylor 系数，剩余 $t\in\{1,2\}$ 行使用 $D_{\lfloor n/d\rfloor}^2$ 的纯 LCM 类型。这里 $m\geq t$，并使用 $M=\operatorname{lcm}(4,2Nd)$ 及本文的两 cusp 圆盘。按递增费用排列后，其已指定的纯 LCM 数组给

$$
\tau=\frac{2}{d}\frac{m^2-(m-t)^2}{m^2}
=\frac2d\left[1-\left(\frac{m-t}{m}\right)^2\right].
$$

同图中已经存在的 $m-t$ 个整数基函数，在零算术费用的 CDT 不等式下给 $E\geq(m-t)S$。因此，全部 $m$ 行若想满足严格获胜条件 $S>\tau+E/m$，必先满足

$$
S>\frac{m\tau}{t}=\frac4d-\frac{2t}{dm}\geq\frac2d.
$$

本文地图给相反的严格上界 $S\leq\log R_M<2/d$。当 $d=1$ 时，$M\geq8$ 给 $S<96/64=3/2<2$；当 $d\geq2$ 时，$M\geq2Nd\geq6d$ 给 $S<8/(3d^2)\leq4/(3d)<2/d$。所以这份固定地图与指定纯 LCM 直接微分模证书不能获胜。

若只希望使用更简洁的粗常数，也可由 $\pi^2<10$、$\lambda_M\geq M-3\geq5$ 直接得到 $\log R_M<120/M^2$。它在 $d=1$ 时给 $15/8<2$，在 $d\geq2$ 时给 $10/(3d^2)\leq5/(3d)<2/d$，同样足够。

这是一个明确接口的排除。它依赖这里明示的整数基线、$t$ 行纯 LCM 类型和同一 $G_M$ 地图；不排除其他地图、多 cusp 新群、不同辅助族、比该纯 LCM 证书更细的真实约消或 moving Hankel 本身。CDT 来源：https://www.math.uchicago.edu/~fcale/papers/L2chi.pdf ，相关 refined 类型与数域接口应与本项目的逐步推导一同使用。

## 6. 一般 $N$ 的外 Wronskian：独立复核

以下取 $d_j=d_0\,2^j$，$0\leq j<r$，$d_0\geq1$，以及 $h=r(r-1)/2$。

### 6.1 精确恒等式

Wronskian 的 gauge 和坐标变换公式给

$$
s^hW_x(Fb_0,\ldots,Fb_{r-1})
=F^{-r(r-2)}\det(D^i b_j)_{0\leq i,j<r},
\qquad b_j=b_U(d_j\tau).
$$

这里既未丢掉齐次周期 $F$，也没有把非线性坐标替换当作普通 Hankel 不变量。

### 6.2 首活跃项及非零性

令 $r_N=\varphi(N)/2$，$m_*=\min\{m\geq1:U(m)\neq0\}$。则 $m_*\leq r_N$。

证明：对 $m=1,\ldots,r_N$，矩阵条目 $\sin(2\pi am/N)$ 可写成 $\sin(2\pi a/N)$ 乘在互异点 $\cos(2\pi a/N)$ 上取值的第 $m-1$ 个 Chebyshev 多项式。各多项式次数依次为 $0,\ldots,r_N-1$，首系数非零；因此矩阵行列式是非零常数乘 Vandermonde。非零 $q_a$ 不可能使这全部 $r_N$ 行都为零。

每个 $b_j$ 的最低项是 $U(m_*)q^{m_*d_j}/m_*^2$。于是

$$
\operatorname{ord}_xB_r=m_*d_0(2^r-1),
$$

首系数为

$$
\left(\frac{U(m_*)}{m_*^2}\right)^r
\prod_{0\leq i<j<r}m_*(d_j-d_i)\neq0.
$$

这是全阶严格非零性，不需要原关系，也没有除去首系数造成的算术成本。

### 6.3 不依赖 $r$ 的全素数 LCM 上界

记 $D_n=\operatorname{lcm}(1,\ldots,n)$、$D_0=1$。则

$$
D_{\lfloor n/d_0\rfloor}^{\,2}
D_{\lfloor n/(3d_0)\rfloor}[x^n]B_r\in\mathcal O_K.
$$

证明：把每个 $b_j$ 展成 $\sum_{m,k\geq1}U(m)(-1)^{k-1}q^{d_jmk}/m^2$，再按列展开行列式。某一项的分母来自 $\prod_jm_j^2$，其分子含 $\prod_{i<j}(d_jm_jk_j-d_im_ik_i)$。

逐个素数幂 $p^a$，设 $h_a$ 个 $m_j$ 被 $p^a$ 整除。Vandermonde 至少贡献 $\binom{h_a}{2}$ 层，故净分母层数至多

$$
2h_a-\binom{h_a}{2}
\leq2\mathbf1_{h_a\geq1}+\mathbf1_{h_a\geq2}.
$$

若 $h_a\geq1$，该项总 $q$ 次数至少 $d_0p^a$；若 $h_a\geq2$，两个不同列至少耗 $(d_0+2d_0)p^a=3d_0p^a$。这正由声明的两种 LCM 因子支付。没有排除 $p=2$；$d_j$ 的额外 $2$ 进赋值只可能改善估计。

$F\in1+x\mathbb Z[[x]]$，所以任意整数次幂 $F^{-r(r-2)}$ 都整。$x(q)\in q+q^2\mathbb Z[[q]]$ 且其逆 $q(x)$ 也整，LCM 窗口随次数单调，故乘该单位并作反替换保持上界。

### 6.4 实际微分候选基仍须另行验收

若将 $B_r$ 送入需要整个微分候选基的判据，还必须处理同图上的全部所需导数。对任意固定有限集合 $\theta_x^kB_r$，取不小于其中最大 $k$ 的整数 $B$，统一乘 $(1-16x)^B$ 即可清除目标尖点的有限阶极点：$B_r$ 在局部参数 $u$ 上全纯，而 $\theta_x^kB_r$ 的极点阶至多为 $ek$。$\theta_x$ 在 base 仅把第 $n$ 项乘以整数 $n$，且共同乘数是常数项为 $1$ 的整数多项式，所以第 6.3 节的 LCM 上界仍有效。

本文尚未计算 $B_r$ 的实际最小微分 rank，也未构造并验收与该 rank 匹配的完整独立候选基及其整个 type 阵列。因此，三 LCM 的单函数整性结论，以及固定导数继承的上界，均不能视作已经获得 CDT 的最终证书。

### 6.5 moving 阶数的真实几何成本

上述族使用的共同 level 至少是 $2Nd_02^{r-1}$，因此本文地图满足

$$
\log R_M<\frac{24}{N^2d_0^2\,4^{r-1}}.
$$

这是一项需要和整个算术数组、系数域以及能量同时核算的真实损失。未归一的 $B_r$ 已非零且已整化，但这些结论没有提供小于 $1$ 的整数范数。

## 7. 可以继续扩充的真实 cusp 配对

对任意 $\ell\geq1$，若奇数 $c\mid 2^\ell+1$，在指定上半平面径向 continuation 到 $\tau=a/c$ 时，$q^{d_j}$ 与 $q^{2^\ell d_j}$ 互为逆。奇阶单位根的 $1+q^m$ 统一远离零，因此绝对收敛逐项给

$$
\lim_{\tau\to a/c}\bigl[b_U(d_j\tau)+b_U(2^\ell d_j\tau)\bigr]=\xi_U.
$$

关系下，Bol 论证使

$$
K_{j,\ell}=F\bigl[b_U(d_j\tau)+b_U(2^\ell d_j\tau)\bigr]
$$

在这些指定 cusp 全阶全纯。最低项、Wronskian 首项和上述 LCM 推导保持；共同 level 则必须上升到同时容纳两个 dilation。该结论只认证给定路径标记的 cusp，并未声称其任意 Eichler continuation 都全纯。

## 8. 有限覆盖与 trace 的适用边界

设某个局部正则奇点的单值化矩阵为 $\exp N$，$N$ 非零幂零。有限分歧指数 $e$ 的覆盖把它变成 $\exp(eN)$，而 $\ker(\exp(eN)-I)=\ker N$；有限覆盖不消除该幂零单值化。乘有限阶代数零点也不消除非零 $u^a(\log u)^k$ 的 log 层。

有限 trace 对应推前局部系统中的一个线性投影。它单值的充要条件是该投影消去实际单值化差，等价于在相关轨道子空间上消去全部 $N$ 层；消除有限代数分支排列本身不保证这个条件。

这不妨碍第 3 节的开放解析圆盘：那里保留覆盖和路径信息，只利用原关系真正杀掉的两个 cusp 单值化，而没有要求原 $x$ 平面上全局单值。它也不排除其他多周期线性组合产生新的真实消去。

## 9. 结论范围

本稿交付了三项正向结果：一般 $N$ 的公共全局单值圆盘、该圆盘精确共形半径的可控级数、以及统一 Wronskian 的全素数整性和严格非零性。指定直接微分模预算可被本图的有效上界排除；更强的多 cusp 地图、完整 moving Hankel 衰减与最终范数不等式仍须独立建立。

仓库现有 N12 源与限制的核对入口：

- https://github.com/proffitteoy/Lobachevsky/blob/main/research/routes/period-coupling-20261004/README.md
- https://github.com/proffitteoy/Lobachevsky/blob/main/research/routes/period-coupling-20261004/common-apery/RETURN_CUSP_HOLOMORPHY_ZH.md
- https://github.com/proffitteoy/Lobachevsky/blob/main/research/routes/period-coupling-20261004/common-apery/new-coordinate/ARITHMETIC_WINDOW_LOG_AUXILIARIES_ZH.md
- https://github.com/proffitteoy/Lobachevsky/blob/main/research/routes/period-coupling-20261004/wronskian/COUPLED_CUSP_CONSTRUCTIONS_ZH.md

这些旧文中的限定范围保持。本稿没有把它们改写成一般猜想已经完成。
