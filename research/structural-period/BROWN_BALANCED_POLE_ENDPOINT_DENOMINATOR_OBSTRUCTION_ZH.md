# 端点消失阶单独不能降低主阶积分分母

2026-10-01。已独立审读通过。此处量词是一个整数多项式模上的全部元素，不是实际 balanced entry 的最小分母；不把普遍分母下界误作实际 A 的下界。

## 定理

给定 K≥2a≥0，令 P_(K,a)={f∈Z[v]:deg f≤K，v^a(1−v)^a 整除 f}。使 d∫₀¹f(v)dv 对所有 f∈P_(K,a) 均为整数的最小正整数为

d_(K,a)=lcm_{a≤j≤K−a} {(K+1)binom(K,j)}。             (1)

若 K→∞ 且 0≤a≤K/4，则一致地

log d_(K,a)=K+o(K)。                                  (2)

## 证明

整数多项式 v^j(1−v)^(K−j)，a≤j≤K−a，是 P_(K,a) 的整数基：提出 v^a(1−v)^a 后，余下 v^b(1−v)^(K−2a−b) 在单项式基中的三角转换对角线全1。其积分为 j!(K−j)!/(K+1)!=1/[(K+1)binom(K,j)]，得 (1)。

任意次数≤K 的整数多项式积分由 ℒ_(K+1) 清除，故 d_(K,a) 整除 ℒ_(K+1)。

置 N=K+1。对任意 √N<p≤N，因 p²>N，

v_p[N binom(N−1,j)] = floor(N/p)−floor(j/p)−floor((N−1−j)/p)。

若 p|N，该值对所有 j 都为1。否则写 N=qp+s，1≤s<p，该值为1当且仅当 j mod p≥s。允许区间 [a,N−1−a] 含 N−2a≥(N+1)/2 个连续整数。

若 p≤N−2a，该区间覆盖全部模 p 剩余类，故存在所需 j。若 p>N−2a，则 p>N/2，q=1；取 j=floor((N−1)/2)，它在允许区间中，且 N−p≤j<p，所以同样满足条件。因此每个 √N<p≤N 均整除 d_(K,a)。

于是 θ(N)−θ(√N)≤log d_(K,a)≤log ℒ_N；由素数定理两端均为 N+o(N)，证明 (2)，误差与 a 无关。

## 对实际 chord numerator 的精确适用范围

有效 pole 边界 F/X^r 有次数≤K=2m−2r，端点消失阶至少 a=2n−r，m=Ln+h，h≥0。对 L≥4，

K−4a=2(L−4)n+2h+2r≥0。

因此仅根据次数、整系数与这两个端点的消失阶，不能把 ℒ_(2m−2r+1) 的 leading logarithmic cost 降低。实际 numerator 还具有 R(v)^h Ẽ(v)^(2n) 等具体结构，定理没有排除该结构带来的强消去，也没有给实际 Γ 的下界。

算术超几何方法的相关一手背景：Zudilin, “Well-poised hypergeometric service for diophantine problems of zeta values”, JTNB 15 (2003), §2 Lemma1，§3 关于 denominator theorem 的 remark。其方法利用具体整数值多项式与 partial-fraction coefficients；不能仅凭端点消失把该文的特殊超几何整性转用于本 family。原文 https://www.numdam.org/item/JTNB_2003__15_2_593_0.pdf 。

## 阅读导航

[独立审读与准确范围](BROWN_BALANCED_POLE_DENOMINATOR_LIMITS_REVIEW_ZH.md)；[本轮综合结论](ACTIVE_PROOF_MAP_ZH.md#9-r30精确局部分母与新矩阵边界)。
