# 自然周期矩阵的一般非零性及线路④的剩余范数问题

> 阅读维护：2026-10-20。来源：[逐字节原件](../REPORT_ZH.md)。本页保留完整正文，仅规范数学分隔符和迁移链接；证明与历史复核的归属不变。缺附件的链接指向本路线的交付边界，不代表附件已经提供。


日期：2026-10-18。核对基线：Lobachevsky 提交 c1415b65b05e3f5e670587fd0ad5226419b377ad。

## 结论与范围

本稿沿自然周期矩阵路线证明以下命题：对每个整数 $N\ge3$ 和每个固定的非零有理方向 $q\in\mathbb Q^{I_N}$，原自然矩阵 $A_n(q)$ 在所有充分大阶数都非奇异。构造与原矩阵完全相同，奇数 $N$ 也直接覆盖；不以 $N=12$ 的有限处块非零性作为一般情形的前提。

另有一个显式推论：取 $r=\varphi(N)/2$、$L=Nr$，则原无限矩阵从下标 $L$ 开始的任意有限连续主块都非奇异。

这两项结论不需要假设原周期关系成立。本稿没有证明 Milnor 猜想 B。指定关系嵌入的相位衰减与同一代数数的完整分母上界，尚未形成小于 $1$ 的整数范数证书。下文给出非零性证明的全部步骤，并保留这一算术边界。

本稿是本轮数学推导及有限身份核验，不声明文献优先权或外部同行审定。

## 1. 固定对象

令

$$
I_N=\{a:0<a<N/2,\ (a,N)=1\},\qquad
K_N=\mathbb Q(\zeta+\zeta^{-1}),\qquad
\zeta=e^{2\pi i/N},\qquad r=[K_N:\mathbb Q].
$$


固定 $0\ne q=(q_a)_{a\in I_N}\in\mathbb Q^{I_N}$，定义

$$
\nu_k=\frac{\zeta^k-\zeta^{-k}}{\zeta-\zeta^{-1}},\qquad
U_q(k)=\sum_{a\in I_N}q_a\nu_{ak},\qquad
S_j(t)=\sum_{k=1}^{t}\frac{U_q(k)}{k^j}.
$$


序列 $U_q$ 为 $N$ 周期，且一周期之和为零。有限 Fourier 变换的单射性表明 $q\ne0$ 时 $U_q$ 不恒为零。各 $\nu_k$ 属于实圆分域；若 $q$ 为整数向量，则各 $U_q(k)$ 为代数整数。后一断言也可由 $\nu_0=0,\nu_1=1,\nu_{k+1}=(\zeta+\zeta^{-1})\nu_k-\nu_{k-1}$ 得出。

原自然矩阵为

$$
(A_n)_{ij}=
\begin{cases}
-S_2(Ni),&i=j,\\
\dfrac{S_1(Nj)-S_1(Ni)}{N(j-i)},&i\ne j,
\end{cases}
\qquad 0\le i,j<n.
\tag{1}
$$


对每个实嵌入 $\sigma:K_N\hookrightarrow\mathbb R$，分别定义

$$
\xi_\sigma=\sum_{k\ge1}\frac{\sigma U_q(k)}{k^2},\qquad
(\mathcal M_\sigma)_{ij}=
\sum_{k\ge1}\frac{\sigma U_q(k)}{(k+Ni)(k+Nj)}.
$$


这里的 $\xi_\sigma$ 是先共轭代数系数再求和所得的实数；没有对未知超越数 $\xi_{\mathrm{id}}$ 施加域自同构。

周期平移及部分分式给出

$$
\sigma(A_n)=\mathcal M_{\sigma,n}-\xi_\sigma I_n.
\tag{2}
$$


对于非对角项，可先在长度为 $N$ 的整数倍处截断；两次平移后的末端有限和趋于零。对角项直接由二阶级数的绝对收敛得到。整个论证对奇数 $N$ 同样成立。

指定嵌入的原目标关系恰为

$$
\xi_{\mathrm{id}}
=\frac{2}{\sin(2\pi/N)}
\sum_{a\in I_N}q_a\Lambda(\pi a/N)=0.
\tag{3}
$$


## 2. 至少有一个系数共轭周期非零

本节复用并重述仓库已有的完整 regulator 非退化；它不主张指定坐标非零。

令

$$
d_N(a)=\sum_{k\ge1}\frac{\sin(2\pi ak/N)}{k^2}
       =2\Lambda(\pi a/N),\qquad
R_N=(d_N(ab))_{b,a\in I_N}.
$$


实嵌入可由 $b\in I_N$ 表示，且

$$
\xi_{\sigma_b}
=\frac{(R_Nq)_b}{\sin(2\pi b/N)}.
\tag{4}
$$


对模 $N$ 的任意奇 Dirichlet 特征 $\chi$，设其 primitive 导子为 $f$，诱导特征为 $\chi^\ast$。定义

$$
E_N(\chi)=\sum_{a\in(\mathbb Z/N\mathbb Z)^\times}\chi(a)d_N(a).
$$

容斥与 primitive Gauss 恒等式给出

$$
E_N(\chi)=
\frac{f}{iN}\tau(\chi^\ast)L(2,\overline{\chi^\ast})
\prod_{\substack{p\mid N\\p\nmid f}}\bigl(1-p\chi^\ast(p)\bigr).
\tag{5}
$$


为说明全部导子因子，写 $N=fm$，令 $h$ 为整除 $N$ 而不整除 $f$ 的不同素数的乘积。对单位条件作容斥后，内层模数为 $N/d=f(m/d)$，其中 $d\mid h$。分布公式

$$
\sum_{j=0}^{m/d-1}
\operatorname{Li}_2
 \left(e^{2\pi i(c+fj)/(f(m/d))}\right)
=\frac{d}{m}\operatorname{Li}_2(e^{2\pi ic/f})
$$

给出乘数 $d/m$。再用
$\sum_{c\bmod f}\chi^\ast(c)e^{2\pi ick/f} =\overline{\chi^\ast}(k)\tau(\chi^\ast)$
对 $k^{-2}$ 求和，即得式 (5)。奇性使二重对数与 $d_N$ 的特征和相差因子 $i$。

式 (5) 的各因子都非零：$|\tau(\chi^\ast)|=\sqrt f$，$L(2,\overline{\chi^\ast})\ne0$，且 $|1-p\chi^\ast(p)|\ge p-1$。Euler 乘积还给出

$$
|L(2,\overline{\chi^\ast})|
\ge\prod_p(1+p^{-2})^{-1}
=\frac{\zeta(4)}{\zeta(2)}
=\frac{\pi^2}{15}.
$$


在有限群的奇函数空间上，乘法卷积再复合反演的奇异值为 $|E_N(\chi)|$。通过半代表集 $I_N$ 的奇延拓，$R_N$ 的奇异值为 $|E_N(\chi)|/2$。由于奇 primitive 特征的 $f\ge3$，得到

$$
\|R_Nq\|_2\ge
\frac{\pi^2\sqrt3}{10N}\|q\|_2.
\tag{6}
$$


式 (4) 中的正弦为正且不超过 $1$，因此存在一个固定嵌入 $\sigma$，使

$$
|\xi_\sigma|\ge
\frac{\pi^2\sqrt3}{10N\sqrt r}\|q\|_2>0.
\tag{7}
$$


此嵌入可依赖 $q$，但在后续全部阶数中保持固定。即使指定关系 (3) 成立，式 (7) 仍然合法，因为它只断言整个周期向量非零。

## 3. 一个固定嵌入中的尾部统一定号

令 $Q=\|q\|_1$。对 $b\in I_N$，

$$
|\sigma_b\nu_{ak}|
=\left|\frac{\sin(2\pi abk/N)}{\sin(2\pi b/N)}\right|
\le\frac N2.
$$

这里使用 $\sin(2\pi b/N)\ge\sin(\pi/N)\ge2/N$。

序列 $\sigma U_q(k)$ 的部分和是有界周期序列，可取

$$
C_\sigma=\sup_{m\ge1}\left|\sum_{k=1}^{m}\sigma U_q(k)\right|
\le \frac{N^2Q}{2}.
$$


对正递减的 $f(k)=((k+Ni)(k+Nj))^{-1}$ 作 Abel 求和，得

$$
|(\mathcal M_\sigma)_{ij}|
\le\frac{C_\sigma}{(1+Ni)(1+Nj)}.
\tag{8}
$$


该估计先作用于单个矩阵元素，再对向量使用 Cauchy–Schwarz，不要求一个带符号有理函数的平方随 $k$ 单调。它也说明 $\mathcal M_\sigma$ 定义了实对称 Hilbert–Schmidt 算子。

记 $P_{\ge L}$ 为保留下标 $L,L+1,\ldots$ 的坐标投影。由式 (8)，

$$
\|P_{\ge L}\mathcal M_\sigma P_{\ge L}\|
\le C_\sigma\sum_{i=L}^{\infty}(1+Ni)^{-2}.
$$

当 $L\ge1$ 时，积分比较给

$$
\sum_{i=L}^{\infty}(1+Ni)^{-2}
\le (1+NL)^{-2}+\frac1{N(1+NL)}
<\frac2{N^2L}.
$$


现在固定

$$
L=Nr.
\tag{9}
$$

于是

$$
\|P_{\ge L}\mathcal M_\sigma P_{\ge L}\|
<\frac QL
\le\frac{\|q\|_2}{N\sqrt r}.
\tag{10}
$$


取第 2 节选出的嵌入，令

$$
\varepsilon=\operatorname{sgn}\xi_\sigma,\qquad
B=\varepsilon\,\sigma(A_\infty)
=\varepsilon\mathcal M_\sigma-|\xi_\sigma|I.
$$

由式 (7)、(10)，

$$
P_{\ge L}BP_{\ge L}\le-\delta I,\qquad
\delta=
\left(\frac{\pi^2\sqrt3}{10}-1\right)
\frac{\|q\|_2}{N\sqrt r}>0.
\tag{11}
$$


这里 $L$ 只依赖 $N$。所有从下标 $L$ 开始的有限尾块，都具有相同的严格负定下界。

## 4. 自然无限矩阵没有非零有限支撑核向量

本节对任意非零周期序列 $u(k)$ 的同型矩阵成立；系数可以是实数。设

$$
s(j)=\sum_{k=1}^{Nj}\frac{u(k)}k,\qquad
A_{ji}=\frac{s(j)-s(i)}{N(j-i)}\quad(j\ne i).
$$


反设存在 $0\ne v=(v_0,\ldots,v_{d-1},0,\ldots)$，使所有行都满足 $A_\infty v=0$。对 $j\ge d$，

$$
s(j)\sum_{i=0}^{d-1}\frac{v_i}{j-i}
=\sum_{i=0}^{d-1}\frac{v_i s(i)}{j-i}.
$$


定义有理函数

$$
R(z)=\sum_{i=0}^{d-1}\frac{v_i}{z-i},\qquad
T(z)=\sum_{i=0}^{d-1}\frac{v_i s(i)}{z-i}.
$$

各极点互异且某个 $v_i\ne0$，故 $R\not\equiv0$。所以对所有充分大的整数 $j$，

$$
s(j)=F(j),\qquad F(z)=T(z)/R(z)\in\mathbb R(z).
$$


周期性随即给出无限多个整数处的等式

$$
F(j+1)-F(j)
=\sum_{k=1}^{N}\frac{u(k)}{Nj+k}.
$$

两边都是 $j$ 的有理函数，因而必须恒等：

$$
F(z+1)-F(z)
=\frac1N\sum_{k=1}^{N}\frac{u(k)}{z+k/N}.
\tag{12}
$$


对任何有理函数 $F$，差分 $F(z+1)-F(z)$ 在一个整数平移轨道 $\alpha+\mathbb Z$ 上的留数总和为零。事实上，只有有限项非零，且

$$
\sum_{m\in\mathbb Z}
\operatorname{Res}_{z=\alpha+m}\bigl(F(z+1)-F(z)\bigr)
=
\sum_{m\in\mathbb Z}
\left(
\operatorname{Res}_{z=\alpha+m+1}F(z)
-\operatorname{Res}_{z=\alpha+m}F(z)
\right)=0.
\tag{13}
$$


而式 (12) 右端的点 $-k/N$，$1\le k\le N$，两两属于不同的整数平移轨道。任取 $u(k)\ne0$，相应轨道上恰有一个非零简单极点，其留数为 $u(k)/N\ne0$，与式 (13) 矛盾。

故不存在这样的有限支撑核向量。将 $u(k)$ 取为 $\sigma U_q(k)$，或再乘整体符号，都满足该结论。

这一证明没有使用指定周期的非零性，也没有借助对 $\pi$ 或目标特殊值的超越性判断。

## 5. 尾部负定时，持续奇异会产生有限支撑核

**引理。** 设 $B=(b_{ij})_{i,j\ge0}$ 为实对称无限矩阵。假设存在固定 $L$ 和 $\delta>0$，使所有下标至少为 $L$ 的连续有限主块都不大于 $-\delta I$。如果 $B$ 没有非零有限支撑核向量，则其所有充分大的首主块 $B_n$ 都非奇异。

### 证明

对 $n>L$，按前 $L$ 个坐标与其余坐标分块：

$$
B_n=
\begin{pmatrix}
D&C_n\\
C_n^{\mathsf T}&H_n
\end{pmatrix},\qquad H_n<0.
$$

定义固定大小 $L\times L$ 的 Schur 补

$$
S_n=D-C_nH_n^{-1}C_n^{\mathsf T}.
$$

由于 $H_n$ 可逆，$B_n$ 奇异当且仅当 $S_n$ 奇异。

添加一个坐标时，写

$$
B_{n+1}=
\begin{pmatrix}
D&C_n&x_n\\
C_n^{\mathsf T}&H_n&y_n\\
x_n^{\mathsf T}&y_n^{\mathsf T}&a_n
\end{pmatrix}.
$$

令

$$
d_n=a_n-y_n^{\mathsf T}H_n^{-1}y_n<0,\qquad
w_n=x_n-C_nH_n^{-1}y_n.
$$

严格负号来自整个新增尾块的负定性。连续块消元给

$$
S_{n+1}=S_n-d_n^{-1}w_nw_n^{\mathsf T}\succeq S_n.
\tag{14}
$$


该恒等式不要求 $S_n$ 可逆，故覆盖奇异阶。

记 $p_n,m_n,z_n$ 分别为 $S_n$ 的正、负、零惯性指数。由 Loewner 单调性，$p_n$ 非递减，$m_n$ 非递增；二者均为 $0$ 到 $L$ 之间的整数。因此在某个 $n_1$ 之后，两者都保持常值，零惯性指数也保持常值。

若这个零惯性指数为 $0$，结论已经成立。否则，对 $n\ge n_1$，取 $z\in\ker S_n$。若 $w_n^{\mathsf T}z\ne0$，则 $S_n$ 的正谱子空间与 $\mathbb Rz$ 的直和，在 $S_{n+1}$ 下严格正定：原正谱子空间已有正二次型，而纯 $z$ 方向由式 (14) 的正秩一项变成正。因此正惯性指数至少增加 $1$，与稳定性矛盾。

所以 $w_n$ 与 $\ker S_n$ 正交，进而

$$
\ker S_n\subseteq\ker S_{n+1}.
$$

核维数保持不变，故这些核相同。固定其中 $0\ne z$，并构造

$$
v=
\left(
z,\,-H_{n_1}^{-1}C_{n_1}^{\mathsf T}z,\,0,0,\ldots
\right).
$$

前 $n_1$ 行消去 $v$。下一行与 $v$ 的配对为
$w_{n_1}^{\mathsf T}z=0$，所以添加一个零坐标后仍被前 $n_1+1$ 行消去。

因尾块可逆，同一个 Schur 核向量 $z$ 在每个有限块中的尾坐标解唯一；由此递推可知后续解一直只是给 $v$ 补零。于是所有行都消去这个非零有限支撑向量，矛盾。引理得证。

注意：引理允许无限算子存在无限支撑的核向量。其结论只排除充分大有限首主块的精确奇异；它没有给出行列式的定量下界。

## 6. 一般非零性定理

**定理。** 固定任意整数 $N\ge3$ 和任意非零 $q\in\mathbb Q^{I_N}$。对于式 (1) 的原自然矩阵，存在 $n_0(N,q)$，使

$$
\det A_n(q)\ne0\qquad(n\ge n_0(N,q)).
\tag{15}
$$


**证明。** 第 2 节选择一个固定嵌入 $\sigma$，使 $\xi_\sigma\ne0$。第 3 节证明 $B=\operatorname{sgn}(\xi_\sigma)\sigma(A_\infty)$ 的固定尾部严格负定。第 4 节排除 $B$ 的非零有限支撑核。第 5 节于是给出 $\det B_n\ne0$ 对所有充分大 $n$ 成立。

最后只对有限代数行列式使用嵌入的单射性：

$$
\det B_n
=\operatorname{sgn}(\xi_\sigma)^n\,\sigma(\det A_n).
$$

故 $\det A_n\ne0$。证明没有把 $\xi_{\mathrm{id}}=0$ 传送到其他嵌入。证毕。

式 (15) 中 $n_0$ 允许依赖固定方向 $q$；证明没有给出 $n_0$ 的有效数值上界，也没有给出完整分母的渐近约消率。

本定理保证的是代数行列式本身非零。它不保证某个指定素理想上的首层块为单位，因而不能用来直接推广 $N=12$ 的局部赋值公式或 $48/13$ 分母下界。

### 显式平移推论

取 $L=Nr$。对所有 $m\ge1$，原无限矩阵的主块

$$
A^{[L]}_m=(A_{L+i,L+j})_{0\le i,j<m}
$$

都非奇异。因为同一个选定嵌入、同一个整体符号使该块严格负定。

该推论更换了所取子块。若把它用作新的范数辅助数，应重新配对它的周期身份、解析证书与完整分母，不能直接移用未核对的有限处常数。本稿的定理 (15) 则直接作用于未平移的原 $A_n$。

## 7. 非零性之外，完整证明还需要什么

对任意非零 $\alpha\in K_N$，记

$$
\mathfrak d(\alpha)=\{x\in\mathcal O_{K_N}:x\alpha\in\mathcal O_{K_N}\}.
$$

主分式理想分解给出

$$
\mathrm N\mathfrak d(\alpha)\,
\left|\mathrm N_{K_N/\mathbb Q}(\alpha)\right|
\in\mathbb Z_{>0}.
\tag{16}
$$


本稿使 $\alpha_n=\det A_n$ 的一般充分大阶非零性可直接使用。因此，在反设指定关系成立后，需要对同一对象给出各嵌入的真实上界 $B_{\sigma,n}$，并证明某个非零阶满足

$$
\mathrm N\mathfrak d(\alpha_n)
\prod_\sigma B_{\sigma,n}<1,
$$

或使该表达式沿同一无限子列趋于零。

现有完整有限处粗上界仍为

$$
\log\mathrm N\mathfrak d(\alpha_n)
\le r(N+1/N)n^2+o(n^2).
\tag{17}
$$

清分母后可以假设 $q$ 为整数；一个固定的额外有理缩放只影响 $O_q(n)$ 项。

式 (17) 来自逐项 LCM 清整，以及对 $p>n$、$p^2>N(n-1)$ 的素数将后部行、列分别乘以 $p$ 的局部清整。主项的有理整数清分母费用是

$$
2n\vartheta(n)+
2\sum_{n<p\le Nn}(n-p/N)\log p
=(N+1/N)n^2+o(n^2).
$$

其余小素数、高次素数幂和固定坏素数纳入低阶项；再乘域次数 $r$。

指定关系下，已有 Gram 界只给 $-(\log4)n^2+o(n^2)$ 的实处对数上界。其他嵌入可由式 (2)、(8) 给 $O_q(n)$ 上界。这个合账尚无负主项。

对于原 $N=12$ 矩阵，在可能的非零关系方向上（此时 $q_1+q_5\ne0$），基线已证明

$$
\liminf n^{-2}\log\mathrm N\mathfrak d(\alpha_n)\ge48/13.
\tag{18}
$$

这是下界。新的指定实处衰减超过 $48/13$ 仍不足以自动完成证明；还须把同一方向、同一阶数的完整分母上界与全部嵌入一起结算。

第 5 节的惯性论证只控制精确零点。它不提供 $|\det A_n|$ 的更强衰减，不提供有限素数处约消，也不把式 (18) 变为上界。

## 8. 保留全部符号的 $N=12$ 诊断

写原周期序列为

$$
U_q=aU_A+\sqrt3\,bU_B,\qquad a=q_1+q_5,\quad b=q_1-q_5,
$$

其中

$$
U_A=(0,1,0,2,0,1,0,-1,0,-2,0,-1),\qquad
U_B=(0,0,1,0,1,0,0,0,-1,0,-1,0).
$$

相应周期为

$$
\xi_A=\frac43G,\qquad
\xi_B=\frac38L(2,\chi_{-3}),\qquad
\rho=\frac{\xi_A}{\xi_B}.
$$


令 $P_n,Q_n$ 分别为由 $U_A,U_B$ 按式 (1) 构造的有理矩阵，定义真实实数矩阵

$$
T_n=P_n-\rho Q_n.
\tag{19}
$$

它恰位于零周期的实方向。这里没有假设 $\rho/\sqrt3$ 为有理数。若原非零有理关系确实存在，则 $a\ne0$、$\sqrt3 b/a=-\rho$，因而 $A_n(q)=aT_n$。固定 $a$ 只改变行列式对数的线性项。

程序直接对式 (19) 使用 Arb 球算术计算行列式，保留所有符号和抵消，未使用四色逐项绝对值包络。下表为严格球包络中的展示小数：

| $n$ | $-n^{-2}\log|\det T_n|$ | 行列式符号 |
|---:|---:|---:|
| 20 | 2.796552452616534 | 负 |
| 60 | 2.911118924786524 | 正 |
| 120 | 2.941104068947815 | 负 |
| 240 | 2.956270176593840 | 正 |

每个所列行列式的球包络均不含零，所用精度为 $1000+30n$ 比特。完整包络保存在 signed_probe_results.json。

这些有限阶数据没有达到 $48/13\approx3.6923076923$ 所提示的必要渐近尺度。但它们既不证明极限存在，也不排除稀疏子列的额外抵消，更不是任何关于未知有理关系存在性的数值证据。它们不能代替所需的全阶相位定理。

## 9. 核验与交付

一般量词由第 2–6 节的证明承担。配套程序检查：

1. 奇、偶模数下的周期、零均值、Frobenius 系数身份及有限截断矩阵身份；
2. 包含奇异首块的精确有理 Schur 更新、秩一半正定增量与核配对；
3. 有理差分在整数平移轨道上的留数望远镜恒等式；
4. 用 Hurwitz zeta 与单位根二重对数两条数值路径核对各嵌入周期的归一化；
5. 第 8 节真实有符号矩阵的严格球包络。

有限检查不证明一般非零性、不估计奇异阶的最后位置、不证明主猜想。新稿保持与基线原矩阵完全相同的定义。

## 10. 来源与继承关系

- 原自然矩阵、完整有限处上界：[five-routes-20261009 阅读稿](https://github.com/proffitteoy/Lobachevsky/blob/c1415b65b05e3f5e670587fd0ad5226419b377ad/research/routes/five-routes-20261009/REPORT_READABLE_ZH.md)。
- 完整 regulator 谱与显式下界：[general-regulator-20261007 阅读稿](https://github.com/proffitteoy/Lobachevsky/blob/c1415b65b05e3f5e670587fd0ad5226419b377ad/research/routes/general-regulator-20261007/REPORT_READABLE_ZH.md)。
- 原 $N=12$ 的 $48/13$ 分母下界：[GENERAL_BLOCKS_READABLE_ZH.md](https://github.com/proffitteoy/Lobachevsky/blob/c1415b65b05e3f5e670587fd0ad5226419b377ad/research/routes/natural-rational-kernel-20261018/GENERAL_BLOCKS_READABLE_ZH.md)。
- 逐项逐点绝对值方法边界：[METHOD_LIMIT_READABLE_ZH.md](https://github.com/proffitteoy/Lobachevsky/blob/c1415b65b05e3f5e670587fd0ad5226419b377ad/research/routes/natural-rational-kernel-20261018/METHOD_LIMIT_READABLE_ZH.md)。
- Dirichlet $L$ 级数、Euler 乘积及 $\Re s>1$ 无零点：NIST DLMF [§25.15](https://dlmf.nist.gov/25.15)。
- 周期序列的有限 Fourier 变换：NIST DLMF [§27.10](https://dlmf.nist.gov/27.10)。

本稿新增的证明环节是第 3 节的统一定号尾部与第 4–6 节的“有限支撑核排除—单调 Schur 补—一般充分大阶非零性”论证。它继承完整 regulator 非退化，但没有把全向量非零性改写为指定坐标单射性。

