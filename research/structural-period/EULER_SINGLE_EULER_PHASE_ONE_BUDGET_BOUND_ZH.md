# 单 Euler 的已证 phase-1 协议仍无正预算

2026-10-01。已独立审读通过。依赖单 Euler 构造及 exact bad-prime supplement；不改两份冻结源。

## 1. off-b 地方的精确斜率不变

β=a/b∈(0,1)既约，u_n=(a/b)_n/n!。对固定 p∤b，已知 u_n∈Z_p。对每个 p^k，等差数列 a+bj（0≤j<n）中被p^k整除的项数与 floor(n/p^k) 相差至多1。分子因子为正且≤a+b(n−1)，故超过 O(log_p n) 的 k 层两边均为0。因此

0≤v_p(u_n)≤O_(a,b,p)(log n)。                  (1.1)

对任何给定系数列 B_n，(1.1) 严格保持 liminf v_p(B_n)/n，故单核和互补双核在 p∤b 的所有地方具有与 B 相同的局部收敛半径。这包括 p|M 的地方；无需猜其半径具体数值。

## 2. 明确的预算协议

限定已构造的 G=⟨A,B^L,(BA)^N⟩ 模板，L=lcm(M,b)、N=lcm(2M,b)，其中 M 奇、b∤2M，并仅填该模板已核准的有限 origin/target cusps，不填∞。该模板全部 origin 相位为1，target 宽L。

采用原已审 finite-place 协议：p∤b 处使用原输入的单位圆盘和既有 moving-good-prime 分母证书；不登记尚未证明的 p|M 半径>1作为收益。再假定 gcd(b,M)=1，使 exact bad-prime supplement 确定全部 p|b 的原半径为1。β=1/4（全部奇M）与 β=1/3（3∤M）属于该范围。

其 fixed-place Euler 成本为

log C_single(b)=log b+Σ_(p|b) log p/(p−1)。       (2.1)

对应所有数域地方按标准 local degree 权重求和仍恰为该值，因为每个p上各处的规范半径一致、local degree 总权重为1。

另一方面同一root省点论证给实际 archimedean normalized derivative R 的上界

R≤2K(1/2)²/π≤25π/32<e。

这里L≥4：b∤2M、M≥3奇排除了小L例外。因此

log R−log C_single(b)<1−log4<0。                (2.2)

最后不等式利用 C_single(b)≥4：b=2时为4，b=3时为3√3>4，b≥4时 C_single(b)≥b且实际大于4。

所以在该明确协议中，**仅 fixed bad-prime 项已经超过全部 archimedean 上界**。再扣除保持不变的 moving-good-prime 率1/m₀及任何非负能量成本，只会使直接预算更差。无须假设 m₀=1；也没有将CDT中的整个复杂分母函数强行等同于1/m₀。

具体 β=1/4 给 logR−log8<1−log8，β=1/3 给 logR−(3/2)log3<1−(3/2)log3。整数变量缩放同时搬运有限处和arch项，不改变该负结论。

## 3. 准确排除范围

(2.2) 排除的是上述**已证 phase-1 subgroup、单位 finite discs、既有 good-prime 证书**的直接正预算，不排除以下改变：

- 单 Euler 的完整实际稳定子还有会产生非1 origin 相位的新环；
- 同一原period关系允许不同 neutral输入，改变真正的 good-prime profile；
- p|M 的额外 finite-place 收益被另行严格证明并登记；
- 非此协议的额外辅助行及精确 CDT 能量/分母组合。

因此该结果结束“继续优化这组单核固定素数常数”的路线，但不是所有 Euler 对象的全局不可能定理。原双 Euler 的全word相位障碍仍未证明。

## 阅读导航

[独立审读与准确范围](EULER_SINGLE_EULER_PHASE_ONE_BUDGET_BOUND_REVIEW_ZH.md)；[本轮综合结论](ACTIVE_PROOF_MAP_ZH.md#9-r30精确局部分母与新矩阵边界)。
