# 线路⑥研究推进：关系敏感积分源、整数延拓与 CDT 全处预算

日期：2026 年 10 月 18 日。

仓库基线：[proffitteoy/Lobachevsky，提交 c1415b65b05e3f5e670587fd0ad5226419b377ad](https://github.com/proffitteoy/Lobachevsky/tree/c1415b65b05e3f5e670587fd0ad5226419b377ad)。

**结论状态：本稿没有完成 Milnor 猜想 B 的无条件证明。** 本轮沿线路⑥完成了若干一般分母的严格推导，其中包括一个真实感知原关系的新积分源、实际整数返回词、共同全纯叶的存在性和覆盖全部有限处的明确分母证书。但尚未证明足够的全局解析收益；最简四维函数包在本稿使用的两套分母证书下，甚至被一个无条件同秩函数包严格排除。下面将这些事实与仍待证明的全局命题分别写清。

本稿中的“本轮推导”表示本次研究中给出了证明，不表示已经经过外部同行评审或完成文献优先权调查。原高三矩 Source 的推论以固定提交中的实际重构恒等式为输入；新的二重对数积分源则给出独立的完整推导。没有改动原仓库的主证明，也没有将下述条件定理登记为猜想已证。

## 0.1 原目标与严格量词

对于任意 \(N\ge3\)，令

\[
I_N=\{1\le a<N/2:\gcd(a,N)=1\},
\qquad
\mathcal V_N(q)=\sum_{a\in I_N}q_a\Lambda(\pi a/N).
\]

必须证明

\[
\forall N\ge3,\quad
\forall q\in\mathbb Q^{I_N},\quad
\mathcal V_N(q)=0\Longrightarrow q=0.
\]

这与原问题的维数等式等价。全部有限方向的数值试验、单个模数、某一条实际配对非零，都不能替代这里的两个全称量词。

## 0.2 本轮已经完成什么

| 对象 | 已证明的结果 | 适用范围 |
|---|---|---|
| 直接周期积分 \(G_q\) | 原关系恰消去 \(1\) 处真实对数分支 | 任意 \(N\ge3\)、任意原有理方向 |
| \(G_q\) 的全局拉回 | 用所有 \(0\)、\(1\) 原像处的实际整数返回条件给出充要判据 | 任意避开活跃圆分点的全纯圆盘映射 |
| 实际延拓 | 中心交换子给第二个普通原点叶；关系下存在连接两个原点叶和原支 \(1\) 叶的共同全纯圆盘 | 定性存在，不含容量下界 |
| 原四维函数包 | 严格秩 \(4\)，全部有限处证书，费用 \(17/8\) 与 \(191/96\) | 两套写明的共同分母类型 |
| 四维证书限制 | 任意合法映射上有无条件同秩、同费用积分基线 | 排除上述证书的负预算，不排除新的实际约消 |
| 扩大后的直接周期包 | 严格秩 \(r=t+4\)，明确一般费用 \(\tau(r)\) | \(t\) 为非零带符号系数的个数 |
| 原高三矩 Source | 保留参数 jet 的源对 Hermite 隔离 | 固定提交的实际规范源逆像 |
| 原 Source 检测 | 固定非零实际探针下的有效有限导子下降 | 探针非零与截止仍未认证 |
| 原完整反射返回 | 有理微分输出若在任意有限局部分歧覆盖上单值，则恒为零 | 仅限指定的完整反射返回 |
| 原 raw 单源 | 坏素数的精确逐阶赋值、前缀主率及固定微分保持主率 | 已约分参数、非多项式单源输出 |

其中新积分源的整数词及共同叶结论，不能用于宣布仓库旧高维 Source 的 B 配对或 92 维运输已经完成。两套函数系统的定义、规范及费用在正文中分别保留。

## 0.3 新的关系敏感源与现在的明确终点

令 \(c_a=q_a,\ c_{-a}=-q_a,\ \alpha_b=\zeta_N^b\)，并置

\[
\begin{aligned}
F_q(z)&=\sum_b c_b\operatorname{Li}_2(\alpha_bz),&
C_q(z)&=\theta F_q(z),\\
G_q(z)&=\int_0^z\frac{F_q(t)}{1-t}\,dt,&
J_b(z)&=\int_0^z\frac{F_q(t)}{1-\alpha_bt}\,dt.
\end{aligned}
\]

有 \(F_q(1)=4i\mathcal V_N(q)\)。在原支 \(1\) 的邻域，

\[
G_q(z)=-4i\mathcal V_N(q)\log(1-z)+B_q(z),
\qquad B_q\in\mathcal O_1.
\]

因此这是一条真正从原关系到额外全纯性的桥梁。原四维包 \(\{1,C_q,F_q,G_q\}\) 的共同分母证书虽然完整，却在每个合法映射上都被 \(\{1,C_q,F_q,J_b\}\) 这个无条件同秩包支配，不能依靠这两张费用表产生矛盾。

继续加入全部活跃 \(J_b\) 后，得到严格独立的函数族

\[
\mathcal F_q=\{1,C_q,F_q\}\cup\{J_b:c_b\ne0\}\cup\{G_q\},
\qquad r=t+4.
\]

清除固定有理 \(q\) 的分母后，所有有限处可由正文的整数证书共同控制。对这一扩大族，本稿计算出

\[
\begin{aligned}
\tau_{\mathrm{LCM}}(r)&=3-\frac{14}{r^2},\\
\tau_{\mathrm{fine}}(r)&=
2-\frac{13}{r^2}
+\frac{2r-1}{r^2}\sum_{j=1}^{r-1}\frac1j.
\end{aligned}
\]

设 \(K=\mathbb Q(\zeta_N)\)，对每个嵌入 \(\sigma:K\hookrightarrow\mathbb C\) 选择同一函数族的实际合法映射 \(\phi_\sigma\)，并定义

\[
S_K=\frac1{[K:\mathbb Q]}\sum_\sigma\log|\phi_\sigma'(0)|,
\qquad
E_K=\frac1{[K:\mathbb Q]}\sum_\sigma
\iint_{\mathbb T^2}\log|\phi_\sigma(u)-\phi_\sigma(v)|\,d\mu(u)d\mu(v).
\]

这里每个复嵌入均计一次，\(\mu\) 为概率 Haar 测度。直接使用已发表的数域细型形式时，安全的最终目标是

\[
\boxed{
S_K>\max\{2,\tau_{\mathrm{fine}}(r)\},
\qquad
r\bigl(S_K-\tau_{\mathrm{fine}}(r)\bigr)>E_K.
}
\]

若能为每个非零假设关系方向构造满足这些条件的同一映射元组，CDT 即给矛盾。这一存在性与定量不等式在本稿中仍未证明。一个足够小的共同树形邻域保证合法性，却不给所需的导数和能量。

采用较粗的纯 LCM 费用时，同一映射上已有秩 \(r-1\) 的无条件函数包。比较两者，获胜还必须满足

\[
S_K>3+\frac{14}{r(r-1)}.
\]

所以“增加一个独立函数”本身不构成收尾。

## 0.4 阅读顺序与符号

正文 A 给出直接周期源的局部、全局和整数路径证明；其中 A.8 是新的关系敏感积分桥梁。正文 B 完整计算它的 CDT 费用及基线。正文 C、D、E 处理仓库原 Source 的谱检测、有限覆盖修复障碍与 raw 源费用。最后给出核验范围和仍未闭合的命题。

不同构造中的源系数必须区分：

- 直接周期源使用有符号的 \(c_b=\pm q_a\)。
- 原高三矩 Source 使用代数正弦权 \(c_q(r)\)。
- 正文 A 中 \(H_q=F_q/(1-z)\) 是直接商；正文 B 中无下标的 \(H\) 是三重对数基线。二者在各节重新定义，不能相互替代。
- 原 Source 的分母常记 \(M\)，新直接源常记 \(N\)；它们都量化到任意整数分母。

## 0.5 主要核对来源

- [项目问题与规范化](https://github.com/proffitteoy/Lobachevsky/blob/c1415b65b05e3f5e670587fd0ad5226419b377ad/docs/problem.md)。
- [当前证明地图](https://github.com/proffitteoy/Lobachevsky/blob/c1415b65b05e3f5e670587fd0ad5226419b377ad/research/structural-period/ACTIVE_PROOF_MAP_ZH.md)。
- [数学推进接口](https://github.com/proffitteoy/Lobachevsky/blob/c1415b65b05e3f5e670587fd0ad5226419b377ad/docs/research-main-direction-action.md)。
- Calegari–Dimitrov–Tang，[算术 holonomy 原论文](https://www.math.uchicago.edu/~fcale/papers/L2chi.pdf)，Theorem 2.5.1、Definition 6.0.1、Theorem 6.0.2、Proposition 2.9.3、Remark 8.2.42；并核对 [2026 年后续稿](https://arxiv.org/pdf/2510.04156) 的全处版本。
- NIST DLMF，[二重对数](https://dlmf.nist.gov/25.12)、[Gauss 和](https://dlmf.nist.gov/27.10)、[Dirichlet L 函数](https://dlmf.nist.gov/25.15)。

CDT 给出独立秩、共同解析映射及分母费用之间的不等式；本稿中函数的秩、显式费用、路径留数条件和证书之间的支配均在正文另行推导。文献中的定理不承担这些实际对象的验证。


## A. 直接周期源、整数 monodromy 与全局积分桥梁

日期：2026-10-18。本文是对直接圆分二重对数源及其一次积分扩张的独立全参数推导，供线路⑥主研究整合。它没有替代仓库原高三矩 Source 系统，也没有证明 Milnor 猜想 B。§8 构造一个真实感知原关系的对数分支源，完成其整数路径与共同叶存在性，并逐项核验相同费用的无条件基线。

已读项目输入：`README.md`、`docs/problem.md`、`research/status.md`、`proof/MAIN.md`、`proof/BLOCKER.md`、原 source 的 B 配对与原点修复阅读稿。文献基础为 NIST DLMF 的二重对数、Dirichlet 特征与 L 函数章节，以及 CDT 原文的亚纯延拓条件。各定理的推导在下文展开；没有以数值迹象代替证明。

### 1. 固定对象、系数域与目标值

固定整数 $N\ge3$，令 $G=(\mathbb Z/N\mathbb Z)^\times$、$I_N=\{1\le a<N/2:(a,N)=1\}$，取 $q=(q_a)_{a\in I_N}\in\mathbb Q^{I_N}\setminus\{0\}$。记 $B=I_N\cup(-I_N)$，其中 $b$ 使用区间 $(-N/2,N/2)$ 内的有符号代表，$c_a=q_a$、$c_{-a}=-q_a$，且 $\alpha_b=e^{2\pi i b/N}$。

在 $|z|<1$ 定义

$$
\begin{aligned}
F_q(z)&=\sum_{b\in B}c_b\operatorname{Li}_2(\alpha_bz)
=\sum_{n\ge1}\frac{s_n(q)}{n^2}z^n,\\
s_n(q)&=\sum_{b\in B}c_b\alpha_b^n,
\qquad K=\mathbb Q(\zeta_N).
\end{aligned}
$$

于是 $F_q\in K[[z]]$，且 $s_n$ 是周期 $N$、均值为零的非零周期序列。均值为零来自每个 $\alpha_b\ne1$；序列非零来自有限 Fourier 变换的单射性。将固定 $q$ 乘以一个整数后可令全部 $c_b\in\mathbb Z$；此时 $s_n\in\mathcal O_K$，$d_n^2$ 清除 $F_q$ 前 $n$ 项系数的分母，其中 $d_n=\operatorname{lcm}(1,\ldots,n)$。这里只声明共同分母上界，不声明它是真实最小分母。

在从单位圆盘接至 $z=1$ 的原支上，绝对收敛的二重对数级数给出

$$
F_q(1)=4i\sum_{a\in I_N}q_a\Lambda(\pi a/N).
\tag{1}
$$

所以目标关系恰为 $F_q(1)=0$。因为所有 $\alpha_b\ne1$，$z=1$ 本来就是 $F_q$ 的普通解析点。

### 2. 全部活跃根的局部分支：端点关系不改变它们

写 $\theta=z\,d/dz$。逐项求导并解析延拓得

$$
\begin{aligned}
\theta F_q(z)&=-\sum_{b\in B}c_b\log(1-\alpha_bz),\\
\theta^2F_q(z)&=R_q(z):=\sum_{b\in B}c_b\frac{\alpha_bz}{1-\alpha_bz}\in K(z).
\end{aligned}
\tag{2}
$$

称 $c_b\ne0$ 的 $b$ 为活跃指标，并令 $a_b=\alpha_b^{-1}$。各 $a_b$ 互异；$R_q$ 在 $a_b$ 的留数为 $-c_ba_b\ne0$，故 $R_q\ne0$。

在 $a_b$ 附近设 $t=1-\alpha_bz$。由 $d\operatorname{Li}_2(1-t)/dt=\log t/(1-t)$ 积分，得到

$$
F_q(z)=A_b(t)+c_b\bigl(t+O(t^2)\bigr)\log t,
\qquad A_b\in\mathcal O_0.
\tag{3}
$$

这里其他二重对数项均在该点全纯。对 $t=0$ 的一次正向局部绕行，

$$
(M_b-I)F_q=-2\pi i\,c_b\log(\alpha_bz),
\tag{4}
$$

右边使用在 $z=a_b$ 取值为零的局部对数。其右边是非零解析芽；局部 monodromy 因而非平凡且为无限阶。

**定理 1。** 任意非零 $q$ 的直接源 $F_q$ 有如下性质。

1. 每个活跃 $a_b$ 都是真正的对数分支点。
2. 原点 Taylor 级数的收敛半径恰为 $1$。
3. 任何有限代数覆盖都不能消除这些分支点。
4. 乘以非零有理函数、再加上单值亚纯函数，也不能消除活跃点的对数分支。

**证明。** 第一项由 (3) 或 (4) 得到。圆盘 $|z|<1$ 内全纯，且单位圆上至少有一个活跃分支点，因此半径恰为 $1$。有限覆盖在对应点具有有限局部次数 $e\ge1$，可取局部参数使 $t=u^ev(u)$、$v(0)\ne0$。式 (3) 中的对数项变为非零解析因子乘 $u^e e\log u$，仍然不是亚纯芽。非零有理函数在该点只有有限零阶或极阶；相乘仅改变 $u$ 的有限幂，不会使 $\log u$ 消失。单值亚纯加项没有局部变差，无法抵消 (4)。证毕。

所有结论均由 $q\ne0$ 独立推出。即使附加目标关系 $F_q(1)=0$，这些局部结论也保持。因此不能将“原值关系”直接替换成“自然二重对数源没有全局分支”。这项结论只约束本文固定的直接源及写明的操作，不排除新的积分核、Hadamard 变换或高维 Source。

### 3. $F_q/(1-z)$ 确实得到局部收益，但亚纯延拓叶不变

定义

$$
H_q(z)=\frac{F_q(z)}{1-z}=\sum_{n\ge0}h_nz^n,
\qquad h_n=\sum_{k=1}^{n}\frac{s_k(q)}{k^2}.
\tag{5}
$$

#### 3.1 原关系精确移除一个普通点上的简单极点

$H_q$ 在 $z=1$ 至多有简单极点，且该极点可去当且仅当 $F_q(1)=0$。这里的关系专属局部收益真实存在。

直接从 $0<a<N/2$ 的主值对数公式计算

$$
\begin{aligned}
F_q'(1)&=i\pi r_q,
\qquad r_q=\sum_{a\in I_N}q_a\left(1-\frac{2a}{N}\right)\in\mathbb Q,\\
F_q(1)=0&\Longrightarrow H_q(1)=-i\pi r_q.
\end{aligned}
\tag{6}
$$

证明使用 $1-e^{i\vartheta}=2\sin(\vartheta/2)e^{i(\vartheta/2-\pi/2)}$，因而
$\log(1-e^{i\vartheta})-\log(1-e^{-i\vartheta})=i(\vartheta-\pi)$，再代入 (2)。

若另有 $r_q=0$，则 $F_q$ 在 $1$ 至少二阶消失，$F_q/(1-z)^2$ 也全纯，且其值为 $R_q(1)/2\in K$。$r_q=0$ 是一个额外的有理线性条件，不能由目标关系自动推得。§7.1 进一步证明，对非零有理 $q$，$R_q(1)$ 恒不为零，因此这个二阶消失其实恰好为二阶。即使这两个条件同时成立，定理 1 的全部活跃分支仍然存在。

#### 3.2 系数收益是多项式阶，指数收敛率保持

对每个单位根 $\alpha\ne1$，利用有限周期分组，或者对 $\sum_{k>n}\alpha^k/k^2$ 作两次离散分部求和，有

$$
\sum_{k>n}\frac{\alpha^k}{k^2}
=\frac{\alpha^{n+1}}{(1-\alpha)n^2}+O_\alpha(n^{-3}).
\tag{7}
$$

因此对全部 $q$，

$$
h_n=F_q(1)+\frac{C_n(q)}{n^2}+O_{N,q}(n^{-3}),
\qquad C_n(q)=-\sum_{b\in B}\frac{c_b\alpha_b^{n+1}}{1-\alpha_b}.
\tag{8}
$$

$C_n$ 是非零周期序列：其 Fourier 系数 $-c_b\alpha_b/(1-\alpha_b)$ 至少一个非零。若假设 $F_q(1)=0$，便得到 $h_n=O(n^{-2})$，而且至少一条固定剩余类子列满足 $h_n=C_rn^{-2}+O(n^{-3})$、$C_r\ne0$。从而

$$
F_q(1)=0\Longrightarrow\limsup_{n\to\infty}|h_n|^{1/n}=1.
\tag{9}
$$

这与定理 1 的分支点计算一致：除以 $1-z$ 在所有 $a_b$ 都乘以非零解析因子，因此 $H_q$ 的 Taylor 收敛半径仍恰为 $1$。关系将系数从趋于常数改为多项式衰减，但没有提高该原点的指数收敛半径。

式 (7) 也可由 Hurwitz zeta 的周期分组严格取得。若 $\alpha^N=1$，则
$\sum_{k>n}\alpha^k/k^2=N^{-2}\sum_{j=1}^N\alpha^{n+j}\zeta(2,(n+j)/N)$；展开 $\zeta(2,x)=x^{-1}+(2x^2)^{-1}+O(x^{-3})$，并使用 $\sum_{j=1}^N\alpha^j=0$ 即得首项。进一步一阶展开给出所写余项。

#### 3.3 对 CDT 的准确含义

CDT 基础定理要求同一个解析映射下的芽延拓为单位圆盘上的**亚纯**函数。原来的简单极点已经属于允许的亚纯行为。乘以非零有理函数在亚纯函数范畴可逆，因此对任何非恒定解析映射 $\varphi$，在固定继续规范下

$$
F_q\circ\varphi\in\mathcal M(\mathbb D)
\quad\Longleftrightarrow\quad
H_q\circ\varphi\in\mathcal M(\mathbb D).
\tag{10}
$$

等式 (10) 只使用 $H_q=F_q/(1-z)$，不需要目标关系。即使 $\varphi$ 击中 $1$，两侧关系仍在亚纯函数域中成立。

所以此商确实提供局部全纯收益，却没有扩大 CDT 所需的亚纯延拓叶；不能只因普通点的极点可去而提高 CDT 的共同映射半径。这个结论也不排除某个另行构造的核对局部消失阶作有效使用；这样的构造还须独立证明其定量收益和算术费用。

### 4. 完整整数绕行群：端点返回与芽返回的严格区别

基点取 $z=1$，令

$$
x=\frac{\log z}{2\pi i},
\qquad y_b=\frac{\operatorname{Li}_2(\alpha_bz)}{(2\pi i)^2},
\qquad f_q=\sum_bc_by_b.
$$

基点的原支满足 $x(1)=0$。取绕原点的正向 meridian $M_0$，以及沿不绕原点的标准 stem 接至 $a_b$ 的正向 meridian $M_b$。由 (4)，它们在上述芽上的精确作用为

$$
\begin{array}{lll}
M_0x=x+1,& M_0y_b=y_b,\\
M_bx=x,& M_by_b=y_b-x-b/N,&M_by_d=y_d\ (d\ne b).
\end{array}
\tag{11}
$$

采用算子复合从右至左的约定，令 $C_b=M_0M_bM_0^{-1}M_b^{-1}$。直接代入 (11) 得 $C_by_b=y_b-1$，$C_b$ 固定其余 $y_d$ 和 $x$。所有 $C_b$ 均为中心平移，不同 $M_b$ 互相交换。

**定理 2。** 任意实际整数 continuation word 在此系统上都具有如下形式，且每组整数参数均能由实际字词实现：

$$
\begin{aligned}
x&\longmapsto x+k,\\
y_b&\longmapsto y_b-n_bx-\frac{b}{N}n_b-m_b,
\qquad k,n_b,m_b\in\mathbb Z.
\end{aligned}
\tag{12}
$$

**证明。** 式 (11) 的生成元在复合下仅产生 (12)；复合时产生的交叉项 $kn_b$ 仍为整数，可吸收到 $m_b$。反过来，用 $M_0^k$、各 $M_b^{n_b}$ 和中心平移 $C_b$ 即能补齐任意 $m_b$。这是此单值化表示的像的分类，不声称 punctured sphere 的基本群本身只有这些关系。证毕。

由此任意字词 $w$ 的标量变差为

$$
f_q^w-f_q=-A_w(q)x-B_w(q),
\quad A_w(q)=\sum_bc_bn_b,
\quad B_w(q)=\sum_bc_b\left(\frac{b}{N}n_b+m_b\right).
\tag{13}
$$

固定有理 $q$ 后，这些参数属于明确的有理格。实际路径只能产生整数绕行参数；将 $n_b$ 设成任意复数所得的矩阵幂属于群的复代数包络，并没有自动对应实际闭路。

式 (13) 给出两个不同的充要条件：

- 在基点返回同一个**数值**：$f_q^w(1)=f_q(1)$，当且仅当 $B_w(q)=0$。
- 返回同一个**函数芽**：$f_q^w=f_q$，当且仅当 $A_w(q)=B_w(q)=0$。

两种条件都不使用目标值 $F_q(1)$。特别地，对任意活跃 $b$，合法整数词

$$
w_b=M_b^NC_b^{-b}
\quad\Longrightarrow\quad
F_q^{w_b}-F_q=-2\pi i\,Nc_b\log z.
\tag{14}
$$

这个词在 $z=1$ 总是返回原数值，却从不返回原芽；返回差甚至在 $z=0$ 有对数障碍。它是“端点回来不等于可用全局叶”的全参数具体实例，无需假设任何未知周期关系。

### 5. 有理微分单值化的完整分类

**定理 3。** 固定非零 $q$，令 $P\in\mathbb C(z)[\partial_z]$ 为任意有限阶有理系数微分算子。若 $PF_q$ 在任意一个活跃分支点具有平凡局部单值化，则

$$
P1=P\log z=0,
\qquad P=Q\theta^2,\quad Q\in\mathbb C(z)[\partial_z],
\qquad PF_q=QR_q\in\mathbb C(z).
\tag{15}
$$

若 $P$ 的系数属于 $K(z)$，则可以取 $Q\in K(z)[\partial_z]$，且输出属于 $K(z)$。

**证明。** 有理微分算子与解析继续交换。由一个活跃点的 (4)，$P(\log z+\kappa)=0$，其中 $\kappa$ 是固定复常数。写 $P=\sum_{j=0}^ra_j(z)\partial_z^j$，则

$$
P(\log z+\kappa)=a_0(z)(\log z+\kappa)
+\sum_{j=1}^ra_j(z)(-1)^{j-1}(j-1)!z^{-j}.
\tag{16}
$$

因为 $\log z$ 不属于 $\mathbb C(z)$，等式 (16) 恒零迫使 $a_0=0$，以及余下有理函数恒零。因此 $P1=P\log z=0$。

在微分算子 Ore 环中，对首一算子 $L=\partial_z^2+z^{-1}\partial_z$ 作右除法，写 $P=Q_0L+u(z)\partial_z+v(z)$。余项同样杀死 $1$ 和 $\log z$：先代入 $1$ 得 $v=0$，再代入 $\log z$ 得 $u/z=0$。所以余项为零。由于 $\theta^2=z^2L$，重写右因子得到 $P=Q\theta^2$。代入 (2) 即得有理输出。所有除法都保持原系数域。证毕。

这一定理同时覆盖先乘、除有理函数后再作有理微分的操作，因为它们的复合仍属于同一个有理系数微分算子环。其含义是：在这个固定直接源上，将任意活跃分支彻底微分单值化，得到的是已经消去两次积分齐次部分的有理函数。

输出仍可能保留 $q$ 的信息，例如 $R_q$ 的留数决定所有 $c_b$；因此不能说它丢失了方向 $q$。准确的限制在于，$PF_q$ 对 $F_q\mapsto F_q+A\log z+B$ 不变，单值化性质无法识别端点常数 $F_q(1)$。利用输出再做规范积分是另一项工作，会重新引入相应周期。

#### 5.1 最小阶数始终为三

由 (2) 给出显式三阶算子

$$
\mathcal L_q=\left(\theta-\frac{\theta R_q}{R_q}\right)\theta^2,
\qquad \mathcal L_qF_q=0.
\tag{17}
$$

另一方面，活跃点的局部变差给出 $\log z+\kappa$，与绕原点的继续做交换子又给出非零常数。因此 $F_q$ 的单值化轨道的复线性张成恰为

$$
\operatorname{span}_{\mathbb C}\{F_q,\log z,1\}.
\tag{18}
$$

这三个函数复线性无关：$F_q$ 有活跃点的非平凡分支，而 $1$、$\log z$ 在该点均单值，剩下 $1$ 与 $\log z$ 独立。任何有理系数标量 ODE 的全部继续均仍为它的解，故其阶数至少为 $3$。结合 (17)，$F_q$ 的最小标量 ODE 阶数恰为 $3$。

这项秩结论同样不随 $F_q(1)=0$ 改变。它只针对一个固定 $q$ 的直接源；把全部数域共轭加入同一个算术函数包后，所需秩应重新计算。

### 6. 全奇 regulator 的谱：非本原特征的 Euler 因子

下面严格计算“一个关系可运输至所有圆分嵌入”的强度。令
$D_N(a)=\operatorname{Im}\operatorname{Li}_2(\zeta_N^a)=2\Lambda(\pi a/N)$；它是 $G$ 上的奇实函数。

对任意模 $N$ 的奇 Dirichlet 特征 $\chi$，记其本原诱导特征为 $\chi^*$、导子为 $f\mid N$。定义

$$
S_N(\chi)=\sum_{a\in G}\overline{\chi(a)}D_N(a).
$$

**定理 4。** 对所有这样的 $\chi$，

$$
S_N(\chi)
=-i\,\frac fN\,\tau(\overline{\chi^*})L(2,\chi^*)
\prod_{\substack{p\mid N\\p\nmid f}}
\bigl(1-p\overline{\chi^*}(p)\bigr)
\ne0.
\tag{19}
$$

这里 $\tau(\overline{\chi^*})=\sum_{a\bmod f}\overline{\chi^*}(a)e^{2\pi ia/f}$；只对**不整除导子**的素数出现额外 Euler 因子，$N/f$ 中与 $f$ 共用的素因子只体现在前面的 $f/N$。

**证明。** 先令
$T_N(\chi)=\sum_{a\in G}\overline{\chi(a)}\operatorname{Li}_2(\zeta_N^a)$。由于 $\chi(-1)=-1$，将 $a$ 换成 $-a$ 得
$S_N(\chi)=T_N(\chi)/i=-iT_N(\chi)$。这里不能把 $\operatorname{Im}$ 穿过复特征系数；使用奇性才是合法计算。

令 $P_0=\prod_{p\mid N,\,p\nmid f}p$。对这些额外素数作容斥：

$$
T_N(\chi)=\sum_{d\mid P_0}\mu(d)\overline{\chi^*}(d)
\sum_{b\bmod N/d}\overline{\chi^*}(b)
\operatorname{Li}_2(\zeta_{N/d}^b).
\tag{20}
$$

设 $k=N/(df)$，将内层按 $b=r+ft$ 分组，$r\bmod f$、$0\le t<k$。绝对收敛的级数给出分布公式

$$
\sum_{t=0}^{k-1}\operatorname{Li}_2\bigl(e^{2\pi i(r+ft)/(fk)}\bigr)
=\frac1k\operatorname{Li}_2(e^{2\pi ir/f}).
\tag{21}
$$

所以内层等于 $(df/N)T_f(\chi^*)$。代回容斥得

$$
T_N(\chi)=\frac fN T_f(\chi^*)
\prod_{p\mid N,\,p\nmid f}(1-p\overline{\chi^*}(p)).
\tag{22}
$$

本原 Gauss 求和身份和绝对收敛再给出
$T_f(\chi^*)=\tau(\overline{\chi^*})\sum_{n\ge1}\chi^*(n)/n^2$，即所需 L 值。其非零性分别来自 $|\tau(\overline{\chi^*})|=\sqrt f$、$\operatorname{Re}(2)>1$ 上的非零绝对收敛 Euler 乘积，以及 $|p\overline{\chi^*}(p)|=p>1$。证毕。

符号与因子校对实例：$N=12$ 的 $\chi_{-3}$ 给 $S_{12}=3\sqrt3L(2,\chi_{-3})/4$；$\chi_{-4}$ 给 $S_{12}=8L(2,\chi_{-4})/3$。$N=8$ 的诱导 $\chi_{-4}$ 则给 $S_8=L(2,\chi_{-4})$，没有把重复的素数 $2$ 错计入额外 Euler 因子。

### 7. Galois 稳定性桥梁与目标完全等价

令 $V^-_{\mathbb Q}$ 为 $G$ 上所有奇有理函数组成的向量空间，定义

$$
E(c)=\sum_{a\in G}c(a)D_N(a),
\qquad \mathcal R_N=\ker(E:V^-_{\mathbb Q}\to\mathbb R).
\tag{23}
$$

用 $(\rho_gc)(a)=c(g^{-1}a)$ 表示 $G$ 的自然置换作用；在 $I_N$ 坐标中这就是带符号的有理置换。

**定理 5。** 对每个固定 $N$，以下三项等价。

1. Milnor 猜想 B 在该 $N$ 成立，即 $\mathcal R_N=0$。
2. $\mathcal R_N$ 对全部 $\rho_g$ 稳定。
3. 每个原有理关系都能运输为全部关系 $\sum_ac(a)D_N(ga)=0$，$g\in G$。

**证明。** 第一项显然蕴含第二项和第三项，第二项与第三项由定义等价。证明第三项蕴含第一项即可。

考虑 $V^-_{\mathbb C}$ 上的卷积算子

$$
(\mathcal C_Nu)(g)=\sum_{a\in G}u(a)D_N(ga^{-1}).
\tag{24}
$$

各奇特征构成 $V^-_{\mathbb C}$ 的基，且
$\mathcal C_N\chi=S_N(\chi)\chi$。由定理 4，每个特征值非零，故 $\mathcal C_N$ 可逆。若定义 $Ju(a)=u(a^{-1})$，则
$\mathcal C_NJc(g)=\sum_ac(a)D_N(ga)$。第三项使该函数恒零；$J$ 与 $\mathcal C_N$ 都可逆，因此 $c=0$。证毕。

这个证明使用复 Fourier 对角化以验证一个完整实矩阵的可逆性。它没有把代数系数换基错误当作有理数值无关性：真正加入的假设是全部关系都存在，即第三项。

对原点幂级数的代数系数可以作 $\sigma_g$：

$$
\sigma_g(F_q)(z)=\sum_bc_b\operatorname{Li}_2(\zeta_N^{gb}z)
$$

是逐系数定义的另一解析函数。然而从指定嵌入的 $F_q(1)=0$ 不能推出这一个新函数在 $1$ 也为零。端点评价包含无限极限；代数域上的 $\sigma_g$ 没有被证明与此超越数值的评价交换。定理 5 表明，普遍建立这种运输性质本身就完成了猜想，因而它是实质性研究目标，不能作为免费规则使用。

#### 7.1 代数余切的运输可以合法完成：普通点零阶至多为二

定义代数函数值

$$
k_N(a)=\frac{1+\zeta_N^a}{1-\zeta_N^a}=i\cot(\pi a/N)\in K.
\tag{25}
$$

**定理 6。** 对每个 $N\ge3$ 和每个非零有理 $q$，

$$
R_q(1)=i\sum_{a\in I_N}q_a\cot(\pi a/N)\ne0.
\tag{26}
$$

**证明。** 对每个模 $N$ 的奇特征，余切部分分式展开按 $a$ 与 $N-a$ 配对给出

$$
\sum_{a\in G}\overline{\chi(a)}k_N(a)
=\frac{2Ni}{\pi}L(1,\overline\chi)\ne0.
\tag{27}
$$

具体地，$\sum_{m\ge0}[(Nm+a)^{-1}-(Nm+N-a)^{-1}]=(\pi/N)\cot(\pi a/N)$，乘以奇特征并对半部求和即为 (27)。这些配对后的级数绝对收敛。最后的非零性是 Dirichlet 的 $L(1,\chi)\ne0$ 定理，适用于全部非主特征；奇特征必非主特征。DLMF 25.15.9 明确记录了该结论。

式 (27) 中 $\overline\chi$ 始终是**模 $N$ 的完整诱导特征**。若改写成本原导子 $f$ 的函数，则 DLMF 25.15.4 给出

$$
L(1,\overline\chi)=L(1,\overline{\chi^*})
\prod_{p\mid N,\,p\nmid f}\left(1-\frac{\overline{\chi^*}(p)}p\right).
\tag{27a}
$$

这些因子均非零。它们与二重对数谱 (19) 中的 $1-p\overline{\chi^*}(p)$ 属于不同公式，不能混用。

因此与 (24) 相同、以 $k_N$ 为核的卷积在奇子空间可逆。若 $\sum_{a\in I_N}q_ak_N(a)=0$，这次等式完全位于代数数域 $K$，所以可以合法应用每个 $\sigma_g$，得到 $\sum_aq_ak_N(ga)=0$。扩成奇向量后，由刚证明的卷积可逆性得 $q=0$，矛盾。证毕。

这一证明同时清楚展示两种运输的差别：余切值在固定代数域内，故数值等式可以作全部 Galois 共轭；二重对数值的对应操作正是 §7 未解决的桥梁。

**推论 6.1。** 假设原关系 $F_q(1)=0$。由 (6)、(26) 及 $\theta^2F=z^2F''+zF'$，

$$
\operatorname{ord}_{z=1}F_q=
\begin{cases}
1,&r_q\ne0,\\
2,&r_q=0.
\end{cases}
\tag{28}
$$

所以对这个直接源，利用原关系在普通点 $1$ 做有理除法，最多移除二阶零；$F_q/(1-z)^3$ 对每个非零有理关系方向都仍有极点。

**推论 6.2。** 对全部非零有理 $q$，沿完整周期截断 $n=Nm$ 有更精确的非零首项

$$
h_{Nm}=F_q(1)-\frac{R_q(1)}{(Nm)^2}+O_{N,q}(m^{-4}),
\qquad R_q(1)\ne0.
\tag{29}
$$

证明是在 (7) 再展开一阶。单根尾和的 $n^{-3}$ 项为
$-2\alpha^{n+1}/[(1-\alpha)^2n^3]$。当 $n\equiv0\pmod N$ 时，$\alpha/(1-\alpha)^2$ 对 $\alpha\leftrightarrow\alpha^{-1}$ 不变，与奇系数 $c_{-b}=-c_b$ 配对后精确相消。$n^{-2}$ 项为 $R_q(1)$，再使用定理 6。

在关系假设下，(29) 说明完整周期部分和最终非零，并有精确的 $m^{-2}$ 首项；它没有提供足以支付共同分母的指数小量。

### 8. 一次积分构成真实关系源，并完成全盘路径判据

直接商 §3 的局限并不排除再作一次积分。定义

$$
G_q(z)=\int_0^z\frac{F_q(t)}{1-t}\,dt
=\sum_{n\ge1}g_nz^n,
\qquad g_n=\frac1n\sum_{k=1}^{n-1}\frac{s_k(q)}{k^2}.
\tag{30}
$$

$G_q\in K[[z]]$，原点常数为零。对已经清成整数的固定 $q$，精确有
$n d_{n-1}^2g_n\in\mathcal O_K$；较粗地，$d_n^3$ 清除前 $n$ 项。额外一次积分的费用必须保留。

#### 8.1 原关系消去真实对数分支

将 $F_q(z)=F_q(1)+(z-1)A(z)$ 代入积分，在原支的 $1$ 邻域得到

$$
G_q(z)=-F_q(1)\log(1-z)+B(z),
\qquad B\in\mathcal O_1.
\tag{31}
$$

因此 $G_q$ 在该支的 $1$ 全纯，当且仅当目标关系 $F_q(1)=0$。这里消掉的是一个真实对数分支；(31) 提供了直接商所没有的、关系专属的解析延拓收益。

令 $C_q=\theta F_q$。函数包 $\{1,C_q,F_q,G_q\}$ 在 $K(z)$ 上线性无关，且对微分封闭，秩恰为四。前三项的独立性来自 §5 的三阶最小方程。若 $G_q=AF_q+BC_q+D$，其中 $A,B,D\in K(z)$，微分后比较独立的 $F_q$ 项得 $A'=1/(1-z)$。有理函数的导数在每个有限点的留数均为零，与右端在 $1$ 的非零留数矛盾。由 $C_q'=R_q/z$、$F_q'=C_q/z$、$G_q'=F_q/(1-z)$ 又知该包微分封闭。

#### 8.2 一个一般映射何时真的使 $G_q$ 在全盘可用

固定非恒定全纯映射 $\varphi:\mathbb D\to\mathbb C$，满足 $\varphi(0)=0$、$\varphi'(0)\ne0$，且避开全部活跃 $a_b=\alpha_b^{-1}$。因为 $1-\alpha_b\varphi$ 在圆盘上无零点，对每个活跃 $b$ 存在唯一全纯对数

$$
L_b(u)=\log(1-\alpha_b\varphi(u)),
\qquad L_b(0)=0,
\qquad \widetilde C(u)=-\sum_bc_bL_b(u).
\tag{32}
$$

对每个 $p\in\varphi^{-1}(0)$，令

$$
k_b(p)=\frac{L_b(p)}{2\pi i}\in\mathbb Z,
\qquad A_p(q)=\sum_bc_bk_b(p).
\tag{33}
$$

这些是实际绕行整数；全局对数的原点规范消除了 stem 选择歧义。

**定理 7（全盘亚纯延拓的充要条件）。** 在上述固定映射下，原 $G_q$ 芽拉回到 $\mathbb D$ 后可延拓为单值亚纯函数，当且仅当以下两步条件成立。

1. 对全部 $p\in\varphi^{-1}(0)$，$A_p(q)=0$。
2. 此时规范积分

   $$
   \widetilde F(u)=\int_0^u\widetilde C(v)\frac{\varphi'(v)}{\varphi(v)}\,dv
   \tag{34}
   $$

   在圆盘上全纯，并且对全部 $r\in\varphi^{-1}(1)$，$\widetilde F(r)=0$。

条件成立时，拉回的 $G_q$ 实际全纯，并由唯一规范原语给出：

$$
\widetilde G(u)=\int_0^u
\widetilde F(v)\frac{\varphi'(v)}{1-\varphi(v)}\,dv.
\tag{35}
$$

**证明。** 在 $\varphi(p)=0$ 处设局部次数为 $e_p\ge1$。式 (34) 被积函数的留数为
$e_p\widetilde C(p)=-2\pi i e_pA_p(q)$。若 $A_p\ne0$，原 $F_q$ 拉回芽在此出现非零 $\log(u-p)$ 项；再积分以构造 $G_q$ 时，该项成为非零解析因子乘 $(u-p)^{e_p}\log(u-p)$，仍不是亚纯芽。因此第一步必要。

若 $A_p=0$，局部 $L_b$ 等于 $2\pi i k_b(p)$ 加上原支的 $\log(1-\alpha_b\varphi)$；加权整数常数相消后 $\widetilde C$ 可被 $\varphi$ 整除，所以 (34) 的被积函数在该点全纯。对所有零点成立后，这个一形式在整个圆盘全纯，故单连通性给出唯一全纯原语 $\widetilde F$，与原 $F_q\circ\varphi$ 的芽一致。

接着，在 $\varphi(r)=1$、局部次数 $e_r$ 处，(35) 被积函数的留数为 $-e_r\widetilde F(r)$。若它非零，$G_q$ 拉回有非零对数项，所以第二步必要。若 $\widetilde F(r)=0$，则这个局部 $F_q$ 分支在 $z=1$ 解析且为零，从而 $\widetilde F$ 在 $r$ 可被 $1-\varphi$ 整除；被积函数在此全纯。所有点都检查后，(35) 成为圆盘上的全纯一形式，其规范原语给出充分性。

这也排除了“只剩亚纯极点”的额外情况：本构造在有限点潜在的障碍均为所写对数项，条件消掉后留下的都是全纯芽。零点与 $1$ 的原像在盘内离散，每个紧子集上有限；逐点可去已使两条被积函数在全盘全纯，无需处理可数孔的额外基本群问题。证毕。

在假设 $F_q(1)=0$ 下，§4 的整数 monodromy 正规形将第二步改写为

$$
\widetilde F(r)=4\pi^2B_r(q),
\qquad B_r(q)=\sum_bc_b\left(\frac bN n_b+m_b\right),
\qquad n_b,m_b\in\mathbb Z.
\tag{36}
$$

路径从原点规范出发，经 $\varphi$ 的像到达所选 $1$ 叶，与原支路径比较即可得到这些整数；第一步成立后 $\widetilde F$ 全盘单值，$B_r(q)$ 的结果不依赖圆盘内的访问路径。于是精确标准为：所有 $0$ 原像付清 $A_p=0$，所有 $1$ 原像付清 $B_r=0$。

#### 8.3 合法的中心交换子确实提供额外原点叶

取任意活跃 $b$。将 §4 的标准 loops 搬到基点 $\rho\in(0,1)$，保持路径避开 $0,1,a_d$。中心交换子 $C_b=[M_0,M_b]$ 是实际整数 continuation word，且

$$
F_q^{C_b}-F_q=4\pi^2c_b,
\qquad
G_q^{C_b}-G_q=-4\pi^2c_b\log(1-z)+\gamma_{b,q},
\tag{37}
$$

其中 $\gamma_{b,q}\in\mathbb C$ 是由同一路径确定的积分常数。第二式直接从第一式微分并积分得到，不需要将 $\gamma_{b,q}$ 假定为代数数。

由 (37)，这个返回 $G_q$ 芽在 $z=0$ 全纯，且其 $F$ 值为 $4\pi^2c_b\ne0$。因此 $G_q$ 的解析继续曲面上有两个不同的普通原点叶：原叶和中心交换子后的叶。它们有 $A=0$，后者的 $B=c_b\ne0$。两芽确实不同，因为其 $G'$ 在原点相差 $4\pi^2c_b$。

若再假设目标关系，原支的 $z=1$ 叶由 (31) 也是普通点。可在该解析继续曲面上选取连接这三个点的有限嵌入树，路径避开其他 $0$、$1$ 原像与全部活跃根；去掉曲面上的离散点不会阻断路径的存在。取足够小的单连通树形邻域 $U$，即可使其恰包含两个 $0$ 原像和一个原支 $1$ 原像。该相对紧的圆盘型邻域可共形参数化为 $\mathbb D$。投影回 $z$ 平面便得到一个实际全纯 $\varphi$，满足 $\varphi(0)=0$、$\varphi'(0)\ne0$，且拉回 $G_q$ 在全盘全纯。将参数圆盘略缩小，同时保留这三个指定原像，便可使映射在闭圆盘的邻域全纯；边界能量因而具有所需的正则性。

所以新源的整数词与至少一种共同好叶的存在性已经完成。这个论证没有估计该映射的 $|\varphi'(0)|$、边界能量或全部数域嵌入的联合代价。

#### 8.4 同费用无条件基线：四维函数包仍不能闭合 CDT

为每个活跃 $b$ 定义另一个原点算术芽

$$
J_b(z)=\int_0^z\frac{F_q(t)}{1-\alpha_bt}\,dt,
\qquad
[z^n]J_b=\frac1n\sum_{k=1}^{n-1}\frac{s_k(q)\alpha_b^{n-1-k}}{k^2}.
\tag{38}
$$

因此 $n d_{n-1}^2[z^n]J_b\in\mathcal O_K$，与 $G_q$ 具有相同的明确分母 profile。$\{1,C_q,F_q,J_b\}$ 也有秩四：若有有理关系，将迫使一个有理函数的导数等于 $1/(1-\alpha_bz)$，与其非零留数矛盾。

对任意定理 7 中 $G_q$ 合法的映射，$\widetilde F$ 已全盘全纯，且 $1-\alpha_b\varphi$ 无零点，所以

$$
J_b\circ\varphi=
\int_0^u\widetilde F(v)\frac{\varphi'(v)}{1-\alpha_b\varphi(v)}\,dv
\tag{39}
$$

自动给出全盘全纯延拓。这个结论不使用 $F_q(1)=0$。因此任何只使用四维包 $\{1,C_q,F_q,G_q\}$ 的共同映射、秩与上述共同分母 profile 的 CDT 负预算，也会错误地否定已经无条件存在的四维包 $\{1,C_q,F_q,J_b\}$。在相同费用表的范围内，前一包不能独自给出矛盾。

这是经独立逐项复核的限制。它适用于额外原点叶的映射，故 §8.3 的中心交换子不能凭自身越过这项基线。它不否定对新的真实分母抵扣或更大的函数包继续核算。

#### 8.5 全部活跃根的扩张包具有可证明的秩

记活跃指标数为 $t\ge2$。完整包

$$
\{1,C_q,F_q\}\cup\{J_b:c_b\ne0\}\cup\{G_q\}
\tag{40}
$$

在 $K(z)$ 上线性无关，秩为 $t+4$；删去 $G_q$ 的包无条件有秩 $t+3$。它们各自微分封闭。

**证明。** 对相应原语统一写 $Y_j'=r_j(z)F_q$，其中 $r_j$ 是 $1/(1-z)$ 或各 $1/(1-\alpha_bz)$。假设在模掉 $\operatorname{span}_{K(z)}\{1,C_q,F_q\}$ 后存在有理关系，选取原语项数最少的一条，并将某个原语系数除成 $1$。求导使这一项消失；由项数最少性，其他原语系数的导数必须全部为零，因此它们都是常数。再比较独立的 $F_q$ 项，得到某个有理函数的导数等于这些 $r_j$ 的常系数线性组合。它们的简单极点两两不同，逐点比较留数迫使全部常数系数为零，矛盾。证毕。

§8.4 只排除写明的四维预算，不自动排除这个扩张包。要使用 (40)，必须对同一包完成真正的全处预算；本稿没有证明该预算为负。

### 9. 对线路⑥的实际结论

本文完成了直接源的以下全参数计算：

- 精确的局部分支、有限覆盖障碍，以及半径恒为 $1$；
- 普通点除法带来的可去极点和 $n^{-2}$ 系数收益，同时证明亚纯延拓叶不变；
- 实际整数路径群的完整像、端点返回与芽返回的两个条件；
- 有理微分单值化只能产生有理函数的分类，以及最小微分阶数恒为 $3$；
- 包括非本原特征在内的完整奇谱；
- 原关系空间的 Galois 稳定性与固定分母猜想的等价。
- 代数余切给出的全方向非零二阶导数、普通点零阶至多为二，以及完整周期部分和的非零 $m^{-2}$ 首项。
- 一次积分源 $G_q$ 的真实关系敏感对数分支；任意全盘映射的整数原像充要条件；一个合法中心交换子及共同好叶的存在性；同费用四维无条件基线和完整扩张包的秩。

这些结果没有判定仓库原高维 Source 的实际 B 配对、整数词或 CDT 净预算。对本文新构造的直接周期源，关系敏感奇点、明确整数词和某种共同好叶已经得到证明；负预算仍未完成。四维包在写明的费用表下由无条件 $J_b$ 包严格阻止；扩张包需要新的实际算术或解析控制。

若新的系统只把关系放进一个普通点的常数项，再除以一个有理因子，§3 已说明为什么它不能单独产生 CDT 的亚纯延拓优势。若计划用群作用把一个数值关系传播至全部嵌入，§7 给出了需要独立证明的精确命题。

### 文献与核验范围

1. NIST DLMF，§25.12，二重对数级数与解析性质：<https://dlmf.nist.gov/25.12>。
2. NIST DLMF，§27.8、§27.10，特征正交与 Gauss 求和：<https://dlmf.nist.gov/27.8>、<https://dlmf.nist.gov/27.10>。
3. NIST DLMF，§25.15，Dirichlet L 函数及 Euler 乘积：<https://dlmf.nist.gov/25.15>。
4. F. Calegari、V. Dimitrov、Y. Tang，*The linear independence of 1, ζ(2), and L(2, χ−3)*，所读作者 PDF 的 §2.5、§2.7、§2.9；本文仅引用其亚纯 pullback 与共同映射条件：<https://www.math.uchicago.edu/~fcale/papers/L2chi.pdf>。

各一般 $N$ 结论由正文证明承担。公式检查使用普通浮点数核对 39 组谱归一化，并使用有理数精确运算核对 126 组整数词。完整核验范围汇总于正文 F；这些检查不承担未知周期的非零性或有理线性无关性证明。


## B. 新积分源的 CDT 完整费用与基线

日期：2026-10-18。本节与正文 E 的 raw Source 成果分开。本稿处理本轮新建的二重对数积分桥梁；不声称已证明 Milnor 猜想。

### 1. 固定对象与全部有限处

固定 \(N\ge3\)，令 \(K=\mathbb Q(\zeta_N)\)。原关系系数清为整数，令 \(B=\pm I_N\)、\(c_a=q_a\)、\(c_{-a}=-q_a\)，并记 \(\alpha_b=\zeta_N^b\)。只保留 \(c_b\ne0\) 的活跃指标。定义

\[
s_n=\sum_b c_b\alpha_b^n\in\mathcal O_K,
\quad F(z)=\sum_b c_b\operatorname{Li}_2(\alpha_bz)
=\sum_{n\ge1}\frac{s_n}{n^2}z^n,
\quad C=\theta F=-\sum_b c_b\log(1-\alpha_bz),
\]

\[
G(z)=\int_0^z\frac{F(t)}{1-t}\,dt,
\qquad
g_n=\frac1n\sum_{k=1}^{n-1}\frac{s_k}{k^2}\quad(n\ge1).
\]

空和取零。若 \(D_n=\operatorname{lcm}(1,\ldots,n)\)，则

\[
nC_n=s_n\in\mathcal O_K,
\quad n^2F_n=s_n\in\mathcal O_K,
\quad nD_{n-1}^2g_n\in\mathcal O_K.
\tag{1}
\]

这已经是覆盖所有有限处的整性声明。没有 raw Source 的固定坏素数指数尺度。\(N\) 的素因子不需额外乘 \(N^{cn}\)：\(\alpha_b\) 都是代数整数单位，而分母(1)同时处理所有素理想。固定清除 \(q\) 的分母只产生一次固定乘数。

在原分支，\(F(1)=4i\sum_aq_a\Lambda(\pi a/N)\)。因此关系假设正好使 \(G\) 在原分支的 \(1\) 处全纯；这一关系敏感性是真实的。其他到达 \(1\) 的分支仍需逐字验证，见正文 A.8 的整数 monodromy 判据。

### 2. 实际标量秩恰为4

有

\[
\theta C=R(z):=\sum_b\frac{c_b\alpha_bz}{1-\alpha_bz}\in K(z)\setminus\{0\},
\quad F'=C/z,
\quad G'=F/(1-z).
\]

\(R\ne0\) 因各活跃点 \(\alpha_b^{-1}\) 的留数非零，且极点互异。

首先 \(\{1,C,F\}\) 在 \(\mathbb C(z)\) 上独立。若 \(AF+BC+D=0\)，沿活跃点 \(\rho=\alpha_b^{-1}\) 的一个小正绕圈作单值差，得到

\[
A(z)\log(z/\rho)+B(z)=0
\]

（约掉同一个非零常数）。\(\log(z/\rho)\) 不是有理函数，故 \(A=B=0\)，进而 \(D=0\)。

再若 \(G=AF+BC+D\)，求导后比较这个独立基底中的 \(F\) 系数，必有

\[
A'(z)=\frac1{1-z}.
\]

有理函数导数在每个有限点的留数均为零，右侧在 \(z=1\) 的留数为 \(-1\)，矛盾。因此

\[
\boxed{\dim_{K(z)}\operatorname{span}\{1,C,F,G\}=4.}
\tag{2}
\]

该四维空间对微分封闭，故最小标量微分阶确为4。这个证明不使用原周期关系。

### 3. 可直接使用的 CDT 分母预算

#### 3.1 安全的纯 LCM 预算

按 \(\{1,C,F,G\}\) 顺序，采用分母行 \(D_n^0,D_n^1,D_n^2,D_n^3\)。它们可由每列先零后1的矩阵表示。因此 Theorem 2.5.1 的费用为

\[
\tau_{\rm LCM}
=\frac{3\cdot1+5\cdot2+7\cdot3}{16}
=\frac{17}{8}.
\tag{3}
\]

对各嵌入的合法 maps，令

\[
S_K=\frac1{[K:\mathbb Q]}\sum_\sigma\log|\phi_\sigma'(0)|,
\quad E_K=\frac1{[K:\mathbb Q]}\sum_\sigma
\iint_{\mathbb T^2}\log|\phi_\sigma(z)-\phi_\sigma(w)|\,d\mu(z)d\mu(w).
\]

仓库已经证明的纯 LCM、先验 holonomic 数域 relaxed 版本给出：若 \(S_K>17/8\)，则

\[
4(S_K-17/8)\le E_K.
\tag{4}
\]

若保留最后一次积分的 \(n^{-1}\)，则 LCM 行为 \((0,1,2,2)\)、\(e=(0,0,0,1)\)，费用为 \(27/16+7/16=17/8\)，在这里没有改善。

#### 3.2 更细且合法的分拆

采用

\[
(\sigma_1,\sigma_2,\sigma_3,\sigma_4)=(0,0,1,2),\qquad e=(0,1,1,1).
\tag{5}
\]

逐行对应 \(1\)、\(n\)、\(nD_n\)、\(nD_n^2\)。特别地
\(nD_n F_n=(D_n/n)s_n\in\mathcal O_K\)，故不能误认为这个分拆漏掉了 \(F\) 的第二个 \(n\)。实际 LCM 矩阵可取

\[
b=\begin{pmatrix}0&0\\0&0\\1&0\\1&1\end{pmatrix},
\qquad \tau^\flat=\frac{5+14}{16}=\frac{19}{16}.
\]

由 CDT Definition 6.0.1、(6.0.5)，令 \(I(x)=I_x^4(x)\)，则

\[
\tau^\sharp(0,1,1,1)=\frac18\min_{0\le x\le4}(3x+I(x)).
\]

对定义中的三个积分逐段积分得

\[
I(x)=
\begin{cases}
\frac{83}{12}-4x+\frac{x^2}{2},&0\le x\le1,\\
\frac{95}{12}-6x+\frac{3x^2}{2},&1\le x\le\frac43,\\
\frac{21}{4}-2x,&\frac43\le x\le\frac32,\\
\frac{15}{2}-5x+x^2,&\frac32\le x\le2,\\
\frac72-x,&2\le x\le3,\\
\frac{(4-x)^2}{2},&3\le x\le4.
\end{cases}
\tag{6}
\]

各端点连续。函数 \(3x+I(x)\) 在 \(x=1\) 取得全局最小值 \(77/12\)。因此

\[
\boxed{\tau^\sharp=\frac{77}{96},\qquad
\tau_G=\frac{19}{16}+\frac{77}{96}=\frac{191}{96}.}
\tag{7}
\]

**数域入口必须保留。** CDT 原始 Remark 8.2.42 明确允许 \(n^{e_i}\) 和数域系数，但印出的入口是 \(S_K>\sigma_4\)。对(5)就是 \(S_K>2\)。因此无需新增定理即可引用

\[
S_K>2\quad\Longrightarrow\quad4(S_K-191/96)\le E_K.
\tag{8}
\]

本稿不把仓库只对 \(e=0\) 已证的 relaxed 入口自动推广成 \(S_K>191/96\)。对 \(K=\mathbb Q\)，原 Theorem 6.0.2/7.0.1 的先验 holonomic 松弛入口则已有明文。

### 4. 单叶自然 maps 的直接排除

若 \(\phi\) 在整个圆盘单射，且使 \(C\circ\phi\) 亚纯，则它必须避开每个活跃点 \(\alpha_b^{-1}\)：局部对数乘任何正整数分歧阶仍不是亚纯函数。至少存在一个模长1的活跃点。

Koebe 四分之一圆定理说明 \(\phi(\mathbb D)\) 包含以0为中心、半径 \(|\phi'(0)|/4\) 的圆盘。因此

\[
|\phi'(0)|\le4.
\tag{9}
\]

若每个嵌入都用这种全盘单射 map，则 \(S_K\le\log4<191/96<2<17/8\)，两种现成入口都失败。这只排除这些 maps；多叶 maps 必须另看其真实返回条件及能量。

### 5. Li₃ 基线：共同原点条件下的精确阻碍

先定义一个有用但后面还能加强的基线

\[
H(z)=\sum_b c_b\operatorname{Li}_3(\alpha_bz),\qquad \theta H=F.
\]

同样的有理留数论证证明 \(\{1,C,F,H\}\) 独立：若 \(H=AF+BC+D\)，比较导数中的 \(F\) 系数得到 \(A'=1/z\)，矛盾。

其纯整数幂分母是 \(e=(0,1,2,3)\)、\(b=0\)。由(6)，\(2x+I(x)\) 在整个区间 \([4/3,3/2]\) 取得最小值 \(21/4\)。所以

\[
\tau_H=\frac18\min_x(6x+3I(x))=\frac{63}{32}=\frac{189}{96}.
\tag{10}
\]

若 \(\phi\) 避活跃点、\(\phi^{-1}(0)=\{0\}\)，CDT Proposition 2.9.3 使 \(H\circ\phi\) 自动全盘全纯。更一般，如果已得全盘的 \(\widetilde F\) 且在每个 \(\phi\) 的零点 \(p\) 都有 \(\widetilde F(p)=0\)，则

\[
\frac{d}{dz}(H\circ\phi)=\widetilde F\frac{\phi'}{\phi}
\]

在全盘全纯，故此基线仍合法。在所有嵌入都满足这些条件时，数域原始公式适用，且在目标入口 \(S_K>2\) 下

\[
E_K\ge4(S_K-189/96),\qquad
E_K-4(S_K-191/96)\ge\frac1{12}.
\tag{11}
\]

这明确显示多原点的新返回如何可能破坏 Li₃ 基线。按整数 monodromy 规范，若某个新0原像的返回字满足 \(A_w=0\)、\(B_w\ne0\)，则 \(\widetilde F(p)=4\pi^2B_w\ne0\)，所以 \(H\circ\phi\) 在此产生对数；\(G\circ\phi\) 却可能仍全纯。这个几何机制真实存在。但它还不能保证 CDT 获胜，因为存在下一节更强的基线。

### 6. 更强的活跃点积分基线：排除整个四函数包的现成预算

#### 6.1 构造与同样的算术类型

固定任意一个活跃指标 \(b_0\)，令 \(\beta=\alpha_{b_0}\) 并定义

\[
J_\beta(z)=\int_0^z\frac{F(t)}{1-\beta t}\,dt.
\tag{12}
\]

其系数为

\[
(J_\beta)_n=\frac1n\sum_{k=1}^{n-1}
\frac{s_k\beta^{n-1-k}}{k^2}.
\tag{13}
\]

因为 \(\beta\in\mathcal O_K^\times\)，有
\(nD_{n-1}^2(J_\beta)_n\in\mathcal O_K\)。因此 \(J_\beta\) 可以逐行替换上述所有 \(G\) 的分母证书，费用完全相同。

又若 \(J_\beta=AF+BC+D\)，比较导数中的 \(F\) 系数迫使
\(A'=1/(1-\beta z)\)，右侧在 \(z=\beta^{-1}\) 具有非零留数 \(-\beta^{-1}\)。故

\[
\dim_{K(z)}\operatorname{span}\{1,C,F,J_\beta\}=4.
\tag{14}
\]

#### 6.2 对所有实际合法 G maps 都适用

设某个嵌入的 \(\phi\) 对四函数包 \(\{1,C,F,G\}\) 合法。实际 \(C,F\) 只有对数或其迭代类型的有限奇点，所以亚纯拉回自动全纯；且 \(C\) 在活跃点的非零对数系数强迫 \(\phi\) 避开该点。特别地，\(\phi\) 避开 \(\sigma(\beta)^{-1}\)。记全盘的 \(F\) 拉回为 \(\widetilde F\)，则

\[
\frac{\widetilde F(z)\phi'(z)}{1-\sigma(\beta)\phi(z)}
\]

在整个圆盘全纯。圆盘单连通，从0积分这个函数便得到 \(\sigma(J_\beta)\circ\phi\) 的全盘单值延拓。

该论证允许任意多个0原像及中心交换子返回，也不要求 \(B_w=0\) 在这些0原像成立。它不使用原周期关系。

#### 6.3 严格结论与不能越界的范围

因此对于任何合法的 \(G\) maps 元组，都有一个无条件、同秩4、同分母类型的 \(J_\beta\) 基线，使用完全相同的 maps。CDT 本身强迫

\[
E_K-4(S_K-\tau)\ge0
\]

在相应合法入口下成立，其中 \(\tau=17/8\) 或 \(191/96\)。

\[
\boxed{E_K-4(S_K-\tau)\ge0,\qquad \tau\in\{17/8,191/96\}.}
\tag{15}
\]

这是对明确标量包及明确费用证书的全局排除，不是对所有可能的关系敏感积分路线的排除。真实 \(G\) 系数可能存在这里未利用的新约消；也可把 \(J_\beta\) 一同加入目标族，改变实际秩并重新核算。

例如 \(\{1,C,F,J_\beta,G\}\) 的秩确为5：若 \(G=AF+BC+DJ_\beta+E\)，先比较微分后 \(J_\beta\) 项得 \(D'=0\)，再比较 \(F\) 项得

\[
A'=\frac1{1-z}-\frac{D}{1-\beta z},
\]

因 \(\beta\ne1\)，右侧在1的留数仍为 \(-1\)，不可能。这个扩大是一个新的标量包；本稿未声称它已有负预算。仅增加一个已存在的状态坐标不等于建立新的标量独立性，必须像这里这样实际证明。

### 7. 同时纳入全部活跃点积分后的实际候选

设活跃指标数为 \(t\)，把全部 \(J_{\alpha_b}\) 加入。相应无条件基线及关系敏感目标族分别为

\[
\mathcal U=\{1,C,F,J_{\alpha_b}:c_b\ne0\},\qquad
\mathcal V=\mathcal U\cup\{G\}.
\]

它们的实际秩为 \(t+3\) 和 \(r=t+4\)。以下证明处理共同独立性，不由“各自独立”推断。

**共同独立性证明。** 更一般，取互异非零 \(\beta_1,\ldots,\beta_m\)，令 \(J_i'=F/(1-\beta_i z)\)。假定 \(\{1,C,F,J_1,\ldots,J_m\}\) 有有理函数关系，选择包含最少非零 \(J_i\) 系数的关系，并除以其中一个系数使它等于1。求导后的关系少了这个 \(J_i\) 项。由最小性，其余全部 \(J_i\) 系数的导数必须为零，即原系数全部为常数。再用 \(1,C,F\) 的独立性比较 \(F\) 项，得某个有理函数 \(A\) 满足

\[
A'=-\sum_i\frac{a_i}{1-\beta_i z}.
\]

各极点互异，逐点比较留数得每个 \(a_i=0\)，与一个系数已规范成1矛盾。取所有活跃 \(\beta_i=\alpha_b\)，并为 \(G\) 添加 \(\beta=1\)，即得所述秩。这里 \(\alpha_b\ne1\) 保证新增极点互异。

#### 7.1 通用纯 LCM 列阵与必要解析门槛

对秩为 \(r\) 的目标族按 \(1,C,F\) 然后所有积分的顺序排列，取三列

\[
b_{i,j}=\begin{cases}1,&i\ge j+1,\\0,&i<j+1,\end{cases}
\qquad j=1,2,3.
\]

行和即 \((0,1,2,3,\ldots,3)\)，所以

\[
\tau_{\rm LCM}(r)=3-\frac{14}{r^2}.
\tag{16}
\]

无条件族 \(\mathcal U\) 使用同一 maps，秩为 \(r-1\)，费用 \(3-14/(r-1)^2\)。两者的比较说明：若扩大后的纯 LCM 目标证书获胜，则必要有

\[
\boxed{S_K>3+\frac{14}{r(r-1)}.}
\tag{17}
\]

证明是把基线给出的
\((r-1)(S_K-3)+14/(r-1)\le E_K\)
与目标所需的
\(E_K<r(S_K-3)+14/r\)
相减。目标正入口自动强于基线入口，故此处没有漏掉入口条件。特别地，\(S_K\le3\) 时该扩大后的纯 LCM 证书也不能获胜。

#### 7.2 通用细分型

还可用行和 \((0,0,1,2,\ldots,2)\) 与 \(e=(0,1,\ldots,1)\)。两列分别从第3行、第4行起变成1，满足 CDT 的矩阵要求。其费用为

\[
\boxed{\tau_{\rm fine}(r)
=2-\frac{13}{r^2}
 +\frac{2r-1}{r^2}\,\mathcal H_{r-1},
\quad\mathcal H_{r-1}=\sum_{j=1}^{r-1}\frac1j.}
\tag{18}
\]

其中 LCM 项是 \(2-13/r^2\)。对积分项，令 \(I_r(x)=I_x^r(x)\)。当 \(0\le x\le1\) 时，直接积分得

\[
I_r(x)=(r-\tfrac12)\mathcal H_{r-1}+\tfrac12-rx+\tfrac12x^2.
\]

当 \(x\ge1\) 时，定义凸函数

\[
\psi(u)=\begin{cases}0,&u\le0,\\u^2/2,&0\le u\le1,\\u-1/2,&u\ge1.\end{cases}
\]

将积分按其 floor 值分段，得到
\(I_r(x)=\sum_{j=1}^{r-1}\psi(r-jx)/j\)。所以它在 \([1,r]\) 上凸，且右导数 \(I_r'(1)=-(r-1)\)。因此 \((r-1)x+I_r(x)\) 在全区间的最小值在 \(x=1\) 取得，等于 \((r-1/2)\mathcal H_{r-1}\)。代入 CDT 的 \(2/r^2\) 因子，即得(18)。

该预算在 \(r=4\) 恰还原 \(191/96\)。数域原始 Remark 的安全入口应写成

\[
S_K>\max\{2,\tau_{\rm fine}(r)\},
\]

既满足已发表的数域入口，又保证最终分母为正。它给出更细的可审查候选，但本稿没有构造满足严格负预算的实际 maps。

**几何成果与预算分开。** 正文 A.8 已证明纯中心整数交换子可以带来 \(A_w=0\)、\(B_w\ne0\) 的额外全纯0叶，并可与原支1叶形成全纯树形邻域。该共同叶存在性仍是有效的结构成果；第6节的 \(J_\beta\) 支配说明它不能凭四函数包及当前共同分母证书直接收尾。扩大族(16)、(18)则是不同的证书，需要自己的严格解析预算。

### 8. 一手出处与当前状态

CDT 原始文献：<https://arxiv.org/pdf/2408.15403>，Theorem 2.5.1、Definition 6.0.1、Theorem 6.0.2、Proposition 2.9.3、Remark 8.2.42。数域 Remark 在 arXiv v2 印刷143页；作者当前稿对应144页：<https://www.math.uchicago.edu/~fcale/papers/L2chi.pdf>。


本稿已闭合：实际秩4、全部有限处证书、两种明确费用、一次积分费用的精确分段计算、单射 maps 的 Koebe 排除、Li₃ 基线，以及对任意合法 maps 的更强 \(J_\beta\) 基线。原关系到全纯 \(G\) 的桥梁是有效的，但这个四函数包并不足以完成猜想。继续推进须改变已被排除的包、实际算术费用或解析共同域中的某项；不得把已排除的预算作为条件性完成证明的终点。


## C. 原 Source 的谱隔离与有效有限导子下降

2026-10-18。本轮独立推导工作稿。固定仓库输入为 `proffitteoy/Lobachevsky` 提交 `c1415b65b05e3f5e670587fd0ad5226419b377ad`。本文不修改原源、原方向或原 Taylor 规范。

**数学状态。** 第 2–4、6 节是从仓库已建立的统一 source 重构恒等式出发得到的一般代数推论。第 5 节是一个完整的条件定理：只要有一个固定 universal 探针被严格认证非恒零，它就将“全部隔离探针的盲区”下降到有限多个导子。该非恒零输入目前尚未认证。本文没有证明 Milnor 猜想，没有构造同时消去全部坏点的整数词，也没有给出 CDT 负预算。

### 1. 输入及归一化

固定 $M\ge3$、$s=\lfloor(M-1)/2\rfloor$、$K_M=\mathbb Q(\zeta_M+\zeta_M^{-1})$。令 $B_0$ 为原点 monodromy，$T=T_{16}$，$E=(I-T)/2$，保持原匹配路径。使用 source 重构稿的实际 $\mathcal W=\pi^{-1}(\mathcal C)$、$N=\ker\pi$ 及 $T|_N=I$。

记 $\Delta=(B_0^{2M}-I)^{10}$、$\Omega=\Delta(I-T)$、$C_M=4(2M)^{10}$，并定义

$$
\begin{aligned}
\alpha_r&=2-\zeta_M^r-\zeta_M^{-r},& \mu_r&=C_M\alpha_r^5,\qquad 1\le r\le s,\\
F_M(X)&=\prod_{r=1}^{s}(X-\mu_r),& D_M&=F_M(0)^2.
\end{aligned}
$$

$\mu_r$ 为互异的非零代数整数。仓库已证明 $F_M(\Omega)^2\mathcal W\subseteq N$ 及 $\Omega N=0$。原方向的源权为 $c_q(r)=\sum_{a\in I_M}q_a\sin(2\pi ar/M)/\sin(2\pi/M)$，其中 $c_q(M-r)=-c_q(r)$，偶数 $M$ 的中心权为零。

为避免下降公式混入归一化因子，本文定义原始体积和 $\mathcal V_M(q)=\sum_{a\in I_M}q_a\Lambda(\pi a/M)$。MAIN 的归一化周期为 $\xi_M(q)=2\mathcal V_M(q)/\sin(2\pi/M)$；二者零关系相同。

### 2. 完整源逆像上至多 M 阶的谱恒等式

**命题 1。** 在同一 $\mathcal W$ 上，$\Omega F_M(\Omega)^2=0$。因此 $\Omega$ 的一个消去多项式为 $A_M(X)=XF_M(X)^2$，其次数为 $2s+1\le M$。

**证明。** 对 $v\in\mathcal W$，先由重构恒等式得 $F_M(\Omega)^2v\in N$，再由 $\Omega N=0$ 得结论。$\pi\Omega$ 在 $\mathcal C$ 中作用为已知的参数一阶 jet 块，故 $\Omega$ 保持 $\mathcal W$。整个论证不要求 $\mathcal W$ 对全部 monodromy 不变。$\square$

这个次数控制的是新算子 $\Omega$，不代替原点 $B_0$ 的 145 阶 universal 递推，也不将完整系统的维数宣称为至多 $M$。

### 3. 每个反射源对的精确隔离

对 $1\le r\le s$，置

$$
\begin{aligned}
Q_r(X)&=X\prod_{j\ne r}(X-\mu_j)^2, & a_r&=Q_r(\mu_r)\ne0,\\
e_r(X)&=\frac{Q_r(X)}{a_r}\left(1-\frac{Q_r'(\mu_r)}{a_r}(X-\mu_r)\right),
& e_0(X)&=\frac{F_M(X)^2}{D_M}.
\end{aligned}
$$

**命题 2。** 令 $\Pi_r=e_r(\Omega)$、$\Pi_0=e_0(\Omega)$。这些是在 $\mathcal W$ 上定义的互补投影；$\Pi_r\Pi_j=0$ 对 $r\ne j$ 成立，且 $\sum_{r=0}^{s}\Pi_r=I$。每个 $r\ge1$ 满足 $\Pi_rN=0$，并在源商中精确保留 $r$ 与 $M-r$ 两个位置的 value/parameter-derivative 通道，杀掉其余全部位置。

**证明。** 直接计算得到 $e_r(0)=0$；在 $\mu_r$ 处，$e_r(\mu_r)=1$、$e_r'(\mu_r)=0$；在所有 $\mu_j$、$j\ne r$ 处，$e_r$ 与其导数都为零。$e_0(0)=1$，而 $e_0$ 在每个 $\mu_j$ 都至少二重为零。

因此 $e_r^2-e_r$、$e_re_j$ 以及 $\sum e_r-1$ 均被 $A_M(X)=XF_M(X)^2$ 整除。代入命题 1 即得全部投影恒等式。在每个源 jet 块 $\mu_jI+J_j$ 上有 $J_j^2=0$，故 $e_r(\mu_jI+J_j)=e_r(\mu_j)I+e_r'(\mu_j)J_j$。这说明参数导数的非对角通道也被准确保留或消去。$\Pi_rN=0$ 来自 $e_r(0)=0$。$\square$

**唯一性说明。** $\pi$ 在 $\operatorname{im}\Pi_r$ 上单射：若 $v\in\operatorname{im}\Pi_r\cap N$，则同时有 $\Pi_rv=v$ 和 $\Pi_rv=0$。因此隔离后的提升由其源对唯一决定，不能再添加任意齐次周期来改变它。

这只是基点群代数中的精确源对隔离。$\Pi_r$ 未被证明与全部 monodromy 交换，也没有因此取得原点 Taylor 性。

#### 3.1 全部有限处的明确表示

系数属于 $K_M$，并且 $a_r^2e_r(X)\in\mathcal O_{K_M}[X]$。若只需非零检测，可以直接使用不含除法的多项式

$$
J_r(X)=Q_r(X)\bigl(a_r-Q_r'(\mu_r)(X-\mu_r)\bigr)=a_r^2e_r(X).
$$

它的次数至多 $2s$，在第 $r$ 个源对上作用为非零标量 $a_r^2$，在其他源与 $N$ 上作用为零。

若使用归一化投影 $e_r$，不能沿用原全源投影“分母仅含 $2M$ 的素因子”的结论。例如 $M=12$ 中有特征值 $C_M$ 与 $32C_M$，它们模任意 $31$ 上素理想同余。任何系数在该素理想处整的多项式在这两点的值仍同余，因此不可能分别取值 $1$ 和 $0$。隔离这两块的归一化多项式必须支付 $31$ 处的分母。使用 $J_r$ 可以清掉这个系数分母，但其代数系数大小、所有共轭及换叶后的实际 Taylor 算术仍须另行计入。

### 4. 跨源相消的消除及实际配对公式

固定一个 saddle $i$ 和一个整数 $k$。使用仓库 probe 稿同一 universal 规范
$K_{i,k}(\xi)=\widehat\ell_{i,2}(B_0^{2k}EV_2^\xi)$；其原源对的权为 $+1/2,-1/2$。原固定 $d$ 使用已有 canonical crosswalk，不改变其算术参数。

**命题 3。** 对任意原 $M,q,d$ 和 $1\le r\le s$，有

$$
\begin{aligned}
\widehat\ell_{i,d}(B_0^{2k}E\Pi_rv_a(q))
&=2c_q(r)K_{i,k}(r/M),\\
\widehat\ell_{i,d}(B_0^{2k}EJ_r(\Omega)v_a(q))
&=2a_r^2c_q(r)K_{i,k}(r/M).
\end{aligned}
$$

**证明。** 命题 2 保留的实际源恰为原 $r,M-r$ 对，权分别为 $c_q(r),-c_q(r)$。原 universal 对的权为 $+1/2,-1/2$，故两者的源向量相差标量 $2c_q(r)$。任意两个相同源的完整提升之差属于 $N$，并被 $E$ 杀掉；再施加同一个 $B_0^{2k}$ 和同一实际 saddle 行仍保持等式。第二式乘以 $a_r^2$ 即得。等价地，可在原 probe 的完整合成式中保留两项，并使用 $K_{i,k}(1-\xi)=-K_{i,k}(\xi)$。$\square$

因此，证明某个实际 $K_{i,k}(r/M)\ne0$ 以后，相应隔离探针为零就精确推出 $c_q(r)=0$。这个推论不再含来自其他源位置的相消，也不使用目标零关系的 Galois 稳定性。

### 5. 一个固定非零探针将全部盲区下降到有限导子

本节增加一个尚未完成的输入：存在固定 $(i,k)$，使实际 $K=K_{i,k}$ 被严格证明不恒为零。仓库的非区间 $M=3$ 数值诊断不足以满足这一输入。

已建立的有限 Fourier 定理说明 $K$ 是整个、奇、$1$ 周期的三角多项式。令
$\mathscr Z=\{x\in\mathbb Q\cap(0,1/2):K(x)=0\}$。因为 $K$ 非零，$\mathscr Z$ 是有限集。令 $L_*$ 为其中各约分分母的最小公倍数；空集时令 $L_*=1$。

**定理 4（有限导子盲区下降）。** 固定任意 $M\ge3$ 与 $0\ne q\in\mathbb Q^{I_M}$。若命题 3 的全部 $r=1,\ldots,s$ 隔离探针均为零，置 $L=\gcd(M,L_*)$。则：

1. $L\ge3$ 且 $\operatorname{rad}(M)=\operatorname{rad}(L)$；
2. 存在唯一非零 $q_L\in\mathbb Q^{I_L}$，使原 $q$ 的奇延拓是 $q_L$ 奇延拓的 $L$ 周期提升；
3. 原体积和与归一化周期分别满足

$$
\mathcal V_M(q)=\frac LM\mathcal V_L(q_L),\qquad
\xi_M(q)=\frac LM\frac{\sin(2\pi/L)}{\sin(2\pi/M)}\xi_L(q_L).
$$

**证明。** 将 $q$ 延拓成 $\mathbb Z/M\mathbb Z$ 上的奇函数 $Q$：在 $I_M$ 上取 $q_a$，在其负元上取 $-q_a$，在所有非单位处取零。定义采用正号的离散 Fourier 变换
$\widehat Q(r)=\sum_{a\bmod M}Q(a)\zeta_M^{ar}$。则 $\widehat Q(r)=2i\sin(2\pi/M)c_q(r)$。

由命题 3，$\widehat Q(r)\ne0$ 只能发生在 $r/M$ 或 $1-r/M$ 属于 $\mathscr Z$ 的位置；$r=0$ 和偶数 $M$ 的中心位置由奇性自动为零。因此，每个非零 Fourier 频率的约分分母都同时整除 $M$ 和 $L_*$，从而整除 $L$。

Fourier 反演逐项给出 $Q(a+L)=Q(a)$。令 $Q_L$ 为这个 $L$ 周期函数在 $\mathbb Z/L\mathbb Z$ 上的限制。

若存在素数 $p\mid M$ 而 $p\nmid L$，对任意 $b\bmod L$，中国剩余定理给出整数 $a$ 满足 $a\equiv b\pmod L$、$a\equiv0\pmod p$。由于 $p\mid M$，有 $Q(a)=0$；由 $L$ 周期性，$Q_L(b)=0$。这将强迫整个 $Q$ 为零，矛盾。因此 $\operatorname{rad}(M)=\operatorname{rad}(L)$。

若 $\gcd(b,L)>1$，则其一个素因子也整除 $M$，故 $Q_L(b)=0$。$Q_L$ 保持奇性且非零，因此 $L\ge3$，并唯一对应一个非零有理向量 $q_L\in\mathbb Q^{I_L}$。

写 $M=hL$。由 Lobachevsky 的分布恒等式及奇性，严格有

$$
\begin{aligned}
2\mathcal V_M(q)
&=\sum_{b\bmod L}Q_L(b)\sum_{j=0}^{h-1}
\Lambda\left(\frac{\pi(b+jL)}{M}\right)\\
&=\frac1h\sum_{b\bmod L}Q_L(b)\Lambda\left(\frac{\pi b}{L}\right)
=\frac2h\mathcal V_L(q_L).
\end{aligned}
$$

代入 $\xi_M=2\mathcal V_M/\sin(2\pi/M)$ 得第二个下降式。证明只对显式代数 Fourier 系数使用有限 Fourier 反演，没有对任何未知周期关系作 Galois 共轭。$\square$

**推论。** 在“一个固定实际 $K$ 非恒零”之外，若再独立证明每个 $L\mid L_*$、$L\ge3$ 的原猜想 B，则每个非零可能关系方向 $q$ 至少有一条隔离探针非零。这里有限个 $L$ 仍各含全部有理方向；有限高度搜索不能代替它们的无关性证明。

这个推论解决的是条件性的全方向检测覆盖。它本身没有将“某次继续出现非零 saddle 行”变成原周期矛盾。

#### 5.1 为什么该结论越过固定 Fourier 截止的简单盲区

固定 $K$ 自身仍只有有限频率，直接合成 $\sum_r c_q(r)K(r/M)$ 可以发生跨 $r$ 相消。本文采用随 $M$ 和 $r$ 变化的实际谱隔离 $J_r(\Omega)$ 后再测量，因此测量族与路径长度随 $M$ 增长。它没有声称一个固定有限的原探针目录已经检测全部分母。

#### 5.2 原方向有理性给出的有效有限导子表

还可以免去对未知连接系数多项式的全部有理零点识别。设上述非零 $K$ 的最高正弦频率为 $n\ge1$。则可写成 $K(x)=\sin(2\pi x)P(\cos(2\pi x))$，其中 $P\in\mathbb C[X]$ 非零，次数至多 $n-1$。

**引理 4.1（代数源权协变）。** 对 $u\in(\mathbb Z/M\mathbb Z)^\times$，令 $\sigma_u(\zeta_M)=\zeta_M^u$，并记 $u_u=(\zeta_M^u-\zeta_M^{-u})/(\zeta_M-\zeta_M^{-1})\ne0$。因为原 $q$ 有理，严格有

$$
c_q(ur)=u_u\,\sigma_u(c_q(r)).
$$

**证明。** 将 $c_q(r)$ 写成 $\sum_aq_a(\zeta_M^{ar}-\zeta_M^{-ar})/(\zeta_M-\zeta_M^{-1})$，对这个有限代数表达式施加 $\sigma_u$ 后乘以 $u_u$ 即得。这里只变换已知代数源权，没有对 $\mathcal V_M(q)$ 或其零关系施加 Galois 作用。$\square$

若某个非零 Fourier 频率具有约分导子 $D=M/\gcd(r,M)$，则约化映射 $(\mathbb Z/M\mathbb Z)^\times\to(\mathbb Z/D\mathbb Z)^\times$ 的满射性与引理说明，所有约分导子为 $D$ 的源权都非零。若全部隔离探针为零，就必须有 $K(a/D)=0$ 对每个 $a\in I_D$ 成立。对应的 $\cos(2\pi a/D)$ 彼此不同，因此

$$
\frac{\varphi(D)}2\le\deg P\le n-1.
$$

这给一个只依赖最高频率的有效有限集合 $\mathscr D_n=\{D\ge3:\varphi(D)\le2n-2\}$，以及 $L_n=\operatorname{lcm}\mathscr D_n$，空集时取 $1$。对 $D=\prod p^a$，有
$\varphi(D)^2/D=\prod_{p^a\parallel D}p^{a-2}(p-1)^2\ge1/2$：奇素数的每个因子至少 $1$，唯一可能小于 $1$ 的因子来自 $2^1$，等于 $1/2$。故 $D\in\mathscr D_n$ 必满足 $D\le8(n-1)^2$。

**有效版本。** 定理 4 中可用 $L_n$ 代替由未知零点定义的 $L_*$：所有隔离探针的盲区下降到 $L=\gcd(M,L_n)$，且原体积和与归一化周期保持同一精确下降式。给定一个严格最高频率上界也足够，不要求它最小。仍需先严格证明实际 $K\not\equiv0$；零函数没有可用的有限 $n$。

因此，只要某个固定非零实际探针及其有限频率界得到认证，一般分母检测的剩余问题就可归约到一个明确有限的导子表。有限表中的每个导子仍有全部有理方向；它们不由数值搜索自动解决。

在一般奇三角多项式的 $n=1$ 情形，$\mathscr D_1$ 为空，$L_1=1$；定理 4 将非零盲向量降到模 $1$ 的非零奇函数，这是不可能的。因此该情形直接检测全部非零原方向。

#### 5.3 实际探针的两矩条件进一步缩小有限表

仓库 source-global-connection §7 已证明 $[\xi]H_d=[\xi^3]H_d=0$ 是实际 scalar 芽的恒等式。固定路径 $B_0^{2k}$ 与参数系数提取交换，故每个本文使用的 $K_{i,k}$ 仍满足 $K_{i,k}'(0)=K_{i,k}'''(0)=0$。因此实际探针具有更强的形式

$$
K_{i,k}(x)=\sin(2\pi x)(1-\cos(2\pi x))^2P_{i,k}(\cos(2\pi x)).
$$

若它非零且最高频率为 $n$，则 $n\ge3$、$\deg P_{i,k}\le n-3$。区间 $(0,1/2)$ 内前两个因子都不为零，因而 §5.2 的有效表可进一步替换为 $\{D\ge3:\varphi(D)\le2n-6\}$，且其中 $D\le8(n-3)^2$。若某个最高频率为 $3$ 的实际探针被严格认证非零，其全部内部有理零点集为空，所有原方向的源检测随即成立。

现有材料没有给出任何实际非零探针的完整 Fourier 截止；局部 source 的指数型界不能用来假定 $n=3$。本节保留这一输入边界。

#### 5.4 最高频率不超过 4 时，全部可能零周期方向均可检测

**推论 4.2。** 假定某个固定实际 universal 探针 $K_{i,k}$ 已经严格认证不恒为零，且其最高正弦频率不超过 $4$。则对每个原分母 $M\ge3$，以及每个满足 $q\in\mathbb Q^{I_M}\setminus\{0\}$、$\mathcal V_M(q)=0$ 的可能关系方向，至少存在一个 $r$，使命题 3 的实际隔离配对非零。

该推论排除的是**零周期的检测盲区**。最高频率为 $4$ 时，不声称所有周期非零的 $q$ 也都被检测。实际非零探针与其全局截止仍是未完成的前提。

**证明。** 反设全部隔离配对都为零。由 §5.3 的两矩条件，可以写成
$K(x)=\sin(2\pi x)(1-\cos(2\pi x))^2P(\cos(2\pi x))$，其中 $P$ 非零且次数至多 $1$。

若 $P$ 为非零常数，$K$ 在 $(0,1/2)$ 没有零点，命题 3 使所有 $c_q(r)$ 为零，有限 Fourier 反演强迫 $q=0$，矛盾。这也覆盖实际最高频率为 $3$ 的情形；更低频率与实际非零性及两矩条件不相容。

若 $P$ 为一次多项式，由引理 4.1，任何承载非零原源权的约分导子 $D$ 都使 $K$ 在全部 primitive 半角 $a/D$ 上为零。因此 $\varphi(D)/2\le1$，只能有 $D\in\{3,4,6\}$。这三个导子的唯一 primitive 半角所对应的余弦分别为 $-1/2,0,1/2$。一次非零多项式至多在其中一个点取零，故可能承载非零 Fourier 支撑的导子至多为某一个 $D_0\in\{3,4,6\}$。

若这样的 $D_0$ 不存在，全部 Fourier 系数为零，仍得到 $q=0$。否则 $q\ne0$ 保证有非零频率，因而 $D_0\mid M$；所有非零频率的阶都等于 $D_0$。沿定理 4 的 Fourier 反演及单位支撑证明，原奇延拓具有周期 $D_0$，并下降成唯一非零 $q_{D_0}\in\mathbb Q^{I_{D_0}}$。于是

$$
\mathcal V_M(q)=\frac{D_0}{M}\mathcal V_{D_0}(q_{D_0}).
$$

对 $D_0=3,4,6$，$I_{D_0}=\{1\}$ 且 $\Lambda(\pi/D_0)>0$，所以右侧是非零有理数乘以正数，不可能为零。这与 $\mathcal V_M(q)=0$ 矛盾。$\square$

**粗最小公倍数的范围检查。** 仅使用 §5.3 的有效表会得到 $L_n=\operatorname{lcm}(3,4,6)=12$；仅凭 radical 条件不能排除下降到 $L=12$。上述证明通过一次多项式的实际零点限制，避免把三个互不相同的潜在导子合并成真实盲区。

即使保留粗下降 $L=12$，也不需要证明完整的模 $12$ 猜想：原 Fourier 支撑不含导子 $12$，故对下降后的 $q_L=(q_1,q_5)$ 有 $c_{q_L}(1)=q_1+q_5=0$。二倍分布给出

$$
\Lambda(\pi/12)-\Lambda(5\pi/12)=\tfrac12\Lambda(\pi/6)>0,
$$

从而非零下降方向的周期和为 $q_1\Lambda(\pi/6)/2\ne0$。这一补充只处理已被 Fourier 支撑限制的模 $12$ 盲方向，没有把它扩大为完整模 $12$ 无关性证明。

推论 4.2 完成的是上述前提下的全关系方向源检测。将该检测接成共同好叶、精确整数消去词和 CDT 负预算，仍承担第 6–8 节列出的全部责任。

### 6. 非零群代数测量能提取什么整数词

**命题 5（有限支持提取）。** 若命题 3 某个隔离配对非零，则存在一个由实际 $B_0^{\pm1},T$ 构成的群词 $w$，满足 $\widehat\ell_{i,d}(\rho(w)v_a(q))\ne0$，且可取词长不超过 $2|k|+1+2s(20M+1)$。

**证明。** $(B_0^{2M}-I)^{10}$ 是有限群代数组合，每个支持词长度至多 $20M$；因此 $\Omega$ 的支持词长度至多 $20M+1$。$J_r$ 次数至多 $2s$。将
$B_0^{2k}(I-T)J_r(\Omega)$ 展开，得到有限个实际群词，长度满足所示上界。其 saddle 测量是命题 3 第二式的两倍，故非零。如果每一个支持词的测量都为零，有限线性组合也为零，矛盾。$\square$

这里得到的 $w$ 是路径意义上真实合法的整数 continuation word；没有使用分数次 monodromy。若需实际选择出 $w$，仍须评价支持中的实际行，而存在性证明没有免费给出连接系数。

**该命题不保证原点合法或共同好叶。** 要让继续后的状态在原点给出单值芽，还须证明 $B_0\rho(w)v_a=\rho(w)v_a$，并另外排除负幂。要同时删除指定几个 saddle，还须证明它们的实际行在同一个 $\rho(w)v_a$ 上全为零。非零提取仅给一条行非零。

特别，在反设 $\xi_M(q)=0$、从而 $\ell_B(v_a)=0$ 时，取 $i=B$ 所得到的非零词说明该词重新产生 B 坏点。这个结论与原反设相容，不构成矛盾。已知 commutator 接法仍要求同一个整数解决全部剩余行的精确相容方程。

### 7. 全词齐次盲区仍被保留

每个 $\Pi_r$、$r\ge1$ 消去 $N$，故也消去完整齐次周期模块 $H\subseteq N$；上述所有测量都包含 $E$。因此它们仍消去 $v_b$，而原直接周期行满足 $\ell_B(v_b)\ne0$。

谱隔离和有限导子下降可以改进原规范 $q$ 的检测，但不能通过线性组合恢复一个在 $v_b$ 上非零的周期行。本文没有改变旧全词盲区定理的对象或量词。

### 8. 本轮能够交付及尚缺的确切输入

能够交付的新增结构是：$\Omega$ 的完整消去多项式；保留参数 jet 的源对 Hermite 投影与整系数缩放；无跨源相消的实际配对式；固定非零探针下的有限导子盲区下降；以及带显式长度界的支持词提取。

尚缺三个层次：第一，严格认证至少一个实际 universal 探针 $K$ 非恒零，并识别或控制其有限有理零点；第二，把被检测的源方向接到同时消去所需坏点、保持原点条件的整数路径；第三，在实际同一函数包上核对系数域、全部有限处、所有嵌入及 CDT 净预算。92 维 ambient 种子运输若完成，也须先说明它提供的是哪一个层次的输入。

### 来源

- [原规范 source 的统一有理重构与周期敏感投影，§§2–6](https://github.com/proffitteoy/Lobachevsky/blob/c1415b65b05e3f5e670587fd0ad5226419b377ad/research/structural-period/source-retraction-20261004/PROOF_ZH.md)：本文第 1–3 节所继承的实际 $\Omega$、源 jet 和 $T|_N=I$。
- [原点双绕行探针，§§1–2、7](https://github.com/proffitteoy/Lobachevsky/blob/c1415b65b05e3f5e670587fd0ad5226419b377ad/research/routes/source-probe-growth-20261013/PROOF_READABLE_ZH.md)：实际 canonical 探针、有限 Fourier 性和原方向合成。
- [Source 的实际全局连接，§§3、7](https://github.com/proffitteoy/Lobachevsky/blob/c1415b65b05e3f5e670587fd0ad5226419b377ad/research/routes/source-global-connection-20261006/REPORT_READABLE_ZH.md)：scalar 的一次、三次参数系数恒零及实际探针的两矩条件。
- [原周期行与 source 盲区，§§2–5](https://github.com/proffitteoy/Lobachevsky/blob/c1415b65b05e3f5e670587fd0ad5226419b377ad/research/structural-period/target-observability-20261003/ACTUAL_PERIOD_ROW_AND_SOURCE_BLINDNESS_ZH.md)：原周期行、全词齐次盲区与整数相容条件。
- [问题与归一化，§1](https://github.com/proffitteoy/Lobachevsky/blob/c1415b65b05e3f5e670587fd0ad5226419b377ad/docs/problem.md)：本文有限导子下降所用的 Lobachevsky 分布恒等式。
- [MAIN，§1](https://github.com/proffitteoy/Lobachevsky/blob/c1415b65b05e3f5e670587fd0ad5226419b377ad/proof/MAIN.md)：原共同 $\sin(2\pi/M)$ 归一化。

正文的一般证明承担全部模数与全部方向的量词；附带有限精确检查只核验公式实现，不认证任何全局连接值。


## D. 原完整反射返回的有限覆盖修复障碍

本节以固定提交的 source 重构恒等式和完整原点修复定理为输入，补充一个关于任意有限局部分歧覆盖的推论。所有 monodromy 均沿原稿同一组基点与路径定义，且完整边界状态、逆 Euler 状态及齐次核全部保留。

### 1. 结论与对象

固定原分母 \(M\ge3\)、原方向 \(q\) 和原允许整数 \(d\ge2\)。记原点 monodromy 为 \(B_0\)，\(1/16\) 的反射为 \(T\)，并令 \(E=(I-T)/2\)。令

\[
f_q=\operatorname{restore}(Ev_a(q))
\]

为原完整反射返回的实际标量恢复。这里 \(f_q\) 不等于原 Taylor 目标 \(a_q\)，也不等于原周期敏感投影的标量恢复。

**定理。** 对任意 \(R\in\mathbb C(z)[\partial_z]\)，若 \(Rf_q\) 在原点的某个有限局部分歧覆盖上单值，则

\[
\boxed{Rf_q=0.}
\]

单值可以只指穿孔邻域单值，不必预先要求可去、全纯或亚纯。因此，任何非零的此类微分输出都不能通过有限局部分歧覆盖成为算术 Taylor 芽。

### 2. 将重构公式推广到任意共同绕行倍数

令 \(L\) 为 \(2M\) 的任意正整数倍，并置

\[
\begin{aligned}
\Delta_L&=(B_0^L-I)^{10},&
\Omega_L&=\Delta_L(I-T),\\
\alpha_r&=2-\zeta_M^r-\zeta_M^{-r},&
\mu_{r,L}&=4L^{10}\alpha_r^5,
\qquad 1\le r\le s=\lfloor(M-1)/2\rfloor,\\
F_L(X)&=\prod_{r=1}^s(X-\mu_{r,L}),&
D_L&=F_L(0)^2>0,\\
H_L(X)&=\frac{F_L(X)^2-D_L}{X}.&&
\end{aligned}
\]

\(F_L,H_L\in\mathbb Z[X]\)。非中心的共轭源对被 Galois 群置换，故 \(F_L\) 的系数为有理代数整数。

需要核实的关键点，是原 source 返回恒等式在改变 \(L\) 后仍保留一阶参数导数。以下单源计算先固定 \(2\le d\le5\)，作用于原 raw 源；一般 \(d\) 随后在明确的源商中处理。固定 \(c=\cos(2\pi r/M)\)，原源稿使用

\[
Q_c(X)=X^4-2cX^2+1
\]

及单源返回恒等式

\[
(B_0-I)^{10}Q_c(B_0)(I-T)S
=4(2-2c)^6S,\qquad B_0S=S.
\]

\(Q_c\) 的根都是 \(2M\) 次单位根，且非中心、非零参数处不含 \(1\)。即使保留中心参数作为代数检查，其根重数也至多为 \(2\)。因为 \(2M\mid L\)，多项式

\[
h_L(X)=\left(\frac{X^L-1}{X-1}\right)^{10}
\]

在这些根上均有十重零，所以 \(Q_c(X)^2\mid h_L(X)\)。

在 \(2\le d\le5\) 的原 raw 源上，单重整除给出

\[
\Omega_L S_{r/M,d}=\mu_{r,L}S_{r/M,d}.
\]

双重整除保证一阶参数 jet 的余式及其一阶参数导数同时为零。具体地，令 \(c_0=\cos(2\pi r/M)\)、\(\delta=c-c_0\)，写 \(h_L=Q_{c_0}^2J\)，则

\[
h_L=Q_c(Q_c+4\delta X^2)J+4\delta^2X^4J.
\]

因此不能直接对离散参数上的等式求导的问题，在任意这样的 \(L\) 上都以同一个双重整除身份解决。每个实际源 jet 块仍为 \(\mu_{r,L}I+N_r\)，其中 \(N_r^2=0\)。由此在规范源商中有 \(F_L(\Omega_L)^2=0\)。

一般原固定 \(d\) 使用原稿的明确交织 \(J_d=(\theta+1)^{2d-4}\)，在所得 \(d=2\) 源商中使用上述同一谱恒等式；不声称恢复整个 raw 源。未被交织检测的 Euler 核继续保留在核空间中。这个交织与改变 \(L\) 没有冲突。

### 3. 完整状态与实际标量的重构

在规范源商的完整逆像 \(\mathcal W\) 中，令 \(N=\ker\pi\)。已有完整系统满足 \(T|_N=I\)。前节给出

\[
F_L(\Omega_L)^2\mathcal W\subseteq N,
\qquad \Omega_LN=0.
\]

所以原状态分解为

\[
\begin{aligned}
v_a&=h_L+s_L,&
h_L&=\frac{F_L(\Omega_L)^2}{D_L}v_a\in N,\\
s_L&=-\frac1{D_L}H_L(\Omega_L)\Delta_L(I-T)v_a.
\end{aligned}
\]

因 \(Eh_L=0\)，对完整状态先施加 \(E\)，再应用与解析继续交换的实际标量恢复，得到

\[
\boxed{
D_L f_q=-2E H_L(\Omega_L)\Delta_Lf_q.
}
\tag{FC}
\]

非交换算子的次序保持为 \(E H_L(\Omega_L)\Delta_L\)；没有交换 \(\Delta_L\) 与 \(E\)，也没有假设基点投影是水平联络分裂。

### 4. 有限覆盖上的单值性强迫输出为零

若 \(Rf_q\) 在某个有限局部分歧覆盖上单值，取该覆盖的局部次数 \(e\ge1\)。局部坐标可将覆盖写成 \(z=t^e\)，故

\[
B_0^e(Rf_q)=Rf_q.
\]

取前节 \(L=2Me\)，则

\[
\Delta_L(Rf_q)=(B_0^L-I)^{10}(Rf_q)=0.
\]

有理函数系数为单值函数；微分与解析继续交换。因此 \(R\) 与 \(B_0,T\) 及它们的全部群代数组合交换。将 \(R\) 作用于 (FC)，得

\[
D_LRf_q=-2E H_L(\Omega_L)\Delta_L(Rf_q)=0.
\]

\(D_L\ne0\)，所以 \(Rf_q=0\)，定理得证。算子系数的有限极点可从所选回路中避开，不影响证明。

### 5. 不能扩张的量词

此定理只处理完整反射返回 \(f_q\) 的有理系数微分输出。它不排除原 \(a_q\)、保留周期敏感性的 \(h_q\)、新的多重积分源或其他独立构造。它也不证明实际 saddle 探针非零。

不能未经证明将 \(R\) 的系数改为代数函数：这种系数可能在 \(T\) 的回路上发生变化，证明所需的交换关系随即失效。

### 来源

- [原规范 source 的统一有理重构，§§2–6](https://github.com/proffitteoy/Lobachevsky/blob/c1415b65b05e3f5e670587fd0ad5226419b377ad/research/structural-period/source-retraction-20261004/PROOF_ZH.md)。
- [原完整反射返回的有理微分修复障碍，§1](https://github.com/proffitteoy/Lobachevsky/blob/c1415b65b05e3f5e670587fd0ad5226419b377ad/research/routes/source-origin-repair-20261013/PROOF_READABLE_ZH.md)。

正文给出任意有限覆盖次数的证明；所作有限多项式整除检查只用于核验实现。

## E. 原 raw Source 的有限处费用与受限容量

日期：2026-10-18。本文区分外部已发表定理、本轮直接证明及仍未完成的接口。没有得到 Milnor 猜想 B 的完整证明。

**与已有仓库工作去重。** 原 ray 稿 §4 已将固定坏素数的指数费用计入完整公分母，§10 已显式使用 \(Q_M=M^8\prod_{p\mid M}p^{\lceil8/(p-1)\rceil}\) 及相应坐标与 LCM 阵列。因此，下面的 \(C_m\) 是既有整化方式在约分后单源上的复核，不能登记为新构造，也不能据此声称仓库遗漏了该费用。本轮补充的是 raw 单源的**精确坏素数赋值与前缀下界**、非多项式单源经固定微分处理的同率结论，以及一个明确多叶模板类的容量上界。

### 1. 已核对的一手文献与精确终点

1. F. Calegari、V. Dimitrov、Y. Tang，*The linear independence of 1, ζ(2), and L(2,χ₋₃)*，arXiv:2408.15403v2（218页）：<https://arxiv.org/pdf/2408.15403v2>。
2. 同文作者当前稿（220页）：<https://www.math.uchicago.edu/~fcale/papers/L2chi.pdf>。定理编号与下列引用一致；后半部页码比 arXiv v2 多一页。
3. 三位作者，*Arithmetic Holonomy Bounds and Effective Diophantine Approximation*，ICM 2026 Proceedings，3，356–376。正式出版信息：<https://authors.library.caltech.edu/records/meecf-0zp15>；可读预印本：<https://arxiv.org/pdf/2510.04156>。

**CDT Theorem 2.5.1。** 对一个在 \(\mathbb Q(x)\) 上线性无关的 holonomic 函数族 \(f_1,\ldots,f_r\in\mathbb Q[[x]]\)，若其第 \(i\) 行分母为 \(\prod_j\operatorname{lcm}(1,\ldots,\lfloor b_{ij}n\rfloor)\)，且每列由零段接一个固定正数构成，令 \(\sigma_i=\sum_jb_{ij}\)、\(\tau=r^{-2}\sum_i(2i-1)\sigma_i\)。同一 \(\phi:(\mathbb D,0)\to(\mathbb C,0)\) 必须使全部 \(f_i\circ\phi\) 在整个圆盘单值亚纯。若 \(\log|\phi'(0)|>\tau\)，则

\[
r\bigl(\log|\phi'(0)|-\tau\bigr)\le E(\phi),\qquad
E(\phi)=\iint_{\mathbb T^2}\log|\phi(z)-\phi(w)|\,d\mu(z)d\mu(w).
\]

其中函数数量是实际标量函数的线性秩；不能用188维或865维的某个状态实现直接替代。一般分母阵列须用 Theorem 8.0.1 的 \(\tau^{\flat\flat}\)，额外积分分母 \(n^{e_i}\) 须按 Theorem 6.0.2 加入 \(\tau^\sharp(e)\)。

**单叶条件。** Proposition 2.9.3 使用有限奇点分拆 \(\Sigma=\Sigma_0\sqcup\Sigma_1\)，要求 \(\phi\) 避开 \(\Sigma_1\)，全部 \(\phi^{-1}(\Sigma_0)\) 位于同一个可缩单叶 \(\Omega\)，且原函数在 \(\phi(\Omega)\) 全纯。一个路径上的配对或局部单射不替代这些条件。这里采用命题的明确全纯假设，不用“沿径向数值有界”替代可去性。

**数域形式。** 对 \(K\) 的全部复嵌入计数（共轭嵌入各计一次），归一化为

\[
S_K=\frac1{[K:\mathbb Q]}\sum_\sigma\log|\phi_\sigma'(0)|,
\qquad E_K=\frac1{[K:\mathbb Q]}\sum_\sigma E(\phi_\sigma).
\]

原稿 Remark 8.2.42 给出较强入口条件下的数域版本；仓库 `NUMBER_FIELD_RELAXED_CDT_ZH.md` 对先验 holonomic、纯 LCM 情形另行给出 relaxed 推导，其预算为 \(r(S_K-\tau)\le E_K\)。本轮核对了该推导的秩、共同 jet 跳跃集及有限处分歧因子，未发现额外乘一次域次数的理由。使用该版本时必须保留其 \(e_i=0\) 范围，且不能把命题本身当作 actual maps 已合法的证明。

最终矛盾须严格满足 \(S_K>\tau\) 和 \(r(S_K-\tau)>E_K\)。2026稿 Theorem 2.6 允许同时配置有限处 maps；这给出更多选择，也要求把相应有限处导数与能量一并计入。

### 2. 本轮定理一：原 raw Source 的固定坏素数费用

#### 2.1 固定对象

采用仓库实际 source 的原坐标及规范化。令 \(0<a<m\)、\((a,m)=1\)、\(\xi=a/m\)，固定整数 \(d\ge2\)，并写

\[
S_{\xi,d}(z)=\sum_{k\ge0}s_kz^k,
\quad
s_k=\frac{(4k+1)!\bigl[(1-\xi)_k(1+\xi)_k\bigr]^6}
{(k!)^{12}(k+1)^{2d}(1-\xi)_{2k}(1+\xi)_{2k}}.
\tag{1}
\]

原 \(r/M\) 通道先约成 \(a/m\)，不能始终以 \(M\) 代替实际约分后的 \(m\)。以下定理不需要假定任何周期关系。

#### 2.2 每阶精确赋值

**定理1。** 对每个 \(p\mid m\)，有

\[
v_p(s_k)=v_p((4k+1)!)-12v_p(k!)-2d\,v_p(k+1)-8k\,v_p(m).
\tag{2}
\]

因此令 \(A_{p,m}=8\bigl(v_p(m)+1/(p-1)\bigr)\)，则

\[
v_p(s_k)=-A_{p,m}k+O_{m,d}(\log(k+2)).
\tag{3}
\]

**证明。** 因 \((a,m)=1\)，对所有 \(j\ge1\)，整数 \(mj-a\) 与 \(mj+a\) 均为 \(p\)-单位。所以 \(v_p((1\pm\xi)_k)=-k\,v_p(m)\)，长度 \(2k\) 时为 \(-2k\,v_p(m)\)。把四个 Pochhammer 因子的赋值代回(1)，立得(2)。Legendre 公式 \(v_p(n!)=(n-s_p(n))/(p-1)=n/(p-1)+O(\log(n+2))\) 给出(3)。证毕。

#### 2.3 前缀共同分母具有同一主率

定义 \(D_n\) 为 \(s_0,\ldots,s_n\) 的最小正整数共同分母。则

\[
v_p(D_n)=\max_{0\le k\le n}\max(0,-v_p(s_k))
=A_{p,m}n+O_{m,d}(\log(n+2)).
\tag{4}
\]

**证明。** 取 \(k=n\) 给下界；对每个 \(k\le n\)，(3)的右侧不超过 \(A_{p,m}n+C\log(n+2)\)，给上界。此处系数随 \(k\) 的 \(O(\log k)\) 误差有统一常数，故最大值不能改变线性主项。

因此仅 \(p\mid m\) 的部分已经具有精确对数费用

\[
\sum_{p\mid m}v_p(D_n)\log p
=B_m n+O_{m,d}(\log(n+2)),\qquad
B_m=8\log m+8\sum_{p\mid m}\frac{\log p}{p-1}.
\tag{5}
\]

这是固定有限坏素数集的精确前缀费用；其他素数尚未计入。对 \(m\ge3\)，\(B_m\ge12\log3>13\)。若 \(m\) 含奇素因子，函数 \(p\mapsto p\log p/(p-1)\) 在 \(p\ge3\) 上递增，最小值来自 \(m=3\)；若 \(m\) 为二幂，则 \(m\ge4\)，相应值至少 \(24\log2>12\log3\)。

**直接后果。** 原 \(z\) 坐标中的 raw Source 不可能满足任何固定纯 LCM 分母类型，也不能仅用固定 \(k^e\) 与有限个 LCM 因子修复。对固定 \(p\)，这些分母的赋值至多 \(O(\log k)\)，而(3)需要线性费用。固定代数乘数 \(c_q(r)\ne0\) 只改变 \(O(1)\) 项。

这里“坏素数只有有限个”不意味着费用与逼近阶数无关。它们的赋值随阶数线性增长。

#### 2.4 复核已有尺度：显式清除全部 \(p\mid m\) 的线性费用

令

\[
C_m=m^8\prod_{p\mid m}p^{\lceil8/(p-1)\rceil}.
\tag{6}
\]

则对所有 \(k\ge0\) 与全部 \(p\mid m\)，

\[
v_p\bigl((k+1)^{2d}C_m^ks_k\bigr)\ge0.
\tag{7}
\]

**证明。** 由(2)，左侧恰为
\(v_p((4k+1)!)-12v_p(k!)+k\lceil8/(p-1)\rceil\)。
利用 \(8v_p(k!)\le8k/(p-1)\le k\lceil8/(p-1)\rceil\)，其不小于 \(v_p((4k+1)!)-4v_p(k!)\)。最后一项非负，因为 \((4k+1)!/(k!)^4\) 为整数。证毕。

所以对缩放芽 \(S_{\xi,d}(C_mz)\)，其前 \(n\) 项在这些坏素数处可以用 \(\operatorname{lcm}(1,\ldots,n+1)^{2d}\) 清分母。**(7)不声称全素数整性；对 \(p\nmid m\) 仍须建立实际 profile。**

此外，在“用正整数 \(C\) 缩放原变量，再要求固定 LCM 型”的范围内，(3)说明必须有 \(v_p(C)\ge8v_p(m)+\lceil8/(p-1)\rceil\)。故(6)在所列坏素数上的整数指数已最小。

### 3. 本轮定理二：固定微分算子不能免费消掉非多项式单源的坏素数主率

**定理2。** 固定 \(P\in K[z,\theta]\)，\(\theta=z\partial_z\)。若 \(PS_{\xi,d}\) 不是多项式，则对 \(p\mid m\) 及 \(\mathfrak p\mid p\)，其第 \(n\) 系数 \(h_n\) 满足

\[
v_{\mathfrak p}(h_n)
=-e_{\mathfrak p}A_{p,m}n+O_{P,m,d,K}(\log(n+2))
\tag{8}
\]

于全部充分大 \(n\)。其前缀共同分母有相同线性率。

**证明。** 把 \(P\) 写成有限和 \(\sum_{j,l}c_{jl}z^l\theta^j\)。因 \(s_n\ne0\) 且 \(s_{n-1}/s_n\) 为 \(n\) 的有理函数，对所有充分大的 \(n\)，存在固定 \(R_P(X)\in K(X)\)，使 \(h_n=s_nR_P(n)\)。若 \(R_P=0\)，则 \(PS\) 的尾项全部为零，输出是多项式，已排除。因此 \(R_P\ne0\)，除有限个整数外分子分母皆非零。

清除 \(R_P\) 系数的固定分母，写成 \(A(X)/B(X)\) 且 \(A,B\in\mathcal O_K[X]\)。非零 \(A(n)\) 的范数为非零整数，各嵌入的大小至多是 \(n\) 的固定幂，故 \(0\le v_{\mathfrak p}(A(n))=O(\log n)\)；\(B(n)\) 同理。于是 \(v_{\mathfrak p}(R_P(n))=O(\log n)\)。结合(3)与 \(v_{\mathfrak p}(s_n)=e_{\mathfrak p}v_p(s_n)\)，得(8)。前缀结论照(4)证明。证毕。

这一定理允许 \(P\) 杀掉原源或将其化成多项式；这种情形不受(8)限制。也不把单源结论自动推广到参数导数与多源聚合的真实约消。原 \(Pa_q\) 若已消除全部源通道，必须单独计算其实际 Taylor 算术，不能沿用本节下界。

### 4. 本轮定理三：指定的单原点、二重反射模板容量至多4

下面是一个明确受限的模板类，非全部 Source 延拓 maps 的分类。

**定理3。** 设 \(\phi:\mathbb D\to\mathbb C\) 全纯，\(\phi(0)=0\)、\(\phi'(0)\ne0\)、\(\phi^{-1}(0)=\{0\}\)，且 \(1-16\phi\) 的每个零点重数均为偶数。则

\[
|\phi'(0)|\le4.
\tag{9}
\]

**证明。** 因圆盘单连通且所有零点为偶重，可取全盘全纯平方根 \(w^2=1-16\phi\)、\(w(0)=1\)。令 \(u=(1-w)/2\)，则 \(\phi=u(1-u)/4\)。由 \(\phi^{-1}(0)=\{0\}\) 可知 \(u^{-1}(0)=\{0\}\)，且 \(u\) 在整个圆盘避开1。

CDT §2.9.5 的 modular lambda 极值性质给 \(|u'(0)|\le16\)：在 \(\Sigma_0=\{0\}\)、\(\Sigma_1=\{1,\infty\}\) 的 Proposition 2.9.3 模板中，\(\lambda'(0)=16\) 是最大值。这里 \(u\) 具有唯一简单零点，故可取原点的一个足够小单叶，使该命题的几何条件成立。因此 \(|\phi'(0)|=|u'(0)|/4\le4\)。证毕。

若额外要求 \(\phi\) 完全避开 \(1/16\)，直接对 \(16\phi\) 应用相同 lambda 极值，得到更强的 \(|\phi'(0)|\le1\)。

#### 4.1 与实际 Source 的关系

对(1)直接用 Gamma 比值或 Stirling 公式得到 \(s_k\sim c_{\xi,d}16^kk^{1/2-2d}\)，\(c_{\xi,d}\ne0\)，所以原点半径为 \(1/16\)。在该点的非整局部指数是 \(2d-3/2\)，与实际系统的二阶反射一致。在一个确实具有非零该分支系数的到达分支上，拉回后亚纯要求穿越重数为偶数。因此(9)覆盖“唯一原点原像，并通过偶分歧统一吸收 source 反射”的模板。

原系统额外 saddle 或其他坏叶只会给这类模板增加条件；不能放宽(9)。但以下两项尚未证明，故不能把(9)提升为任意 source map 的普遍上界：

- 任意合法 map 是否必须只有一个原点原像；
- 在任意新 stem 到达 \(1/16\) 后，实际被使用的所有源分支中是否必有一个非零反射系数。某条到达分支若恰落在反射不变超平面，偶重条件就未必必要。

允许多个原点原像、改用更复杂共同覆盖或用真实换支消去的构造仍在本定理范围之外。

这个限制不能省略。对任意实数 \(T>0\)，令

\[
\phi_T(z)=\frac{e^{Tz}(1-e^{Tz})}{4}.
\]

则 \(\phi_T(0)=0\)、\(|\phi_T'(0)|=T/4\)，而
\(1-16\phi_T=(2e^{Tz}-1)^2\)，所以所有 \(1/16\) 原像均具有偶重分歧，但导数没有统一上界。当 \(T>2\pi\) 时，原点在圆盘内具有多个原像。这个反例只针对几何条件的放宽；它不声称 \(S\circ\phi_T\) 真正全盘单值。是否能沿连接这些原像的实际路径返回全纯源分支，恰是需要另证的 holonomy 问题。

#### 4.2 这个模板类不能支付原 raw Source 的坏素数费用

若用(6)清除固定坏素数的线性部分，缩放后的芽是 \(g(z)=S(C_mz)\)。原合法 \(\phi\) 对应 \(\widetilde\phi=\phi/C_m\)，而

\[
\log|\widetilde\phi'(0)|=\log|\phi'(0)|-\log C_m,
\qquad E(\widetilde\phi)=E(\phi)-\log C_m.
\tag{10}
\]

因此(9)给 \(|\widetilde\phi'(0)|\le4/C_m<1\)（\(m\ge3\)）。任意非负 \(\tau\) 都无法满足最初的正预算条件。这个排除对所有固定 \(d\ge2\)、所有既约 \(0<a<m\)、\(m\ge3\) 成立，且没有把其他素数费用设为负。

对实际秩为 \(r\) 的同坐标函数族，其 archimedean 净量在这个坐标缩放下精确增加 \((r-1)\log C_m\)。这解释了为何 \(C_m\) 虽只依赖固定导子，其 \(C_m^n\) 效应仍不能作为“固定费用”删除。

### 5. 本轮定理四：纯扩域不改变归一化预算

设所有实际 Taylor 系数原在 \(F\)，\(K/F\) 为有限扩张。以 \(\mathfrak D_{F,n}\) 表示一个给定系数前缀的完整分母理想。则

\[
\mathfrak D_{K,n}=\mathfrak D_{F,n}\mathcal O_K,
\qquad
\frac{\log N_{K/\mathbb Q}\mathfrak D_{K,n}}{[K:\mathbb Q]}
=\frac{\log N_{F/\mathbb Q}\mathfrak D_{F,n}}{[F:\mathbb Q]}.
\tag{11}
\]

**证明。** 对 \(\mathfrak P\mid\mathfrak p\)，每个系数的赋值乘 \(e(\mathfrak P/\mathfrak p)\)，取各系数负赋值的最大值与该乘法相容，故有理想延拓式。利用 \(\sum_{\mathfrak P\mid\mathfrak p}ef=[K:F]\)，得到范数式。

同一有限函数族的 \(F(x)\)-独立性在 \(K(x)\) 上保持。证明可将一个给定次数的多项式关系化为系数在 \(F\) 的线性方程，常数扩张不改变秩。若每个 \(K\) 嵌入使用其限制到 \(F\) 的同一 map，则每个 \(F\) 嵌入恰重复 \([K:F]\) 次，故 \(S_K=S_F\)、\(E_K=E_F\)。

因此，把几何定义域从 \(F\) 扩到 \(K\) 不会使实际好嵌入收益自动变大，也不额外平白损失一次域次数。若在 \(K\) 中另造新函数或新 maps，那是新的数学输入，不能援引“扩域本身”取得收益。

固定非零代数乘数同样只改变前缀费用的常数项，故不能消掉(5)。若用代数数 \(c\in K\) 缩放变量，要求 \(S(cz)\) 在 \(p\mid m\) 各处具有纯 LCM 型至少需要
\(v_{\mathfrak p}(c)\ge e_{\mathfrak p}A_{p,m}\)。所有这些有限处的归一化费用仍至少为 \(B_m\)。分歧允许更细的分数指数，不允许免除它们的乘积公式费用。

### 6. 同一函数包的无条件基线支配

这是一个便于使用的形式判据。假设某套 maps 对一个无条件存在的独立 \(r\) 函数族合法，分母费用为 \(\tau_0\)。若某个关系条件下拟使用的另一套函数也只有秩 \(r\)，用相同 maps，且所需费用 \(\tau\ge\tau_0\)，则不存在 CDT 负预算。

证明：若 \(S\le\tau\)，入口已经失败。否则 \(S>\tau_0\)，无条件族给 \(E\ge r(S-\tau_0)\)，从而 \(E-r(S-\tau)\ge r(\tau-\tau_0)\ge0\)。

raw Source、其规范参数导数及所有固定代数微分组合均无条件存在。若最终函数包及其 maps 的合法性只使用这些源输入，不使用原周期关系所带来的新分支消去，那么该函数包本身就是无条件基线，CDT 定理禁止其产生负预算。要逃离这个判据，需要证明关系改变了实际可用 maps、独立秩或真实算术类型中的至少一项。

还可定量表述单嵌入收益：若同秩基线费用为 \(\tau_0\)，只有嵌入集合 \(T\) 的 maps 改变，令 \(\delta S_\sigma\)、\(\delta E_\sigma\) 为其未经平均的变化，则获胜必要条件为

\[
\sum_{\sigma\in T}\bigl(r\delta S_\sigma-\delta E_\sigma\bigr)
>[K:\mathbb Q]\,r(\tau-\tau_0).
\tag{12}
\]

这只是一条必要条件；基线本身可能没有达到它的 CDT 上界，实际要求会更强。

### 7. 本轮确定结论与尚未完成的工作

**本轮补充。** 原 raw Source 的逐阶坏素数赋值、前缀共同分母主率、非多项式单源的固定微分保持主率、指定二重反射模板的 \(|\phi'(0)|\le4\)、该模板支付 raw Source 后不能满足正预算，以及同对象纯扩域的预算不变性。显式坏素数整化 \(C_m\) 与此类费用本身在原 ray 稿中已经存在，本轮仅给单源直接证明并核清范围。

**条件性使用。** 若最终 Source 函数包确实保留某个非零 raw value 源，则本轮费用对该坐标存在；若某个 map 满足定理3的两个全局几何条件，则容量界适用。二者不能未经证明移植到已经消源的 \(Pa_q\) 或所有任意 stem 模板。

**仍未完成。** 原 \(a_q\) 的保周期消源算子及非零性；所有关系方向的实际配对；同一整数 continuation word；关系专属的新共同叶；最终使用函数的实际独立秩；全部 finite-place profile 和严格负预算。

本轮结果缩小了仍可推进的对象：可继续研究真正消除昂贵源通道且保留原周期的 \(Pa_q\)，或越过上述唯一原点/统一二重反射模型的新全局延拓。它没有把剩余接口宣布为已证。

### 8. 核验来源

raw Source 公式见仓库：

- `research/structural-period/source-retraction-20261004/PROOF_ZH.md` §1。
- `research/structural-period/global-transport-20261002/lobachevsky-full-source-closure-20261002/ACTUAL_FULL_SOURCE_CLOSURE.md`。
- `research/routes/source-origin-repair-20261013/PROOF_READABLE_ZH.md` §§5–6。
- 已有完整尺度与费用：`research/structural-period/ray-sheet-research/ray-recovery/ACTUAL_RAY_G_FUNCTION_AND_SINGLE_PERIOD_BRANCH_ZH_RECONSTRUCTED.md` §§4、10。


计算复核：对 \(m\in\{3,4,5,6,7,8,9,10,11,12,15,16,25\}\)、所有既约 \(0<a<m\)、\(d\in\{2,5,8\}\)、\(0\le k\le12\) 及 \(p\mid m\)，用 Python 标准库 `Fraction` 从(1)精确构造有理数，检查(2)和(7)，共3822项全部通过。这只复核有限阶公式实现，定理的全阶结论由上文证明给出。


## F. 核验记录与证明的准确覆盖范围

本稿的一般结论由符号证明承担。有限核验只用于发现符号、归一化和实现错误，不承担从有限模数推到全部模数的论证。

| 核验对象 | 实际检查 | 结果与范围 |
|---|---:|---|
| Hermite 隔离多项式 | 98 个精确身份，四组不同有理特征值模型 | 通过；不是实际解析连接矩阵的评价 |
| raw Source 的精确系数 | 1,296 组有理系数 | 使用整数与有理数运算 |
| 坏素数逐阶赋值 | 2,160 条精确等式 | 通过；渐近主率由正文证明 |
| 显式坏素数整化 | 2,160 条精确整性检查 | 通过；不声称 raw Source 全素数整性 |
| 有限导子 Fourier 下降 | 292 条圆分多项式商环中的精确身份 | 六组周期提升；不评价未知周期 |
| 扩大原点绕行 | 9 条双重整除身份 | 与正文的任意 \(L\) 证明相互核对 |
| 直接源整数单值化词 | 126 组有理矩阵精确检查 | 通过；只核对真实整数词的作用约定 |
| 奇特征谱归一化 | 39 组普通浮点诊断 | 最大绝对差约 \(2.33\times10^{-15}\)，不作为非零证书 |

上述 raw 系数检查覆盖已约分参数的分母 \(3,4,5,6,8,10,12,15,18\)，固定 \(d=2,5,8\)，阶数 \(1\) 至 \(12\)。这些具体范围不能替代正文的全参数证明。

没有取得以下任何一种认证：原高维 Source 的一个全局 saddle 探针非零证书、92 维实际运输的闭合证书、扩大积分族的严格负预算、或原猜想的全模数线性无关性证明。谱诊断使用普通 53 位二进制浮点数，没有被写成区间证明。

## G. 尚未闭合的精确命题

本轮对新的直接周期积分族已经把以下环节接在同一实际对象上：

1. 原关系 \(\mathcal V_N(q)=0\) 恰消去一个真实对数分支；
2. 原点 Taylor 系数位于明确数域，全部有限处有共同分母证书；
3. 同一标量族的独立秩已经证明；
4. 实际整数交换子给出第二个全纯原点叶；
5. 原关系下存在一个包含两条原点叶和原支 \(1\) 叶的共同全纯圆盘；
6. 给定任意映射时，全部原像的合法性有明确整数和留数判据。

仍然必须证明：对每个非零假设关系方向，这种全局解析优势能够在**同一函数族、同一分母证书、全部嵌入的实际映射**上达到严格负预算。正文 B 的同秩基线已经排除最简四维包目前使用的两张费用表；扩大后的包有完整候选费用，但没有获胜映射。

原高维 Source 的另一部分推进仍有独立缺口：谱隔离后，至少一个固定实际探针的非恒零性及完整 Fourier 截止尚未认证。因此，有限导子归约仍是带明示前提的定理，不能记为所有原方向的检测已经完成。

单纯扩大词典、增加状态维数或重复有限数值搜索，不会自动填补这些缺口。将普通点返回视为全局单值，或假定原周期关系在 Galois 作用下稳定，也没有得到所需证明。正文已分别给出相关限制，并保留真正可改变费用、产生新合法映射或改善全局解析域的新构造空间。

**最终数学状态：线路⑥取得了新的全参数关系敏感源、整数延拓与共同叶结果，以及可审查的实际预算和排除定理；Milnor 猜想 B 的无条件证明仍未完成。**
