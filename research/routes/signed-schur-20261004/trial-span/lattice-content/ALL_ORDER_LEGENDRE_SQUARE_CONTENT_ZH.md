# 小内部 plus 格的全阶平方 content：真实共同因子，非二次率突破

2026-10-04。只研究 `INTEGER_JACOBI_COMMON_INTERIOR_ZH.md` 的已定义整数 trial；不替换其 Jacobi 参数、边界代表或辅助数。本稿给出一个对每个阶数都有效、指数明确的整数 over-lattice；不声称得到了完整饱和格。

## 1. 结论

对 K≥1 置 N=2K，定义

\[
c_N=\gcd_{1\le r\le N}\binom Nr\binom{N+r}r,
\qquad \delta_K=c_{2K}/2,
\qquad F_K=2\delta_K^2.
\]

这里 c_N 平方自由，且有完全显式的素数描述：

\[
c_N=\prod_{p:\;N\text{ 的全部 }p\text{-进制位均属}\{0,p-1\}}p.
\tag{1}
\]

特别地，2 恰出现一次，δ_K 为奇整数。无需任何素数扫描来建立此公式。

对 plus 修正列 `g_j=λ_j β_j−P_j`，j=0,…,K，存在由下述显式有限和与模运算产生的偶整数 u_1,…,u_K，使

\[
h_0=\frac{g_0+\sum_{j=1}^K u_jg_j}{F_K}\in\mathbb Z[X,Y].
\tag{2}
\]

并且 h_0 仍被 R=1+XY 整除。以 `(h_0,g_1,…,g_K)` 替换 `(g_0,g_1,…,g_K)`，有理内部空间完全不变，原整数列格在新整数列格中的指数**恰为 F_K**。这是证明了明确指数的中间整数格，不是把完整饱和指数猜成 F_K。

把这个替换嵌入实际小内部 Gram 与完整 Schur block 中，使用主稿原来的行清分母整数，则

\[
\det(\ell D_{\rm old})=F_K^2\det(\ell D_{\rm new}),
\qquad Z_{\rm old}=F_K^2Z_{\rm new},
\quad Z_{\rm new}\in\mathcal O_{\mathbb Q(\sqrt3)}.
\tag{3}
\]

因此 F_K² 是完整 numerator 与实际内部 determinant 的真实共同整数因子，所有素数与两个实嵌入均覆盖。辅助数 b 本身没有改变。

第7节再结合原 minus 的 j0 单列 content，可把完整原基的安全指数提高到 `G_1=18`、`G_k=4δ_k²δ_(k−1)`（k≥2），对应共同因子 G_k²。

但 `c_N | N(N+1)`，故 `log F_K=O(log K)` 且 `log G_k=O(log k)`。对主稿完整分母范数上界的改善仅为减去 `4 log G_k`；二次常数 335.6567255033… 不变，仍不接近 11.8283627516… 的解析常数。

## 2. shifted Legendre content 的全阶证明

写 `J_N(t)=P_N(2t−1)`，其 t^r 系数绝对值为

\[
A_r=\binom Nr\binom{N+r}r,\qquad 0\le r\le N.
\]

若 N 的某个 p-进制位为 1,…,p−2，选 r=p^i 对应该位。Lucas 定理使 `binom(N,r)` 为 p-unit，N+r 的加法无进位，故 `binom(N+r,r)` 也为 p-unit；因此 p 不整除全部 A_r。

反之，若每位都是 0 或 p−1：当 `binom(N,r)` 已被 p 整除时无需再证；否则 r 的每位≤N 的对应位。r 的最低非零位处，N 的该位必为 p−1，故 N+r 至少产生一次进位；Kummer 定理给 p | `binom(N+r,r)`。故 p 整除所有 A_r。

最后取 h 为 N 的最高非零位，令 r=p^h。第一个二项式为 p-unit；N+r 恰有最高位处的一次进位，故第二个二项式的 p-valuation 恰为1。这证明 (1)，包括平方自由性。

因为 g_0=J_N(−1)−J_N(t)，其 content 恰为 c_N；常数项也是所有非恒定系数的整数线性组合。R 是 primitive，多项式 Gauss 引理给 `content(g_0/R)=c_N`。N>0 时 p=2 自动满足 digit 条件，且仅一层，所以 c_N=2δ_K。

## 3. 同一个 plus 有理空间里的可分离乘积

令 `v=X−Y, t=XY`。plus 多项式属于 N=2K 的 triangle Jacobi eigenspace

\[
\mathcal L P=-N(N+1)P,
\]
\[
\mathcal L=(1-t-v^2)\partial_{vv}-2vt\partial_{vt}
+t(1-t)\partial_{tt}-2v\partial_v+(1-2t)\partial_t.
\tag{4}
\]

用 z=v/(1−t) 代换，直接得到

`L=t(1−t)∂tt+(1−2t)∂t+(1−t)^−1[(1−z²)∂zz−z∂z]`，

Chebyshev 与 Jacobi ODE 给出上述 P_j 的 eigen-equation。其总次数 d 的最高齐次作用为 `−d(d+1)`。因此任意 degree-N 最高齐次项有唯一的低次延拓成为该 eigenvalue 的多项式；偶 v 子空间维数 K+1。已有 P_j 的 t=0 trace 为 T_(2j)(v)，彼此独立，故正是该子空间的一组基。

直接链式法则把 (4) 化为

\[
\mathcal L=\frac{\mathcal A_X+\mathcal A_Y}{X+Y},
\qquad
\mathcal A_X=X(1-X^2)\partial_{XX}+(1-2X^2)\partial_X.
\tag{5}
\]

此有理形式在多项式恒等式中可先乘以 X+Y。

定义

\[
B_K(u)=P_K^{(-1/2,0)}(2u-1),\qquad f_K(X)=B_K(X^2).
\]

Jacobi ODE 给

\[
\mathcal A_X f_K=-2K(2K+1)X f_K.
\]

于是

\[
H_K(X,Y)=B_K(X^2)B_K(Y^2)
\tag{6}
\]

满足同一 eigenvalue。H_K 对 X,Y 对称且各自为偶函数，可写成 v,t 多项式，总次数≤2K：每一对对称单项式由 `t^(2min(r,s)) (X^(2|r-s|)+Y^(2|r-s|))` 表示，其 v,t 次数≤2max(r,s)≤2K。因此 (6) 确实在原 plus 空间中，未扩大内部 span。

## 4. 全阶 dyadic 坐标与平方 content

设 A=Z[1/2]。Jacobi quadratic transformation 给

\[
B_K(u)=(-1)^K P_{2K}(\sqrt{1-u})\in A[u].
\tag{7}
\]

因为 P_(2K) 是偶多项式，根号在 (7) 中完全消去。代换 `u=1−x²` 是 A[u] 与 A[x²] 的整数仿射同构；代换 `x=2t−1` 在 A[x] 上也可逆。故第2节的 content 结论在奇素数处给

\[
B_K(u)\equiv(-1)^K\pmod{\delta_K A[u]}.
\tag{8}
\]

特别地，H_K 的所有真正 mixed 项（X,Y 次数都正）系数均在 δ_K² A 中。`rem_R(H_K)−H_K` 消掉常数及所有纯 X 或纯 Y 项，故

\[
\operatorname{rem}_R H_K-H_K\in\delta_K^2 A[X,Y].
\tag{9}
\]

写 H_K=Σ a_j P_j。以下是 a_j 的**全阶精确式**，不是从 K1/K2 反推：

\[
b_r=(-1)^r\binom Kr\binom{K+r-1/2}{r},\quad 0\le r\le K,
\]
\[
a_0=\sum_{r=0}^K b_r2^{-2r}\binom{2r}r,
\qquad
a_j=\sum_{r=j}^K b_r2^{1-2r}\binom{2r}{r-j}\quad(j\ge1).
\tag{10}
\]

证明：在 Y=0 上，H_K=(-1)^K B_K(X²)=Σ b_r X^(2r)，而 P_j=T_(2j)(X)。应用单项式的 Chebyshev 展开

\[
X^{2r}=2^{-2r}\binom{2r}r+
2^{1-2r}\sum_{j=1}^r\binom{2r}{r-j}T_{2j}(X).
\]

还可把 (10) 完全闭合为

\[
a_j=(2-\mathbf1_{j=0})(-1)^j
\frac{\binom{2K-2j}{K-j}\binom{2K+2j}{K+j}}{16^K}.
\tag{10a}
\]

一个不需要低阶外推或超几何求和的证明：Y=0 trace 等于 `P_(2K)(sqrt(1−X²))`。令 X=cosθ，便是 P_(2K)(sinθ)。Legendre generating function 分解为

\[
\sum_{n\ge0}P_n(\cos\phi)z^n=
(1-e^{i\phi}z)^{-1/2}(1-e^{-i\phi}z)^{-1/2}.
\]

两个 binomial series 中取 z^(2K)，frequency 2j 的系数就是 (10a) 去掉符号 (−1)^j；再取 φ=π/2−θ 即得该符号。特别地 `a_0=binom(2K,K)^2/16^K`。整个恒等式是有限系数比较。

由 (7)，b_r∈A，故 a_j∈A。由 (8)，H_K(X,0)≡1 modδ_K。Chebyshev→单项式矩阵的对角元都是 2 的幂，在 A 中可逆，因此

\[
a_0\equiv1,\qquad a_j\equiv0\ (j\ge1)\pmod{\delta_K A}.
\tag{11}
\]

这已证明 a_0 在模 δ_K² 的 A 中可逆；不需要另猜 a_0 的闭式。

由于 rem_R 线性，(9) 等价于

\[
\sum a_jg_j\in\delta_K^2 A[X,Y].
\]

取偶整数 u_j，使

\[
u_j\equiv a_j a_0^{-1}\pmod{\delta_K^2 A},\quad j\ge1.
\tag{12}
\]

δ_K 为奇数，故这样的偶整数代表由 CRT 总能取得。若 δ_K=1，直接取全部 u_j=0。于是 `g_0+Σu_jg_j` 是整数多项式且被 δ_K² 整除；g_0 被2整除且所有 u_j 为偶，又知它被2整除。这证明 (2)。R 为 primitive，(2) 除以 R 后仍有整数系数。

## 5. plus 修正列本身独立；指数与完整 block 因子

不能只证明 P_j 独立就断言 g_j 独立。这里需要排除边界 trace 的 kernel。

若 Σr_jg_j=0，则 P=Σr_jP_j 等于纯边界多项式

\[
P=h(X)+h(Y),\qquad h(X)=h_0+\sum_{j=1}^K h_jX^{2j}.
\]

把 eigen-equation 用 (5) 乘以 X+Y。来自 `A_Xh(X)+A_Yh(Y)` 的全是单变量项；来自 `N(N+1)(X+Y)(h(X)+h(Y))` 的 mixed 单项式 `X Y^(2j)`、`Y X^(2j)`，j≥1，系数分别是非零常数 N(N+1) 乘 h_j。它们无法被其它项抵消，故全部 h_j=0。最后常数项也由 N(N+1)>0 强制为0。因此 P=0，原 P_j 独立推出全部 r_j=0。

所以 `(g_0,…,g_K)` 线性独立。旧列由新列表示的矩阵为

\[
A=\begin{pmatrix}F_K&0&\cdots&0\\-u_1&1&\cdots&0\\\vdots&&\ddots&\\-u_K&0&\cdots&1\end{pmatrix},
\quad \det A=F_K.
\]

故原格在新格中的指数恰 F_K。这个论证不依赖低阶 Smith 表。

对完整小内部，先将全部 plus 列扩充为一个原整数列的独立子集；可行，因为刚证明全部 plus 独立。保留其余列，对 plus 部分作上述替换。原 g 和新 g 都是 R 的整数倍，每变量次数不变，故主稿同一顶部 c_j 与下部 ell 仍清整。Gram 与 full block 的合同变换立刻给 (3)。因此实际 b 完全不变，且原有限阶 denominator-norm upper 可减去 `4 log F_K`（第7节的安全 combined 构造则减去 `4 log G_k`）。

## 6. 仅两个获准的小阶诊断

- K1：c_2=6，δ_1=3，F_1=18。取 u_1=6，则 `(g_0+6g_1)/18=R`。新 p 基为 `(1,R)`，这是此例的完整饱和基；原实际指数18。
- K2：c_4=10，δ_2=5，F_2=50。精确坐标 `(a_0,a_1,a_2)=(9,−20,35)/64`，可取 `(u_1,u_2)=(20,40)`。此例原 plus 的完整饱和指数100，故本全阶构造只抽出了其中50，尚余2。原 k2 全部五列的 Smith invariants 是 `(1,1,1,2,900)`，完整指数1800；这里只作为固定阶诊断。

对应 exact checker 只运行 K1、K2，并对 K1 的真实 q=(1,−2) 完整 block 检查指数18的合同因子；没有新阶数扫描、素数扫描或大矩阵。

## 7. 不可自动传给原 minus 的理由

令 A_j=X^(2j)−Y^(2j)。对于原 minus 族 j≥1，K=k−1，有准确恒等式

\[
g_j^-=A_1g_j^{+,K}+\lambda_jR(t-1)A_{j-1}.
\tag{13}
\]

因为 `A_1 S_j=A_(j+1)−t² A_(j−1)`，而主稿的实际边界代表是 `A_(j+1)−A_(j−1)`。(13) 的附加项在 j0、j1 不出现，但 j≥2 一般非零。因此不能从 K1/K2 的乘法现象把 F_(k−1) 自动再乘入。不能把 F_(k−1) 自动带入。

但原 minus 的 j0 恰满足 `g^-_0=A_1 g_0^{+,k−1}`，所以当 k≥2 时，它可安全除以 `c_(2k−2)=2δ_(k−1)`。这是普通的单列 content 除法，不使用失效的整组因子继承。该列非零且反对称，故独立于全部对称的 plus 列；先把这些列共同扩充为一个原整数独立子集，即可同时实施两处替换。于是定义

\[
G_1=18,\qquad G_k=F_k c_{2k-2}=4\delta_k^2\delta_{k-1}\quad(k\ge2).
\tag{14}
\]

同一论证给出原所选基格在新整数基格中的精确指数 G_k，完整 cleared numerator 与内部 determinant 的共同因子为 G_k²，分母范数有限阶上界可减去 `4 log G_k`。δ 的对数界说明这仍只是 O(log k) 改善。

例如 k2 的安全统一构造给 G_2=300，实际完整饱和指数1800，所以并未用该构造声称消掉全部1800。

## 8. 当前边界

这是一个正的全阶算术定理：既有明确整数替换与精确指数，又给完整实际分母和 numerator 的共同因子。它没有提供完整饱和格的闭式，也没有二次量级的节省。随后得到的全阶 saturation 上界已把这一路线进一步收口：完整多项式饱和指数 I_k≤exp(O(k log k))，故靠该指数的精确 I_k² 抵扣不能得到二次率节省。详见同目录 本包核验状态索引。这一结论不排除更紧的 Hadamard 估计、moment Gram 本身的额外 content，或 Γ/Δ 的其它算术共同因子。
