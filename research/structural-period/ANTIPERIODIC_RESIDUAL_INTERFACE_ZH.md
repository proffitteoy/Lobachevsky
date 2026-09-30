# 半周期接口：保留原 period、系数矩阵满秩与同步 Selberg 主项

相关：[真实半周期接口](ANTIPERIODIC_RESIDUAL_INTERFACE_ZH.md)/[审定](ANTIPERIODIC_RESIDUAL_REVIEW_ZH.md)、[全 odd 预算](RESIDUAL_ODD_BUDGET_ZH.md)/[审定](RESIDUAL_ODD_BUDGET_REVIEW_ZH.md)、[同 p 全层优化](RESIDUAL_ALL_LEVEL_GCD_ZH.md)/[审定](RESIDUAL_ALL_LEVEL_GCD_REVIEW_ZH.md)。

2026-09-30。状态：已经独立逐式审读通过，见 [ANTIPERIODIC_RESIDUAL_REVIEW_ZH.md](ANTIPERIODIC_RESIDUAL_REVIEW_ZH.md)。本文是一般目标的真正替代接口；full-M 消掉 period 的限制见 [普通 M-step 的纠正](RESIDUAL_MINOR_SELBERG_ZH.md#11-m-step-原-period-的恒等消去与适用范围纠正)。

## 0. 结论先行

对每个固定偶数 M≥4、每个固定非零整数方向 q，取半周期 ℓ=M/2。本文构造同一真实 residual 矩阵

R(ξ_q)=A ξ_q+B，A为有理矩阵，B为K中的代数矩阵。

证明两件不同的事：

1. 预选连续行的 A 矩阵对所有参数严格满秩，其 determinant 有固定符号；因此 residual 的目标 period 系数没有被杀掉，det R 是次数恰为 S 的非零多项式于 ξ_q
2. 对真实 ξ_q，用完整交错高阶核的有限 Euler 变换和 Jacobi L² 算子界，N=C_MB、S≤B/20 共同增长时，det R 有显式 Selberg 主项及指数小相对误差，因而最终非零

明确可取
\[
K_M=M^{2(M-2)}[2(M-1)]^{2(M-1)},\qquad C_M=(64K_M)^2.
\tag{0.1}
\]
令 d 是半周期中非零 residue classes 数。对某个明确常数 A_{M,q}，完整误差算子满足
\[
\boxed{\|U\|\le A_{M,q}B^{4d}(1+\log B)2^{-6B}.}
\tag{0.2}
\]
这是采用交错核后的新估计：不是简单复用 full-M 的 $(16K_M)^{10}$ 粗常数。关键的有限 Euler 变换避免了 $t=1$ 的 $(1-t)^{-2Bd}$ 假爆炸。

在指定嵌入中假设 ξ_q=0，det R=det B 是非零代数数，可进入范数路线。但其它嵌入的代数 B 不是其各自小 residual，必须保留 Aξ_σ 项；所有有限处分母和其它嵌入成本仍未关闭。

## 1. 奇分母到偶分母的可逆有理约化

对奇数 n，令 θ_n=(Λ(πa/n))_{a∈I_n}。用奇性、π周期性和二倍分布关系定义：P是乘2⁻¹ mod n的带符号置换矩阵，J是把a或a+n中的唯一奇数取模2n带符号代表的置换矩阵。则
\[
\theta_n=2J\theta_{2n}+2P\theta_n,
\quad T_n=2(I-2P)^{-1}J\in GL_r(\mathbb Q).
\tag{1.1}
\]
若 P^h=I，则
\[
(I-2P)^{-1}=\frac{I+2P+\cdots+2^{h-1}P^{h-1}}{1-2^h}.
\]
所以非零关系 q·θ_n=0 等价转成非零有理方向 (T_n^Tq)·θ_(2n)=0，清固定分母后仍非零。偶分母各坐标再共同乘 2/sin(2π/M)，不改变有理关系。

此处是可逆有理算子，不是将一个数值 period 关系任意施加 Galois 嵌入。完整既有证明见[有理约化](../../proof/lemmas/01-rational-reduction.md)。

## 2. 半周期真尾和保留原目标

固定偶数 M≥4，ℓ=M/2、ζ=e^(2πi/M)、K=Q(ζ+ζ⁻¹)。令
\[
\alpha_q(k)=\sum_{a\in I_M}q_a\frac{\zeta^{ak}-\zeta^{-ak}}{\zeta-\zeta^{-1}},
\qquad \xi_q=\sum_{k\ge1}\frac{\alpha_q(k)}{k^2}.
\tag{2.1}
\]
每个 primitive a 都是奇数，所以
\[
\alpha_q(k+\ell)=-\alpha_q(k),\qquad\alpha_q(\ell)=0.
\tag{2.2}
\]
设
\[
\mathscr R=\{1\le r<\ell:\alpha_q(r)\ne0\},\quad d=|\mathscr R|,
\quad m_0=\min\mathscr R,\quad\beta=m_0/\ell\in(0,1),
\quad\delta_r=(r-m_0)/\ell\in[0,1).
\tag{2.3}
\]
不要求 m₀=1。非零 q 给非零 α 的 Fourier 事实是原有理约化/模型的既有部分；也可用有限 Fourier 矩阵的可逆性直接核对。

定义真实正向尾核（系数本身仍可能有符号）
\[
T_i^+=\sum_{k\ge1}\frac{\alpha_q(k)}{(\ell i+k)^2}
=(-1)^i\left(\xi_q-\sum_{k=1}^{\ell i}\frac{\alpha_q(k)}{k^2}\right),
\quad u_i^+=\frac{T_i^+}{i+\beta}.
\tag{2.4}
\]
第一式的 (−1)^i 不能删掉。对应真矩模型为
\[
u_i^+=\int_0^1t^iW_\beta^+(t)dt,
\]
\[
W_\beta^+(t)=\frac{t^{\beta-1}}{\ell^2}
\int_t^1\frac{-\log s}{s(1+s)}
\sum_{r\in\mathscr R}\alpha_q(r)s^{\delta_r}ds.
\tag{2.5}
\]
它来自 $x^\ell=t$ 的 Mellin 换元，保留同一个 ξ_q，没有引入新的不可控 period。

令
\[
P_B(i)=\prod_{b=1}^B\prod_{r\in\mathscr R}(i+b+r/\ell)^2,
\qquad D=2Bd,
\]
\[
R^+_{n,j}=\sum_{i=0}^n(-1)^i\binom ni P_B(i)u^+_{i+j},
\qquad 1\le j\le S\le B,\quad n\ge D.
\tag{2.6}
\]

## 3. period 系数矩阵严格满秩

把 (2.4) 代入，精确得到
\[
R^+_{n,j}=A_{n,j}\xi_q+B_{n,j},
\]
\[
\boxed{A_{n,j}=(-1)^j\sum_{i=0}^n\binom ni\frac{P_B(i)}{i+j+\beta}\in\mathbb Q\setminus\{0\},}
\tag{3.1}
\]
\[
B_{n,j}=(-1)^{j+1}\sum_{i=0}^n\binom ni\frac{P_B(i)}{i+j+\beta}
\sum_{k=1}^{\ell(i+j)}\frac{\alpha_q(k)}{k^2}\in K.
\tag{3.2}
\]
period 部分的 (−1)^i 与差分符号相抵，留下无交错的正 Pascal–Cauchy 和。

不仅每个 A_{n,j} 非零，取预选行 n=N,…,N+S−1，整个 S×S 矩阵 A 也满秩。令 U=N+S−1，去掉第 j 列的符号 (−1)^j 后，矩阵是
\[
\widetilde A=\left[\binom{N+a}{i}\right]_{0\le a<S,0\le i\le U}
\operatorname{diag}(P_B(i))
\left[\frac1{i+j+\beta}\right]_{0\le i\le U,1\le j\le S}.
\tag{3.3}
\]
对 I={i₁<…<i_S}⊂{0,…,U}，连续 Pascal minor 有精确正公式
\[
\det\left[\binom{N+a}{i}\right]_{a,i\in I}
=V(I)\frac{\prod_{a=0}^{S-1}(N+a)!}{\prod_{i\in I}i!(U-i)!}>0.
\tag{3.4}
\]
Cauchy determinant 也是正数
\[
\det\left[\frac1{i+j+\beta}\right]_{i\in I,1\le j\le S}
=\frac{V(I)V(1,\ldots,S)}{\prod_{i\in I}\prod_{j=1}^S(i+j+\beta)}>0.
\tag{3.5}
\]
又 P_B(i)>0，故此处的 Cauchy–Binet **确实每项正**，因为没有额外 (−1)^Σi。于是
\[
\boxed{(-1)^{S(S+1)/2}\det A>0.}
\tag{3.6}
\]
例如 I={N,…,N+S−1} 对应的 Pascal minor=1，已给一个严格正项。

因此 det(Az+B) 是关于 z 次数恰为 S 的多项式，最高系数 det A≠0。本文没有把这个满秩结论用于原来含 (−1)^Σi 的 residual 展开；两种展开的符号已经分别核查。

## 4. 完整低极点消去及交错高阶核

由 (2.5) 和伴随分部积分，
\[
R^+_{n,j}=\int_0^1(1-t)^nV^+_{B,j}(t)dt.
\]
定义
\[
H_{B,j}=\prod_{\substack{1\le b\le B,\ s\in\mathscr R\\(b,s)\ne(j,m_0)}}
(j-b-\delta_s)^2,
\quad c_{B,j}^+=\frac{\alpha_q(m_0)}{\ell^2}H_{B,j},
\quad r_j=B-j+1,
\]
\[
Q_{B,r}(X)=\prod_{s\in\mathscr R}(X+1+\delta_r-\delta_s)_B^2,
\]
\[
\mathcal J^+_{B,r}(t)=\sum_{l\ge0}(-t)^l
\{Q_{B,r}(l)\log t+Q'_{B,r}(l)\}.
\tag{4.1}
\]
则有精确恒等式
\[
\boxed{V^+_{B,j}(t)=\frac{t^{j+\beta-1}}{\ell^2}
\left[\alpha_q(m_0)H_{B,j}
+(-1)^{r_j}\sum_{r\in\mathscr R}\alpha_q(r)
\int_0^t s^{r_j+\delta_r-1}\mathcal J^+_{B,r}(s)ds\right].}
\tag{4.2}
\]
证明与完整低极点消去相同，但几何级数是 (1+s)⁻¹=Σ(−s)^k。把未消掉的 k 写成 r_j+l，留下 (−1)^r_j 与核中的 (−1)^l；这是不能省掉的全阶符号。

当 M=4、ℓ=2、d=1、β=1/2 时，(4.2) 精确退化为 Catalan 核恒等式（其 monic P 与旧Π相差 4^B，u 与旧u相差 2）。因此常数 ℓ⁻²、极点位置及交错符号互相一致。

## 5. 一个真正利用交错消去的有限 Euler 变换

### 引理：非负系数多项式生成核的交错包络

若 Q(X) 是非负系数的多项式，令 F_Q(z)=Σ_{l≥0}Q(l)z^l。对 0<t<1，
\[
\boxed{|F_Q(-t)|\le\frac1{1+2t}F_Q\left(\frac{t}{1+2t}\right).}
\tag{5.1}
\]
证明：Q 的 Newton 系数 Δ^kQ(0) 非负（单项式到下降阶乘的 Stirling 第二类系数非负）。有限 Newton 展开给
\[
F_Q(z)=\frac1{1-z}\sum_{k=0}^{\deg Q}\Delta^kQ(0)
\left(\frac z{1-z}\right)^k.
\]
先令 z=−t 对这个**有限多项式**取绝对值，再取 x=t/(1+2t)，因为 x/(1−x)=t/(1+t)，得到 (5.1)。这先执行了完整交错生成核的 Euler 变换，不是对原始 Σ_i 差分逐项取绝对值。

本题每个 Q_{B,r} 都是若干 (X+a) 的乘积，a>0；故 Q 和 Q′ 均有非负系数。又
\[
0<Q_{B,r}(l)\le[(l+2)_B]^{2d},\qquad
0<Q'_{B,r}(l)\le2MdH_B Q_{B,r}(l).
\tag{5.2}
\]
使用全阶组合不等式
\[
\sum_{l\ge0}\binom{l+n}{n}^kx^l\le k^{kn}(1-x)^{-kn-1}
\]
（证明：将 $1,\ldots,n$ 的 k 重复列表排序，其第 b 项不超过 b，故 $\binom{l+n}{n}^k\le\frac{(kn)!}{(n!)^k}\binom{l+kn}{kn}$；再用 $\frac{(kn)!}{(n!)^k}\le k^{kn}$ 并求几何导数级数），令 k=2d、n=B+1，得到
\[
\boxed{|\mathcal J^+_{B,r}(t)|\le
[(B+1)!]^{2d}(2d)^{2d(B+1)}
\left(\frac{1+2t}{1+t}\right)^{p}
[-\log t+2MdH_B],\qquad p=2d(B+1)+1.}
\tag{5.3}
\]
其中省掉了有利的 (1+2t)⁻¹ 因子。与 full-M 核的 (1−t)⁻ᵖ 相比，这里 $t\to1$ 没有爆炸。

Jacobi–Piñeiro 的可交换 Rodrigues 算子与第二类函数是相关结构背景；已读 Neuschel–Van Assche [arXiv:1509.04542v2](https://arxiv.org/pdf/1509.04542) pp. 1–2。普通 AT 正常性要求不同参数差非整数，重复平方参数不能直接套用，所以这里以 (5.1) 的全阶核证明代替未核的 normality 引用。

## 6. Jacobi L² 中的完整算子界

令 N=C_MB、w_N(t)=t^β(1−t)^N，并归一化
\[
g_{B,j}^+(t)=\frac{V^+_{B,j}(t)}{c^+_{B,j}t^\beta}
=t^{j-1}+e^+_{B,j}(t).
\]
记
\[
R_q=\max_{\sigma:K\hookrightarrow\mathbb R}
\sum_{r\in\mathscr R}\left|\frac{\sigma\alpha_q(r)}{\sigma\alpha_q(m_0)}\right|.
\tag{6.1}
\]
这里只保证由 σ 系数定义的**真实解析 residual family**的界一致；不是宣称一个代数数的所有共轭都等于该小 residual，见 §8。

分数间隔≥1/M 给
\[
H_{B,j}\ge M^{-2B(d-1)}[(j-1)!(B-j)!]^{2d}.
\]
因此从 (4.2)、(5.3) 可得
\[
|e^+_{B,j}(t)|\le R_q A_{B,j}t^B
\left(\frac{1+2t}{1+t}\right)^p
\left[\frac{-\log t+2MdH_B}{r_j}+\frac1{r_j^2}\right],
\tag{6.2}
\]
其中
\[
A_{B,j}=M^{2B(d-1)}(2d)^{2d(B+1)}
\left((B+1)j\binom Bj\right)^{2d}
\le(4d)^{2d}B^{4d}K_M^B e^{2dB\mathcal H(S/B)}.
\tag{6.3}
\]
对于 B≥max(20,2d+1)，p≤(2d+1)B。又
\[
\log\frac{1+2t}{1+t}\le t,\qquad\log(1-t)\le-t.
\]
令 $a_C=C_M/2-2d-1\ge C_M/4>0$。由 $t(-\log t)\le1/e$、$r_j\ge19B/20$，
\[
|e^+_{B,j}(t)|(1-t)^{N/2}
\le\frac{3R_q(Md+1)(1+\log B)}B
A_{B,j}\ t^{B-1}e^{-a_CB t}.
\tag{6.4}
\]
其末尾函数的最大值不超过 $(ea_C)^{-(B-1)}$；这来自最大点 $t=(B-1)/(a_CB)<1$。积分 $t^\beta dt\le1$，同样控制 L²(w_N) 范数。

在 I=[1/C_M,2/C_M] 上用 Legendre 基恢复多项式系数，精确有
\[
\sum_{l<S}|a_l|\le C_M^{(\beta+1)/2}S(6C_M)^{S-1}e^{2B}
\left\|\sum_{l<S}a_lt^l\right\|_{L^2(w_N)}.
\tag{6.5}
\]
证明：I上权≥C_M^−β(1−2/C_M)^(C_MB)，归一 Legendre 基为 √(C_M(2l+1))P_l(2C_Mt−3)，其系数范数≤(6C_M)^l；最后 −(C_M/2)log(1−2/C_M)≤2。这确实支付了逆 Gram 矩阵成本。

令 T(t^(j−1))=e^+_{B,j}，U=Proj_(degree<S)T。由 (6.3)–(6.5)，
\[
\|U\|\le A_{M,q}B^{4d}(1+\log B)
\left[\frac{eK_Me^{2d\mathcal H(1/20)}(6C_M)^{1/20}}{a_C}\right]^B,
\]
可明确取
\[
\boxed{A_{M,q}=6R_q C_M^2(4d)^{2d}(Md+1).}
\tag{6.6}
\]
因为 $e^{2d\mathcal H(1/20)}\le K_M^{1/2}$、$a_C\ge C_M/4$、$e<4$、$6^{1/20}<2$，指数基不超过
\[
32K_M^{3/2}C_M^{-19/20}.
\]
取 $C_M=(64K_M)^2$，该值≤$2^{-32/5}K_M^{-2/5}\le2^{-6}$，于是得到 (0.2)。没有把维度增长 S≈B 的 matrix error 当作固定维误差。

## 7. 真实 residual 的同步 Selberg 主项

定义
\[
\mathscr H_{N,S,\beta}=
\prod_{k=0}^{S-1}\frac{\Gamma(\beta+1+k)\Gamma(N+1+k)\Gamma(k+1)}
{\Gamma(N+S+\beta+1+k)}.
\]
连续行换基给 (−1)^(S(S−1)/2)，而混合矩阵精确等于 H(I+[U])。因此
\[
\boxed{\det[R^+_{N+a,j}]_{0\le a<S,1\le j\le S}
=(-1)^{S(S-1)/2}\left(\prod_jc^+_{B,j}\right)
\mathscr H_{N,S,\beta}\det(I+U).}
\tag{7.1}
\]
当 ε_Bq<1 时，det(I+U)>0，且
\[
(1-\epsilon_{B,q})^S\le\det(I+U)\le(1+\epsilon_{B,q})^S,
\quad |\log\det(I+U)|\le S\epsilon_{B,q}/(1-\epsilon_{B,q}).
\tag{7.2}
\]
这给每个固定 M,q、全部充分大 B 的预选 minor 非零与真实主项，N、B、S 共同增长。阈值依赖固定 q 是允许的；不需要在不同 q 之间偷换统一性。

## 8. 关系假设、其它嵌入与真实分母

在指定嵌入反设 ξ_q=0，则 (3.1)–(3.2) 和 (7.1) 给

0≠det B∈K。

这一次它确实是保留目标后再在关系假设下取得的非零代数数，而不是 period 系数恒零的 full-M family。

但对其它实嵌入 σ，令 ξ_σ=Σσα_q(k)/k²。严格恒等式是
\[
\sigma(B)=R_\sigma^+-A\xi_\sigma.
\tag{8.1}
\]
A为有理矩阵，σ(A)=A。§6–7 控制的是由σ系数定义的真实 R_σ^+；不能将指定嵌入中的 ξ_q=0 擅自变成 ξ_σ=0，因此 **不** 声称代数 det B 的每个共轭都小。Aξ_σ 的所有范数成本仍须计入。

此外，整数消去器是
\[
\widetilde P_B(i)=\prod_{b,r}(\ell i+\ell b+r)^2=\ell^{2Bd}P_B(i).
\]
每个 entry 和 S 阶 determinant 分别缩放 ℓ^(2Bd)、ℓ^(2BdS)；u_i^+=ℓT_i^+/(ℓi+m₀) 的分母、α_q(m₀) 的非单位性、真实部分和的分母及全部 p|ℓ 都必须入账。

目前建立的是：正确保留目标的满秩 period 系数矩阵、同一真实 minor 的同步非零和显式主项。尚未证明所有嵌入实成本乘完整有限分母理想的净量趋零，故一般 Milnor 猜想仍未证明。
