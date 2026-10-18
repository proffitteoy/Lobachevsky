# 完整 source 返回的原点差分重构与有理微分修复限制

阅读维护说明（2026-10-18）：本页完整保留[PROOF_DRAFT_ZH.md](PROOF_DRAFT_ZH.md)的正文、公式、论证及原有复核陈述，只规范公式分隔符和空行。原稿字节与指纹不变。本批按用户要求只整理已有本地结果，没有复跑计算程序，也未新增独立数学审稿；范围、版本差异和证据入口见[本地成果整理记录](../../../history/docs/local-research-organization-2026-10-18.md)。

---

2026-10-13。本会话本地推导工作稿，尚无外部独立数学审稿。**一般 Milnor–Lobachevsky 猜想仍未证明。** 本稿不涉及自然周期矩阵的 Schur 约消，不更换 MAIN/BLOCKER 的对象或结论。

本稿的主要结论作用于完整实际反射返回 $f=\operatorname{restore}(Ev_a(q))$：**任何有限阶有理函数系数线性微分算子 $R$，若使 $Rf$ 在原点单值，则必有 $Rf=0$。** 证明直接使用已建立的统一 source 重构恒等式，覆盖原允许的全部固定分母、方向和 $d$；不需要计算未知的 saddle 配对，也不假设原周期关系。它关闭了对这个固定完整返回实施非零有理微分原点修复的接法，未证明主猜想。第 2–4 节保留已有 raw value 常系数推导；第 5 节给单个 raw value 源的合法非 Euler 消去子，以说明杀掉源输入与修复完整返回的区别。

## 1. 对象与必须保留的区别

沿用[完整 source 返回](../full-source-return-20261006/REPORT_READABLE_ZH.md)的实际函数

$$
S_{\xi,d}(z)=\sum_{k\ge0}a_k(\xi,d)z^k,
\qquad
a_k(\xi,d)=
\frac{(4k+1)![(1-\xi)_k(1+\xi)_k]^6}
{(k!)^{12}(k+1)^{2d}(1-\xi)_{2k}(1+\xi)_{2k}},
$$

其中 $0<\xi<1$、$d\ge2$ 为固定整数。令 $x=16z$、$\mathcal S_{\xi,d}(x)=S_{\xi,d}(x/16)$、$\theta=x\,d/dx=z\,d/dz$，并令 $E=(I-T_{16})/2$、$J_{\xi,d}=E\mathcal S_{\xi,d}$。原点正向单值算子记为 $B_0$，与标号为 B 的 saddle 区分。

本稿第 2–4 节的常系数结论只针对这些 raw value 源及其明确的常系数聚合。实际高三矩对象还包含 parameter derivative、带参数的有理 Euler 耦合、逆 Euler 状态和齐次分量。已有 $\xi$ 与 $1-\xi$ 的有理 Euler 关系；本稿不排除它们，也不把常系数独立性升级为微分算子独立性。特别不由 raw value 聚合非零推断完整 $s_q$ 或恢复标量不存在相消。

### 1.1 完整反射返回的主定理

固定原分母 $M\ge3$、原有理方向 $q$ 和原允许的固定整数 $d\ge2$。采用[统一 source 重构 §2–6](../../structural-period/source-retraction-20261004/PROOF_ZH.md)的同一基点、实际原点回路 $B_0$、实际 $1/16$ 回路 $T$，令 $E=(I-T)/2$。完整实际状态保留 source 常数、value/parameter-derivative、所有逆 Euler 状态及其齐次核。scalar restoration 是该完整状态的固定输出，因而与实际解析继续交换；这里不重新选取积分常数。

为避免与本稿的返回函数混淆，将来源中的整数多项式 $F_M$ 写为 $\mathcal F_M$。其已证定义与恒等式为

$$
\begin{gathered}
L=2M,\qquad \Delta_M=(B_0^L-I)^{10},\qquad
\Omega_M=\Delta_M(I-T),\\
\mathcal F_M(X)=\prod_{r=1}^{\lfloor(M-1)/2\rfloor}(X-\mu_r),\qquad
\mu_r=4L^{10}(2-\zeta_M^r-\zeta_M^{-r})^5,\\
D_M=\mathcal F_M(0)^2>0,\qquad
H_M(X)=\frac{\mathcal F_M(X)^2-D_M}{X}\in\mathbb Z[X],\\
\Pi_0=\frac{\mathcal F_M(\Omega_M)^2}{D_M},\qquad
\Pi_s=-\frac{H_M(\Omega_M)\Delta_M(I-T)}{D_M}.
\end{gathered}
\tag{A1}
$$

原实际规范状态 $v_a(q)$ 属于该重构定理的定义域，且

$$
v_a(q)=h_q+s_q,\qquad h_q=\Pi_0v_a(q),\quad
s_q=\Pi_sv_a(q),\qquad Th_q=h_q.
\tag{A2}
$$

这里最后一式来自来源中 $\Pi_0v_a(q)\in N$ 与 $T|N=I$。一般 $d$ 使用来源 §6 的精确交织；新增 Euler 核在 $1/16$ 普通，因此这一结论仍成立，并未把原算术 $d$ 改成 2。偶数 $M$ 的中心 source 通道保持为原问题要求的零。

**定理 1（原点差分重构）。** 令 $F_q=Ev_a(q)$ 和 $f_q=\operatorname{restore}(F_q)$。则在相容路径的实际多值芽上，有

$$
\boxed{D_M f_q=-2E H_M(\Omega_M)\Delta_M f_q.}
\tag{A3}
$$

因此，对任何 $R\in\mathbb C(z)[\partial_z]$，

$$
\boxed{B_0(Rf_q)=Rf_q\quad\Longrightarrow\quad Rf_q=0.}
\tag{A4}
$$

特别，不能由这种算子得到非零的原点全纯芽，也不能得到非零的 $K[[z]]$ 算术 Taylor 芽。

**证明。** 由 (A1)，保持非交换算子的原次序，

$$
s_q=-\frac{2}{D_M}H_M(\Omega_M)\Delta_M F_q.
$$

又由 (A2)，$Eh_q=0$，所以 $F_q=Es_q$。代入即得完整状态版本的 (A3)；再应用与解析继续等变的实际 scalar restoration 即得所示标量恒等式。这个推导不需要另设 $E^2=E$ 或 $EF_q=F_q$。

有理函数系数单值，且微分与解析继续交换。因此 $R$ 与 $B_0,T,E,\Omega_M$ 及其群代数组合交换。若 $B_0(Rf_q)=Rf_q$，则 $\Delta_M(Rf_q)=0$；将 $R$ 作用于 (A3)，右端为零。因 $D_M>0$，得到 $Rf_q=0$。算子系数的有限极点可以从回路中避开，不影响这一恒等式。证毕。

本定理不要求 $f_q$ 本身非零；若它为零，结论仍成立。它不推出 $R\varphi_B=0$，也不排除原 $a_q$、$\Pi_0v_a(q)$ 或 $\Pi_sv_a(q)$ 上的其他构造；这些对象不满足这里已证明的同一差分重构式。该定理没有把任一指定实周期关系传播到共轭嵌入。

## 2. 不同参数的 raw value 源模多项式独立

**引理 1。** 固定 $d\ge2$，取不同的 $\xi_1,\ldots,\xi_t\in(0,1)$。若复常数 $u_j$ 满足

$$
\sum_{j=1}^t u_j\mathcal S_{\xi_j,d}(x)\in\mathbb C[x],
$$

则所有 $u_j=0$。这只是常系数结论。

**证明。** 置

$$
C_\xi=\left(\frac{\sin\pi\xi}{\pi\xi}\right)^5>0,
\qquad
R(k,\xi)=\frac{\Gamma(k+1-\xi)\Gamma(k+1+\xi)}{\Gamma(k+1)^2}.
$$

由原精确 Gamma 系数公式直接约分，得到

$$
\frac{a_k(\xi,d)}{a_k(0,d)}
=C_\xi\frac{R(k,\xi)^6}{R(2k,\xi)}.
\tag{1}
$$

这是精确恒等式；$d$ 和从 $z$ 到 $x$ 的 $16^{-k}$ 因子均在比值中约去。固定参数的 Stirling 展开给出

$$
\log\frac{R(k,\xi)^6}{R(2k,\xi)}
\sim\sum_{n\ge1}\frac{L_n(\xi^2)}{k^n},
\tag{2}
$$

其中

$$
L_n(\xi^2)=\frac{(-1)^{n+1}(6-2^{-n})}{n(n+1)}
\bigl(B_{n+1}(1+\xi)+B_{n+1}(1-\xi)-2B_{n+1}(1)\bigr).
\tag{3}
$$

括号是 $\xi$ 的偶多项式，常数项为零，所以 $L_n(X)$ 是次数至多 $\lfloor(n+1)/2\rfloor$ 的多项式，且 $L_1(X)=11X/2$。对每个固定截断阶，(2) 有通常的 $O(k^{-N-1})$ 余项；只用有限个固定参数，不要求参数或截断阶随 $k$ 增长。

指数化后定义

$$
\frac{R(k,\xi)^6}{R(2k,\xi)}
\sim\sum_{n\ge0}\frac{P_n(\xi^2)}{k^n},
\qquad P_0=1.
$$

则

$$
nP_n=\sum_{j=1}^n jL_jP_{n-j},
\qquad
\deg P_n=n,\qquad
[X^n]P_n=\frac{(11/2)^n}{n!}.
\tag{4}
$$

最后一式也可直接看出：$L_j$ 在 $j>1$ 时次数严格小于 $j$，指数化后总阶 $n$ 的最高 $X$ 次数只能来自 $L_1^n/n!$。

若引理中的组合为多项式，则充分大的 $k$ 上其系数为零。将此等式除以非零的 $a_k(0,d)$，逐阶使用固定阶渐近展开，得到

$$
\sum_{j=1}^t u_j C_{\xi_j}P_n(\xi_j^2)=0,
\qquad 0\le n<t.
$$

此矩阵的行列式为

$$
\prod_{n=0}^{t-1}\frac{(11/2)^n}{n!}
\prod_{i<j}(\xi_j^2-\xi_i^2)\ne0.
\tag{5}
$$

因此 $u_jC_{\xi_j}=0$，继而 $u_j=0$。证毕。

## 3. 完整 raw 返回的非负幂对数系数

[完整返回 §4.2](../full-source-return-20261006/REPORT_READABLE_ZH.md#full-return)已证明：$2\le d\le5$ 时，$J_{\xi,d}$ 的非负整数幂部分中，最高对数次数为 10，其系数函数是

$$
[\log^{10}x]_{\ge0}J_{\xi,d}
=c_\xi\mathcal S_{\xi,d}(x),
\qquad
c_\xi=-\frac2{10!}\left(\frac{\sin\pi\xi}{\pi}\right)^{10}\ne0.
\tag{6}
$$

下标 $\ge0$ 指非负整数幂扇区；它不是忽略完整返回的负幂或分数幂。共振参数按既有完整极限处理，(6) 仍成立。

对任意 $d>2$，已证的规范 Euler 提升满足

$$
(\theta+1)^{2d-4}J_{\xi,d}=J_{\xi,2}.
$$

在每个非负整数幂 $x^k$ 上，$\theta+1$ 对最高对数系数乘以 $k+1\ne0$。因此逆提升把该系数除以 $(k+1)^{2d-4}$，恰恢复 $\mathcal S_{\xi,d}$ 的系数，所以 (6) 对全部固定 $d\ge2$ 成立。Euler 核位于 $x^{-1}\mathbb C[\log x]$，不能改变非负整数幂扇区；该核没有被删除。高 $d$ 时完整返回的负幂扇区可以含更高对数次数，本稿不宣称全返回的最高次数仍为 10。

## 4. 原 raw value 聚合的常系数 Euler 修复障碍

对原固定非零有理方向 $q$，令

$$
c_q(r)=\sum_{a\in I_M}q_a
\frac{\sin(2\pi ar/M)}{\sin(2\pi/M)},
\qquad
J_q^{\rm val}=\sum_{r=1}^{M-1}c_q(r)J_{r/M,d}.
$$

离散正弦正交性保证 $c_q(r)$ 不全为零；中心零通道可以略去。由 (6)，其非负整数幂部分的 $\log^{10}x$ 系数是

$$
F_q(x)=\sum_{r=1}^{M-1}c_q(r)c_{r/M}\mathcal S_{r/M,d}(x).
\tag{7}
$$

引理 1 保证 $F_q$ 非零且不是多项式。设 $P\in\mathbb C[X]\setminus\{0\}$。若 $P(\theta)F_q=0$，则每个 Taylor 系数 $f_k$ 满足 $P(k)f_k=0$；非零多项式只有有限个根，迫使 $F_q$ 为多项式，矛盾。因此

$$
[\log^{10}x]_{\ge0}P(\theta)J_q^{\rm val}
=P(\theta)F_q\ne0.
\tag{8}
$$

所以任何非零常系数 Euler 多项式都不能使这个明确 raw value 聚合在原点全纯。若再施加原点单值多项式 $Q(B_0)$ 且 $Q(1)\ne0$，则其最高对数系数只再乘 $Q(1)$，障碍仍在。$Q(1)\ne0$ 是保留一个非零原点 Taylor 周期模态的必要条件。

这个结论不覆盖参数导数与 $r$ 依赖的有理 Euler 耦合，不覆盖一般 $K(z)[\partial_z]$，也不覆盖完整 $s_q$ 或目标标量的全部正则化。已有单个参数系数的有限负幂主部可用 $(\theta+1)^4$ 修复，与 (8) 不冲突。

## 5. 一个明确的非 Euler 候选：杀 raw value 源并保留周期异常模态

[完整 source 闭合 §4](../../structural-period/global-transport-20261002/lobachevsky-full-source-closure-20261002/ACTUAL_FULL_SOURCE_CLOSURE.md)给出未约消的实际算子

$$
\begin{aligned}
q_s(k)&=(k+1)^{12}(k+2)^{2d}
((2k+1)^2-\xi^2)((2k+2)^2-\xi^2),\\
p_s(k)&=\prod_{i=2}^{5}(4k+i)(k+1)^{2d}((k+1)^2-\xi^2)^6,\\
\mathscr L_{\xi,d}&=q_s(\theta-1)-z p_s(\theta).
\end{aligned}
\tag{9}
$$

这里使用原变量 $z$；固定有理 $\xi$ 时 $\mathscr L_{\xi,d}\in\mathbb Q[z,\theta]$，不是常系数 Euler 多项式。它满足

$$
\mathscr L_{\xi,d}S_{\xi,d}=0,
\qquad
\mathscr L_{\xi,d}(E S_{\xi,d})=0.
\tag{10}
$$

第二式来自有理微分算子与解析继续交换。其阶数 $n=2d+16$，最高 $\theta$ 系数为 $16(1-16z)$，因此在三个实际 saddle 均 ordinary。

令 $\varphi_j$ 为实际 scalar restoration 后的规范齐次 saddle image $\widehat h_j$。现有[认证齐次配对](../../structural-period/global-transport-20261002/lobachevsky-certified-saddle-pairing-independent-audit-20261002/AUDIT.md)在匹配路径上给出 $\widehat A_{1B}\ne0$，其 $d$ 无关性已由实际交织证明；scalar restoration 不杀掉 $\widehat h_1$。所以

$$
(T_1-I)\varphi_B=\widehat A_{1B}\varphi_1\ne0.
\tag{11}
$$

若 $\mathscr L_{\xi,d}\varphi_B=0$，它作为在 saddle 1 ordinary 的标量方程的解，必须在那里全纯，与 (11) 矛盾。因此

$$
\mathscr L_{\xi,d}\varphi_B\ne0.
\tag{12}
$$

对原周期模态 $b_d$，已知 $(T_B-I)b_d=\ell_B(v_b)\varphi_B$、$\ell_B(v_b)\ne0$。故

$$
(T_B-I)(\mathscr L_{\xi,d}b_d)
=\ell_B(v_b)\mathscr L_{\xi,d}\varphi_B\ne0.
\tag{13}
$$

这给出一个实际的对照：**非 Euler 算子能够杀掉一个完整 raw value 返回，同时保留原 B 周期异常方向。** 它说明第 4 节的范围必须严格限制。

这个候选的固定阶 Taylor 算术也合法。若 $f=\sum f_kz^k$，则

$$
[z^k]\mathscr L_{\xi,d}f
=q_s(k-1)f_k-p_s(k-1)f_{k-1},\qquad f_{-1}=0.
\tag{14}
$$

清除 (9) 系数的一个固定整数分母后，原前 $N$ 项的共同分母仍可清除新前 $N$ 项。因此固定 $d,\xi$ 下此操作不增加 Taylor 共同分母的指数率；多项式 $k$ 因子只增加多项式实大小。没有据此声称完整换叶后的 Taylor 系数属于原数域。

**尚未完成的步骤。** 实际 derivative 源满足

$$
\mathscr L_{\xi,d}\partial_\xi S_{\xi,d}
=-(\partial_\xi\mathscr L_{\xi,d})S_{\xi,d},
$$

一般不被同一算子杀掉。原高矩方程的有理 Euler 耦合也不与 $\mathscr L_{\xi,d}$ 交换；对完整标量 $a_q$ 施加 (9) 并不能由 (10) 推出 $E\mathscr L_{\xi,d}a_q=0$ 或原点返回全纯。尚须证明完整过滤后对象非零、保留原关系、所有分支的可用性与实际 Taylor 数域，并支付 CDT 全费用。本稿没有提供这些结论。

## 6. 单值变分模：完整返回已封闭，其他对象仍须另算

下面给出的条件作用于一个已经固定的、具有有限维继续轨道的实际 scalar germ $f$。不能把第 4 节的 raw 聚合代入后替代完整目标。设其在原点正则奇异，原点单值算子为 $B_0$。定义

$$
\mathcal W_f=
\operatorname{span}_{\mathbb C}
\{\rho(w)(B_0-I)f:\ w\text{ 为允许路径的单值群词}\}.
\tag{15}
$$

这是有限维、单值不变的**scalar 变分空间**。令 $R\in K(z)[\partial_z]$。因为 $R$ 与解析继续交换，

$$
Rf\text{ 在原点单值}
\quad\Longleftrightarrow\quad
R(B_0-I)f=0
\quad\Longleftrightarrow\quad
R\mathcal W_f=0.
\tag{16}
$$

对第 1.1 节的完整返回 $f_q=\operatorname{restore}(Ev_a(q))$，(A3) 已给出更强结论。因为 $\Delta_M$ 在群代数中以 $B_0-I$ 为右因子，$\Delta_M f_q\in\mathcal W_{f_q}$；该空间对全部继续群词不变，故 (A3) 推出 $f_q\in\mathcal W_{f_q}$。反向包含由定义直接成立，于是

$$
\boxed{\mathcal W_{f_q}
=\operatorname{span}_{\mathbb C}\{\rho(w)f_q:\ w\text{ 为允许的单值群词}\}.}
\tag{16a}
$$

因此杀掉该完整返回的原点变分空间，必同时杀掉返回本身；此处已经不存在 $R f_q\ne0$ 的有理微分修复候选。(16a) 没有断言 $\varphi_B$ 属于这一空间：该包含关系仍未证明，但已不再是判定 $R f_q$ 是否能非零单值的必要计算。

在正则奇异假设下，单值意味着原点至多有有限极点；乘上适当 $z^N$ 可得到全纯芽。这个因子不改变 $R\varphi_B$ 是否恒为零。故原点解析修复且保留 B 周期异常方向，至少必须满足

$$
R\mathcal W_f=0,\qquad R\varphi_B\ne0.
\tag{17}
$$

特别地，若 $\varphi_B\in\mathcal W_f$，则不存在这样的 $R$。更强的包含关系——整个实际齐次 scalar 模块包含于 $\mathcal W_f$——当然也足够，但不能未经证明地使用。这里检查的是 $(B_0-I)f$ 的整个继续轨道，而非只杀掉某个局部首项，亦非无条件要求杀掉整个 $Ef$。

反向的解析候选可由 $\mathcal W_f$ 的 Wronskian 消去子构造：若其最小标量算子 $R_{\mathcal W}$ 实际属于 $K(z)[\partial_z]$，且 $\varphi_B\notin\mathcal W_f$，则该算子满足 (17)。清系数分母并乘 $z^N$ 可处理有限极点。要使输出本身非零，还必须有 $f\notin\mathcal W_f$。这个条件对上面的完整返回已由 (16a) 排除；对原 $a_q$ 或一个指定投影分量，则必须重新计算其自身的 $\mathcal W_f$，不能移用完整返回的结论。

即使得到全纯，**系数算术仍是另一个门槛**：返回芽含真实连接常数，$R\in K(z)[\partial_z]$ 本身不推出 $Rf\in K[[z]]$。必须读取原规范初值并证明该全纯部分的 Taylor 系数与真实分母 profile，不能把全纯性当成算术下降。

因此该判据对其他周期敏感对象留下的具体任务是：先固定原 $a_q$ 或一个明确的投影分量，计算它自己的 (15)，同时检查 $f$ 与 $\varphi_B$ 是否落入该空间；只有相应分离成立时，再执行上述数域与算术初值检查。即使这些检查成功，也仍需同一函数包的可用曲面和负预算。第 1.1 节的完整返回不再列作这项待尝试对象。

### 6.1 回到原 Taylor 芽：有理微分操作自动保留的算术与周期

原规范 $a_q,b\in K[[z]]$ 与 $g_q=a_q+\Xi(q)b$ 应与换叶后的投影分量区别使用。对任何已实际构造出的 $R\in K(z)[\partial_z]$，清除一个固定多项式分母并乘足够的 $z$ 幂，可写成

$$
P=\sum_{j=0}^{s}\sum_{l=0}^{L}c_{jl}z^l\theta^j\in K[z,\theta],
\qquad \theta=z\partial_z.
\tag{18}
$$

这里 $K[z,\theta]$ 指按所示次序书写的多项式系数微分算子，不把 $z,\theta$ 当作可交换变量。清分母因子是非零有理函数，所以不改变 $R\varphi_B$ 是否恒为零。若 $D_N$ 清除原 $a_q,b$ 前 $N$ 项系数的分母，另取固定整数 $C>0$ 使所有 $Cc_{jl}\in\mathcal O_K$，则

$$
[z^n]Ph=\sum_{j=0}^{s}\sum_{l=0}^{\min(L,n)}c_{jl}(n-l)^jh_{n-l},
\qquad CD_N[z^n]Ph\in\mathcal O_K\quad(0\le n\le N),
\tag{19}
$$

其中 $h=a_q$ 或 $b$。因此这个操作无需换叶算术下降，且不增加原前缀共同分母的指数率；有限移位与固定次多项式因子也不增加 Taylor 系数的指数增长率。常数和算子阶数可以依赖已经固定的 $M,q,d$，不能随逼近阶数增长后仍称为固定费用。

令 $\varphi_B=\operatorname{restore}(\widehat h_B)$ 为原 B 点的非零解析变分函数。微分与继续交换，故

$$
(T_B-I)Pa_q=\ell_B(v_a(q))P\varphi_B,\qquad
(T_B-I)Pb=\ell_B(v_b)P\varphi_B.
\tag{20}
$$

若 $P\varphi_B\ne0$，这两式仍检测**同一个**原周期比值
$\Xi(q)=-\ell_B(v_a(q))/\ell_B(v_b)$；且 $Pg_q=Pa_q+\Xi(q)Pb$ 在原 B 支全纯。$P\varphi_B\ne0$ 不能单独保证 $Pa_q\ne0$，也不提供全局叶或 CDT 净预算。

于是一个具体正向候选是

$$
P\operatorname{restore}(Ev_a(q))=0,\qquad P\varphi_B\ne0.
\tag{21}
$$

第一式使原 $Pa_q$ 在指定 $1/16$ 回路下单值；它不同于对完整返回本身寻求非零原点修复。对固定 $q$，(21) 可由返回的完整继续轨道与 $\varphi_B$ 分离来检验，但该轨道的 Wronskian 消去子仍须证明在 $K(z)$ 上。只消掉这一个返回，也不自动保证其他叶在 $1/16$ 普通。下一小节给出较强的、无需未知连接系数的**全状态统一**输入；两者不可混同。

### 6.2 完整系统在 $1/16$ 的代数 Frobenius 输入

采用[完整 source 闭合 §4–6、§8](../../structural-period/global-transport-20261002/lobachevsky-full-source-closure-20261002/ACTUAL_FULL_SOURCE_CLOSURE.md)的 unchanged-H 系统，并保留标量恢复所需的逆 Euler 状态。写 $t=1-16z$，完整连接为

$$
\frac{dY}{dt}=\left(\frac{A_0}{t}+A_1+A_2t+\cdots\right)Y,
\qquad A_j\in M_D(K).
\tag{22}
$$

**实际残基结论。** 该系统满足

$$
A_0^2=\lambda A_0,\qquad \lambda=-\frac{33}{2}.
\tag{23}
$$

证明可从原 source 多项式直接读出。其阶数为 $n=2d+16$，$q_s(\theta-1)$ 的最高两系数为 $16$、$16(2d-1)$；$p_s(\theta)$ 的最高两系数为 $256$、$256(2d+31/2)$。因此 $l_n=16(1-16z)$，而

$$
\frac{l_{n-1}(1/16)}{16}
=(2d-1)-(2d+31/2)=-33/2.
\tag{24}
$$

单个 value companion 的残基 $A_s$ 只在末行非零，所以 $A_s^2=\lambda A_s$。参数导数通道的残基是
$\bigl(\begin{smallmatrix}A_s&0\\\partial_\xi A_s&A_s\end{smallmatrix}\bigr)$；对前式微分并使用 $\partial_\xi\lambda=0$，同样得到 (23)。每个 source jet 块的 $\lambda$ 特征空间维数为 2。完整系统的矩、常数及所有逆 Euler 行在 $1/16$ 普通：来源中 forcing 的多项式次数小于 source 阶数，直接读取现有 jets，无须再除以 $1-16z$；$I-zA_\infty$ 在该点可逆。恢复层的逆 Euler 方程也普通。因此完整残基仅保留上述 source 块，(23) 对完整系统成立。

由 (23)，$A_0$ 半单。取 $\ker(A_0-\lambda I)$ 的任一 $K$ 基 $v_{0,j}$，各自唯一确定

$$
Y_j(t)=t^\lambda\sum_{m\ge0}v_{m,j}t^m,\qquad
((\lambda+m)I-A_0)v_{m,j}
=\sum_{k=1}^{m}A_kv_{m-k,j}.
\tag{25}
$$

对每个正整数 $m$，左端矩阵可逆，因为 $\lambda+m$ 不等于 $0,\lambda$；其逆明确为
$I/(\lambda+m)+A_0/[m(\lambda+m)]$。所以全部 $v_{m,j}\in K$。正则奇异收敛定理保证这些级数收敛；$0$ 特征空间的递推则给出全部解析解。因此这些有限个 $K$ 初始向量恰指定完整 $E=(I-T)/2$ 像的局部基，不需要原 Taylor 芽到此点的未知连接矩阵。它们**没有**给出实际 $Ev_a(q)$ 在该基中的系数。

应用原有理标量恢复，得到有限个标量芽 $f_j\in t^\lambda K((t))$；零输出可以保留。它们有共同的 $K(z)$ 标量消去子，因为来自同一个有限维有理连接。令 $L_{16}$ 为它们在 $\mathbb C(z)[\partial_z]$ 中的最低阶首一共同消去子。它实际属于 $K(z)[\partial_z]$：固定 $K$ 的常数域自同构保持每个形式芽 $f_j$，故保持其唯一最低阶首一消去子。这里的下降依据是这组**明确的代数形式初值**，不适用于任意含未知连接常数的单一返回。

这样得到一个可直接提交给有理微分模计算的输入：原完整连接、原标量输出和 (25) 的有限初始向量。计算其最小共同消去子后，检验

$$
L_{16}\varphi_B\ne0.
\tag{26}
$$

若 (26) 成立，清分母即产生 (21) 的统一算子，并杀掉完整系统任意叶的 $1/16$ 变分。若 (26) 不成立，所有统一杀掉这些 $f_j$ 的有理微分算子都杀掉 $\varphi_B$，因为它们都是 $L_{16}$ 的左倍数。这只判定这个较强统一方案；固定 $q$ 的较小返回轨道仍可能不同。本文尚未计算 $L_{16}$ 或判定 (26)，也没有把有限前缀拟合当成最小算子的证明。

实际导出文件 [full-companion-M3-d2.json](../../structural-period/global-transport-20261002/lobachevsky-full-source-closure-20261002/full-companion-M3-d2.json) 提供一个 188 维可复用输入。[结构核验程序](../source-probe-growth-20261013/verify_structure.py)只读精确复算其 $1/16$ 残基，得到 118 个非零条目、秩 4、迹 $-66$，并验证 (23)；最小多项式恰为 $X(X+33/2)$。该样例核验的是上述一般公式对应的实际实现，不替代全参数推导，也不证明 (26)。

### 6.3 实际 188 维输入：候选消去子的显式有限零判据

本节只针对上述导出的 $M=3,d=2$ 系统，不把维数或常数外推到全部分母。2026-10-18 的本地推导与本会话独立交叉核对给出一个可执行的认证长度；它不假设已经求出 $L_{16}$。保留完整 188 维空间，不声称这个实现最小。

**定理 2。** 令 $f_1,\ldots,f_4$ 为 (25) 的四个反射像基向量经原恢复 $-M^4\theta^4U_2=-81\theta^4U_2$ 得到的标量。给定

$$
P=\sum_{j=0}^{s}\sum_{l=0}^{L}c_{jl}z^l\theta^j,
\qquad s,L\in\mathbb Z_{\ge0},\quad c_{jl}\in\mathbb C,
$$

置 $\mu=5/2-s$、$N=188L+7s+1519$。若每个 $Pf_j$ 的 $t^{\mu+n}$ 系数在 $0\le n\le N$ 全部精确为零，则

$$
Pf_j\equiv0\qquad(1\le j\le4).
\tag{27}
$$

这里 $Pf_j\in t^\mu\mathbb C[[t]]$，没有更低幂或对数项。对 $K$ 系数候选，全部核验都可在 $K$ 内完成。任意更短的有限拟合仍不自动给出 (27)。

**实际局部输入。** 下列界作用于完整系统的全部解及其标量恢复。

1. 在 $t=0$，source 状态最低指数为 $-33/2$，而每个 value 或 derivative scalar 的 19 阶 $\theta$ 导数都已保留在状态中。半整数的下降阶乘不为零，故 source scalar 的最低半整数指数至少为 $-33/2+19=5/2$。逆 Euler 方程在此普通，其纯半整数解不会降低指数。实际 forcing 的多项式次数至多17，最低指数因而至少为 $-29/2$。moment 方程阶数21且最高块 $I-zA_\infty$ 在此可逆，故 $U$ 的半整数指数至少为 $13/2$，恢复 $-81\theta^4U_2$ 后至少为 $5/2$。由此得 $Pf_j$ 的下界 $\mu$。局部反射半单，负特征空间维数至多4；其余标量解在此解析。
2. 在原点，完整状态的最低指数为 $-5/4$。moment 的精确指标多项式为

$$
   Q_2(v-1)=v^{12}(v-1)^2(v+1)^5(4v+3)(4v+5)/16.
$$

   source 最低指数为 $-1$；导出 Euler 指数集合为 $\{-1,-5/6,-2/3,-1/3,-1/6,0\}$。$\theta$ 和非负 $z$ 幂均不降低原点最低指数，故 $P$ 后仍有同一下界。
3. 在无穷远，以 $u=1/z$ 计，完整状态最低指数为0。实际 [moment 多项式矩阵](../../structural-period/global-transport-20261002/lobachevsky-actual-saddle-transport-20261002/companion_d2.json) 满足

$$
   \begin{aligned}
   \det P_2(v)={}&256v^{18}(v+1)^{17}(v+2)^2(2v+1)^2(2v+3)^{14}\\
   &\cdot(4v+3)^3(4v+5)^3(4v+7)^2(4v+9)^2.
   \end{aligned}
$$

   所有根非正，转为 $u$ 指数后非负。source 指数为 $i/4$（$i=2,\ldots,5$）、$1$、$1\pm\xi$，Euler 指数为 $-\alpha\ge0$，常数坐标指数为0。完整连接在此为 Fuchsian；块三角耦合不改变指标根。$P$ 只可能通过 $z^L$ 将最低指数降到 $-L$。
4. 在三个 saddle，每个原恢复标量为解析函数加 $\varphi(t)\log t$，其中 $\operatorname{ord}\varphi\ge2$；局部单值变分秩至多1。这来自原完整 rank-one 定理：$d=2$ 时规范齐次 moment 像从 $t^6$ 开始，恢复的四次 $\theta$ 导数最多降至 $t^2$。因此 $P$ 后仍有余维至多1的解析子空间；异常列的第 $i$ 次普通导数最低幂至少为 $\min(0,2-s-i)$。

这些完整局部陈述依赖 [full-source closure §§4–6](../../structural-period/global-transport-20261002/lobachevsky-full-source-closure-20261002/ACTUAL_FULL_SOURCE_CLOSURE.md) 的普通性和全局 Fuchsian 实现；不是仅由残基特征值推断无对数或极点消失。程序另从两个实际导出文件精确核对指标因式及 Euler 指数。

**Wronskian 证明。** 令 $V$ 为完整解空间经 $P\circ\operatorname{restore}$ 的标量像，$r=\dim_{\mathbb C}V\le188$；令 $e\le\min(r,4)$ 为其在 $t=0$ 的负特征空间维数。$r=0$ 或 $e=0$ 时结论直接成立。否则取 $V$ 的任意基，其 $z$-Wronskian 记为 $W$。解析继续只将 $W$ 乘以常数；正则奇异性保证 $W'/W$ 在奇点亚纯，故为有理函数。各处 $W$ 的局部幂阶总和为0；普通点只有非负阶零点。共振对数不会改变以下指数下界。

记 $\beta_a$ 为 $W$ 在相应局部参数下的阶。在原点和无穷远，以上指数给出

$$
\beta_0\ge-5r/4-r(r-1)/2,\qquad
\beta_\infty\ge-rL+r(r-1)/2.
$$

第二式已计入从 $z$ 导数到 $u$ 导数的 Wronskian 因子 $u^{r(r-1)}$。在每个 saddle，选择至少 $r-1$ 个解析基向量，沿最后一列展开行列式，得到

$$
\beta_{\mathrm{saddle}}\ge\min(0,3-s-r).
$$

舍弃普通点的非负零阶，再用除子求和，得

$$
\beta_{16}\le r(L+5/4)+3\max(0,r+s-3).
\tag{28}
$$

在 $1/16$ 处分别对解析与半整数扇区取按首个非零系数消元的基。解析扇区的 $r-e$ 个互异首指数至少为 $0,\ldots,r-e-1$；半整数扇区的 $e$ 个互异首指数，除最大者 $\alpha$ 外，至少为 $\mu,\ldots,\mu+e-2$。两扇区的指数不相等，Wronskian 的首项 Vandermonde 非零。因此

$$
\alpha-\mu
\le\beta_{16}+e(r-e+s-3/2)-1
\le188L+7s+1519.
\tag{29}
$$

最后一步在 $1\le r\le188$、$1\le e\le\min(r,4)$、$s,L\ge0$ 上取上界；最大界由 $r=188,e=4$ 给出。半整数扇区的任一非零元素，其首指数不超过这组消元基的最大指数。所以若所述前缀全零，该元素只能恒零，证明 (27)。表观奇点只是 $W$ 的普通零点，已按非负贡献处理。

**四步精确生成。** 不必为检验 (27) 先作 188 维有理函数消元。令

$$
C(z)=\det(I-zA_\infty)
=1-385277200z+707092545536z^2-17592186044416z^3,
$$

$$
q(t)=(1-t)C((1-t)/16)=\sum_{j=0}^{4}q_jt^j.
$$

对实际 $t$-连接 $A(t)$，$B(t)=tq(t)A(t)=\sum_{j=0}^{4}B_jt^j$ 是矩阵多项式，$q_0\ne0$、$B_0=q_0A_0$。因此 (25) 等价于

$$
q_0\bigl((n+\lambda)I-A_0\bigr)v_n
=\sum_{j=1}^{\min(4,n)}
\bigl(B_j-(n-j+\lambda)q_jI\bigr)v_{n-j},
\qquad\lambda=-33/2.
\tag{30}
$$

先将 (30) 除以 $q_0$，再使用 (25) 后给出的显式逆矩阵。实际残基的非零行是零基坐标 $82,102,123,143$；相应四个标准向量给出 (25) 的有理首向量。恢复输出是第12坐标乘 $-81$，保留原 $-M^{2d}$ 因子。检验到 $t^{\mu+N}$ 只需状态系数到 $m=19+N$；微分至多下降 $s$ 阶，与 $\mu$ 的相同下降抵消。已有[验证器](../source-probe-growth-20261013/verify_structure.py)直接读取原连接、核对四次多项式清分母，并实现此递推。

该程序已精确生成四个种子的前27项状态；恢复标量在 $t^{5/2}$ 起的前四阶系数矩阵秩为4。因此本实例的四个局部恢复标量线性无关，$L_{16}$ 的阶数至少为4。这项有限非零行列式是局部独立性的充分证书，仍不计算全局 B 配对。

对固定 $(s,L)$，可先用较短前缀求候选，随后按完整长度认证；也可直接以 (27) 的全部系数建立有限齐次线性系统。其精确核中的算子确实消去全部四个 $f_j$。再对已规范的 $\varphi_B$ 检出一个非零精确系数，才得到保周期分离。没有找到某个有界次数的候选，只排除那个有界类。本节尚未找到分离算子或判定 (26)，也没有完成主猜想。

### 6.4 纯 derivative 源的半整数像：严格的 $d=8$ 到 $d=2$ 交织

本节给另一条实际判定途径，目标是认证一个全反射像输入的 B 配对；它不为原 $q$ 更换算术参数。固定 $M=3,\xi=1/3$，只打开 ambient derivative 通道 $T$，令 value 通道 $S=0$，其余源均为零。此时 $\mathscr S_dT=0$。在 $1/16$，source、逆 Euler 状态和 moment 均取纯半整数规范。这个输入不必来自原参数导数 Taylor 芽，但属于 §6.2 的完整 $E$ 像。

写 $x=16z$、$\mathcal P=(\theta+1)^{12}$，用 $\mathscr S_d$ 表示 source 算子，用 $\mathscr M_d=Q_d(\theta-1)I-z\mathbf P_d(\theta)$ 表示 moment 算子。完整 ray 的 $d$ 依赖只通过原归一化因子进入，故

$$
B_8(k,\xi)=\frac{(k+1)^{12}}{(k+2)^{12}}B_2(k,\xi),\qquad
Q_8(k)=\frac{(k+2)^{12}}{(k+1)^{12}}Q_2(k),
\qquad\mathbf P_8=\mathbf P_2.
$$

令 $D_d=Q_dB_d$，直接得到完整强制耦合及算子恒等式

$$
\boxed{D_8=D_2=:D,\qquad
\mathscr S_8=\mathscr S_2\mathcal P,\qquad
\mathscr M_2\mathcal P=\theta^{12}\mathscr M_8.}
\tag{31}
$$

最后一式使用 $\theta^{12}z=z(\theta+1)^{12}$，不能漏掉这个移位。source 的两个多项式分别满足 $q_{s,8}(k)=q_{s,2}(k)(k+2)^{12}$ 和 $p_{s,8}(k)=p_{s,2}(k)(k+1)^{12}$。这些是显式全参数身份；验证器另读取原 $d=2$ 导出矩阵及精确 ray 数据，重建 $d=8$ 多项式并核对 moment 身份。

在 $t=1-x$ 取 $T_2=t^{5/2}(1+O(t))$。以纯半整数逆 Euler 积分定义

$$
T_8(x)=\frac1{x\,11!}\int_1^x
\bigl(\log(x/u)\bigr)^{11}T_2(u)\,du.
$$

则 $\mathcal PT_8=T_2$，(31) 给 $\mathscr S_8T_8=0$，并且

$$
T_8=t^{29/2}\bigl(C^{-1}+O(t)\bigr),\qquad
C=\prod_{j=0}^{11}(29/2-j)=\frac{412685556908625}{4096}\ne0.
\tag{32}
$$

每个逆 Euler 因子的齐次核在 $x=1$ 全纯，故其纯半整数逆唯一。它与 $\mathcal P$ 的交换差属于同一个解析齐次核，又是纯半整数，因而为零。这样保留了 $D(\theta)$ 的全部真分式项；本 $E$ 扇区的常数边界为零。

令 $U_8$ 为 $\mathscr M_8U_8=zD(\theta)T_8$ 的纯半整数解，其中 $D$ 取 derivative 列。由 (31)，

$$
\mathscr M_2(\mathcal PU_8)
=\theta^{12}zD(\theta)T_8
=zD(\theta)\mathcal PT_8
=zD(\theta)T_2.
$$

moment 方程在 $x=1$ 普通，其齐次解全纯，所以纯半整数特解唯一。因此

$$
\boxed{\mathcal PU_8=U_2.}
\tag{33}
$$

这一步是在指定 ambient 半整数扇区重新证明的；没有将来源中仅针对实际芽的交织直接扩大到任意 ambient 初值。

原 B 规范齐次像分别从 $v t_B^{18}/18!$、$v t_B^6/6!$ 开始。$\mathcal P$ 与继续交换，且 (31) 将齐次解送到齐次解，所以它将 B 的一维单值化像送入对应像；首项给出非零且规范系数恰为1，即 $\mathcal P\widehat h_{B,8}=\widehat h_{B,2}$。于是，在 (32) 的匹配源规范下，两个完整 B 配对相同。若计算采用 $T_8$ 首系数为1的另一规范，则须使用 $c_{B,2}=c_{B,8}/C$。若两边均以最高 source jet 的标准向量为首向量，则 $\theta^{19}\mathcal P$ 的最高项为 $\theta^{31}$，匹配系数恰为1。

对应原 $d=2$ 输出是 $-81\theta^4\mathcal PU_8$，不能用 $d=8$ 的另一恢复公式替代它。若某一匹配路径上严格认证 $c_{B,8}\ne0$，则对嵌回188维系统、已处于 $E$ 像的恢复标量 $f_2=-81\theta^4U_2$ 有

$$
(T_B-I)f_2=c_{B,2}\varphi_B,\qquad
0=L_{16}(T_B-I)f_2=c_{B,2}L_{16}\varphi_B.
$$

这将严格推出 $L_{16}\varphi_B=0$，否定 §6.2 的全状态统一滤波方案；不会排除每个固定 $q$ 的较小返回轨道，也不会证明主猜想。当前尚无完整区间配对证书。$d=8$ 交织提供合法的另一计算实现，但 source jet 残基仍为 $-33/2$，不保证未经实际误差估计的性能改善。

## 7. 本会话核验与结论边界

本会话以 Python 3.12 和 SymPy 做了只读精确核验：从 Bernoulli 多项式独立生成 (3) 的前八阶，逐阶核对 (4) 的次数与首系数；另用五组不同有理节点核对 (5)。前三项为

$$
P_1(X)=\frac{11X}{2},\quad
P_2(X)=\frac{121X^2-23X}{8},\quad
P_3(X)=\frac{1331X^3-712X^2+47X}{48}.
$$

一般参数与全阶结论由第 2–4 节的推导承担；有限核验没有替代该证明。没有重新运行旧 4096-bit 齐次配对运输，(11) 按上述已读冻结认证的范围使用。

原 Rodrigues 现有实际余项已具有非零 $4096^{-m}$ 首项，仅换成方向专属误差不能免费提高指数；群平均也不能从原单个实关系免费得到共轭零关系。本稿以 (A3)–(A4) 关闭了固定完整反射返回的非零有理微分原点修复；(16a) 给出相应变分空间的精确结构。原 $a_q$ 经固定多项式系数微分算子处理时的 Taylor 算术及前缀分母控制已由 §6.1 给出，但所需微分分离、输出非零和全局预算仍未证明；其他周期敏感投影分量仍须各自证明算术下降。§6.2 的统一方案尚未计算 $L_{16}$ 或判定 $L_{16}\varphi_B\ne0$。没有完成主猜想、BLOCKER 命题 B 或 CDT 收尾。
