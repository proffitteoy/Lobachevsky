# 全高极点族的统一分母改进：删除多余 L_t 与真实单层窗口

相关：[Cartier 下一层](GEOMETRIC_CARTIER_NEXT_REDUCTION_ZH.md)、[素数窗口](GEOMETRIC_PRIME_WINDOW_BOUND_ZH.md)、[简单极点归一化](GEOMETRIC_SIMPLE_POLE_NORMALIZATION_ZH.md)、[高极点统一格反例](GEOMETRIC_HIGH_POLE_WEIGHT_TWO_OBSTRUCTION_ZH.md)。各稿有对应独立审定。

2026-09-30。独立短稿，已独立审核通过，见 GEOMETRIC_PRIME_WINDOW_BOUND_REVIEW_ZH.md。它是共同分母上界及部分实际 gcd 定理，不声称最小理想已算完。

设 m=Ln，0≤t≤2n，原记号 A_{n,t,a}、α=2−ζ−ζ^{-1}、K。所有关系方向系数 q_a、ν_a 均为整数/代数整数。

## 1. L_t 不需要在旧 D₀ 外再乘一次

简单极点的证明实际上可用 D₀=4^n L_{2m}²：径向 μ_j 只到 j=m−1，分母≤2m；非径向弦积分分母也≤2m。

边界 B_{n,k,a} 只需 4^n L_{2m} α_a^k 清分母，γ_{t,k} 只需2L_t。因此各边界项只需

2·4^n L_t L_{2m} α^t，

而 L_t|L_{2m}。合并径向项时取共同倍数而非再相乘，得到

**2·4^n L_{2m}² α^t A_{n,t,a}∈O_K，全部 a、n、t。**     (Uniform)

t=0时2可以删去。旧清分母中额外的 L_t 因而是可严格删除的重复成本；不需要假设完整和进一步神奇抵消。

## 2. m<p≤2m：最多一层 p 分母

设 p∤2M、m<p≤2m。频率分母2L(n−j)是 p 单位，γ分母也是 p 单位（t≤2n≤m<p）。一维弦积分最多有一层 p。

径向 μ_j 的 p^{-2} 只可能在 j≡−1 modp；但 j≤m−1<p−1，所以不存在。因此

**v_𝔭(A_{n,t,a})≥−1，对每个 𝔭|p。**                  (Outer)

这是完整 A 的结论。它也适用于全部整数关系方向。

## 3. n<p≤2n 且 t<p：另一整段真实共同 gcd

再设 p²>2m、p∤2M、n<p≤2n、t<p。非径向频率分母仍为 p 单位；γ分母仍为 p 单位，所以非径向和全部边界项最多有一层 p。

而 v_p binom(2n,n)=1，故径向 b_nΣμ_j 的潜在 p^{-2} 被共同系数中的一个 p 消掉。高极点外乘 binom(m,t)是整数，不会重新引入分母。因此

**v_𝔭(A_{n,t,a})≥−1，对每个 𝔭|p。**                  (Middle)

所以 κ<1、t=⌊κn⌋时，整个 n<p≤2n 窗口都有该共同 p-gcd；κ≥1 时保留 max(n,t)<p≤2n。没有用逐坐标为正或未知 period 关系。

## 4. 统一 prime exponent 和渐近预算

令 N=2m。一个显式整数分母可取

D_{n,t}^{win}=2·4^n∏_{p≤N}p^{e_p}，

e_p=2⌊log_p N⌋，但在下列好素数窗口将 e_p 改为1：

- p>m；
- p>√N、max(n,t)<p≤2n；

上述降阶仅在 p∤2M 时使用。则

D_{n,t}^{win} α^t A_{n,t,a}∈O_K。

对 p≤√N 保留原保守指数，其总 log 成本 O(√n log n)=o(n)。固定 p|2M 在 n 足够大时都落在此小素数区，不影响以下线性主项；2处另有明确4^n，不被遗漏。

若 t/n→κ∈[0,2]，素数定理给

log D_{n,t}^{win}
≤[log4+3L−2+max(1,κ)]n+o(n).

因而对任意固定整数方向 q，

**limsup (1/n)log N d(a_{n,t}(q))
≤[K:Q][log4+3L−2+max(1,κ)]+κ log Φ_M(1)。**           (Budget)

L=2 时两个降阶窗口仅在端点相接，没有重复相减；其余 L 同样按不交窗口计数。

这比旧 r(log4+4L+κ)+κlogΦ_M(1) 的证书严格改善，但仍是上界。GEOMETRIC_ARITHMETIC 中某些完整方向的 p^{-2} 精确层可与它同时使用；不能把 Budget 直接宣布为已赢得实净量。
