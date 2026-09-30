# 混合 neutral forcing 的全参数 rank 2：独立审稿

相关：[有理cocycle下降](EISENSTEIN_RATIONAL_COCYCLE_DESCENT_ZH.md)、[mixed rank2](EISENSTEIN_MIXED_NEUTRAL_RANK_ZH.md)、[mixed曲面](EISENSTEIN_MIXED_STABILIZER_SURFACE_ZH.md)、[原blind族Euclidean算法](EISENSTEIN_EUCLIDEAN_BLIND_REDUCTION_ZH.md)、[保留γ的zero-cusp修复](EISENSTEIN_ZERO_CUSP_NEUTRAL_REPAIR_ZH.md)。各稿有对应独立审定。

2026-09-30。全文通过。[EISENSTEIN_MIXED_NEUTRAL_RANK_ZH.md](EISENSTEIN_MIXED_NEUTRAL_RANK_ZH.md) 源 SHA256：`b6ac712cef4eef681fb45607813cb2ca626745776ffca6696c7e8a334dae3cbf`。

本审稿逐式核对原 period 系数、完整两坐标、非稀疏 q 首项和最终 primitive jet；没有由起始零 period 或有限参数非零推出最终结论。

## 1. 实际群与 Mellin 适用范围

Bertrand 给 \(M<d<2M\) 的素数，故 d 为奇数、与 N=4M 互素，且 N>2d。原 blind 矩阵、\(C=LH\)、\(H=2d^2\)、\(L=2Nd\) 的 determinant 和同余条件正确。

对 root-order L，原 Mellin 证明所需的是 \(L\mid C\)、\(C/L\) 为偶数、\(a,D\equiv1\pmod L\)。这些条件保证两个 Hurwitz 极点的同样消除与同一方向的 Abel 项。forcing 模性来自 \(\Gamma_1(L)\cap\Gamma_0(2L)\)，而不是错误援用 \(\Gamma(4L)\)。原 γ 与 \(\gamma^{(n)}\)（下左项 2L）都满足所需条件。

因此每条 U 的两个坐标确为两尺度 R 的差，V 为其二阶差分。原 c 方向的 v 由已审有理 cocycle 算法精确得到，新增根的无条件 distribution 不改变原 \(\eta_c\)。

## 2. 二阶差分的局部三角和

从周期 B₂ 的分段二次式与 \(T_{C-k}=-T_k\) 得到稿中 prefix 公式，再对 j 作二阶差分，恰留下
\[
 \frac4C\sum_{r=-H+1}^{H-1}(H-|r|)T_{jH+r}.
\]
\(H\) 偶数，三角权重的交错常数和与交错一次和均为零。

第二坐标的逆参数模 H 为 \(p=2ds-1\)，且 \(p^{-1}\equiv-2ds-1\pmod H\)。对 \(j=\lfloor kN/d\rfloor\)、\(k=1,2\)，分数自变量为
\((pr+k)/H+(r-2dt_k)/C\)。N>2d 给误差严格小于 \(1/H\)，所以只有两个整数边界位置可能变化。

注意基准这里使用 \(\{x\}-1/2\) 在整数点的值 −1/2，而非将它误当成整数点取零的 sawtooth。实际自变量不在整数点；在两个临界位置，正侧与负侧分别给 0 和 +1 的 fractional-part 修正。这样基准交错周期和为 \(-(-1)^kH/2\)，负侧修正权重为 \((-1)^kr_0\)，得到
\[
 S(1,k)=(-1)^k(H/2-k),\quad
 S(p,k)=(-1)^k(2dt_k+k-H/2).
\]
原稿计算正是这个规范，未漏掉半整数修正。

小尺度 C′=2L 时，三个权重为 (1,2,1)，两坐标都给 \(-2/L=-2H/C\)。相减得到
\[
 \operatorname{col}(V_{j_1})=-\frac4C(1,A),\quad
 \operatorname{col}(V_{j_2})=-\frac4C(H-2,B),
\]
其中 \(A=H-2ds-1\)、\(B=2(dt+1)\)。j=1 的原三角和为 −H/2，与小尺度相同，故 V₁ 确在该两坐标核中。

\(A\ge2d-1\)、\(B\le2d(d-1)+2\)，而 \((H-2)(2d-1)>2d(d-1)+2\)，所以 determinant 严格为负。此证明对全部 M 有效，不是有限 d 扫描。

## 3. 精确消去与最终原 period

矩阵 \(W=-4C^{-1}\begin{pmatrix}1&H-2\\A&B\end{pmatrix}\) 可逆。稿中两条有理 λ 公式满足 \(W\lambda=-v\)，符号正确。加入任意 \(\lambda_0V_1\) 不改变该 cocycle。

每条 U、V 的原 \(\eta\) 系数严格为零，故最终 \(G_*\) 的 period 仍为原 \(\eta_c\)，系数为 1；没有在差分操作后杀掉待测目标。\(\eta_c=0\) 时，完整 Q 为零，与 theta 的实际 weight 1 变换合成，得到原 t 坐标下的 scalar 固定性。

## 4. 非稀疏首项与 primitive jet 均保留下来

V_j 的 q 首系数为 \(4i\sin(j\theta)(1-\cos\theta)\)。稿中 λ₀ 的显式下界严格支配原首项和两条已确定修正的绝对值，因此最终 q 首项非零。这里没有借用 generic 选择。

在共同 root-order \(L'=nL\) 的 distribution 展开中，root \(\zeta_{L'}^1\) 的系数恰为
\(n[-2\lambda_0+\mathbf1_{j_1=2}\lambda_1]\)。原尺度项及 V_{j₂} 不能贡献该 residue；λ₀ 的额外界保证该系数非零。因此原 \(\eta_c=0\) 后的最小 primitive 指数为 \(1/L'\)，系数为稿中的 \(2in[-2\lambda_0+\mathbf1_{j_1=2}\lambda_1]\)。theta 的半指数不能抵消它，且 L′ 偶数给精确局部周期 L′。

整数 character \(1-d^2\) 非零且绝对值小于 L′。故这是新混合 forcing 的真实 scalar-stabilizer/Kummer-character escape；不等于原 G_c 的 stabilizer 增大，也不意味着旧生成元的全部对称都被保留。

## 5. 算术与几何成本

合并后的系数在 \(\mathbf Q(\zeta_L)\)，\(\zeta_{nL}\) 只用于 distribution 记账。λ 为有理数，λ₀ 为整数，故只新增固定分母。\(\varphi(8Md)=\varphi(8M)(d-1)\) 以及相对次数上界均正确。

最终 q 首项非零，且合并后的周期 Fourier 系数在避开固定 nL 的素数上满足同样 Frobenius 关系，因此已有 prime-layer 证明适用于整个混合和，得到真实共同率 1。不能沿用纯 dilation 的 \(1/n\) 率。

安全 principal level \(4nL=32Md^3\) 合法；新增 cusp 常数、所有返回 germ 和可填点尚未审定。故两列 rank 与完整 cocycle 消去虽已完成，仍没有现成的更大容量模板或 CDT 能量收益。原 forcing 的任何 blind-family 排除结论也不能用来否定这个扩大的 neutral 空间。
