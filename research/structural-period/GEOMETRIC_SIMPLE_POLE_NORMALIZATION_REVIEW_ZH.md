# 简单极点真实系数归一化的独立审读

相关：[Cartier 下一层](GEOMETRIC_CARTIER_NEXT_REDUCTION_ZH.md)、[素数窗口](GEOMETRIC_PRIME_WINDOW_BOUND_ZH.md)、[简单极点归一化](GEOMETRIC_SIMPLE_POLE_NORMALIZATION_ZH.md)、[高极点统一格反例](GEOMETRIC_HIGH_POLE_WEIGHT_TWO_OBSTRUCTION_ZH.md)。各稿有对应独立审定。

2026-09-30。逐式独立审读 `GEOMETRIC_SIMPLE_POLE_NORMALIZATION_ZH.md`，源稿 SHA256：fb41f7dab8ea64763261de11b41c3a6331dc89a9f9d9037b5a859f85d7450d1c。

结论：全素数分母引理 (B)、完整共同整数格 (Integral)、外侧 prime window 降一层及 3L[K:Q] 预算均通过。无有限扫描参与证明；高极点未作无根据推广。

## 1. 全 p 分母引理

设 e=v_p(n−j)，a=floor(log_p(2n))。由于 j 与 n、2n−j 与 n 在模 p^e 下相同，Kummer 加法的前 e 位进位及向第 e 位的传入进位完全相同。第 e 位及以上至多有 a−e 次中央进位。因此

v_p binom(2n,j)−v_p binom(2n,n)−e≥−a。

这直接给分母整除 L_(2n)，包含 p=2 与 e=0；不需要排除小素数或引入阶乘界。

## 2. 完整非径向项

F_n=H_L^(2n) 的 paired monomial 系数除 b_n 后为带符号 binom(2n,j)/binom(2n,n)，频率为2L(n−j)。因而 angular primitive 的全部系数由2L·L_(2n)同时清分母。

每个完整弦多项式积分的次数至多2m−1，其分母整除L_(2m)；整数反对称 Laurent 商不会引入 sinθ 或顶点分母。因为 L_(2n)|L_(2m)，非径向项由2L·L_(2m)²清除。径向项的共同系数归一化为1，矩格给同一因子。这是完整系数比值的全素数论证，不能简化成“删去4^n”。

## 3. 外侧窗口与真实对象

m<p≤2m 时 p>2n，而且 p 不整除2L及频率2L(n−j)。对径向矩，0≤j<m 的额外因子2j+2是正偶数且<2p，因此不被奇素数p整除；lcm只含单层p。非径向单次积分也至多单层p。因此此窗口的共同分母确可从p²降到p。

小素数及其高次幂总对数成本为o(n)。剩余两窗口按素数定理合计2m+(2m−m)=3m，得到所列 limsup≤3L[K:Q]。这不是某一坐标的界，同一个有理整数因子清全部共轭及任意整数方向。

b_n>0 且 b_n∼(πn)^(−1/2)，所以除以它只改变实估计的多项式因子，任意关系方向的最终非零也保留。其它嵌入仍须保留原未知 period 主项；该归一化没有非法共轭数值关系。

## 4. 边界

高极点中 γ_(t,k)/b_(n,t)=(-1)^k/[2k binom(m,k)b_n] 正确，但完整边界多项式除 b_n 的新分母尚需独立论证。原稿明确不推广到 t>0，是必要限制。

已证的是新的同一对象 gcd/共同分母预算，不是净范数衰减或主猜想证明。

最终读回：源稿只增加审定状态与本审稿链接，数学不变。最终源 SHA256 为 c81dee75b34297e8f4aba08eee3dd1ded8fee886b9f152537921433e858fcd68。
