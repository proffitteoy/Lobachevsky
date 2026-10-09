# Lobachevsky：Schur 约消、Hankel 压缩与穿孔域插值的深入检验

维护说明（2026-10-09）：这是[原稿](REPORT_ZH.md)的完整阅读版。正文中的一般推导属于提交者，维护者作内部审读及本机复算，不称外部独立审稿。已从零重建2194个局部分支、二重约消实例和全部228个压缩族算例；10份结果的46451个精确叶字段、772个展示浮点字段与冻结证据一致（第一轮 Python 版本单列）。

原定义 $u=U(pk_0),c=\nu/k_0^2$ 的 $u$ 在此修正为 $\nu$，使后续公式的符号一致；原件不变。原 `verify.py` 的350项由210个部分分式在三个有理点的精确评价和140个正交矩检查构成，并非350个完整符号恒等式。本机另用[补充验收器](verify_intake.py)对相同70个有理函数完整约分为零，弥补这一有限验证范围；一般身份仍需正文留数证明。

按对象阅读：[Schur 递推](#schur-recursion) → [二重约消](#double-cancellation) → [二次必要门槛](#cancellation-threshold)；[Hankel 压缩](#hankel-compression)和[穿孔域插值](#punctured-interpolation)各自有明确的费用及范围。程序、环境、无 ZIP 恢复和来源核对见[接入记录](../../../history/docs/schur-hankel-two-intake-2026-10-09.md)与[统一收据](INTAKE_REPLAY.json)。原 [Rodrigues](../../../proof/MAIN.md) 的 [BLOCKER](../../../proof/BLOCKER.md) 保持未证。

---


日期：2026-10-09。

**主猜想未证明。** 本轮得到自然周期矩阵的秩一 Schur 递推、一般首活跃素数带的二次约消必要门槛，以及一个独立复算的真实二重约消。另构造并完整计算了一个保留原周期的有理函数 Hankel 压缩族；它在本轮所测试参数和所给证书下均未改善原矩阵。插值方面给出有限覆盖上的一个明确限制和穿孔路径上的有效上界。

以下一般命题是本轮推导，证明列在正文，尚未经外部独立审定；不主张文献优先权。有限计算与全阶命题分开陈述。没有修改远端仓库，没有把新矩阵的结论登记到原 Rodrigues 的 BLOCKER。

<a id="fixed-object"></a>

## 1. 固定对象

固定偶数 $M\ge4$，令 $h=M/2$、$r=\varphi(M)/2$、$K=\mathbb Q(\zeta+\zeta^{-1})$，其中 $\zeta=e^{2\pi i/M}$。记

$$
I_M=\{a:0<a<M/2,\ (a,M)=1\},\qquad
u_k=\frac{\zeta^k-\zeta^{-k}}{\zeta-\zeta^{-1}},\qquad
U(k)=\sum_{a\in I_M}q_a\nu_{ak}.
$$

$q\in\mathbb Z^{I_M}\setminus\{0\}$ 始终固定，不随阶数或素数改变。这里统一使用 $\nu_k$，修正上轮报告中 $u_k/\nu_k$ 混用的排版。

定义 $S_j(t)=\sum_{k=1}^t U(k)/k^j$，以及

$$
\xi=\sum_{k\ge1}\frac{U(k)}{k^2}
=\frac{2}{\sin(2\pi/M)}\sum_{a\in I_M}q_a\Lambda(\pi a/M).
$$

自然矩阵和其解析矩阵为

$$
(A_n)_{ab}=\begin{cases}
-S_2(Ma),&a=b,\\
\dfrac{S_1(Mb)-S_1(Ma)}{M(b-a)},&a\ne b,
\end{cases}\qquad
(\mathcal M_n)_{ab}=\sum_{k\ge1}\frac{U(k)}{(k+Ma)(k+Mb)}.
$$

有 $\mathcal M_n=A_n+\xi I_n$。只在指定实嵌入中反设 $\xi=0$；不共轭这个反设。原 Rodrigues 辅助数是另一族。

<a id="schur-recursion"></a>

## 2. Schur 补的闭合递推

### 2.1 首活跃带与旧公式

令 $k_0=\min\{1\le k<h:U(k)\ne0\}$。其存在性来自反周期性和有限 Fourier 独立性。对于 $p\nmid M$，代数恒等式

$$
U(pk)=\nu_p\,\sigma_p(U(k))
$$

保证 $k<k_0$ 时 $U(pk)=0$ 精确成立。排除整除固定非零整数 $M N_{K/\mathbb Q}(U(k_0))$ 的有限个素数后，$U(pk_0)$ 在每个 $\mathfrak p\mid p$ 上均为单位。

记 $T=M(n-1)$。以下取首活跃素数带

$$
\frac{T}{k_0+1}<p<\frac{T}{k_0},\qquad
p>n-1,\quad p^2>T,\quad p>k_0.
$$

后三个条件对固定 $M,q$ 的充分大阶自动满足。令

$$
\ell=\left\lceil\frac{k_0p}{M}\right\rceil,\quad R=n-\ell,\quad
\nu=U(pk_0),\quad c=\frac{\nu}{k_0^2},\quad
D_p=\operatorname{diag}(I_\ell,pI_R),\quad B_p=D_pA_nD_p.
$$

$B_p$ 局部整，其高—高块模 $\mathfrak p$ 是 $-cI_R$，从而在局部环中可逆。完整 Schur 补记为

$$
\mathscr S_{p,n}=(B_p)_{LL}-(B_p)_{LH}(B_p)_{HH}^{-1}(B_p)_{HL}.
$$

上轮的确切关系是

$$
v_{\mathfrak p}(\det A_n)=-2R+v_{\mathfrak p}(\det\mathscr S_{p,n}). \tag{2.1}
$$

本轮从这个公式继续，而非重新把首层秩当成最终分母。

### 2.2 新的秩一递推

对于 $j\ge\ell$，在剩余域中设 $v_j=((j-a)^{-1})_{0\le a<\ell}$。由于 $n-1<p$，这些分母均为单位。由上轮完整 Schur 公式直接整理出

$$
\boxed{\quad
\overline{\mathscr S}_{p,n}
=\overline{A_\ell}+\frac{\overline\nu}{M^2}
\sum_{j=\ell}^{n-1}v_jv_j^{\mathsf T}.
\quad} \tag{2.2}
$$

这里 $A_\ell$ 的所有项在该处局部整。其截断中虽然可能出现较小的 $p$ 倍数，但相应 $U(pk)$ 在数域中精确为零。

因此固定 $p$，只要 $n,n+1$ 同属上述素数带，就有

$$
\boxed{\quad
\overline{\mathscr S}_{p,n+1}
=\overline{\mathscr S}_{p,n}+\frac{\overline\nu}{M^2}v_nv_n^{\mathsf T}.
\quad} \tag{2.3}
$$

证明：原交叉块的首层为 $H_{aj}=\nu/[k_0M(j-a)]$。Schur 修正为 $c^{-1}HH^{\mathsf T}$，而 $c^{-1}(\nu/(k_0M))^2=\nu/M^2$。逐列展开即得 (2.2) 和 (2.3)。

在当前补矩阵可逆时，行列式引理还给出

$$
\det\overline{\mathscr S}_{p,n+1}
=\det\overline{\mathscr S}_{p,n}\left(1+\frac{\overline\nu}{M^2}v_n^{\mathsf T}\overline{\mathscr S}_{p,n}^{-1}v_n\right).
\tag{2.4}
$$

遇到奇异矩阵时不使用逆矩阵公式；程序重新消元，并在需要时升精度。

### 2.3 低位移秩也保留下来

令 $X=\operatorname{diag}(0,M,\ldots,M(\ell-1))$，并定义

$$
g_a=S_1(Ma)+\frac{\nu}{M}\sum_{j=\ell}^{n-1}\frac1{j-a}.
$$

在剩余域中，

$$
\boxed{X\overline{\mathscr S}-\overline{\mathscr S}X
=\overline g\,\mathbf1^{\mathsf T}-\mathbf1\,\overline g^{\mathsf T}.} \tag{2.5}
$$

验证如下。$[X,A_\ell]_{ab}=S_1(Ma)-S_1(Mb)$；对修正项用

$$
\frac{a-b}{(j-a)(j-b)}=\frac1{j-a}-\frac1{j-b}
$$

即可。对角项则为

$$
\overline{\mathscr S}_{aa}=-\overline{S_2(Ma)}+
\frac{\overline\nu}{M^2}\sum_{j=\ell}^{n-1}(j-a)^{-2}.
$$

这使连续阶数的扫描更直接，但两个生成向量的长度仍随阶数增长。它不是固定维的全阶算术估计，也不自动约束行列式赋值。

<a id="double-cancellation"></a>

## 3. 二重约消：机制与独立证书

### 3.1 一维剩余核的第二层判据

设局部整对称矩阵 $S$ 模 $\mathfrak p$ 的核恰为一维。选取单位规范的核向量提升 $v$，再补成局部整可逆基。变换后的矩阵可写为

$$
Q^{\mathsf T}SQ=\begin{pmatrix}E&b\\b^{\mathsf T}&d\end{pmatrix},
\qquad E\in\operatorname{GL}_{\ell-1}(\mathcal O_{K,\mathfrak p}),\quad
b\in p\mathcal O^{\ell-1},\quad d\in p\mathcal O.
$$

于是

$$
v_{\mathfrak p}(\det S)=v_{\mathfrak p}(d-b^{\mathsf T}E^{-1}b).
\tag{3.1}
$$

若写 $b=p\beta$，则二重约消首先要求 $d\equiv0\pmod{p^2}$。在这个前提下，若

$$
\frac{d}{p^2}-\beta^{\mathsf T}E^{-1}\beta\not\equiv0\pmod{\mathfrak p},
\tag{3.2}
$$

就恰好约掉两层，不能再增加。这里分子 $d=v^{\mathsf T}Sv$，不是只看一个模 $p$ 的秩亏。

### 3.2 实际出现的例子

取 $M=10$、$I_M=\{1,3\}$、$q=(1,-1)$、$n=32$、$p=181$，选择 $\zeta\equiv46\pmod p$ 的分支。因此 $\zeta+\zeta^{-1}\equiv168\pmod p$。此时 $k_0=1$、$\ell=19$、$R=13$。

在模 $p^5$ 上重建完整 $B_p$ 和 Schur 补，再按 (3.1) 计算，得到

$$
\frac d{p^2}\equiv143,\qquad
\beta^{\mathsf T}E^{-1}\beta\equiv10,\qquad
143-10\equiv133\ne0\pmod{181}.
$$

因此

$$
\boxed{v_{\mathfrak p}(\det\mathscr S_{p,32})=2,\qquad
v_{\mathfrak p}(\det A_{32})=-24.}
$$

另独立计算了一个模 $p^5$ 整数代表矩阵的**完整整数行列式**，得到 $\det B_p/p^2\equiv47\pmod p$，确认并非只由同一局部消元程序重复判断。完整根提升、19 维核向量、第二层残量均见 `double_lift.json`。

在同一 $M,q,p$ 和同一分支中，$n=29,30,31,33,34,35$ 的额外约消均为零。这个二重约消目前是有限尺度的孤立实例，不是一个已经证明的无限族。

### 3.3 连续扫描范围

取 $M=8,10,12,14,16,18,20,24,30,32$。每个模数测试交错方向 $q_j=(-1)^j$ 和混合方向 $q_j=(j+1)(-1)^j$，坐标从 $j=0$ 计数。只取 $p\equiv1\pmod M$、$p\le193$，遍历每个不同实嵌入，以及每个严格满足首活跃带条件的整数阶数。一个固定系数非单位的分支被明确排除。

共完成 **2194 个局部分支**，阶数范围 3–73。每一步均将秩一更新结果与重新消元的行列式和逆矩阵对照，并验证 (2.5)。结果为：2169 个额外赋值 0，24 个为 1，1 个为 2。25 个奇异首层全部升到模 $p^5$；没有遗留“至少 5”的截断结果。

这份有限扫描不代表素数或固定方向的渐近频率。也没有把“没有观察到更多约消”当成全阶排除定理。

<a id="cancellation-threshold"></a>

## 4. 一般分母的二次约消必要门槛

这个结论作用于自然矩阵和当前的实处 Gram 证书，不作用于其他辅助族。

假设 $\det A_n\ne0$，令 $\eta_{p,\mathfrak p}=v_{\mathfrak p}(\det\mathscr S_{p,n})\ge0$。以 $f_{\mathfrak p}$ 表示剩余次数。由 (2.1)，首活跃带对**真实分母理想**的贡献恰为

$$
\sum_{p}\sum_{\mathfrak p\mid p}f_{\mathfrak p}
\max(0,2R_p-\eta_{p,\mathfrak p})\log p
=2r\sum_p R_p\log p-\mathcal E_n,
$$

其中

$$
\mathcal E_n=
\sum_p\sum_{\mathfrak p\mid p}f_{\mathfrak p}
\min(2R_p,\eta_{p,\mathfrak p})\log p. \tag{4.1}
$$

所有和只对首活跃带及非例外素数求和。这里使用 $\sum_{\mathfrak p\mid p}f_{\mathfrak p}=r$，因为 $p\nmid M$ 未分歧。

**命题。** 固定 $M,q$，有

$$
2r\sum_pR_p\log p
=\frac{rM}{k_0(k_0+1)^2}n^2+o(n^2). \tag{4.2}
$$

证明：$T=M(n-1)$ 和取整只贡献低阶误差。应用通常素数定理的加权形式，主项为

$$
2rMn^2\int_{1/(k_0+1)}^{1/k_0}(1-k_0u)\,du
=\frac{rM}{k_0(k_0+1)^2}n^2.
$$

在指定关系下，现有 Gram 证书给 $\log|\det A_n|\le-(\log4)n^2+O_{M,q}(n\log n)$；其余嵌入的现有上界只贡献 $O_{M,q}(n\log n)$。所以若沿某个非零无限子列，这套证书能够给出严格小于 1 的整数范数上界，则必有

$$
\boxed{\quad
\mathcal E_n\ge
\left(\frac{rM}{k_0(k_0+1)^2}-\log4\right)n^2+o(n^2).
\quad} \tag{4.3}
$$

系数为负时这项限制没有实质内容；为正时，这是一个真实的二次门槛。其他素数带尚未计入，所以 (4.3) 只给必要条件，绝非充分条件。

例如 $M=10,k_0=1,r=2$ 时，右端主系数为 $5-\log4\approx3.6137056389$。首带的未约消主项是 $5n^2$，所以本带至少要消掉其约 **72.2741%** 的加权费用，才可能使用当前证书收尾。

特别地，如果每个分支只获得有界层数的额外约消，总收益只有 $O(n)$，无法满足正的二次门槛。成功需要 $\min(2R_p,\eta_{p,\mathfrak p})$ 的加权平均达到线性阶；由于它本身至多为 $O(n)$，必然涉及一批具有正比例对数素数质量的线性阶约消。这比“找到更多零模素数”要求强得多。

(4.3) 不否定更强的解析估计，也不否定另一种矩阵构造。

<a id="hankel-compression"></a>

## 5. 一个具体的有理函数 Hankel 压缩族

### 5.1 部分分式保证只有原周期

选择整数 $d\ge2$、$B\ge0$，置 $A=d+B-1$。定义

$$
f(x)=\frac{A!}{B!}\frac{(x-B)_B}{(x)_{A+1}},\qquad
f_i(x)=f(x)\binom{x}{i},\quad 0\le i<d.
$$

下标 $(x)_m$ 是上升阶乘。由于 $B+i\le A$，每个 $f_i$ 是真分式，只有简单极点 $0,-1,\ldots,-A$。其留数为整数

$$
V_{ji}=(-1)^{j+B}\binom Aj\binom{B+j}{B}\binom{-j}{i},
\qquad
f_i(x)=\sum_{j=0}^A\frac{V_{ji}}{x+j}. \tag{5.1}
$$

令 $\rho_i(k)=M^{-1}f_i(k/M)$。则

$$
\sum_{k\ge1}U(k)\rho_i(k)\rho_j(k)
=(V^{\mathsf T}A_{A+1}V)_{ij}+\xi(V^{\mathsf T}V)_{ij}.
\tag{5.2}
$$

可直接由原矩阵恒等式得到。也可把 $f_if_j$ 展开为二阶、一次极点：一次极点留数和因无 $x^{-1}$ 项而为零，附加的一阶对数周期因此精确消失。此处没有假设目标的其他 Galois 周期为零。

定义

$$
\mathcal B=V^{\mathsf T}A_{A+1}V,\quad C=V^{\mathsf T}V,\quad
\beta_{d,B}=\frac{\det\mathcal B}{\det C}\in K.
\tag{5.3}
$$

$V$ 列独立，因为 $f\binom{x}{i}$ 线性独立，且部分分式表达唯一。故 $C$ 正定、$\det C>0$。

### 5.2 这究竟选择了什么子空间？

令 $P_i(y)=\sum_jV_{ji}y^j$。对每个 $1\le m\le B$，

$$
\int_0^1 y^{m-1}P_i(y)\,dy=f_i(m)=0.
$$

因此这些 $d$ 个多项式恰好张成次数至多 $A$、与次数小于 $B$ 的多项式正交的空间。它等于移位 Legendre 多项式 $L_B,\ldots,L_{B+d-1}$ 的张成空间。

本轮的具体构造因而可以解释为**高阶 Legendre 子空间的有理压缩**。不是一个尚未识别、可以任意宣称有新算术性质的对象。

对任意 $S\in\operatorname{GL}_d(\mathbb Q)$，把 $V$ 换成 $VS$，(5.3) 不变。下面的 $\det G/\det C$、$\operatorname{tr}(C^{-1}G)$ 和完整证书也不变。所以仅在同一子空间中更换基，不能改善本轮证书。

### 5.3 同一对象的完整实处上界

令

$$
H_{ij}=\frac1{M(i+j)+1},\quad G=V^{\mathsf T}HV,\quad
\tau=\operatorname{tr}(C^{-1}G),\quad Q=\|q\|_1,
$$

并取明确的有理常数

$$
C_0=\frac{(M/2-1)MQ}{4},\qquad L_0=\frac{MQ}{2}.
$$

所有实嵌入都满足 $|\sigma U(k)|\le MQ/4$。又

$$
W(t)=\sum_{k\ge1}U(k)t^{k-1}
=\frac{\sum_{k=1}^{h-1}U(k)t^{k-1}}{1+t^h},
$$

所以 $\sup_{[0,1]}|\sigma W|\le C_0$，且 $|\xi_\sigma|\le L_0$。

由核 $W(xy)$ 的积分算子范数和 Gram 行列式界，在指定关系下有

$$
|\beta_{d,B}|\le C_0^d\frac{\det G}{\det C}. \tag{5.4}
$$

其他嵌入不使用零关系。用 $C$ 白化后，积分部分的范数至多 $C_0\tau$，故

$$
|\sigma\beta_{d,B}|\le(C_0\tau+L_0)^d. \tag{5.5}
$$

只要 $\beta_{d,B}\ne0$，对应的确切候选证书是

$$
\boxed{\mathcal U_{d,B}
=N\mathfrak d(\beta_{d,B})\,
C_0^d\frac{\det G}{\det C}\,
(C_0\tau+L_0)^{d(r-1)}.} \tag{5.6}
$$

其中每项均属于同一 $\beta_{d,B}$。本轮没有给出新族全阶或无限子列的非零定理；有限样本非零不能补上这个要求。

<a id="denominator-ideal"></a>

### 5.4 真实分母计入所有素数，无 cutoff 截断

采用 $K$ 的整基 $1,\theta,\ldots,\theta^{r-1}$，$\theta=\zeta+\zeta^{-1}$。标准圆分整性给出 $\mathcal O_K=\mathbb Z[\theta]$：从 $\mathbb Z[\zeta]$ 把元素写成 $a(\theta)+\zeta b(\theta)$，取共轭不变部分即可。

将已计算的完整代数数写成 $\beta=P(\theta)/D$，以乘法矩阵的 Smith 不变量 $s_i$ 计算

$$
N\mathfrak d(\beta)=\prod_i\frac{D}{\gcd(D,s_i)}.
$$

这个算法沿用仓库已有的一般分母理想公式，不是本轮新定理。它处理的是完整行列式与归一化相除后的结果，所以包含归一化新增的所有素数，也包含它们实际发生的约消；无须先把巨大的整数完全分解。

一个具体例子为 $M=10,q=(1,-2),d=3,B=1$。原始矩阵的截断为 $MA=30$，但

$$
\det C=66420=2^2\cdot3^4\cdot5\cdot41.
$$

归一化后，真实分母范数在原截断以外确实出现了 $41^2=1681$，没有被完整分子约掉。因此这里新增的是实际费用，不只是粗上界中的潜在因素。

### 5.5 228 个完整算例

先在 $M=8,10,12,14,16$ 上，对单坐标和交错方向，计算 $d=2,3,4,5,6$ 与 $B=0,\lfloor d/2\rfloor,d$，共150例。

再取混合方向 $q_j=(j+1)(-1)^j$：在 $M=8,10,12,14,16,18$ 上计算 $d=3,6,10$；在 $M=20,24,30,32$ 上计算 $d=3,6$；每阶仍取上述三个 $B$，共78例。

合计228例，全部完成 $K$ 中的精确行列式、真实分母理想、Gram 行列式及 (5.6) 的有理数计算。全部辅助数非零，全部证书严格大于1。152个 $B>0$ 压缩样本的证书，均比相同 $M,q,d$ 的 $B=0$ 原始子空间更差。比较使用精确有理数；小数只作展示。

例如混合方向 $q=(1,-2)$、$M=10,d=6$：

| $B$ | $-\log(\det G/\det C)/d^2$ | $\log N\mathfrak d(\beta)/d^2$ | $\log\mathcal U/d^2$ |
|---|---:|---:|---:|
| 0 | 1.2297 | 14.5811 | 14.5645 |
| 3 | 2.6586 | 33.8739 | 32.2346 |
| 6 | 4.2286 | 56.5539 | 53.3436 |

该族的解析压缩确实增强，但新增的素数范围与归一化费用增长更快。这里只否定这些测试参数配合这套特定证书的成功，不外推成全参数不可能性，更不排除新的积分界或更好的子空间。

<a id="punctured-interpolation"></a>

## 6. 穿孔域插值：有限覆盖的限制与可用上界

### 6.1 明确的中心 monodromy

记

$$
F(z)=\frac{\sum_aq_a\{\operatorname{Li}_2(\zeta^az)-\operatorname{Li}_2(\zeta^{-a}z)\}}{\zeta-\zeta^{-1}},\qquad
L(z)=zF'(z),\quad T(z)=\log z.
$$

取一个 $q_a\ne0$ 的指标，令 $\alpha=\zeta^{-a}$、$c=q_a/(\zeta-\zeta^{-1})$、$\omega=2\pi i$。从原点附近的标准支延拓，以 $\log\alpha$ 表示相应固定路径的支值。围绕 $\alpha$ 一周的作用是

$$
F\mapsto F-c\omega T+c\omega\log\alpha,\qquad
L\mapsto L-c\omega,\qquad T\mapsto T.
$$

围绕0一周的原始作用固定 $F,L$，并把 $T$ 变为 $T+\omega$。把作用写成 $(F,L,T,1)$ 上的四阶上三角矩阵，直接相乘给出交换子

$$
\boxed{\quad F\mapsto F+c\omega^2,\qquad L\mapsto L,\qquad T\mapsto T.\quad} \tag{6.1}
$$

该交换子也固定全部低阶对数 $\log(1-\zeta^bz)$。相反的交换子方向只改变符号。这个平移非零，与 $F(1)=\xi$ 是否为零无关。

### 6.2 一个有范围的排除命题

令 $\mathcal E$ 为由 $z$、常数和上述低阶对数生成的函数域。在 $\mathcal E(F)$ 中，任何在某个有限代数覆盖上单值的有理表达式，都不能非平凡地依赖 $F$。

证明分两步。首先，(6.1) 固定 $\mathcal E$，把 $F$ 变为无限多个不同的 $F+mc\omega^2$，所以 $F$ 在 $\mathcal E$ 上超越：否则同一个非零最小多项式将有无限多个根。

其次，有限指数的覆盖子群必含上述交换子的某个正整数幂。因此所述有理表达式对应的 $R(Y)\in\mathcal E(Y)$ 必满足 $R(Y+mc\omega^2)=R(Y)$。特征0的非恒定有理函数不能有非零平移周期：有极点时会产生无限极点；无有限极点时是多项式，比较最高次项即可。故 $R$ 与 $Y$ 无关。

**限制范围：** 这排除的是“有限代数覆盖＋保留低阶对数的有理运算”把目标修复成单值函数的接法。它没有排除无限覆盖、非有理函数变换、穿孔域插值或完整算术 holonomy 方法。不能将这一命题说成所有插值路线不可能。

### 6.3 实际可用的穿孔路径上界

令 $\gamma$ 是从1到 $z$ 的分段光滑路径，长度 $\mathscr L$，并假定其上

$$
|w|\ge\rho>0,\qquad |w|\le R_*,\qquad
|w-\zeta^{\pm a}|\ge\delta>0\quad(q_a\ne0).
$$

沿该路径固定延拓支。令 $L_1=F'(1)$。由 $(z\,d/dz)^2F=R_q(z)$ 和有理部分分式，有

$$
\sup_\gamma|R_q(z)|\le\frac{M Q R_*}{4\delta}.
$$

两次沿路径积分，保留常数和一阶对数初值，得到明确的有效界

$$
\boxed{\quad
|F(z)-\xi-L_1\log_\gamma z|
\le\frac{M Q R_*\mathscr L^2}{8\delta\rho^2}.
\quad} \tag{6.2}
$$

证明：余项是沿有序路径参数的二重积分；两个 $1/w$ 因子分别以 $1/\rho$ 控制，有序积分区域面积为 $\mathscr L^2/2$。该上界涵盖路径绕行，并未忽略 monodromy。

(6.2) 提供了穿孔路径估计的一项明确输入，但没有提供 π 手稿所需的全局插值满射、合适的单值覆盖、算术高度和整数范数净负性。它不能单独替代那些要求。

<a id="finite-checks"></a>

## 7. 验证范围和交付

`verify.py` 完成10个实圆分多项式检验、350项部分分式/正交性恒等式、24组不同基之间的完整证书不变性检查、54组分母理想与有限环像枚举的独立对照，以及 monodromy 矩阵交换子的符号验证。另检查228个辅助数非零、证书大于1和152项同维基准比较。

`schur_scan.py` 生成2194个连续阶局部分支；`double_lift.py` 对二重约消做单独的高精度局部分析和完整整数行列式复算。所有秩和赋值判断均用精确算术；模整数的 numpy 运算在本轮素数上界内不会溢出。代码中对更大扫描没有声称同样的 int64 安全范围。

本轮真正新增的是 (2.2)–(2.5) 的闭合递推、(3.2) 的二阶残量定位及实例、(4.3) 的一般必要门槛、(5.1)–(5.6) 的具体压缩族完整比较，以及 (6.1)–(6.2) 的覆盖限制和有效路径上界。它们没有证明成功所需的无限子列二次约消，也没有改变原猜想的证明状态。

<a id="sources"></a>

## 8. 来源与借鉴边界

1. 上轮交付 `lobachevsky_five_routes_20261009/REPORT_ZH.md` 和 `checks.py`：继承自然矩阵、完整 Schur 公式及局部算术实现；源文件 SHA256 见 `SOURCES.json`。
2. 项目 [research/status.md](https://github.com/proffitteoy/Lobachevsky/blob/main/research/status.md)，本轮读取1–44行，blob `beeca847977123511c66d1b175a341cd1d4a236b`：核对主线和既有方法边界。
3. 项目 [research/methods-overview.md](https://github.com/proffitteoy/Lobachevsky/blob/main/research/methods-overview.md)：核对已有 Hankel、Mellin 和 Schur/Jacobi 工作；返回内容为部分阅读范围，未声称独立审定全部历史推导。
4. 项目 [proof/lemmas/05-denominator-ideal.md](https://github.com/proffitteoy/Lobachevsky/blob/main/proof/lemmas/05-denominator-ideal.md)，blob `9a6d0f8bc2158e38f801dbe99e040bb45aaaa6c5`：继承完整 Smith 分母理想公式。
5. Li Lai，[The linear independence of 1, ζ(3), and ζ(4)](https://arxiv.org/html/2610.06838v1)，2026-10-05，读取§§1–3开头，尤其§2：有理函数、部分分式保留同一个关系、Hankel 与局部子式的组织方式。本轮独立推导当前 $M,q$ 的构造，没有使用该手稿主定理，也没有重建其引用的形式化证明。
6. OpenAI π 手稿的对数曲线插值和整函数行平移，沿用上轮实际审读的 [interpolation.tex](https://github.com/openai/math/blob/main/preprints/The-irrationality-exponent-of-pi-is-2-September-24-2026/build/sections/interpolation.tex) 与 [determinant.tex](https://github.com/openai/math/blob/main/preprints/The-irrationality-exponent-of-pi-is-2-September-24-2026/build/sections/determinant.tex)。本轮未重新审读全篇，没有以其重大结论作为证明输入。

本轮一般推导不依赖 OpenAI 或其他新手稿的重大未独立审定结论。主要工具是部分分式、块行列式、有限域和局部环线性代数、通常素数定理及直接的解析延拓计算。
