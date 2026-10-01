# 圆轮廓 Gram 优化与全参数容量夹逼独立审读

2026-10-01。审读对象为 `BROWN_CT_CIRCLE_EXACT_OPTIMIZATION_ZH.md`，SHA-256 为 `e18c223e75ff6ae008d1c3da9d97fcc9e56be154151ee54f43ba47f73a8b6acc`。本审不修改源稿。

**结论：全部显示数学命题通过。** 显式 H、对全部半径一致的 Sandwich、P_D 的正系数 Laurent 展开及唯一正代数最优点、全 κ 平衡 minor、Newton 上包络对偶和 §6 block Toeplitz 上界均成立。以下取整数 L≥2、D≥1、J≥0；所有渐近固定 L 且 J(D)/D→有限的 κ≥0。

概述中的“精确有限表示”须按正文公式理解为 **P_D 的精确有限优化及真实 Vandermonde 最优值的显式夹逼**。唯一 X_D 是 P_D 的最优点；目前没有证明有限 D 的 Vandermonde 最优半径唯一或等于 √X_D。Sandwich 证明的是二者 log 最优值相差 o(DN)。此外，上界 U 不是已证等号，完整 Newton 包络尚未求出。这些界限与以下通过结论同时成立。

## 1 显式 H 与 Laurent 支撑

记 n_j=J+j。t 部分的整数 Laurent 系数为

\[
[t^e]\,(1+t)^{Ln_j+i}t^{-2n_j}
=\binom{Ln_j+i}{e+2n_j}.
\]

在 |z|=1 上，(1+z)^{2n}z^{-n}=|1+z|^{2n} 为实值，因此两个 z 因子的内积等于

\[
\int_{S^1}|1+z|^{2(n_j+n_l)}\frac{dz}{2\pi iz}
=\binom{2(n_j+n_l)}{n_j+n_l}.
\]

t 的两个幂次只有相等时留下内积，平方范数为 ρ^{2e}=X^e。二者相乘正是源稿 (H)，没有缺少公共 shift J 或复共轭导致的指数变号。

所有 t 指数落在 [−2(J+D),(L−2)(J+D)+D]；所有 z 指数落在 [−(J+D),J+D]。故可以使用源稿的完整 rectangle，列数

\[
S_D=[L(J+D)+D+1][2(J+D)+1].
\]

这是一个可能包含零系数列的共同支撑包围框，足以进行后续全部有限维论证。

## 2 Sandwich 的上界以及对半径的一致性

对 rectangle 内指数 (e,n)，标准化 Laurent 单项式 ρ^{-e}t^e z^n 在圆参数上正交规范，且每个点模为 1。因此完整 S_D 维空间的评价核对角恒等于 S_D。

源稿 §3 的非零整数 minor 证明原 N 维函数空间确为 N 维，故 H 正定。把它正交规范化为 q_1,…,q_N，Bessel 给每个 torus 点 p

\[
\sum_{\alpha=1}^N|q_\alpha(p)|^2\leq S_D.
\]

对 N 个评价列应用 Hadamard 得 |det(q_α(p_β))|²≤S_D^N。变回原基时 determinant 平方乘 det H，所以 t_f²≤S_D^N det H。反向，质量为 1 的 Hermitian Andréief 给 t_f²≥N!det H。

两侧常数完全不依赖 ρ。取全部 X>0 的下确界，且使用第 3 节证明的 P_D 最小值存在，得到精确有限界

\[
\log\min_XP_D(X)+\log N!
\leq\log\inf_\rho t_f(K_{CT}(\rho))^2
\leq\log\min_XP_D(X)+N\log S_D.
\]

当 J=O(D) 时，S_D=O(D²)，两个误差均为 O(N log D)=o(DN)。这允许最优半径逃向 0 或 ∞，也允许任意给定的 ρ_D，不需要最优半径一致紧性。

本结论不等于有限 D 的两个目标函数有相同最优点；源稿 (OptCapacity) 中保留误差是必要的。

## 3 正 Laurent 展开与唯一代数驻点

令 C 为原函数在完整 Laurent rectangle 上的整数系数矩阵。Parseval 给 H=C diag(X^e)C*，有限 Cauchy–Binet 即得

\[
P_D(X)=\sum_{|I|=N}(\det C_I)^2 X^{E_I},\qquad E_I=\sum_{(e,n)\in I}e.
\]

汇总相同 E 后便是源稿 c_E∈Z_{≥0}；存在于 Laurent 支撑中的系数严格为正，未声称所有整数 E 都出现。

两组用于控制端点的 Pascal minor 均正确：

- h_j=0 时 b_j=2n_j、a_j=Ln_j，0≤b_j≤a_j，故每块 determinant 非零。总 t 指数 E_+=ND/2>0
- h_j=2n_j 时 b_j=0，各块 binom(a_j+i,k) 的 determinant 均为 1。总 t 指数 E_−=−N(2J+D/2)<0

这些是两项有正系数的指数，未必是实际 Laurent 支撑的两个极端，但已足以证明 P_D 在 X→0、∞ 时均趋∞。由于 D≥1，两种严格符号没有退化。

写 y=log X。用权重 p_E=c_Ee^{Ey}/P_D(e^y)，有

\[
\frac{d^2}{dy^2}\log P_D(e^y)
=\sum_Ep_E(E-\bar E)^2>0.
\]

因而 log P_D(e^y) 严格凸且两端趋∞，有唯一驻点和全局最小点。驻点满足 Σ_E E c_E X^E=0；清除负幂后为非零整数多项式方程。因此唯一 X_D>0 确为代数数，原半径 √X_D 亦为正代数数。这里认证的是 P_D 优化。

## 4 h_j=j 的全 κ 平衡 minor

所选列为 t^{k-j}z^{J+j}。不同 j 的 z 指数不同，块下三角结构与已审构造相同；同时

\[
\sum_{j,k=0}^D(k-j)=0.
\]

对角 Pascal 块具有 a=L(J+j)、b=2J+j、a−b=(L−2)(J+j)+j，三者均为非负整数。既有 falling-factorial determinant 公式直接给源稿 C_D^{alt}，它是正整数；无需此前的 J≥D/4 约束。

零 t 指数和使 (C_D^{alt})² 成为 P_D 的常数项 c_0 中的一项，所以 c_0≥(C_D^{alt})²，并且所有 X>0 都有 P_D(X)≥(C_D^{alt})²。结合 Sandwich 得 (Allκ)。

Stirling 渐近的四个阶乘参数满足逐项的线性守恒，故 D log D 项及线性项精确消去。对 0≤m≤CD，含 m=0 的误差可一致取 O(log(D+2))；合计 O(D²log D)=o(D³)。F(u)=u log u、F(0)=0 在共同紧区间上一致连续，二维 Riemann 和遂得源稿 (Calt)，包含 κ=0、j=0、k=0 的全部零边界。

置 b=2κ+y、c=(L−2)κ+(L−1)y，则 b+c=L(κ+y)。积分核等于

\[
\int_0^b\log\left(1+\frac c{x+u}\right)du.
\]

y>0 时 b,c 均严格正；x=0 的对数奇点可积。所以 C_alt(L,κ)>0，对所有 L≥2、κ≥0 成立。无需有限扫描。

由于下界对每个 ρ 一致，先取半径 inf 再取 D 的 liminf 合法。源稿最后保留的非圆 dual 基区别也正确：t^{j-k}z^{-(J+j)} 不是固定 h 的简单 tensor 基，不能自动复用非圆稿的畸变常数。

## 5 完整 Newton 包络与有限 LP 对偶

令 Q 为非零满阶 minor 的数量。对 a_I=2log|det C_I|，准确有

\[
P_D(e^y)=\sum_{\substack{I\\\det C_I\ne0}}\exp(a_I+E_Iy).
\]

因此 log-sum-exp 与最大项的差在 [0,log Q] 中，且 Q≤binom(S_D,N)。J=O(D) 时可直接用 log binom(S_D,N)≤S_D log 2=O(D²)，误差对 y 一致。取 min 保留同一误差，证明 (Hull)。

min_y max_I(a_I+E_Iy) 的 epigraph 线性规划为：最小化 T，约束 T≥a_I+E_Iy。其 dual 恰为源稿 (Balance)。已有正负 E 保证可行、有限及强对偶；dual 的可行集是概率单纯形与 Σw_IE_I=0 的截面，紧致且存在极点最优解。

两个独立等式意味着极点最优解可取至多两个非零权重。因此最优值或者来自一个 E_I=0 的 minor，或者来自一对跨越零的指数 E_I<0<E_J，其值为

\[
\frac{E_Ja_I-E_Ia_J}{E_J-E_I}.
\]

这里的一对指数须在完整 minor 数据中优化，不是只使用证明端点强制性的 E_±。它对应上凸包在 E=0 处的最大高度。将其称为零斜率优化时，不应误读成“只需读取 X 的常数项”或“已选平衡 minor 达到完整上包络”。

每个 det C_I 的内部整数消去已经真实保留；本推导没有把它替换为各 entry 的最大乘积，也未求出这些 a_I 的全参数 D³ 分布。

## 6 Block Toeplitz 的精确 determinant

在 ρ=1、固定 j 时，z 部分的内积因子为 binom(4n_j,2n_j)。t^{-2n_j} 模为 1，可从共同径向权中消去；余下权为 |1+t|^{2Ln_j}。因此 H 的第 j 个主对角 block 确为源稿所示径向 Gram 乘该标量。

从 R^i=(1+t)^i 换到 t^i 的变换是三角矩阵，所有对角元为 1，故 Gram determinant 不变。置 a=Ln_j 后，其 Toeplitz 元素是

\[
\int t^{i-k}|1+t|^{2a}\frac{dt}{2\pi it}
=\binom{2a}{a+k-i}=\binom{2a}{a+i-k}.
\]

为直接认证 determinant，取 P_{ik}=binom(2a+i,a+k)。逐行有限差分的单位下三角变换给

\[
\sum_{i=0}^r(-1)^{r-i}\binom riP_{ik}
=\binom{2a}{a+k-r}.
\]

这是上述 Toeplitz 矩阵的转置（且在此实对称情形也相等），变换 determinant 为 1。对 P 使用已审 Pascal 公式的参数 A=2a、B=a，即得

\[
\det T_a=\prod_{k=0}^D\frac{k!(2a+k)!}{(a+k)!^2}.
\]

a=0 时两侧均为 1，所以 J=j=0 的边界无例外。乘回 z 标量的 n=D+1 次方，正是源稿 (Block)，不需调用 Selberg 积分。

## 7 Fischer 上界与 D³ 系数

H 正定，反复用 Schur complement 即得 Fischer 不等式 det H≤∏_j det H_{jj}。因此

\[
\min_XP_D(X)\leq P_D(1)\leq
\prod_{j=0}^D\left[\binom{4n_j}{2n_j}^{D+1}
\prod_{k=0}^D\frac{k!(2Ln_j+k)!}{(Ln_j+k)!^2}\right].
\]

对第一个因子，一致估计 log binom(4n,2n)=4n log2+O(log(n+2)) 及 Σ_jn_j=(D+1)(J+D/2) 给

\[
\frac{D+1}{DN}\sum_j\log\binom{4n_j}{2n_j}
\longrightarrow4(\kappa+1/2)\log2.
\]

其余阶乘用第 4 节相同的均匀 Stirling 和连续 Riemann 和，极限为

\[
\int_0^1\int_0^1\bigl[F(2L(\kappa+y)+x)+F(x)-2F(L(\kappa+y)+x)\bigr]dxdy.
\]

所以源稿 U(L,κ) 的两个部分及归一化都正确。通过全半径 Sandwich 转换后，最终 D³ 夹逼准确为

\[
2C_{alt}(L,\kappa)
\leq\liminf_D\frac{2\log\inf_\rho t_{CT}}{DN}
\leq\limsup_D\frac{2\log\inf_\rho t_{CT}}{DN}
\leq U(L,\kappa).
\]

此处至少有两个真实的不等式来源：选择 X=1 未必优化，以及删除跨 j 相关性的 Fischer 比较。任一都可能在 D³ 尺度严格。因此不得将 (Upper) 写成等式，也不能据此断言 C_alt 是精确容量常数。

## 8 审定范围

本审认证了原 CT module 的统一半径估计、P_D 的精确有限代数优化、全 κ 严格正下界和保留 block 内径向相关性的显式 D³ 上界。完整 Plücker Newton 包络或跨 block 条件 Gram 的领先渐近仍未求出。

以上均没有给出指定主嵌入的真实有权容量，没有计算 A/B 的最大 coefficient 格或更强 determinant content，也没有证明全 norm 净量为负或非负。有限 P_D 最优点的代数性不能替代这些缺口。

## 9 审定终版读回与冻结

2026-10-01。终版源 SHA-256 为 `055cf88e6c017023fc409d02d0df97f4ad58f82c906b95a0bd8e772677deeb0b`。将首段通过状态及链接逆替换为初审状态，并删除 §2 末新增的“未证明有限D的Vandermonde最优半径唯一或等于√X_D；这里只比较两种最优值在o(DN)尺度上的一致性。”，SHA-256 精确恢复为初审源 `e18c223e75ff6ae008d1c3da9d97fcc9e56be154151ee54f43ba47f73a8b6acc`。

新增句准确落实了本审开头的范围澄清，√X_D 与半径 ρ 的变量关系也正确；除此与状态文字外，数学正文逐字未改。终版通过，审读冻结。
