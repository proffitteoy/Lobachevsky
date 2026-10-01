# Dense critical quadratic identity：独立复核

2026-10-01。结论：PASS，源稿无需修改。

源：`BISECTOR_DENSE_CRITICAL_QUADRATIC_IDENTITY_ZH.md`

源 SHA256：`759342a490f2250cc05ccd453892ce3fd098e9f3beef65d11033c3fb0eb6e556`

## 1. Primary identity 与参数匹配

直接读取 W. Zudilin, *Quadratic transformations and Guillera’s formulae for 1/π²*, arXiv:math/0509465v2，Theorem 1 式(5)及其 Pfaff–Saalschütz/Whipple 证明：

https://arxiv.org/pdf/math/0509465

其左侧 denominator 是 1+a−b、1+a−c、1+a−d、1+a−e。代 a=c=e=−4N、b=d=N+1，准确得到 −5N、1、−5N、1，与原有限 _5F4 完全一致。右侧确是 variable quadratic transformation，不是只在 argument ±1 的求和值恒等式。

## 2. 负整数参数的有限合法性

不能对带 −5N denominator 的未定义无限 series 直接取解析极限。源稿采用的有限证明可以逐步核实：

- 原 outer index 至多 4N。在 Pfaff–Saalschütz 展开中，−N=1+a−d−e 使 inner ν≤N；所有 (−5N)_ν 在这个范围非零。
- 重排后 Whipple 的首参数为 a+2ν=−4N+2ν，是非正偶整数，left terminating degree 为 4N−2ν。其相关 denominator −5N+ν 的首个零在 index 5N−ν+1，严格超过实际 index 范围。
- transformed inner factor 1+a−b−c=−N 使余下 index 至多 N，因此最终 j≤2N。右侧所有 denominator (−5N)_j 也非零。

更明确地，Whipple 的有限形式可先固定其非正偶数首参数，让其余参数 generic，然后在有限 polynomial identity 中专化其余参数；实际有限 coefficients 在本点无 poles。这避免了把终止点之后的 0/0 infinite terms 当成零。

最终每项含 (1−z)^(4N−2j)z^j，4N−2j≥0，故得到 polynomial identity。z=1 处不需讨论 divergent hypergeometric 边界，只需使用这个已清 denominator 的 polynomial identity。

## 3. 两处符号与全部 factorial cancellations

将 theorem 的 final index 记为 j。由 duplication 恒等式，outer coefficient 中

4^j(−2N)_j(1/2−2N)_j=(−4N)_(2j)。

因此 outer factor 为

(−1)^j(4N)!(5N−j)!/[(4N−2j)!(5N)!j!]。

inner convolution 的符号也正好为 (−1)^j，其每个 unsigned summand 是

binom(N,ν)binom(N,j−ν)binom(N+ν,ν)
×(4N)!(5N−ν)!/[(4N−ν)!(5N)!]。

乘原 prefactor binom(5N,N)² 后，符号抵消；剩余外部 factorial 为 (5N−j)!/[N!j!(4N−2j)!]，内部附加 factorial 为 (5N−ν)!/[N!(4N−ν)!]。它们分别等于源稿外部两个 binomial 的乘积及内部 binom(5N−ν,N)。因此 (C) 的系数逐项准确，没有新 denominator 或额外 4^j 遗漏。

V=2−z−z⁻¹ 满足 (1−z)²=−zV，所以 transformed argument 为 4/V，且 (1−z)^(4N)=z^(2N)V^(2N)。再用 A_N=z^(2N)H_N，得到所列 H_N(2−V) 恒等式，方向和 phase 都正确。

## 4. 正整数系数与 endpoints

0≤j≤2N 时，ν 的区间 max(0,j−N)≤ν≤min(j,N) 非空；所有 binomial 的上、下参数均在有效非负范围，至少一个 summand 严格正。故每个 C_(N,j) 都是正整数。

j=0 只留 ν=0，给 C_(N,0)=binom(5N,N)²。j=2N 只留 ν=N，三组 factorial 完全消去后给 C_(N,2N)=(4N)!/(N!)⁴。N=1 的 25、156、24 及 H_1(X)=25X²−256X+436 均与独立展开一致。

## 5. Content 与结论边界

X↦2−V 是有整数逆的 polynomial coefficient 变换，所以保持 coefficient gcd。故 gcd_j C_(N,j)=content(H_N)=g_N，与已审 whole-function content 相同。

对 primitive angles，V_a>0，展开没有 archimedean 符号抵消，可用于 H 的 embedding 或 resultant 分析。但 positive summands 不能各自除去更多 factors 后仍代表原 H；也不能把 period coefficient 的 identity 移到完整 harmonic D_N 上。

审定只包括此精确有限 quadratic identity、整数 positivity 和相同 content。没有 recurrence factorization、特殊化 Casoratian 或 full-D gcd 结论。源哈希在复核结束时核对；未作 GitHub 修改。
