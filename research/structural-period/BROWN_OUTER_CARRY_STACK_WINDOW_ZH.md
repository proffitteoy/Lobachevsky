# Full-grid Gram 的外侧 carry 零窗与逐行 D³ 节省

2026-10-01。独立新稿，已通过独立审读，见 [BROWN_OUTER_CARRY_STACK_WINDOW_REVIEW_ZH.md](BROWN_OUTER_CARRY_STACK_WINDOW_REVIEW_ZH.md)。沿用已冻结的 full-grid R,V 矩阵 A、B、最终单项式基和最大 fractional 格 Γ；不修改旧稿。本文证明一个完整 high-pole 最高层为零的全参数窗口，并将它结算为安全 row 上界的显式 D³ 改进。更内侧窗口的 leading rank 是否为 O(p)，以及单层 Smith 谱，仍未解决。

## 0. 可用结果

固定 M≥3、L=M/gcd(M,2)、原实圆分域 K、r=[K:Q]，整数方向 q。Gram 基为

\[
f_{i,j}=V^J R^iV^j,\quad 0\le i,j\le D,\quad N=(D+1)^2.
\]

任一 entry 对应 h=i+k、n=2J+j+l、t=2n、m=Ln+h。记 b=m-t=(L-2)n+h。

对任意 p≥5、p∤2M，若

\[
p>\max(t,b),
\tag{0.1}
\]

则完整代数余项满足 v_𝔭(A_{h,n})≥−1，对每个 𝔭|p；这里已经包含全部 Euler boundary 和，不是 simple-pole 的局部结论。

因此若

\[
p>W_D:=\max\{4J+4D,(L-2)(2J+2D)+2D\},
\tag{0.2}
\]

则 p[A;B] 在各 𝔭 处整，且 p²[A;B] mod𝔭 为零矩阵。原 stack 的局部 Smith 指数全部≥−1。没有证明其 −1 指数个数为 O(p)。

若 J/D→κ≥0，上一稿的安全 row 主常数 C_row 可严格改进为

\[
\limsup\frac{\log\Delta_D}{DN}
\le C_{\rm row}(M,\kappa)-r\,g_L(\kappa),
\tag{0.3}
\]

其中

\[
g_L(\kappa)=
\begin{cases}
3/2,&L=2,\\
2\kappa+3-(1-2\kappa)_+^3/6,&L=3,\\
4\kappa+3,&L\ge4.
\end{cases}
\tag{0.4}
\]

这是实际 carry 的统一 row 预算节省，仍不是 Δ_D 的精确增长式。

## 1. 原对象及分母结构

使用同一个分子

\[
F_{h,n}=4^nR^hH_L^{2n}=(-1)^n(zw)^h(z^L-w^L)^{2n},
\quad \deg F_{h,n}=2m.
\]

其 z,w 系数为整数，非零 angular frequencies 恰为 2Le，0<|e|≤n。简单极点精确分解记为

\[
I_{h,n}^{(0)}=\binom{2n}{n}\Lambda_a+A_{h,n}^{(0)}.
\]

完整高极点 t=2n 的 Euler–Stokes 展开是

\[
A_{h,n}
=\binom m{2n}A_{h,n}^{(0)}
+\sum_{k=1}^{2n}\gamma_{2n,k}B_{h,n,k,a},
\tag{1.1}
\]

因为 (−1)^{2n}=1。前置恒等式给 2L_(2n)γ_(2n,k)∈Z。B 是完整分子沿弦除 v^k(1−v)^k 后的多项式积分，带 α_a^(−k)，α_a=2−ζ^a−ζ^(−a)。没有将单独可能发散的 monomial boundary 分拆积分。

前置精确证明还给：简单极点最多两层 L_(2m)，完整 boundary 只有一次多项式积分分母，次数≤2m−2k。对角 simple-pole 项为

\[
-\binom{2n}{n}\sum_{j=0}^{m-1}\mu_j(X_a),
\quad
\mu_j(X)=\frac1{2j+2}\int_0^1[1-(2-X)v(1-v)]^j\,dv.
\tag{1.2}
\]

本稿只使用这些已逐式验证的同对象恒等式；不把 primitive Hermite 权重的其它分母结论移入此族。

## 2. 最高层零窗的证明

假设 (0.1)。则 t<p、b<p，故 m=t+b≤2p−2。由于 p≥5，2m+2<p²；所有相关一次多项式积分最多带一层 p。p∤2M 保证 α_a 和 2L 都是各 𝔭|p 处的单位。

首先 t<p 使全部 Euler γ 为 p 整，而完整 boundary 各至多单层，故 (1.1) 中的 boundary 和全部至少为 p^(−1) 级。

其次 p>t=2n，所以 n<p；非零 frequency 2Le 不被 p 整除。非径向 simple-pole 余项也至多单层。可能双层仅在 (1.2) 的径向部分。

分两种情形：

- m<p：对所有 j<m，2j+2 不被 p 整除，因为 j+1<p 且 p 为奇数；剩余多项式积分最多一层。因此整个 simple-pole 余项至多单层。
- p≤m<2p：t,b 均小于 p，而 m=t+b≥p，故两者相加恰发生一次 carry。Lucas 或 Legendre 公式给
  \[
  v_p\binom mt=1.
  \]
  simple-pole 余项原来至多双层，乘此整数后至多单层。

结合全部 boundary 和即得 v_𝔭(A_{h,n})≥−1。固定整数 q 与 ν_a∈O_K 的方向组合保留此结论。它不依赖 q 在某个有限域中的 generic 性，也不要求 p 按特定 Frobenius 类分裂。

## 3. 整个 stack 的真实局部结论

在全矩阵上，n≤2J+2D、h≤2D，因此 t 与 b 分别被 (0.2) 中两项控制。每个 good 𝔭|p 都有

\[
p[A;B]\in\operatorname{Mat}_{2N\times N}(\mathcal O_{K,\mathfrak p}),
\quad p^2[A;B]\equiv0\pmod{\mathfrak p}.
\]

stack 在 K 上满列 rank，已由原定号 Gram 证明。令它在该 DVR 的 Smith 指数为 λ₁≤⋯≤λ_N，则 λ_i≥−1。这是真实共同格对象的命题：局部最大列格的 covolume 指数为 −Σλ_i≤N。

当条目已知至多双层时，rank(p²[A;B] mod𝔭) 精确计数 λ_i=−2；本窗口该数为 0。下一矩阵 p[A;B] mod𝔭 的 rank 才计数 λ_i=−1。本文没有控制该 rank；特别不能从最高层为零推断它是 O(p)，也不能说整个局部 Δ 为单位。

更内侧 p≤W_D 时，high-pole boundary 可能重新贡献第二层，必须合并完整 TopFull 后判断。simple-pole Dwork 降阶不能直接代替这一步。

## 4. 同一矩阵的逐行安全整数

对行 (i,j) 置

\[
n_*=2J+j+D,\quad h_*=i+D,\quad
m_*=Ln_*+h_*,\quad t_*=2n_*,\quad b_*=(L-2)n_*+h_*,\quad w_*=\max(t_*,b_*).
\]

定义

\[
E_{\rm car}(m_*,t_*)
=\frac{L_{2m_*}^{\,2}}
 {\prod_{\substack{w_*<p\le2m_*\\p\ge5,\ p\nmid2M}}p},
\quad
\delta_{i,j}=2E_{\rm car}(m_*,t_*)\alpha^{2n_*}.
\tag{4.1}
\]

这里分母中的乘积是整数 LCM 的真实约数。若 p 被删除，则 p>w_*≥m_*/2，且 m_*≤2p−2，所以 p²>2m_*；原 LCM 平方恰含 p²，删后保留 p。

对该行任意列，n≤n_*、h≤h_*，所以 t≤t_*、b≤b_*。故每个被删除的 p 都满足该 entry 的 (0.1)，完整余项仅需保留一层。未删除的 p 由原 2L_(2m_*)² 安全界清除；α 的指数也按行支配。于是 δ_(i,j) 清掉该行全部 A entries。

这不要求 E_car 随任意参数单调。它是对同一行逐素数核验。固定 p=2、3 及 p|M 保留原指数；它们没有被自动丢弃。

原小格 Λ 的 image 群仍给

\[
\Delta_D\le I_D\le\prod_{i,j}|\operatorname{Norm}_{K/\mathbb Q}\delta_{i,j}|.
\tag{4.2}
\]

## 5. 精确 D³ 主系数与节省

因 w_*∈[m_*/2,m_*]，PNT 给

\[
\log E_{\rm car}(m_*,t_*)=2m_*+w_*+o(m_*)
=3m_*-\min(t_*,b_*)+o(m_*).
\tag{5.1}
\]

当 J/D→κ 有限，m_*≤C_MD，误差对所有行统一为 o(D)。N 行合计为 o(DN)，而固定有限素数及因子 2 的成本不改变 D³ 主项。α 的 ramified 线性项仍是 \(2n_*\log\Phi_M(1)\)，与冻结稿完全一致。

因此安全 row 常数相对 C_row 的降低正是

\[
r\lim_{D\to\infty}\frac1{DN}\sum_{i,j}\min\{2n_*,(L-2)n_*+h_*\}.
\tag{5.2}
\]

令 u=i/D、v=j/D，则 n_*/D→2κ+v+1，h_*/D→u+1。Riemann 和计算如下。

- L=2：2n_*≥h_* 对每行成立，积分为 ∫₀¹∫₀¹(u+1)dudv=3/2。
- L=3：min(2n,n+h)=n+h−(h−n)_+，故积分为
  \[
  2\kappa+3-\int_0^1\int_0^1(u-v-2\kappa)_+\,du\,dv
  =2\kappa+3-(1-2\kappa)_+^3/6.
  \]
- L≥4：b≥t，积分为 2∫₀¹(2κ+v+1)dv=4κ+3。

得到 (0.3)–(0.4)。准确说，显示 row 因子本身具有这个极限；真实 Δ 仍只有 limsup 上界。

## 6. 这项改进仍不使旧粗容量证书变负

沿用已审 CT 稿 §7 的同一 rectangle/原点 polydisc 显示常数。其总常数至少为

\[
\frac92rL+\frac92r+\log(\pi^2/64)-r g_L(0)>0.
\]

理由是 C_row−r g_L 关于 κ 非减：L=2 导数显然正；L=3 时 g'_3≤3，而 C'_row≥18r；L≥4 时 g'_L=4，而 C'_row≥6rL。主嵌入 rectangle 的系数 (2κ+1)log S_* 也非减，其它 polydisc 项同样非减。

因此这个严格的 carry 节省仍不足以让上述指定粗渐近证书达到负阈值。没有因此排除实际 Smith content、真正联合域容量、不同 module 或有限 D 的精细检验。

## 7. 后续真实接口

1. 在 p≤W_D 的移动窗口，完整 TopFull 的 boundary 和必须真正合并；目前未证明其 leading Gram/stack rank 是 O(p)。
2. 即使最高层消失，单层矩阵 p[A;B] mod𝔭 与 lift 后更深 Smith 信息仍需控制。
3. 需把所有有效 prime 窗口的同一矩阵指数累加，且与同一 Γ 的容量界合并；不能把单 entry 的非零比例替代矩阵 invariant factors。

上述三项仍是开放算术问题。本文仅关闭了可直接由完整 Euler carry 结构决定的外侧最高层窗口。
