# 自然周期矩阵路线续推：整体围道、共轭渐近与大素数费用

> 阅读维护：2026-10-20。来源：[逐字节原件](../REPORT_ZH.md)。本页保留完整正文，仅规范数学分隔符和迁移链接；证明与历史复核的归属不变。缺附件的链接指向本路线的交付边界，不代表附件已经提供。


日期：2026-10-18。固定基线：c1415b65b05e3f5e670587fd0ad5226419b377ad。最近一次只读查询确认该提交仍为仓库默认分支最新提交。

## 本轮结论

本轮继续原线路④，没有将上一轮的一般非零性定理视为主猜想完成。新增四项结果：

1. **新的全阶实处上界。** 对原自然分析矩阵、每个 $N\ge3$ 和固定实方向 $q\ne0$，若 $a_*$ 为最小非零 Fourier 频率，则
   $\limsup n^{-2}\log|\det\mathcal M_n|\le-\log4-(a_*+1)\log(a_*+1)+a_*\log a_*$。
   统一保证率为 $\log16$；这是整体虚轴积分及显式一维加权平衡问题给出的结果。
2. **原首主块的精确相位分解。** 对 $N=12$ 的归一化零周期方向，原辅助数精确满足 $\det A_n=2^nL_{n-1}^2\det H_{n-1}\det C_n$。这里 $H$ 正定、$\log\det H_m=-(\log16)m^2+o(m^2)$，$C_n$ 实对称且范数不超过 $1$，$L_m=10(m+1)^3$。首行、首列的全部抵消已包含在 $C_n$ 中。
3. **非零周期嵌入的双侧渐近。** 对每个 $\xi_\sigma\ne0$ 的嵌入，
   $\sigma(\det A_n)=C_\sigma(-\xi_\sigma)^n n^{-\kappa_\sigma}(1+o(1))$，其中 $C_\sigma\ne0$，$\kappa_\sigma\in\mathbb Z_{\ge0}$。证明覆盖无限算子有核的情况；这些嵌入的 $n^2$ 费用精确为零。
4. **大素数的精确有限认证。** 对固定有理方向 $(q_1,q_5)=(-7,17)$，五个阶数的 979 个“阶数—素数”对全部没有首层约消。仅 $p>n$ 的真实分母费用在 $n=320$ 已为约 $19.6751981435n^2$。这是该固定方向的有限结论，不外推至未知关系方向。

## 主猜想状态

Milnor 猜想 B 的无条件证明仍未完成。对于 $N=12$ 的可能关系方向，新的保证率与已知分母下界之间仍有正差 $48/13-\log16$。完整有限处上界仍未得到足够改善；精确相位因子 $\det C_n$ 尚未取得足以收尾的全阶定量界。

具体地，令 $d_n=n^{-2}\log N\mathfrak d(\det A_n)$、$\gamma_n=-n^{-2}\log|\det C_n|$，本轮证明原完整范数预算为 $d_n-\log16-\gamma_n+o(1)$。若只使用现有完整上界 $145/6$，一个充分的严格二次相位保证率须超过 $145/6-\log16\approx21.39407794$。更低的充分门槛必须伴随同一子列上的较小完整费用上界，或直接证明两项的联合预算为负。

本轮各一般命题由下文证明承担，不由有限数值外推。整包保留了局部精确算术、Arb 球积分、含核模型以及明确标为非区间认证的高精度能量诊断。

## 文件与核验

- CONTINUATION_SETUP_ZH.md：原矩阵定义、全部嵌入、完整 regulator 的 Fourier 证明与整数范数原则。
- CONTINUATION_CONTOUR_ZH.md：整体围道身份、显式平衡密度、精确能量常数、返回原首主块的证明。
- CONTINUATION_PHASE_ZH.md：关系方向上的恒符号权、正 Gram 因子、首行首列的多项式控制以及原范数的精确相位预算。
- CONTINUATION_ARCHIMEDEAN_ZH.md：迹类性、全纯特征向量尾部、奇异 Schur 补及双侧渐近。
- CONTINUATION_FINITE_PLACES_ZH.md：局部清整矩阵、分裂／惰性素数处理、真实费用表。
- check_continuation.py：2112 项精确元素比较、51 项精确范数赋值核对、12 项严格球积分核对，以及消失阶 $0,1,2,3$ 对应 $\kappa=1,3,5,7$ 的含核模型。
- probe_large_primes.py：五个阶数的大素数剩余域秩。
- check_energy.py：平衡密度质量、一次矩和能量常数的高精度浮点诊断。该文件不称区间认证。
- check_phase.py：新增 6 项严格 Gram／边框球积分核验，以及原零周期方向到 $n=240$ 的严格相位因子数值区间。复用上一轮原行列式区间，并明确计入归一化方向的固定倍数。

建议原仓库接入路径：research/routes/natural-contour-archimedean-20261018/。本次未把研究结果直接改写为 MAIN 的无条件证明。



---

## 原对象、全部嵌入与整数范数原则

本节统一各篇的记号，补出接入原猜想所需的已知代数与 Fourier 桥梁。后面的新定理均作用于这里定义的原辅助数。

### 1. 原自然周期矩阵

固定 $N\ge3$，令
$I_N=\{1\le a<N/2:(a,N)=1\}$、$r=\varphi(N)/2$、
$\zeta=e^{2\pi i/N}$、$K_N=\mathbb Q(\zeta+\zeta^{-1})$。
对固定 $0\ne q\in\mathbb Q^{I_N}$，定义

$$
\nu_k=\frac{\zeta^k-\zeta^{-k}}{\zeta-\zeta^{-1}}\in K_N,
\qquad U_q(k)=\sum_{a\in I_N}q_a\nu_{ak},
\qquad S_j(t)=\sum_{k=1}^{t}\frac{U_q(k)}{k^j}.
$$


$U_q$ 是非零的零均值 $N$ 周期序列。非零性可由不同正弦频率的离散 Fourier 独立性得到。
原矩阵 $A_n\in M_n(K_N)$ 的下标是 $0\le i,j<n$，元素为

$$
(A_n)_{ij}=\begin{cases}
-S_2(Ni),&i=j,\\
\big(S_1(Nj)-S_1(Ni)\big)/(N(j-i)),&i\ne j.
\end{cases}
\tag{1}
$$


特别地，原点元素恒为零。这里没有删除首行、首列，没有用新的小行列式替换原辅助数 $\alpha_n=\det A_n$。

对每个实嵌入 $\sigma:K_N\hookrightarrow\mathbb R$，只对代数系数作共轭，定义

$$
\xi_\sigma=\sum_{k\ge1}\frac{\sigma(U_q(k))}{k^2},\qquad
\mathcal M_{\sigma,n}(i,j)=\sum_{k\ge1}
\frac{\sigma(U_q(k))}{(k+Ni)(k+Nj)}.
$$


这些级数绝对收敛。周期平移与部分分式分解给精确身份

$$
\boxed{\sigma(A_n)=\mathcal M_{\sigma,n}-\xi_\sigma I_n.}
\tag{2}
$$


对角线上使用 $\sum u(k)/(k+Ni)^2=\xi-S_2(Ni)$；非对角线上使用
$((k+Ni)(k+Nj))^{-1}=((k+Ni)^{-1}-(k+Nj)^{-1})/(N(j-i))$。
一次分母的级数由零均值周期性按 Dirichlet 意义收敛，平移仍成立。

采用 $\Lambda(\theta)=-\int_0^\theta\log|2\sin t|dt$，其绝对收敛 Fourier 级数给

$$
\xi_{\mathrm{id}}=
rac2{\sin(2\pi/N)}
\sum_{a\in I_N}q_a\Lambda(\pi a/N).
\tag{3}
$$


因此，假定目标有理关系成立时，指定实嵌入的 $A_n$ 等于分析矩阵 $\mathcal M_n$。式 (3) 没有允许把未知超越周期当作代数数作 Galois 共轭。

### 2. 完整 regulator 保证至少一个周期嵌入不为零

这一已知桥梁来自原仓库的 [完整 regulator 报告](https://github.com/proffitteoy/Lobachevsky/blob/c1415b65b05e3f5e670587fd0ad5226419b377ad/research/routes/general-regulator-20261007/REPORT_READABLE_ZH.md)。为便于独立阅读，下面给出证明。

令 $d(a)=\sum_{k\ge1}\sin(2\pi ak/N)/k^2$，并在 $I_N$ 上定义 $R_N=(d(ab))_{a,b}$。实嵌入 $\sigma_b$ 对应 $\zeta\mapsto\zeta^b$，故

$$
\xi_{\sigma_b}=\frac{(R_Nq)_b}{\sin(2\pi b/N)}.
\tag{4}
$$


在单位群 $G_N$ 上取任意奇 Dirichlet 特征 $\chi$，令其本原诱导特征为 $\chi^*$，导子为 $f\mid N$，并记 $M=N/f$。
对额外的素数条件作包含排除，Gauss 和给

$$
\sum_{a\in G_N}\chi(a)d(a)
=-\frac{i\tau(\chi^*)}{M}L(2,\overline{\chi^*})
\prod_{\substack{p\mid N\\p\nmid f}}(1-p\chi^*(p)).
\tag{5}
$$


具体地，对 $D=\prod_{p\mid N,p\nmid f}p$ 的每个因子 $d$，先令 $a=db$。
相应有限指数和只在 $M/d\mid k$ 时不为零，值为
$(M/d)\chi^*(d)\tau(\chi^*)\overline{\chi^*}(k/(M/d))$。
再对 $k^{-2}$ 求和得到式 (5)；奇性把正弦和变成 Gauss 和的 $1/i$ 倍。

各因子均不为零。并且 $|\tau(\chi^*)|=\sqrt f$、
$|L(2,\overline{\chi^*})|\ge\prod_p(1+p^{-2})^{-1}=\pi^2/15$，所以式 (5) 的绝对值至少为
$\pi^2 f^{3/2}\prod_{p\mid N,p\nmid f}(p-1)/(15N)$。
奇导子满足 $f\ge3$，从而这个下界至少是 $\pi^2\sqrt3/(5N)$。

把 $q$ 奇延拓到 $G_N$。有限群上的 Fourier 变换将矩阵 $(d(ab))$ 化为这些乘子再复合一个反演置换；限制到半群代表 $I_N$ 后，乘子除以 $2$。因此

$$
\boxed{\|R_Nq\|_2\ge\frac{\pi^2\sqrt3}{10N}\|q\|_2.}
\tag{6}
$$


式 (4)、(6) 保证至少存在一个固定嵌入满足
$|\xi_\sigma|\ge\pi^2\sqrt3\|q\|_2/(10N\sqrt r)>0$。
这只排除了所有嵌入的周期同时为零，并未排除某一个指定实嵌入的周期为零；因此它没有直接证明 Milnor 猜想 B。

### 3. 真正需要闭合的整数范数

对 $0\ne\alpha\in K_N$，记
$\mathfrak d(\alpha)=\{x\in\mathcal O_{K_N}:x\alpha\in\mathcal O_{K_N}\}$。
则 $\mathfrak d(\alpha)$ 是整分母理想，$(\alpha)\mathfrak d(\alpha)$ 是非零整理想。因此

$$
\boxed{N\mathfrak d(\alpha)\prod_\sigma|\sigma(\alpha)|
=N\big((\alpha)\mathfrak d(\alpha)\big)\in\mathbb Z_{\ge1}.}
\tag{7}
$$


原路线必须在同一非零 $\alpha_n=\det A_n$ 上，使式 (7) 左端小于 $1$。只估计一个实嵌入、只核算部分素数，或者把真实分母的下界当作可用上界，都不能完成此步骤。

原 [全有限处报告](https://github.com/proffitteoy/Lobachevsky/blob/c1415b65b05e3f5e670587fd0ad5226419b377ad/research/routes/n12-full-certificate-20261013/REPORT_ZH.md) 的 $N=12$ 完整费用上界为 $\log N\mathfrak d(\alpha_n)\le(145/6)n^2+o_q(n^2)$。
原 [全阶局部块报告](https://github.com/proffitteoy/Lobachevsky/blob/c1415b65b05e3f5e670587fd0ad5226419b377ad/research/routes/natural-rational-kernel-20261018/GENERAL_BLOCKS_READABLE_ZH.md) 对可能关系方向证明了 $\liminf n^{-2}\log N\mathfrak d(\alpha_n)\ge48/13$。
本轮保持这两种界的方向不变。



---

## 线路④续推：非零周期嵌入的精确行列式渐近

日期：2026-10-18。沿用提交 c1415b65b05e3f5e670587fd0ad5226419b377ad 的原自然周期矩阵。本文不声称已经完成主猜想。

### 1. 定理

设 $u(k)$ 为非零实 $N$ 周期序列，一周期和为零。令
$W(t)=\sum_{k\ge1}u(k)t^{k-1}$，它是实系数有理函数，在实闭区间 $[0,1]$ 的某个复邻域内全纯。定义

$$
M_{ij}=\sum_{k\ge1}\frac{u(k)}{(k+Ni)(k+Nj)}
=\int_0^1\int_0^1x^{Ni}y^{Nj}W(xy)\,dx\,dy.
$$


对任意固定实数 $\lambda\ne0$，令 $A_n=M_n-\lambda I_n$。则存在 $C\in\mathbb R\setminus\{0\}$ 和非负整数 $\kappa$，使

$$
\boxed{\det A_n=C(-\lambda)^n n^{-\kappa}(1+o(1)).}
\tag{1}
$$


若 $\lambda$ 不是无限算子 $M$ 的特征值，则 $\kappa=0$。若对应特征空间维数为 $m>0$，则可以选择该特征空间的基，使下文全纯函数 $g_1,\ldots,g_m$ 在 $1$ 的零点阶数是互异的非负整数 $\ell_1<\cdots<\ell_m$，并且

$$
\kappa=2\sum_{j=1}^m\ell_j+m.
\tag{2}
$$


特别地，式 (1) 同时给出最终非零性和
$\log|\det A_n|=n\log|\lambda|-\kappa\log n+O(1)$。

证明实际上只要求 $u$ 的部分和有界，且其生成函数在 $[0,1]$ 的复邻域内全纯；有限支撑序列也满足这些条件。周期零均值是本项目中的应用情形。

### 2. $M$ 是迹类算子

设 $a_k=\sum_{h=1}^ku(h)$，则 $|a_k|\le C_u$。在 $\ell^2(\mathbb N_0)$ 中记
$f_k=((k+Ni)^{-1})_{i\ge0}$。

积分比较给出

$$
\|f_k\|^2\le k^{-2}+(Nk)^{-1},\qquad
\|f_k-f_{k+1}\|^2\le k^{-4}+(3Nk^3)^{-1}.
$$


因此秩至多二的差满足迹范数界

$$
\|f_k\otimes f_k-f_{k+1}\otimes f_{k+1}\|_1
\le(\|f_k\|+\|f_{k+1}\|)\|f_k-f_{k+1}\|
=O_N(k^{-2}).
$$


对有限和 Abel 变换，再让边界项 $a_K f_K\otimes f_K$ 在迹范数下趋零，得到

$$
M=\sum_{k\ge1}a_k(f_k\otimes f_k-f_{k+1}\otimes f_{k+1}),
$$


右端绝对收敛于迹范数。这证明了迹类性。逐元素 Abel 界还给
$|M_{ij}|\le C_u/((1+Ni)(1+Nj))$。

### 3. 非零特征值对应的向量具有多项式尾部

若 $Mv=\lambda v$，定义

$$
F_v(y)=\sum_{i\ge0}v_i y^{Ni},\qquad
g_v(x)=\int_0^1W(xy)F_v(y)\,dy.
$$


对 $0\le y<1$ 有 $|F_v(y)|\le\|v\|_2(1-y^{2N})^{-1/2}$，右侧可积。由 $W$ 在 $[0,1]$ 附近全纯可知，$g_v$ 在 $[0,1]$ 的一个复邻域内全纯，且

$$
\lambda v_j=\int_0^1x^{Nj}g_v(x)\,dx.
\tag{3}
$$


求和与积分交换由上述可积上界保证。若 $g_v$ 在 $1$ 附近恒为零，恒等定理给 $g_v$ 在 $[0,1]$ 全部为零；式 (3) 与 $\lambda\ne0$ 随即给 $v=0$。

因此 $v\mapsto g_v$ 在有限维特征空间上单射。按在 $1$ 的零点阶数对该有限维全纯函数空间作消元，得到一组基 $v^{(1)},\ldots,v^{(m)}$，其对应 $g_i$ 的首项为
$g_i(x)=b_i(1-x)^{\ell_i}+O((1-x)^{\ell_i+1})$，其中 $b_i\ne0$，$\ell_i$ 两两不同。

Beta 积分给

$$
v^{(i)}_j=c_i j^{-\ell_i-1}(1+O(j^{-1})),\qquad
c_i=\frac{b_i\ell_i!}{\lambda N^{\ell_i+1}}\ne0.
\tag{4}
$$


尾部 Gram 矩阵 $G_n=(\sum_{j\ge n}v^{(i)}_jv^{(h)}_j)_{i,h}$ 因而满足

$$
G_n=D_n(H+O(n^{-1}))D_n,
\quad D_n=\operatorname{diag}(c_i n^{-\ell_i-1/2}),
\quad H_{ih}=\frac1{\ell_i+\ell_h+1}.
\tag{5}
$$


矩阵 $H$ 是互异单项式 $t^{\ell_i}$ 在 $L^2[0,1]$ 中的正定 Gram 矩阵。于是

$$
\det G_n\sim\left(\prod_i c_i^2\right)\det H\,n^{-\kappa},
\qquad \kappa=2\sum_i\ell_i+m.
\tag{6}
$$


### 4. 固定尾块的 Schur 补

令 $\varepsilon=\operatorname{sgn}\lambda$，$B=\varepsilon M-|\lambda|I$。由逐元素界，存在固定 $L$ 使 $\|P_{\ge L}MP_{\ge L}\|<|\lambda|/2$，故尾部 $H_\infty=P_{\ge L}BP_{\ge L}\le-\delta I$，可取 $\delta=|\lambda|/2$。
在前 $L$ 个坐标与其余坐标之间分块，定义有限和无限 Schur 补

$$
S_n=D-C_nH_n^{-1}C_n^{\mathsf T},\qquad
S_\infty=D-C_\infty H_\infty^{-1}C_\infty^{\mathsf T}.
$$


有限尾部 $H_n$ 继承相同的负定下界。由块消元有
$S_n\preceq S_{n+1}\preceq S_\infty$。记 $E_n=S_\infty-S_n\succeq0$。

为了同时控制奇异的 $S_\infty$，按三个区域 $[0,L)$、$[L,n)$、$[n,\infty)$ 对 $B$ 分块。令

$$
K_n=H_{\ge n}-Y_n^{\mathsf T}H_n^{-1}Y_n,
\qquad V_n=X_n-C_nH_n^{-1}Y_n.
$$


此处 $X_n$ 是第一与第三区域之间的块，$Y_n$ 是第二与第三区域之间的块。精确身份为

$$
K_n\le-\delta I,\qquad E_n=-V_nK_n^{-1}V_n^{\mathsf T}.
\tag{7}
$$


逐元素估计给
$\|X_n\|=O(n^{-1/2})$、$\|Y_n\|=O(n^{-1/2})$、$\|M_{\ge n}\|=O(n^{-1})$。因而

$$
\|E_n\|=O(n^{-1}),\qquad K_n=-|\lambda|I+O(n^{-1}).
\tag{8}
$$


无限 Schur 核与 $\ker B$ 同构。如果 $z_i$ 是特征向量 $v^{(i)}$ 的前 $L$ 个坐标，由无限核方程和尾部消元，

$$
z_i^{\mathsf T}E_nz_h
=-\langle P_{\ge n}v^{(i)},K_nP_{\ge n}v^{(h)}\rangle.
\tag{9}
$$


因此在 $\ker S_\infty$ 上，$E_n$ 的行列式与 $|\lambda|^m\det G_n$ 相差一个趋于非零常数的固定换基因子，再乘 $1+O(n^{-1})$。这里是二次型比较，能控制不同消失阶数，不能只以一个未经相对化的 $O(n^{-2})$ 误差替代。

### 5. 奇异 Schur 核与非核方向之间的误差

在 $\ker S_\infty$ 与其正交补之间分块。无限 Schur 补在正交补上为可逆矩阵 $S_0$，于是

$$
S_n=\begin{pmatrix}
-E_{00}&-E_{01}\\
-E_{10}&S_0-E_{11}
\end{pmatrix}.
$$


由式 (5)、(9)，$E_{00}$ 对充分大 $n$ 正定。因为 $E_n\succeq0$，其 Schur 不等式给
$E_{10}E_{00}^{-1}E_{01}\preceq E_{11}$。故

$$
\left\|E_{00}^{-1/2}E_{01}(S_0-E_{11})^{-1}E_{10}E_{00}^{-1/2}\right\|
=O(n^{-1}).
$$


这证明 $S_n$ 的小 Schur 块为 $-E_{00}$ 的相对 $I+O(n^{-1})$ 扰动，并且

$$
\det S_n=C_S n^{-\kappa}(1+o(1)),\qquad C_S\ne0.
\tag{10}
$$


若核为零，直接由 $S_n\to S_\infty$ 得到式 (10)，取 $\kappa=0$。

### 6. 尾部 Fredholm 行列式

$M$ 为迹类，故尾部压缩在迹范数下收敛。有限尾块的归一化行列式满足

$$
\frac{\det H_n}{(-|\lambda|)^{n-L}}
\longrightarrow
\det\left(I-\frac\varepsilon{|\lambda|}P_{\ge L}MP_{\ge L}\right)\ne0.
$$


此处也可直接验证收敛与非零性：令 $T=\varepsilon P_{\ge L}MP_{\ge L}/|\lambda|$，则 $\|T\|<1/2$，而 $\log\det(I-T_n)=-\sum_{k\ge1}\operatorname{tr}(T_n^k)/k$。各项按迹范数收敛，且由 $\|T_n^k\|_1\le\|T\|_1 2^{1-k}$ 一致可求和，故对数趋于有限实数。结合 $\det B_n=\det H_n\det S_n$ 和 $\det A_n=\varepsilon^n\det B_n$，得到定理 (1)。

### 7. 对原自然矩阵的应用

本节回到 $q\in\mathbb Q^{I_N}$、$A_n(q)\in M_n(K_N)$ 的原项目设置。

对每个满足 $\xi_\sigma\ne0$ 的实嵌入，将 $u(k)=\sigma(U_q(k))$、$\lambda=\xi_\sigma$ 代入，即得

$$
\sigma(\det A_n)=C_\sigma(-\xi_\sigma)^n n^{-\kappa_\sigma}(1+o(1)).
\tag{11}
$$


[完整 regulator 非退化](https://github.com/proffitteoy/Lobachevsky/blob/c1415b65b05e3f5e670587fd0ad5226419b377ad/research/routes/general-regulator-20261007/REPORT_READABLE_ZH.md)已保证至少有一个这样的嵌入。所以一般充分大阶非零性也由本定理推出。令 $Z(q)=\{\sigma:\xi_\sigma=0\}$，则

$$
\log\left|\mathrm N_{K_N/\mathbb Q}(\det A_n)\right|
=\sum_{\sigma\in Z(q)}\log|\det\mathcal M_{\sigma,n}|
+n\sum_{\sigma\notin Z(q)}\log|\xi_\sigma|
-\left(\sum_{\sigma\notin Z(q)}\kappa_\sigma\right)\log n+O_q(1).
\tag{12}
$$


因此非零周期嵌入在 $n^2$ 尺度上的费用精确为零，既没有遗漏增长，也没有隐藏的二次指数收缩。主猜想的缺口集中在零周期嵌入的真实行列式和完整分母上；本定理没有估计 $\xi_\sigma=0$ 的情形。

### 8. 有限核验设计

除了原自然矩阵，必须检查无限算子确实有核的模型。取 $f_j=(1/(i+j+1))_{i\ge0}$。对 $d\ge0$，令 $v=\sum_{j=0}^d(-1)^j\binom dj f_j$，并设
$a_j=(-1)^j\binom dj/\langle f_j,v\rangle$。
于是 $M=\sum_{j=0}^d a_j f_j\otimes f_j$ 满足 $Mv=v$，对应 $g_v(x)=(1-x)^d$。只要另行核对特征值 $1$ 为单重，定理预测 $\kappa=2d+1$。

这些有限秩模型具有完全独立的低维行列式公式，可核验奇异无限 Schur 补中的幂次；它们不承担一般定理的证明。



---

## 线路④续推：整体虚轴积分与精确的 $\log16$ 解析率

日期：2026-10-18。原矩阵基线：Lobachevsky 提交 c1415b65b05e3f5e670587fd0ad5226419b377ad。结论作用于原自然矩阵，不把新的分母下界当作上界；主猜想仍未闭合。

### 1. 结论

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

### 2. 整个周期和的虚轴表示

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

### 3. 单重 Cauchy 积分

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

### 4. 化为一维加权能量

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

### 5. 平衡测度的显式解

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


#### 5.1 正性、质量及变分条件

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

#### 5.2 极值常数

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

### 6. 缺一个节点的子式具有同一二次上界

后文需要从 $\{1,\ldots,m+1\}$ 中删去任意一个节点，且行、列删去位置可以不同。对纯 Hermitian Gram 行列式，Cauchy 积分仍为式 (6) 的同型式。

先考察行列使用相同节点集的情形。与 $\{1,\ldots,m\}$ 相比，至多用节点 $m+1$ 替换某个 $1\le r\le m$。Vandermonde 的比值是 $\binom m{r-1}$，故其对数为 $O(m)$，统一于删除位置；删除 $m+1$ 时比值为 $1$。外场差由
$m^{-1}\log(((1+1/m)^2+t^2)/((r/m)^2+t^2))$
给出，绝对值不超过 $O(\log m/m)$，同样统一于 $t\in\mathbb R$ 和 $r$。

因此所有这样的主 Gram 子式都满足 $-c(a)m^2+o(m^2)$ 的统一对数上界。
行列删除位置不同时，对式 (5) 使用 Cauchy–Schwarz，得到对应两个主 Gram 行列式几何平均的上界。所以全部所需交叉子式也满足同一统一二次上界。

### 7. 返回原来含下标零的矩阵

记 $\mathcal M_n=\begin{pmatrix}\xi&b^{\mathsf T}\\b&T\end{pmatrix}$，其中 $T$ 使用下标 $1,\ldots,n-1$。无须假设 $T$ 可逆，精确展开为

$$
\det\mathcal M_n=\xi\det T-b^{\mathsf T}\operatorname{adj}(T)b.
$$


$\xi$ 与各 $b_j$ 都有只依赖固定 $N,q$ 的统一绝对值上界。
$\det T$ 使用第 3–5 节；伴随矩阵的每个元素使用第 6 节。至多 $(n-1)^2+1$ 项以及固定系数只贡献 $o(n^2)$。
这就得到原首主块的式 (1)，并且完全避免了在虚轴积分中错误地使用 $x_0=0$。

### 8. 与完整范数合账

对于 $N=12$ 的任何可能非零有理关系，$q_1\ne0$，所以 $a_*=1$。本稿把同一自然矩阵的指定实处保证率从 $239/100$ 提高到 $\log16$。

结合已知真实分母下界，仍有

$$
\frac{48}{13}-\log16>0.
$$


配套《非零周期嵌入的精确行列式渐近》证明另一嵌入没有二次指数费用或收缩。因此，本稿的虚轴绝对值证书仍不能得到整数范数小于 $1$。式 (13) 已给出该指数权虚轴包络的准确能量值，继续只优化这个外场不会提高该包络的二次率。

配套《覆盖原首主块的精确相位分解》进一步把 $N=12$ 原行列式分成此准确 Gram 因子与一个实对称压缩的行列式；其后者仍未被定量控制到足够强的全阶尺度。完整分母上界也未达到所需门槛。本文不声称完成 Milnor 猜想 B。

### 9. 证据与范围

配套程序在 $N=3,5,8,12$、包含变号方向的十二个矩阵元素上，以 Arb 球积分核对式 (4) 与原有限和／周期定义。无限积分尾部使用
$(Q/s_N)e^{-\theta_*T}/(\theta_*T^2)$ 控制。
有限检查只核对归一化与恒等式；式 (1) 的一般量词和精确常数由以上证明承担。



---

## 线路④续推：覆盖原首主块的精确相位分解

日期：2026-10-18。对象是原 $N=12$ 自然周期矩阵。本文给出相位与正 Gram 因子的精确分解，不声称已取得收尾所需的相位下界。

### 1. 关系方向上的虚轴权恒为负

记 $\xi_A=\sum_{k\ge1}U_A(k)/k^2$、$\xi_B=\sum_{k\ge1}U_B(k)/k^2$，采用配套有限处报告中的两个整数周期。频率 $1,5$ 的周期值分别是

$$
\xi_1=\xi_A+\sqrt3\xi_B,\qquad
\xi_5=\xi_A-\sqrt3\xi_B.
$$


下面的粗界完全由有理数计算与 Abel 求和得到：

$$
\frac65<\xi_A<\frac54,\qquad
\frac14<\xi_B<\frac3{10}.
\tag{1}
$$


事实上，取第一周期的部分和
$s_A=1+2/9+1/25-1/49-2/81-1/121$、
$s_B=1/4+1/16-1/64-1/100$。
两个周期的前缀和分别位于 $[0,4]$、$[0,2]$，周期终点均为零，所以
$s_A\le\xi_A\le s_A+4/169$、
$s_B\le\xi_B\le s_B+2/169$。
这四个有理端点立即推出式 (1)。

由 $5/3<\sqrt3<2$ 可得 $\xi_5>0$，并且

$$
2<R:=\frac{\xi_1}{\xi_5}<3.
\tag{2}
$$


其中 $R>2$ 等价于 $3\sqrt3\xi_B>\xi_A$，$R<3$ 等价于 $2\sqrt3\xi_B<\xi_A$；式 (1) 严格保证这两式。

任何非零关系 $q_1\xi_1+q_5\xi_5=0$ 都可归一化为 $q=(-1,R)$。如果原关系是有理关系，这次归一化也使用有理数；它使行列式乘上一个固定有理数的 $n$ 次幂，所有 $n^2$ 费用不变。

取 $t=\pi|y|/6$。配套虚轴表示中的权为 $\mu(y)=-w(y)$，其中

$$
w(y)=2\frac{\sinh(5t)-R\sinh t}{\sinh(6t)}>0.
\tag{3}
$$


原点按连续延拓解释。由于 $\sinh(5t)\ge5\sinh t$ 且
$(1-e^{-10t})/(1-e^{-12t})\ge5/6$，有全局双侧比较

$$
\boxed{\frac{5-R}{3}e^{-\pi|y|/6}\le w(y)\le2e^{-\pi|y|/6}.}
\tag{4}
$$


这一步不需要先知道 $R$ 是有理数。它对由实际两个周期确定的唯一实零周期方向成立。

### 2. 正 Gram 矩阵可以直接写出

令 $x_i=12i$、$f_i(y)=(x_i+iy)^{-1}$，$1\le i\le m$；取 Hilbert 内积
$\langle f,g\rangle_w=\tfrac12\int_{\mathbb R}w(y)f(y)\overline{g(y)}dy$。
定义

$$
H_m(i,j)=\langle f_i,f_j\rangle_w.
\tag{5}
$$


由于 $w>0$、各 $f_i$ 线性无关，$H_m$ 正定。偶性使其元素为实数。
同时定义收敛的周期和
$F(x)=\sum_{k\ge1}u(k)/(k+x)$，其中 $u=-\nu_k+R\nu_{5k}$。
周期平移和正弦的一次 Fourier 和给

$$
F(12i)=F_0-S_1(12i),\qquad F_0=\frac\pi6(R-5)=-\frac\pi2w(0).
\tag{6}
$$


这里的一次 Fourier 和也可从
$\sum_{k\ge1}r^ke^{ik\theta}/k=-\log(1-re^{i\theta})$
取虚部、令 $r\uparrow1$ 并用 Dirichlet 收敛得到。
对整体周期函数作与配套报告相同的围道积分，只保留一个线性分母，得到
$F(x)=-\tfrac12\int w(y)/(x+iy)dy$，$x>0$；右边界积分仍为 $O(1/x)$，故没有额外边界项。
利用两个线性分母的部分分式分解，得完全显式的公式

$$
\boxed{H_m(i,j)=\frac{S_1(12i)+S_1(12j)-2F_0}{12(i+j)}.}
\tag{7}
$$


式 (4) 与正 Gram 积分的单调性，以及配套报告对同一指数权的精确能量计算，给出

$$
\boxed{\log\det H_m=-(\log16)m^2+o(m^2).}
\tag{8}
$$


比较常数的 $m$ 次幂只影响 $O(m)$。所以式 (8) 是此正 Gram 因子的双侧渐近。

### 3. 正下标子块中的相位是一个对称压缩

记原分析矩阵的正下标子块为 $M_m^+=\mathcal M_{[1,m]}$。整体围道恒等式给

$$
M_m^+(i,j)=-\frac12\int_{\mathbb R}w(y)f_i(y)f_j(y)dy.
$$


令

$$
T_m=-H_m^{-1/2}M_m^+H_m^{-1/2}.
\tag{9}
$$


它是实对称矩阵。把 $f_i$ 按 $H_m^{-1/2}$ 正交化后，$T_m$ 是复共轭这一反酉等距映射在该有限维空间上的压缩。等价地，对任意复系数向量，直接用 Cauchy–Schwarz 即可证明 $\|T_m\|\le1$。
因此其特征值位于 $[-1,1]$，并有

$$
|\det M_m^+|=\det H_m\,|\det T_m|.
\tag{10}
$$


正 Gram 因子的准确率并不决定式 (10) 左端的准确率；全部额外相位收缩都在 $\det T_m$ 中。

### 4. 原下标零的边框只有多项式归一化费用

现在令 $n=m+1$。原关系成立时 $\mathcal M_{00}=0$，所以原矩阵就是

$$
A_n=\begin{pmatrix}0&b^{\mathsf T}\\b&M_m^+\end{pmatrix},
\qquad b_i=\frac{S_1(12i)}{12i}.
\tag{11}
$$


关键在于证明 $c_m=H_m^{-1/2}b$ 不会引入新的二次指数费用。事实上有统一的多项式界

$$
\boxed{\|c_m\|_2\le10(m+1)^3.}
\tag{12}
$$


证明如下。对 $g=\sum d_if_i$ 定义 $L(g)=\sum d_ib_i$。利用式 (6) 及
$\operatorname{PV}\int w(y)f_i(y)/(iy)dy=-\int w(y)f_i(y)/x_i\,dy$，得到

$$
L(g)=F_0g(0)-\frac12\operatorname{PV}\int_{\mathbb R}\frac{w(y)g(y)}{iy}\,dy.
\tag{13}
$$


在 $[-1,1]$ 上，记
$Q_m(y)=\prod_{i=1}^m(1+iy/(12i))$，$p(y)=Q_m(y)g(y)$。
$p$ 是次数至多 $m-1$ 的复系数多项式，且

$$
1\le|Q_m(y)|\le D:=e^{\pi^2/1728},\qquad
\left|\frac{Q'_m(y)}{Q_m(y)}\right|\le\frac1{12}\sum_{i=1}^m\frac1i.
$$


取 $w_* =\min_{[-1,1]}w$。则
$\|p\|_{L^2[-1,1]}\le D\sqrt{2/w_*}\,\|g\|_w$。
由 Legendre 多项式的点值界
$\|p\|_\infty\le(m/\sqrt2)\|p\|_2$
和 Markov 不等式
$\|p'\|_\infty\le(m-1)^2\|p\|_\infty$
得到

$$
|g(0)|\le\frac{D}{\sqrt{w_*}}m\|g\|_w,\qquad
\sup_{[-1,1]}|g'|\le\frac{D}{\sqrt{w_*}}\frac{13}{12}m^3\|g\|_w.
\tag{14}
$$


复系数的 Markov 界由在导数极值点旋转相位并取实部，立即归结到实多项式的界。Legendre 点值界来自正交展开与 $|P_j(y)|\le1$。

在式 (13) 的内区间上，偶性允许把 $g(y)$ 换成 $g(y)-g(0)$，故这一部分由 $\max w\cdot\sup|g'|$ 控制。外区间用 Cauchy–Schwarz，得到

$$
|L(g)|\le\left[
\frac{D}{\sqrt{w_*}}\left(|F_0|+\frac{13}{12}\max_{[-1,1]}w\right)m^3
+\sqrt{\frac12\int_{|y|>1}\frac{w(y)}{y^2}dy}
\right]\|g\|_w.
$$


由 $2<R<3$ 与式 (4)，有 $w_*>1/3$、$\max w\le2$、$|F_0|<\pi/2$。另外 $D\sqrt3<9/5$，上式的平方根项不超过 $\sqrt2$。整个系数小于 $10(m+1)^3$。
有限维 Riesz 表示给 $\|L\|=\|H_m^{-1/2}b\|_2$，从而证明式 (12)。

### 5. 原辅助数的完整相位因子

令 $L_m=10(m+1)^3$，定义 $n$ 阶实对称矩阵

$$
\boxed{C_n=\frac12
\begin{pmatrix}
0&c_m^{\mathsf T}/L_m\\
c_m/L_m&-T_m
\end{pmatrix}.}
\tag{15}
$$


式 (12)、$\|T_m\|\le1$ 给 $\|C_n\|\le1$。两次合同变换得到精确身份

$$
\boxed{\det A_n=2^nL_m^2\det H_m\det C_n.}
\tag{16}
$$


首行、首列已包含在 $C_n$ 中，没有遗漏边框内部的进一步抵消。式 (8)、$\log L_m=O(\log n)$ 随即给

$$
-\frac1{n^2}\log|\det A_n|
=\log16-\frac1{n^2}\log|\det C_n|+o(1).
\tag{17}
$$


若发生零行列式，按扩展实数解释；在假定非零有理关系的设置中，配套的非零嵌入渐近定理保证原代数辅助数充分大阶非零。

### 6. 同一个代数辅助数的精确范数预算

假定 $q=(-1,R)$ 为非零有理关系方向，记 $\alpha_n=\det A_n\in\mathbb Q(\sqrt3)$。
另一实嵌入的周期不为零：它等于 $(R-1)\xi_A+(R+1)\sqrt3\xi_B>0$，也可由完整 regulator 非退化得出。因此配套嵌入定理控制其行列式对数为 $O(n+\log n)$。
于是令

$$
d_n=\frac{\log N\mathfrak d(\alpha_n)}{n^2},\qquad
\gamma_n=-\frac{\log|\det C_n|}{n^2}\ge0,
$$


就有原完整预算恒等式

$$
\boxed{\frac1{n^2}\log\left(N\mathfrak d(\alpha_n)
\left|N_{\mathbb Q(\sqrt3)/\mathbb Q}(\alpha_n)\right|\right)
=d_n-\log16-\gamma_n+o(1).}
\tag{18}
$$


$C_n,H_m$ 只用于分析原 $\alpha_n$；没有把这些含有 $\pi$ 的归一化矩阵另当成代数辅助数取范数。

已有 $\liminf d_n\ge48/13$，所以任何无限成功子列都要求总额外相位至少支付 $48/13-\log16\approx0.91971897$ 的二次差额；若要以严格负的二次预算收尾，还必须留出严格正余量，并与同一子列上的完整费用上界配对。临界二次系数相等时，仍须另行核算低阶项，不能从本式推出矛盾。
若只使用现有上界 $\limsup d_n\le145/6$，一个充分的收尾条件是同一无限子列上
$\liminf\gamma_n>145/6-\log16$；本文没有证明这一条件。

仅有 $\operatorname{spec}(C_n)\subset[-1,1]$ 只保证 $\gamma_n\ge0$，不能给出上述严格正预算。因此式 (18) 完全定位了原矩阵还需要的新相位定理，同时保留了完整有限处费用，未完成主猜想。

### 7. 独立球算术检查与有限相位值

程序另外核对了三个正 Gram 元素与三个边框元素的积分公式，全部使用 Arb 区间积分及显式指数尾界，与有限周期和的独立计算区间重叠。对 $n=20,60$，还通过 $b^{\mathsf T}H^{-1}b$ 独立核对了多项式边框界。

以下采用由实际周期确定的实方向 $q=(-1,R)$，没有假定其为有理方向。显示值是严格 Arb 区间的十进制概览；完整区间保存在 phase_checks.json。

| $n$ | $-n^{-2}\log|\det A_n|$ | $-n^{-2}\log\det H_{n-1}$ | $\gamma_n$ |
|---:|---:|---:|---:|
| 20 | 2.778954441888443 | 2.573652036501647 | 0.296408673983074 |
| 60 | 2.905252921210494 | 2.706322391733547 | 0.218586104030535 |
| 120 | 2.938171067159800 | 2.739488448121607 | 0.206773437254156 |
| 240 | 2.954803675699833 | 2.756051667223182 | 0.202290972488116 |

各行满足精确关系
$-\log|\det A_n|/n^2=-\log\det H_{n-1}/n^2+\gamma_n-(n\log2+2\log L_{n-1})/n^2$。
本次归一化与上一轮 $u=U_A-(\xi_A/\xi_B)U_B$ 的实零方向相差一个固定正倍数，程序已将该倍数的 $n$ 次幂计入原行列式。
这些有限值不证明 $\gamma_n$ 的极限，不证明全部阶数的相位上界，也不证明线路④不可能成功。



---

## 线路④续推：大素数费用的直接认证

日期：2026-10-18。对象始终是原 $N=12$ 自然周期矩阵。本文给出一个局部判据及固定方向的有限阶精确结果；不将这些结果外推成未知关系方向的渐近定理。

### 1. 清整后的精确剩余矩阵

先清除固定有理方向的共同分母，取 $a,b\in\mathbb Z$，写 $u=aU_A+\sqrt3bU_B$，其中
$U_A=(0,1,0,2,0,1,0,-1,0,-2,0,-1)$、
$U_B=(0,0,1,0,1,0,0,0,-1,0,-1,0)$，下标从零开始。若不预先清分母，以下只用于 $a,b$ 均为 $p$ 整数的素数；固定方向的清分母仅改变 $O_q(n)$ 的对数费用。

固定素数 $p>n$，满足 $p\nmid6$、$p^2>12(n-1)$、$p\le12(n-1)$。令
$h=\lceil p/12\rceil$、$E=\operatorname{diag}(1,\ldots,1,p,\ldots,p)$，其中前 $h$ 个对角元为 $1$。记 $B=EA_nE$。

对每个 $\mathfrak p\mid p$，矩阵 $B$ 都在 $\mathfrak p$ 处整，且以下公式在相应剩余域中成立。令

$$
T_{d,p}(v)=\sum_{k=1}^v\frac{u(pk)}{k^d},\qquad v_j=\lfloor12j/p\rfloor.
$$


则

$$
B_{ij}\equiv
\begin{cases}
(A_n)_{ij},&i,j<h,\\
T_{1,p}(v_j)/(12(j-i)),&i<h\le j,\\
-T_{2,p}(v_i),&i=j\ge h,\\
0,&i,j\ge h,\ i\ne j.
\end{cases}
\tag{1}
$$


下三角由对称性补齐。证明直接提取有限和中被 $p$ 整除的分母：头块只涉及小于 $p$ 的整数；跨块只保留 $S_1$ 的一层 $p^{-1}$；尾部对角只保留 $S_2$ 的一层 $p^{-2}$。$p>n$ 使不同下标之差都是 $p$ 单位，$p^2>12(n-1)$ 排除高次分母。

若式 (1) 在 $\mathfrak p$ 上可逆，则

$$
v_{\mathfrak p}(\det A_n)=-2(n-h).
\tag{2}
$$


若它在 $p$ 上方的每个剩余域中都可逆，$p$ 对真实分母理想对数的贡献便恰为
$4(n-h)\log p$，因为 $[\mathbb Q(\sqrt3):\mathbb Q]=2$。

分裂素数使用 $\sqrt3$ 的两个模 $p$ 根分别检查。惰性素数在 $\mathbb F_{p^2}$ 中检查；程序将 $x+y\sqrt3$ 的乘法表示为二维 $\mathbb F_p$ 线性变换，所得 $2n$ 阶矩阵秩为原剩余域矩阵秩的两倍。

### 2. 固定方向的精确结果

取 $(a,b)=(10,-24)$，即 $(q_1,q_5)=(-7,17)$。这个有理方向没有被假定为实际周期关系，也不与上一轮的实零周期方向混用。

下列全部素数均通过两个分支或惰性剩余域的可逆性检查：

| $n$ | 检查的 $n<p\le12(n-1)$ 素数数目 | 有约消的素数数目 | 已认证的大素数费用除以 $n^2$ |
|---:|---:|---:|---:|
| 20 | 41 | 0 | 17.200195222853775 |
| 40 | 79 | 0 | 18.671633232552214 |
| 80 | 139 | 0 | 19.010013053941400 |
| 160 | 255 | 0 | 19.549798231584408 |
| 320 | 465 | 0 | 19.675198143475370 |

总计为 979 个“阶数—素数”对；不同阶数之间允许重复素数。矩阵秩及局部赋值是有限域精确计算，表中的对数值只作十进制展示。

最后一列的精确定义为

$$
\frac1{n^2}\sum_{n<p\le12(n-1)}4\left(n-\left\lceil\frac p{12}\right\rceil\right)\log p.
\tag{3}
$$


它是这些素数的实际贡献，也是该固定方向完整分母对数的一个下界。没有把未检查的素数算作零费用。

### 3. 独立核对

在较小阶数 $n=4,5,6,8$，程序先用有理数完整重建原矩阵的两个系数部分，再直接乘清整对角矩阵，与式 (1) 逐元素比较。另以 $2n$ 阶有理矩阵直接计算代数行列式的范数，核对每个全部分支可逆素数的赋值确为式 (2) 之和。

精确局部结果与独立核对见 large_prime_probe_results.json、large_prime_probe_large_results.json、continuation_checks.json。程序只在首层可逆时宣称赋值精确；首层不满秩时不把秩亏直接当成完整 Smith 赋值。

### 4. 对最终证明的限制

这些有限结果显示，至少在此固定方向和所列阶数，大素数区间承担了远高于旧 $48/13$ 渐近下界所见部分的费用。但它们不证明所有阶数都有同样比例，不控制未知关系方向的全部大素数，也不证明线路④不可能成功。

最终整数范数反证仍须在同一个假定关系方向、同一阶数或同一无限子列上，将实际相位衰减与完整有限处上界配对。本轮的新 $\log16$ 解析证书与现有完整费用尚不能完成这一配对。

