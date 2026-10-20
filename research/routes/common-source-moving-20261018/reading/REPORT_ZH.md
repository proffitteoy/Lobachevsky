# Lobachevsky 路线七：一般 N 的共同源、全局圆盘与精确预算边界

> 阅读维护：2026-10-20。来源：[逐字节原件](../REPORT_ZH.md)。本页保留完整正文，仅规范数学分隔符和迁移链接；证明与历史复核的归属不变。缺附件的链接指向本路线的交付边界，不代表附件已经提供。


> 本文保留为前一阶段记录。继续研究后的最新自含结果见 [一重 LCM 与完整范数终点](ROUTE7_ONE_LCM_NORM_ENDPOINT_ZH.md)，详细结构、算术和几何见三份 `CONTINUATION_*.md` 续稿。外 Wronskian 的相对阶数、固定混合分母、实际 moving Hankel 及有理 Padé 极点包，均已继续推进；原 Milnor 猜想 B 仍未证明。

日期：2026-10-18。研究基线：[proffitteoy/Lobachevsky，c1415b65b05e3f5e670587fd0ad5226419b377ad](https://github.com/proffitteoy/Lobachevsky/commit/c1415b65b05e3f5e670587fd0ad5226419b377ad)。该提交的提交时间为 2026-10-18 03:53:09 UTC，消息为 `10.18`。

**证明状态：Milnor 猜想 B 尚未由本报告证明。** 本报告提供一套覆盖全部 N 的路线七构造，证明条件性的真实全局单值圆盘，计算其精确共形半径，并证明一个明确定义的直接 CDT 证书在全部 N 上不能获胜。多周期 Wronskian 的非零性与全素数整性也已落实；它的最终负预算没有建立。

这是本次研究形成、经过交叉审查的证明稿。文内的无限量词由数学论证承担，计算脚本只复核有限系数、常数与符号。没有把有限回归称为猜想证明，也没有将某一证书的失败扩大为路线七整体不可能。

## 1. 交付结果与最终目标

目标为：对全部 N≥3，令 I_N={1≤a<N/2 : gcd(a,N)=1}，证明

$$
\dim_{\mathbb Q}\operatorname{span}_{\mathbb Q}
\{\Lambda(\pi a/N):a\in I_N\}=\varphi(N)/2.
$$


等价地，每个固定 N 和非零整数向量 c=(c_a) 都应满足

$$
\ell_N(c):=\sum_{a\in I_N}c_a\Lambda(\pi a/N)\ne0.
$$


本次形成的结果如下。

| 项目 | 本次结论 | 适用边界 |
|---|---|---|
| 原关系编码与共同源 | 显式构造，适用于全部 N | 系数域为实圆分域 |
| 共同二阶方程 | 代数非齐次源，明确等级及次数界 | 固定有限组 dilation |
| 目标尖点 | 全阶全纯当且仅当原关系成立 | 指定嵌入、指定真实尖点 |
| 微分 rank | 原始共同源的 rank 恰为源 rank 加 2 | 不自动推广给外 Wronskian |
| 全局单值性 | 原关系下存在实际公共圆盘 | 指定双抛物群 |
| 共形半径 | 精确正项级数与有效上下界 | 该圆盘，不能约束所有其他域 |
| 直接纯 LCM 证书 | 对全部 N、全部固定 dilation 都不能闭合 | 指定函数模、阵列与同一组 maps |
| 多周期 Wronskian | 严格非零，三重 LCM 全素数上界 | 尚无完整获胜预算 |
| 有限指定尖点修复 | 可无条件完成并保留任意有限 Taylor 前缀 | 会改变全局量并留下新的坏尖点 |

完整分项证明分别见 [一般共同源](GENERAL_N_SOURCE_ZH.md)、[全局圆盘与 Wronskian](../GLOBAL_DISK_AND_WRONSKIAN_ZH.md)、[有限尖点修复](FINITE_CUSP_COMPLETION_ZH.md)。下文给出可以独立阅读的主论证。

## 2. 全部 N 的统一共同源

### 2.1 代数整数系数保留原有理关系

固定 N≥3、非零整数向量 c，置

$$
\zeta=e^{2\pi i/N},\qquad K=\mathbb Q(\zeta+\zeta^{-1}),\qquad
U_c(m)=\sum_{a\in I_N}c_a
\frac{\zeta^{am}-\zeta^{-am}}{\zeta-\zeta^{-1}}.
$$


商 (ζ^j−ζ^{-j})/(ζ−ζ^{-1}) 是 ζ+ζ^{-1} 的整数多项式，因此 U_c(m)∈O_K。该序列奇、N 周期、非零。非零性可由离散 Fourier 变换得到；更精确地，若 m_* 是第一非零指标，则

$$
1\le m_*\le\varphi(N)/2.
$$


证明后一个界时，将 sin(2πam/N) 写成 sin(2πa/N) 乘第 m−1 个 Chebyshev 多项式在 cos(2πa/N) 处的值。I_N 中这些余弦两两不同，次数 0,…,φ(N)/2−1 的评价矩阵是非零常数乘 Vandermonde，故可逆。

Lobachevsky Fourier 展开给出

$$
\xi_c:=\sum_{m\ge1}\frac{U_c(m)}{m^2}
=\frac{2}{\sin(2\pi/N)}\ell_N(c).
$$


因此 ξ_c=0 与原关系等价。这里 ξ_c 是一个实际复周期；没有假设它属于 K。

### 2.2 权三源的自足格点证明

令 q=e^{2πiτ}、D=q d/dq，定义

$$
g_c(\tau)=\sum_{m\ge1}\frac{U_c(m)q^m}{m^2(1+q^m)},\qquad
E_c(\tau)=\sum_{m,k\ge1}U_c(m)k^2q^{mk}.
$$


逐项微分和偶数项分组给

$$
D^2g_c=E_c(\tau)-8E_c(2\tau).
$$


为证明模性，考虑绝对收敛的格点和

$$
G_c(\tau)=\sum_{(m,n)\ne(0,0)}\frac{U_c(m)}{(m\tau+n)^3}.
$$


Γ_1(N) 的格点换元保持第一个坐标模 N 的值，所以 G_c 是权三模形式。任意尖点变换后，第一坐标为零的项为常数，其余项在高度 y→∞ 时总绝对值为 O(y^{-2})；有界性排除负 Fourier 次数。因此它在所有尖点全纯。

再用

$$
\sum_{n\in\mathbb Z}(z+n)^{-3}
=-\frac{(2\pi i)^3}{2}\sum_{k\ge1}k^2e^{2\pi ikz}
$$


配对 m 与 −m，即得 G_c=−(2πi)^3E_c。由于 U_c(0)=0，原点的 Eisenstein 常数项确实为零。对固定 d≥1，D²g_c(dτ) 是 Γ_1(2Nd) 上的全纯权三源。

### 2.3 一个适用于所有 N 的整数坐标与共同周期

固定

$$
x=\lambda(2\tau)/16=q-8q^2+44q^3-\cdots,
\qquad F=\vartheta_3(2\tau)^2
=\sum_{n\ge0}\binom{2n}{n}^{\!2}x^n.
$$


theta 的约定是 θ_3(w)=Σ_{n∈Z}e^{πin²w}。乘积公式给 x(q)∈q+q²Z[[q]]，其逆 q(x)∈x+x²Z[[x]]。F 和 F^{-1} 均是整数单位级数。标准 theta 与 λ 恒等式见 [DLMF 20.7](https://dlmf.nist.gov/20.7)、[20.9](https://dlmf.nist.gov/20.9)、[23.15](https://dlmf.nist.gov/23.15)。

置 s=x(1−16x)，有 Dx=sF²。令

$$
H_{c,d}=F g_c(d\tau),\qquad
S_{c,d}=\frac{D^2g_c(d\tau)}{F^3}.
$$


直接微分得到精确共同方程

$$
\boxed{
\left[s\partial_x^2+(1-32x)\partial_x-4\right]H_{c,d}
=\frac{S_{c,d}}s.
}
$$


在 M=lcm(4,2Nd) 上，S_{c,d} 是权零模函数，且

$$
S_{c,d}\in x\mathcal O_K[[x]],\qquad
[K(x,S_{c,d}):K(x)]\le
\mu(M):=\frac{M^2}{12}\prod_{p\mid M}(1-p^{-2}).
$$


次数界来自 X_1(M)→X_0(4) 的有效射影群指数。由 C(x) 到 K(x) 的下降使用有限系数矩阵的秩不随常数域扩张而变化，不能仅以“它是模函数”省去系数域论证。

记 ℓ_n=lcm(1,…,n)、ℓ_0=1。Lambert 系数展开、整数坐标反演与整数单位相乘给全部 n 的整性

$$
\ell_{\lfloor n/d\rfloor}^{\,2}[x^n]H_{c,d}\in\mathcal O_K,
\qquad
\ell_{\lfloor n/d\rfloor}^{\,2}[x^n]\theta H_{c,d}\in\mathcal O_K,
\quad\theta=x\partial_x.
$$


所有 θ^jS_{c,d} 的系数均属于 O_K。这些是对所有素理想有效的分母上界，包含分歧素数；它们不是最终行列式最小分母的等式。

## 3. 关系带来的真实尖点收益与实际微分阶数

### 3.1 全阶全纯的充要条件

在指定尖点 τ=0，写 τ=−1/z，取真实参数 u=e^{2πiz/M}。有

$$
x-1/16=-u^{M/4}+O(u^{M/2}),\qquad
\frac{F(-1/z)}z=-\frac i2+O(u^{M/4}).
$$


令 v(z)=z g_c(−d/z)。Bol 恒等式给

$$
v''(z)=z^{-3}\frac{d^2}{d\tau^2}g_c(d\tau)\bigg|_{\tau=-1/z}.
$$


右侧是一个收敛的非负 cusp Fourier 级数。两次积分表明 v 是次数至多二的多项式加收敛 u 级数。另一方面，沿正虚轴的支配收敛给 g_c(dit)→ξ_c/2。因此

$$
v(z)=\frac{\xi_c}{2}z+A_0+\Phi(u),\qquad \Phi(0)=0.
$$


theta 因子的常数项 −i/2 非零，故

$$
\boxed{H_{c,d}\in\mathcal O^{\mathrm{an}}_{P_0}\iff\xi_c=0.}
$$


这里 P_0 是所选真实尖点，全纯相对于 u，而未声称相对于 x−1/16 无分歧。非零 ξ_c 给非零 log u 项，任何有限分歧都不能消除；ξ_c=0 则整个收敛展开都无对数。

对需要使用的有限组 θ 导数，统一乘足够大的 (1−16x)^B 可清除目标处的有限阶极点。这个整数多项式常数项为 1，保持 LCM 上界与 K(x) 上独立性。

### 3.2 其他嵌入不能自动获得同一关系

对 K 的系数嵌入 σ_b，定义

$$
\xi_{c,b}=\sum_{m\ge1}\frac{\sigma_b(U_c(m))}{m^2}
=\frac{2}{\sin(2\pi b/N)}\sum_a c_a\Lambda(\pi ab/N).
$$


这是逐项共轭系数所产生的新周期。没有对 ξ_c 本身施加数域自同构。

可以无条件证明矩阵 (Λ(πab/N))_{a,b∈I_N} 可逆。具体地，若模 N 奇字符 χ 由导子 f 的本原字符 χ* 诱导，h=N/f，则单位筛与 Gauss 和给

$$
\sum_{a\in(\mathbb Z/N)^\times}\chi(a)\Lambda(\pi a/N)
=\frac{\tau(\chi^*)}{2ih}L(2,\overline{\chi^*})
\prod_{p\mid N,\ p\nmid f}(1-p\chi^*(p))\ne0.
$$


奇字符变换把乘法卷积写成非零对角因子与字符取逆置换的乘积，故原矩阵可逆。特别，非零 c 至少有一个 ξ_{c,b}≠0。这只是全周期矩阵非退化，不能推出每个指定坐标上的有理关系核为零。Dirichlet L 函数的标准输入见 [DLMF 25.15](https://dlmf.nist.gov/25.15)。

### 3.3 微分 rank 恰为 r_0+2

设代数源 S_{c,d} 的微分 rank 为 r_0。从其 θ 导数选出整系数基 S_1,…,S_{r_0}。共同方程给 H 的 rank 至多 r_0+2。

若存在 aH+bθH+Σc_jS_j=0，其中 a,b,c_j∈K(x)，选取 ξ_{c,b_0}≠0 的系数嵌入。令 Tτ=τ+1、U_Mτ=τ/(Mτ+1)。绕目标的 z→z+M 对应 U_M^{-1}，完整尖点展开给

$$
\Delta H=-\frac{M\xi_{c,b_0}}2\tau F.
$$


此闭路固定全部源函数，故函数关系作差后给 a^στF+b^σθ(τF)=0。再绕 T 作差，得到 a^σF+b^σθF=0。然而

$$
F\theta(\tau F)-\tau F\theta F
=\frac1{2\pi i(1-16x)}\ne0.
$$


因此 a=b=0，再由源基独立性得到全部 c_j=0。故 rank 恰为 r_0+2，且 H、θH 恰贡献两个额外方向。

## 4. 真实的公共单值圆盘

固定有限组 dilation d_j，令 M=lcm(4,2Nd_0,…,2Nd_{k-1})。它是至少 8 的 4 的倍数。定义

$$
G_M=\left\langle
T=\begin{pmatrix}1&1\\0&1\end{pmatrix},\quad
U_M=\begin{pmatrix}1&0\\M&1\end{pmatrix}
\right\rangle.
$$


在关系 ξ_c=0 下，H_{c,d_j} 的原点 Fourier 展开给 T 不变性，目标的完整 u 展开给 U_M 不变性。由恒等定理，不变性在整个上半平面成立。

考虑 Ford 域

$$
|\operatorname{Re}\tau|\le1/2,\qquad |M\tau-1|\ge1,\qquad |M\tau+1|\ge1.
$$


两个等距圆半径均为 1/M，只在 0 相切；M>4 时与竖边分离。边配对给秩二自由群，两个尖点分别为 ∞、0，第三个端是 funnel：其外围字 TU_M^{-1} 的迹的绝对值为 M−2>2。拓扑为亏格零、两尖点、一条边界。

填入两个尖点后得到共形圆盘 X_M。funnel 可以添入解析边界圆，因此填后曲面是一个紧 bordered 圆盘的内部，排除了整个复平面的共形类型。经典双抛物群背景见 [Gilman–Waterman](https://arxiv.org/abs/math/0701572)；本例的域、尖点与边界已在这里明确识别。

令 ψ:D→X_M 把 0 送到原点尖点，取

$$
\phi_M=x\circ\psi,\qquad R_M=|\phi_M'(0)|.
$$


x 在上半平面无极点，在两个填入尖点分别取 0、1/16，故 φ_M:D→C 全纯。全部 H_{c,d_j} 在同一圆盘上单值全纯。这已经提供实际公共映射，超出了单个尖点的局部消对数。

## 5. 该圆盘的共形半径可以精确计算

### 5.1 精确公式

设 Γ_∞=〈T〉。非平凡双陪集 Γ_∞\G_M/Γ_∞ 有唯一约化代表

$$
W=U_M^{n_1}T^{m_1}\cdots T^{m_{\ell-1}}U_M^{n_\ell},
\qquad n_i,m_i\ne0.
$$


记 c(W) 为其矩阵下左项，则

$$
\boxed{\log R_M=2\pi^2\sum_Wc(W)^{-2}.}
$$


下面证明绝对收敛与 Green 函数识别。

置 A=π²/3、λ_M=(M−2+√(M(M−4)))/2。continuant 递推给

$$
|c(W)|\ge M\lambda_M^{\ell-1}
\prod_i|n_i|\prod_i|m_i|.
$$


一种直接归纳是对序列 Mn_1,m_1,…,Mn_ℓ 的连续行列式 K_j 使用 K_j=a_jK_{j-1}+K_{j-2}。令 r=(1+√(1−4/M))/2，则相邻 |a_ja_{j-1}|≥M，且 |K_j/(a_jK_{j-1})|≥1−1/(Mr)=r。每增加一对指标至少给 Mr²=λ_M。

因此

$$
\frac{A}{M^2}\le C_M:=\sum_Wc(W)^{-2}
\le\frac{A}{M^2(1-A^2/\lambda_M^2)}.
$$


M≥8 时 λ_M>A，右侧有限；下界保留全部单块字 U_M^n。

构造正调和函数

$$
\mathcal E_M(\tau)=\sum_{\gamma\in\Gamma_\infty\backslash G_M}
\operatorname{Im}(\gamma\tau).
$$


每个非平凡双陪集按 WT^k 求和，得到周期 Poisson 核

$$
\sum_{k\in\mathbb Z}\operatorname{Im}(WT^k(x+iy))
=\frac{\pi}{c(W)^2}
\frac{\sinh(2\pi y)}{\cosh(2\pi y)-\cos(2\pi(x+d(W)/c(W)))}.
$$


C_M 的收敛保证紧集一致收敛。于是该函数确实调和、G_M 不变，并且

$$
\mathcal E_M(x+iy)=y+\pi C_M+O(e^{-2\pi y}).
$$


在目标 τ=it→0，因为 d(W)/c(W) 不是整数，逐项有 t 倍 Poisson 核趋零；统一上界 πt coth(πt) 与 C_M 收敛允许支配收敛。因此 t E_M(it)→0。正调和函数在穿孔圆盘的孤立奇点分解只有非负倍的 −log|u| 与可去调和项，前式排除对数极点，所以它在填入目标后可去。

在 funnel 的普通实边上，任意紧子弧与极限集中的全部 −d(W)/c(W) 及其整数平移有正距离，故 Poisson 核一致为 O(y)。因此 E_M 在整个共形边界为零。Green 函数唯一性给

$$
2\pi\mathcal E_M=-\log|\psi^{-1}|.
$$


在原点，q=R_M z+O(z²) 可通过旋转取得正首系数。比较 −log|q| 的常数项，得到 log R_M=2π²C_M。

### 5.2 有效解析收益

于是

$$
\boxed{
\frac{2\pi^4}{3M^2}\le\log R_M\le
\frac{2\pi^4}{3M^2}
\frac1{1-(\pi^2/(3\lambda_M))^2}.
}
$$


特别，log R_M=2π⁴/(3M²)+O(M^{-4})。只用 π²<10 与 λ_M≥M−3≥5，就得到足够简洁的严格界

$$
0<\log R_M<120/M^2.
$$


分项证明还给出更紧的 96/M²，但下面的预算排除不需要它。

| M | log R_M 的严格外包下界 | log R_M 的严格外包上界 |
|---:|---:|---:|
| 8 | 1.014678031604 | 1.489121342701 |
| 12 | 0.450968014046 | 0.506963472071 |
| 24 | 0.112742003511 | 0.115331770994 |
| 48 | 0.028185500877 | 0.028330547314 |

这些小数是闭式上下界的有理外包，未对精确 R_M 作数值均匀化。证明和任意精度复算输入均已给出。

如果判据要求在闭盘邻域全纯，改用 φ_M(ρz)，ρ<1 即可，能量随之有限。ρ>R_M^{-1} 时仍有正收益，但必须使用新的 log(ρR_M) 与同图能量。

## 6. 一个完整的限定范围失败定理

本节的对象始终是同一个方案：原始 H_{c,d} 微分模；r_0 个整源行及两行 H、θH；每个慢行使用 (1/d,1/d) 纯 LCM 类型；在关系为零的嵌入采用上节的 G_M 圆盘或其缩圆，其他嵌入采用原 q 圆盘或其缩圆。

令 m=r_0+2。上述指定 capped 阵列的精确纯 LCM 费用为

$$
\tau_{\rm LCM}=\frac{8m-8}{dm^2}.
$$


这里引用 [Calegari–Dimitrov–Tang 的原始判据](https://www.math.uchicago.edu/~fcale/papers/L2chi.pdf)，Theorem 8.0.1、Remark 8.0.6；[ICM 综述](https://math.berkeley.edu/~ytang/ICM.pdf) Theorem 2.1 给出了该阵列形式。数域的纯 LCM 延伸采用项目已有的 [逐嵌入 relaxed 证明](https://github.com/proffitteoy/Lobachevsky/blob/c1415b65b05e3f5e670587fd0ad5226419b377ad/research/routes/period-coupling-20261004/common-apery/new-budget/NUMBER_FIELD_RELAXED_CDT_ZH.md)，其中使用的函数已先验 holonomic。不能不核证明就把主文的一条 strong-σ 注记当作无条件替代。

定义同一组 maps 的数域平均

$$
S=\frac1{[K:\mathbb Q]}\sum_\sigma\log|\phi_\sigma'(0)|,
$$


$$
E=\frac1{[K:\mathbb Q]}\sum_\sigma
\iint\log|\phi_\sigma(z)-\phi_\sigma(w)|\,d\mu(z)d\mu(w),
$$


其中 μ 为单位圆的归一化 Haar 测度。用于反证的严格预算应为 m(S−τ_LCM)>E，并且 S>τ_LCM。

在候选获胜条件 S>τ_LCM≥0 下，同一组 maps 对 r_0=m−2 个整源行也适用零费用判据，因此

$$
E\ge(m-2)S.
$$


若想获胜，必须有

$$
2S\ge mS-E>m\tau_{\rm LCM},
\qquad
S>\frac4d-\frac4{dm}\ge\frac2d.
$$


另一方面，前述圆盘导数给 S≤log R_M。若 d=1，由 M≥8 得 log R_M<120/64<2；若 d≥2，由 M≥2Nd≥6d 得

$$
\log R_M<\frac{120}{36d^2}=\frac{10}{3d^2}<\frac2d.
$$


得到严格矛盾。因此：

**原始共同源微分模、这张双抛物群圆盘与这份纯 LCM 阵列，在全部 N≥3、全部 d≥1 上都不能闭合 CDT 反证。**

这里排除的是所指定的证书。证明没有声称实际最小分母必须具有 τ_LCM，也没有给其他共同叶的导数设上界。加入不同多周期函数、提高实际约消、改变共同解析域或使用更细预算，均须另行核算。

## 7. 多周期 Wronskian 的确切正向结果

令 d_j=d_0 2^j，0≤j<r；H_j=Fg_c(d_jτ)，h=r(r−1)/2。定义

$$
B_r=s^hW_x(H_0,\ldots,H_{r-1}).
$$


gauge 与坐标变换的 Wronskian 恒等式给

$$
B_r=F^{-r(r-2)}\det(D^ig_c(d_j\tau))_{0\le i,j<r}.
$$


### 7.1 非零性不依赖原关系

每个 g_c(d_jτ) 的第一项为 U_c(m_*)q^{m_*d_j}/m_*²。故

$$
\operatorname{ord}_xB_r=m_*d_0(2^r-1),
$$


第一非零系数为

$$
\left(\frac{U_c(m_*)}{m_*^2}\right)^r
\prod_{i<j}m_*(d_j-d_i)\ne0.
$$


这是对未归一化实际函数的非零性，未除去首项而省略分母成本。

### 7.2 不随 r 增加的三重 LCM 上界

对全部 n≥0，

$$
\boxed{
\ell_{\lfloor n/d_0\rfloor}^{\,2}
\ell_{\lfloor n/(3d_0)\rfloor}[x^n]B_r\in\mathcal O_K.
}
$$


证明时，逐列展开行列式，一项的分母为 ∏m_j²，Vandermonde 分子为 ∏_{i<j}(d_jm_jk_j−d_im_ik_i)。对某一素数幂 p^a，设 h_a 个 m_j 被整除，Vandermonde 至少提供 binom(h_a,2) 层。因此净分母层数至多

$$
2h_a-\binom{h_a}{2}
\le2\mathbf1_{h_a\ge1}+\mathbf1_{h_a\ge2}.
$$


一个命中列至少消耗 d_0p^a 次数，两个不同列至少消耗 3d_0p^a 次数。声明的三个 LCM 因子恰好支付这项上界。包括 p=2 在内的全部素数都适用。F 的整数次幂及 q(x) 的整数反演保持整性。

### 7.3 全局全纯与仍须支付的费用

关系下，各 H_j 在第 4 节同一圆盘全纯。目标处 e=M/4，且 s/(dx/du)=−u/e+O(u²)，所以

$$
B_r=\left(\frac{s}{dx/du}\right)^hW_u(H_0,\ldots,H_{r-1})
$$


也全纯。所有判据所需的固定阶 θ 导数可统一乘 (1−16x)^B 清除有限极点，LCM 上界保持。

然而该组 dilation 的共同等级满足 M≥2Nd_0 2^{r-1}，所用圆盘的收益因而至多 O(N^{-2}d_0^{-2}4^{-r})。实际微分 rank、完整独立基及其整个 type 阵列尚未确定，不能把上述单函数整性当作最终 CDT 证书，也没有得到实际 moving Hankel 的全阶相消估计。

## 8. 有限尖点修复为何尚不能替代全局预算

给定任意有限组指定有理尖点及原点 Taylor 窗口 J，令 L 为这些尖点分母的最小公倍数。取 d≡1 mod L，且 m_*d>J，定义

$$
\widehat g_d=g_c(q)-(d+1)g_c(q^d)+d g_c(q^{d^2}),\qquad
\widehat H_d=F\widehat g_d.
$$


任意根单位 ζ 处都有完整有限部渐近

$$
g_c(\zeta e^{-t})=-A(\zeta)/t+B(\zeta)+o(1),
$$


包括偶阶根：极点项来自 ζ^m=−1。去掉它后，核由常数乘 m^{-2} 统一支配。由于 d 保持所有指定根单位，修复算子恰好满足

$$
1-\frac{d+1}{d}+\frac d{d^2}=0,
\qquad 1-(d+1)+d=0.
$$


它同时消去所有指定尖点的极点与有限部；Bol 恒等式再给真实参数中的全阶全纯。整个过程不使用 ξ_c=0。原点前 J 项完全相同，因此由该有限前缀形成的实际 Hankel、Schur 补、非零性及有限处证书也完全相同。

需要分别列明费用。Lambert/Eichler 组合系数为 1,−(d+1),d，绝对值和 O(d)；二阶微分后的源系数为

$$
1,\quad-d^2(d+1),\quad d^5,
$$


高度为 O(d^5)。它们都没有引入新的系数分母。共同 level 至多乘 d²，相对 Γ_1 覆盖次数至多乘 d⁴；整体边界范数和能量仍须计算。

修复确实改变全局行为：任选 a>0 使 g_c(e^{-a})≠0，令 q_d=e^{-a/d}，则

$$
\frac{(\widehat H_d-H)(q_d)}{d^2}
\longrightarrow-\frac\pi a g_c(e^{-a})\ne0.
$$


这来自 F(e^{-t})∼π/t。固定紧 q 圆盘内的指数接近不能直接搬到这个目标边界层。

进一步，对充分大的奇素数 d，修复后必有一个新的非零 cusp 对数。证明把 g_c(ζ_d^a)−g_c(1) 写成有限正切矩阵作用于按模 d 分组的非零奇向量，利用

$$
\sum_{a=1}^{d-1}\chi(a)\frac i2\tan(\pi a/d)
=\frac{id}{\pi}(1-2\chi(2)^{-1})L(1,\chi)\ne0
$$


证明该矩阵在奇字符空间可逆，再用二次 Gauss 和保证 F 的 cusp 权一常数非零。全部常数与不可消对数的证明见 [有限尖点修复](FINITE_CUSP_COMPLETION_ZH.md)。

因此，“任意长有限前缀＋有限指定尖点全阶全纯”本身还不具有原关系专属的信息。决定性的收益须落在不被这种无条件修复保留的全局量中。

## 9. 原猜想仍需哪一条数学结论

本报告没有排除每个非零 c。要完成路线七，需要在每个固定 N、每个非零原关系方向的假设下，构造同一组实际辅助对象，并证明足以产生矛盾的完整预算，例如：

1. 在算术 holonomy 表述中，先证明 m 个函数在原数域有理函数域上独立，给出逐嵌入可用 maps、全部有限处分母，随后对同一组数据证明 S>τ 且 m(S−τ)>E；或
2. 在整数范数表述中，构造实际非零代数数 b_j∈K^×，证明其全部清分母与全部嵌入估计，使得

$$
N_{K/\mathbb Q}\mathfrak d(b_j)
\prod_{\sigma:K\hookrightarrow\mathbb C}|\sigma(b_j)|<1.
$$


这里分母理想定义为 𝔡(b)={a∈O_K:ab∈O_K}。乘积 𝔡(b_j)(b_j) 是非零整理想，左侧恰等于它的正整数范数，因而必须至少为 1；这些理想不必为主理想。若实际辅助数位于更大的数域，必须将整段中的系数域、全部嵌入与分母理想统一更换为该域。仅有指定嵌入小量、个别尖点全纯、Wronskian 非零或完整分母上界，都没有给出这条严格小于 1 的结论。

对第 6 节的固定直接证书，已经证明它不可能达到预算。对第 7 节以及其他可能扩大共同解析域的构造，尚无严格获胜或严格失败的完整证明。这个未解决量正是原猜想在本次工作中的未完成部分。

## 10. 复核记录、复现与来源

三份分项稿分别独立推导一般共同源、全局映射、有限修复，随后交叉检查了：Bol 参数与方向、系数嵌入和周期的区别、Green 常数的 2π² 因子、目标可去性、funnel 边界的一致控制、实际 rank、同图整源能量基线，以及微分源 d^5 高度。

附带三个只依赖 Python 标准库的脚本。

| 脚本 | 实际验证内容 | 范围 |
|---|---|---|
| `check_universal_source.py` | 整坐标与 ODE、分母、首项、Wronskian 变换 | 22 组 Fraction 精确回归 |
| `check_global_radius.py` | 闭式半径界的有理外包、矩阵词下界 | 47,988 个有限词样本 |
| `check_finite_cusp_completion.py` | 前缀恒等、字符归一化、有限 Tate 公式、边界层 | 12 组精确前缀；其余为有限浮点回归 |

执行命令分别为 `python3 check_universal_source.py`、`python3 check_global_radius.py`、`python3 check_finite_cusp_completion.py`。输出已随报告提供。解析域的均匀化、所有词长的结论及无限量词的素数整性以文内证明为依据，未由样本检查代替。

原始项目入口已固定到研究基线：

- [当前证明地图](https://github.com/proffitteoy/Lobachevsky/blob/c1415b65b05e3f5e670587fd0ad5226419b377ad/research/structural-period/ACTIVE_PROOF_MAP_ZH.md)。
- [数学推进接口](https://github.com/proffitteoy/Lobachevsky/blob/c1415b65b05e3f5e670587fd0ad5226419b377ad/docs/research-main-direction-action.md)。
- [period-coupling 路线目录](https://github.com/proffitteoy/Lobachevsky/blob/c1415b65b05e3f5e670587fd0ad5226419b377ad/research/routes/period-coupling-20261004/README.md)。
- [CDT 原论文](https://www.math.uchicago.edu/~fcale/papers/L2chi.pdf)，[ICM 综述](https://math.berkeley.edu/~ytang/ICM.pdf)。
- [Zagier 的 Apéry 型递推论文](https://people.mpim-bonn.mpg.de/zagier/files/tex/AperylikeRecEqs/fulltext.pdf)。本报告的一般源通过格点和独立证明，未将特定递推的结果无证明地外推到所有 N。

本次未修改远程仓库，也没有改写原正式主证明或宣布猜想结案。完整交付是一般 N 的结构定理、指定地图的定量控制、限定证书的严格障碍和可复查证据。
