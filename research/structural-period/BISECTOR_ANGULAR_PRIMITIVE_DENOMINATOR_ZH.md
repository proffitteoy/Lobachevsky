# 原angular primitive P_n的完整coefficient分母：2h n预算确实sharp

2026-10-01。已独立审读通过。只讨论原P_n的共同coefficient ideal，不把它当作积分后A_n的实际分母。

固定M≥3，T=2M，K=Q(zeta_M+zeta_M^−1)，h=[K:Q]。令den(P_n)为使P_n全部coefficients整的actual denominator ideal。则

lim_(n→∞) n^−1 log Norm den(P_n)=2h。

## 1. 每个足够大的源prime都真的出现在P_n

取good odd rational prime p，p∤2T，sqrt(2n)<p≤2n。于是原2T L_(2n)格在p处只有一层，pP_n系数整。置ell=floor(2n/p)，故1≤ell<p；a=n−(p−1)/2≥1。

令f=X²−U，B=X²−4，Ptilde^[ell]为原完整μ_T source截到ell。p倍原source只保留j是p倍数的项，Frobenius给

p Ptilde^[2n]≡B^((p−1)/2)(Ptilde^[ell])^p mod𝔭。

由monic remainder及f|Ptilde^[ell]，

pP_n=f^p B^((p−1)/2)R mod𝔭，
R=rem((Ptilde^[ell]/f)^p,(Bf²)^a)。

该等式对每个𝔭|p成立，不需n/p有固定上界。

因为a≥1，R modB等于(Ptilde^[ell]/f)^p modB。对任何ell≥1，source的D恒等式在X=2给Ptilde^[ell](2)=−1/2。因此

R(2)=(−1/(2V))^p≠0 mod𝔭， V=4−U。

good p处V为unit。所以R不是零polynomial，进而pP_n不是零polynomial。原LCM upper bound遂成为exact statement：P_n的coefficient minimum valuation在每个𝔭|p恰为−1。

## 2. 全prime leading cost

每个good sqrt(2n)<p≤2n在den(P_n)中贡献完整pO_K，norm为p^h。故PNT给

log Norm den(P_n)≥hΣ_(sqrt(2n)<p≤2n,good)log p=2h n+o(n)。

另一方面，已审2T L_(2n)清掉全部coefficients，所以

log Norm den(P_n)≤h log(2T L_(2n))=2h n+o(n)。

两边夹逼证明结论；fixed坏primes和小prime powers不需要被忽略，它们已全部保留在upper bound中。

## 3. 与较小S_n分母的区别

某些p处pS_n可以为0而pP_n仍不为0，因为D在characteristic p有非零kernel。因而S_n共同分母的较小常数不能无说明替换full A_n公式中的P_n coefficient预算。积分与求和仍可能产生新的gcd，此短稿既不否认也不证明那种取消。

## 阅读导航

[独立审读与准确范围](BISECTOR_ANGULAR_PRIMITIVE_DENOMINATOR_REVIEW_ZH.md)；[本轮综合结论](ACTIVE_PROOF_MAP_ZH.md#9-r30精确局部分母与新矩阵边界)。
