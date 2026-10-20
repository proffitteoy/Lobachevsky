# 线路 9 续稿：移动圆分乘积的全共轭高度与根式归一化

> 阅读维护：2026-10-20。来源：[逐字节原件](../route9_moving_height_note.md)。本页保留完整正文，仅规范数学分隔符和迁移链接；证明与历史复核的归属不变。缺附件的链接指向本路线的交付边界，不代表附件已经提供。


日期：2026 年 10 月 18 日。本稿尚未证明 Milnor 猜想 B。

## 1. 对象与全部有限处

固定 $N\ge3$ 和非零 $q\in\mathbb Z^{I_N}$，定义

$$
R_q(X)=\prod_{a\in I_N}(1-X^a)^{a q_a},\quad
S=\sum_a a q_a,\quad Q=\sum_a a|q_a|,\quad
L=\sum_aq_a\Lambda(\pi a/N).
$$

对素数 $p>N$，置 $J=\lfloor p/N\rfloor$、

$$
A_p=\prod_{j=1}^{J}R_q(\zeta_p^j)
=\prod_a\prod_{j=1}^J(1-\zeta_p^{aj})^{a q_a}.
$$

因为 $aj<p/2$，全部因子非零。在 $\mathbb Q(\zeta_p)$ 中，

$$
(A_p)=(1-\zeta_p)^{JS},\qquad
(p)=(1-\zeta_p)^{p-1},
$$

所以有限处的完整高度费用恰好是

$$
h_{\mathrm{fin}}(A_p)=\frac{J\max(0,-S)}{p-1}\log p.
$$

特别地，全部分母都已计入，并且 $A_p$ 是一个 $p$-单位。

## 2. 离散 Fourier 核的严格负性

在 $\mathbb Z/p\mathbb Z$ 上定义

$$
g(0)=-\log p,\qquad g(r)=\log|1-\zeta_p^r|\quad(r\ne0).
$$

其未规范化加法 Fourier 变换满足

$$
\widehat g(0)=0,\qquad
\widehat g(m)=\frac12\{\psi(m/p)+\psi(1-m/p)+2\gamma\}<0
\quad(1\le m<p).
$$

因此

$$
\boxed{\sum_{m=1}^{p-1}|\widehat g(m)|=p\log p.}
$$


证明如下。先以 $0<\rho<1$ 正则化
$\log|1-\rho e^{it}|=-\sum_{n\ge1}\rho^n\cos(nt)/n$，
再在零点减去 $\log(1-\rho^p)$，使离散总和为零。离散正交性把非零频率 $m$ 变为

$$
-\frac p2\left(\sum_{n\equiv m\ (p)}\frac{\rho^n}{n}
+\sum_{n\equiv-m\ (p)}\frac{\rho^n}{n}\right)-\log(1-\rho^p).
$$

令 $\rho\uparrow1$，设 $x=m/p$，消去共同的对数发散后得到

$$
\widehat g(m)=
\frac12\sum_{k=0}^\infty
\left(\frac2{k+1}-\frac1{k+x}-\frac1{k+1-x}\right).
$$

两个被减去的分母都小于 $k+1$，每个括号严格为负。最后用 Fourier 逆变换在零点的值
$\sum_m\widehat g(m)=pg(0)=-p\log p$，即得绝对值和。

## 3. 全共轭高度只需对数平方

记 $\mathcal H_m=\sum_{r=1}^m1/r$。则

$$
\boxed{
h(A_p)\le
\frac{\log p}{2(p-1)}
\left(J|S|+pQ\mathcal H_{(p-1)/2}\right)
=O_q((\log p)^2).
}
\tag{1}
$$


证明：令
$X(k)=\log|\sigma_kA_p|=\sum_a aq_a\sum_{j=1}^Jg(ajk)$。
对 $D_J(r)=\sum_{j=1}^Je^{2\pi irj/p}$，几何级数给出

$$
|D_J(r)|\le \frac1{|\sin(\pi r/p)|}
\le \frac p{2\min(r,p-r)},
$$

所以

$$
\frac1{p-1}\sum_{r=1}^{p-1}|D_J(r)|
\le \frac p{p-1}\mathcal H_{(p-1)/2}.
$$

将 $g$ 展成 Fourier 级数，再对 $k$ 平均；因为对每个 $ma\not\equiv0$，乘法 $k\mapsto mak$ 置换全部非零剩余类，

$$
\frac1{p-1}\sum_k|X(k)|
\le \frac{pQ}{p-1}\log p\,\mathcal H_{(p-1)/2}.
$$

同时由 $\prod_{r=1}^{p-1}(1-\zeta_p^r)=p$，

$$
\frac1{p-1}\sum_kX(k)=\frac{JS}{p-1}\log p.
$$

使用 $x^+=(x+|x|)/2$，加上第一节精确的有限处费用，就得到式 (1)。这里控制的是全部实际共轭的平均，未经统一的逐共轭上界替代。

## 4. 指定嵌入及关系专属的小量

带对数端点的 Riemann 和给出

$$
\boxed{\frac1p\log|A_p|\longrightarrow-\frac L\pi.}
\tag{2}
$$

事实上，对每个 $a$，

$$
\frac1p\sum_{j=1}^{J}\log(2\sin(\pi aj/p))
\longrightarrow
\int_0^{1/N}\log(2\sin(\pi at))dt
=-\frac1{\pi a}\Lambda(\pi a/N).
$$


还可以明确计算下一阶。设 $p\equiv\rho\pmod N$、$1\le\rho<N$，并置

$$
C_q=\prod_a(2\sin(\pi a/N))^{aq_a},\qquad
D_q=\prod_a a^{aq_a}.
$$

则

$$
\begin{aligned}
\log|A_p|
={}&-\frac p\pi L+\frac S2\log p\\
&+\left(\frac12-\frac\rho N\right)\log C_q
-\frac12\log D_q+O_{N,q}(p^{-1}).
\end{aligned}
\tag{3}
$$

证明时将 $\log(2\sin(\pi at))$ 拆成 $\log t+g_a(t)$，
$g_a(0)=\log(2\pi a)$；对第一部分使用 Stirling 公式，对光滑部分使用带余项的 Euler–Maclaurin 公式。上端点为 $J/p=1/N-\rho/(Np)$，其偏移给出 $-\rho/N$ 那一项。

由于 $aj<p/2$，每个因子的相位为
$\exp(i\pi(aj/p-1/2))$，所以 $A_p/|A_p|$ 是显式根单位。
特别地 $|A_p|\in\mathbb Q^{\mathrm{ab}}$，$h(|A_p|)=h(A_p)$。
无需随阶数增长的根式，可以定义

$$
T_p=|A_p|^{2N}p^{-NS}C_q^{-(N-2\rho)}D_q^N
\in\mathbb Q^{\mathrm{ab}}.
$$

式 (3) 给出

$$
\log T_p=-\frac{2Np}{\pi}L+O_{N,q}(p^{-1}).
$$

因此原关系 $L=0$ 确实强迫 $T_p=1+O_{N,q}(p^{-1})$。
同一个对象的全部高度预算为

$$
h(T_p)\le
2Nh(A_p)+N|S|\log p+|N-2\rho|h(C_q)+Nh(D_q)
=O_{N,q}((\log p)^2).
$$

这是一项真实小量和对应全局费用，但还没有产生整数范数矛盾。

## 5. 非挠性

对奇素数 $p$，数
$(1-\zeta_p^r)$，$1\le r\le(p-1)/2$，在模根单位意义下乘法独立。

证明：假设其整数幂乘积为根单位，对所有 Galois 共轭取模和对数，得到矩阵
$B_{k,r}=\log|1-\zeta_p^{kr}|$ 作用于指数向量为零。
在群 $(\mathbb Z/p\mathbb Z)^\times/\{\pm1\}$ 上，对列取逆后该矩阵为卷积矩阵。其主特征乘子为 $(\log p)/2$；其余偶特征乘子为非零 Gauss 和乘 $-L(1,\chi)/2$（特征或共轭特征依 Fourier 约定而定）。
Dirichlet 的 $L(1,\chi)\ne0$ 定理说明该矩阵可逆。

对我们的 $A_p$，全部指数 $r=aj$ 均在正半圈。若 $a_*$ 是最大的非零支撑，则 $r_*=a_*J$ 的合并指数是 $a_*q_{a_*}\ne0$，因为较小的 $a$ 在 $j\le J$ 时不能达到 $r_*$。所以 $A_p$ 对全部素数 $p>N$ 都不是根单位。

## 6. 全部有限处均计入的 Frobenius 高度间隙

设 $F/\mathbb Q$ 为有限阿贝尔扩张，素数 $\ell$ 在 $F$ 中未分歧。若 $\alpha\in F^\times$ 非根单位，则

$$
\boxed{h(\alpha)\ge\frac{\log(\ell/2)}{\ell+1}.}
\tag{4}
$$


证明：令 $\sigma_\ell$ 为全局 Frobenius。若
$\alpha^\ell=\sigma_\ell\alpha$，则
$\ell h(\alpha)=h(\alpha)$，使 $\alpha$ 为根单位，矛盾。
故 $\delta=\alpha^\ell-\sigma_\ell\alpha\ne0$。
在每个 $v\mid\ell$，

$$
|\delta|_v\le\ell^{-1}
\max(1,|\alpha|_v)^\ell\max(1,|\sigma_\ell\alpha|_v).
$$

对 $v$-整数由 Frobenius 同余成立；若 $|\alpha|_v>1$，则因 $\sigma_\ell$ 固定 $v$ 且未分歧，$|\alpha|_v=|\sigma_\ell\alpha|_v\ge\ell$，同一估计仍成立。
在其他有限处去掉 $\ell^{-1}$ 后成立；在无限处再加因子 $2$。
用 $\delta\ne0$ 的乘积公式并计入全部标准地方权重，
$0\le-\log\ell+\log2+(\ell+1)h(\alpha)$，即得式 (4)。

这是 Amoroso–Dvornicich 方法的基本未分歧情形；本稿已经写出完整所需证明。

## 7. 小高度根式最终必须离开阿贝尔扩张

取任意 $\beta_p$ 满足 $\beta_p^p=A_p$。则无条件有

$$
h(\beta_p)=h(A_p)/p=O_q((\log p)^2/p)\longrightarrow0,\qquad
|\beta_p|\longrightarrow e^{-L/\pi}.
\tag{5}
$$

但对全部充分大的素数 $p$，$\beta_p\notin\mathbb Q^{\mathrm{ab}}$。

证明：$A_p$ 非挠，故 $\beta_p$ 也非挠。若 $\beta_p$ 阿贝尔，令
$F_p=\mathbb Q(\zeta_p,\beta_p)$，这是阿贝尔扩张。
当 $p\ne7$ 时，$\mathbb Q(\zeta_p)$ 在 $7$ 未分歧，且 $A_p$ 是每个 $7$-进地方的单位。多项式 $X^p-A_p$ 的判别式在这些地方为单位，所以 adjoining $\beta_p$ 仍未分歧。
式 (4) 以 $\ell=7$ 给出 $h(\beta_p)\ge\log(7/2)/8$，与式 (5) 矛盾。

因此，以 $p$ 次根实现积分的几何平均，会无条件产生趋零高度，也会在非零方向上最终离开阿贝尔扩张。原关系只把指定模极限选择为 $1$。

## 8. 圆分分布只保留范数

若 $\zeta_{p^2}^p=\zeta_p$，则

$$
N_{\mathbb Q(\zeta_{p^2})/\mathbb Q(\zeta_p)}
(1-\zeta_{p^2}^r)=1-\zeta_p^r\quad(p\nmid r).
$$

将 $A_p$ 的因子提升到 $p^2$ 层可以得到阿贝尔数 $B_p$ 满足
$N(B_p)=A_p$。这不等于 $B_p^p=A_p$。后一种等式如果成立，就与第七节的定理矛盾。因而圆分分布不能无条件完成所需的根式归一化。

## 9. 移动一元有理后复合的线性次数门槛

**引理。** 设 $p$ 为奇素数，$F=P/Q\in\mathbb Q(X)$ 非零，$P,Q$ 互素，且
$D=\max(\deg P,\deg Q)<(p-1)/2$。
如果 $F(\zeta_p)$ 为根单位，则 $F(X)=\pm X^d$。

证明：$F(\zeta_p)=\varepsilon\zeta_p^j$，$\varepsilon=\pm1$。
将 $P(X)-\varepsilon X^jQ(X)$ 的指数模 $p$ 合并成次数小于 $p$ 的 $W$。
$W$ 支撑至多有 $2D+2<p$ 个位置，故至少一个系数为零；
而 $W(\zeta_p)=0$ 强迫 $W$ 是 $1+X+\cdots+X^{p-1}$ 的常数倍，
所以 $W=0$。两个原支撑均在 $[0,D]$ 中，指数差在长度小于 $p$ 的区间 $[-D,D]$ 内，故所有匹配只能使用同一个整数移位 $d$。
于是 $P=\varepsilon X^dQ$。

**定理。** 对 $q\notin\{0,e_1,-e_1\}$，令 $d_q=\deg R_q$。
允许每个 $p$ 使用不同的非恒定 $\Phi_p\in\mathbb Q(T)$。
若 $p\ge11$ 且 $2d_q\deg\Phi_p\le p-3$，则

$$
\boxed{h(\Phi_p(R_q(\zeta_p)))\ge\log(7/2)/8.}
\tag{6}
$$

证明：复合次数为 $d_q\deg\Phi_p$。取最大的非零支撑 $a_*$，
$R_q$ 在一个非零有限单位根处的局部次数为 $|a_*q_{a_*}|\ge2$；
后复合保持分歧，所以 $\Phi_p\circ R_q$ 不会成为非恒定单项式。
上述引理排除根单位输出。输出属于 $\mathbb Q(\zeta_p)$，在 $7$ 未分歧，
故第六节的完整高度间隙适用。

式 (6) 不限制 $\Phi_p$ 的系数高度、符号或分母。它允许次数随 $p$ 线性增长。例外 $\pm e_1$ 具有明显非零原周期，不会漏掉潜在的非零原关系。

## 来源与证明边界

- Amoroso–Dvornicich, *A Lower Bound for the Height in Abelian Extensions*, JNT 80 (2000), 260–272, https://doi.org/10.1006/jnth.1999.2451 。本稿使用的未分歧部分已完整证明。
- Elkies, *Formulas for L(1,chi)*，原始讲义 https://people.math.harvard.edu/~elkies/M229.22/l1x.pdf ，第 1 页给出有限圆分对数与偶特征 $L(1,\chi)$ 的公式。
- 上一稿的 $R_q$ 注入、短弧积分与局部分歧起点见同目录 route9_height_note.md。
- 本稿尚未把第四节的 $1+O(1/p)$ 小量放大到支付 $O((\log p)^2)$ 高度及数域次数。不存在已完成的 Milnor 猜想 B 证明。

