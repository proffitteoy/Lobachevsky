# 闭双曲三维流形上的小体积域共轭

**命题（本地推导，2026-11-24）。** 设 $M_n$ 为 $S^3$ 沿 $5_2$ 结的 $n$ 重循环分枝盖。存在无穷多个 $n\to\infty$，使 $M_n$ 是闭定向双曲三维流形，其完整几何表示在某个代数域嵌入下的共轭 $\rho_n$ 全群忠实、像在 $\mathrm{PSL}_2(\mathbb C)$ 中稠密，且特征是孤立点。选取定向后有
$$
0<\operatorname{Vol}(\rho_n)=O(n^{-2}),\qquad
\operatorname{Vol}(M_n)\sim n\,\operatorname{Vol}(S^3\setminus 5_2).
$$
因此 $\operatorname{Vol}(M_n)\operatorname{Vol}(\rho_n)\to0$。在这类真共轭上，常数正下界和 $c/\operatorname{Vol}(M)$ 型的统一正下界都不成立。复共轭给出相反的体积符号。这个结论允许闭流形和域嵌入随 $n$ 变化。

## 分枝盖上的两个几何结构

记 $V(\alpha)$ 为 $S^3$ 沿 $5_2$ 结赋锥角 $\alpha$ 的双曲锥流形体积。其双曲区间为 $0<\alpha<\alpha_0$，$\alpha_0\in[2\pi/3,\pi)$ 为欧氏退化角。$V(\alpha)$ 在 $\alpha\downarrow0$ 时趋于结补空间的完整体积。设 $p/n$ 为既约正分数，$\alpha=2\pi p/n<\alpha_0$。把此结构拉回 $M_n$，分枝结上的总锥角为 $2\pi p$。子午线绕行一周的局部 holonomy 已平凡，故从结补空间提升的表示下降为整个闭流形基本群的表示 $\rho_{n,p}$。在 $p=1$ 时度量光滑，$\rho_{n,1}$ 为完整几何表示，$\operatorname{Vol}(M_n)=nV(2\pi/n)$。[Abrosimov–Mednykh，2021，定理 8.1、8.2](https://doi.org/10.4171/irma/33-1/20)

当 $p>1$ 时，展开映射在分枝曲线处连续延拓。以核心测地线为轴，垂直角坐标的周期为 $2\pi p$，其展开取模 $2\pi$，核心本身映到轴。因而在普适盖上得到整个闭流形群等变的映射，轴外为保向局部等距。可按角向细分管邻域，让映射在每个扇区上分片光滑。对分片光滑的等变映射，拉回双曲体积形式在基本域上的积分就是有向表示体积，可由分片直化及 Stokes 公式得到。由于分枝曲线为零测集，曲线外覆盖次数为 $n$，
$$
\operatorname{Vol}(\rho_{n,p})=nV(2\pi p/n)>0 .
$$
特别地，拉回锥角超过 $2\pi$ 时仍然能直接计算这个配对。[Luo–Tillmann–Yang，闭流形表示体积，§4.6](https://arxiv.org/pdf/1004.2992#page=11)

## 小体积表示是指定几何表示的域共轭

取结群的两个子午线生成元 $a,b$。在 $\mathrm{SL}_2$ 提升中，两者迹均为 $t=2\cos(\alpha/2)$，两种提升允许同时改变这两个迹的符号。记 $x=2\cos\alpha=t^2-2$、$y=\operatorname{tr}(ab)$。$5_2$ 的 Riley 方程为
$$
P_x(y)=y^3-(3+x)y^2+(4+3x)y-(3+2x)=0 .
$$
不可约表示的共轭类由 $(t,t,y)$ 确定。具体地，若 $m+m^{-1}=t$，文献式 (3.1) 给出上、下三角的两个生成矩阵，非对角项分别为 $1$ 与 $y-x$。在上述有理角处这也给出代数矩阵代表。[Tran–Yadav，2026，§3.2 式 (3.1)、§5.2](https://doi.org/10.1007/s00031-026-09973-z)

先证明这里的几何根 $y$ 非实。若结群表示可约，其射影像固定一个理想点。把该点移到上半空间的无穷远，高度记为 $u$，则 $-dX\wedge dY/(2u^2)$ 是该点稳定群不变的双曲体积形式原函数。拉回后在闭流形上积分为零，与刚得到的 $nV(\alpha)>0$ 矛盾。故几何表示不可约。若 $y$ 为实数，由于 $t$ 亦为实数，复共轭表示有相同的三个迹，遂与原结群表示在 $\mathrm{SL}_2(\mathbb C)$ 中共轭。限制到分枝盖后，复共轭反转有向体积，而目标群内的共轭保持它，仍将推出 $nV(\alpha)=0$。这些论证同时适用于源角 $2\pi/n$ 和目标角 $2\pi p/n$。

在源角处取全实域 $F=\mathbb Q(2\cos(\pi/n))$。因 $(p,n)=1$，可取 $r\equiv p\bmod n$ 且 $(r,2n)=1$。若 $n$ 奇且 $p$ 偶，取 $r=p+n$ 即可。由 $\zeta_{2n}\mapsto\zeta_{2n}^{r}$ 得到 $F$ 的实嵌入 $\tau$。它将源角的 $x$ 送到目标角的 $x$，将 $t$ 送到目标角的 $\pm t$。同时翻转两个生成元的提升符号即可配合这一迹的选择，$y$ 保持原值。

令 $f$ 为源角几何根 $y_1$ 在 $F$ 上的首一最小多项式。该根非实，故 $\deg f\ge2$。写 $P_{x_1}=fg$，则 $\deg g\le1$。在目标角处，$\tau(g)$ 为实系数的常数或一次式，目标角的非实几何根 $y_p$ 必属于 $\tau(f)$。因此 $\tau$ 可延拓为将 $y_1$ 送到这个指定 $y_p$ 的嵌入，并可继续延拓为 $\overline{\mathbb Q}$ 的自同构 $\sigma_n$。三迹相同保证 $\sigma_n$ 将源角的整个射影表示送到目标角的射影表示，准许目标群中一次共轭。这一步同时覆盖三次多项式特化后可约的情形。

两表示都通过 $\pi_1(S^3\setminus5_2)/\langle\!\langle\mu^n\rangle\!\rangle$，其中 $\mu$ 为子午线。这个群到 $\mathbb Z/n$ 的子午线满射以 $\pi_1(M_n)$ 为核。把域共轭限制到此同一个子群即得 $\rho_{n,p}=\rho_{n,1}^{\sigma_n}$，等号准许共轭。这里 $\sigma_n$ 不要求对不同 $n$ 一致。

## 为什么闭流形全群忠实、孤立且像稠密

域自同构保留每个群字是否为标量，故完整表示的全群忠实性传到 $\rho_{n,p}$。闭双曲流形的 Calabi–Weil 刚性给出完整 holonomy 的伴随系数 $H^1$ 为零。由有限胞腔分解产生的伴随上链复形，其矩阵在表示的数域上有定义。域嵌入保留秩，因此 $\rho_{n,p}$ 的 $H^1$ 也为零。这给出相对于整个闭流形群的局部刚性和孤立特征。[Hodgson–Kerckhoff，闭双曲流形局部刚性](https://www.cambridge.org/core/books/abs/kleinian-groups-and-hyperbolic-3manifolds/harmonic-deformations-of-hyperbolic-3manifolds/82F9FF85F0DBB02753B2EE75C7885B44)

对 $p>1$，Schläfli 公式 $V'(\alpha)=-\ell(\alpha)/2<0$ 给出 $0<\operatorname{Vol}(\rho_{n,p})<\operatorname{Vol}(M_n)$，其中 $\ell$ 为奇异结的长度。若像离散，因忠实且无挠，其商 $N=\mathbb H^3/\rho_{n,p}(\pi_1 M_n)$ 是定向双曲流形。$M_n,N$ 都是同一群的 $K(\pi,1)$，所以 $H_3(N;\mathbb Z)=\mathbb Z$，这迫使 $N$ 紧致。Mostow 刚性把标记的基本群同构实现为等距，故有向表示体积绝对值等于 $\operatorname{Vol}(M_n)$，矛盾。

还须排除非离散的真闭包。完整几何格在 $\mathrm{PSL}_2(\mathbb C)$ 中复 Zariski 稠密，这一性质能通过代数域共轭传递（固定次数的多项式消失条件是关于系数的线性方程，秩在域嵌入下保持）。若非离散闭包 $H$ 的实李代数为 $\mathfrak h$，则 $\mathfrak h\ne0$。其复线性张成及 $\mathfrak h\cap i\mathfrak h$ 都是复子空间，均在伴随像下不变。由复 Zariski 稠密性和 $\mathfrak{sl}_2(\mathbb C)$ 的单性，前者为整个李代数，后者或为零或为整个李代数。后者为零时，$\mathfrak h$ 是实形式，只可能共轭到 $\mathfrak{so}(3)$ 或 $\mathfrak{sl}_2(\mathbb R)$。$H$ 归一化这个实形式，从而保持其固定点或其全测地平面。选取值在该点或平面中的等变映射即得体积零，矛盾。因此 $\mathfrak h=\mathfrak{sl}_2(\mathbb C)$（作为实李代数），连通性给出 $H=\mathrm{PSL}_2(\mathbb C)$。

## 临界角给出的衰减速度

Abrosimov–Mednykh 的定理 8.1 给出临界角方程
$$
-11-24\cos\alpha_0+22\cos(2\alpha_0)-12\cos(3\alpha_0)+2\cos(4\alpha_0)=0 .
$$
令 $x_0=2\cos\alpha_0$，倍角公式将它写为 $(x_0^2-3x_0-1)^2=32$。于是 $\sqrt2\in\mathbb Q(x_0)$，且 $x_0$ 在 $\mathbb Q(\sqrt2)$ 上满足一个二次式，判别式为 $13\pm16\sqrt2$。两个判别式的有理范数均为 $-343$，因而在 $\mathbb Q(\sqrt2)$ 中均非平方。于是 $3-x_0$ 是 $x_0$ 的共轭。由 $\alpha_0\ge2\pi/3$ 知 $x_0\le-1$，故 $3-x_0>2$。单位根与其倒数之和的所有共轭均属于 $[-2,2]$，所以 $\theta_0=\alpha_0/(2\pi)$ 无理。[Abrosimov–Mednykh，2021，定理 8.1](https://doi.org/10.4171/irma/33-1/20)

设 $v_E=\lim_{\alpha\uparrow\alpha_0}V(\alpha)/\ell(\alpha)^3$。欧氏极限定理给出 $0<v_E<\infty$，且 $V(\alpha)\to0$。由 Schläfli 公式，
$$
\frac{d}{d\alpha} V(\alpha)^{2/3}
=-\frac13\left(\frac{\ell(\alpha)^3}{V(\alpha)}\right)^{1/3}
\longrightarrow -\frac1{3v_E^{1/3}}.
$$
向端点积分，得到 $V(\alpha)\sim(\alpha_0-\alpha)^{3/2}/(3\sqrt{3v_E})$。[Abrosimov–Kolpakov–Mednykh，2024，定理 2.1 的证明、式 (1) 与 §5.3](https://arxiv.org/pdf/2107.03275#page=8)

从 $\theta_0$ 的简单连分数取下方的收敛分数 $p/n$。这样的分数有无穷多个，皆既约，并满足 $0<\theta_0-p/n<1/n^2$。于是 $p>1$ 最终成立，且沿该子列
$$
0<nV(2\pi p/n)=O\!\left(n(2\pi/n^2)^{3/2}\right)=O(n^{-2}).
$$
这就证明了命题。对任意固定实数 $s<2$，甚至有 $\operatorname{Vol}(M_n)^s\operatorname{Vol}(\rho_n)\to0$。此上界单独不能判定 $s=2$ 时有无统一正下界。

## 对混合流形问题的含义

本例在正体积的一侧逼近零，增长的完整体积给出了无穷多座不同的闭流形。对混合流形的同阶锥填充，若未填中心的指定体积恰为零，则存在完整体积与 $p$ 成正比、忠实稠密共轭体积绝对值与 $1/p$ 成正比的闭覆盖。上面 $5_2$ 例的共轭体积还可以更小。两类目标结构分别趋向具有两类完整尖点的稠密表示和欧氏锥退化。混合流形也有完整体积有界的普通长斜率填充，该族的小体积表示在闭流形上是否为真共轭仍开放。本例没有判定未填中心的体积差或任何固定分母的 Milnor 有理线性关系。[混合流形的闭覆盖](common-closed-surface.md#closed-cone-covers) · [有界完整体积的普通填充](common-closed-surface.md#cusp-deformation-test)
