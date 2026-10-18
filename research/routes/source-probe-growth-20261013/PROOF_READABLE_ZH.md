# 原点双绕行探针：精确递推、Fourier 支撑增长与顶边检验（工作稿）

阅读维护说明（2026-10-18）：本页完整保留[PROOF_DRAFT_ZH.md](PROOF_DRAFT_ZH.md)的正文、公式、论证及原有复核陈述，只规范公式分隔符和空行。原稿字节与指纹不变。本批按用户要求只整理已有本地结果，没有复跑计算程序，也未新增独立数学审稿；范围、版本差异和证据入口见[本地成果整理记录](../../../history/docs/local-research-organization-2026-10-18.md)。 原稿末节声称47项检查，所指v2文件未保存；现存JSON为43项，且绑定的是较早脚本／稿件版本。本页把证据链接改到实际43项文件并保留原稿47项陈述，不把两者当作同一版本，也不补造剩余4项结果。

---

2026-10-13。**本地候选推导，待独立复核；主猜想仍未证明。** 本稿不改动旧受控证据、MAIN、BLOCKER、自然周期矩阵 Schur 路线或 `volume-transforms`。既有有限 Fourier 定理不是本稿新结果。

本稿的新增对象是随整数 $k$ 增长的原点双绕行探针。给出实际完整 universal core 上一个可构造的原点谱消去多项式，由它得到精确 $k$ 递推及 Fourier 支撑的斜率一上界。其顶边系数归结为一个由有限 seed 连接数据确定的显式多项式。**实际 seed、顶边多项式的非零性、单一整数消去词及 CDT 净预算仍未知。**

## 1. 输入与准确对象

固定同一原点、$1/16$、三个 saddle 的匹配 stem。记原点单值算子为 $B=T_0$，$1/16$ 反射为 $T$，$E=(I-T)/2$。原点算子 $B$ 与 saddle 名称“B 点”不同，本文 saddle 指标用 $i$。

使用 [universal Cauchy kernel](../../structural-period/global-transport-20261002/lobachevsky-actual-connection-geometry-20261002/UNIVERSAL_CAUCHY_KERNEL_AND_PERIODIC_SADDLE_PAIRING.md) §§2、4–5 的实际 $G_d(\xi,z)$ 及

$$
H_d=EG_d,\qquad
H_d(\xi+1)-H_d(\xi)
=\partial_\xi\{\xi^{2d+1}ES_{\xi,d}\},\qquad
H_d(1-\xi)=-H_d(\xi).
\tag{1}
$$

该 $\xi$ 是源位置参数；没有将它当成原周期 $\Xi(q)$。

在 canonically normalized full core 中，令 $V_d^\xi$ 为实际 universal germ。定义

$$
K_{i,k}(\xi)=\widehat\ell_{i,2}\bigl(B^{2k}EV_2^\xi\bigr),
\qquad k\in\mathbb Z.
\tag{2}
$$

等价地，在 scalar 的单位 $t_i^2\log t_i$ 规范下，

$$
K_{i,k}(\xi)=-4\pi i\,
[t_i^2\log t_i]\bigl(B^{2k}EG_2(\xi,z)\bigr).
\tag{3}
$$

这里是对实际返回标量继续后提取坏系数；不是把一个 raw source 状态代替完整 scalar。规范来自 [scalar/core crosswalk](../../structural-period/global-transport-20261002/lobachevsky-actual-connection-geometry-20261002/SCALAR_LEADING_LOG_AND_CANONICAL_CORE_CROSSWALK.md) §§1–2。

crosswalk 的 actual moment/source 交织 $(\theta+1)^{2d-4}$ 与解析继续、$B^{2k}$、$E$ 都交换，且不杀掉 canonical saddle image。因此 (2) 的 canonical core 量适用于全部原固定 admitted $d\ge2$；这只统一解析配对，不改变原 $d$ 的算术费用。

## 2. 每个固定双绕行探针仍为整个奇周期三角多项式

对固定 $k$，在 (1) 中沿同一原点回路继续 $2k$ 次，得到 scalar 恒等式

$$
B^{2k}H_d(\xi+1)-B^{2k}H_d(\xi)
=B^{2k}\partial_\xi\{\xi^{2d+1}ES_{\xi,d}\}.
\tag{4}
$$

右边**作为 scalar 函数**属于实际 source 及其参数导数模块。完整闭合稿的 source companion 仅在 $0,1/16$ 奇异，故该模块的每个继续分支在所有 saddle 处 ordinary。$B^{2k}$ 的继续不改变这个性质。于是右边的 saddle logarithm 为零，这证明 $K_{i,k}(\xi+1)=K_{i,k}(\xi)$。这里不需要声称 (4) 的右边是一个 source-free moment state；证明只使用真正 scalar 恒等式及 scalar logarithm 的消失。

(1) 的反射恒等式沿同一路径继续，给出 $K_{i,k}(1-\xi)=-K_{i,k}(\xi)$，再结合周期性得到奇性。$H_d$ 在整数参数的全 Laurent 主部已由 $E$ 杀掉；参数解析继续及固定 saddle 提取保持全纯。因此每个 $K_{i,k}$ 在整个 $\xi$ 平面全纯。

既有 [有限 Fourier 定理](../../structural-period/global-transport-20261002/lobachevsky-actual-connection-geometry-20261002/FINITE_FOURIER_SUPPORT_OF_ACTUAL_PAIRING.md) §§1–4 的实际 finite-dimensional gauge 与 small-disk Cauchy 估计，也适用于加上这**一个固定有限**回路 $B^{2k}$ 的路径。因此每个固定 $k$ 有有限 Fourier 支撑：

$$
K_{i,k}(\xi)=\sum_{n\ge1}\kappa_{i,k,n}\sin(2\pi n\xi),
\tag{5}
$$

其中仅有限个系数非零。不将该路径的 type 取成局部 $5\pi$，也不对所有 $k$ 免费取共同 cutoff。下面的新递推才控制随 $k$ 的支撑增长。

## 3. 一个实际 universal realization：维数至多865

以下构造只在 analytic reference $d=2$ 中作；它依 [完整 source 闭合](../../structural-period/global-transport-20261002/lobachevsky-full-source-closure-20261002/ACTUAL_FULL_SOURCE_CLOSURE.md) §§3–7 的原 Pearson circuit 与 §8.1 的实际 universal 两源输入。

universal 源位置为 $\eta=\xi,1-\xi$，权为 $+1/2,-1/2$，各自保留 value 与对自己位置参数的 derivative。每个位置使用未约消的20阶 source 方程及其一阶参数 jet，合计40维；两个位置共80维。保留两个常数边界坐标。

原 $d=2$ 齐次 moment clearing 为

$$
Q_2(s)=s^2(s+1)^{12}(s+2)^5(4s+7)(4s+9)/16,
$$

阶数21，三矩 companion 维数63。完整 forcing 的12个 rational multiplier 条目，可以共用下面的 monic clearing（除去固定 leading constant 即可）：

$$
\begin{aligned}
q_*(s,\xi)={}&s^6(s+1)^{26}(s+2)^4(2s+1)(2s+2)
\prod_{n=0}^5(4s+4+n)\\
&\cdot\prod_{\eta\in\{\xi,1-\xi\}}
\{((2s+1)^2-\eta^2)^2((2s+2)^2-\eta^2)^2\}.
\end{aligned}
\tag{6}
$$

其次数为60。它是完整闭合稿 (7.2) 对两个 universal 位置的实际共同清分母，保留所有源更新的分母。它清 $B_2(s,\eta)$，因而也清 $D_\eta(s)=Q_2(s)B_2(s,\eta)$。

对每个条目 $D_\eta=p_\eta/q_*$，引入一个60阶 Euler auxiliary

$$
q_*(\theta,\xi)y=p_\eta(\theta,\xi)f,
\tag{7}
$$

其中 $f=S_\eta-c_\eta$ 或 $T_\eta$。用原点 Taylor 规范固定其实际初值；保留整个 Euler 齐次核。$p_\eta$ 的高阶 source 导数由已有 source companion 精确约化，其 leading coefficient 不依赖 $\xi$，无需增加 source 状态。约化系数在 $z=0$ 解析，只有已有 source 点的分母。

12个 auxiliary 共720维。于是这个实际 block-triangular realization 的维数至多

$$
D=80+2+720+63=865.
\tag{8}
$$

这是可直接构造的上界，不是最小维数主张。不把 $q_*$ 乘到齐次 moment 方程上。$G_2$ 在此 realization 中只是已有 moment jets 的 scalar 输出：由 universal 定义 $U_{2,k,2}^\xi=-k^{-4}C_{k,2}J_{2,k}(\xi)$ 与 Cauchy integral 定义，$G_2=-\theta^4U_2^\xi$，所以不需附加 scalar-restoration Euler 状态。

## 4. 完整原点谱及其消去多项式

该 realization 在原点为 regular singular，block-triangular 对角块的原点谱逐项如下。

| 对角块 | 原点指数／其来源 | monodromy 特征值 |
|---|---|---|
| 每个20阶 source value 块 | 完整闭合稿 (4.3) 的 $q_s(\theta-1)$；整数指数及 $\pm\eta/2,(1\pm\eta)/2$ | $1,\ \pm e^{\pm\pi i\eta}$ |
| source 参数 derivative 扩张 | 与 value 块相同对角方程；扩张只增 Jordan 层 | 相同 |
| Euler auxiliaries | (6) 的全部根：整数、半整数、四分之一整数，以及 $-(1\pm\eta)/2,-(2\pm\eta)/2$ | $1,-1,\pm i,\ \pm e^{\pm\pi i\eta}$ |
| 三矩 companion | $Q_2(\theta-1)$ 的指数 $1,0,-1,-3/4,-5/4$ | $1,\ \pm i$ |
| 常数边界 | 指数0 | $1$ |

源位置 $1-\xi$ 不增加新的特征值，因为 $\pm e^{\pm\pi i(1-\xi)}$ 仍在 $\{\pm e^{\pm\pi i\xi}\}$ 中。完整非对角耦合不改变谱，但可以增加 Jordan 层。以下按实际 block chain 支付这些层，不假设 semisimple 或无共振。

先取 generic $\xi$，使各变量特征值与固定特征值互不重合。两个 source 位置在 source 层是 direct sum，常数在 raw $S,T$ 坐标中也与 source 块 direct sum，只直接驱动 Euler 输入。因此各特征值的 source 层 Jordan 最大长度，$1$ 为 $2(12+4)=32$，每个变量 $\pm e^{\pm\pi i\xi}$ 为2；没有另加常数链长。

单个60阶 $q_*$ Euler 块的 monodromy 重数如下：

| 特征值 | 重数 | 逐因子账本 |
|---|---:|---|
| $1$ | 39 | $s^6,(s+1)^{26},(s+2)^4,(2s+2)$，以及 $n=0,4$ 两个整数根 |
| $-1$ | 2 | $(2s+1)$，以及 $n=2$ 的半整数根 |
| $-i$ | 2 | $n=1,5$ 的四分之一整数根 |
| $+i$ | 1 | $n=3$ 的四分之一整数根 |
| 每个 $\pm e^{\pm\pi i\xi}$ | 4 | $\eta=\xi,1-\xi$ 的两个因子各贡献重数2 |

12个 Euler auxiliaries 在 source 商层中 mutually independent，故取单块最大 Jordan 长度即可，不能把其重数乘12。moment 层的 $1$ 重数为 $3(12+2+5)=57$，$\pm i$ 各为3。

对于不变 block filtration，一个固定特征值的 Jordan nilpotence index 至多为各 successive quotient 的 index 之和。这可由 $(B-\lambda I)^{a_j}$ 逐层将其 primary 子空间送入前一层直接证明；其他 primary 上 $B-\lambda I$ 可逆，不改变此估计。于是真实 block chain `source/constant → Euler → moment` 给出：

$$
\begin{array}{c|ccccc}
B\text{ 的特征值}&1&-1&+i&-i&\pm e^{\pm\pi i\xi}\\
\text{Jordan 长度上界}&128&2&4&5&6
\end{array}
$$

其中 $128=32+39+57$，变量上界为 $6=2+4$。将 $B$ 平方只合并 primary 空间的 direct sum，不将这些不同特征值的 Jordan 长度相加。因此 $B^2$ 的 $1,-1,w,w^{-1}$ primary 长度分别至多 $128,5,6,6$。

令 $w=e^{2\pi i\xi}$。于是 $B^2$ 的所有特征值均属于

$$
\{1,-1,w,w^{-1}\}.
$$

实际完整矩阵因而满足更小的消去恒等式

$$
\boxed{R_w(B^2)=0,\qquad
R_w(X)=(X-1)^{128}(X+1)^5(X-w)^6(X-w^{-1})^6.}
\tag{9}
$$

次数为145。这个证明不声称找到最小消去多项式。共振参数处不能仅依据上表沿用分离 primary 的计数；正确接法是参数解析延拓。实际 finite realization 的 leading coefficients 均与 $\xi$ 无关，(6) 与 source 系数均为参数多项式。以共同 ordinary 基点单位初矩阵定义的 monodromy 因而对参数解析。(9) 先对 generic $\xi$ 成立，再由矩阵解析恒等式延伸到共振点。这保留实际共振，不使用可约表示的无共振 companion 等价。

若不使用上述较细 block 计数，原865维上界仍独立给出较粗的 $(X^2-1)^{865}(X^2-(w+w^{-1})X+1)^{865}$ 消去式；不将其登记为新的最小维数。

## 5. 精确 $k$ 递推及支撑增长

写 $R_w(X)=\sum_{a=0}^{s}r_a(w)X^a$，$s=145$。则 (9) 对每个 saddle 的实际探针给出

$$
\boxed{\sum_{a=0}^{s}r_a(w)K_{i,k+a}(w)=0\quad(k\in\mathbb Z).}
\tag{10}
$$

每个 $r_a$ 都是固定 Laurent 整多项式，$\deg_w r_a\le6$（正、负频率绝对值都至多6），$r_s=r_0=1$。所以正、反向递推均不需要除以参数函数，不制造整数参数极点。

为得到比逐步“每步付6频率”更强的支撑界，固定 $i$，记

$$
F_i(t,w)=\sum_{k\ge0}K_{i,k}(w)t^k,
$$

$$
\mathcal D(t,w)=(1-t)^{128}(1+t)^5(1-wt)^6(1-w^{-1}t)^6
=\sum_{a=0}^{s}d_a(w)t^a.
\tag{11}
$$

由 (10)，严格有

$$
F_i(t,w)=\frac{Q_i(t,w)}{\mathcal D(t,w)},\quad
Q_i(t,w)=\sum_{j=0}^{s-1}q_{i,j}(w)t^j,
$$

$$
q_{i,j}(w)=\sum_{a=0}^{j}d_a(w)K_{i,j-a}(w).
\tag{12}
$$

因此只需145个 seed $K_{i,0},\ldots,K_{i,144}$。它们的实际连接 Fourier 系数仍未评价，本文没有把它们当作已知非零数字。

如果 seed 共同 cutoff 为 $N_*$，则 $q_{i,j}$ 的正、负频率绝对值至多 $N_*+6$。另一方面，

$$
\frac1{\mathcal D(t,w)}=\sum_{m\ge0}h_m(w)t^m
$$

的每个 $h_m$ 支撑在 $[-m,m]$：两个固定因子不增加频率；变量因子的项具有频率 $b-c$，且 $b+c\le m$。所以得到新的相对增长界

$$
\boxed{\operatorname{supp}_w K_{i,k}\subseteq
[-N_*-6-k,N_*+6+k]\qquad(k\ge0).}
\tag{13}
$$

这以**双绕行次数 $k$ 为单位，频率斜率为1**。它不评价初始 $N_*$，不是一个数值 absolute cutoff，也不是实际支撑下界。对负 $k$，用 $B^{-2}$ 相同谱和有限负向 seed 得到同型界。

## 6. 顶边系数：一个可认证的有限多项式条件

若全部 $q_{i,j}$ 为零，则全部探针恒零。否则定义

$$
a_i=\max_{q_{i,j}\ne0}\{\deg_w q_{i,j}-j\},
\quad
J_i=\{j:\deg_w q_{i,j}-j=a_i\},
$$

$$
\alpha_{i,j}=[w^{j+a_i}]q_{i,j}(w),\qquad
\mathcal P_i(k)=\sum_{j\in J_i}\alpha_{i,j}
\binom{k-j+5}{5}.
\tag{14}
$$

对 $k\ge144$，(12) 的支撑至多 $k+a_i$。在此顶边，$h_{k-j}$ 中只能取 $(1-wt)^{-6}$ 的纯正频率项；固定因子的非零次数会损失至少一单位频率，$(1-w^{-1}t)^{-6}$ 的正次数会损失至少两单位频率。因此严格有

$$
\boxed{[w^{k+a_i}]K_{i,k}(w)=\mathcal P_i(k)
\qquad(k\ge s-1).}
\tag{15}
$$

$\mathcal P_i$ 是由有限实际 seed Fourier 系数决定、次数至多5的多项式。**如果独立证明它不恒为零**，则除至多5个整数 $k$ 外，该顶边非零；奇性还保证相反负频率同步非零。

这只是一个明确的可复核非零接口。不能由形式上存在参数谱 $w,w^{-1}$ 就认定 $\mathcal P_i\ne0$：实际 saddle 行可能杀掉相应主方向，或者有限 seed 顶边发生相消。若 $\mathcal P_i=0$，(13) 仍成立，(15) 只说明该候选顶边未被观测。

## 7. 原有理方向、alias 与实际群词

对原 $M,q$ 和原 admitted $d$，定义实际 canonical probe

$$
p_{i,k,M}(q)=\widehat\ell_{i,d}(B^{2k}Ev_{a,q,d}).
$$

按同一 universal crosswalk、交织与线性合成，严格有

$$
p_{i,k,M}(q)=\sum_{r=1}^{M-1}c_q(r)K_{i,k}(r/M),
$$

$$
\boxed{p_{i,k,M}(q)=\frac{M}{2s_M}
\sum_{n\ge1}\kappa_{i,k,n}
\sum_{a\in I_M}q_a
\{1_{n\equiv a\ (M)}-1_{n\equiv-a\ (M)}\},}
\quad s_M=\sin(2\pi/M).
\tag{16}
$$

全部 alias 保留。若能认证 (14) 的 $\mathcal P_i\ne0$，且某个方向的首活跃频率 $a_*$ 恰为 $k+a_i<M/2$、$k\ge s-1$、$\mathcal P_i(k)\ne0$，则 (15) 给该 probe 的整个频率支撑不超过 $a_*$。在 (16) 中较小频率的 $q_a$ 为零，较大频率超出支撑，且没有 alias。于是

$$
p_{i,k,M}(q)=\frac{iM}{s_M}\mathcal P_i(k)q_{a_*}\ne0.
\tag{17}
$$

这是条件性的首活跃三角检测；没有覆盖小 $a_*$、异常 $k$ 或未认证的顶边数据。它允许词依赖原方向，因而没有与固定有限探针盲区定理冲突。

另一方面，$B^{2k}E$ 是两个群词的线性组合，**不是单一 continuation word**。对原 Taylor 初始态 $Bv_a=v_a$，可比较单一群词

$$
g_k=B^{2k}T,
\qquad \widehat\ell_i(g_kv_a)
=\widehat\ell_i(v_a)-2p_{i,k,M}(q).
\tag{18}
$$

该词长度为 $2|k|+1$。在原关系假设 $\Xi(q)=0$ 下，直接 B-saddle 行初始为零；若对应 $p_{B,k,M}\ne0$，(18) 说明这一次换叶**重新产生** B 坏点，而不是已经得到好叶或矛盾。

若使用共轭反射 $T_k=B^{2k}TB^{-2k}$，则 $E_k=(I-T_k)/2$ 在原初态上给 $E_kv_a=B^{2k}Ev_a$。它仍杀掉整个 source-free 齐次模块。实际 B-saddle commutator

$$
\mathfrak K_{B,k}=T_kT_BT_kT_B^{-1}
=I-2h_B\widehat\ell_BE_k
$$

满足

$$
\widehat\ell_B(\mathfrak K_{B,k}^nv_a)=\widehat\ell_B(v_a),\qquad
\widehat\ell_i(\mathfrak K_{B,k}^nv_a)
=\widehat\ell_i(v_a)-2nA_{iB}p_{B,k,M}(q).
\tag{19}
$$

词长上界为 $|n|(8|k|+4)$。同时消去另外两行仍要求**同一个整数** $n$ 满足两条完整相容式；探针非零不支付这项整数条件。单一共用叶、全部嵌入、原 Taylor 数域、换叶后的真实分母与 CDT 能量仍须另证。

## 8. 结论边界与下一项实际验收

本稿的候选新成果是 (9)–(15)：由实际完整原点谱给随绕行次数的固定有限差分关系，推出 Fourier 支撑的斜率一上界，并把首活跃三角检测化为有限 seed 的明确顶边多项式非零条件。

以下仍未得到：实际 $N_*$、任意 seed 的完整 Fourier 系数、$\mathcal P_i\ne0$、直接原周期行 $\widehat\ell_B(v_a)\ne0$、合法整数消去词或完整负预算。所有这些探针仍含 $E$，故没有越过 [全词齐次盲区](../../structural-period/target-observability-20261003/ACTUAL_PERIOD_ROW_AND_SOURCE_BLINDNESS_ZH.md) §§3–4。

另有[完整返回的原点差分重构定理](../source-origin-repair-20261013/PROOF_READABLE_ZH.md)：对固定原 $M,q,d$ 的 $f=\operatorname{restore}(Ev_a)$，任何 $R\in\mathbb C(z)[\partial_z]$ 若使 $Rf$ 原点单值，必有 $Rf=0$。因此本稿的绕行探针不能再通过非零有理微分原点修复接成算术 Taylor 芽；群词构造与原规范 $a_q$ 上的不同操作仍须分别研究。

可执行的下一验收应先在上述同一865维（或经等价缩减且保核的实际 realization）中核对原点 residue 的谱因子、原 scalar 输出及 (9)，再对少量实际 seed 连接系数作完整严格认证，尝试证明某个 $\mathcal P_i$ 非零。不得用有限模数样本或未认证小数替代这一连接输入。

## 9. 本稿写入时的有限精确核验

在 Python 3.12 与 SymPy 中独立约分确认实际 indicial 因子：

$$
Q_2(v-1)=v^{12}(v-1)^2(v+1)^5(4v+3)(4v+5)/16,
$$

$$
q_s(v-1)=v^{12}(v+1)^4
(2v-\xi)(2v+\xi)(2v-\xi-1)(2v+\xi-1).
$$

2026-10-15 建立、2026-10-18 扩充复核的[持久验证程序](verify_structure.py)通过47项精确检查：直接验证 source 与 moment 的 indicial 因式；以仿射指数模整数聚合完整 Euler 因子及分层重数，得到 $(128,5,6,6)$；核对145阶 (9)–(11) 的倒序多项式；对 $m=0,\ldots,12$ 检查逆级数的支撑和 $[w^{\pm m}]h_m=\binom{m+5}{5}$。同一程序另核对原点修复稿所用 raw source 渐近式的前八阶次数和最高系数，并只读已有188维完整连接，精确核验其 $1/16$ 残基平方恒等式、四个非零行及秩4子块。新增检查从实际导出读取原点／无穷远指标和 Euler 指数，核对[显式有限零判据](../source-origin-repair-20261013/PROOF_READABLE_ZH.md#63-实际-188-维输入候选消去子的显式有限零判据)中的常数上界，并通过四步有理递推生成四个局部 Frobenius 种子的前27项状态，保留实际标量恢复的 $-81$ 因子。局部输入不替代全局连接数据，有限检查不替代 §6.2–6.3 的推导，也未判定 $L_{16}\varphi_B$。程序记录自身和来源哈希，拒绝覆盖已有输出证据。

```powershell
py -3.12 -B research/routes/source-probe-growth-20261013/verify_structure.py
```

可用 `--output 新文件路径` 保存完整检查清单；[现存43项冻结证据](structure_checks_20261018.json)记录环境和来源。另一个代理以有理泛型参数逐根分组及精确卷积作了本会话交叉检查，这不称为外部独立数学审稿。一般 $k$ 的身份由 §§4–6 证明承担；程序没有构造完整865维矩阵、评价探针的全局连接 seed、证明实际 $\mathcal P_i$ 非零或建立主猜想所需算术预算。
