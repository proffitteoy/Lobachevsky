# 线路⑥研究——新积分源的 CDT 完整费用与基线

> 阅读维护：2026-10-20。来源：[逐字节原件](../B_CDT_cost_and_baseline.md)。本页保留完整正文，仅规范数学分隔符和迁移链接；证明与历史复核的归属不变。缺附件的链接指向本路线的交付边界，不代表附件已经提供。


## B. 新积分源的 CDT 完整费用与基线

日期：2026-10-18。本节与正文 E 的 raw Source 成果分开。本稿处理本轮新建的二重对数积分桥梁；不声称已证明 Milnor 猜想。

### 1. 固定对象与全部有限处

固定 $N\ge3$，令 $K=\mathbb Q(\zeta_N)$。原关系系数清为整数，令 $B=\pm I_N$、$c_a=q_a$、$c_{-a}=-q_a$，并记 $\alpha_b=\zeta_N^b$。只保留 $c_b\ne0$ 的活跃指标。定义

$$
s_n=\sum_b c_b\alpha_b^n\in\mathcal O_K,
\quad F(z)=\sum_b c_b\operatorname{Li}_2(\alpha_bz)
=\sum_{n\ge1}\frac{s_n}{n^2}z^n,
\quad C=\theta F=-\sum_b c_b\log(1-\alpha_bz),
$$


$$
G(z)=\int_0^z\frac{F(t)}{1-t}\,dt,
\qquad
g_n=\frac1n\sum_{k=1}^{n-1}\frac{s_k}{k^2}\quad(n\ge1).
$$


空和取零。若 $D_n=\operatorname{lcm}(1,\ldots,n)$，则

$$
nC_n=s_n\in\mathcal O_K,
\quad n^2F_n=s_n\in\mathcal O_K,
\quad nD_{n-1}^2g_n\in\mathcal O_K.
\tag{1}
$$


这已经是覆盖所有有限处的整性声明。没有 raw Source 的固定坏素数指数尺度。$N$ 的素因子不需额外乘 $N^{cn}$：$\alpha_b$ 都是代数整数单位，而分母(1)同时处理所有素理想。固定清除 $q$ 的分母只产生一次固定乘数。

在原分支，$F(1)=4i\sum_aq_a\Lambda(\pi a/N)$。因此关系假设正好使 $G$ 在原分支的 $1$ 处全纯；这一关系敏感性是真实的。其他到达 $1$ 的分支仍需逐字验证，见正文 A.8 的整数 monodromy 判据。

### 2. 实际标量秩恰为4

有

$$
\theta C=R(z):=\sum_b\frac{c_b\alpha_bz}{1-\alpha_bz}\in K(z)\setminus\{0\},
\quad F'=C/z,
\quad G'=F/(1-z).
$$


$R\ne0$ 因各活跃点 $\alpha_b^{-1}$ 的留数非零，且极点互异。

首先 $\{1,C,F\}$ 在 $\mathbb C(z)$ 上独立。若 $AF+BC+D=0$，沿活跃点 $\rho=\alpha_b^{-1}$ 的一个小正绕圈作单值差，得到

$$
A(z)\log(z/\rho)+B(z)=0
$$


（约掉同一个非零常数）。$\log(z/\rho)$ 不是有理函数，故 $A=B=0$，进而 $D=0$。

再若 $G=AF+BC+D$，求导后比较这个独立基底中的 $F$ 系数，必有

$$
A'(z)=\frac1{1-z}.
$$


有理函数导数在每个有限点的留数均为零，右侧在 $z=1$ 的留数为 $-1$，矛盾。因此

$$
\boxed{\dim_{K(z)}\operatorname{span}\{1,C,F,G\}=4.}
\tag{2}
$$


该四维空间对微分封闭，故最小标量微分阶确为4。这个证明不使用原周期关系。

### 3. 可直接使用的 CDT 分母预算

#### 3.1 安全的纯 LCM 预算

按 $\{1,C,F,G\}$ 顺序，采用分母行 $D_n^0,D_n^1,D_n^2,D_n^3$。它们可由每列先零后1的矩阵表示。因此 Theorem 2.5.1 的费用为

$$
\tau_{\rm LCM}
=\frac{3\cdot1+5\cdot2+7\cdot3}{16}
=\frac{17}{8}.
\tag{3}
$$


对各嵌入的合法 maps，令

$$
S_K=\frac1{[K:\mathbb Q]}\sum_\sigma\log|\phi_\sigma'(0)|,
\quad E_K=\frac1{[K:\mathbb Q]}\sum_\sigma
\iint_{\mathbb T^2}\log|\phi_\sigma(z)-\phi_\sigma(w)|\,d\mu(z)d\mu(w).
$$


仓库已经证明的纯 LCM、先验 holonomic 数域 relaxed 版本给出：若 $S_K>17/8$，则

$$
4(S_K-17/8)\le E_K.
\tag{4}
$$


若保留最后一次积分的 $n^{-1}$，则 LCM 行为 $(0,1,2,2)$、$e=(0,0,0,1)$，费用为 $27/16+7/16=17/8$，在这里没有改善。

#### 3.2 更细且合法的分拆

采用

$$
(\sigma_1,\sigma_2,\sigma_3,\sigma_4)=(0,0,1,2),\qquad e=(0,1,1,1).
\tag{5}
$$


逐行对应 $1$、$n$、$nD_n$、$nD_n^2$。特别地
$nD_n F_n=(D_n/n)s_n\in\mathcal O_K$，故不能误认为这个分拆漏掉了 $F$ 的第二个 $n$。实际 LCM 矩阵可取

$$
b=\begin{pmatrix}0&0\\0&0\\1&0\\1&1\end{pmatrix},
\qquad \tau^\flat=\frac{5+14}{16}=\frac{19}{16}.
$$


由 CDT Definition 6.0.1、(6.0.5)，令 $I(x)=I_x^4(x)$，则

$$
\tau^\sharp(0,1,1,1)=\frac18\min_{0\le x\le4}(3x+I(x)).
$$


对定义中的三个积分逐段积分得

$$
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
$$


各端点连续。函数 $3x+I(x)$ 在 $x=1$ 取得全局最小值 $77/12$。因此

$$
\boxed{\tau^\sharp=\frac{77}{96},\qquad
\tau_G=\frac{19}{16}+\frac{77}{96}=\frac{191}{96}.}
\tag{7}
$$


**数域入口必须保留。** CDT 原始 Remark 8.2.42 明确允许 $n^{e_i}$ 和数域系数，但印出的入口是 $S_K>\sigma_4$。对(5)就是 $S_K>2$。因此无需新增定理即可引用

$$
S_K>2\quad\Longrightarrow\quad4(S_K-191/96)\le E_K.
\tag{8}
$$


本稿不把仓库只对 $e=0$ 已证的 relaxed 入口自动推广成 $S_K>191/96$。对 $K=\mathbb Q$，原 Theorem 6.0.2/7.0.1 的先验 holonomic 松弛入口则已有明文。

### 4. 单叶自然 maps 的直接排除

若 $\phi$ 在整个圆盘单射，且使 $C\circ\phi$ 亚纯，则它必须避开每个活跃点 $\alpha_b^{-1}$：局部对数乘任何正整数分歧阶仍不是亚纯函数。至少存在一个模长1的活跃点。

Koebe 四分之一圆定理说明 $\phi(\mathbb D)$ 包含以0为中心、半径 $|\phi'(0)|/4$ 的圆盘。因此

$$
|\phi'(0)|\le4.
\tag{9}
$$


若每个嵌入都用这种全盘单射 map，则 $S_K\le\log4<191/96<2<17/8$，两种现成入口都失败。这只排除这些 maps；多叶 maps 必须另看其真实返回条件及能量。

### 5. Li₃ 基线：共同原点条件下的精确阻碍

先定义一个有用但后面还能加强的基线

$$
H(z)=\sum_b c_b\operatorname{Li}_3(\alpha_bz),\qquad \theta H=F.
$$


同样的有理留数论证证明 $\{1,C,F,H\}$ 独立：若 $H=AF+BC+D$，比较导数中的 $F$ 系数得到 $A'=1/z$，矛盾。

其纯整数幂分母是 $e=(0,1,2,3)$、$b=0$。由(6)，$2x+I(x)$ 在整个区间 $[4/3,3/2]$ 取得最小值 $21/4$。所以

$$
\tau_H=\frac18\min_x(6x+3I(x))=\frac{63}{32}=\frac{189}{96}.
\tag{10}
$$


若 $\phi$ 避活跃点、$\phi^{-1}(0)=\{0\}$，CDT Proposition 2.9.3 使 $H\circ\phi$ 自动全盘全纯。更一般，如果已得全盘的 $\widetilde F$ 且在每个 $\phi$ 的零点 $p$ 都有 $\widetilde F(p)=0$，则

$$
\frac{d}{dz}(H\circ\phi)=\widetilde F\frac{\phi'}{\phi}
$$


在全盘全纯，故此基线仍合法。在所有嵌入都满足这些条件时，数域原始公式适用，且在目标入口 $S_K>2$ 下

$$
E_K\ge4(S_K-189/96),\qquad
E_K-4(S_K-191/96)\ge\frac1{12}.
\tag{11}
$$


这明确显示多原点的新返回如何可能破坏 Li₃ 基线。按整数 monodromy 规范，若某个新0原像的返回字满足 $A_w=0$、$B_w\ne0$，则 $\widetilde F(p)=4\pi^2B_w\ne0$，所以 $H\circ\phi$ 在此产生对数；$G\circ\phi$ 却可能仍全纯。这个几何机制真实存在。但它还不能保证 CDT 获胜，因为存在下一节更强的基线。

### 6. 更强的活跃点积分基线：排除整个四函数包的现成预算

#### 6.1 构造与同样的算术类型

固定任意一个活跃指标 $b_0$，令 $\beta=\alpha_{b_0}$ 并定义

$$
J_\beta(z)=\int_0^z\frac{F(t)}{1-\beta t}\,dt.
\tag{12}
$$


其系数为

$$
(J_\beta)_n=\frac1n\sum_{k=1}^{n-1}
\frac{s_k\beta^{n-1-k}}{k^2}.
\tag{13}
$$


因为 $\beta\in\mathcal O_K^\times$，有
$nD_{n-1}^2(J_\beta)_n\in\mathcal O_K$。因此 $J_\beta$ 可以逐行替换上述所有 $G$ 的分母证书，费用完全相同。

又若 $J_\beta=AF+BC+D$，比较导数中的 $F$ 系数迫使
$A'=1/(1-\beta z)$，右侧在 $z=\beta^{-1}$ 具有非零留数 $-\beta^{-1}$。故

$$
\dim_{K(z)}\operatorname{span}\{1,C,F,J_\beta\}=4.
\tag{14}
$$


#### 6.2 对所有实际合法 G maps 都适用

设某个嵌入的 $\phi$ 对四函数包 $\{1,C,F,G\}$ 合法。实际 $C,F$ 只有对数或其迭代类型的有限奇点，所以亚纯拉回自动全纯；且 $C$ 在活跃点的非零对数系数强迫 $\phi$ 避开该点。特别地，$\phi$ 避开 $\sigma(\beta)^{-1}$。记全盘的 $F$ 拉回为 $\widetilde F$，则

$$
\frac{\widetilde F(z)\phi'(z)}{1-\sigma(\beta)\phi(z)}
$$


在整个圆盘全纯。圆盘单连通，从0积分这个函数便得到 $\sigma(J_\beta)\circ\phi$ 的全盘单值延拓。

该论证允许任意多个0原像及中心交换子返回，也不要求 $B_w=0$ 在这些0原像成立。它不使用原周期关系。

#### 6.3 严格结论与不能越界的范围

因此对于任何合法的 $G$ maps 元组，都有一个无条件、同秩4、同分母类型的 $J_\beta$ 基线，使用完全相同的 maps。CDT 本身强迫

$$
E_K-4(S_K-\tau)\ge0
$$


在相应合法入口下成立，其中 $\tau=17/8$ 或 $191/96$。

$$
\boxed{E_K-4(S_K-\tau)\ge0,\qquad \tau\in\{17/8,191/96\}.}
\tag{15}
$$


这是对明确标量包及明确费用证书的全局排除，不是对所有可能的关系敏感积分路线的排除。真实 $G$ 系数可能存在这里未利用的新约消；也可把 $J_\beta$ 一同加入目标族，改变实际秩并重新核算。

例如 $\{1,C,F,J_\beta,G\}$ 的秩确为5：若 $G=AF+BC+DJ_\beta+E$，先比较微分后 $J_\beta$ 项得 $D'=0$，再比较 $F$ 项得

$$
A'=\frac1{1-z}-\frac{D}{1-\beta z},
$$


因 $\beta\ne1$，右侧在1的留数仍为 $-1$，不可能。这个扩大是一个新的标量包；本稿未声称它已有负预算。仅增加一个已存在的状态坐标不等于建立新的标量独立性，必须像这里这样实际证明。

### 7. 同时纳入全部活跃点积分后的实际候选

设活跃指标数为 $t$，把全部 $J_{\alpha_b}$ 加入。相应无条件基线及关系敏感目标族分别为

$$
\mathcal U=\{1,C,F,J_{\alpha_b}:c_b\ne0\},\qquad
\mathcal V=\mathcal U\cup\{G\}.
$$


它们的实际秩为 $t+3$ 和 $r=t+4$。以下证明处理共同独立性，不由“各自独立”推断。

**共同独立性证明。** 更一般，取互异非零 $\beta_1,\ldots,\beta_m$，令 $J_i'=F/(1-\beta_i z)$。假定 $\{1,C,F,J_1,\ldots,J_m\}$ 有有理函数关系，选择包含最少非零 $J_i$ 系数的关系，并除以其中一个系数使它等于1。求导后的关系少了这个 $J_i$ 项。由最小性，其余全部 $J_i$ 系数的导数必须为零，即原系数全部为常数。再用 $1,C,F$ 的独立性比较 $F$ 项，得某个有理函数 $A$ 满足

$$
A'=-\sum_i\frac{a_i}{1-\beta_i z}.
$$


各极点互异，逐点比较留数得每个 $a_i=0$，与一个系数已规范成1矛盾。取所有活跃 $\beta_i=\alpha_b$，并为 $G$ 添加 $\beta=1$，即得所述秩。这里 $\alpha_b\ne1$ 保证新增极点互异。

#### 7.1 通用纯 LCM 列阵与必要解析门槛

对秩为 $r$ 的目标族按 $1,C,F$ 然后所有积分的顺序排列，取三列

$$
b_{i,j}=\begin{cases}1,&i\ge j+1,\\0,&i<j+1,\end{cases}
\qquad j=1,2,3.
$$


行和即 $(0,1,2,3,\ldots,3)$，所以

$$
\tau_{\rm LCM}(r)=3-\frac{14}{r^2}.
\tag{16}
$$


无条件族 $\mathcal U$ 使用同一 maps，秩为 $r-1$，费用 $3-14/(r-1)^2$。两者的比较说明：若扩大后的纯 LCM 目标证书获胜，则必要有

$$
\boxed{S_K>3+\frac{14}{r(r-1)}.}
\tag{17}
$$


证明是把基线给出的
$(r-1)(S_K-3)+14/(r-1)\le E_K$
与目标所需的
$E_K<r(S_K-3)+14/r$
相减。目标正入口自动强于基线入口，故此处没有漏掉入口条件。特别地，$S_K\le3$ 时该扩大后的纯 LCM 证书也不能获胜。

#### 7.2 通用细分型

还可用行和 $(0,0,1,2,\ldots,2)$ 与 $e=(0,1,\ldots,1)$。两列分别从第3行、第4行起变成1，满足 CDT 的矩阵要求。其费用为

$$
\boxed{\tau_{\rm fine}(r)
=2-\frac{13}{r^2}
 +\frac{2r-1}{r^2}\,\mathcal H_{r-1},
\quad\mathcal H_{r-1}=\sum_{j=1}^{r-1}\frac1j.}
\tag{18}
$$


其中 LCM 项是 $2-13/r^2$。对积分项，令 $I_r(x)=I_x^r(x)$。当 $0\le x\le1$ 时，直接积分得

$$
I_r(x)=(r-\tfrac12)\mathcal H_{r-1}+\tfrac12-rx+\tfrac12x^2.
$$


当 $x\ge1$ 时，定义凸函数

$$
\psi(u)=\begin{cases}0,&u\le0,\\u^2/2,&0\le u\le1,\\u-1/2,&u\ge1.\end{cases}
$$


将积分按其 floor 值分段，得到
$I_r(x)=\sum_{j=1}^{r-1}\psi(r-jx)/j$。所以它在 $[1,r]$ 上凸，且右导数 $I_r'(1)=-(r-1)$。因此 $(r-1)x+I_r(x)$ 在全区间的最小值在 $x=1$ 取得，等于 $(r-1/2)\mathcal H_{r-1}$。代入 CDT 的 $2/r^2$ 因子，即得(18)。

该预算在 $r=4$ 恰还原 $191/96$。数域原始 Remark 的安全入口应写成

$$
S_K>\max\{2,\tau_{\rm fine}(r)\},
$$


既满足已发表的数域入口，又保证最终分母为正。它给出更细的可审查候选，但本稿没有构造满足严格负预算的实际 maps。

**几何成果与预算分开。** 正文 A.8 已证明纯中心整数交换子可以带来 $A_w=0$、$B_w\ne0$ 的额外全纯0叶，并可与原支1叶形成全纯树形邻域。该共同叶存在性仍是有效的结构成果；第6节的 $J_\beta$ 支配说明它不能凭四函数包及当前共同分母证书直接收尾。扩大族(16)、(18)则是不同的证书，需要自己的严格解析预算。

### 8. 一手出处与当前状态

CDT 原始文献：<https://arxiv.org/pdf/2408.15403>，Theorem 2.5.1、Definition 6.0.1、Theorem 6.0.2、Proposition 2.9.3、Remark 8.2.42。数域 Remark 在 arXiv v2 印刷143页；作者当前稿对应144页：<https://www.math.uchicago.edu/~fcale/papers/L2chi.pdf>。


本稿已闭合：实际秩4、全部有限处证书、两种明确费用、一次积分费用的精确分段计算、单射 maps 的 Koebe 排除、Li₃ 基线，以及对任意合法 maps 的更强 $J_\beta$ 基线。原关系到全纯 $G$ 的桥梁是有效的，但这个四函数包并不足以完成猜想。继续推进须改变已被排除的包、实际算术费用或解析共同域中的某项；不得把已排除的预算作为条件性完成证明的终点。


