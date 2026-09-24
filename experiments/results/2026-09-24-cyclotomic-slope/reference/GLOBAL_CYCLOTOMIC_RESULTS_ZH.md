# 一般 N 的圆分 Padé 原型：形式模块、严格判据、全嵌入限制与有限证书

日期：2026-09-24。仓库读取基准：`proffitteoy/Lobachevsky@50e7305b74f1292a1ecbd043cb27e58087dcc467`。

**结论状态：本报告没有证明 Milnor 猜想 B，也没有证明 N=12。** 本轮已把研究对象改为参数化的一般 N，给出若干全 N 的结构证明、一个明确的满维充分判据、一个端点预约束的圆分 Type-I 构造及其严格余项上界，并完成五个参数的 20 组精确有限阶实验及 20 组格选择复核。报告中的本轮证明仍应接受独立数学审稿；不声称下述初等结构引理具有文献优先权。

远程仓库未修改。本文件与程序组成独立可复现提交包。

## 0. 目标、证据分级与本轮完成项

沿用仓库归一化，令 $\Lambda(\theta)=-\int_0^\theta\log|2\sin u|\,du$，$I_N=\{a:0<a<N/2,\gcd(a,N)=1\}$，$r=\varphi(N)/2$，$\theta_N=(\Lambda(\pi a/N))_{a\in I_N}$。目标为 $\dim_{\mathbb Q}\langle\theta_N\rangle=r$，不额外加入常数 1。

本轮的证明层包括：有限及全局 Kubert 模块接口；全圆分评价矩阵的非退化及显式奇异值下界；充分长的代数截断构成奇圆分空间的有理基；实圆分域中的有理微分系统；带行列式因子的满维判据；指定 Padé 构造的端点、局部单值化差及积分余项公式；该积分主因子的最优指数上界。

有限验证层包括：$N=5,8,12,15,16$，$(n,m)=(3,1),(4,1),(6,2),(8,2)$ 的精确辅助行列式、Taylor 消失、目标端点、所选整数矩阵和有理误差上界；另有 LLL 选行后的精确上界复核。90 位浮点计算只作事后诊断。

未完成的部分是：上述特定辅助矩阵在某个无限子列上的非退化；实际提升系数与整数目标子式之间的统一数量关系；最终认证判据量沿无限子列趋零。文献中的 holonomy 或线性无关判据没有代替这些工作。

## 1. 全圆分评价矩阵：无条件非退化，但单个评价仍可能有有理核

定义实矩阵

$$
M_N=\bigl(\Lambda(\pi ab/N)\bigr)_{a,b\in I_N}.
$$

角度按奇性和周期性解释，无须把 $ab$ 强行留在 $I_N$ 内。

### 命题 1.1

对每个 $N\ge3$，$M_N$ 可逆，而且 $s_{\min}(M_N)>1/(4N)$。

**证明。** 令 $\chi$ 为模 N 的奇特征，其本原诱导特征为模 f 的 $\chi^*$。设 $\tau(\chi^*)=\sum_{a\bmod f}\chi^*(a)e^{2\pi ia/f}$。绝对收敛的二重级数与有限求和允许交换；二重对数分布关系给出

$$
\sum_{u\in(\mathbb Z/N)^\times}\chi(u)\operatorname{Li}_2(\zeta_N^u)
=\frac fN\tau(\chi^*)L(2,\overline{\chi^*})
\prod_{\substack{p\mid N\\p\nmid f}}(1-p\chi^*(p)). \tag{1.1}
$$

具体地，先对全部模 N 剩余类按模 f 分组，得到 $f/N$；再对 $p\mid N,p\nmid f$ 的非单位剩余类作容斥。限制 $d\mid u$ 的项会多出 $d\chi^*(d)$，故容斥因子确为 $1-p\chi^*(p)$。这一点不能把非本原特征误作本原特征略去。

因为 $\Lambda(\pi x)=(\operatorname{Li}_2(e^{2\pi ix})-\operatorname{Li}_2(e^{-2\pi ix}))/(4i)$，奇性给出

$$
S_\chi:=\sum_{u\in(\mathbb Z/N)^\times}\chi(u)\Lambda(\pi u/N)
=\frac f{2iN}\tau(\chi^*)L(2,\overline{\chi^*})
\prod_{\substack{p\mid N\\p\nmid f}}(1-p\chi^*(p)). \tag{1.2}
$$

$I_N$ 上的奇特征向量除以 $\sqrt r$ 构成酉基。变量替换 $u=ab$ 说明 $M_N$ 把 $\chi$ 向量送到 $S_\chi/2$ 倍的 $\bar\chi$ 向量。因此奇异值恰为

$$
\frac{f^{3/2}}{4N}|L(2,\overline{\chi^*})|
\prod_{\substack{p\mid N\\p\nmid f}}|1-p\chi^*(p)|. \tag{1.3}
$$

这里 $|\tau(\chi^*)|=\sqrt f$。绝对收敛 Euler 乘积给出 $|L(2,\bar\chi^*)|\ge\prod_p(1+p^{-2})^{-1}=\zeta(4)/\zeta(2)>1/2$；各剩余因子至少为 $p-1\ge1$，而奇本原特征的导子 $f\ge3$。代入即得所述较粗下界。证毕。

### 推论 1.2：不能要求同一非零整数形式在所有共轭目标上都趋零

对任意实向量 q，

$$
\max_{b\in I_N}\left|\sum_{a\in I_N}q_a\Lambda(\pi ab/N)\right|
>\frac{\|q\|_2}{4N\sqrt r}\qquad(q\ne0). \tag{1.4}
$$

所以 $q\in\mathbb Z^r\setminus\{0\}$ 时右端有固定正下界。这只排除“所有共轭目标值共同趋零”的要求；同时逼近各处的非零值、使各自逼近误差小，并不受此禁阻。

这里没有给超越周期定义 Galois 作用。我们比较的是明确写出的 r 组实数；后文对代数系数的嵌入产生相应解析函数，再在指定路径上评价。

## 2. Kubert 模块：一般 N 的形式步骤可以完整结束

令 $F_N^-$ 为符号 $e_a$（$a\bmod N$）的有理空间，模去 $e_{-a}=-e_a$。对每个素数 $p\mid N$ 及 $b\bmod N/p$，再模去关系

$$
e_{pb}-p\sum_{j=0}^{p-1}e_{b+jN/p}. \tag{2.1}
$$

所得空间记为 $U_2^-(N)$。

### 命题 2.1

本原符号 $e_a$，$a\in I_N$，构成 $U_2^-(N)$ 的有理基。特别地，$\dim_{\mathbb Q}U_2^-(N)=r$。

**生成性。** 以 $e_{a/d}$ 记分母恰为 d 的符号，其中 $d\mid N$，$\gcd(a,d)=1$。若 $pd\mid N$ 且 $p\mid d$，分布关系把 $e_{a/d}$ 表为分母恰为 pd 的 p 个本原符号之和乘 p。

若 $p\nmid d$，p 个提升中恰有一个约分回分母 d，其分子为 $p^{-1}a\bmod d$。故

$$
e_{a/d}-p e_{p^{-1}a/d}
=p\sum_{\substack{0\le j<p\\p\nmid a+jd}}e_{(a+jd)/(pd)}. \tag{2.2}
$$

置 $T_pe_{a/d}=e_{p^{-1}a/d}$。这是有限阶置换，设阶为 h，则

$$
(I-pT_p)^{-1}=\frac{I+pT_p+\cdots+p^{h-1}T_p^{h-1}}{1-p^h}. \tag{2.3}
$$

所以分母 d 的全部符号仍能由分母 pd 的本原符号表示。沿素因子逐次升到 N，即得生成性。奇性已处理分母 1、2 的零符号。

**独立性。** 对每个 $b\in I_N$，映射 $e_a\mapsto\Lambda(\pi ab/N)$ 尊重 (2.1)，因为 b 与 N 的每个素因子互素，故会置换关系中的 p 个提升。这些评价在本原符号上的矩阵正是 $M_N$，由命题 1.1 可逆。因此形式符号独立。证毕。

### 命题 2.2：有限模块确实嵌入全局模块

若 $N\mid M$，自然映射 $U_2^-(N)\to U_2^-(M)$ 单射。理由是每个模 N 单位 b 都可提升为模 M 单位 c；模 M 的 c-评价限制到分母 N 后即为模 N 的 b-评价。若本原 N 符号在更大模块中出现关系，所有这些评价都会为零，与 $M_N$ 可逆矛盾。

一般全局关系只有有限多个符号和整数分布参数，均包含在足够大的有限分母模块中；复合分布由素数分布迭代产生。因此全局奇 Kubert 模块是上述有限模块的单射直极限。没有遗漏“更大分母可能带回额外关系”的检查。

**现在真正的猜想是一个指定标量评价 $\operatorname{ev}_N:U_2^-(N)\to\mathbb R$ 的单射性。** 多评价矩阵可逆只证明形式模块无额外关系，不能推出这个指定评价单射。

## 3. 共同归一化与 1+φ(N) 维有理微分系统

令 $\zeta=\zeta_N$，$T=\zeta+\zeta^{-1}$，$K^+=\mathbb Q(T)$，$\omega=\zeta-\zeta^{-1}$。对 $a\in I_N$ 定义

$$
h_a(z)=\frac{\operatorname{Li}_2(\zeta^az)-\operatorname{Li}_2(\zeta^{-a}z)}{\omega},\qquad
h_a(1)=\frac{2}{\sin(2\pi/N)}\Lambda(\pi a/N). \tag{3.1}
$$

右端全部坐标乘了同一个非零实数，故有理关系完全不变。这与对每个坐标分别除以不同的代数正弦因子有本质区别。

定义 $u_0=0,u_1=1,u_{k+1}=Tu_k-u_{k-1}$，以及 $v_0=2,v_1=T,v_{k+1}=Tv_k-v_{k-1}$。于是 $u_k=(\zeta^k-\zeta^{-k})/\omega$，$v_k=\zeta^k+\zeta^{-k}$，且

$$
h_a(z)=\sum_{k\ge1}\frac{u_{ak}}{k^2}z^k,\qquad
B_a(z)=1-v_a z+z^2. \tag{3.2}
$$

所有有限阶 Taylor 系数都在 $K^+$ 中。令 $g_a$ 为 (3.1) 中把 $\operatorname{Li}_2$ 换成 $\operatorname{Li}_1$ 后的函数，则 $h_a'=g_a/z$，$g_a'=u_a/B_a$。

以 $1,T,\ldots,T^{r-1}$ 为幂基，令 C 为乘 T 的有理矩阵，$e_0=(1,0,\ldots,0)^t$。把 $g_1,h_1$ 分解为幂基下的坐标函数 $\mathbf g,\mathbf h$，得到

$$
\frac d{dz}\begin{pmatrix}1\\\mathbf g\\\mathbf h\end{pmatrix}
=
\begin{pmatrix}
0&0&0\\
(I-zC+z^2I)^{-1}e_0&0&0\\
0&z^{-1}I&0
\end{pmatrix}
\begin{pmatrix}1\\\mathbf g\\\mathbf h\end{pmatrix},\qquad
\det(I-zC+z^2I)=\Phi_N(z). \tag{3.3}
$$

系统维数为 $1+2r=1+\varphi(N)$。本原圆分根、0、无穷远是该写法的奇点，均为正则奇点；有限极点和无穷远的留数是幂零矩阵，局部指数全为 0。0 对选定解析解可去，但不据此宣称整个系统在 0 无奇性。

**$z=1$ 是常点。** $N\ge3$ 时 $\Phi_N(1)\ne0$。Taylor 收敛圆碰到其他单位根，与目标 1 自身成为奇点是两回事。

对 $b\in I_N$，系数嵌入 $\sigma_b(T)=v_b$ 满足 $\sigma_b(h_a)=h_{ab}/u_b$，其中右边先按幂级数再沿 $[0,1]$ 评价。原目标整数 q 不变；另一个嵌入对应另一组明确的 $\Lambda(\pi ab/N)$。坐标函数 $\mathbf h(1)$ 与原目标的关系涉及代数矩阵，不能直接把两者的有理维数等同。

## 4. 全维终点：带行列式因子的整数矩阵判据

令 $r\ge2$，$\theta\in\mathbb R^r\setminus\{0\}$，$Q_n\in M_r(\mathbb Z)$ 满秩。令 $\varepsilon_n=\|Q_n\theta\|_\infty$；令 $C_{r-2}(Q_n)$ 为所有 $(r-2)$ 阶子式绝对值的最大值，约定 $C_0=1$；令 $\Delta_{r-1}(Q_n)$ 为所有 $(r-1)$ 阶子式的正最大公因数。

### 定理 4.1

如果沿某个无限子列

$$
\frac{C_{r-2}(Q_n)}{\Delta_{r-1}(Q_n)}\,\varepsilon_n\longrightarrow0,\qquad \det Q_n\ne0, \tag{4.1}
$$

则 $\theta$ 的 r 个坐标在 $\mathbb Q$ 上线性无关。

**证明。** 假设存在固定 $b\in\mathbb Z^r\setminus\{0\}$，$b\cdot\theta=0$。由于 Q 满秩，可用 b 替换 Q 的某一行而使所得 B 仍可逆。沿替换行展开，$\det B$ 是 Q 的 $(r-1)$ 阶子式的整数线性组合，所以 $|\det B|\ge\Delta_{r-1}(Q)$。

固定 $\theta_j\ne0$。把 B 的第 j 列替换为 $B\theta$，新行列式为 $\theta_j\det B$。新列中 b 所在行恰为零，其余 r−1 项绝对值至多 $\varepsilon$。沿此列展开，再沿各余子式中的 b 行展开，得到

$$
|\theta_j|\Delta_{r-1}(Q)
\le(r-1)^2\|b\|_\infty\,C_{r-2}(Q)\varepsilon. \tag{4.2}
$$

与 (4.1) 矛盾。证毕。

这个初等行列式版本属于 Siegel 型多形式思路；相关一般框架可对照 Fischler [S1] §4.3。此处给出完整证明，未把它冒称为新发明。

若 $H_n=\max|q_{ij,n}|$，则 $C_{r-2}\le(r-2)!H_n^{r-2}$，故更粗但易用的充分条件是 $H_n^{r-2}\varepsilon_n\to0$。若高度和误差分别有指数上界 $e^{(\sigma+o(1))n}$、$e^{-(\tau+o(1))n}$，则 $\tau>(r-2)\sigma$ 足够。

$r=2$ 时恢复两个独立整数方向的形式同时趋零。$r=4$ 时出现二阶子式，粗略高度损耗为 $H^2$。不要求每个真实形式分别非零，也不要求整数阶数连续或具有正固定指数余量。

**整倍缩放检查。** 将 Q 乘正整数 D 后，$\varepsilon,C,\Delta$ 分别乘 $D,D^{r-2},D^{r-1}$，故 (4.1) 的量完全不变。辅助系数清分母后不能把同一个 D 重复算成收益或损失。

**反例提醒。** 对 $\theta=(1,\sqrt2,1+\sqrt2)$，取相邻 Pell 逼近给出的两行 $(-p_n,q_n,0),(-p_{n+1},q_{n+1},0)$，再加 $(1,1,-1)$，可得满秩整数矩阵且三个形式都趋零；三个数仍有有理关系。这验证了高维时确实需要高度/子式条件。

## 5. 充分长代数截断的非零性已经可以无条件证明

令 $K=\mathbb Q(\zeta)$，$K^- =\{x\in K:\bar x=-x\}$，并定义

$$
t_{a,J}=\sum_{k=1}^J\frac{\zeta^{ak}-\zeta^{-ak}}{k^2}\in K^-.
$$

### 命题 5.1

对每个整数 $J>N\varphi(N)=2Nr$，$\{t_{a,J}:a\in I_N\}$ 构成 $K^-$ 的有理基。因而对任意非零 $q\in\mathbb Q^r$，$\sum_aq_at_{a,J}\ne0$。

**证明。** 取 b-嵌入形成 r×r 矩阵。其极限是 $4iM_N$。每个矩阵元的截断误差小于 $2/J$，故算子范数误差小于 $2r/J$。由命题 1.1，$s_{\min}(4iM_N)>1/N$。所选 J 保证误差小于这个下界，截断矩阵可逆。r 个元素属于 r 维有理空间 $K^-$，所以构成有理基。证毕。

这解决了一个具体的全阶代数非零性问题，但没有证明真实周期形式非零。它也不自动证明后文任意 Padé 提升的特殊行列式非零。

若令 $D_J=\operatorname{lcm}(1,\ldots,J)^2$，则 $A_J=D_J\sum_aq_at_{a,J}$ 对整数 q 是非零代数整数。假定一个指定实周期关系成立，两个复共轭嵌入中的截断误差为 $O_q(J^{-1})$，其余嵌入可用常数界控制，得到粗范数上界

$$
|N_{K/\mathbb Q}(A_J)|\le C_{q,N}\frac{D_J^{\varphi(N)}}{J^2}. \tag{5.1}
$$

这个具体上界并不趋零；仅 $D_J\ge J^2$ 就足以看出它不是可用的趋零界。可能的更精细公因子约消不由 (5.1) 排除。范数小于 1 会迫使代数整数为零，不能反过来凭这件事制造非零性；这里非零性来自独立的命题 5.1。

## 6. 端点预约束、圆分局部控制的 Type-I 原型

选整数 $n>2m\ge0$，置 $s=n-2m$，$M=n+rs$。对预先给定 $q\in\mathbb Z^r$，构造

$$
\begin{aligned}
P_0(z)&=(1-z)U_0(z),\
P_a(z)&=B_a(z)^m\left(\frac{q_a}{B_a(1)^m}+(1-z)U_a(z)\right),\
R(z)&=P_0(z)+\sum_{a\in I_N}P_a(z)h_a(z).
\end{aligned} \tag{6.1}
$$

其中 $\deg U_0\le n-1$，$\deg U_a\le s-1$。这些是 $K^+$ 上的多项式；端点自动满足 $P_0(1)=0$、$P_a(1)=q_a$，原目标没有改变。

要求 $R=O(z^M)$。除以 $1-z$ 后，用 $U_0$ 消去前 n 个系数，剩下 $rs\times rs$ 的辅助系统。行由 $k=n,\ldots,M-1$ 编号，列由 $(a,j)$，$0\le j<s$ 编号，矩阵元为

$$
\mathsf A_{k,(a,j)}=[z^{k-j}]B_a(z)^mh_a(z). \tag{6.2}
$$

右端为 $-[z^k]\sum_a q_aB_a(z)^mh_a(z)/(B_a(1)^m(1-z))$。若 $\det\mathsf A\ne0$，每个整数 q 均有唯一提升。程序以 $q=e_1,\ldots,e_r$ 同时求解，存储精确主元和行列式。

### 6.1 控制的确切局部条件

$h_a$ 的两个分支点为 $\zeta^{\pm a}$。绕对应分支点的单值化差为非零常数倍的 $\log(z/c)$，它在 $c$ 处一阶消失。$B_a^m$ 因子把这一差提高到至少 $m+1$ 阶，奇异项形如 $O((z-c)^{m+1}\log(z-c))$。

这是一种圆分多点的**奇异部分抑制**。本构造没有要求余项的全部正则 jet 在每个圆分点高阶消失；后者可能引入未知特殊值，不能冒充有限代数线性条件。本报告没有声称得到完整 multipoint perfectness 定理。

由各函数独有的分支点，可以证明 $1,h_a$ 在 $\mathbb C(z)$ 上函数线性无关；但这种函数独立性不保证 (6.2) 的每个特定次数图样都正规。本轮只精确证实列出的有限图样。

### 6.2 严格积分误差界

写 $P_a=B_a^mS_a$，$\deg S_a\le s$。定义 $\delta_a=\min_{0\le t\le1}|1-\zeta^at|>0$、$k=M-n=rs$，以及正有理数

$$
I(k,m)=\int_0^1t^{k-1}(1-t^2)^m(-\log t)\,dt
=\sum_{j=0}^m\frac{(-1)^j\binom mj}{(k+2j)^2}. \tag{6.3}
$$

则原 Lobachevsky 整数形式满足

$$
\left|\sum_aq_a\Lambda(\pi a/N)\right|
\le\frac{I(k,m)}2\sum_a\frac{\|S_a\|_1}{\delta_a}. \tag{6.4}
$$

**证明。** Taylor 消失使 $R(1)$ 仅剩从 M 开始的尾项。用 $j^{-2}=\int_0^1t^{j-1}(-\log t)dt$，逐项求几何级数，乘回 $\omega/(4i)$ 后，a 对应的积分括号为

$$
\frac1{4i}\int_0^1t^{M-1}(-\log t)
\left(\frac{\alpha^MP_a(\alpha^{-1}/t)}{1-\alpha t}
-\frac{\alpha^{-M}P_a(\alpha/t)}{1-\alpha^{-1}t}\right)dt,\qquad\alpha=\zeta^a.
$$

由于 $|B_a(\alpha^{-1}/t)|\le t^{-2}(1-t^2)$，$|S_a(\alpha^{-1}/t)|\le t^{-s}\|S_a\|_1$，另一项有相同界，且 $2m+s=n$，即得 (6.4)。交换积分与求和可由有限多项式及 $M>n$ 时尾级数的绝对收敛保证。证毕。

同一证明可分别用于每个实嵌入，对应其各自的 $\Lambda(\pi ab/N)$。实现使用 $\Psi_N$ 的有理根隔离区间和有理区间 Horner 运算，给出每个 $\|S_a\|_1$ 的认证上界。$\delta_a$ 的倒数用有理平方根下界包围。

辅助多项式不必先清分母，端点 q 已是整数。若要使用代数整数范数，可另清辅助分母并同时归一化端点；这不会改变定理 4.1 的判据量。程序仍记录原始辅助共同分母，避免把它丢失。

## 7. 指数账本：当前显式尾因子的收益只有对数级

固定 r，设 $m/n\to\rho\in(0,1/2)$，$a=r(1-2\rho)$。Laplace 极值计算给出

$$
I(r(n-2m),m)=\exp\{-\eta_r(\rho)n+o(n)\},\qquad
\eta_r(\rho)=\frac12\bigl((a+2\rho)\log(a+2\rho)-a\log a-2\rho\log(2\rho)\bigr). \tag{7.1}
$$

令 $p_r\in(0,1)$ 为 $p_r=(1-p_r)^r$ 的唯一解。直接微分可得

$$
\max_{0<\rho<1/2}\eta_r(\rho)=-\frac12\log p_r,\qquad
\rho_{\mathrm{opt}}=\frac{rp_r}{2(1+(r-1)p_r)},\qquad
\max\eta_r\le\frac12\log(r+1). \tag{7.2}
$$

最后一步由 Bernoulli 不等式 $(1-p)^r\ge1-rp$ 得 $p_r\ge1/(r+1)$。微分也可通过 $p=2\rho/(a+2\rho)$ 化为二元熵函数完成。

**这只给出本构造中、采用 (6.4) 这个保守积分主项时的结论。** 它没有给所有 Hermite–Padé 路线设上限，也没有排除精细复轮廓、取消振荡绝对值或特别算术结构的额外收益。

不过，它足以否定一种未经证明的收益假设：仅仅对更多圆分分支点乘消失因子，不能据此宣称实衰减指数随 r 线性增长。

### 可直接验收的剩余命题

给定 r 个独立整数目标组成 Q，令

$$
K_{n,m}(Q)=\max_j\sum_a\frac{\|S_a(q_j)\|_1}{\delta_a},\qquad
\widehat\Xi_{n,m}(Q)=\frac{C_{r-2}(Q)}{\Delta_{r-1}(Q)}\frac{I(r(n-2m),m)}2K_{n,m}(Q). \tag{7.3}
$$

只要在一个无限子列上证明辅助提升存在、$\det Q\ne0$ 且 $\widehat\Xi\to0$，定理 4.1 就完成该 N。若这对所有 N 成立，即完成主猜想。

例如，若分别掌握 $K\le e^{(\alpha+o(1))n}$、$C\le e^{(\kappa+o(1))n}$、$\Delta\ge e^{(\gamma+o(1))n}$，足够的净指数为 $\eta_r(\rho)+\gamma-\alpha-\kappa>0$。没有正固定余量时，仍可直接证明 (7.3) 趋零。

本轮没有证明这些数量关系。它们涉及明确的有限代数系统 (6.2)，而非对未知周期再定义一个同义的非零性目标。下一步的有效突破必须落在这个系统的无限正规子列、提升系数增长、目标子式约消或更精确余项界中。

## 8. 复现实验结果

五组本原目标的实圆分数据如下。`normality` 一栏只说列出的四个次数图样均非奇异。

| N | r | 有理系统维数 | Ψ_N(T) | 范数 N(K+/Q)(2−T) | 已测辅助阶数 |
|---:|---:|---:|---|---:|---|
| 5 | 2 | 5 | T²+T−1 | 5 | 2,4,4,8 |
| 8 | 2 | 5 | T²−2 | 2 | 2,4,4,8 |
| 12 | 2 | 5 | T²−3 | 1 | 2,4,4,8 |
| 15 | 4 | 9 | T⁴−T³−4T²+4T+1 | 1 | 4,8,8,16 |
| 16 | 4 | 9 | T⁴−4T²+2 | 2 | 4,8,8,16 |

范数为 1 不表示各嵌入中的系数高度免费；例如 $2-T$ 的倒数仍有可能在某个嵌入中较大。

### 8.1 整数目标选择与最终上界

初始选择在 $\|q\|_\infty\le8$ 的本原向量盒中用浮点排序，再用精确秩检验选 r 行。它没有被认证为最优盒内搜索。随后补做七档高度惩罚的精确整数 LLL（输入实系数图的有理舍入），允许目标高度超过 8；每组在初始证书与 LLL 候选中选认证判据上界最小者。LLL 只选择整数行，最终余项上界重新以有理区间计算。

下表为 $\widehat\Xi$ 的显示近似；精确有理上界见 JSON。所有被选目标矩阵的行列式均为 ±1，故本批 $\Delta_{r-1}=1$。

| N | n=3,m=1 | n=4,m=1 | n=6,m=2 | n=8,m=2 | 最后一组目标高度 H |
|---:|---:|---:|---:|---:|---:|
| 5 | 0.332406 | 10.508556 | 0.820699 | 1.077365 | 1030 |
| 8 | 0.535088 | 1.566061 | 1.053982 | 10.330446 | 377 |
| 12 | 1.288599 | 7.631457 | 4.028947 | 19.622153 | 53 |
| 15 | 6.069349 | 24.067341 | 22.800951 | 68.290888 | 8 |
| 16 | 4.665331 | 44.948442 | 40.834345 | 331.869167 | 11 |

这批数据没有提供 (7.3) 趋零的证据。有限阶上界增大不证明所有高阶构造失败；某个上界低于 1 也不证明无理性。r=4 的上界包含二阶子式损耗，因此不能与只看实际小线性形式的结果混用。

### 8.2 代数截断与形式模块复核

取 $J=N\varphi(N)+1$，得到 J 分别为 21、33、49、121、129。程序在 $K^+$ 幂基中精确检验 $t_{a,J}/\omega$ 的列秩，分别为 2、2、2、4、4。它验证命题 5.1 的这些实例；一般 J 的证明已经在 §5 给出。

程序还对五个 N 构造 (2.1) 的整数关系矩阵，用有理精确秩验证商维数和本原生成性。一般 N 的结论依赖 §2 的证明，而非这五次检验。

`VERIFICATION.json` 区分：精确域运算、整数行列式、存储的有理上界，以及 90 位 mpmath 的实际周期值/积分/奇异值诊断。未调用 PSLQ，也未用浮点残差决定非零性。

## 9. 对原方案的文献与逻辑校正

**多形式判据。** 不必把所有工作压到单序列 Nesterenko 黑箱里。Fischler [S1] §4.3 明确给出多个独立整数形式、只用误差上界的 Siegel 型框架。单序列 Nesterenko 型结论则有误差渐近/下界条件，不能只填入一个上界就使用。

**代数点多重对数。** David–Hirata-Kohno–Kawashima [S2] Theorem 2.1 使用明确的度量/高度正性条件 $V(\alpha,\beta,x)>0$；其设定有 $\max_i|\alpha_i|<|\beta|$。直接取单位根与 $\beta=1$ 不满足这个设定。原文并非“任意单位圆内代数点一律独立”的定理。

**Chowla–Milnor。** Lai–Li [S3] Theorem 1.5 的对数维数下界属于相应的 Hurwitz zeta 奇偶差空间。它不是本报告 $V_N$ 已有的维数下界；代数 Fourier 矩阵可逆不足以把有理维数原封不动转移。

**Arithmetic holonomy。** [S4] 确实涉及有效 Diophantine approximation 和线性无关度量，但其 Apéry-limit、局部解析映射及分母条件都需要验证。本轮没有完成它在当前圆分系统上的实例化，故不能把它记作已经可调用的全 N 完成工具。

原方案所引 Milnor 1983 扫描本的该网络入口本轮未成功独立审读；没有把未经核对的节号当作已验证定理。§2 已提供自足的有限/全局模块论证。

## 10. 后续主线的精确边界

保留一般 N 的同一主线：本原有理目标 → 圆分系数函数 → 端点预约束与局部解析控制 → 整数目标矩阵 → 子式/误差判据。N=12 没有被当作入口关卡。

已经结束的是形式关系层、统一函数系统和终点判据的设计。尚需实质突破的是 (7.3) 的无限阶控制。全共轭评价矩阵的非退化和代数截断非零性可以作为可靠工具；它们不能替代指定实评价的有理单射性。

下一轮若继续本原型，应首先寻求 (6.2) 的可证明正规子列与 $K_{n,m}(Q)$ 的结构估计，或改进 (6.4) 过早取绝对值产生的损耗。单纯加大次数、找到更多有限小残差，不能作为主猜想的完成证据。

## 来源

[S0] 仓库 `proffitteoy/Lobachevsky`，基准提交 `50e7305b74f1292a1ecbd043cb27e58087dcc467`；读取 `README.md`、`AGENT.md`、`docs/problem.md`、`docs/research-status.md`、`docs/N12_PROOF_WITH_GAP.md`。访问日期 2026-09-24。https://github.com/proffitteoy/Lobachevsky/tree/50e7305b74f1292a1ecbd043cb27e58087dcc467

[S1] Stéphane Fischler, *Nesterenko's linear independence criterion for vectors*, arXiv:1202.2279v2；本轮核对 §4.3 Proposition 1，PDF 第 19 页。https://arxiv.org/abs/1202.2279

[S2] Sinnou David, Noriko Hirata-Kohno, Makoto Kawashima, *Can polylogarithms at algebraic points be linearly independent?*, arXiv:1912.03811v2，版本日期 2023-01-05；本轮核对 Theorem 2.1，PDF 第 5 页。https://arxiv.org/abs/1912.03811

[S3] Li Lai, Jia Li, *A partial result towards the Chowla–Milnor conjecture*, arXiv:2505.12687v2，版本日期 2026-04-09（首次提交 2025 年）；本轮核对空间定义、Theorem 1.5 和 Theorem 2.1，PDF 第 2–4 页。https://arxiv.org/abs/2505.12687

[S4] Frank Calegari, Vesselin Dimitrov, Yunqing Tang, *Arithmetic holonomy bounds and effective Diophantine approximation*, arXiv:2510.04156v1，版本日期 2025-10-05；本轮核对在线版本的摘要、引言与 Theorem 2.6 附近假设，未声称逐页审读全部证明。https://arxiv.org/abs/2510.04156
