# 实际全 wedge 的 Legendre–Jacobi tail 上界：严格省下 8 log 2

2026-10-04。对冻结的整数 Jacobi 小内部族，k≥2，实际内部维数 d=s=2k+1。本文不换辅助数、不删内部列、不动高 prime，也不以“小扰动不改变最小奇值”为前提。主结论是

\[
 \boxed{\log|N_{\mathbf Q(\sqrt3)/\mathbf Q}\det D|
 \le (2C_J-8\log2)k^2+O_q(k\log(k+1))
 =(8\log2+4\pi)k^2+O_q(k\log(k+1)).}
\]

这里 \(C_J=8\log2+2\pi\)，显式严格改进 \(\eta=8\log2=5.5451774444\ldots\)，新实际 determinant 的二次费用为 \(18.1115480588\ldots\)。常数的全精度数值以随附检查 JSON 为准。这里的 Legendre 变换只是对**同一组实际函数**的实 Archimedean 估计；没有对算术 denominator 作未经证明的换基抵扣。

## 1. 记号及实际误差

沿用冻结文件 `../INTEGER_JACOBI_COMMON_INTERIOR_ZH.md` 的 X=x^6、Y=y^6，写 z=X²=x^12、w=Y²=y^12。两个实嵌入的真实密度均满足 \(0<\rho_\sigma\le A_q\)。

定义
\[
 d_m=\begin{cases}1&m=0,\\2^{2m-1}&m\ge1,\end{cases}\qquad
 \lambda_{K,m}=d_mV_{2(K-m),4m},\quad0\le m\le K.
\]

实际 plus 用 K=k、minus 用 K=k−1。设
\[
 h_m^\pm=g_m^\pm/\lambda_m^\pm=\beta_m^\pm-e_m^\pm,
 \qquad e_m^\pm=P_m^\pm/\lambda_m^\pm.
\]

冻结的真实点态界给
\[
 \|e_m^+\|_\infty\le\sqrt{k+1}/\lambda_{k,m},\qquad
 \|e_m^-\|_\infty\le\sqrt{k+1}/\lambda_{k-1,m}.
 \tag{1}
\]

我们会直接控制完整变换后的 (1)，没有令误差为零。

## 2. 一个全 tail 下界，不需要 λ 对 m 单调

记
\[
 C_{K,u}=\binom{K+u}{K-u}\binom{2u}{u}
        ={(K+u)!\over(K-u)!(u!)^2}.
\]

**引理。** 对所有整数 \(0\le m\le u\le K\)，
\[
 \boxed{\lambda_{K,m}\ge\tfrac12 C_{K,u}.} \tag{2}
\]

证明：置 M=K−m、v=u−m、B=K−u=M−v。整数 Jacobi 正和是
\[
 V_{2M,4m}=\sum_{i=0}^{2M}\binom{2M}{i}2^i
                   \binom{2M+4m}{2M-i}.
\]

只取 i=2v，该项合法，因为 0≤v≤M。第一、第二部分满足
\[
 \binom{2M}{2v}\ge1,\qquad d_m2^{2v}\ge\tfrac12 4^u
                           \ge\tfrac12\binom{2u}{u}.
\]

最后的 binomial 为 \(\binom{2K+2m}{2B}\)。将其底层集合拆为大小 K+u 和 K+2m−u=B+2m 两部分，Vandermonde 中“各取 B 个”的一项给
\[
 \binom{2K+2m}{2B}
 \ge\binom{K+u}{B}\binom{B+2m}{B}
 \ge\binom{K+u}{K-u}.
\]

相乘即得 (2)。包含 m=0、u=K、K=0，且不假设任何 λ 单调性。

## 3. β 到原单项式边界的精确逆变换

记 \(S_l=z^l+w^l\)、\(A_l=z^l-w^l\)，A_0=0。真实 sparse boundary 是
\[
 \beta_0^+=1,\quad \beta_l^+=S_l\ (l\ge1),\qquad
 \beta_0^-=A_1,\quad\beta_m^-=A_{m+1}-A_{m-1}\ (m\ge1).
\]

因此，不借助商环再次替换原多项式，精确有
\[
 A_l=\sum_{m\in\mathcal M_l}\beta_m^-,\qquad
 \mathcal M_l=\{l-1,l-3,\ldots\}\cap\mathbf Z_{\ge0},
 \quad|\mathcal M_l|=\lceil l/2\rceil. \tag{3}
\]

把**同样的**线性变换应用于实际 h，得到
\[
 \widehat h_0=h_0^+=1-\widehat e_0,
\]
\[
 \widehat h_l^z={1\over2}\left(h_l^++\sum_{m\in\mathcal M_l}h_m^-\right)
       =z^l-\widehat e_l^z,
\quad
 \widehat h_l^w={1\over2}\left(h_l^+-\sum_{m\in\mathcal M_l}h_m^-\right)
       =w^l-\widehat e_l^w. \tag{4}
\]

(3) 的 minus 递推是整幺模的。每一对 (S_l,A_l) 到 (z^l,w^l) 的 determinant 绝对值为 1/2，所以整个实际列变换 determinant 绝对值正好 \(2^{-k}\)。

## 4. 转到 shifted Legendre 后，完整实际列仍只有多项式范数

取不作正交归一化的 shifted Legendre
\[
 L_n(t)=P_n(2t-1)=\sum_{l=0}^n(-1)^{n-l}C_{n,l}t^l,
 \quad |L_n(t)|\le1\quad(0\le t\le1). \tag{5}
\]

系数公式由 \(L_n(t)=\frac1{n!}\frac{d^n}{dt^n}[t^n(t-1)^n]\) 直接展开得到。对每一固定 l，C_{n,l} 随 n≥l 单调不减，故 n≤k 时 C_{n,l}≤C_{k,l}。

对 (4) 作 (5) 的**完整实际列**变换，写
\[
 F_n^z=\sum_{l=0}^n(-1)^{n-l}C_{n,l}\widehat h_l^z
       =L_n(z)-\mathcal E_n^z,
\]

w 同理，l=0 使用共同的 \(\widehat h_0\)。

plus 部分：由 (2) 取 K=k、m=u=l，
\[
 {C_{n,l}\over\lambda_{k,l}}\le2\quad(1\le l\le n).
\]

minus 部分：在 (3) 的每一项 m≤l−1，取 (2) 的 K=k−1、u=l−1，得到
\[
 {C_{n,l}\over\lambda_{k-1,m}}
 \le2\,{C_{k,l}\over C_{k-1,l-1}}
 =2\,{(k+l)(k+l-1)\over l^2}. \tag{6}
\]

这里的精确 ratio 也包含 l=k 和 l=1；没有丢掉最末列或倒数第二列。

令 H_k=Σ_{l=1}^k 1/l。由 (1)、(3)、(4)、(6)，加上 l=0 的单独项，统一有
\[
 \|\mathcal E_n^{z,w}\|_\infty
 \le\sqrt{k+1}\left[1+n+
       \sum_{l=1}^n\lceil l/2\rceil{(k+l)(k+l-1)\over l^2}\right]
 \le T_k:=\sqrt{k+1}[1+k+4k^2H_k]. \tag{7}
\]

故包括常数列 \(F_0=\widehat h_0\) 在内，全部 s=2k+1 列满足
\[
 \|F\|_\infty\le1+T_k,\qquad
 \|F\|_{L^2(\rho_\sigma)}^2\le A_q(1+T_k)^2. \tag{8}
\]

重要的是，(7) 没有使用任何“P 相对 β 在最小奇值方向可忽略”的说法。它直接逐项支付真实 P 的误差，依赖的是精确 Jacobi normalization 对 Legendre 系数的 tail 支配。

## 5. 完整 determinant 的精确变换与有限阶上界

记
\[
 \Lambda_k=\prod_{m=0}^k\lambda_{k,m}
            \prod_{m=0}^{k-1}\lambda_{k-1,m},\qquad
 Q_k=\prod_{n=1}^k\binom{2n}{n}.
\]

第一步 g→h 的列 determinant 为 \(\Lambda_k^{-1}\)。第二步 h→单项式实际列的 determinant 为 \(2^{-k}\)。第三步转到 [1,L_1(z),…,L_k(z),L_1(w),…,L_k(w)] 的 leading coefficient determinant 为 \(Q_k^2\)。共享常数列不会改变这个三角 determinant。

因此，若 G_F,σ 为 (8) 中实际 F 的 Gram，严格有
\[
 \boxed{\det D_\sigma=\Lambda_k^2\,4^k\,Q_k^{-4}\det G_{F,\sigma}.} \tag{9}
\]

Hadamard 仅在真实 F 上使用；从 (8)、(9) 得到对两个嵌入同时有效的有限阶证书
\[
 \boxed{\log|N\det D|
 \le4\log\Lambda_k+2k\log4-8\log Q_k
          +2s\log A_q+4s\log(1+T_k).} \tag{10}
\]

式 (9) 是 Archimedean 等式，不是声称 \(Q_k\) 可以作为某个未核算术 numerator 的额外整除因子。

## 6. 二次主项及边界

冻结的归一化渐近是
\[
 \log\Lambda_k=(C_J/2)k^2+O(k\log(k+1)).
\]

中央 binomial 的初等界 \(4^n/(2n+1)\le\binom{2n}{n}\le4^n\) 给
\[
 \log Q_k=(\log2)k^2+O(k\log(k+1)).
\]

又 \(\log(1+T_k)=O(\log(k+1))\)。代入 (10) 即得题首同一实际 detD 的上界。

若只把本定理代入原先完整 all-prime estimate，保留原来的 C_k、ell_k 计费不变，则冻结的 335.6567255… 上界降至
\[
 [312+2C_J-8\log2]k^2+o_q(k^2)
 =[312+8\log2+4\pi]k^2+o_q(k^2)
 =330.111548\ldots\,k^2+o_q(k^2).
\]

这仍不是原猜想的正预算，也不包括其它文件若另证的共同因子抵扣。与 primitive index 仅次二次的结论完全相容：此处改进来自真实整体 wedge 的 Archimedean 估计，并非 primitive 饱和。

## 7. 检查范围

随附 `check_legendre_tail.py` 只做符号 ratio 恒等式、变换 determinant 幂次恒等式及常数的直接核算，运行固定在 core3；不扫 k、素数或数值奇值。全阶结论来自以上 Vandermonde 正项、准确 inverse recurrence 及 determinant 恒等式。
