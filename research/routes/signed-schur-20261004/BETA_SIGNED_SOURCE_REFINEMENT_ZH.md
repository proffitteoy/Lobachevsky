# 不加常数的符号密度：正 Beta 权、原 period 与 shifted Jacobi 整性

2026-10-03。接续本目录的符号固定 Schur 正组合。新密度彻底不用 C_i：每个源的权均为显式正函数；负 period 由一个整多项式的精确二次余式实现。完整分母仍未达到成功门槛。

## 1. 负符号不必靠“常数减源”实现

沿用 Q_i(t)=1-t_i t+t²、G_i=u_i/Q_i、M=2h，且 Q_i|(1+t^h)。令
\[
 f(t)=t^{M-1}(1-t)^2.
\]
在 O_K[t]/(Q_i) 中 t 为单位、t^M=1，所以
\[
 f(t)\equiv t^{-1}-2+t=t_i-2. \tag{1}
\]
于是以下两个密度都在每个实嵌入的 (0,1) 上严格正：
\[
 \rho_i^+(t)=u_iG_i(t)=u_i²/Q_i(t),\qquad
 \rho_i^-(t)=u_if(t)G_i(t)=u_i²t^{M-1}(1-t)^2/Q_i(t). \tag{2}
\]
负密度只在端点为零，不妨碍任意非零多项式的 Gram 严格正定。

(1) 把 fG_i 与 (t_i-2)G_i 的差写成整系数多项式。因此 (2) 在原 M-step boundary 上的唯一非代数 period 系数分别是
\[
 \lambda_i^+=u_i,\qquad \lambda_i^-=u_i(t_i-2). \tag{3}
\]
不出现额外 η、π 或其它 Lobachevsky period。指定嵌入满足 u_i>0、t_i<2，故 λ_i^+>0、λ_i^-<0。

给原 q_i 选相应符号，置
\[
 w_i=q_i/\lambda_i^{\varepsilon_i}\in K.
\]
指定嵌入中 w_i≥0，且 q≠0时不全零。其它嵌入的 w_i 不必正，这一点在第4节单独处理。

## 2. 固定权系数分母最多只需一个2

u_i 是 O_K 的单位。确实，ζ=ζ_M、η=ζ²为 h 阶根，
\[
 u_i=\zeta^{1-i}(1-\eta^i)/(1-\eta).
\]
因 gcd(i,h)=1，取正 j 满足 ij≡1 mod h，逆比值等于整几何和 Σ_(a=0)^(j-1)η^(ia)。所以比值及逆都 cyclotomic 整，且 u_i 及逆在 K 中。

又
\[
 N_{K/\mathbb Q}(2-t_i)=\Phi_M(1),
\]
对偶数 M≥4，该数为1，除非 M 是2的幂，此时为2。故
\[
 2/(2-t_i)\in O_K,\qquad 2w_i\in O_K. \tag{4}
\]
即使不使用这个单位结论，也可取一个只依赖 M 的固定整数清 λ_i；此处(4)给了统一显式选择。q 的高度仍只进边界，而不进内部行列式。

## 3. 改用 shifted Hilbert，内部次数仍是2或4

内部仍为 Q_i(xy)p(x,y)，每变量 deg p<n=Mk+3。把固定单项式权 t^{A_i-1} 纳入参考测度，其中
\[
 A_i=1\quad(\varepsilon_i=+),\qquad A_i=M\quad(\varepsilon_i=-).
\]
交叉与内部余下的多项式分别为
\[
 \widetilde V_i=u_i²,\quad \widetilde W_i=u_i²Q_i\qquad(+),
\]
\[
 \widetilde V_i=u_i²(1-t)^2,\quad
 \widetilde W_i=u_i²(1-t)^2Q_i\qquad(-). \tag{5}
\]
它们的次数为(0,2)或(2,4)。所以边界交叉投影仍不截断：\widetilde V_i b_j 每变量次数≤Mk+2=n-1。旧 Jacobi trial 的内部包含关系与前稿完全相同，因为 Q_i|R。

### shifted Jacobi 的精确单列公式

对固定整数 A≥1，令
\[
 H_n^{(A)}=(1/(i+j+A)),\quad
 P_l^{[A]}(x)=P_l^{(0,A-1)}(2x-1),\quad c_m^{[A]}=\binom{2m+A-1}{m}.
\]
P_l^[A] 整系数，首项系数 c_l^[A]，且在 x^(A-1)dx 下的 norm² 为1/(2l+A)。Rodrigues 分部积分给
\[
 (2l+A)\int_0^1 x^{m+A-1}P_l^{[A]}(x)dx
 =\frac{(2l+A)m!(m+A-1)!}{(m-l)!(m+A+l)!}.
\]
乘 c_m^[A] 后恰为整数
\[
 B_{m,l}^{[A]}=
 \binom{2m+A-1}{m-l}-\binom{2m+A-1}{m-l-1}. \tag{6}
\]
于是
\[
 x^m=(c_m^{[A]})^{-1}\sum_{l=0}^m B_{m,l}^{[A]}P_l^{[A]}(x).
\]
所以 π_n^[A] x^m 在 m<n 时本来整，m≥n 时所有系数分母均整除 c_m^[A]。

对固定 d，取
\[
 L_{n,d,A}=c_n^{[A]}\prod_{t=1}^{d-1}
 (2n+A+2t-2)(2n+A+2t-1). \tag{7}
\]
由相邻 c_m 的 factorial 比值可见，c_n,...,c_(n+d-1) 全都整除 L。因此乘 t^a（a≤d）压缩后的非整性仍仅在末 d 列，每列只需 L，且
\[
 \log L_{n,d,A}=2n\log2+O_{A,d}(\log(n+1)). \tag{8}
\]
这为正源 d_i=2、负源 d_i=4 提供全部素数的有效整数证书。

## 4. 实际辅助数与各嵌入

对 (2) 的各自有限 Schur 矩记 T_i，真实正 Schur 为
\[
 S_{i,\sigma}=\sigma T_i+\sigma(\lambda_i)\xi_{i,\sigma}J.
\]
定义同一非对称 block determinant 给出的
\[
 b_q=\det\left(\sum_iw_iT_i\right)\in K.
\]
在任意嵌入都严格有
\[
 \sigma b_q=\det\left(\sum_i\sigma(w_i)S_{i,\sigma}-\xi_{q,\sigma}J\right), \tag{9}
\]
因为 σ(w_i)σ(λ_i)=q_i。在指定原关系 ξ_q=0 下，w_i≥0 使 (9) 为严格正 Schur 和；旧 Jacobi 二次负项 C_J=8log2+2π 保留，固定 q 只增加 O(klog||q||) 边界费用。

其它嵌入不能假称权全正。令 P_σ=Σ_i|σw_i|S_iσ>0，则
\[
 -P_\sigma\le\sum_i\sigma(w_i)S_{i,\sigma}\le P_\sigma.
\]
所以 |det(Σσw_iS_iσ−ξ_qσJ)|≤det(P_σ+|ξ_qσ|I)。用原 tail trial 即给 O_(M,q)(k) 的其它嵌入费用。这没有新增数域或平方根。

## 5. 完整二次分母证书

记 r=[K:Q]、ℓ为源数、m_-为负符号源数，d_i=2或4，故 Σ_i d_i=2ℓ+2m_-。以 H_n^[A_i]⊗H_n^[A_i] 左归一化各 D_i，再按(7)在末 d_i 条横/竖带清列，得到固定 U_i∈O_K\{0}，总列乘积为 L_i^(2d_i n)。

取安全共同边界 clearer
\[
 a=\operatorname{lcm}(1,...,2n+M+4)^2.
\]
上方 s=2k+1 行再乘2a，使用(4)。交叉投影整性由(5)保证，故仍有完整精确式
\[
 \boxed{b_q=Z_q/[(2a)^s\prod_iU_i]},\qquad Z_q\in O_K, \tag{10}
\]
Z_q 关于原 q 为齐次 s 次。

由 0<Q_iσ(t)≤4、(1-t)²≤1，余下内部权上界为4|σu_i|²。单位 u_i 的范数绝对值为1，所以所有嵌入的 bound 相乘时 u_i 的高度精确消失。Gram 比较与(8)给
\[
 \log N\mathfrak d_K(b_q)
 \le\left[\frac{8r}{M}+
 r(10\ell+8m_-)\log2\right]n²+o_M(n²). \tag{11}
\]
其中固定2只贡献 O(k)。式(10)与(11)覆盖全部新分子素数和分裂素理想，不是仅显示 moment 分母。

仍须强调 n=Mk+3；(11) 的显式系数乘 M² 后目前远大于 C_J，不能声称成功预算。相比常数减源的版本，它确实去掉了 C_i 高度、将每个正源的内部次数降至2，并把负源固定高单项式的费用正确放入 shifted 参考，而不是对 degree M+3 粗清全部末列。

## 6. 范围

齐次性给 b_0=0，前稿 star 的非零零方向基准不适用。这里没有据此宣称一切基准或所有 gcd 障碍都已排除；后续仍需对同一真实 (10) 的共同理想或边界 Fitting 模作足够强的上界。

本稿的单列公式、单位因子、所有嵌入权符号及完整 clearer 均是全阶推导。有限检查只能用于 normalization 回归，不能代替 (11) 的渐近量词。
