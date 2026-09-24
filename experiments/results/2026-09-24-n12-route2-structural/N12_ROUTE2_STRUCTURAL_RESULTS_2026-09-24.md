# N=12 第二路线：卷积化、近秩一极限与单调伴随度量

日期：2026-09-24。核对的远程版本：`proffitteoy/Lobachevsky@9a95fea7ecbd854b19ec5f6fa97b6d69e9b812da`（`#009`）。本轮没有修改远程仓库。

**完成性状态：N=12 尚未证明。** 本文实际给出了下列全阶推导和可运行证据：原商度量的卷积 Gram 表示；显式的一致正定常数；逐阶 Schur 更新；与原度量一致等价的单调伴随度量；归一化秩一极限及其谱因子常数；第二方向衰减与第一最小值逃逸的精确接口；利用一个有限证书得到的全尾部固定双方向上界。固定维数闭合递推和指定超几何对象的无限逃逸尚未证明。

“证明”表示本文给出完整推导，不表示已经通过独立同行审稿，也不作首创性声明。程序复核与无限阶推导分别标记。

## 1. 固定对象和成本

置 \(\tau=2-\sqrt3\)、\(\sigma=\tau^{-1}=2+\sqrt3\)、\(\mu(t)=1-4t+t^2\)，并沿用仓库的母函数和两个拉回：

\[
F(x)=\sum_{k\ge1}\frac{x^k}{k^3\binom{2k}{k}^2\binom{3k}{k}},\qquad
X_1(t)=12(t^3-t),\qquad X_2(t)=27t^3(t^2+2t-1).
\]

记 \(\delta(t)=(t^{-1}-t)/2\)、\(\theta_x=x\,d/dx\)，定义

\[
H_1(t)=[(7+3\delta(t))\theta_x-(2+\delta(t))]F(X_1(t)),\qquad
H_2(t)=[(81+51\delta(t))\theta_x-(27+16\delta(t))]F(X_2(t)).
\]

算子先作用于 \(F\) 的自变量，再作拉回。负一次幂在乘积中消去，两个函数都在零点解析。置 \(H_0=1\)、\(s=(S_1,S_2)^T=(H_1(\tau),H_2(\tau))^T\)。本轮的独立有理区间计算验证 \(-3<S_i<0\)，特别是 \(S_2\ne0\)。仓库已有 \(N=12\iff S_1/S_2\notin\mathbb Q\) 的约化。

对整数阶 \(d\ge2\)，三个辅助多项式 \(U_i\) 次数至多 \(d-2\)。目标 \(q=(a,b)^T\) 由

\[
P_0=\mu U_0,\quad P_1=a+\mu U_1,\quad P_2=b+\mu U_2,\quad
W=P_0+P_1H_1+P_2H_2=O(t^d)
\]

定义。于是 \(W(\tau)=s^Tq\)。辅助系数的三组权重是
\(w_0=6,w_1=246,w_2=92502\)，目标权重矩阵是 \(D=\operatorname{diag}(41^2,15417^2)\)。原报告定义

\[
\gamma_d(q)^2=q^TG_dq
 =q^TDq+\min\sum_{i=0}^2w_i^2\|U_i\|_2^2.
\]

辅助最小解允许先为有理数，再清分母并按目标公因子归一化；本轮完全保留此规则。

## 2. 第一个全阶结果：去掉行分母，得到一致正定卷积核

记 \(h_{i,k}=[t^k]H_i\)，\(T_d(H_i)\) 为相应的 \(d\times d\) 下三角 Toeplitz 矩阵，\(E_d:\mathbb R^{d-1}\to\mathbb R^d\) 为补末尾零的嵌入。再记
\(f_{i,k}=[t^k](H_i/\mu)\)，\(\mathsf F_d=(f_{i,k})_{0\le k<d,1\le i\le2}\)。

**定理 2.1。** 定义

\[
Q_d=\sum_{i=0}^2w_i^{-2}T_d(H_i)T_d(H_i)^T,\qquad
\eta=\sum_{i=0}^2\frac{h_{i,0}^2}{w_i^2}=\frac1{36}+\frac1{246^2},\qquad
B_d=Q_d-\eta e_{d-1}e_{d-1}^T.
\]

则原商度量精确满足

\[
G_d=D+\mathsf F_d^TB_d^{-1}\mathsf F_d. \tag{2.1}
\]

对于所有 \(d\ge2\)，还有显式的、与阶数无关的矩阵序估计

\[
\frac{3481}{8975304}I_d\preceq B_d\preceq\frac1{12}I_d. \tag{2.2}
\]

**证明。** 因 \(\mu(0)=1\)，在 \(\mathbb Q[[t]]/(t^d)\) 中除以 \(\mu\) 是可逆的。消失方程等价于
\(U_0+H_1U_1+H_2U_2+(aH_1+bH_2)/\mu=0\pmod {t^d}\)。新的辅助矩阵为
\(\mathsf C_d=[T_d(H_0)E_d\mid T_d(H_1)E_d\mid T_d(H_2)E_d]\)。

原整数矩阵与此有理矩阵只相差共同的可逆左乘；约束二次最小化不随这种左乘改变。每个 Toeplitz 矩阵删除最后一列，只少了 \(h_{i,0}e_{d-1}\) 的外积，因此辅助 Gram 矩阵正是 \(B_d\)，得到 (2.1)。这里没有将行操作称为整数幺模操作。

单位圆上 \(|H_1|\le41\)、\(|H_2|\le15417\)，三个归一化乘子 \(H_i/w_i\) 的范数均不超过 \(1/6\)。因此 \(B_d\preceq I/12\)。

对下界，只需构造统一有界的右逆。已有 \(h_{1,0}=-1\)、\(h_{1,1}=-59/12\)。给定 \(y=(y_0,\ldots,y_{d-1})^T\)，取

\[
U_1=\frac{y_{d-1}}{h_{1,1}}t^{d-2},\quad U_2=0,\quad
U_0=\sum_{k=0}^{d-2}y_kt^k-\frac{h_{1,0}y_{d-1}}{h_{1,1}}t^{d-2}.
\]

直接有 \(\mathsf C_d u=y\)。其加权平方成本至多
\([72+(72+246^2)/(59/12)^2]\|y\|_2^2=(8975304/3481)\|y\|_2^2\)。最小成本 \(y^TB_d^{-1}y\) 不更大，故得到 (2.2)。证毕。

**意义。** 原大整数矩阵的病态尺度已被分离：卷积核 \(B_d\) 一致良态，指数增长全部进入强迫列 \(\mathsf F_d\)。这比只观察 \(G_d\) 的特征值更具体。

## 3. 第二个全阶结果：精确 Schur 递推

令 \(Q_0\) 为空矩阵。按最后一行列分块
\(Q_d=\left(\begin{smallmatrix}Q_{d-1}&k_d\\k_d^T&a_d\end{smallmatrix}\right)\)。定义 Schur 余量和一行二分量残差

\[
\nu_d=a_d-k_d^TQ_{d-1}^{-1}k_d,\qquad
\varepsilon_d=(f_{1,d-1},f_{2,d-1})-k_d^TQ_{d-1}^{-1}\mathsf F_{d-1}.
\]

当 \(d=1\) 时，空项取零。因此 \(\nu_1=\eta\)。另置 \(Z_0=0\)。

**定理 3.1。** 对 \(d\ge1\)，

\[
Z_d:=\mathsf F_d^TQ_d^{-1}\mathsf F_d
=Z_{d-1}+\frac{\varepsilon_d^T\varepsilon_d}{\nu_d}. \tag{3.1}
\]

对 \(d\ge2\)，

\[
G_d=D+Z_{d-1}+\frac{\varepsilon_d^T\varepsilon_d}{\nu_d-\eta},\qquad
\eta+\frac{3481}{8975304}\le\nu_d\le\frac1{12}. \tag{3.2}
\]

从而对于 \(d\ge2\)，

\[
G_{d+1}-G_d=
\frac{\varepsilon_{d+1}^T\varepsilon_{d+1}}{\nu_{d+1}-\eta}
-\frac{\eta\,\varepsilon_d^T\varepsilon_d}{\nu_d(\nu_d-\eta)}. \tag{3.3}
\]

**证明。** 对 \(Q_d\) 应用分块逆公式，二次型的更新项为新残差的平方除以 Schur 余量，给出 (3.1)。\(B_d\) 的最后对角元比 \(Q_d\) 少 \(\eta\)，其他分块相同，故只将最后分母换成 \(\nu_d-\eta\)，得到 (3.2)。由 (2.2)，\(B_d\) 的 Schur 余量至少为 \(3481/8975304\)；而 \(\nu_d\le a_d\le1/12\)。相减即得 (3.3)。证毕。

特别地，设 \(\Delta_d=\det\left(\begin{smallmatrix}\varepsilon_d\\\varepsilon_{d+1}\end{smallmatrix}\right)\)，则

\[
\det(G_{d+1}-G_d)
=-\frac{\eta\Delta_d^2}{\nu_d(\nu_d-\eta)(\nu_{d+1}-\eta)}\le0. \tag{3.4}
\]

因此原度量一般不逐阶单调。对指定目标，本轮精确验证 \(d=2,\ldots,39\) 的 38 个增量全部严格不定。

还有低位移秩结构。若 \(L_d\) 为下移矩阵，\(c_i=(h_{i,0},\ldots,h_{i,d-1})^T/w_i\)，则
\(Q_d-L_dQ_dL_d^T=\sum_{i=0}^2c_ic_i^T\)，右侧秩至多 3。

**边界。** 这些是已推导的精确逐阶公式，但 \(k_d\)、逆矩阵边界和残差仍携带增长的历史状态。它们尚不构成只依赖固定数量标量的闭合 Riccati 或 P-recursive 递推。Taylor 系数的 holonomic 性没有在这里被当作矩阵逆、行列式自动 holonomic 的证明。

## 4. 第三个全阶结果：换成单调伴随度量

定义 \(\widehat G_d=D+Z_d\)，并记 \(\delta_0=3481/8975304\)。

**定理 4.1。** 对 \(d\ge2\)，

\[
\widehat G_{d+1}-\widehat G_d
=\frac{\varepsilon_{d+1}^T\varepsilon_{d+1}}{\nu_{d+1}}\succeq0,\qquad
\widehat G_d\preceq G_d\preceq\left(1+\frac{\eta}{\delta_0}\right)\widehat G_d. \tag{4.1}
\]

**证明。** 单调性即 (3.1)。令 \(A=D+Z_{d-1}\succeq0\)。原度量是 \(A+\varepsilon_d^T\varepsilon_d/(\nu_d-\eta)\)，伴随度量是 \(A+\varepsilon_d^T\varepsilon_d/\nu_d\)。二者的系数比至多 \(1+\eta/\delta_0\)，从而得到双向矩阵序估计。证毕。

因此，研究两组独立整数目标的趋零，可以移到一个逐阶增加的度量上，不会付出随 \(d\) 增长的损失。原 \(G_d\) 的不定增量不再需要逐一控制。

## 5. 第四个全阶结果：近秩一结构的完整极限

取 \(\rho=21/20\)。两个 \(H_i\) 在 \(|t|\le\rho\) 解析且有统一上界。分离 \(\tau\) 处的极点，写

\[
\frac{H_i(t)}{\mu(t)}=-\frac{S_i}{2\sqrt3(t-\tau)}+E_i(t),\qquad
f_{i,k}=\frac{S_i\sigma^{k+1}}{2\sqrt3}+e_{i,k},\qquad |e_{i,k}|\le C\rho^{-k}.
\]

令 \(r_d=(\sigma^{k+1}/(2\sqrt3))_{0\le k<d}\)，\(\mathsf E_d=(e_{i,k})\)。于是 \(\mathsf F_d=r_ds^T+\mathsf E_d\)。置

\[
c_d=r_d^TB_d^{-1}r_d,\quad b_d=\mathsf E_d^TB_d^{-1}r_d,\quad
\epsilon_d=b_d/c_d,\quad
D_d=D+\mathsf E_d^TB_d^{-1}\mathsf E_d-\frac{b_db_d^T}{c_d}.
\]

注意这里 \(\epsilon_d\) 是列向量位移；第 3 节的 \(\varepsilon_d\) 是 Schur 残差行向量，二者不同。

**定理 5.1。** 有精确恒等式

\[
G_d=c_d(s+\epsilon_d)(s+\epsilon_d)^T+D_d,\qquad D\preceq D_d\preceq CI. \tag{5.1}
\]

并存在 \(c_\infty>0\)、\(D_\infty\succ0\)，满足

\[
\tau^{2d}c_d\longrightarrow c_\infty,\qquad
\epsilon_d=o(\tau^d),\qquad D_d\longrightarrow D_\infty. \tag{5.2}
\]

从而

\[
\tau^{2d}G_d\longrightarrow c_\infty ss^T,\qquad
\tau^{2d}\det G_d\longrightarrow c_\infty\,s^T\operatorname{adj}(D_\infty)s>0. \tag{5.3}
\]

这是原问题指定度量的固定秩一极限，强于只给指数阶的双向比较。

**证明：有限阶分解。** 展开 \(\mathsf F_d^TB_d^{-1}\mathsf F_d\) 后完成平方，立刻得到 (5.1)。\(B_d^{-1}\) 给出一个内积；减去沿 \(r_d\) 的正交投影后所得 Gram 矩阵半正定，故 \(D_d\succeq D\)。由 (2.2) 及 \(\sum_k|e_{i,k}|^2<\infty\)，得到统一上界。又 \(\|r_d\|_2\asymp\sigma^d\)，所以 \(c_d\asymp\sigma^{2d}\)，先有 \(\epsilon_d=O(\tau^d)\)。

**证明：主系数极限。** 在 \(\ell^2(\mathbb N_0)\) 上，令 \(T_i\) 为乘子 \(H_i/w_i\) 的下三角 Toeplitz 算子。令 \(P_d\) 为前 \(d\) 坐标投影，\(J_d\) 为反序矩阵。反序后

\[
J_dB_dJ_d=\sum_{i=0}^2T_d(H_i/w_i)^TT_d(H_i/w_i)-\eta e_0e_0^T.
\]

补上尾部的恒等算子，这些算子一致有界、一致正定，并强收敛到
\(\mathcal L=\sum_iT_i^*T_i-\eta e_0e_0^T\)。强收敛来自 \(P_d\to I\) 及乘子的有界性。由恒等式
\(A_d^{-1}-A^{-1}=A_d^{-1}(A-A_d)A^{-1}\)，一致正定保证其逆也强收敛。

置 \(z=(1,\tau,\tau^2,\ldots)^T\in\ell^2\)。恰有 \(\tau^dJ_dr_d=P_dz/(2\sqrt3)\)，因此

\[
c_\infty=\frac1{12}\langle z,\mathcal L^{-1}z\rangle>0. \tag{5.4}
\]

**证明：余项极限。** 不反序时，将 \(B_d\) 补上尾部恒等算子，其强极限是
\(\mathcal Q=\sum_iT_iT_i^*\)，因为删除的末坐标外积强趋零。逆仍强收敛。令 \(\mathsf E_\infty\) 的两列为 \((e_{i,k})_{k\ge0}\)，则
\(\mathsf E_d^TB_d^{-1}\mathsf E_d\to\mathsf E_\infty^*\mathcal Q^{-1}\mathsf E_\infty\)。

另一方面，补零后的 \(\tau^dr_d\) 范数有界、每个固定坐标趋零，故弱趋零；而 \(B_d^{-1}\mathsf E_d\) 强收敛。因此 \(\tau^db_d\to0\)。结合主系数极限即得 \(\epsilon_d=o(\tau^d)\)，以及

\[
D_\infty=D+\mathsf E_\infty^*\mathcal Q^{-1}\mathsf E_\infty\succ0.
\]

最后对 (5.1) 用二维秩一行列式公式，得到 (5.3)。证毕。

**必须保留的区别。** 在精确有限阶分解中，秩一方向有小位移 \(\epsilon_d\)。不能把它删掉以后仍声称固定方向的余矩阵一致有界；固定方向展开存在交叉项。极限式 (5.3) 则确实使用固定方向 \(s\)。

## 6. 主系数的谱因子公式

令单位圆上的正函数为
\(w(e^{it})=1/36+|H_1(e^{it})|^2/246^2+|H_2(e^{it})|^2/92502^2\)。它有正下界，且为实解析函数。由 \(\log w\) 的 Fourier 系数定义实系数解析谱因子 \(\phi\)，使 \(\phi(0)>0\)、\(|\phi(e^{it})|^2=w(e^{it})\)。\(\phi\) 及其倒数是有界解析乘子。

Toeplitz 因子分解给
\(\sum_iT_i^*T_i=T(w)=T(\phi)^*T(\phi)\)。于是 \(\mathcal L=T(w)-\eta e_0e_0^T\)。由于 \(T(1/\phi)^*z=z/\phi(\tau)\)，并且
\(\langle e_0,T(w)^{-1}e_0\rangle=1/\phi(0)^2\)，一次秩一逆更新将 (5.4) 化为

\[
c_\infty=
\frac1{12\phi(\tau)^2}
\left(\frac1{1-\tau^2}+\frac{\eta}{\phi(0)^2-\eta}\right). \tag{6.1}
\]

\(\mathcal L\succ0\) 保证 \(\phi(0)^2>\eta\)。这给出了不需要对大整数 Gram 行列式取极限的解析表达。

本轮以 100 阶 Taylor 截断及 16384 点 FFT 作**非认证诊断**，得到 \(c_\infty\) 约为 \(90.52\)。有限 \(\tau^{2d}(G_d)_{11}/S_1^2\) 在 \(d=12,24,40\) 时约为 \(90.6170,90.5278,90.5216\)。这些小数不参与任何全阶证明，FFT 截断没有附带误差区间，不把所显示的全部位数作为认证值。

## 7. 第二路线的新接口：单调第一最小值逃逸

定义
\(m_d=\min_{q\in\mathbb Z^2\setminus\{0\}}q^T\widehat G_dq\)。由 (4.1)，\(m_d\) 单调不减。记原度量的 Gauss 约化基的两个长度为 \(r_1(d)\le r_2(d)\)。

原报告的 Hardy 取值估计在这里可以直接作为可认证上界使用：

\[
|s^Tq|\le C_H\tau^d\sqrt{q^TG_dq},\qquad C_H=\sqrt{\frac5{1-\tau^2}}. \tag{7.1}
\]

证明只需将 \(W\) 分为三个辅助乘积及两个目标项，应用乘子界、五项 Cauchy–Schwarz 及 \(H^2\) 的点值估计。这里没有 \(\sqrt d\) 损失。

Gauss 约化基的夹角满足 \(\sin\theta\ge\sqrt3/2\)，故
\(\sqrt{\det G_d}\le r_1r_2\le(2/\sqrt3)\sqrt{\det G_d}\)。结合 \(\sqrt{\det G_d}\asymp\sigma^d\) 和 (4.1)，可得

\[
\tau^dr_2(d)\asymp m_d^{-1/2}. \tag{7.2}
\]

因此 **证明 \(m_d\to\infty\) 足以使 Gauss 基的两组 Hardy 上界共同趋零**。

这也确实对接原 \(\beta_d\) 成本。由 \(J\le J^+\le7J\)、\(\gamma_d\le J^+\)，有 \(\beta_d\ge\tau^d\gamma_d/7\)。另一方面，原校正 Taylor 提升给 \(\beta_d\le16|s^Tq|+36000000\tau^d\|q\|_1\)，再用 (7.1) 及 \(\|q\|_1\le\sqrt2\gamma_d/41\)，得到 \(\beta_d\le C\tau^d\gamma_d\)，常数不依赖 \(d\)。

**定理 7.1：精确逻辑边界。** 以下条件等价：

- \(S_1/S_2\) 无理；
- \(m_d\to\infty\)；
- 原 Gauss 基的两组 Hardy 上界共同趋零；
- 伴随度量的本原第一最短方向在射影意义下不最终固定。

**证明。** 由 (5.1)–(5.3)，或者原报告的双向矩阵序比较，\(G_d\) 与 \(I+\sigma^{2d}ss^T\) 一致等价，\(\widehat G_d\) 亦然。若 \(s^Tq\ne0\) 对所有非零整数 \(q\) 成立，则每个固定整数向量的成本趋于无穷；若最小值不趋于无穷，一致的欧氏下界把最小向量限制在有限集中，矛盾。

若目标比值有理，存在唯一的本原有理关系方向 \(q_*\)，其成本有界，所以 \(m_d\) 有界；所有其他可能竞争的有界高度方向的成本趋于无穷，第一最短方向最终必为 \(\pm q_*\)。反之，若第一最短方向最终固定但其真实形式非零，它的长度为 \(\asymp\sigma^d\)，与二维面积给出的第一长度 \(O(\sigma^{d/2})\) 矛盾。结合 (7.2) 和 \(S_2\ne0\) 的整数形式下界，等价性成立。证毕。

**这仍是等价刻画，不是无理性证明。** 本轮新增的是单调对象及其精确更新式，而不是已经证明其最小值无界。

还须修正一个原计划中的判据：**整个约化基无限变化不够，必须追踪第一最短射影方向。** 例如矩阵
\(\left(\begin{smallmatrix}1&n\\n&n^2+\sigma^{2n}\end{smallmatrix}\right)\)
的约化基可取 \((1,0),(-n,1)\)。它每阶变化，第一方向却始终固定，第二方向的归一化长度始终为 1。

## 8. 一个实际的新全尾部结果：所有 d≥40 的固定双方向上界

本节没有用更高阶搜索。校正 Taylor 提升给出
\(\gamma_d(q)\le16\sigma^d|s^Tq|+K\|q\|_1\)，其中 \(K=36000000\)。于是
\(G_d\preceq A I+512\sigma^{2d}ss^T\)，其中 \(A=4K^2\)。本轮的有理区间验证 \(|S_i|<3\)，所以 \(\|s\|_2^2<18\)。

对任意 \(d\ge N\ge2\)，单调性给 \(r_1(d)^2\ge m_d\ge m_N\)。结合面积公式与 (7.1)，两组 Gauss 目标的共同 Hardy 上界 \(\mathcal U_d\) 满足

\[
\mathcal U_d^2\le
\frac{20}{3(1-\tau^2)m_N}
\left(A^2\tau^{2N}+512A\cdot18\right). \tag{8.1}
\]

本轮以有理算术认证 \(m_{40}\)；其约化第一目标为 \((144746650,-153667509)\)，\(\sqrt{m_{40}}\) 的诊断值约为 \(2.75908\times10^{13}\)。把 \(\tau\) 换成严格有理上端点后，(8.1) 的平方右端严格小于 \((7/10000)^2\)。

**结论：对每个整数 d≥40，原 G_d 的 Gauss 基都给出两组独立整数目标，两组真实形式的 Hardy 可认证上界均小于 7×10⁻⁴。**

证书为 `results/uniform_tail_certificate.json`，由纯标准库 `scripts/verify_delivery.py` 检查。该脚本同时重新计算 \(H_i\) 的 Taylor 系数，以 \(\rho=21/20\) 的解析上界认证 \(S_i\) 区间。

这里是一个固定常数的全尾部上界，**没有证明它随 d 趋零**。就排除有理关系的高度而言，它也不超过仓库既有的 \(10^{60}\) 有限高度证书；其作用是验证“单调最小值—全尾部两方向界”的传递机制。

## 9. 实际执行的复核、模板排除与反例对照

### 9.1 精确重建

由定义级数的二项式分母独立生成 \(H_i\) 的有理 Taylor 系数；构造、Schur 更新和 Gauss 约化均不读取 \(S_i\) 数值。实际完成：

- 指定对象的 \(d=2,\ldots,40\) 共 39 个度量；38 个秩至多二更新；78 个最小能量有理提升；1638 个消失系数检查。
- C++ 的独立直接逆比较覆盖 \(d=2,\ldots,12\) 共 11 阶；每个提升的平方能量等于 \(q^TG_dq\)。
- 单独的纯 Python 标准库验证器通过另一种系数生成方式：超几何系数递推加显式二项式／多项式系数展开。80 个 Taylor 系数一致；对 \(d=2,\ldots,8\) 独立直接求逆；检查 78 组两类度量的 Gauss 基，38 个伴随秩一更新和 39 个度量比较。
- 从固定仓库实际读取的 \(G_8\) 三个独立有理矩阵元与本轮结果逐项完全相等。此前报告的 \(d=12,16,20,24,32,40\) 六组原度量目标也逐项一致。

所有精确有理矩阵和证据均保存在 JSONL／JSON 中。小数只作显示。

### 9.2 小型 P-recursive 模板的严格有限排除

对序列 \(\nu_d\) 和 \((G_d)_{11}\)，尝试模板
\(\sum_{j=0}^4 p_j(d)x_{d+j}=0\)，其中 \(p_j\in\mathbb Q[d]\)、次数至多 4。对两个起点窗口 \(d=2,\ldots,36\) 和 \(d=8,\ldots,36\)，构造 25 列有理线性系统。

在素数 \(1000000007\) 下，所用序列分母全部可逆，四个系统的模秩全部为 25。因此这类非零有理系数模板不可能在相应整个窗口成立。

这不是浮点拟合失败，而是明确模板的有理线性系统满秩证书。**它没有排除更高阶、更高次数、非线性递推，或在测试区间之后才开始成立的关系；也没有证明这些序列不 P-recursive。**

证据和重算脚本分别为 `results/recurrence_template_exclusion.json`、`scripts/recurrence_obstruction.py`。

### 9.3 有理目标负对照

另取
\(\widetilde H_1=-1-59t/12\)、
\(\widetilde H_2=2\widetilde H_1+\mu(2+107t/6)=-(208/3)t^2+(107/6)t^3\)。

它们满足相同的基本解析界、非零一次 Taylor 系数和同样的卷积／Schur结构，但在 \(t=\tau\) 处严格有 \(\widetilde S_2=2\widetilde S_1\)。于是本原关系方向为 \((2,-1)\)。

对此模型精确执行 \(d=2,\ldots,24\)：46 个提升、598 个消失条件均通过。高阶第一方向锁定为 \((-2,1)\)，第一长度保持有界；第二归一化长度的诊断值接近 33.45，未趋零。其无限阶锁定由定理 7.1 与显式关系直接推出，有限计算只作实现对照。

这表明秩一极限、Schur 更新和单调伴随结构本身仍兼容有理斜率，不能单靠这些一般分析性质推出 N=12。

## 10. 当前剩余的精确任务

第二路线现在可以集中成一个指定对象的命题：

\[
\min_{(a,b)\in\mathbb Z^2\setminus\{0\}}
\left(41^2a^2+15417^2b^2+
\sum_{k=1}^{d}\frac{\bigl(\varepsilon_k q\bigr)^2}{\nu_k}\right)
\longrightarrow+\infty. \tag{10.1}
\]

式中 \(q=(a,b)^T\)、\(\varepsilon_k\) 是上文的行向量；所有有限阶输入都是有理 Taylor 数据。它是单调 Gram 能量的整数最小值，已经没有原来的巨大行分母、Schur 退化或不定增量问题。

需要进一步证明的是：**对指定的两个超几何拉回，这个递增能量不会容许某个固定的本原整数关系方向永久留在有界能量内。** 必须给出使用其特殊系数结构的算术理由。一般 Toeplitz 性、holonomic 性、体积增长以及有限连分数匹配都还不足以提供该理由。

本轮保持第二路线为主攻，未转入旧 C 族，也没有把原族的 p-adic 非零性移用到这里。II-A 的近秩一极限已给出证明；II-B 得到精确 Schur／单调伴随更新，但固定维数闭合仍未完成；II-C 的非锁定、II-D 的趋零仍是未证项。

## 11. 计算中使用的解析上界

为避免将数值诊断混入证明，这里记录证书所用的粗而显式的界。母级数系数满足
\(a_{k+1}/a_k=k^3/[6(2k+1)(3k+1)(3k+2)]<1/108\)。因此对于 \(|x|\le X<108\)，
\(|F(x)|\le X/[12(1-X/108)]\)、\(|\theta_xF(x)|\le X/[12(1-X/108)^2]\)。

在单位圆，\(|X_1|\le24\)、\(|X_2|\le54\sqrt2<81\)，且 \(|\delta(t)|\le1\)。代入得到 \(|H_1|\le1998/49<41\)、\(|H_2|\le15417\)。

在 \(|t|=\rho=21/20\)，可用 \(|X_1|\le12\rho(1+\rho^2)\)、\(|X_2|\le(81/2)\rho^3(1+\rho^2)<108\)，以及 \(|\delta(t)|\le(\rho+\rho^{-1})/2\)。第二个拉回界来自 \(\max_{|t|=\rho}|t^2+2t-1|\le\sqrt2(1+\rho^2)<(3/2)(1+\rho^2)\)。代入上面的有理 majorant 即得 \(|H_i|<200000\)；这些有理不等式在独立验证器中逐项检查。

极点移除后的 \(E_i\) 在 \(|t|\le\rho\) 解析。在边界，用 \(\tau<3/10\)、\(\sigma>37/10\)、\(\sqrt3>17/10\) 及 \(|S_i|\le200000\)，得到
\(|E_i|\le200000\{1/[(3/4)(53/20)]+1/[(17/5)(3/4)]\}<200000\)。于是 \(|e_{i,k}|\le200000\rho^{-k}\)。

设 \(H=|a|+|b|\)、\(\ell=s^Tq\)。对 \(f=(aH_1+bH_2)/\mu\) 取至 \(d-2\) 阶 Taylor 多项式 \(T\)，令 \(z=(12/59)[t^{d-1}]f\)。选择 \(U_0=-T+zt^{d-2}\)、\(U_1=zt^{d-2}\)、\(U_2=0\)，则消失阶为 \(d\)，且
\(J^+\le6\|T\|_1+252|z|+15417H\)。极点项和解析项的上述系数界分别给出 \(\sigma^d|\ell|\) 的系数小于 16，以及 \(H\) 的系数小于
\(6\cdot4200000+(3024/59)\cdot200000+15417<36000000\)。因此第 8 节使用的显式成本界也由该构造直接验证。

## 12. 复现与来源

核心证书只用 Python 标准库：

```bash
python scripts/verify_delivery.py
python scripts/recurrence_obstruction.py
```

完整重建使用 GMP：

```bash
g++ -O2 -std=c++17 scripts/schur_metric.cpp -lgmpxx -lgmp -o scripts/schur_metric
python scripts/run_exact.py --degree 40 --direct-max 12 --control-degree 24
python scripts/verify_delivery.py
python scripts/recurrence_obstruction.py
```

可选诊断需要 NumPy、mpmath：`python scripts/analyze_results.py`。它使用目标值作事后比较，不参与构造或核心证书；谱因子 FFT 也仅作非认证诊断。

不要用 `python -O` 运行验证器。包中不含外部论文、字体或签名下载地址。

来源：固定版本 `9a95fea` 的 `experiments/results/2026-09-24-n12-matrix-arithmetic/N12_MATRIX_ARITHMETIC_2026-09-24.md`（blob `1c2041df8721376a0691a9d1d7588825e49eebb3`），特别是 §§1、3–6；以及同目录 `results/projected_metric_d8.json`（blob `6d51ff0fdc9a3560e5504a7fc6912025943496be`）。本轮先实际调用 GitHub 读取，再依定义重建。容器直接下载原 ZIP 因 DNS 不可用而未成功，不声称重新运行了原 ZIP 的验证器。

Schur 补和谱因子分解属于标准线性代数／Hardy 空间工具；本文给出了所需公式的具体推导，不以搜索到的文献结论替代当前对象的证明。
