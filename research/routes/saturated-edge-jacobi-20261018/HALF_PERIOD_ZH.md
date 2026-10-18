# 原饱和商的半周期边界：完整 π 系数、最大全各向同性维数与零 π 周期修正

日期：2026-10-18。本稿保持原饱和 Gram 机制。完整半周期的两个矩周期公式以及合法奇偶子空间已见 [HALF_STEP_PARITY_LEGALITY_ZH.md](https://github.com/proffitteoy/Lobachevsky/blob/c1415b65b05e3f5e670587fd0ad5226419b377ad/research/routes/signed-schur-20261004/foundations/HALF_STEP_PARITY_LEGALITY_ZH.md)，以下将它们作为输入并直接复核。新增推导是轴边界第二周期型的准确秩和任意有理混合的维数界，以及零第二周期方向修正后原饱和族的完整接入。没有得到最终充分 gcd 下界。

## 1. 第二周期实际上是代数倍的 π

固定偶 $M\ge4$，$h=M/2$，$\theta=2\pi/M$。除原 primitive 指标外，以下允许全部奇指标

$$
J_M=\{1\le a<M/2:a\equiv1\pmod2\}.
$$

对 $q\in\mathbb Z^{J_M}$ 定义原形式的有理核

$$
G_q(t)=\sum_{a\in J_M}
q_a\frac{\sin(a\theta)/\sin\theta}
{1-2\cos(a\theta)t+t^2}.
\tag{1.1}
$$

系数仍在 $K=\mathbb Q(\zeta_M+\zeta_M^{-1})$。约分后 $G_q=R/D$，其中 $D$ 首一，且
$D\mid1+t^h$。不同非零坐标的二次极点不同，故 $q\ne0$ 保证 $G_q\ne0$。

记

$$
\xi_q=\int_0^1G_q(t)(-\log t)\,dt,
\qquad
\eta_q=\int_0^1G_q(t)\,dt,
\qquad
\ell_M(q)=\sum_{a\in J_M}(M-2a)q_a.
$$

直接积分每个二次因子：对 $0<a\theta<\pi$，

$$
\int_0^1\frac{\sin(a\theta)}{1-2\cos(a\theta)t+t^2}\,dt
=\frac{\pi-a\theta}{2}.
$$

因此

$$
\boxed{\eta_q=\frac{\pi}{2M\sin(2\pi/M)}\ell_M(q).}
\tag{1.2}
$$

这里的代数倍数不必属于原实数域 $K$；例如 $M=6$ 时出现 $\sqrt3$。本稿不因此扩张辅助数的系数域：只使用 (1.2) 证明指定嵌入中 $\ell_M(q)=0\Rightarrow\eta_q=0$，或在边界上将 $\eta_q$ 的整个系数精确消去。

## 2. 完整半周期边界的两个周期系数

使用

$$
\mathcal B_n=(1,x^h,\ldots,x^{hn},y^h,\ldots,y^{hn}).
$$

由于 $D\mid1+t^h$，对每个 $j\ge0$ 都有
$t^{hj}G_q(t)=(-1)^jG_q(t)+Q_j(t)$，其中 $Q_j\in K[t]$。

令 $I_{jk}=\iint x^{hj}y^{hk}G_q(xy)\,dxdy$。当 $j=k$ 时，

$$
I_{jj}=(-1)^j\xi_q+a_{jj},\qquad a_{jj}\in K.
\tag{2.1}
$$

当 $j\ne k$ 时，先改变变量 $t=xy$，得到

$$
I_{jk}
=\frac1{h(j-k)}\int_0^1(t^{hk}-t^{hj})G_q(t)\,dt
=\frac{(-1)^k-(-1)^j}{h(j-k)}\eta_q
+a_{jk},\qquad a_{jk}\in K.
\tag{2.2}
$$

因而原正密度 $R^2S/D=\lambda G_q+H$ 的完整边界 Gram 准确形如

$$
A^{\rm Gram}=A^0+\lambda\xi_q C_\xi+\lambda\eta_q C_\eta,
\tag{2.3}
$$

$A^0$ 完全代数。这里没有把原关系送到其他嵌入。

$C_\eta$ 是下面的明确有理双线性型。对 $i,j\ge1$：

$$
\begin{aligned}
C_\eta(x^{hi},x^{hj})
&=\frac{1-(-1)^{i+j}}{h(i+j)},\\
C_\eta(x^{hi},y^{hj})
&=\begin{cases}
\dfrac{(-1)^j-(-1)^i}{h(i-j)},&i\ne j,\\
0,&i=j,
\end{cases}\\
C_\eta(1,x^{hi})&=\frac{1-(-1)^i}{hi},\qquad C_\eta(1,1)=0.
\end{aligned}
\tag{2.4}
$$

其余由对称性与交换 $x,y$ 给出。

## 3. 仅靠成对边界消 π，不能提高二次尺度的边界密度

**定理 1。** 在 $\mathcal B_n$ 的 $2n+1$ 维空间上，

$$
\boxed{\operatorname{rank}C_\eta=2n,\qquad
\dim\operatorname{rad}C_\eta=1.}
\tag{3.1}
$$

该型由 $n$ 个分裂双曲平面和一维根组成。因而所有使 $\eta_q$ 在 Gram 的每个条目中消失的有理边界子空间，维数至多 $n+1$。这个上限达到。

**证明。** 取交换对称/反对称基
$p_j=x^{hj}+y^{hj}$、$m_j=x^{hj}-y^{hj}$，另保留常数 $1$。两个交换类型之间正交；每一类型内部只在偶指标和奇指标间非零。

写 $e>0$ 为偶指标、$o>0$ 为奇指标。由 (2.4) 直接得

$$
C_\eta(p_e,p_o)=\frac{8o}{h(o^2-e^2)},\qquad
C_\eta(m_e,m_o)=\frac{8e}{h(e^2-o^2)},\qquad
C_\eta(1,p_o)=\frac4{ho}.
\tag{3.2}
$$

对称部分允许 $e=0$，只需对常数行乘固定因子。两张偶/奇交叉矩阵都是节点 $e^2,o^2$ 的 Cauchy 矩阵，附带非零对角因子；其秩等于行列数的较小者。

若 $n=2k$，对称交叉矩阵尺寸 $(k+1)\times k$、反对称尺寸 $k\times k$，两者秩和为 $2k=n$。若 $n=2k+1$，尺寸分别为 $(k+1)\times(k+1)$、$k\times(k+1)$，秩和为 $2k+1=n$。完整型为偶/奇交叉块与其转置，故秩 $2n$。

秩满的交叉块经有理行列变换给双曲平面直和与一维根，最大全各向同性维数为 $n+1$。$n$ 偶数时，常数与全部偶指标轴单项式达到上限；$n$ 奇数时，全部奇指标轴单项式达到上限。证毕。

这条维数定理适用于 $\eta_q\ne0$ 时通过逐项 Gram 消去第二周期的方案。它不限制引入新周期辅助对象或利用标量行列式的其他恒等式。原 $M$ 步边界已经具有同样的二次尺度密度；单纯把偶/奇边界有理混合不能使这一密度翻倍。

## 4. 有明确正向构造：先将原关系注入零 η 方向

### 4.1 同分母修正的合法范围

设 $M$ 有奇素因子 $p$，且 $M>2p$。令 $e_a$ 表示指标 $a$ 的形式向量，并按
$e_{M-a}=-e_a$ 折回 $1\le a<M/2$；$e_{M/2}$ 视为零。

取

$$
v=p\sum_{k=0}^{p-1}e_{1+kM/p}-e_p.
\tag{4.1}
$$

全部指标为奇数。Lobachevsky 的分布恒等式直接给

$$
\sum_{k=0}^{p-1}\Lambda\left(\frac{\pi}{M}+\frac{k\pi}{p}\right)
=\frac1p\Lambda\left(\frac{p\pi}{M}\right),
$$

所以 $v$ 是已知的零周期方向。

折叠前直接求和给

$$
\ell_M(v)=(p-1)(M-2p)=:c>0.
\tag{4.2}
$$

对任意原 primitive 方向 $q$，将其嵌入奇指标空间，并定义

$$
\boxed{\widetilde q=cq-\ell_M(q)v.}
\tag{4.3}
$$

则 $\ell_M(\widetilde q)=0$，且 $\xi_{\widetilde q}=c\xi_q$。

这个映射在原 primitive 方向上是单射。因为 $p<M/2$ 是非 primitive 指标，而 $v$ 在 $p$ 坐标的系数只能是 $-1,p-1,-p-1$，均不为零。若 (4.3) 为零，先看这个坐标即得 $\ell_M(q)=0$，再得 $q=0$。

因此对每个原可能关系，得到了同分母、同数域、非零且已知 $\eta=0$ 的合法新源。它仍满足 $D\mid1+t^h$，可以按原 Bézout 正则化构造 $S>0$。

后续充分算术估计必须针对 (4.3) 的实际像来证明。一般奇指标空间本身存在已知分布关系；在较大分母下，甚至存在同时 $\xi=\eta=0$ 的非零已知关系方向。不能将本构造改写成“任意非零奇指标零 $\eta$ 方向都应满足 $\xi\ne0$”。目标仍是原 primitive 方向的关系，式 (4.3) 保留了准确的周期倍数。

### 4.2 两类不能照抄的例外

若 $M$ 是 $2$ 的幂，奇指标全部 primitive，没有这样的已知奇指标关系。若 $M=2p$ 且 $p$ 为奇素数，(4.1) 只给平凡折叠恒等式，(4.2) 等于零。因此不能声称所有含奇素因子的 $M$ 都可同分母修正。

对这些例外，可以转到 $M'=3M$。将原指标 $a$ 送到 $3a$，保留原 Lobachevsky 值。取 $p=3$、$M'=3M$ 的 (4.1)，其 $e_1$ 系数为 $3$，原嵌入的方向只支持 $3$ 的倍数。因此同样的修正映射仍为单射，并给 $\eta=0$。数域和逼近参数均须按 $3M$ 重新收费；不能把它登记为免费的密度改善。

## 5. N12 的完整显式修正

原已知分布关系为

$$
3\Lambda(\pi/12)-4\Lambda(\pi/4)+3\Lambda(5\pi/12)=0.
\tag{5.1}
$$

对 $q=(q_1,q_5)$，取奇指标 $(1,3,5)$ 上

$$
\boxed{
\widetilde q=
\bigl(-3(3q_1+q_5),\ 4(5q_1+q_5),\ 3(q_5-5q_1)\bigr).
}
\tag{5.2}
$$

直接有

$$
10\widetilde q_1+6\widetilde q_3+2\widetilde q_5=0,
\qquad
\xi_{\widetilde q}=6\xi_q,
\qquad
q\ne0\Rightarrow\widetilde q\ne0.
\tag{5.3}
$$

一般三坐标均非零时，约分分母恰为 $D=1+t^6$。对应分子为

$$
\begin{aligned}
R(t)={}&8(2q_1+q_5)(1+t^4)
-8(11q_1+q_5)t^2\\
&+6\sqrt3(q_1-q_5)(t+t^3).
\end{aligned}
\tag{5.4}
$$

若个别坐标为零，需按真实有理核约分，不能沿用不约分分母伪造共同因子。

例如原 $q=(1,-2)$ 可将 (5.2) 除以内容 $3$，得到 $(-1,4,-7)$，新 $\xi$ 为旧值的两倍，且

$$
G_{(-1,4,-7)}(t)
=\frac{6\sqrt3(t+t^3)-24t^2}{1+t^6},
\qquad \eta_{(-1,4,-7)}=0.
\tag{5.5}
$$

这个实例只是核对映射，没有假定原 $(1,-2)$ 是实际关系。

## 6. 新半周期饱和商的完整合法性与费用

对修正后的固定 $\widetilde q$，重新构造 $R,D,S,\lambda$，令 $W=DS$、$Z=RS$，并取

$$
d_n=\max(hn+\deg Z+1,\deg W).
$$

内部仍是 $(D/R)V_{d_n}$，边界使用完整 $\mathcal B_n$。交叉权为 $RS$、内部权为 $DS$，故有限矩阵保持原代数机制。$D\mid1+t^h$ 和 $\gcd(R,D)=1$ 保证边界与内部直和：在任一 $D$ 的根 $z$ 上令 $y=z/x$，各轴单项式仍给互异 Laurent 幂次。

在指定关系 $\xi_q=0$ 下，修正给 $\xi_{\widetilde q}=\eta_{\widetilde q}=0$，所以从 (2.3) 同时删去两个周期后的代数矩阵，恰好等于正定完整 Gram。新辅助数 $b_n\in K$ 因而非零。

在其他嵌入中必须保留两个实际周期：

$$
\sigma b_n
=\det\bigl(S_{{\rm Gram},\sigma}
-\sigma(\lambda)\xi_{\widetilde q,\sigma}C_\xi
-\sigma(\lambda)\eta_{\widetilde q,\sigma}C_\eta\bigr).
\tag{6.1}
$$

不能把指定嵌入中的 $\eta=0$ 共轭过去。固定源的周期有限；$C_\eta$ 的绝对行和为 $O_M(\log(n+1))$，$C_\xi$ 的算子范数为 $1$。同样以边界 Gram 的绝对行和作粗界，得到每个其他嵌入

$$
\log|\sigma b_n|\le O_{M,q}(n\log\log(n+2))=o(n^2).
\tag{6.2}
$$

这已足以接回有固定负二次余量的整数范数判据。

指定嵌入上的原双变量 Chebyshev/Hadamard 估计，边界次数改成 $hj$，给

$$
\log b_n
\le-\bigl(4h\log\rho-2h\log\alpha_\rho\bigr)n^2+O_{M,q,\rho}(n),
\qquad
\alpha_\rho=(\rho+\rho^{-1}+2)/4.
\tag{6.3}
$$

合法椭圆由新 $D$ 的实际根决定；可安全使用对应分母 $M$ 的原统一 $\varrho_M$。令参数从内部趋近端点后，得到 $\mathscr C_M/2$ 的保证率，不能在端点直接写统一 $O(n)$ 常数。

有限处分母必须按新对象完整重算。由 $t^{hj}G=(-1)^jG+Q_j$，(2.1)–(2.2) 的代数余项都是有限矩；其分母可由 $\operatorname{lcm}(1,\ldots,2hn+O_{M,q}(1))^2$ 支付。内部、Hilbert 投影、固定列清整和完整共同理想沿原公式，参数均使用新的 $d_n,W$。

原完整负 Smith 定理直接用于这个新内部：

$$
E_-(d_n)=4r\deg W\log2\,d_n^2+O(d_n^{3/2}\log d_n).
\tag{6.4}
$$

N12 的三非零坐标情形一般 $a=b=6,w=12,d_n=6n+O_q(1)$。仅比较准确的负 Smith 主项，其 $n^2$ 系数从原八次正则化的 $9216\log2$ 改为 $3456\log2$；解析保证系数由 $\mathscr C_{12}$ 改为 $\mathscr C_{12}/2$。因此这两项之比改善 $25\%$。实际实主项、固定内容、小素数正 Smith、所有新大素数及真正共同理想均需按新 $W$ 重新核算。

这是真正的辅助族修改，不能继承旧 $n=1$ 商的整数、gcd 或实平均数值。

## 7. 尚未得到的充分结论

半周期边界的第二周期已完全明确，并可通过上述已知分布关系在合法范围内将任意原关系注入零第二周期的源。由此得到更密的实际半周期辅助族，非零性、原数域、其他嵌入与显示分母都可保留。

本稿仍未证明这个新族的大素数共同理想具有足够二次下界。新族应使用自身的 $P_n,G_n,H_{\rm small,n}$ 和 $\kappa_W$ 检验充分净抵扣，不应把解析改善当作已经闭合整数范数。

本稿与已有 `JOINT_FITTING_AND_HALF_PERIOD_DEFECT_ZH.md` 的区别仅在对象：既有稿处理不同二次 source 的半周期配对及其真实 edge defect；本稿处理原单一 $R/D$ 饱和 Gram 的完整第二周期矩阵和零周期方向修正。后者没有删除前者指出的任何压缩缺陷。
