# 外积的真实前缀高度与Euler筛的半密度版本

2026-10-03。r固定、N→∞；这里不是最终Padé辅助数的分母估计，也不把moving sieve写成固定type。

## 1. 两个首坏素数事件

沿用a_j=3·2^j，B_r及其全素数上界。对全部充分大的素数p，先清κ固定分母，记

n₁(p)=3p+Σ_{j=1}^{r−1}a_j，
n₂(p)=9p+Σ_{j=2}^{r−1}a_j。

空和按0记。此前已证明n₁处的系数恰有两层p分母，模p剩余为

p²[q^{n₁}]B_r ≡ χ₋₄(p)·Δ(0,a₁,…,a_{r−1})≠0。

还存在精确的首第三层事件：

p³[q^{n₂}]B_r
 ≡3·(∏_{j=2}^{r−1}a_j²)·Δ(a₂,…,a_{r−1}) ≠0 modp。     (1)

对r=2，右侧为3。

证明：获得三层分母至少需要两个不同source指标被p整除，或一个被p²整除。后者的最早阶3p²+Σ_{j≥1}a_j严格晚于n₂（p>2）。前者最低成本来自source0、1的E分支m=p、几何次数1；其余列必须取首项，才能达到n₂。这是唯一配置。

该项原分母为p⁴，而频率Vandermonde中(6p−3p)=3p恰贡献一层。其余因子模p为a_j²和后续Vandermonde，给(1)；χ₋₄(p)²=1。所有此前系数至多两层p分母，乘p³后都为0 modp。因此乘F的整数unit负幂、再代入整坐标q(x)也保持同一个首第三层事件。

除去的dyadic content只在p=2处有影响，不改变这些大素数结论。

## 2. 锐的whole-prefix渐近

令d_r(N)是同时清B_r的前N系数到O_K的最小正有理整数。上界给

log d_r(N)≤2ψ(N/3)+ψ(N/9)+O_{r,ρ}(1)。

n₁和n₂分别给下界2θ((N−O_r(1))/3)+θ((N−O_r(1))/9)。素数定理遂得

log d_r(N)=7N/9+o(N)。                                (2)

共同分母理想在K=Q(√3)的absolute norm则满足

log N d_K(B_r前N系数)=14N/9+o(N)。                    (3)

理由是两个事件的剩余在全部大素理想上均为unit，且全部embedding的清分母上界相同。各p可以由不同n取得最大赋值，这里始终是whole-prefix ideal。

## 3. 对每列同时Euler筛

取S_N为p≤N/3中Q(√3)的split primes，按 `FROBENIUS_EULER_SIEVE_ZH.md` 对每个h_j施同一Euler筛，定义

B_{r,S_N}=F^{−r(r−2)}det(D^i h_{j,S_N})。

筛后的每列在S_N的每个p都全阶整，故det及整数F负幂也整。在未筛的inert primes，单项分母与Vandermonde证明完全保留；两个首坏事件的m=p项仍存在，剩余也不变。因此

log d_{r,S_N}(N)=7N/18+o(N)，
log N d_K(B_{r,S_N}前N系数)=7N/9+o(N)。               (4)

对固定r，筛后的B_{r,S_N}在每个固定q-disk、全部嵌入下也有与S_N无关的范数上界：对每个D^i h_{j,S_N}，直接取Lambert双重和的绝对值；筛只删除积分指标，不会增加前稿的绝对值majorant。于是沿用determinant上界即可，不能误用D^i与Euler算子交换后表面出现的p^{i−2}系数来虚增高度。

这是严格的moving-prefix减半，不需要假设prime cancellation“通常”发生。它和(2)的差别来自改变函数并精确删除积分指标，不是重新命名原type。

## 4. 范围

r固定是上述o(N)的量词。若r随N增长，两个事件的offset、排除坏素数和首项高度都必须重新一致估计。

筛后函数仍是有限个共同curve上holonomic periods的determinant，但其level、target ramification随S_N增长。无uniform-overconvergence证明时，(4)不能直接作为固定family的CDT入口。对每个固定有限S，筛后family的代数独立性与精确rank仍可证明：窗口论证改取充分大的p∉S，首坏项m=p及后续source窗口完全不变；新共同代数域虽扩大但固定，Legendre群仍为SL₂。因此完整PV核及B族三角独立性论证原样适用。这个逐有限S结论不提供S_N移动时的统一cover费用。
