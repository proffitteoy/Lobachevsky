# 单 Euler 替代的实际 bad-prime 半径：排除原系数的指数抵消

2026-10-01。已独立审读通过的补充；不改 EULER_SINGLE_EULER_NONRESONANT_ALTERNATIVE_ZH.md 冻结源。

## 0. 结论

设 M 奇，c∈Q^((Z/M)^×) 非零且奇。令 B_c(t)=H(r)G_c(r²)，t=λ/16=t(r)，r=e^(πiτ)。对每个有理素数 p∤M、每个 K=Q(ζ_M) 的 p-adic place，按 v_p(p)=1 规范，B_c(t) 的收敛半径严格等于1。

因此若 β=a/b 且所有 p|b 均不整除 M，则单 Euler Z_β(t)=Σ B_(c,n)(β)_n/n! t^n 在这些 bad primes 处的半径精确为

R_p(Z_β)=p^(−v_p(b)−1/(p−1))。                 (0.1)

相应互补双 Euler 的精确半径为其平方。尤其 β=1/4 在每个2-adic place，单核实际 R₂=1/8，双核 R₂=1/64；β=1/3、3∤M 时，单核实际 R₃=3^(−3/2)，双核 R₃=1/27。

这是物理 t 坐标的实际系数乘积半径，不仅是 kernel 上界。无需 η_c=0；该关系只用于几何。

## 1. 原系数半径至少1

已审原算术输入给 d_n² B_(c,n)∈O_K，经固定分母清除 c 后成立；d_n=lcm(1,…,n)。故

v_p(B_(c,n))≥−2 floor(log_p n)−O(1)，

于是 liminf_n v_p(B_(c,n))/n≥0。

另有 t(r)∈rZ[[r]]、H(r)∈1+rZ[[r]]，所以 H(r)⁻¹∈Z[[r]]。这些是原 modular/nome 整数坐标，不需 p-adic analytic inverse 的额外全盘性质。

若 B_c 的所有系数 p-adically bounded，则复合 B_c(t(r)) 仍有同一 boundedness（每阶有限整数线性组合），乘 H(r)⁻¹ 也保持 boundedness。故只需证明 G_c(q) 的系数不 bounded。不能简单以形式坐标变换声称半径>1被保留；这里刻意使用较弱且严格的 boundedness 推论。

## 2. nome 系数的实际无界分母

记

A(n)=Σ_a c_a(ζ_M^(an)−ζ_M^(−an))。

c 为非零奇方向，所以离散 Fourier 变换保证 A 非零。A(n) 周期 M。

由定义 F_c(q)=Σ_(m≥1) A(m)q^m/[m²(1−q^m)]，G_c(q)=F_c(q)−2F_c(q²)。

### p=2

因 M 奇，可选最小正奇数 d 使 A(d)≠0。令

A_d(k)=Σ_(e|d) A(2^k e)/e²，Q_k=4^(−k)A_d(k)。

所有 proper divisors e<d 仍奇，故 A_d(0)=A(d)/d²≠0。A_d(k) 以 h=ord_M(2) 为周期。

n=2^k d 的 G 系数精确为

g_k=Q_k−Σ_(j=0)^(k−1)Q_j。

特别 g_(k+1)−g_k=Q_(k+1)−2Q_k。假如 g_k bounded，则这个递推和 |2|₂≤1 强制 Q_k bounded。然而 Q_(jh)=4^(−jh)A_d(0) 的赋值趋于−∞，矛盾。

### 奇 p∤M

每个模 M 剩余类都含与2p互素的正整数。可选最小正 d、(d,2p)=1，且 A(d)≠0。令

A_d(k)=Σ_(e|d) A(p^k e)/e²，Q_k=p^(−2k)A_d(k)。

同理 A_d(0)≠0，A_d 周期 ord_M(p)。因 n=p^k d 为奇数，old 项为0，故 G 的该系数是

g_k=Σ_(j=0)^k Q_j。

若 g_k bounded，则 Q_k=g_k−g_(k−1) bounded，与周期非零子列的赋值趋于−∞矛盾。

因此每个 p∤M 上，G 系数不 bounded，B_c 系数也不 bounded。结合§1可得 liminf v_p(B_(c,n))/n=0，故 R_p(B_c)=1。该论证对每个 place 分别成立；非零代数数在任何完成中仍非零。

## 3. 乘入核后的精确斜率

p|b 时精确 v_p((a/b)_n/n!)=−n[v_p(b)+1/(p−1)]+O(log n)。与已证 liminf v_p(B_(c,n))/n=0 相加，得到(0.1)。互补双核只是把同一线性项加两次。

故 β=1/4 的确把唯一新增 bad prime 2 的实际局部 logarithmic 成本从 log64 降为log8；β=1/3、3∤M 时把3处从log27降为(3/2)log3。不是通过整数变量缩放人为获得的差别。

## 4. good-prime 首个 witness 不因此改善

沿用已审原首频 m₀ 的 p² 分母 witness，其 Taylor 序号是 n=2m₀p。令 d=2m₀ 固定。对充分大 p∤b，分子 ∏_(j=0)^(dp−1)(a+bj) 中恰有 d 个因子被p整除，且因 a+b(dp−1)<p²，无一被p²整除。分母 n! 的 p 赋值也恰为d，b为unit。故 u_(dp) 为 p-unit，原 witness 不会被单核抵消。

所以 bad-prime 成本严格下降并不降低此前已审的 good-prime 首层率。这仍不是全部 CDT 净量的正性证明，也不产生非1 root 相位。

依据：原整数nome坐标和 d_n² 界见 EISENSTEIN_HOLONOMY_ZH.md 的算术输入；具体 Taylor 首频/witness 仍沿用原已审同规范，不在这里更换 neutral level。

## 阅读导航

[独立审读与准确范围](EULER_SINGLE_EULER_EXACT_BAD_PRIME_COST_REVIEW_ZH.md)；[本轮综合结论](ACTIVE_PROOF_MAP_ZH.md#9-r30精确局部分母与新矩阵边界)。
