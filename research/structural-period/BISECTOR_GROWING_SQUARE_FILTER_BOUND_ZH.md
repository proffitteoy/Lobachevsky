# 增长阶保 period 平方滤波：精确解析上限与现有整格证书的无限障碍

2026-10-01。已独立审读通过，范围见配套审读。只排除现有完整 moment 清分母格加“指定嵌入小、其它嵌入 bounded”的证书；不声称实际最小分母下界，不排除任意 signed 滤波，不证明主猜想。

## 1. 对象确为原 period，允许阶数增长

沿用已审基本族 j_n=Xi+a_n，a_n∈K，固定非零方向 q，以及已审 EXACT_JACOBI_OUTLIER 的最终正定移位 m_N=ceil(kN)，k>k_0(M)。整体变号使最高端点正。令 lambda 为该方向的最大真实率，故 1/16≤lambda<1。

任选 p_N(x)∈K[x]，degree p_N≤N−1，p_N(1)=1；不要求系数、零点或选择规则固定。置 P_N=p_N²=Σ c_(N,j)x^j，则

L_N=Σ_j c_(N,j)j_(m_N+j)=Xi+Σ_j c_(N,j)a_(m_N+j)。 (1)

因为 Σc=P_N(1)=1，period 系数严格保持为1。由于 K 全实，指定实嵌入中

L_N=⟨T_q,x^(m_N)p_N(x)²⟩>0。 (2)

这是同一真实分布与矩阵上的平方滤波，不把参考 Jacobi 的算术搬给实际 moments。p_N 可依赖全部实际 a 数据。

更一般可取有限平方和 P_N=Σ_l p_(N,l)²，只需 degree p_(N,l)<N 且 Σ_l p_(N,l)(1)²=1；下列同样成立。

## 2. 真实 cofactor 是所有这些增长阶滤波的解析最优值

令 G_N=(j_(m_N+i+j))，v=(1,…,1)^t，K_N=v^tG_N^−1v。正定二次型的 Cauchy–Schwarz 给

p_N(1)²≤K_N·L_N，故 L_N≥1/K_N。 (3)

对平方和逐项相加也得 (3)。等号唯一地由 coefficient vector G_N^−1v/K_N 达到。

这里等号解实际上在原 K 中，并不需要已知 Xi：在整基 1,(x−1),(x−1)x,… 中写

G_N=[[j_m,d^t],[d,C]]，d_i=Δa_(m+i)，C_(i,j)=Δ²a_(m+i+j)。

约束 p(1)=1 把首坐标固定为1，其余坐标唯一为 −C^−1d∈K^(N−1)。最小值为

j_m−d^tC^−1d=Xi+a_m−d^tC^−1d=Xi−r_N=1/K_N。 (4)

故无限增长的原域平方滤波没有超过实际 shifted cofactor 的隐藏解析收益；求最优滤波系数也立即碰到同一个 C 的 inverse、最后 Smith 层与 det(C) numerator 新 primes。它并未把完整理想问题绕开。

由已审精确 Jacobi 指数，任意上述滤波都有

limsup_N (−log L_N)/N≤g_k(lambda)。 (5)

若 L_N 本身没有指数率，(5) 仍逐列有效；其理由是每个 N 的点态下界 (3)，不是假设新滤波有固定谱。

## 3. 一个不依赖 k、M、滤波选择的严格数值界

已审公式为

g_k(lambda)=−(k+2)log lambda
 +2 max_(0≤s≤1){H(s)+(k+1)H(s/(k+1))+s log(1−lambda)}。

使用 0≤H≤log2、log(1−lambda)<0、lambda≥1/16，得到

g_k(lambda)≤(k+2)log16+2(k+2)log2
=(k+2)log64。 (6)

log64<9。因此

9h(k+2)−g_k(lambda)≥(k+2)(9h−log64)>0， h=[K:Q]≥1。 (7)

此处 k 可为任意固定 k>k_0(M)，不需要小 k、有限扫描、未移位的正性或 conjectural Green 极限。

## 4. 对当前清分母证书的精确含义

令 d_N=m_N+2N−2。基本稿的整数 D_d=2T L_(3d+1)L_(6d+1) 清全部 a_n（n≤d），因为两 lcm 随 n 整除递增。固定方向 q 的分母只添固定常数。

令 E_N 为全部 c_(N,j) 的最小 integral coefficient denominator ideal，即 E_N={u∈O_K:u c_(N,j)∈O_K 对全部 j}。它是 O_K 的非零整理想，Norm E_N≥1。于是

D_(d_N) E_N

是 (1) 中 algebraic remainder 的合法清分母理想；其 norm 的 log 为

9h(k+2)N+log Norm E_N+o(N)。 (8)

它只是显示格，可能远大于实际 remainder denominator ideal。若使用这套格、(5) 的真实指定嵌入小量，并仅把其它嵌入作为 bounded 或更坏的上界计入，则证书的最佳指数仍至少为 (7) 的正量；额外 coefficient denominator 成本只会更大。

“最佳”在这里指这套预算证书能给出的最有利数值，并非实际整数范数的下界。若新滤波的其它嵌入增长，其预算更坏；若能证明它们指数趋零，则已超出本结论的 principal-only/bounded-other 证书范围，须单独核算。若实际公共 content 改进了 (8)，也超出本结论。

## 5. 正确关闭与剩余入口

本稿严格关闭：在同一 bisector family 上，任意随 N 增长的原域 normalized-square（或 normalized sum-of-squares）shift 滤波，只保留现有 9h-per-index 格，而期待解析加速单独补足范数预算。

它没有关闭：完整 cofactor ideal 的新 gcd 定理；有证明的新 moment denominator content；非平方 signed 滤波（其最终非零性须另证）；或新权重及多嵌入同时衰减。尤其不能把 (7) 误写成真实 denominator norm≥某值。

与 fixed Ore 障碍不同，本稿允许阶数线性增长；与单纯分析上界不同，(3) 给实际全部该类滤波的点态最优性。但主 conjecture 与实际 ideal (btilde)/((ptilde)+(btilde)) 仍未解决。

## 阅读导航

[独立审读与准确范围](BISECTOR_GROWING_SQUARE_FILTER_BOUND_REVIEW_ZH.md)；[本轮当前结论](ACTIVE_PROOF_MAP_ZH.md#7-r28实际算术接口与完整三段词分类)。
