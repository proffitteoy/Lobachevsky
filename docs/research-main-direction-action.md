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

这就是 [BLOCKER 的命题 B](../proof/BLOCKER.md)。有限 Smith 公式已有；缺的是完整求和的无限阶算术估计。归一化因子的自动机可作为工具输入，但还需完整分子与素数幂相消，并统一计入所有移动素数处的成本。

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

**可直接提供的新输入。** 周期无关多项式块的全阶整因子公式；归一化新素数的完整控制；合法 Cauchy 张量展开中共同约消的无限阶估计。必须支付除以 $\Delta$ 带来的全部成本，有限改善因子不能外推。

## 整基联合投影

**输入。** [联合投影路线](../research/routes/cutoff-projection.md)的固定 Gram、独立分母 $D_m$、格点选择规则、距离 $\rho_m$ 与辅助逼近 $\widetilde b_m(q)$，令
$g_m(q)=N(D_m\mathcal O_K+D_m\widetilde b_m(q)\mathcal O_K)$。

**需要输出。** 在已有解析误差可忽略的同一子列证明
$D_m^{r-1}\rho_m/g_m(q)\to0$，并核对实际分母理想。单独的有界投影距离或充分大阶非零性尚不够。

## 贡献的保存与状态更新

新全阶引理给出假设、证明及与上面对象的精确关系；有限计算给出代码、参数、环境和冻结证书。外部定理标明版本与核对范围。若改变构造，应提交完整替换链，由有理约化到整数矛盾全部接通，再同步更新唯一主证明和缺口。当前接口全都保留未完成状态，有限复算不升级它们。

固定有限种子 Laurent 与自然镜像接法的具体无限阶限制见 [Mellin 路线](../research/routes/mellin-constructions.md)。需要重新使用时，先指出被排除的假设怎样改变。
