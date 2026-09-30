# 主猜想的数学推进接口

更新：2026-09-30。目标与连续证明见 [MAIN](../proof/MAIN.md)，统一进度见[方法总览](../research/methods-overview.md)。本页把已有结论作为输入，明确新贡献需要输出什么；参数仅用于固定目标数族和辅助构造。

## 共同输入与验收规则

固定任意偶分母 $M=2h$、对应数域 $K$ 和不随逼近阶数变化的 $0\ne q\in\mathbb Z^{I_M}$，记 $Q=\|q\|_1$。仅在指定实嵌入中反设 $\xi_q=0$。每个接口需覆盖全部这样的固定对象；常数与无限子列可以依赖 $M,q$。

输出必须同时固定一个全局有限代数数、系数域、选择规则、非零性、所有嵌入界和真实完整分母理想。原构造的误差与新构造的分母不得交叉使用。无条件公共范数成本、关系带来的差额及归一化新成本均应明确计入。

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
