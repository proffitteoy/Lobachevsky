# 固定非圆 CT 轮廓畸变下界独立审读

2026-10-01。审读对象为 `BROWN_CT_NONCIRCULAR_DISTORTION_ZH.md`，SHA-256 为 `8fd676ae7d701681e80f90e1bf2ee3b3c45b9e5d90acc2d78ae394a449b6d59a`。源稿未作修改。

**结论：通过，无需数学修正。** cross-Andréief 中 N! 与总变差质量的方向、平衡 Laurent 能量的最大值及最大测度、有限 tensor Fekete 比较和最后 exp(8C) 的必要条件均正确。本审严格保留固定光滑 Jordan γ、0∈Ω、偶数 D、J/D→κ≥1/4 及 2J≥D/2 的前提。未把它推广到变化的 γ_D，未将其判作全 norm 阈值失败。

## 1 Cross 恒等式与质量方向

令 n=D+1、N=n²、h=D/2。dual 函数为

\[
g_{k,j}(t,z)=t^{h-k}z^{-(J+j)}.
\]

因为 h 是整数，F_αg_β 是有限 Laurent 多项式；γ 正向绕 0 一次和单位 z 圆的积分准确提取零次系数。故

\[
\int F_\alpha g_\beta\,d\omega=C_{\alpha\beta},\qquad \det C=C_D>0.
\]

沿曲线参数化，dω 是有限复测度；其总变差正是 m_γ=∫_γ|dt|/(2π|t|)。它不是正 Haar 测度，但双组函数版本的 Andréief 不需要正性：直接展开两个 determinant、逐项 Fubini 即有

\[
N!C_D=\int\det[F_\alpha(p_\ell)]\det[g_\beta(p_\ell)]\,d\omega^{\otimes N}(p_1,\ldots,p_N).
\]

取总变差并用两个 Vandermonde 最大值，得到

\[
N!C_D\leq m_\gamma^N\,t_f(K_{CT}(\gamma))\,t_g(\gamma\times S^1).
\]

因此源稿 (Cross) 的 N! 在分子、m_γ^N 在分母，方向正确。原 f 的共同 V^J 因子仍全部保留；F 对其完整像满射，任意像点均可独立取 lift，无须删 fiber 或假设映射单射。本步骤也没有使用原 B_D 的 determinant 或 rank。

## 2 平衡 Laurent Fekete 极限的归一化

对 u_k(t)=t^{D/2-k}，把每列 t_i^{-D/2} 提出并逆序幂次行，得

\[
\left|\det[u_k(t_i)]\right|
=\prod_{i<\ell}|t_i-t_\ell|\prod_i|t_i|^{-D/2}.
\]

每个节点出现在恰好 D 个无序对中，故右侧的 log 正好是

\[
\sum_{i<\ell}K(t_i,t_\ell),\qquad
K(s,t)=\log|s-t|-\tfrac12\log|s|-\tfrac12\log|t|.
\]

下面补全源稿所述的极限证明，特别确认没有漏一个 2。

对任意有限能量概率测度 μ，独立抽取 n=D+1 个点，其 log determinant 的期望为 n(n−1)E_bal(μ)/2。因此最大值 T_D 满足

\[
\frac{2\log T_D}{D^2}\geq\frac{D+1}{D}E_{bal}(\mu).
\]

有限能量测度无原子，重复节点不造成问题。反向取 Fekete 点的经验测度 μ_D，并取连续截断核 K_M=max(K,−M)。由于 γ 距 0 正且紧，K 有有限上界，K_M 在 γ² 上连续。于是

\[
\frac{2\log T_D}{D^2}
\leq\frac{n^2}{D^2}\iint K_M\,d\mu_Dd\mu_D+\frac{nM}{D^2}.
\]

沿达到 limsup 的子列取 μ_D 的弱极限 μ，先令 D→∞，再令 M→∞，即得 limsup≤E_bal(μ)≤sup E_bal。结合下界得到源稿 (Energy)。平面平衡势的归一采用 log|s−t|，因此此处确为能量的上确界。

## 3 两种 harmonic measure 与精确最大能量

写 c=cap(γ)、r=crad(Ω,0)，并令 ω₀、ω∞ 如源稿定义。光滑 Jordan 边界保证这里使用的对数势连续性；两种 harmonic measure 均有有限能量。

对于位于闭内域之外的 t，s↦log|t−s| 在 Ω 内 harmonic，所以 harmonic 平均值给 U_{ω₀}(t)=log|t|；连续延到 γ 得源稿第一条边界恒等式。外部平衡测度的势在闭内域上为 log c，故

\[
U_{\omega_0}(t)=\log|t|,\qquad U_{\omega_\infty}(t)=\log c\quad(t\in\gamma),
\]

且 U_{ω∞}(0)=log c。

若 ψ:𝔻→Ω、ψ(0)=0，则 ω₀ 是单位圆 Haar 测度的推前。函数 ψ(w)/w 在单位圆盘内全纯无零；先在半径趋 1 的内圆上取均值，再利用光滑边界的连续延拓取极限。因此

\[
\int\log|t|\,d\omega_0=\log|\psi'(0)|=\log r,
\qquad
\int\log|t|\,d\omega_\infty=U_{\omega_\infty}(0)=\log c.
\]

这里第一式不能把 ψ 本身误作无零 harmonic 函数；除去原点的单零后才得到 log r。

置 μ_*=(ω₀+ω∞)/2，则在整个 γ 上

\[
2U_{\mu_*}(t)-\log|t|=\log c.
\]

对另一有限能量概率测度 μ，令 ν=μ−μ_*。ν 总质量为零，故能量展开中的线性项等于常数 log c 乘 ν(γ)，恰为零。因此

\[
E_{bal}(\mu)-E_{bal}(\mu_*)=I(\nu),\qquad
I(\nu)=\iint\log|s-t|\,d\nu(s)d\nu(t)\leq0.
\]

符号可由 ΔU_ν=2πν 与分部积分核准：

\[
I(\nu)=-\frac1{2\pi}\int_{\mathbb R^2}|\nabla U_\nu|^2\,dA\leq0.
\]

对光滑近似先证此式再取能量极限即可；总质量为零保证无穷远边界项消失。能量为 −∞ 的 μ 不改善最大值。该公式亦说明有限能量情形只有 ν=0 可取等，所以 μ_* 确为唯一最大测度。

三个相互作用能量为

\[
I(\omega_0)=\log r,\qquad
I(\omega_0,\omega_\infty)=\log c,\qquad
I(\omega_\infty)=\log c.
\]

从而

\[
E_{bal}(\mu_*)
=\frac{\log r+3\log c}{4}-\frac{\log r+\log c}{2}
=\frac14\log\frac cr.
\]

源稿的 1/4 因子正确。另对零质量测度 ω₀−ω∞ 使用同一符号，得到 log r−log c≤0，因此 c≥r 的附带结论也成立。原点为圆心的圆有 c=r。

## 4 Tensor Fekete 比较没有额外主项

在 γ 上取 u_k 的 n 个 Fekete 点，在 S¹ 上取 v_j(z)=z^{-(J+j)} 的 n 个 Fekete 点，记两组评值矩阵为 U、V。它们均可逆；γ 上 n 个不同非零点已使 Laurent Vandermonde 非零。

单位圆上的公共因子 z^{-J} 模为 1，而各行的模也为 1。Hadamard 给 |det V|≤n^{n/2}，n 次单位根达到等号，因此 Z_D=n^{n/2}，不依赖 J。

在 n² 个张量网格点处，完整 dual 评值矩阵为 U⊗V（至多有行列排序符号），故

\[
t_g\geq|\det(U\otimes V)|=T_D^n Z_D^n.
\]

每组 Fekete cardinal 函数在各自 compact 上均有绝对值≤1，这是用任意点替换相应节点的 determinant 比值。张量 cardinal 基在 γ×S¹ 上亦逐项≤1；其 N×N 评值 determinant 的绝对值由 Hadamard 不超过 N^{N/2}。

从原 tensor 基到 tensor cardinal 基的变换 determinant 绝对值为 (T_DZ_D)^{-n}。故准确得到

\[
t_g\leq N^{N/2}(T_DZ_D)^n.
\]

因此 log t_g=n log T_D+O(D²log D)。结合上一节极限及 DN=D(D+1)²，

\[
\frac{2n\log T_D}{DN}=\frac{D}{D+1}\frac{2\log T_D}{D^2}
\longrightarrow\frac14\log\frac cr,
\]

证明源稿 (DualLimit)。没有使用归一化未经核准的多变量 product capacity 公式。

## 5 原 CT 下界与必要畸变

对 (Cross) 取 log、乘 2 并除 DN，得

\[
\frac{2\log t_f}{DN}
\geq\frac{2\log C_D}{DN}-\frac{2\log t_g}{DN}
+\frac{2\log N!}{DN}-\frac{2\log m_\gamma}{D}.
\]

固定 γ 给 log m_γ=O(1)，而 log N!=O(D²log D)。输入已审 log C_D/D³→C(L,κ) 及本审的 dual 极限，即得

\[
\liminf_{\substack{D\to\infty\\D\in2\mathbb N}}\frac{2\log t_f(K_{CT}(\gamma))}{DN}
\geq2C(L,\kappa)-\frac14\log\frac{c_\gamma}{r_\gamma}.
\]

因此若该固定轮廓的归一化 CT log Vandermonde 有非正的领先值（甚至仅有非正的 liminf），必有 log(c_γ/r_γ)≥8C(L,κ)，即源稿 (Necessary)。这是必要条件，既不说明满足它足够，也不说明原 CT 容量等于这个下界。

## 6 范围与圆轮廓新 minor 的区分

本稿的 dual 张量结构依赖所有 j 共用 h=D/2，因此只审定偶数 D 的这一构造。固定 γ 也是渐近输入；若取 γ_D，逐 D 的 Cross 仍成立，但 dual 极限的一致性和 log m_{γ_D}=o(D) 必须另证。联合域包含 CT 像仅传递相同下界，不能消去主嵌入或有限处 content 的贡献。

另对所询问的独立圆轮廓推论作口径核准：选择 h_j=j 时，Σ_{j,k}(k−j)=0，Pascal 参数为 b_j=2J+j≥0、c_j=(L−2)(J+j)+j≥0，故任意整数 J≥0 的有限 D、全半径下界均有效。固定 L、J/D→κ≥0 的新积分参数为 b=2κ+y、c=(L−2)κ+(L−1)y；y>0 时 b,c>0，因而新 D³ 常数严格正。

但该选择给 dual 基 t^{j-k}z^{-(J+j)}，它与本稿 h 固定的简单 tensor 基不同。上述圆轮廓新常数不能直接替换本稿的 C(L,κ)，也不能借本稿的 1/4 log(c/r) 畸变项自动推出其非圆版本。本审未作这种替换。

**最终审定：源稿 (Cross)、(Energy)、(Distortion)、(DualLimit)、(NC) 和 (Necessary) 在既定范围内全部成立。** 原主嵌入容量、同一矩阵真实 arithmetic content 和全 norm 严格阈值仍待另行结算。

## 7 审定状态版终读与冻结

2026-10-01。终版源 SHA-256 为 `64f58c3bac5fb9e5c517558244a3768c253eab535ddbc88b31bed1bed281925c`。读取终源后，将唯一首段状态串“独立新稿，已独立审定通过，见 BROWN_CT_NONCIRCULAR_DISTORTION_REVIEW_ZH.md。”逆替换为“独立新稿，待审。”，SHA-256 精确恢复初审值 `8fd676ae7d701681e80f90e1bf2ee3b3c45b9e5d90acc2d78ae394a449b6d59a`。

因此数学正文逐字未改；本审通过结论和固定 γ、偶数 D 的适用范围全部保持，状态终读通过，审读冻结。
