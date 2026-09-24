# N=12 完整论证稿：已完成的证明链与保留的算术缺口

更新：2026-09-24。**本稿不是 N=12 无理性的完整证明。** 它把现有结果接成一条从 Milnor 猜想 B 到明确待证命题的完整论证链，保留最后一步为“缺口 G”。其中“提交稿证明”表示原报告给出全阶推导；本仓库本次只复核了包内清单和有限证书，并未对所有全阶解析论证作独立同行审稿。

主要来源：[精确约化](N12_REDUCTION.md)、[矩阵算术原报告](../history/submissions/2026-09-24/N12_MATRIX_ARITHMETIC_2026-09-24.md)、[完成性原报告](../history/submissions/2026-09-24/N12_COMPLETION_ATTEMPT_2026-09-24.md)、[Route 2 结构阅读版](../history/submissions/2026-09-24/N12_ROUTE2_STRUCTURAL_RESULTS_2026-09-24_READABLE.md)（[原稿](../history/submissions/2026-09-24/N12_ROUTE2_STRUCTURAL_RESULTS_2026-09-24.md)）、[无逆矩阵递推阅读版](../history/submissions/2026-09-24/N12_INVERSE_FREE_RECURRENCE_2026-09-24_READABLE.md)（[原稿](../history/submissions/2026-09-24/N12_INVERSE_FREE_RECURRENCE_2026-09-24.md)）。后两份的原 ZIP 和提取包见[历史提交库](../history/README.md)与[实验索引](../experiments/README.md)。

## 1. 原命题到两个指定特殊值

令

$$
\Lambda(\theta)=-\int_0^\theta\log|2\sin u|\,du,\quad
G=L(2,\chi_{-4}),\quad K=L(2,\chi_{-3})>0.
$$

已核对的精确公式给出

$$
\Lambda(\pi/12)=G/3+3\sqrt3K/32,\qquad
\Lambda(5\pi/12)=G/3-3\sqrt3K/32.
$$

这里从 $(G,\sqrt3K)$ 到两个 $\Lambda$ 值的矩阵系数属于 $\mathbb Q$，行列式非零。令 $r=G/(\sqrt3K)$，则两个 $\Lambda$ 值在 $\mathbb Q$ 上线性无关，当且仅当 $r\notin\mathbb Q$。

再令

$$
a_k=\frac1{k^3\binom{2k}{k}^2\binom{3k}{k}},\quad
F(x)=\sum_{k\ge1}a_kx^k,\quad
\tau=2-\sqrt3,\quad \sigma=\tau^{-1}=2+\sqrt3,\quad
\mu(t)=1-4t+t^2.
$$

取

$$
X_1(t)=12(t^3-t),\quad X_2(t)=27t^3(t^2+2t-1),\quad
\delta(t)=(t^{-1}-t)/2,\quad \theta_x=x\,d/dx,
$$

$$
H_1(t)=[(7+3\delta)\theta_x-(2+\delta)]F(X_1(t)),\qquad
H_2(t)=[(81+51\delta)\theta_x-(27+16\delta)]F(X_2(t)).
$$

算子先作用于 $F$，再代入 $X_i(t)$；表面上的 $t^{-1}$ 在乘积中消去。由于 $\delta(\tau)=\sqrt3$，这与[精确约化](N12_REDUCTION.md)中的 Sun–Zhou 2025, arXiv:2506.01865v3, Theorem 1.2(b) 两个级数一致。记 $S_i=H_i(\tau)$。其给出的特殊值为

$$
S_1=\frac56(9\sqrt3K-16G),\qquad
S_2=135\left(G-\frac{11}{16}\sqrt3K\right).
$$

仓库已由交错级数证明 $S_2<0$，故比值有定义；有理 Möbius 变换给出

$$
\boxed{N=12\text{ 猜想 B}\ \Longleftrightarrow\
S_1/S_2\notin\mathbb Q.}\tag{1}
$$

这个约化没有使用一般代数系数可逆变换来传递 $\mathbb Q$-线性无关性。

## 2. 整数形式与原商度量

对 $d\ge2$，令 $q=(a,b)^T\in\mathbb Z^2$，三个 $U_i\in\mathbb Q[t]$ 的次数至多 $d-2$，并要求

$$
P_0=\mu U_0,\quad P_1=a+\mu U_1,\quad P_2=b+\mu U_2,\quad
W=P_0+P_1H_1+P_2H_2=O(t^d).
$$

由于 $\mu(\tau)=0$，有 $W(\tau)=aS_1+bS_2=s^Tq$，其中 $s=(S_1,S_2)^T$。这说明被控制的形式确实属于**指定的**两个特殊值。

按辅助权重 $(6,246,92502)$、目标矩阵 $D=\operatorname{diag}(41^2,15417^2)$，令 $G_d$ 为满足消失条件的最小加权平方成本的二维商矩阵。矩阵算术报告证明每个整数目标可提升；允许先求有理辅助系数，再乘以其分母最小公倍数 $g$，按目标公因数 $g$ 归一化。这样不把 $gS_i$ 错认成原目标，也不把原矩阵的巨大最大子式 gcd 重复计入二维指数收益。

Route 2 原报告令 $f_{i,n}=[t^n](H_i/\mu)$，$\mathsf F_d=(f_{i,n})_{0\le n<d,\,i=1,2}$。以 $H_0=1$、$w=(6,246,92502)$、下三角 Toeplitz 矩阵 $T_d$ 定义

$$
Q_d=\sum_{i=0}^2w_i^{-2}T_d(H_i)T_d(H_i)^T,\quad
\eta=1/36+1/246^2,\quad
B_d=Q_d-\eta e_{d-1}e_{d-1}^T.
$$

原报告 §§2–4 给出全阶等式和统一界

$$
G_d=D+\mathsf F_d^TB_d^{-1}\mathsf F_d,\qquad
\delta_0I_d\preceq B_d\preceq I_d/12,\quad
\delta_0=\frac{3481}{8975304}. \tag{2}
$$

除以 $\mu$ 是在 $\mathbb Q[[t]]/(t^d)$ 中的可逆行变换；此处只用它保持约束集合，并未把它称为整数幺模变换。Schur 更新精确揭示了原 $G_d$ 的逐阶增量通常不定，故不能假定 $G_d$ 单调。

## 3. 无逆矩阵的等价度量与合法提升

第二份新稿定义

$$
A_d=D+12\mathsf F_d^T\mathsf F_d
=D+12\sum_{n=0}^{d-1}f_nf_n^T,\qquad
f_n=(f_{1,n},f_{2,n})^T. \tag{3}
$$

由 (2) 得到对**所有** $d\ge2$ 和实向量 $q$ 成立的矩阵序比较

$$
A_d\preceq G_d\preceq \kappa A_d,\qquad
\kappa=(12\delta_0)^{-1}
=\frac{8975304}{41772}<215. \tag{4}
$$

此外 $A_{d+1}-A_d=12f_df_d^T\succeq0$。Route 2 的单调伴随度量
$\widehat G_d=D+\mathsf F_d^TQ_d^{-1}\mathsf F_d$ 也满足
$A_d\preceq\widehat G_d\preceq3A_d$；研究整数最小值时可直接使用 (3)。

(4) 还对应一个显式原 Type-I 提升。令 $y_n=q^Tf_n$，
$T=\sum_{n=0}^{d-2}y_nt^n$，$z=(12/59)y_{d-1}$，取

$$
U_0=-T+zt^{d-2},\qquad U_1=zt^{d-2},\qquad U_2=0. \tag{5}
$$

利用 $H_1(0)=-1$、$H_1'(0)=-59/12$，直接核查 $W=O(t^d)$。
第二份新稿 §3 证明该提升的完整加权平方成本 $E_d(q)\le\kappa q^TA_dq$。对本原整数 $q$ 清辅助分母后的目标 gcd 正是清分母因子，故原 Hardy 估计可用在这个合法形式上：

$$
|s^Tq|\le C_H\sqrt\kappa\,\tau^d\sqrt{q^TA_dq},
\qquad C_H=\sqrt{\frac5{1-\tau^2}}. \tag{6}
$$

这是一条全阶的**上界**，并不自动证明 $s^Tq\ne0$。

## 4. 秩一渐近与二维面积

两份新稿从 $\tau$ 处的简单极点得到

$$
f_n=\frac{\sigma^{n+1}}{2\sqrt3}s+e_n,\qquad
\|e_n\|=O(\rho^{-n}),\quad \rho=21/20. \tag{7}
$$

解析余项的显式边界及收敛圆验证见 Route 2 原稿 §11；数值 FFT 只是事后诊断。第二份新稿 §4 对 (3) 完成平方，给出

$$
A_d=c_d(s+\epsilon_d)(s+\epsilon_d)^T+R_d,\quad
c_d=\frac{\sigma^{2d}-1}{1-\tau^2},\quad
\epsilon_d=O((\tau/\rho)^d),
$$

$$
R_d\succeq D,\quad R_d\longrightarrow
R_\infty=D+12\sum_{n\ge0}e_ne_n^T\succ0.
$$

因此

$$
\tau^{2d}A_d\to\frac{ss^T}{1-\tau^2},\qquad
\tau^{2d}\det A_d\to
\frac{s^T\operatorname{adj}(R_\infty)s}{1-\tau^2}>0. \tag{8}
$$

特别地，$\sqrt{\det A_d}\asymp\sigma^d$。这是二维格面积的增长，单独并不能排除一个有界的整数最短方向。原 $G_d$ 的对应秩一极限与谱因子常数在 Route 2 原稿 §§5–6；使用 (8) 已足够说明以下完成接口。

## 5. 固定维数递推究竟完成了什么

原母级数满足提交稿逐系数验证的微分方程

$$
(108-x)\theta_x^3F-162\theta_x^2F+78\theta_xF-12F=x. \tag{9}
$$

第二份新稿 §§5–7 经两个多项式拉回，给出只用有理数与阶数 $n$ 的 40 维系数状态
$x_{n+1}=T(n)x_n$（$n\ge7$），并以对称平方的 820 个坐标加上 $A_d$ 的 3 个独立矩阵元，构造维数至多 823 的线性有理递推。该结论针对新度量 $A_d$；没有声称原 $G_d$、Schur 余量或谱因子常数也满足同一固定维数递推。

这使每个有限阶输入可由有理初值与有限记忆产生，但它本身不判断增长主模态 $s$ 的斜率是否有理。对照多项式对象的比值严格有理，仍有相同类型的单调 Gram 与递推结构；因此一般结构不足以排除一个固定关系方向。

## 6. 条件性完成定理与缺口 G

定义指定对象的整数第一最小值

$$
m_d=\min_{0\ne q\in\mathbb Z^2}q^TA_dq
=\min_{(a,b)\ne(0,0)}
\left(41^2a^2+15417^2b^2+
12\sum_{n=0}^{d-1}(af_{1,n}+bf_{2,n})^2\right). \tag{10}
$$

它逐阶单调。由 (7)，对每个固定 $q\ne0$，若 $s^Tq=0$，则
$q^TA_dq$ 有界；若 $s^Tq\ne0$，则该能量趋于无穷。
又因 $A_d\succeq D\succ0$，有界能量的整数向量只能落在有限集。
所以得到一个**精确等价**：

$$
\boxed{m_d\to+\infty\quad\Longleftrightarrow\quad
\forall\,0\ne q\in\mathbb Z^2,\ s^Tq\ne0
\quad\Longleftrightarrow\quad S_1/S_2\notin\mathbb Q.} \tag{11}
$$

(11) 是证明接口，不是对左端的独立证明；把它倒用会循环论证。

若将来用不预设右端的算术论证证明 $m_d\to\infty$，取 $A_d$
在 $\mathbb Z^2$ 上的 Gauss 约化基 $q_{1,d},q_{2,d}$。
第一长度平方为 $m_d$；由二维约化角度界及 (8)，第二长度
$\ell_{2,d}\ll\sigma^d/\sqrt{m_d}$。由 (6)，两个独立整数目标的
认证上界同时为 $O(m_d^{-1/2})\to0$。若 $S_1/S_2=P/Q\in\mathbb Q$
且 $Q>0$，任一非零整数形式的绝对值至少为 $|S_2|/Q$；
两个独立目标不可能都为零，于是矛盾。这就是缺口 G 一旦补上后的完整收尾。

**缺口 G（仍未解决）：** 必须仅用指定的 $H_1,H_2$ 的特殊系数、算术或解析结构，而不预设 $S_1/S_2$ 无理，证明 (10) 的 $m_d\to+\infty$；或者直接在同一无限子列构造两个独立整数目标且认证上界共同趋零；或者给出实际非零并趋零的单方向族。现有 40 维递推、823 维线性系统、秩一极限、单调性及 $d\le40$ 精确证书均没有完成这一步。

## 7. 已完成的有限／全尾部证书及证据等级

Route 2 提交稿 §8 以 $m_{40}$ 的精确有限证书推出：每个整数
$d\ge40$，原 $G_d$ 的两组 Gauss 目标独立，两个 Hardy 认证上界
均严格小于 $7/10000$。这是**固定常数的全尾部上界**，不是趋零；
它也不能替代已有的 $10^{60}$ 有限高度无关系证书。

本机本轮核对两份独立 Markdown 与 ZIP 内正文的 SHA-256 一致，并在
未运行验证器前核对 Route 2 清单 25 项、递推包清单 18 项全部匹配。
在另一个暂存副本运行 Route 2 的 verify_delivery.py、
recurrence_obstruction.py 和递推包的 verify_continuation.py 均通过。
验证器会重写若干暂存结果 JSON；归档使用的是重新从原 ZIP 提取、
清单全匹配的干净副本。有限复核和提交稿中的全阶证明须分开引用；
没有独立重跑 GMP 全量重建、可选 SymPy 消元、外部论文核查或
对全部全阶论证逐式审稿。

## 8. 向一般 $N$ 推广时可直接使用的抽象接口

下述引理不依赖 $N=12$ 的具体二元形式。设目标向量
$s_N\in\mathbb R^r$，有理系数向量 $f_{N,n}\in\mathbb Q^r$，
$D_N\succ0$，且

$$
f_{N,n}=c_ns_N+e_n,\qquad |c_n|\to\infty,\quad
\sum_{n\ge0}\|e_n\|^2<\infty.
$$

置 $A_{N,d}=D_N+\sum_{n<d}f_{N,n}f_{N,n}^T$。同第 6 节逐个固定
整数向量和有限集论证可得

$$
\min_{0\ne q\in\mathbb Z^r}q^TA_{N,d}q\to\infty
\quad\Longleftrightarrow\quad
s_N\text{ 的 }r\text{ 个分量在 }\mathbb Q\text{ 上线性无关}. \tag{12}
$$

因此 (12) 给一般 $N$ 一个精确的**待攻算术接口**，没有自行证明任一
$N$ 的无关性。要把它变成 Milnor 猜想 B 的证明，还需对每个 $N$
分别建立：与原 $\Lambda(\pi j/N)$ 的**有理系数**等价约化；
实际适用的有理递推／整数目标提升；同一无限族的上界；
以及不借助目标结论的整数最小值逃逸机制。$N=12$ 的 Sun–Zhou
两个特殊值与 40 维状态并不能直接推广为所有分母的定理。


一般 $N$ 的另一条实际推进线见[圆分路线状态](GLOBAL_CYCLOTOMIC_CURRENT_STATE.md)。后续两轮已对旧固定余量逐点取模证书证明禁阻，并为全部分母建立每阶正规的正滤波构造；其满维子式／误差判据量趋零仍未证。这条路线不预设先解决本稿的 $N=12$ 缺口，也没有填补上述缺口 G。

[角色调节子并行路线](GLOBAL_CYCLOTOMIC_CURRENT_STATE.md)另有模 $p$ 幂类满维与固定嵌入的实对数渐近；两者之间仍缺针对标准单位代表的分离定理。它不改变本稿式 (11) 的等价性，也不填补缺口 G。
