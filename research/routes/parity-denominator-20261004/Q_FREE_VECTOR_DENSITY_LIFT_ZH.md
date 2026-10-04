# 将关系系数 q 完全移出内部行列式的正矩阵密度提升

2026-10-03。新正向构造；由原 Mellin 源直接推出。固定 q 的高度不再出现在内部维数阶的费用中。尚未取得 11.82836… 的成功分母预算。

## 1. 固定源与固定正矩阵密度

K 为既有全实数域，r=[K:Q]，原关系方向 q∈Z^r\{0}。写各单位方向的源与周期为
\[
 G_i(t)=P_i(t)/(1+t^h),\qquad \xi_q=\sum_{i=1}^r q_i\xi_i.
\]
各 P_i∈O_K[t]、deg P_i<h。选固定正有理 B_i，使全部实嵌入与 t∈[0,1] 满足 |σG_i(t)|≤B_i。例如既有 Field.bound 对 P_i 系数绝对界求和即给 B_i。固定整数
\[
 C=1+\left\lceil\sum_iB_i\right\rceil,\qquad m=r+1.
\]
定义 m×m 实对称矩阵值密度
\[
 \boldsymbol\rho(t)=C I_m+\sum_{i=1}^rG_i(t)(E_{0i}+E_{i0}). \tag{1}
\]
它在每个嵌入的特征值为 C（重数 r−1）及 C±sqrt(Σ_i(σG_i)^2)，故
\[
 I_m\le\sigma\boldsymbol\rho(t)\le(2C-1)I_m. \tag{2}
\]
这里 C、ρ 都只依赖原 conductor/source basis，**完全不依赖 q**。没有加入扩域或平方根系数。

令 v_q=(1,q_1,...,q_r)^T∈Z^m。直接计算
\[
 v_q^T\boldsymbol\rho\,v_q=C(1+\sum_iq_i²)+2\sum_iq_iG_i. \tag{3}
\]
所以原关系的正负系数都由交叉项实现；不需要把 q_i 当作非负平方。

## 2. 真正辅助数与唯一关系

对向量值多项式使用 Gram 内积
\[
 \langle f,g\rangle_\sigma=\iint f^T\sigma\boldsymbol\rho(xy)g\,dxdy.
\]
边界取 v_q b_j，其中
\[
 b=(1,x^M,...,x^{Mk},y^M,...,y^{Mk}),\quad s=2k+1.
\]
内部可选下列任一空间：

1. 原 parity radical 的全部 m 个分量
2. 连续内部 R(xy)K[x,y]_{\deg_x,\deg_y<n} 的全部 m 个分量，其中 R=1+t^h、n=Mk+h+1

边界各坐标指数为 M 的倍数，所以每个源的边界周期符号仍是旧 J；没有引入权一 η 周期。由 (3)，所有非代数项恰为
\[
 2\xi_q J.
\]
交叉矩、内部矩的权分别为
\[
 \boldsymbol V=R\boldsymbol\rho=C R I_m+\sum_iP_i(E_{0i}+E_{i0}),\qquad
 \boldsymbol W=R²\boldsymbol\rho=R\boldsymbol V, \tag{4}
\]
均为整系数矩阵多项式。

因此完整真实 Gram = A_q^0+2ξ_q E，内部 D **固定而与 q 无关**，且无条件全实正定。定义 Γ_q=det A_q^0、Δ=detD、b_q=Γ_q/Δ，则
\[
 \sigma b_q=\det(S_{q,\sigma}-2\xi_{q,\sigma}J). \tag{5}
\]
只在指定嵌入假定原关系 ξ_q=0，得到 b_q=det S_{q,id}>0。其它嵌入仍可有非零周期。

## 3. 解析改进完整保留

把冻结 Jacobi 试探多项式 p_j 乘以固定向量 v_q。其边界仍是原首一三角基，且内部修正落在全部 m 分量允许空间中。由 (2)，
\[
 \|v_qp_j\|_\sigma²\le(2C-1)\|v_q\|²\iint|p_j|².
\]
所以在原关系假设下仍有
\[
 \log |b_q|\le-(8\log2+2\pi)k²+O_M(k\log(k+1))+s\log\|v_q\|². \tag{6}
\]
固定 q 时最后一项仅 O_q(k)，不含 k²log height(q)。其它嵌入用同一向量 trial 与 |2ξ_{q,σ}| 固定界，仍只有 O_{M,q}(k) 费用。

Γ_q 对 q 的总次数至多 2s。严格理由：固定 D 后 Schur 的每个条目关于 v_q 是二次式，det Schur 的次数≤2s；乘回固定 Δ 不改变次数。不能仅按扩维完整矩阵阶数粗估次数。

## 4. 完整 q-free 二次分母上界

选连续内部。令 H=H_n⊗H_n⊗I_m、Q=H^{-1}D，d=M。沿用末列整性证书，令
\[
 \ell=\binom{2n}{n}\prod_{t=1}^{d-1}2(2n+2t-1),\quad
 T=B_d\otimes B_d\otimes I_m,
\]
其中 B_d 的末 d 个对角元为 ell、其它为1。于是 Q T 整，且
\[
 E=\det T=\ell^{2dmn},\qquad U=\det(QT)\in O_K\setminus\{0\}.
\]
U 与 E 均不依赖 q。

因为 V v_q b_j 的每个变量次数<n，H^{-1}cross 本身整。令 a=lcm(1,...,2n−1)^2，完整矩阵按前稿的方法仅清上方 s 行，就有某个 Z_q∈O_K 满足
\[
 \boxed{b_q=Z_q/(a^sU)}. \tag{7}
\]
故同一固定理想 (a^sU) 可以清掉**所有整数关系方向 q** 的辅助数；不仅是逐个 q 另有某个分母界。

若全部 σ 下 W_σ≤B_σI_m，可取 B_σ=4(2C−1)。由 Gram 比较，detQ_σ≤B_σ^(mn²)，因此
\[
 \log N\mathfrak d_K(b_q)
 \le2rs\psi(2n-1)+2rdmn\log\ell+mn²\sum_\sigma\log B_\sigma. \tag{8}
\]
特别
\[
 \log N\mathfrak d_K(b_q)
 \le\left[\frac{8r}{M}+4rdm\log2+m\sum_\sigma\log B_\sigma\right]n²
       +o_M(n²), \tag{9}
\]
对所有 q **统一**。这里 ψ 的素数定理误差只记 o(n)，不声称 O(log n)；逐阶式 (8) 无此问题。每个新分子素数、每个分裂素理想都已经包含在 U 中。

这里内部维数为 mn²，因而 m=r+1 的代价绝非免费，已在 (8)–(9) 完整保留。

## 5. 统一分母预算有一个必须保留的无条件基准

这里需要比“当前常数过大”更明确的范围限制。虽然关系候选只取 q≠0，任何清掉**全部**非零整数 q 的分母理想，也必清掉 q=0。令 P(t)=b_(t e_1)，deg P≤2s，则有限差分直接给整系数恒等式

    P(0)=Σ_(j=1)^(2s+1) (−1)^(j+1) binom(2s+1,j) P(j).

在 q=0 时 v=(1,0,...,0)，全部嵌入的边界 period 都恰为0。因此 b_0 无条件全正，且每个嵌入都满足同一 Jacobi 小值界。非零整数范数遂给

    log N d_K(b_0) ≥ r(8log2+2π)k²−O_M(klog(k+1)).

所以最优统一分母理想也有这个下界；**不能**企图把 (7) 的统一 U 上界压到选定单嵌入的 (8log2+2π−ε)k²，然后直接宣布成功。上述 obstruction 不依赖显示 clearer 是否粗糙。

仍开放的是每个指定非零 q 的额外 joint-ideal 抵扣：它可比统一理想小，不受这条统一基准直接排除。完整 Newton/value-content 的精确理想公式见另稿。

## 6. 其它边界

- (9) 的显式主常数目前大于 (8log2+2π)/M²，不能与 (6) 拼出矛盾
- 此构造不是原冻结 parity Γ/Δ 的规范化：它改成固定矩阵值密度并扩大内部
- q-free 不等于实际 Δ 的新素数自动消失；(7) 对它们作了完整上界，未证明更强 joint-ideal 抵扣
- 某种坐标行混合后的更精细 Smith/Fitting 界仍可改善 (8)，但必须对同一个 b_q 证明

新可用输入是：关系向量的全部算术高度被限制在边界层，内部危险行列式变成一个固定的、与 q 无关的序列。下一步若使用该族，须估计指定 q 的共同理想；仅进一步压价“覆盖所有 q 的统一 clearer”无法赢得目标预算。

## 7. 审核与来源

构造 (1)–(6) 已由独立数学线逐项核对：星形矩阵正性、周期系数2、权一周期排除、固定数域、向量试探及扩维代价均通过。末列清分母来自同目录的直接 Legendre 推导。完整 (7)–(9) 与小型矩阵核验另行审读，不把它们写成原猜想突破。
