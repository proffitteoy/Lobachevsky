# 最简符号 Schur 族：正核 1/Q 与 t^h/Q，全部内部仅二次

2026-10-03。这是本目录最简的最终构造。此前常数平移、Beta 多项式两稿均为合法中间版本；下面直接用原源的半周期，既无 C_i，也无额外系数分母。原猜想仍未解决。

## 1. 固定核及符号

M=2h，θ=2π/M，原源为
\[
 G_i(t)=u_i/Q_i(t),\quad u_i=\sin(i\theta)/\sin\theta,\quad
 Q_i(t)=1-t_i t+t²,\quad t_i=2\cos(i\theta).
\]
u_i,t_i∈O_K，且指定实嵌入 u_i>0。记
\[
 \eta_i=\iint G_i(xy)/u_i\,dxdy=\xi_i/u_i.
\]
这是原 ξ_i 的固定代数倍，不是增加独立未知 period。

因 i 是奇单位，Q_i|(1+t^h)，故
\[
 t^h/Q_i=(1+t^h)/Q_i-1/Q_i. \tag{1}
\]
对每个固定符号 ε_i，选
\[
 a_i=0\ (\varepsilon_i=+1),\quad a_i=h\ (\varepsilon_i=-1),\qquad
 \rho_i(t)=t^{a_i}/Q_i(t). \tag{2}
\]
所有嵌入下 Q_i(t)>0（0≤t≤1），所以 ρ_i 在(0,1)严格正。式(1)说明它在原 M-step boundary 上的唯一 period 系数为 ε_iη_i。多项式商是整的，因此没有新权一 period 或隐含分母。

给 q∈Z^ℓ\{0}，取 ε_i=sign(q_i)、
\[
 w_i=|q_i|u_i\in O_K.
\]
指定嵌入的 w_i≥0，且
\[
 \sum_i\varepsilon_iw_i\eta_i=\sum_iq_i\xi_i=\xi_q. \tag{3}
\]
其它嵌入 w_i 可负，后面不隐去这一点。

## 2. 全部内部权都是同一个二次形式

令 L=Mk、n=L+1、s=2k+1，边界仍为
\[
 B=(1,x^M,...,x^{Mk},y^M,...,y^{Mk}).
\]
第 i 个内部取 Q_i(xy)K[x,y]_(deg_x,deg_y<n)。把 t^{a_i} 纳入参考测度，A_i=a_i+1∈{1,h+1}，则

- 交叉余权恰为1
- 内部余权恰为Q_i(t)，degree2

具体地，H_i=H_n^[A_i]⊗H_n^[A_i]，其中 H_n^[A]=(1/(j+l+A))。令 E_i 为交叉矩、D_i 为内部矩，则
\[
 H_i^{-1}E_i=\mathcal B, \tag{4}
\]
\mathcal B 是把边界单项式放入次数<n box 的同一个0/1 inclusion 矩阵，完全不依赖 i。因为最大边界次数 L=n-1，正交投影根本不截断。

还精确有
\[
 H_i^{-1}D_i=I-t_i S_{1,A_i}\otimes S_{1,A_i}
                   +S_{2,A_i}\otimes S_{2,A_i}, \tag{5}
\]
S_(j,A)=(H_n^[A])^-1H_n^[A+j]。因此只剩两个固定 offset 的同一二次矩阵 pencil，不是一般的高次数 q-dependent 权。

旧 Jacobi trial 的内部差为 R p，R=1+t^h。Q_i|R，且改写成 Q_i[(R/Q_i)p] 后每变量次数≤L−2<n。故全部原 trial 同时合法。

## 3. 真实辅助数，不扩域

设 B_i^0 是去 period 的边界块，
\[
 T_i=B_i^0-E_i^TD_i^{-1}E_i,\qquad
 S_{i,\sigma}=\sigma T_i+\varepsilon_i\eta_{i,\sigma}J>0.
\]
定义
\[
 b_q=\det\left(\sum_iw_iT_i\right)\in K. \tag{6}
\]
它是下列 K-block matrix 的行列式除以 ∏det D_i：顶部边界为 Σw_iB_i^0，上方交叉为 w_iE_i^T，下方交叉为 E_i，内部为 diag(D_i)。Schur 恒等式有效；没有把这个非对称矩阵当作正矩阵，也无需 √w_i。

在任何实嵌入都有
\[
 \sigma b_q=\det\left(\sum_i\sigma(w_i)S_{i,\sigma}-\xi_{q,\sigma}J\right). \tag{7}
\]
在指定嵌入假定 ξ_q=0，则正权和严格正，b_q>0，且
\[
 \log b_q\le-(8\log2+2\pi)k²+O_M(k\log(k+1))+O_M(k\log\|q\|). \tag{8}
\]
这里 ρ_i 的固定上界只付 s 个 trial 范数。其它嵌入以 P_σ=Σ|σw_i|S_iσ 控制：−P_σ≤Σσw_iS_iσ≤P_σ，故 |det(Σσw_iS_iσ−ξ_qσJ)|≤det(P_σ+|ξ_qσ|I)。原 tail trial 给出 O_(M,q)(k) 费用。

## 4. shifted 列整性与精确完整分母

对 A=1 或 h+1，Rodrigues 给出以下自足列公式
\[
 c_m^{[A]}=\binom{2m+A-1}{m},\quad
 x^m=(c_m^{[A]})^{-1}\sum_{l=0}^m
 \left[\binom{2m+A-1}{m-l}-\binom{2m+A-1}{m-l-1}\right]
 P_l^{(0,A-1)}(2x-1). \tag{9}
\]
证明：P_l^(0,A−1)(2x−1) 是整系数多项式，其在 x^(A−1)dx 下的 norm² 为1/(2l+A)。分部积分得 (2l+A)∫x^(m+A−1)P_l dx=(2l+A)m!(m+A−1)!/[(m−l)!(m+A+l)!。乘 c_m 后等于(9)的两个二项式之差，故正交展开给(9)；截掉 l≥n 即得到投影，所有系数共用单个 c_m 分母。

因此 S_(1,A)、S_(2,A) 的前 n−2 列整，其余两列可统一乘
\[
 \Lambda_{n,A}=c_n^{[A]}(2n+A)(2n+A+1),
 \qquad\log\Lambda_{n,A}=2n\log2+O_M(\log(n+1)).
\]
令 C_i 为末两列乘 Λ_(n,A_i) 的对角矩阵，\mathcal C_i=C_i⊗C_i。则
\[
 U_i=\det(H_i^{-1}D_i\mathcal C_i)\in O_K\setminus\{0\},\quad
 \det\mathcal C_i=\Lambda_{n,A_i}^{4n}. \tag{10}
\]

取
\[
 a=\operatorname{lcm}(1,...,2n+h-1)^2.
\]
它清上方 s 行的所有 moments/finite sums；(4) 使下方交叉本来整。左归一化内部、上方 s 行乘 a、各内部列右乘\mathcal C_i后，完整 block matrix 整。因此
\[
 \boxed{b_q=Z_q/(a^s\prod_iU_i)},\qquad Z_q\in O_K. \tag{11}
\]
Z_q 是 q 的齐次 s 次整系数多项式，U_i 完全独立 q 大小。所有新分子素数与素理想分裂都在(11)中。

若 r=[K:Q]、ℓ为所用固定源数，Qiσ≤4 给出逐阶上界
\[
 \log N\mathfrak d_K(b_q)
 \le2rs\psi(2n+h-1)+4rn\sum_i\log\Lambda_{n,A_i}
       +r\ell n²\log4.
\]
所以
\[
 \boxed{\log N\mathfrak d_K(b_q)
 \le(8r/M+10r\ell\log2)n²+o_M(n²).} \tag{12}
\]
固定 M 的 PNT 余项只记 o(n²)。虽然这个明确常数比前两版更省，n=Mk+1 后仍远大于 (8log2+2π)k²，不能称预算胜出。

## 5. 新可用结构与真实剩余问题

本族关于 q 齐次，b_0=0；旧 star 的无条件非零 q=0 基准不适用。坐标轴只给原非零单一 period，因此也不自动产生该基准。这没有排除其它可能的 obstruction。

现在待估的共同理想完全明确：
\[
 \mathfrak d_K(b_q)=(a^s\prod_iU_i)(a^s\prod_iU_i,Z_q)^{-1}.
\]
其内部具有(4)–(5)的同一个 inclusion 和二次 pencil，仅两个 Hilbert offset。下一步若寻找真正抵扣，应利用这个结构，而不是再次加入 q-dependent 正常数或把显示 moment 分母当成最终分母。
