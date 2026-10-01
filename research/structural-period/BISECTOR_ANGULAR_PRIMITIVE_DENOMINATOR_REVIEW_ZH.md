# 原 angular P_n coefficient 分母率：独立审读

2026-10-01。审读 BISECTOR_ANGULAR_PRIMITIVE_DENOMINATOR_ZH.md。
SHA256：1905bd55b0f7becc9c61dad859d9e1531be0e3edd0fe5b06834811707ede6542。

**结论：通过，无需修订。** 实际 P_n coefficient denominator ideal 的 leading norm rate 确为2h。没有修改被审源，这里不是完整有限 n 分母 ideal 的逐 prime 公式，也不认证积分后 A_n 或 cofactor 分母。

## 1. Frobenius 公式不需要固定 n/p

取 odd p∤2T、sqrt(2n)<p≤2n。则 p²>2n，使原 truncated logarithm 的 p-denominators 全部恰为一次 p，且 j=lp 中1≤l≤ell=floor(2n/p)<p。因而 p倍 source 的 surviving terms 正是长度 ell source 的 Frobenius 变换：

pPtilde^[2n]=B^((p−1)/2)(Ptilde^[ell])^p mod𝔭。

这里所有 l 的分母均为 local units；ell 即便随 n,p 增长也不影响此等式。不同于 S-state 的 leading-degree 检测，本证明完全不需要冻结有限种 helper 或排除随 ell 变化的 coefficient norms。

由于 p odd 而2n even，p≤2n 实际给 p≤2n−1，因此 a=n−(p−1)/2≥1。原 monic modulus 正好拆成

f^(2n+1)B^n=[f^pB^((p−1)/2)]·(Bf²)^a。

f|Ptilde^[ell]，故首一取余得到 source 的 R 公式，确为原完整 pP_n。

## 2. endpoint 值给每个大 good prime、每个 ideal 的非零

对任何 ell≥1，source 的 log derivative identity 在 X=2 的右端为0，D(P)(2)=2P(2)，所以 Ptilde^[ell](2)=−1/2。该断言也可直接取 Laurent 商的 z→1 极限得到，完全不依赖 ell 的奇偶符号。

因为 B|(Bf²)^a，实际 remainder 满足

R(2)=[Ptilde^[ell](2)/f(2)]^p=(−1/(2V))^p。

V=4−U 是 cyclotomic algebraic integer，p∤M 时在所有 𝔭|p 都是 unit；p∤2T 又保证2为 unit。因此 R(2) 在每个 residue field 非零。

共同 factor f^pB^((p−1)/2) 本身虽在 X=2 消失，但它是非零 polynomial。residue polynomial ring 是整环，所以 R≠0 推出 pP_n≠0 polynomial。不能用 pP_n(2) 的值替代这个论证：后者确可能为0；源文正确使用了 R 的值和 polynomial product。

原2T L_(2n)格在这些 p 的 exponent 恰1。pP_n integral 且 reduction 非零，故实际 P_n 所有 coefficients 的最小 valuation 恰−1；每个上方 ideal 都如此。good primes 不分歧，因此该 rational prime 的 denominator contribution 恰为 pO_K，norm p^h。

## 3. 全 prime leading rate 与小 prime 区域

以上 sharp lower bound覆盖所有 good sqrt(2n)<p≤2n，不是只覆盖某个 fixed-ratio band。PNT 给这些 primes 的总贡献

h[θ(2n)−θ(sqrt(2n))−O(1)]=2hn+o(n)。

另一方面原完整清分母整数2T L_(2n)覆盖全部 primes、全部 prime powers 和所有 ramification，因此

Norm den(P_n)≤(2T L_(2n))^h，

其 log=2hn+o(n)。小 primes、higher powers 与固定坏 primes 均已保留在此全局 upper bound；没有在未证的地方把它们记为0。

例如 small-prime upper contribution 亦可直接估为 O(√n log n)=o(n)，固定坏 primes 为O(log n)。但主证明的两边夹逼本身已经足够，不需要逐个算出这些 primes 的 exact exponent。

因此本定理是 sharp asymptotic coefficient-ideal rate，不是声称每个 p≤sqrt(2n) 的 finite-n exponent 都等于原 LCM 上界。

## 4. M=3 及与 S-state 的区别

endpoint/Frobenius 论证对 M=3 仍成立；只将 p=2、3 放入固定坏集合。它不调用 U≠1 或非零 s₂，所以不受 M3 的 circle degree 降阶影响。

在某些 primes，pS_n=0 而 pP_n≠0 并不矛盾：char p 算子 D 有非零 kernel。故 P-vector 的2h率与前稿 S-vector 的较小常数必须分别保留，不能互相替换。

完整 A_n 还涉及实际 P_n 的积分、radial项以及求和。这些步骤可能产生额外分母，也可能发生 gcd 抵消。本稿没有证明其最小 ideal，更没有控制 growing Hankel cofactor height；认证严格停留在原 P_n 的 coefficient vector。
