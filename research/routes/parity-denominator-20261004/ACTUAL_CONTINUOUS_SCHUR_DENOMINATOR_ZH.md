# 同周期连续内部 Schur 商：包含新分子素数的二次分母上界

2026-10-03。新构造；冻结的 parity 商不改。本文确实给一个新的同周期辅助数的**完整**分母上界，且解析门槛保持 8log2+2π。所得显式常数目前过大，尚未达到该门槛。

## 1. 不换边界和周期，只扩大内部

沿用原数域 K、M=2h、原源 G_q(t)=P_q(t)/(1+t^h) 与正密度

\[
 \rho(t)=C+G_q(t),\quad 1\le\sigma\rho\le 2C-1.
\]

取 L=Mk、s=2k+1，原边界为
\[
 B=(1,x^M,\ldots,x^{Mk},y^M,\ldots,y^{Mk}).
\]
令 n=L+h+1，R(t)=1+t^h。新的内部空间为
\[
 R(xy)\,\mathbb K[x,y]_{\deg_x,\deg_y<n}.
\]
它包含原 parity 内部：原内部 p 的 x,y 次数至多 L-h。上述 s 条边界模 R(xy) 仍线性无关，故整个 Gram 的维数为 n²+s。

交叉矩和内部矩分别只有多项式权
\[
 V(t)=R(t)\rho(t)=C R(t)+P_q(t),\quad
 W(t)=R(t)^2\rho(t)=R(t)V(t),
\]
均属于 O_K[t]，次数分别至多 h、d=2h=M。边界块与冻结原构造完全相同。因而完整真实 Gram = A^0+ξ_q E，其中 E 仅支撑边界且等于原 J，J²=I。内部 D 在所有嵌入均严格正。

定义 Γ=det A^0、Δ=det D、b=Γ/Δ。仍有
\[
 \sigma b=\det(S_\sigma-\xi_{q,\sigma}J).
\]
只在指定嵌入假设 ξ_q=0，即有 b=det S_id>0。没有假定其它嵌入的周期为零。

由于内部空间扩大，S_new≤S_parity；冻结的齐次 Jacobi 试探族仍合法。因此
\[
 \log |b|\le -(8\log2+2\pi)k²+O_{M,q}(k\log(k+1))
\]
在该假设下成立。其它嵌入的上界也沿用旧 Schur 控制，仍只有 O_{M,q}(k) 费用。

## 2. 完整矩阵清分母，而非只看 Δ

令 H_n=(1/(i+j+1))，H=H_n⊗H_n，Q=H^{-1}D。使用本目录 `CONTINUOUS_HILBERT_SMALL_COLUMN_CERTIFICATE_ZH.md`：
\[
 \ell=\binom{2n}{n}\prod_{t=1}^{d-1}2(2n+2t-1),\quad
 B_d=\operatorname{diag}(\ell^{1_{j\ge n-d}}),\quad
 T=B_d\otimes B_d,
\]
则 Q T 整，det T=E=ell^(2dn)。令 U=det(QT)∈O_K。

将 A^0 左乘 diag(I_s,H^{-1})，得到
\[
 \mathcal A=\begin{pmatrix}A_B&C_B^T\\H^{-1}C_B&Q\end{pmatrix}.
\]
这里 H^{-1}C_B **本来就是整数矩阵**：其每列是 V(xy)b_j 的双变量正交投影，而每个变量次数至多 L+h=n-1，所以投影不截断，系数直接属于 O_K。这是选择 n=L+h+1 的理由。

置 T_0=2n-1，a=lcm(1,...,T_0)^2。a 清掉上方 s 行所有分母：

- 边界有限矩的部分和与差商，每项是两个不超过 T_0 的整数分母之积
- 交叉矩是 V(xy)b_j 与内部单项式的积分，每个坐标分母也不超过 T_0

所以
\[
 Z=\det\left[\operatorname{diag}(aI_s,I)\,
 \mathcal A\,\operatorname{diag}(I_s,T)\right]\in O_K.
\]
行列式严格给出
\[
 Z=a^s E\,\Gamma/\det H,\quad U=E\,\Delta/\det H,
 \qquad \boxed{b=Z/(a^sU)}. \tag{1}
\]
(1) 包括 U 的所有新分子素数和所有素理想分裂支。无须猜测 Γ、Δ 的 gcd；若继续使用真实共同理想，分母还能下降。Γ=0 时分母为1，以下上界仍成立；在关系假设下 Γ≠0。

## 3. 真正完整的 O(k²) 分母上界

记 r=[K:Q]。由 (1)，
\[
 \log N\mathfrak d_K(b)\le rs\log a+\log|NU|. \tag{2}
\]
因为 0<W_σ≤B_σ（可取 B_σ=4(2C-1)），Gram 比较给 det Q_σ≤B_σ^(n²)。又 U=E detQ，于是
\[
 \log N\mathfrak d_K(b)
 \le 2rs\,\psi(2n-1)+2rdn\log\ell+n²\sum_\sigma\log B_\sigma. \tag{3}
\]
这里 ψ(T)=log lcm(1,...,T)，(3) 是逐阶有效的完整上界。由固定 d 的中央二项式估计与素数定理，
\[
 \log N\mathfrak d_K(b)
 \le \left(\frac{8r}{M}+4rd\log2+
 \sum_\sigma\log B_\sigma\right)n²+o_{M,q}(n²). \tag{4}
\]
等价地，n=Mk+O_M(1) 后，k² 的系数为
\[
 8rM+4rM³\log2+M²\sum_\sigma\log B_\sigma. \tag{5}
\]
这里只用 ψ(T)=T+o(T)，不把素数定理误差擅写成 O(log T)；(3) 仍是无需渐近误差的逐阶有效式。

这与朴素 n² 行全部乘一个 exp(O(n)) 分母所得 O(n³) 不同：仅固定宽度边缘列支付主清分母费用。

## 4. 与目标的距离

(5) 是明确但很粗的上界，远大于 8log2+2π；它不能证明成功，也不能反向证明真实分母必定大。它还是新连续内部商，不能写成原冻结 parity 商已有上界。

它的正向作用是把下一步定位到有限宽边界清分母及 U 的真实共同因子，而不再遗漏所有大于显示 cutoff 的 Δ 分子素数。另稿的矩阵值密度把 q 从 D 完全移出，可消除这里主常数对 q 高度的依赖。

## 来源

- 原周期与 parity/Jacobi 接口：冻结包 `../signed-schur-20261004/foundations/` 的两份主稿及实际构造器
- 单列 Legendre 分母公式：本目录 `CONTINUOUS_HILBERT_SMALL_COLUMN_CERTIFICATE_ZH.md`，直接 Rodrigues 分部积分推导
- 新推导：(1)–(5) 的完整矩阵归一化，特别 H^{-1}C_B 整与全部新素数的显式覆盖
