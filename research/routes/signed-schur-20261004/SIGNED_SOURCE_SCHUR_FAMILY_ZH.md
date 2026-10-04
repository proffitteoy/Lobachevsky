# 按符号分开固定源：齐次 Schur 辅助族与四次内部权

2026-10-03。新构造，独立于上一 star 提升。这里只证明实际辅助数、真正分母上界和旧解析增益的兼容性；成功常数仍未取得。

## 1. 每个源本来只有一个二次分母

固定 M=2h，θ=2π/M，K 为原全实 cyclotomic 数域。源方向 i 遍历既有 I_M，源个数记 ℓ（在原问题中 ℓ=[K:Q]）。令
\[
 t_i=2\cos(i\theta),\quad u_i=\sin(i\theta)/\sin\theta,
 \quad Q_i(t)=1-t_i t+t².
\]
这些系数均属于 O_K。原源的几何级数严格给出
\[
 G_i(t)=\sum_{n\ge1}u(in)t^{n-1}=u_i/Q_i(t). \tag{1}
\]
因为 i 为奇单位，Q_i(t) 整除 R(t)=1+t^h；商在 O_K[t] 中。每个实嵌入下 Q_i 在 [0,1] 严格正，因为相应根是非实单位根，不是1或−1。

固定符号 ε_i∈{±1}。选择只依赖 M,i 的整数 C_i，使全部嵌入上 |G_i(t)|≤C_i−1，定义
\[
 \rho_i(t)=C_i+\varepsilon_i G_i(t),\quad
 1\le\sigma\rho_i(t)\le A_i:=2C_i-1. \tag{2}
\]
这些密度不依赖关系系数的大小。若 q_i=0，其符号可任取；仅需有限个符号模式。

**N12 的明确选择。** Q_1=1−√3t+t²、Q_5=1+√3t+t²，u_1=u_5=1，非平凡共轭交换两者。Q_1 在[0,1]的最小值1/4，Q_5≥1，所以每个 G_i 在所有实嵌入的最大值为4。C_i=5、A_i=9 可统一用于任意符号。

## 2. 单源固定内部及共同边界

令 L=Mk、s=2k+1，仍用原边界
\[
 B=(1,x^M,...,x^{Mk},y^M,...,y^{Mk}).
\]
对每个源 i，内部取
\[
 Q_i(xy)\,K[x,y]_{\deg_x,\deg_y<n},\qquad n=L+3.
\]
其交叉和内部权分别为
\[
 V_i=Q_i\rho_i=C_iQ_i+\varepsilon_i u_i,\quad
 W_i=Q_i²\rho_i=C_iQ_i²+\varepsilon_i u_i Q_i. \tag{3}
\]
故次数至多2与4，系数整。每个 D_i 都无条件全实正定。

边界模 Q_i 线性无关：在 xy=ζ_M^{±i} 上，y^{Ma}=x^{-Ma}，得到独立 Laurent 单项式。因此单源完整 Gram 确为 n²+s 维。

记其已去掉唯一 ξ_i 周期的代数矩阵为
\[
 A_i^0=\begin{pmatrix}B_i&C_i^{\mathrm{cross},T}\\C_i^{\mathrm{cross}}&D_i\end{pmatrix},\qquad
 T_i=B_i-C_i^{\mathrm{cross},T}D_i^{-1}C_i^{\mathrm{cross}}.
\]
为免与整数 C_i 混淆，下文将交叉块简称 E_i。真实 Schur 满足
\[
 S_{i,\sigma}=\sigma T_i+\varepsilon_i\xi_{i,\sigma}J>0,
 \qquad J²=I_s. \tag{4}
\]
边界仍是 M-step，所以不会出现权一 η 周期。内部/cross 的代数性则直接来自 (3)，不要求其指数仍为 M-step。

## 3. 真正关系辅助数：正组合，而不是 star 向量

对原整数方向 q≠0，取 ε_i=sign(q_i)、w_i=|q_i|≥0。定义
\[
 b_{w,k}=\det\left(\sum_{i=1}^{\ell}w_i T_i\right)\in K. \tag{5}
\]
由 (4)，
\[
 \sigma b_{w,k}=\det\left(\sum_i w_iS_{i,\sigma}
               -\xi_{q,\sigma}J\right). \tag{6}
\]
在指定嵌入假定原关系 ξ_q=0，则
\[
 b_{w,k}=\det\left(\sum_iw_iS_{i,id}\right)>0. \tag{7}
\]
只需要 w 不全零。没有把其它嵌入的周期也设为零。

所有运算实际都在 K 中。一个完全代数的 block determinant 表示是
\[
 \mathcal A_w=
 \begin{pmatrix}
   \sum_iw_iB_i&w_1E_1^T&\cdots&w_\ell E_\ell^T\\
   E_1&D_1&&0\\
   \vdots&&\ddots&\\
   E_\ell&0&&D_\ell
 \end{pmatrix},\qquad
 b_{w,k}=\frac{\det\mathcal A_w}{\prod_i\det D_i}. \tag{8}
\]
虽然该 block matrix 不对称，Schur 恒等式严格成立。正性只用 (7) 中的对称正矩阵和，而不把非对称矩阵直接叫作正定。也可在实数中用 √w_i 对角相似得到 Gram 表示，但不需要扩数域或为 √w_i 另付分母。

## 4. Jacobi 二次负项仍保留

冻结 Jacobi 试探的边界修正均为 R(xy)p。由于 Q_i|R，且旧内部 p 的每变量次数≤L-h，改写后的 (R/Q_i)p 每变量次数≤L-2<n。因此同一组试探同时合法于全部 i 的内部。

加权正内积的每个 trial 范数至多 (Σ_iw_iA_i) 倍无权范数。于是指定关系下
\[
 \log b_{w,k}\le-(8\log2+2\pi)k²
    +O_M(k\log(k+1))+s\log\left(\sum_iw_iA_i\right). \tag{9}
\]
q 的固定高度只出现在 O(k) 边界费用。其它嵌入仍用旧 tail trial 与 |ξ_qσ| 界，费用 O_{M,q}(k)。没有因合并 ℓ 个源而把解析负项乘 ℓ。

## 5. 全部新素数均计入的固定分母式

设 r=[K:Q]，d=4，n=Mk+3。令 H=H_n⊗H_n，Q_i^*=H^{-1}D_i（星号只是区分二次多项式 Q_i）。使用连续 Hilbert 末列证书，置
\[
 \lambda_n=\binom{2n}{n}\prod_{t=1}^{3}2(2n+2t-1),\quad
 T=B_4\otimes B_4,
\]
B_4 的末4列乘 λ_n，其余不乘。每个 Q_i^*T 整，定义
\[
 U_i=\det(Q_i^*T)\in O_K\setminus\{0\},
 \det T=\lambda_n^{8n}.
\]
由于 V_i b_j 每变量次数≤L+2=n-1，H^{-1}E_i 本来整。取
\[
 a_n=\operatorname{lcm}(1,...,2n-1)^2.
\]
把 (8) 左乘 diag(I_s,H^{-1},...,H^{-1})，再把顶部 s 行乘 a_n、每个内部列块右乘 T，即得到整矩阵。故某个 Z_w∈O_K 满足
\[
 \boxed{b_{w,k}=\frac{Z_w}{a_n^s\prod_iU_i}}. \tag{10}
\]
其顶部 s 行关于 w 线性，其余行固定，因此 Z_w 是 w 的齐次 s 次整系数多项式。分母完全不依赖 w 的大小，只依赖固定符号模式。新增 U_i 分子素数、所有分裂支、κ/系数等固定因子均没有遗漏。

若 W_iσ≤B_iσ，可取例如 B_iσ=16A_i，因为 Q_iσ≤4。由 Gram 比较，逐阶有
\[
 \log N\mathfrak d_K(b_{w,k})
 \le 2rs\psi(2n-1)+8r\ell n\log\lambda_n
      +n²\sum_{i,\sigma}\log B_{i,\sigma}. \tag{11}
\]
特别固定 M 时
\[
 \log N\mathfrak d_K(b_{w,k})
 \le\left(\frac{8r}{M}+16r\ell\log2+
       \sum_{i,\sigma}\log B_{i,\sigma}\right)n²+o_M(n²). \tag{12}
\]
这是实际完整上界，虽仍未小于 (8log2+2π)k²，却把每个内部权的 d=M 改成了 d=4，并去掉 star 的额外一个分量。

## 6. 与零方向基准的区别及剩余任务

本族是齐次的：b_{0,k}=0，不能拿它作无条件全正的小辅助数。各坐标方向只有单一非零 period ±ξ_i；在指定原嵌入下 ξ_i>0 可由 (1) 的正被积函数直接看出。所以此前 star 构造的 q=0 基准及坐标轴版本在这里均不产生已知的全嵌入小值。

这只是排除那一条具体的统一分母障碍，**没有**证明新的统一分母已足够小，也不预先假定 ξ_i 在数值上无其它关系。若后续得到对 (10) 的更强共同理想抵扣，必须仍针对本族同一个实际辅助数。

当前严格剩余目标，是在各固定符号模式下控制
\[
 \mathfrak d_K(b_{w,k})
 =(a_n^s\prod_iU_i)\,(a_n^s\prod_iU_i,Z_w)^{-1}
\]
或它的可用上界，使其低于 (9) 的真实门槛。仅有 (12) 的粗主常数还不够。

## 来源

单源矩与 period 符号来自冻结原 Mellin/parity 接口；解析率使用冻结齐次 Jacobi 定理。连续 Hilbert 末列整性及完整 Schur 清分母已在上一新包独审。本稿的新内容是符号固定的独立源正组合、非对称 K-block 的精确表示、齐次零方向退化，以及二次源分母所带来的四次内部权。
