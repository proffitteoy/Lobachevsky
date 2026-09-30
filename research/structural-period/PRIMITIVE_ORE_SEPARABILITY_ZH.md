# 坏谱精确消去能否保留 period：最小局部方程的有限判定

同一原 moment/Ore 接口：[Dixon–Anderson](PRIMITIVE_DIXON_ANDERSON_ZH.md)、[精确可分离性](PRIMITIVE_ORE_SEPARABILITY_ZH.md)、[传递与residue](PRIMITIVE_EXACT_TRANSFER_AND_RESIDUE_ZH.md)、[显示证书边界](PRIMITIVE_FILTER_BUDGET_BOUND_ZH.md)、[通用目标模块](PRIMITIVE_UNIVERSAL_TARGET_MODULE_ZH.md)。目标系数存活与过滤误差最终非零须分别核准。

2026-09-30。独立续稿，已通过独立审读，见 [PRIMITIVE_ORE_SEPARABILITY_REVIEW_ZH.md](PRIMITIVE_ORE_SEPARABILITY_REVIEW_ZH.md)。这里处理同一原始本原族的固定阶、原数域有理函数系数滤波。没有把任意非最小 recurrence 当成完整解空间，也没有把未知 moment 初值当作代数数。

## 0. 主结果与范围

沿用已审 `PRIMITIVE_DIXON_ANDERSON_ZH.md` 和 signed saddle 主稿。固定 $M\ge3$、$M\ne4$，因此 $R$ 偶，
\[
\beta=(R+1)/2\notin\mathbb Z.
\]
令 $K$ 为原实圆分域，$\tau_n\in\mathbb Q_{>0}$ 为精确超几何标量，$H=S-r(n)$ 为其一阶 annihilator。

选定有限个**完整非零坏谱群**。每群的 moment 序列来自一个在 $(0,E)$ 解析、靠近唯一正端点 $E$ 有
\[
f_E(t)=(1-t/E)^\beta U_E(1-t/E),\quad U_E\in F\{w\},
\tag{0.1}
\]
的 signed density；共同非零常数因子已除去，$F$ 是有效有限代数域，$U_E$ 的全部 jets 可精确求出。不同群有不同 $E$；同 $E$ 的真实抵消已在 signed 主稿中合并。

**有限可分离性定理。** 可用有限代数算法判定下述问题：是否存在固定非零
\[
L\in K(n)\langle S\rangle
\]
在所有充分大整数 $n$ 消去所选完整坏群，同时 $L\tau\ne0$。

判定方法是：

1. 对每个具体 $U_E$ 作**解的最小化**，而非随便分解一个 Picard–Fuchs 算子；加回 $w^\beta$、改回 $t$，再以共轭公共左倍数下降到 $K(t)$
2. 取这些具体 density 的共同最小 monic 微分 annihilator $A_{\rm bad}\in K(t)\langle\partial_t\rangle$
3. 清去 $t$ 的分母，经代数 Mellin 映射与一个整体 shift 得到合法原域 Ore 算子 $L_0$
4. 对 $H=S-r(n)$ 作右除，余式 $R_0(n)$ 是一个明确的 $K(n)$ 有理函数

则
\[
\boxed{\text{存在所需滤波器}\iff R_0(n)\ne0.}
\tag{0.2}
\]
若余式为零，**该选定坏群的全部固定阶 $K(n)$ 精确滤波器都杀掉 $\tau$**；不是仅说这一次选的 recurrence 失败。若非零，$L_0$ 本身提供滤波器，按已审 Dixon–Anderson 稿归一化，period 系数为1且没有额外指数级有限处成本。

本定理不预先断言实际 primitive 各 $M$、各坏群的答案相同。它给统一终止判据；全 $M$ 模块包含关系若有更简单闭式，仍待另证。$M=4$ 的整数端点会产生可能的接触项，不由本稿的非整数引理处理；原不含1的单 period 独立性在那里本已是非零性。

## 1. 具体解最小化的一手依据

已读 Bostan–Rivoal–Salvy, [Minimization of differential equations and algebraic values of E-functions, arXiv:2209.01827v3](https://arxiv.org/abs/2209.01827v3)，第2页 §1.3 明确区分 minimization 与 factorization；第7—9页 §2.1、Algorithm1、Theorem2.2 给由方程和有限初始 jets 求具体幂级数解最小方程的终止算法，第10页起给有效次数界。

本题只使用其一般线性微分方程最小化，不使用关于 $E$-function 特殊值的结论。原文为简化实现先写有理系数；相同的有限线性代数、代数根和有效次数界可在一个给定数域上执行。初始解在0可能有奇点，使用正文的 indicial 初始条件，不假定普通点。

本题输入 jets 来自局部 Dirichlet/闭球代数展开，确在 $F$，不是全区间 moment 的未知 period 值。最小化得到的是所选局部解的 annihilator，而不是一个容纳所有 cycles 的过大算子。

## 2. 原 K 下降先于存活检验

先在一个有限正规扩张 $F/K$ 中包含全部临界点和局部系数。设具体 $U_E$ 的最小 monic 算子为 $A_U\in F(w)\langle\partial_w\rangle$。乘以 $w^\beta$ 是有理 logarithmic derivative 的 gauge 变换：把导数换成 $\partial_w-\beta/w$，并用 $w=1-t/E$ 改坐标，得到 $f_E$ 在 $F(t)$ 上的最小算子。

对其所有 $\operatorname{Gal}(F/K)$ 共轭取 monic 公共左倍数。它的系数在 $K(t)$，而且是 $f_E$ 在 $K(t)$ 上的最小 annihilator：任何原域算子若消去原解，也消去其代数 jets 的全部共轭，因而必须是各共轭最小算子的公共左倍数；反方向显然。

再对所有选定坏群取 monic 公共左倍数，得 $A_{\rm bad}$。同样，所有在 $K(t)$ 消去全部坏解的算子恰是其左倍数。

非实共轭只参与原域代数下降，不被当成原三角形的实 domain。下降可能引入额外因子并改变后续存活结果，所以必须在这一步之后测试 (0.2)。

## 3. 非整数端点没有遗漏的 delta 接触项

**引理。** 设 $\alpha>-1$ 非整数，$C$ 在0解析。令 $\mu(x)=x_+^\alpha C(x)$ 为一侧局部可积 density 所定义的 distribution。若多项式或局部解析系数微分算子 $A$ 在 $x>0$ 消去其解析 germ，则 $A\mu$ 在0的一个邻域也恒零。

证明。$x_+^\lambda$ 的延拓可由测试函数在0减去足够阶 Taylor 多项式定义；被减掉的各单项式显式积分为 $(\lambda+j+1)^{-1}$，故仅在负整数有极点。在非整数参数处，逐次积分分部给
\[
\partial_x x_+^\lambda=\lambda x_+^{\lambda-1},\qquad
x\,x_+^\lambda=x_+^{\lambda+1}.
\]
若 $A$ 的阶数为 $r$，把所有项提取为同一个非整数幂，可写
\[
A\mu=x_+^{\alpha-r}B(x)
\]
的规范延拓，其中 $B$ 是解析函数。其在 $x>0$ 为零，故 $B$ 的 germ 为零，整个 distribution 也为零。非整数性排除了负整数极点的 residue，也即没有隐藏的 $\delta$ 或其导数。证毕。

对坏群，端点是 $t=E$，指数 $\beta+K$；对 determinant 标量的密度，端点是 $t=\mathcal P$，指数 $\beta-1$。二者及其整数移位全部非整数，故引理均适用。

在0可能有对数或整数幂，不能同样宣称没有接触项；下节只把它作为有限支撑于0的 distribution 保留。

## 4. Mellin/Weyl 到 Ore，连同所有边界

把每个 density 在 $(0,E)$ 外延为零，视为紧支撑有限 signed measure $\mu_E$。其 moments 为
\[
u_{E,n}=\langle\mu_E,t^n\rangle.
\]
对多项式系数微分算子作用后的紧支撑 distribution，积分分部在 distribution 意义自动包括全部边界。代数映射是
\[
\boxed{t\longmapsto S,\qquad
\partial_t\longmapsto-nS^{-1},\qquad
 t\partial_t\longmapsto-(n+1).}
\tag{4.1}
\]
例如 $\partial_t t-t\partial_t=1$ 被送到 $-(n)+(n+1)=1$，所以这确为
\[
K[t,t^{-1}]\langle\partial_t\rangle\simeq K[n]\langle S,S^{-1}\rangle
\]
的同构；这里没有把任意 $K(t)$ 的分母直接变成有限 shift。微分算子先清去 $t$ 分母，序列算子先清去 $n$ 分母，再按需作整体 shift。对任意多项式 $A(t,\partial_t)$，
\[
\langle A\mu_E,t^n\rangle
=\mathfrak M(A)u_{E,n}
\tag{4.2}
\]
在所需足够大 $n$ 上成立；负 shift 可通过整体乘一个 $S^h$ 改成前向 shift。

若 $A$ 消去 density 的解析 germ，signed 主稿的 $(0,E)$ 解析性使它消去整个开区间。§3 又保证正端点无接触项。因此
\[
\operatorname{supp}(A\mu_E)\subset\{0\}.
\]
它是有限阶 distribution，故对全部充分大 $n$，$\langle A\mu_E,t^n\rangle=0$。如需全 $n$ 的精确式，可在 $t$ 侧再乘足够大 $t^N$；这在序列侧只是整体 shift，不改变最终存活与否。

**反方向也成立。** 若一个 Ore 算子消去全部充分大的 moments，清去 $n$ 分母并反用 (4.1)，得到紧支撑 distribution $T=A\mu_E$，其 $n\ge N$ 的 moments 为零。于是 $t^NT$ 的全部多项式 moments 为零。紧支撑 distribution 有有限阶，连续函数的逐次积分版 Weierstrass 逼近使多项式在相应 $C^r$ 范数中稠密，故 $t^NT=0$。所以 $T$ 支撑于0，特别是 $A$ 消去 $(0,E)$ 的 density。这里完全没有读取或猜测原 moments 的数值。

因此，在当前非整数端点类中：
\[
\boxed{\text{最终 moment recurrence}\Longleftrightarrow
\text{开区间 density 的微分恒等式}.}
\tag{4.3}
\]

## 5. determinant 密度与 τ 的同一性

$D_n$ 本身是正 Vandermonde 多积分，其相位 $\prod_iW(x_i)$ 只有唯一正临界值 $\mathcal P=\prod_iM_i$。故它的推前 measure $\mu_D$ 在 $(0,\mathcal P)$ 解析，在端点有
\[
(1-t/\mathcal P)^{\beta-1}\times\text{解析非零 germ}.
\]
精确 Dixon–Anderson 式给
\[
\langle\mu_D,t^n\rangle=\pi\alpha_M\tau_n.
\]
常数 $\pi\alpha_M\ne0$ 不影响 annihilator。由 §3–4，对任一多项式微分算子 $A$，
\[
\boxed{A\text{ 消去 determinant density germ}
\Longleftrightarrow \mathfrak M(A)\tau\text{ 最终为零}.}
\tag{5.1}
\]
而 $\tau$ 超几何，右端等价于其对 $H=S-r(n)$ 的右余式为零。这里的边界已经由非整数引理审核，不是把 differential annihilator 直接误认成无边界 shift recurrence。

## 6. 充分性、必要性与终止性

清去 $A_{\rm bad}$ 的 $t$ 分母，记所得非零多项式系数算子为 $\widetilde A$。Mellin 变换后再整体平移，得到前向 $L_0$。它确实消去全部坏 moments 的尾序列。

若 $R_0\ne0$，则 $L_0\tau\ne0$，给出所需滤波器，充分性成立。

反之，若 $R_0=0$，由 (5.1)，$\widetilde A$ 消去 determinant density。在开区间或 germ 上乘一个非零多项式不影响恒零，所以 $A_{\rm bad}$ 也消去它。

任何其它原域 moment annihilator $L$ 反变换得到一个消去所有坏 densities 的微分算子 $A$。由具体解的最小性，$A=B A_{\rm bad}$，系数可在 $K(t)$。因此它也消去 determinant density。再次用 (5.1)，$L\tau$ 最终零。由于 $L\tau=\tau R_L(n)$，这等价于 $R_L\equiv0$。所以没有其它固定阶原域滤波器可以保留 period，必要性成立。

每步都是有限算法：代数 jets 与源算子；具体解最小化；有限 Galois 共轭与 LCLM；有理分母清除；Weyl–Ore 代换；一阶右除与有理函数判零。不需要 moment 的未知超越初值，也不需要无限试找右因子。最小化的存在性来自 §1 的有效次数界，并非有限样本猜测。

这个判据等价于完整 bad Ore 理想是否包含于 $K(n)\langle S\rangle H$，但不必先另行求其差分最小生成元；最小微分 ideal 加上已证明的边界等价已经足够。

## 7. 为什么不同 E 的 cycles 仍可能不可分离

给一个同样具有“每块一个正端点、半整数 vanishing germ”的显式结构反例，说明不能用 $E_1\ne E_2$ 代替最小模块检验。

取
\[
p(x)=-x(x-1)(x-2)(x-4).
\]
其两个正 lobe 是 $(0,1)$、$(2,4)$。对 $0<t<E_j$，令 $x_{j,-}(t)<x_{j,+}(t)$ 为该 lobe 上 $p(x)=t$ 的两根，取正 width density
\[
f_j(t)=x_{j,+}(t)-x_{j,-}(t).
\]
每个 $f_j$ 在 $(0,E_j)$ 解析，在唯一最大值处是 $(E_j-t)^{1/2}$ 乘非零解析 germ。

临界值多项式是
\[
-256t^3+1883t^2-448t-2304,
\]
其 discriminant 为 $43801200000000\ne0$。两个正最大值分别在 $(1,2)$、$(6,7)$，故不同；另一个临界值为负。所有临界点简单且临界值互异。

四次覆盖 $p(x)=t$ 的有限分支 monodromy 都是单换位；覆盖连通，因此这些换位生成 $S_4$。四个逆分支的和为常数7。它们差的三维空间承载 $S_4$ 的标准不可约表示：映射从标准表示到逆分支差的函数空间非零，故单射。于是任一非零分支差的解析延拓都张成同一个三维空间。

所有这些分支差满足一个共同三阶有理系数微分方程；可由 Wronskian 构造，系数为 monodromy 不变量，故有理。任何 annihilator 若消去其中一个 width，便消去其全部解析延拓，因此消去另一个 width。由半整数端点引理与 (4.3)，任何最终消去高峰 width moments 的有理函数 Ore 算子，也最终消去低峰 width moments。

这是 cycles 在同一个不可约模块中的具体全序列反例，虽然两个真实指数严格不同。它不是对当前 primitive $\tau$ 模块的结论；当前族仍须执行 §6 的同对象检验。

## 8. 对主猜想的实际接口

若某个原域坏群集合通过 §6 的存活判据，归一化系数和为1，且固定 shift 只增加 $O(\log n)$ 分母/共轭高度成本。此时才可以把删去坏群后的真实率代入原完整范数账目。

若判据不通过，则关闭的是这组选定坏群的**全部固定阶 $K(n)$ 精确 shift 滤波**，并不否定随 $n$ 增长的算子、新权重或其它几何构造。

尚未证明所有 $M$ 的坏群都通过或都失败；本稿给有效完整条件及严格不可分离机制，不把一个大系统的 factorization 或一个实峰不等式冒充最终净量证明。
