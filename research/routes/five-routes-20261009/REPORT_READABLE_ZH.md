# Lobachevsky：五条 OpenAI 论文借鉴路线的实际检验

维护说明（2026-10-09）：这是[原稿](REPORT_ZH.md)的完整阅读版，正文、证明、公式及来源全部保留。本机已重放[程序](checks.py)，通过2684项商环恒等式、1044个局部分支和144个整数行列式交叉检查；有限复算不审定无限阶量词。详细范围及来源见[两轮接入记录](../../../history/docs/schur-hankel-two-intake-2026-10-09.md)和[统一收据](../schur-hankel-20261009/INTAKE_REPLAY.json)。

原稿定义处的 $u_k$ 在此修正为 $\nu_k$，与其 $U_q(k)$ 定义一致，原件字节不变。实际程序额外要求 $p>n+\lfloor n/4\rfloor$、$p^2>M(n+\lfloor n/4\rfloor)$；逐项枚举确认本次参数集没有因此遗漏满足式 (1.2) 的分裂素数。代码仅有限检验方形单位列滤波，冗余列池的一般高度限制依正文推导，不是额外穷举结论。

从[完整 Schur 补](#full-schur)、[滤波高度](#filter-height)、[插值分支](#interpolation)进入；继续阅读[下一轮的递推与压缩](../schur-hankel-20261009/REPORT_READABLE_ZH.md)。现行结论见[证明地图](../../structural-period/ACTIVE_PROOF_MAP_ZH.md#natural-schur)，原主线见[MAIN](../../../proof/MAIN.md)与[BLOCKER](../../../proof/BLOCKER.md)。

---


日期：2026-10-09。范围：上一轮提出的 Catalan 双层约消、π 的加权插值、quasi-Riemann 零点排除、CM Hodge、Deligne–Drinfeld 五条路线。

**主猜想未证明。本轮没有得到全处净负预算。** 第一条完成一般局部公式、一个受限整数滤波的高度约束和精确有限实验；第二条完成生成函数、端点与分支点分析；后三条完成具体推论接口的检验。理论论证为本轮推导，未经过外部独立审定，不声明文献优先权。有限计算不能证明无限阶估计。

没有修改远端仓库。项目原主线和 BLOCKER 的状态保持。引用的 OpenAI 源文件只审读了与移植相关的部分；没有在本机重建其 Lean 证明，也没有以目录中的“Proves”替代独立审定。

<a id="fixed-object"></a>

## 0. 固定对象和与旧工作的区别

固定偶数 $M\ge4$，令 $h=M/2$、$r=\varphi(M)/2$、$K=\mathbb Q(\zeta+\zeta^{-1})$，其中 $\zeta=e^{2\pi i/M}$。令

$$
I_M=\{a:0<a<M/2,\ (a,M)=1\},\qquad
\nu_k=\frac{\zeta^k-\zeta^{-k}}{\zeta-\zeta^{-1}},\qquad
U_q(k)=\sum_{a\in I_M}q_a\nu_{ak}.
$$

固定非零 $q\in\mathbb Z^{I_M}$，不允许其随阶数或素数变化。各 $\nu_k$ 及 $U_q(k)$ 都是 $K$ 中的代数整数。目标关系为

$$
\xi_q=\sum_{k\ge1}\frac{U_q(k)}{k^2}
=\frac{2}{\sin(2\pi/M)}\sum_{a\in I_M}q_a\Lambda(\pi a/M)=0.
$$

定义 $S_d(t;q)=\sum_{k=1}^t U_q(k)/k^d$，以及已有自然周期矩阵

$$
(A_n)_{ab}=\begin{cases}
-S_2(Ma;q),&a=b,\\
\dfrac{S_1(Mb;q)-S_1(Ma;q)}{M(b-a)},&a\ne b,
\end{cases}\qquad 0\le a,b<n.
$$

其分析矩阵 $\mathcal M_n$ 满足

$$
(\mathcal M_n)_{ab}=\sum_{k\ge1}\frac{U_q(k)}{(k+Ma)(k+Mb)},\qquad
\mathcal M_n=A_n+\xi_q I_n.
$$

非对角式由部分分式和 $M$ 周期性直接得到；一次调和级数按零均值周期序列的通常收敛解释。只有指定嵌入假设 $\xi_q=0$。

仓库已有原域 Bézout 正则化、Mellin 商及其完整分母问题。具体而言，把有理密度 $R/D$ 用 $RS+DT=1$ 正则化为正密度并保留原周期，已经出现在 `research/routes/mellin-constructions.md`。本轮没有把重新推导这项构造记作新突破。

## 1. Catalan 双层约消：从首层秩推进到完整局部 Schur 补

<a id="active-index"></a>

### 1.1 首个活跃指标可以覆盖所有固定方向

令

$$
k_0=\min\{1\le k<h:U_q(k)\ne0\}.
$$

该集合非空：如果前半周期全为零，反周期性 $U_q(k+h)=-U_q(k)$ 使整个周期为零；有限 Fourier 的线性独立性随即给出 $q=0$，矛盾。这里不额外假设 $U_q(1)\ne0$。

若 $(b,M)=1$，以 $\sigma_b(\zeta+\zeta^{-1})=\zeta^b+\zeta^{-b}$ 表示自同构，则有精确代数恒等式

$$
U_q(bk)=\nu_b\,\sigma_b(U_q(k)). \tag{1.1}
$$

因为 $q$ 为有理向量，代入定义即可验证。$\nu_b$ 是圆分单位：它等于一个根单位乘以 $(1-\zeta^{2b})/(1-\zeta^2)$，而 $(b,M/2)=1$ 保证该商及其逆都整。因而首活跃指标不会在 Galois 共轭后变化。

特别地，对不整除固定整数 $M\,N_{K/\mathbb Q}(U_q(k_0))$ 的素数 $p$，以及任一 $\mathfrak p\mid p$，$U_q(pk_0)$ 在 $\mathfrak p$ 处为单位。以下局部理论不要求 $p\equiv1\pmod M$；实验为便于精确实现，只用完全分裂素数。

### 1.2 首活跃素数带

记 $T=M(n-1)$。取满足

$$
\frac{T}{k_0+1}<p<\frac{T}{k_0},\qquad p>n-1,\qquad p^2>T,\qquad p>k_0
\tag{1.2}
$$

的非例外素数。全部截断中含有的 $p$ 倍数至多到 $pk_0$，而 $p,2p,\ldots,(k_0-1)p$ 对应的系数由 (1.1) **在数域中精确为零**。这比仅在剩余域中为零更强，清分母时可以合法删除这些项。

令

$$
\ell_p=\left\lceil\frac{k_0p}{M}\right\rceil,\qquad
R_p=n-\ell_p,\qquad c_p=\frac{U_q(pk_0)}{k_0^2}.
$$

对角线上只有下标 $a\ge\ell_p$ 的项具有二阶极点；非对角分母 $M(b-a)$ 是局部单位，最多只剩一层 $p$ 极点。因此

$$
\overline{p^2A_n}=-\overline{c_p}\,egin{pmatrix}0&0\\0&I_{R_p}\end{pmatrix}.
\tag{1.3}
$$

这是上一轮仅处理 $U_q(1)\ne0$ 情形的扩展。注意：**(1.3) 单独并不决定行列式分母。** 剩余块可以有正赋值，抵消已暴露的负赋值。

<a id="full-schur"></a>

### 1.3 两层一起清除后的确切公式

设

$$
D_p=\operatorname{diag}(I_{\ell_p},pI_{R_p}),\qquad
B_p=D_pA_nD_p.
$$

$B_p$ 在 $\mathcal O_{K,\mathfrak p}$ 上整，其右下块模 $\mathfrak p$ 为 $-\overline{c_p}I$，所以可逆。以 $L,H$ 分别表示低、高指标块，定义**完整局部 Schur 补**

$$
\mathscr S_p=(B_p)_{LL}-(B_p)_{LH}(B_p)_{HH}^{-1}(B_p)_{HL}.
$$

块行列式恒等式给出

$$
\boxed{v_{\mathfrak p}(\det A_n)=-2R_p+v_{\mathfrak p}(\det\mathscr S_p).}
\tag{1.4}
$$

按 $v_{\mathfrak p}(p)=1$ 规范；$p\nmid M$ 保证未分歧。行列式为零时可采用赋值 $+\infty$ 的约定。

该补矩阵的首个剩余层可显式计算。对 $0\le a<\ell_p\le j<n$，令

$$
H_{aj}=\frac{U_q(pk_0)}{k_0M(j-a)}.
$$

则

$$
\boxed{\overline{\mathscr S_p}=
\overline{(A_n)_{LL}}+\overline{c_p}^{-1}\overline H\,\overline H^{\mathsf T}.}
\tag{1.5}
$$

证明只需观察 $p(A_n)_{aj}\equiv H_{aj}$，而 $p^2(A_n)_{HH}\equiv-c_pI$。低—低块没有未清的 $p$ 分母。因此 (1.5) 的每一项都是合法剩余域元素。

若 (1.5) 非奇异，(1.4) 的额外约消恰为零；若它奇异，必须继续升精度，不能由模 $p$ 的秩亏直接声称已经获得二重或更高约消。公式 (1.4) 给出了准确的继续计算对象。

<a id="filter-height"></a>

### 1.4 冗余列过滤能否免费降低首层？

把自然矩阵扩为 $n\times(J+1)$ 的同类原始列池 $F$，$J\ge n-1$，仍要求 $p>J$、$p^2>MJ$。周期系数矩阵为 $E=(I_n\ 0)$。对任意整数列滤波 $T_f$，令 $C=ET_f$，即滤波后原周期的系数矩阵。

由 (1.3)，有

$$
\overline{p^2FT_f}=-\overline{c_p}\,P_H\overline C,
$$

其中 $P_H$ 是保留高指标行的投影。因此若 $\det C$ 在 $p$ 处为单位，首层秩仍恰为 $R_p$。额外的非对角列在这层为零，不能抵消这些独立方向。

更一般地，假设 $\det C\ne0$，并把首层秩从 $R_p$ 降到 $R_p-\delta_p$。由于低指标行至多提供 $\ell_p$ 个额外秩，有 $\operatorname{rank}(\overline C)\le n-\delta_p$，从而

$$
v_p(\det C)\ge\delta_p,\qquad
\sum_p\delta_p\log p\le\log|\det C|. \tag{1.6}
$$

最后一个和只对所用的素数求和，$C$ 是同一个非零整数矩阵。若想在具有正比例对数素数质量的 $p\asymp n$ 区间，把首层秩降低 $\asymp n$，便需要 $\log|\det C|=\Omega(n^2)$。这个高度必须计入新族估计。

这不是所有行设计的不可能性定理。它只约束上述自然列池、给定素数范围及非退化周期系数矩阵。不同核、含二阶极点的新列池、改变周期秩的构造，或者利用更强分析收益支付该高度，均未被排除。尤其不能把低周期秩本身视为失败：行列式方法并不普遍要求周期系数满秩。

<a id="finite-checks"></a>

### 1.5 实际运行的有限检查

程序 `checks.py` 使用整数圆分商环、模 $p^3$ 的根提升及局部消元，没有浮点判零。

取 $M=8,10,12,14,16,18,20,24,30,32$；在各模数选取单坐标、全一、交错符号及适用的端点差方向，共 34 个模数—方向组合。阶数为 $n=8,12,16,24$，只在 (1.2) 内取 $p\equiv1\pmod M$，检查所有不同实嵌入。测试中特意保留 $k_0>1$ 的方向，例如 $M=32$ 的交错方向有 $k_0=8$。

结果如下。

- 2684 项圆分 Galois 恒等式 (1.1) 在整数商环中精确成立。
- 1044 个局部分支完成 (1.3)—(1.5)、局部赋值及单位行列式滤波的检查。
- 其中 1035 个分支满足 $v_{\mathfrak p}(\det\mathscr S_p)=0$；9 个恰为 1。没有出现需要报告为“至少 3”的截断赋值。
- 局部行列式赋值程序另与 144 个整数矩阵的精确行列式交叉核验，包括非单位、重复行和零行列式情形。

例如 $M=8,q=(1,-1),n=16,p=41$ 时，$k_0=2$、$R_p=5$。两个实嵌入均给 $v(\det\mathscr S_p)=1$，所以 $v(\det A_n)=-9$，而未经额外约消的值为 $-10$。

这些方向不是假定已经找到的周期零关系。实验验证的是不依赖该关系的辅助矩阵算术。结果不提供总体频率估计，不排除更高阶或稀疏子列上的大约消，更不证明猜想。

<a id="interpolation"></a>

## 2. π 加权插值：直接替换在何处失效

源论文的确切行平移使用整函数 $[u^a]P(e^z,z+u_1,\ldots,z+u_m)$，并利用 $e^{2\pi i j}=1$。其加权插值满射性也对特定的对数曲线陈述，不能直接当作所有周期函数的插值定理。

对本问题定义

$$
F_q(z)=\sum_{k\ge1}\frac{U_q(k)z^k}{k^2}
=\frac{\sum_aq_a\{\operatorname{Li}_2(\zeta^az)-\operatorname{Li}_2(\zeta^{-a}z)\}}{\zeta-\zeta^{-1}},\qquad |z|<1.
$$

于是 $F_q(1)=\xi_q$。令 $\theta=z\,d/dz$，并令

$$
P_q(z)=\sum_{k=1}^{M}U_q(k)z^k,\qquad
R_q(z)=\frac{P_q(z)}{1-z^M}.
$$

逐项微分给出

$$
\theta^2F_q(z)=R_q(z),\qquad
\theta F_q(z)=-\frac1{\zeta-\zeta^{-1}}
\sum_aq_a\log\frac{1-\zeta^az}{1-\zeta^{-a}z}. \tag{2.1}
$$

在沿实区间延拓至 1 的支上，

$$
F_q'(1)=\frac{\pi}{\sin(2\pi/M)}\sum_{a\in I_M}q_a\left(\frac12-\frac aM\right). \tag{2.2}
$$

因此 $F_q(1)=0$ 不自动使一阶 Taylor 系数为零。也确实存在 (2.2) 右端为零的非零方向；下面的分支点分析仍覆盖这些方向。

现在模仿源论文令 $\Phi_q(w)=F_q(e^w)$。由 (2.1)，

$$
\Phi_q''(w)=R_q(e^w).
$$

若 $q_a\ne0$，在任一满足 $e^{w_0}=\zeta^{-a}$ 的点，有

$$
R_q(e^w)=-\frac{q_a}{\zeta-\zeta^{-1}}\frac1{w-w_0}+O(1).
\tag{2.3}
$$

这里各 $\pm a$ 的极点互异，故该留数没有其他目标项可以抵消。两次积分产生非零的 $(w-w_0)\log(w-w_0)$ 项。即使 $\xi_q=0$，$\Phi_q$ 也不能成为整函数。

也尝试了先清掉端点的低阶周期。令 $L_1=F_q'(1)$，则

$$
H_q(z)=F_q(z)-\xi_q-L_1\log z
$$

满足 $H_q(1)=H_q'(1)=0$，而其在 1 附近的 Taylor 系数均在 $K$ 中，因为 $\theta^2H_q=R_q\in K(z)$。这确实构造了代数系数局部芽，但没有移除 (2.3) 的分支点；在 0 的返回条件中仍保留连接常数。直接应用 $\theta^2$ 则同时抹去 $\xi_q$ 和 $L_1\log z$ 这两个积分常数。

此外，关系 $F_q(1)=0$ 并没有提供源论文所需的、可反复平移的非零周期。直接把这个零值当作 $2\pi i$ 的替代，会使多中心插值中的相关中心重合，不满足其坐标分别互异的条件。

**本轮停点：** 原文整函数行平移及其大圆 Taylor 估计不能直接复用。要继续，需要穿孔域上的新插值、覆盖和全部算术估计。上述计算既没有建立它们，也没有排除这种扩展；不能把写出这个需求当作已接通 π 论文。

<a id="quasi-riemann"></a>

## 3. Quasi-Riemann：同时测试素数分布与直接零点排除

### 3.1 素数分布改善不能翻转现有主系数

对自然矩阵，令 $d_T=\operatorname{lcm}(1,\ldots,T)$。逐项给出 $d_T^2A_n$ 整。进一步，在 $p>n$、$p^2>T$ 的范围，可给下标 $a\ge\lceil p/M\rceil$ 的行和列各乘一个 $p$ 清除全部极点。固定 $M$ 而 $n\to\infty$ 时，有限个 $p\mid M$ 归入小素数误差。

更明确地，对 $p\le T$ 取 $b_p=2(n-\lceil p/M\rceil)$（当 $p>n$、$p^2>T$ 且 $p\nmid M$），其余情形取 $b_p=2n\lfloor\log_p T\rfloor$，并令 $D_n=\prod_{p\le T}p^{b_p}$。该数清除整个行列式的分母，且

$$
\log D_n\le\left(M+\frac1M\right)n^2+o(n^2),\qquad
N\mathfrak d(\det A_n)\le D_n^r. \tag{3.1}
$$

系数计算为

$$
2n\vartheta(n)+2\sum_{n<p\le Mn}\left(n-\frac pM\right)\log p
=\left(M+\frac1M\right)n^2+o(n^2).
$$

这是一个可用但粗的完整上界，不是真实分母的下界。

在指定关系下，$\mathcal M_n=A_n$；利用 $x^{Ma}$ 的 Gram 矩阵 $H_n=(1/(M(a+b)+1))$，有

$$
\log|\det A_n|\le -\log4\,n^2+O_{M,q}(n\log n).
$$

其他嵌入保留周期，Hadamard 界只有 $O_{M,q}(n\log n)$。把这些特定估计合成同一个整数范数上界证书 $\mathcal U_n$，得到

$$
\log\mathcal U_n=\left[r\left(M+\frac1M\right)-\log4\right]n^2+o(n^2).
\tag{3.2}
$$

该主系数对偶数 $M\ge4$ 为正。$M=12$ 时为 $145/6-\log4\approx22.7803723055$，与已有报告一致。

即便允许更强的输入 $\vartheta(x)=x+O(x^\theta\log^A x)$，$\theta<1$，分部求和也只把上述素数和误差改善为 $O(n^{1+\theta}\log^A n)=o(n^2)$。所以，将 quasi-Riemann 的零点排除转化为更好的素数分布，不能改变 (3.2) 的正主系数。甚至假想的精确素数密度也不能解决这一特定证书。

这并不证明真实净量为正：全矩阵约消或更强分析估计仍可能降低主项。

### 3.2 能否直接对目标 Dirichlet 级数排除零点？

定义 $\mathscr L_q(s)=\sum_{k\ge1}U_q(k)k^{-s}$，则 $\mathscr L_q(2)=\xi_q$。源论文的目标是单个 Dirichlet 或 Hecke 特征的 $L$ 函数，其反射—Poisson 机制保留特征在乘积上的作用及 Euler 因子。

本问题的一般 $U_q$ 不具乘性。举例，$M=12,q=(1,0)$ 有

$$
U_q(1)=1,\quad U_q(2)=\sqrt3,\quad U_q(3)=2,\quad U_q(6)=0,
$$

所以 $U_q(2)U_q(3)\ne U_q(6)$。这已否定将这条目标序列直接当作原论文目标特征的替换。某些特殊方向可能退化成已知 $L$ 值，但不会覆盖所有关系方向。

把周期 Dirichlet 级数分解为特殊 $L$ 值的线性组合也不能修复这一步：各项无零点不推出线性组合无零点。源论文并未给出该组合的特殊值线性无关性定理。

<a id="cm-hodge"></a>

## 4. CM Hodge：实际检查纯部分是否看得见扩张参数

源论文主定理是 CM 阿贝尔簇上的有理 Hodge 类由代数循环表示。要把它用于当前体积，需要控制混合扩张的周期，而不只是纯分次部分。

采用标准约定，有

$$
\operatorname{Ext}^1_{\mathsf{MHS}}(\mathbb Q(-2),\mathbb Q(0))
\simeq\mathbb C/(2\pi i)^2\mathbb Q.
$$

代表参数 $z$ 的二维混合 Hodge–Tate 结构具有周期矩阵

$$
\Pi_z=\begin{pmatrix}1&z\\0&(2\pi i)^2\end{pmatrix}. \tag{4.1}
$$

所有这些对象的纯分次部分都是 $\mathbb Q(0)\oplus\mathbb Q(-2)$，已经由纯 Tate 对象提供；它不随 $z$ 变化。对纯分次部分进行张量、对偶、外幂及代数对应，不能凭空恢复被取分次过程丢掉的 $z$。

还可以取 $z=(2\pi i)^2\sqrt2$。其扩张类在上述有理商中非零，但映到 $\mathbb C/(2\pi i)^2\mathbb R$ 后为零。由此直接看出，“纯部分全部代数”甚至“扩张类非零”都不在抽象层面推出指定实 regulator 非零。

这个模型只是检验推理链的例子，不是 Milnor 反例：没有证明该参数来自原数域的圆分 Bloch 类，原类的共轭约束也不能省略。它说明必须另给有关实际混合扩张的定理，不能仅调用 CM Hodge 主定理完成此步。

<a id="deligne-drinfeld"></a>

## 5. Deligne–Drinfeld：降层与周期取值两次检查

源论文讨论 $\mathbb P^1\setminus\{0,1,\infty\}$ 的 Grothendieck–Teichmüller 结构，其自由生成元位于权 $3,5,7,\ldots$。本问题的根单位二重对数需要圆分字母及权 2 的信息。

### 5.1 最直接的群平均降层抹去了目标

试图先把根单位数据做完全 Galois 平均，会遇到精确的消失：对每个 $(a,M)=1$，

$$
\sum_{b\in(\mathbb Z/M\mathbb Z)^\times}\Lambda(\pi ab/M)=0.
\tag{5.1}
$$

证明仅用 $b$ 与 $-b$ 配对及 Lobachevsky 奇性、周期性。这里没有把假定的实周期零关系作 Galois 共轭。式 (5.1) 说明这个具体的降层操作消掉了整个奇部分，不能把原目标保真运输到源论文的层 1 对象。

### 5.2 即使有形式自由性，也不能擅自对数值关系求 motivic 导数

形式周期和数值周期之间仍有取值映射。一个最小代数模型已经足以检查误用：多项式代数 $\mathbb Q[X,Y]$ 完全自由，而代入 $X\mapsto\sqrt2$、$Y\mapsto2\sqrt2$ 后，$Y-2X$ 落入取值核。

因此从形式自由性推出数值线性无关，需要另证取值映射在目标子空间单射。若想对数值关系施加形式 Galois 作用或导数，还必须保证取值核在这些操作下稳定；这正是不能无条件加入的桥梁。

该代数模型不冒充实际 motivic 反例。结论仅为：所审定理的形式结构输出没有提供这里需要的取值核定理。

## 6. 本轮结论

第一条留下了可直接复用的局部式 (1.4)—(1.5)，以及有范围限制的滤波高度约束 (1.6)。它把“首层秩”与“完整行列式分母”之间缺少的部分明确为 $\det\mathscr S_p$ 的赋值。有限实验出现了真实的一重额外约消，未出现大规模系统性约消的证据。

第二条说明简单替换后的函数不满足源论文所需的整函数条件，并显式给出残留分支项；并没有否定穿孔域上可能存在的新插值理论。

第三条说明只改善素数计数误差无法改变现有证书的二次主项，同时一般目标级数不具原零点排除机制所需的特征乘性。

第四、五条指出需要额外桥梁的具体层次：混合扩张参数，以及形式周期的数值取值核。没有把这些缺失桥梁重新命名后登记为进展。

**本轮没有证明这些研究方向整体不可能，也没有找到足以声称“最后算术关已接通”的结果。** 前文“必须有新的算术原理”的说法过强；更好的辅助对象或更尖锐的全处估计仍可能有效。当前能支持的判断只限于上面实际检验过的构造和接口。

<a id="sources"></a>

## 7. 复算与来源

在安装 SymPy 的 Python 环境运行 `python checks.py`，会重建 `results.json`。计算中的所有秩、例外判断和赋值用精确算术；JSON 中的净预算小数只是已知表达式的展示值，不参与证明判断。

源文件与本轮读取范围如下；精确 Git blob 指纹另存 `SOURCES.json`。

1. 项目当前状态：[research/status.md](https://github.com/proffitteoy/Lobachevsky/blob/main/research/status.md)。用于核对原主线及旧尝试边界。
2. 项目已存在的 Bézout 正则化：[mellin-constructions.md](https://github.com/proffitteoy/Lobachevsky/blob/main/research/routes/mellin-constructions.md)。读取前 200 行。
3. OpenAI Catalan：[odd-primes.tex](https://github.com/openai/math/blob/main/preprints/Catalans-constant-is-irrational-September-24-2026/build/sections/odd-primes.tex)，383–507 行，局部整数消元及两层费用。
4. OpenAI π 插值：[interpolation.tex](https://github.com/openai/math/blob/main/preprints/The-irrationality-exponent-of-pi-is-2-September-24-2026/build/sections/interpolation.tex)，1–63 行；[determinant.tex](https://github.com/openai/math/blob/main/preprints/The-irrationality-exponent-of-pi-is-2-September-24-2026/build/sections/determinant.tex)，152–229 行。
5. OpenAI quasi-Riemann：[paper.tex](https://github.com/openai/math/blob/main/preprints/The-Quasi-Riemann-Hypothesis-September-30-2026/build/paper.tex)，48–130、150–245 行。按其声明的结论检验移植；未审定全文。
6. OpenAI CM Hodge：[01-introduction.tex](https://github.com/openai/math/blob/main/preprints/The-rational-Hodge-conjecture-for-CM-abelian-varieties-October-6-2026/build/sections/01-introduction.tex)，1–45 行。
7. OpenAI Deligne–Drinfeld：[01-introduction.tex](https://github.com/openai/math/blob/main/preprints/The-Deligne-Drinfeld-conjecture-September-23-2026/build/sections/01-introduction.tex)，1–98 行。
8. Clément Dupont, *An introduction to mixed Tate motives*, 2024：[arXiv HTML](https://arxiv.org/html/2404.03770v1)，§3.4 式 (13) 及周期矩阵、§6.3 的 Ext 与 regulator 区分。本轮未分析 PDF。
