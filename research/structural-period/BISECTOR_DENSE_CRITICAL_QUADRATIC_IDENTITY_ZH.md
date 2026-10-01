# 临界 dense-pole 的合法 well-poised quadratic identity

状态：已独立审读通过。对象与 BISECTOR_DENSE_CRITICAL_TELESCOPER_ZH.md 相同；这里的 H_N 未除 content。它是 period coefficient 的完整整数改写，不是 full harmonic remainder 的 cancellation theorem。

## 1. 实际适用的 primary identity

W. Zudilin, Quadratic transformations and Guillera's formulae for 1/π², arXiv:math/0509465v2, Theorem1，https://arxiv.org/pdf/math/0509465 。使用参数

a=−4N，b=N+1，c=−4N，d=N+1，e=−4N。

此时 left side 正是

A_N(z)/binom(5N,N)²
= _5F4(−4N,−4N,−4N,N+1,N+1;1,1,−5N,−5N;z)。

与此前只在 argument±1 的 transformation 不同，这条 quadratic transformation 是变量恒等式；不能据此声称 dilogarithm 的 companion 自动同样变换。

这里必须使用其有限和证明，而非含负整数 denominator 的未定义无限 series。原和终止于4N；在 Theorem1 的 Pfaff–Saalschütz 展开中，1+a−d−e=−N 使 inner index ν≤N，且 1+a−b−c=−N 使余下 index j−ν≤N。因此右侧总 index j≤2N；所有 denominator (−5N)_j,(−5N)_ν 在实际 index 范围内非零。Whipple中间的 a+2ν=−4N+2ν 也为非正偶整数；其 finite quadratic identity 合法。由此在 z=0 邻域先证有限有理恒等式，清除(1−z)的幂后得到 polynomial identity，可代入任意 z≠0，并以连续延拓处理 z=1。没有需要交换 divergent series 的根单位边界。

## 2. 正整数 coefficient 公式

记 V=2−z−z^−1，则 −4z/(1−z)²=4/V，(1−z)^(4N)=z^(2N)V^(2N)。将 primary formula 的 finite terms 合并，得到

H_N(2−V)=Σ_(j=0)^(2N) C_(N,j)V^(2N−j)，

C_(N,j)=binom(5N−j,N+j)binom(N+j,j)
 × Σ_(ν=max(0,j−N))^min(j,N)
   binom(N,ν)binom(N,j−ν)binom(N+ν,ν)binom(5N−ν,N)。 (C)

每个 summand 都为非负整数，且每个 j 至少有一个严格正项。因此所有 C_(N,j) 都是严格正整数。这里不仅从 root location 推 positivity，而是给出了没有新 denominator 的系数层 arithmetic identity。

核对 factorial cancellation：primary inner coefficient 等于 (−1)^j 乘

Σ_ν binom(N,ν)binom(N,j−ν)binom(N+ν,ν) (4N)! (5N−ν)!/[(4N−ν)!(5N)!]。

outer 的4^j项等于 (−1)^j (4N)!(5N−j)!/[(4N−2j)!(5N)!j!]。乘 prefactor binom(5N,N)²，两处符号抵消；余下 factorial 恰化为(C)。这同时检查了所有 normalization。

端点：C_(N,0)=binom(5N,N)²；C_(N,2N)=(4N)!/(N!)⁴。N=1 恰给

H_1(2−V)=25V²+156V+24，
H_1(X)=25X²−256X+436。

## 3. Content 与 full-A 的严格边界

X↦2−V 是整数 unimodular polynomial translation，所以 gcd_j C_(N,j)=content(H_N)=g_N，与前置实际 all-prime content 相同。令 bar H_N=H_N/g_N，则(C)的全部系数同时除以同一个 g_N；不能逐项私自除去各 summand 的更多因素。

对 primitive angles，V_a>0，因此此式无 archimedean sign cancellation，且可直接用于 all-embedding heights 或真实 resultant 的进一步计算。它没有证明 C_(N,j) 的新共同因子超过已审 g_N，也没有证明 H_N(X_a) 与完整 D_N(X_a) 的 gcd。尤其不能把原 period coefficient 的 positive-binomial content 自动转移到完整 harmonic numerator。

## 阅读导航

[独立审读与准确范围](BISECTOR_DENSE_CRITICAL_QUADRATIC_IDENTITY_REVIEW_ZH.md)；[本轮综合结论](ACTIVE_PROOF_MAP_ZH.md#13-r34实际递推neutral通道与新period空间)。
