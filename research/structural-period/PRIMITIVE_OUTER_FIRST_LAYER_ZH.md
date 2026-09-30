# 原 primitive 外侧素数窗口：完整第一层的一维有限域和

同一原始本原族：[完整大素数算法](PRIMITIVE_LARGE_PRIME_PROFILE_ZH.md)、[系数理想](PRIMITIVE_COEFFICIENT_IDEAL_ZH.md)、[kernel降度](PRIMITIVE_KERNEL_SECTOR_CARTIER_ZH.md)、[分类](PRIMITIVE_KERNEL_SECTOR_CLASSIFICATION_ZH.md)、[子集第二份密度](PRIMITIVE_KERNEL_SECTOR_DENSITY_ZH.md)、[外侧第一层判据](PRIMITIVE_OUTER_FIRST_LAYER_ZH.md)。各稿有对应独立审定；第一份完整密度及全范数净量仍开放。

2026-09-30。独立短稿，已通过独立审读，见 [PRIMITIVE_OUTER_FIRST_LAYER_REVIEW_ZH.md](PRIMITIVE_OUTER_FIRST_LAYER_REVIEW_ZH.md)。对象是同一 actual-degree Q_n=W^nS_n、P_n 和 raw A_n；不作归一化除 b，也不默认有限域和非零。

## 1. 完整同余

固定 n≥1、deg Q_n=2m，取 p∤2T 的奇素数且 m<p≤2m。因 m≥2n，已审系数格保证 P_n 在 p 处整。定义

T_a(v)=1−(2−X_a)v(1−v)，
R_{n,a}(v)=ℬ_m(P_n)(X_a,v)−Σ_{j=0}^{m−1} T_a(v)^j/(2j+2)。

ℬ_m 是已审完整弦多项式算子，所有端点插值项先因 P_n(X_a)=0 消去。

则对每个𝔭|p，有

**pA_{n,a} ≡ [v^{p−1}]R_{n,a}(v)
 =−Σ_{v∈F_p}R_{n,a}(v) mod𝔭。** (Outer1)

这是完整求和后的同余。R 的系数在相应未分歧局部环整，先约化到剩余域再在其素域 F_p 上求和。

## 2. 证明与次数界

标准径向矩按三角形的半径ρ与弦参数v分解，恰有

μ_j(X_a)=1/(2j+2)∫₀¹T_a(v)^j dv。

m<p 且 j<m 保证 2j+2 不是 p 的倍数：它是小于2p的正偶数，而 p 为奇数。完整 Raw 公式因此给精确等式

A_{n,a}=∫₀¹R_{n,a}(v)dv。

其中 deg R≤2m−1≤2p−3。对任何此次数的 p 整多项式 R，积分中分母 d+1 唯一可能的 p 倍数是 p，故 p∫R≡[v^{p−1}]R modp。

又 ∑_{v∈Fp}v^d 仅在正指数 d 被 p−1 整除时为−1，常数项之和为p=0。次数小于2p−2，故唯一贡献是 d=p−1，证明后一等号。不存在未保留的第二个 residue 或端点项。

若 p>2m，同一 polynomial degree 已小于p−1，所以右边自动零，原 A 在 p 整；这里真正有内容的窗口正是 m<p≤2m。

## 3. 方向判据及剩余分布命题

对整数方向 q，定义完整方向多项式

R_{n,q}(v)=−Σ_aq_aν_a R_{n,a}(v)，
Λ_{n,p,𝔭}(q)=−Σ_{v∈Fp} R_{n,q}(v) mod𝔭。

原共同格在此窗口已保证至多单层，故

- Λ≠0 当且仅当 v_𝔭(a_n(q))=−1
- Λ=0 当且仅当 v_𝔭(a_n(q))≥0

不能由各个坐标非零推断方向非零。也不能像 kernel 的有限小权重那样，先验把 Λ 当作一个固定代数数的 Frobenius：这里 R_{n,q} 随 n 改变，且 p 在比例窗口中移动。

若要给该整个第一copy窗口的实际密度，所需精确命题是控制

Σ_{m<p≤2m, p∤2T} Σ_{𝔭|p} f_𝔭·1_{Λ_{n,p,𝔭}(q)≠0} log p

在 n→∞ 时的归一化渐近。本文给了其完整有限域判据，没有证明此指示函数可取1、没有证明它有极限，也没有把它识别成某个已知 Fermat quotient 或 p-adic L 特殊值。该窗口只需模p，不需要引入 Wilson quotient 或模p²单位阶乘lift；若未来将此有限和转换为有限 polylog，仍须保持所有截断与方向项。
