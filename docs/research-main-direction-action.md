# 主猜想的数学推进接口

整理：2026-10-03；材料基线 `e7ed256`（2026-10-03）。目标与连续证明见 [MAIN](../proof/MAIN.md)，统一进度见[方法总览](../research/methods-overview.md)。本页把已有结论作为输入，明确新贡献需要输出什么；参数仅用于固定目标数族和辅助构造。

## 共同输入与验收规则

固定任意偶分母 $M=2h$、对应数域 $K$ 和不随逼近阶数变化的 $0\ne q\in\mathbb Z^{I_M}$，记 $Q=\|q\|_1$。仅在指定实嵌入中反设 $\xi_q=0$。一般完成结论须覆盖全部固定对象；范围较窄的新引理须写清导子、参数及模块条件，并另给补齐一般情形的论证。常数与无限子列可以依赖 $M,q$。Euler 的具体输入依其原 level 和归一化定义，不由本页的偶分母约化自动取得其额外假设。

输出必须同时固定一个全局有限代数数、系数域、选择规则、非零性、所有嵌入界和真实完整分母理想。原构造的误差与新构造的分母不得交叉使用。无条件公共范数成本、关系带来的差额及归一化新成本均应明确计入。

<a id="actual-row-content"></a>

## 原 Rodrigues：选带约消与稀疏获胜子列

**输入。** 固定 MAIN 的原完整 $b_m(q)$、原域、原方向与原误差证书。每阶分母算法、指定素数幂局部等式、前三个素数带的范围明确平均界继续有效。[实际初值与高度](../research/structural-period/actual-seed-height-20261003/README.md)、[共同整数耦合](../research/structural-period/diagonal-prime-coupling-20261003/README.md)及[Newton 非零性](../research/structural-period/seed-newton-nonvanishing-20261003/README.md)已补齐固定原初值的主连接与最终非零输入，不再要求重证这一项。

**需要输出。** 对原共同整数在指定移动素数带内证明选择性 radical／算术导数 gcd 估计，明确它如何改善原完整分子的真实模平方约消；再联合其余素数层、[归一化分子](../research/structural-period/normalizer-cancellation-20261003/README.md)、小素数及全部嵌入，在每个可能关系方向的同一子列取得下文原 Rodrigues 净量。整个整数的高度上界收费过宽，不能直接当作足够小的带内费用。

**子列限制。** [首活跃带定理](../research/structural-period/third-prime-band-20261003/FIRST_ACTIVE_BAND_DENSITY_OBSTRUCTION_ZH.md)对固定偶数 $M\ge10$ 已证 $\#\{m\le X:\mathcal N_m(q)<1\}=O_{M,q}(X^{3/4})$。一般完成命题仍须覆盖全部固定对象；该范围的原获胜子列必须稀疏，尚未被排除。[同对归一化不变量](../research/structural-period/normalization-invariant-20261003/README.md)只限制搬运原嵌入界的同一系数对：准确计入共同理想后，同乘标量不改善预算。非比例新行、新族或更强余项必须重新证明完整证书。

新有理增广 Padé、[跨阶转移](../research/structural-period/affine-transfer/AFFINE_N_TRANSFER_AND_RECESSIVE_TEST_ZH.md)和[RH 接口](../research/structural-period/rh-interface/STAR_RH_NORMALITY_INDEPENDENT_REVIEW_ZH.md)继续是不同构造；实际衰减子空间、连接泛函及各自范数门槛尚未闭合。

<a id="transport-interface"></a>

## 全局 source transport：原配对、整数 word 与 CDT 全费用

**输入。** 使用[实际完整 source 系统](../research/structural-period/global-transport-20261002/README.md)的原 $q$、允许参数 $d$、全部齐次与 source 坐标及匹配路径。value／derivative source、逆 Euler 状态与三个 saddle 处 ordinary 已证；一个齐次配对非零也已认证。两项输入不等于实际 source 配对 $c_i(q)$ 非零。

**需要输出。** 从原规范初值计算或严格控制 $c_i(q)$；给出同一全局整数 word 下所有 saddle 系数与周期行，证明所需同时消去只使用原指定关系。然后核每个嵌入的同一可用叶、原 normalization 的全部系数域和分母 profile，逐项满足所引用 pullback／CDT 定理及负预算。原允许 $d$ 保持固定，解析匹配不允许免费以参考数值参数代替其算术费用。

**保留边界。** [source orbit](../research/structural-period/source-orbit-20261003/README.md)不计算 $c_B$；局部 injectivity 不保证实际 saddle 配对；[全字词与有限探针盲区](../research/structural-period/target-observability-20261003/README.md)有不同量词。若越过某项限制，应说明改变了哪项观测或使用了什么原规范算术信息，不能假设新增周期关系。两奇素数的 rectangular 输入还须补齐 corrected distribution coupling。

## 保留的 dense、Euler 与 Brown 接口

以下三条分别针对新辅助构造。原 Rodrigues 的命题不变；不同构造的余项与算术成本不可交叉配对。可用输入和审读范围在[当前证明地图](../research/structural-period/ACTIVE_PROOF_MAP_ZH.md)，本节只维护需要交付的命题。

<a id="dense-interface"></a>

### Dense：同一原方向的周期分离与实际成本

**输入。** [完整五状态](../research/structural-period/BISECTOR_DENSE_FIVE_STATE_TRANSFER_ZH.md)、[基本解矩阵](../research/structural-period/BISECTOR_DENSE_FULL_FUNDAMENTAL_CONTENT_ZH.md)和[原方向 Frobenius 层](../research/structural-period/BISECTOR_DENSE_FROBENIUS_REMAINDER_ZH.md)。逐个本原角的完整状态满足 $E_{N,s}=W_{N,s}\Xi+D_{N,s}$，这里的 $\Xi$ 及投影依原稿定义。

**需要输出。** 固定原有理方向，给出全局代数行的选择规则，使实际周期系数为一；合成后的代数辅助数记为 $b_N(q)$。在同一子列证明其关系假设下非零，并对每个嵌入给可核对的上界 $B_{\sigma,N}$，其中指定嵌入的界趋零。最终验收为

$$
N\mathfrak d_K(b_N(q))\prod_{\sigma:K\hookrightarrow\mathbb R}B_{\sigma,N}\longrightarrow0.
$$

**必须计入。** 分离行的全域高度、所有移动系数极点、小素数／分歧处和完整 harmonic、polynomial tails。若改变数域，应改为新域的全部嵌入与理想，不能继续使用上式的旧成本。

**已知边界。** 对固定基阶 $n$ 的窗口 $N/(n+1/5)<p\le N/n$，在原稿全部条件及固定坏素数排除后，局部整且保周期的行保留原方向的赋值 $-2$。利用非整行相消时，须把其新极点和所有嵌入重新算入。基本解矩阵的逆、二阶 minors 的单位理想及全素数粗界均未完成上述输出。

角平分线 Hankel／Beta／径向 Rodrigues 仍是其他可选对象，使用时须重新固定完整和及本族界；[高重数候选](../research/structural-period/BISECTOR_HIGHER_MULTIPLICITY_FEASIBILITY_ZH.md)还需补全轮廓、主导鞍点及 signed 非相消，才能作为实际解析输入。

<a id="euler-interface"></a>

### Euler：实际闭路、完整周期行与全地方账本

**输入。** 原单一关系 $\eta_c=0$、原函数及实际归一化系数域；相应范围的[奇 level 完整原点判据](../research/structural-period/EULER_ODD_LEVEL_COMPLETE_ORIGIN_ROW_CRITERION_ZH.md)、[偶二幂完整判据](../research/structural-period/EULER_EVEN_DYADIC_COMPLETE_ORIGIN_ROW_CRITERION_ZH.md)和[gauge 后的剩余周期行](../research/structural-period/EULER_TARGET_GAUGE_SINGLE_REMAINING_PERIOD_ROW_ZH.md)。既有排除定理仅用于其输入与词型范围。

**需要输出。** 明确实际 word、Euler 参数和 neutral 修正；计算全部有理残差行及最后 transported 周期行，证明只由原单一关系即可通过完整原点条件。形式使用该关系时须核常数为零、周期系数属于原关系的允许张成；若采用其他实际数值相消，必须另证，不能假设新的关系。

继而给出真正独立的行、每行完整分母 profile、实际可用曲面与能量估计，并逐项满足所引用 holonomy／CDT 定理的假设和负预算。仅找到新 cusp 或容量增加不能验收。

**字段门槛。** 对有理参数使用[真实字段修复条件](../research/structural-period/EULER_NONCOMPLEMENTARY_PARAMETER_FIELD_REPAIR_GATE_ZH.md)。$K$ 必须包含原 normalization 的实际数组，不能以去掉代数 scalar 后的较小 Taylor 域替代。非实交域或扩域仅是可能逃离现有限制的必要门槛；仍须支付新增次数、所有嵌入、坏素数及解析域费用。

<a id="brown-interface"></a>

### Brown：同一双线性矩阵的共同模预算

**输入。** [双变量双线性矩阵](../research/structural-period/BROWN_BIVARIATE_BILINEAR_HILBERT_BLOCK_ZH.md)中的固定原方向、$F=\Phi_M$、$MK_0<D$、$k=2K_0+1$、原整数补空间和全部矩阵块；[共同模](../research/structural-period/BROWN_BIVARIATE_COMBINED_MODULE_FROBENIUS_ZH.md)精确固定

$$
Z=VC^{-1},\qquad S=A_E-ZU_q,\qquad
\Lambda_0=\mathcal O_K^k+Z\mathcal O_K^{D^2},\qquad
\Lambda=\Lambda_0+S\mathcal O_K^k.
$$

**需要输出。** 给出固定阶 $D$ 下该实际共同模在所有素理想的成本及对应全局归一化，推导同一个非零代数行列式 $b_D(q)$ 的真实分母界。再与该矩阵自己的全嵌入估计合账，证明

$$
N\mathfrak d_K(b_D(q))\,|N_{K/\mathbb Q}b_D(q)|<1
$$

在每个假定关系方向的某个已保证非零的阶成立，或沿同一子列趋零。使用显示分母证书时须注明只是上界；若采用比值，还要支付共同理想和归一化新素数。

**解析输入。** 此双线性族的实际余项满足其原稿中的 $\|S_G\|=O(1/D)$ 及合法参数范围的 determinant 界。另一 M-step 族的二次 Schur 常数不自动属于这个矩阵。使用另一族应同时重建其真实分母和范数对象。

**局部输入。** 对角 $D=p$ 的 resolvent 非零只排除固定有限的主项坏素数。近素数 $D=p+e$ 的递归还要求两个实际 moving minors 为单位；须在同一 $D$ 下控制这些条件失败的素数及其余层。look-ahead 改变 $e$，不能直接用于原阶全素数总和；一元 minor 结论也不能移植到二维。整数坐标、Hilbert 逆整性、实正性及无权 Smith 都不能替代实际 $\Lambda$ 的计算。

## 原 Rodrigues 完整和

**输入。** [MAIN](../proof/MAIN.md) 固定的 $b_m(q)$、显式有理 $\Delta_{M,m}$、全部嵌入界和关系假设下最终非零性。

**需要输出。** 对每个固定可能关系方向，在同一严格递增子列上证明

$$
N\mathfrak d(b_m(q))\,Q^r\Delta_{M,m}
(M/2+\Delta_{M,m})^{r-1}\longrightarrow0.
$$

这就是 [BLOCKER 的命题 B](../proof/BLOCKER.md)。新增 `rodrigues_local(C,q,m,p)` 已用完整分子与多层 Smith 精确恢复 $v_pN\mathfrak d(b_m)$，包括归一化重叠。全局支持为所有 $p\le4hm+r$ 及所有 $p\mid A_m$。具体输入和局部公式见 [Rodrigues 算术](../research/routes/rodrigues-arithmetic.md)。缺的是这些精确局部成本随阶数增长的统一总量估计；此有限算法尚未成为有界状态自动机。

### 素数幂子列的具体剩余接口

最新[局部定理](../research/routes/rodrigues-arithmetic.md)允许固定一个避开明确有限坏集的奇素数 $p>4h+r$。对 $m_s=p^s$，已有 $v_pN\mathfrak d(b_{m_s})=2rs$。设 $e_\ell(m)=v_\ell N\mathfrak d(b_m)$，真正需要的其余成本为

$$
H_{\ne p}(m_s)=\sum_{\substack{\ell\ \mathrm{prime}\\\ell\ne p}}e_\ell(m_s)\log\ell.
$$

在每个固定可能关系方向下，证明同一轨道（或其无限子列）上的完整验收量趋零。一个可核对的充分输入是存在 $\varepsilon>0$，使充分大子列阶数满足

$$
H_{\ne p}(m_s)\le(\log4096-\varepsilon)m_s.
$$

因为该 $p$ 的成本只有 $2r\log m_s$，R8 的误差上界即给净量趋零。此估计仍未证明；必须覆盖全部其他素数、归一化支持和同一固定方向，不能把不同素数各自的轨道合并计账。

`stable_jet(C,q,k,p,alpha)` 对 $p>4hk+r$ 返回所有 $s\ge\alpha$ 共用的扭转完整分子剩余类；`leading_coefficient(C,q,k)` 返回截断不含 $+r$ 的 $C_k^{(0)}$；`first_tail_lift(k,p,J)` 返回实际尾和模 $p^2$ 的完整修正。实现见 [lift.py](../experiments/results/2026-09-30-prime-power-lift/prime_power_lift/lift.py)。增长精度信息已建立，全部其余有限处预算尚未建立。

### 闭合验收与不成立的一般桥接

[闭合核查](../experiments/results/2026-09-30-closure-review/CLOSURE_REVIEW_ZH.md)的代数反例说明：全嵌入指数逼近、每阶非零、Galois 矩阵可逆和全部固定精度联合自动性不能直接验收。新贡献须证明实际权重在变动素数和变动精度下的定量成本。

若不用趋零子列，也可对每个固定假定关系证明存在某阶满足 $b_m(q)\ne0$ 且严格 $\mathcal N_m(q)<1$。这仍是覆盖全部固定对象的证明任务，不能由有限方向扫描替代。原 BLOCKER 的量词和净量定义保持原式。

## 全局归一化 Hankel

**输入。** [Hankel 路线](../research/routes/combined-tail-hankel.md)中固定的非零子式 $\gamma_B$、全局正有理缩放 $\alpha_B$、$\delta_B=\alpha_B\gamma_B$，以及同一子式的有理界 $\mathscr A_B,\mathscr C_B$。已有非零选择、边框列恒等式、单列分母整性和原始矩阵的完整两层 Smith 上界。

**需要输出。** 在每个固定可能关系方向的同一无限子列上证明

$$
\widetilde W_B-G_B\longrightarrow-\infty,
$$

$$
\widetilde W_B=
\log N\mathfrak d(\delta_B)+r\log\alpha_B+r\log\mathscr C_B,\qquad
G_B=\log\left(1+\frac{(1-1/B)^{B-1}}{256}12^{5B}\right).
$$

或者给可对所有固定关系方向验收的一阶负值。一个便于比较的充分估计为
$\widetilde W_B\le(\log248832-\varepsilon)B$，其中 $\varepsilon>0$ 可依赖固定对象。

**须保留的成本。** $\alpha_B$ 的高度、完整分母、小素数与分歧素数。仅估计 $N\mathfrak d(\delta_B)$ 或逐素数改选不同子式不能满足这个接口。

## 显式合流矩与圆分组合矩

**输入。** [Mellin 路线](../research/routes/mellin-constructions.md)固定的本原整数多项式 $\widetilde P_n$、有限代数数 $\beta_n(q)$、误差 $E_n(q)$、全部有限处上界和最终统一非零性。

**需要输出。** 在同一子列证明真实净量

$$
N\mathfrak d(\beta_n(q))E_n(q)(MQ+E_n(q))^{r-1}\longrightarrow0.
$$

**已失败的输入组合。** 用整段 LCM 替代真实分母，再乘区间一致范数误差；其全阶正增长下限已经证明，并覆盖代数系数、系数理想约消与最优一致逼近。新贡献须提供完整求和后的额外理想约消、更强积分余项，或显式更换对象并建立全部新输入。

圆分余式条件提供另一构造入口：对所选多项式 $p$ 的 Mellin 变换 $F$，要求每个层 $k$ 上
$\Phi_M(X)\mid\sum_vF'(k+v/h)(X^v-X^{M-v})$。需要同时给可控整数高度、边界非零及完整净收益；只有条件数压缩不能验收。

## 二维 Mellin 的周期无关块归一化

**输入。** 固定正则化域 $L$、$d_L=[L:\mathbb Q]$、滤波参数规则 $m=m_n$、有限矩阵主行列式 $\Gamma_{n,m}$ 和无条件非零周期无关块行列式 $\Delta_{n,m}$。原稿提供关系下 $\Gamma\ne0$ 及全嵌入有理界 $\mathcal B_{n,m},\mathcal C_{n,m}$。完整定义见 [Mellin 路线](../research/routes/mellin-constructions.md)。

**需要输出。** 对同一个归一化代数数和同一子列证明

$$
\frac{N\mathfrak d_L(\Gamma_{n,m}/\Delta_{n,m})}{|N_{L/\mathbb Q}\Delta_{n,m}|}
\mathcal B_{n,m}\mathcal C_{n,m}^{d_L-1}\longrightarrow0.
$$

等价地，令

$$
W_{n,m}=\log\frac{N\mathfrak d_L(\Gamma/\Delta)}{|N\Delta|}
+d_L\log\mathcal C_{n,m},\qquad
G_{n,m}=\log(\mathcal C_{n,m}/\mathcal B_{n,m}),
$$

需要 $W_{n,m}-G_{n,m}\to-\infty$。共同三次衰减已包含在无条件成本中；固定 $m=O(n)$ 时显式差额仅为二次尺度。

**现有成本计算。** 对共同分式理想 $I=\Gamma\mathcal O_L+\Delta\mathcal O_L$，有精确恒等式
$N\mathfrak d_L(\Gamma/\Delta)/|N\Delta|=1/NI$。清分母后可用横拼整基乘法矩阵的 HNF 指数直接求值。它保留全部归一化成本，不能用有理范数 gcd 代替。

### 原数域 Bézout 新族的专用输入

新增 [Bézout 构造](../research/routes/mellin-constructions.md)固定 $K$ 中的 $R/D,Z,\lambda$，其中 $Z\equiv\lambda\pmod D$ 且 $ZG_q$ 在所有实嵌入为正。滤波后仍只保留原周期 $\lambda36^m\xi_q$。新矩阵、$\Gamma,\Delta$ 和 $\mathcal B,\mathcal C$ 全部使用该族自己的定义，直接验收

$$
\frac{\mathcal B\mathcal C^{r-1}}{N(\Gamma\mathcal O_K+\Delta\mathcal O_K)}\longrightarrow0.
$$

同一局部清分母规模 $p^\ell$ 下，内部 $n^2$ 阶块的有理整基 Smith 赋值最小 $r\max(0,n^2-2n-1)$ 项之和 $L_p$ 已给成本上界 $v_p(1/NI)\le r\ell(n+1)^2-L_p$。首极点层有一维 Hankel 分解，较高层须保留完整 Schur 耦合。

**需要的新估计。** 内部较小 Smith 因子的全阶分布，联合全部小素数、分歧素数及移动素数求和；同时支付 $Z,\lambda$ 的嵌入高度。共同衰减、内部行列式总赋值或有限正保留量都不能独立验收。

<a id="mellin-schur-interface"></a>

### 固定 m=0 的原域 Mellin 商：强 Schur 率与 scalar 分母门槛

**同一对象。** 固定上述 Bézout 正则化的 $K,M,q,Z,\lambda,Z_*$，取 $m=0$、$b_n=\Gamma_{n,0}/\Delta_{n,0}$。设 $s=2n+1$，定义

$$
C_n=\left(\frac1{1+M(i+j)}\right)_{0\le i,j\le n},\quad H_n=C_n\otimes C_n,
\quad U_{(i,j),a}=1_{i-j=a},\quad T_n=U^tH_n^{-1}U,
$$

其中 $-n\le a\le n$，$T_n$ 是 $s$ 阶有理正定矩阵。令 $A=Z_*M^3Q/64$、$c_0=\lambda hQ$；[同对象 Schur 定理](../research/structural-period/bezout-mellin-schur-20261003/SCHUR_QUOTIENT_CERTIFICATE_ZH.md)给完全有理证书

$$
B_s=\frac{A^s}{\det T_n},\qquad
C_s=\frac{\det(AI_s+c_0T_n)}{\det T_n},\qquad
\mathcal Q_n=N\mathfrak d_K(b_n)B_sC_s^{r-1}.
$$

指定关系下 $b_n>0$ 且 $|b_n|\le B_s$；其余实嵌入满足 $|\sigma b_n|\le C_s$，不设其周期为零。[强率适用性核对](../research/structural-period/bezout-mellin-schur-20261003/PRIOR_SCHUR_RATE_COMPARISON_ZH.md)已把既有 M-step 结果接到实际 Bézout 权和参考权 $\rho=1$：

$$
C_*=4\log2+\frac{16G_{\rm Cat}}\pi\approx7.4375631867,\qquad
\log B_s=-C_*n^2+o(n^2),\qquad \log C_s=O_{M,q}(n).
$$

**需要输出。** 对每个固定可能关系方向，证明同一无界子列的真实 $\mathcal Q_{n_j}\to0$。一个足够而尚未证明的算术输入是存在 $\varepsilon>0$ 使

$$
\log N\mathfrak d_K(b_{n_j})\le(C_*-\varepsilon)n_j^2.
$$

这条门槛只属于该 $m=0$ 商。一般 $m$、旧扩域族及 Brown 双线性共同模仍使用各自证书。

**必须计入。** 精确式 $N\mathfrak d_K(\Gamma/\Delta)=|N\Delta|/N(\Gamma,\Delta)$ 中，$\Delta$ 分子的全部新素数，包括显示 cutoff 外素数；共同分式理想须逐素理想处理，不能用有理范数 gcd 代替。[上半带](../research/structural-period/mellin-upper-half-recursion-20261003/README.md)的真实式为

$$
v_{\mathfrak P}(b_n)=-2L+v_{\mathfrak P}\det E_A-v_{\mathfrak P}\det E_D.
$$

两整余块模素数返回同构造较小阶；只有较小实际 $\Gamma$ 为单位才保证分母指数至少 $2L$，其余素数、异常余块、高层和零类都保留。[实际平方压缩满秩](../research/structural-period/mellin-compression-boundary-20261003/README.md)不提供费用上界，也不排除低位移秩或真实约消。新贡献直接估计上述完整 scalar 分母，不移植另一 cofactor module 的费用。

### 可直接调用的有限算法

实现与完整证明来源为 [algorithms.py](../experiments/results/2026-09-30-arithmetic-integration/algorithms.py)及[原报告](../experiments/results/2026-09-30-arithmetic-integration/REPORT_ZH.md)。$C$ 为提供真正整基的实圆分域对象。

| 函数 | 输入 | 精确输出及边界 |
|---|---|---|
| `bezout_regularizer(C,q)` | 固定域与非零整数方向 | 原域整系数正则化、周期同余及正性证书 |
| `make_mellin(C,q,n,m)` | 固定方向及辅助阶数 | 新矩阵、内部块和本族有理解析证书 |
| `joint_cost(C,gamma,delta)` | 同域两个非零代数数 | 共同分式理想成本 $1/NI$，覆盖所有有限处 |
| `smith_profile(A,p,precision)` | 整数矩阵、素数及精度 | 精度封顶的完整 Smith 赋值，零剩余类不是精确零 |
| `high_prime_blocks(C,cs,n,p)` | 整权重系数及合格首极点素数 | 首层 Hankel 块；不独立提升到更高层 |
| `retained_smith_lower(profile,r,t,s)` | 统一清分母后的内部正则表示 | 可保留的小因子下界，须计入清分母成本 |
| `rodrigues_local(C,q,m,p)` | 原完整和的固定方向、阶数和素数 | 真实局部分母范数指数；无限预算仍待证 |

## 整基联合投影

**输入。** [联合投影路线](../research/routes/cutoff-projection.md)的固定 Gram、独立分母 $D_m$、格点选择规则、距离 $\rho_m$ 与辅助逼近 $\widetilde b_m(q)$，令
$g_m(q)=N(D_m\mathcal O_K+D_m\widetilde b_m(q)\mathcal O_K)$。

**需要输出。** 在已有解析误差可忽略的同一子列证明
$D_m^{r-1}\rho_m/g_m(q)\to0$，并核对实际分母理想。单独的有界投影距离或充分大阶非零性尚不够。

## 贡献的保存与状态更新

新全阶引理给出假设、证明及与上面对象的精确关系；有限计算给出代码、参数、环境和冻结证书。外部定理标明版本与核对范围。若改变构造，应提交完整替换链，由有理约化到整数矛盾全部接通，再同步更新唯一主证明和缺口。当前接口全都保留未完成状态，有限复算不升级它们。

固定有限种子 Laurent 与自然镜像接法的具体无限阶限制见 [Mellin 路线](../research/routes/mellin-constructions.md)。需要重新使用时，先指出被排除的假设怎样改变。
