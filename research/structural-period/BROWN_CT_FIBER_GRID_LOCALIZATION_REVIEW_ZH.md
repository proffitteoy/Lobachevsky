# CT fiber grid 定位容量成本独立审读

2026-10-01。审读对象为 `BROWN_CT_FIBER_GRID_LOCALIZATION_ZH.md`，SHA-256 为 `3877b0ec0207f03a903ca65013e09af5f7de822364547121a06152786056f91c`。源稿未修改。

**结论：全参数证明通过，无需数学修正。** Grid 是有限 determinant 的精确恒等式；小弧与短区间下界可以对每个 D 的全部 ρ>0 一致实现；下界和上界的 κ 线性主项确实匹配。因此 (Law) 是原 CT module 实际优化 Vandermonde 的渐近结论，不只是一个有限 Gram 算法，也不是由粗上界反推的成本。

本审取固定整数 L≥2，D≥1，非负整数 J_D，且 J_D/D→有限 κ≥0。κ→∞ 是所得估计之后的第二层参数渐近；本审不要求固定 κ 时 D 的极限存在，也不假设不同 J_D 取整序列的上下极限已经证明相同。下面的界对每条满足条件的序列都成立。

## 1 完整像与 exact grid determinant

当 |z|=1 时，(1+z)²/z=2+z+z^{-1} 遍历 [0,4]。故对每个正半径，源稿使用的全部 (R,φ(R)s) 正好是完整 CT 像，其中 |R−1|=ρ、φ(R)=R^L/(R−1)²。

令 n=D+1。把评价矩阵写成行指标 (i,j)、列指标 (a,b)，其元素是

\[
R_a^i\phi_a^{J+j}s_b^{J+j}.
\]

先逐列提出 φ_a^J s_b^J，总因子为 ∏_aφ_a^{nJ}∏_b s_b^{nJ}。余下矩阵的每个 a-fiber 的 n 列，乘同一个 s-Vandermonde 矩阵的逆。该列变换总 determinant 为 det(VDM_s)^{-n}。变换后按 j 排序，矩阵分为 n 个块：第 j 块是径向 Vandermonde，且其第 a 列另乘 φ_a^j。

因此原 determinant 的绝对值正是

\[
|\operatorname{VDM}_R|^n|\operatorname{VDM}_s|^n
\prod_a|\phi_a|^{n(J+D/2)}\prod_b s_b^{nJ}.
\]

这里 ∑_{j=0}^D j=Dn/2，且 Dn 总为偶数，所以奇数 D 也没有非整数幂问题。仅要求 R_a 互异、s_b 互异且 φ_a≠0；后续所选点全部满足这些条件。

## 2 小弧权与径向尺度的精确合并

对 |θ|≤δ≤1，

\[
|1+\rho e^{i\theta}|^2
\geq(1+\rho)^2\left(1-\frac{\delta^2}{4}\right)
\]

来自 1−cos θ≤θ²/2 和 ρ/(1+ρ)²≤1/4，完全独立于 ρ。又有 (1/2)log(1−δ²/4)≥−δ²/4，故

\[
\log|\phi(1+\rho e^{i\theta})|
\geq L\log(1+\rho)-2\log\rho-\frac{L\delta^2}{4}.
\]

由于 δ≤1<π/2，所选 R 的实部严格正；不会碰到 φ 的零点 R=0。

径向 Vandermonde 精确分解为 ρ^{Dn/2}VDM(e^{iθ_a})。Grid 中这个因子在 2log/(DN) 归一后贡献 logρ，而 φ 部分贡献的系数是 2J_D/D+1。因此合并后的 logρ 系数为

\[
1-2(2\kappa_D+1)=-(4\kappa_D+1),\qquad \kappa_D=J_D/D.
\]

源稿 Q_κ 的两个系数均正确，没有丢掉 V^J、径向 Vandermonde 或 D/2 的任何一项。

## 3 Fekete 误差为什么可统一于全部半径

令 A_D 为 [-1,1] 上 n 点 Vandermonde 的最大值，并定义

\[
\eta_D=\frac{2\log A_D}{D(D+1)}+\log2.
\]

实区间的 transfinite diameter 等于其长度的 1/4，所以 η_D→0。这个误差仅依赖 D，不依赖 ρ、δ、ε 或 J_D。

取 [-δ,δ] 的 Fekete 点 θ_a。缩放实区间时 Vandermonde 精确乘 δ^{Dn/2}；且 |u−v|≤2δ≤2<π 时

\[
|e^{iu}-e^{iv}|\geq\frac2\pi|u-v|.
\]

因此对每个 D，

\[
\frac{2\log|\operatorname{VDM}(e^{i\theta_a})|}{D(D+1)}
\geq\log\frac\delta\pi+\eta_D.
\]

取 [4−ε,4] 的 Fekete 点 s_b。该区间由 [-1,1] 经比例 ε/2 的仿射变换得到，故精确有

\[
\frac{2\log|\operatorname{VDM}(s_b)|}{D(D+1)}
=\log\frac\varepsilon4+\eta_D.
\]

并且 s_b≥4−ε。把这些有限 D 的式子代入 Grid，得到对所有 ρ>0 同时成立的下界

\[
\begin{aligned}
\frac{2\log t_{CT}(\rho)}{DN}\geq{}&Q_{\kappa_D}(\rho)
+\log\frac\delta\pi-\frac{(2\kappa_D+1)L\delta^2}{4}\\
&+\log\frac\varepsilon4+2\kappa_D\log(4-\varepsilon)+2\eta_D.
\end{aligned}
\]

这把源稿略写的统一性完全落实：误差 2η_D 与 ρ 无关。可以取 δ=(κ_D+1)^{-1/2}、ε=(κ_D+1)^{-1}，不必先用极限 κ 替换 κ_D。

若过早将 κ_D 换成 κ，可能出现 (κ_D−κ)logρ_D 的未受控项；正确次序是先保持 κ_D，给 Q_{κ_D} 作全 ρ 的下界，再取 D 极限。源稿已要求这个次序，因而没有该问题。

## 4 全半径下界与显式常数

对 κ_D≥0，把 Q 分成

\[
2\kappa_D[L\log(1+\rho)-2\log\rho]
+[L\log(1+\rho)-\log\rho].
\]

第一括号的下确界为 log(C_L/4)。L>2 时在 ρ=2/(L−2) 达到；L=2 时下确界为 0，在 ρ→∞ 逼近。第二括号在 ρ=1/(L−1) 达最小值 log B_L，其中 B_L=L^L/(L−1)^{L−1}。两个括号的最小点一般不同，但将两个下界相加仍是对所有 ρ 有效的下界，无需假设同时达到。

对上述 ε、δ，逐项有

\[
\begin{aligned}
\log\delta&=-\tfrac12\log(\kappa_D+1),\\
\frac{(2\kappa_D+1)L\delta^2}{4}&\leq L/2,\\
\log\frac\varepsilon4+2\kappa_D\log(4-\varepsilon)
&\geq2\kappa_D\log4-\log(\kappa_D+1)-\log4-2/3.
\end{aligned}
\]

最后一个不等式使用 log(1−ε/4)≥−ε/3、κ_Dε≤1，包含 κ_D=0、ε=1。所有 s 点均在 [3,4]，因此 Grid 对 s_b>0 的要求也满足。

于是对每个 D、全部 ρ 得

\[
\frac{2\log t_{CT}(\rho)}{DN}\geq
2\kappa_D\log C_L-\frac32\log(\kappa_D+1)
+\log B_L-\log(4\pi)-L/2-2/3+2\eta_D.
\]

先对 ρ 取 inf，再令 D→∞，即得源稿 (Lower)。例如 C'_L=L+log(4π)+2 确实比所需负常数的绝对成本更大，故该显式选择合法。L=2 没有在此步代入带 0^0 的公式，而使用独立的 C_2=4。

## 5 匹配上界及 L 等于 2 的边界

单项式 sup 和 Hadamard 给有限 D 上界

\[
\frac{2\log t_{CT}(\rho)}{DN}
\leq\frac{\log N}{D}
+\log(1+\rho)+(2\kappa_D+1)\log C(\rho),
\qquad C(\rho)=4\frac{(1+\rho)^L}{\rho^2}.
\]

这里 ∑_{i,j}i=ND/2、∑_{i,j}(J_D+j)=N(J_D+D/2)，故归一系数正确。取任一固定 ρ 的值便上界了全部半径的 inf。

L>2 时选 ρ=2/(L−2)，有 C(ρ)=C_L、1+ρ=L/(L−2)，立即得到 (Upper>2)。

L=2 时，对每个固定 κ 选 ρ=κ+1。此时

\[
C(\rho)=4\left(1+\frac1{\kappa+1}\right)^2,
\qquad
2(2\kappa+1)\log\left(1+\frac1{\kappa+1}\right)\leq4.
\]

所以原稿 (Upper2) 的 log(κ+2)、log4 和常数 4 均正确。该半径可随第二层参数 κ 改变；对每次 D→∞ 而言 κ 已固定，因此不需要另一个变化轮廓一致性定理。

## 6 两种极限的共同线性项

已证下界为 2κlog C_L−(3/2)log(κ+1)−C'_L。L>2 时上界与 2κlog C_L 的差是仅依赖 L 的常数；L=2 时上界差为 O(log(κ+2))。夹逼同时施加于 V_L^− 和 V_L^+，所以两者均满足

\[
V_L^\pm(\kappa)=2\kappa\log C_L+O_L(\log(\kappa+2)).
\]

这不需要 V_L^−=V_L^+，也不需要把选定 fiber-grid 误认为全体 Fekete 点。它使用的是原完整 CT 像中真实 N 点 determinant 的下界，并由同一 module 的上界匹配 κ 的一阶系数。

## 7 审定边界

本审认证 (Grid)、(ArcWeight)、(Q)、(Lower)、两种 (Upper) 及 (Law)。它们适用于全部圆半径优化，并真实反映增加 J/D 时的正 CT 容量线性成本。

固定 κ 的精确 D³ 常数、完整极限是否存在、跨角 block 的条件 Gram、主嵌入有权容量，以及真实 coefficient content 均未由本稿计算。它不能排除非圆轮廓带来的改进，不能排除有限处或主嵌入补偿，也不能推出全 norm 阈值失败。上述限制不减损已证明的线性成本结论。

## 8 审定状态版终读与冻结

2026-10-01。终源 SHA-256 为 `cac01e1646c2f9c2e7d9b0310c9aa6f7b86acf76b0b022828f2c810a6552af99`。将首段唯一的“独立新稿，已独立审定通过，见 BROWN_CT_FIBER_GRID_LOCALIZATION_REVIEW_ZH.md。”逆替换为“独立新稿，待审。”，SHA-256 精确恢复初审值 `3877b0ec0207f03a903ca65013e09af5f7de822364547121a06152786056f91c`。

数学正文逐字未改，全部审定结论与停止点适用于终版；状态终读通过，审读冻结。
