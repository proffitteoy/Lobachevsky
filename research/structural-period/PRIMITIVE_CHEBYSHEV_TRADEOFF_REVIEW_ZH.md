# Chebyshev 峰高代价的独立审稿

相关：[Chebyshev实代价](PRIMITIVE_CHEBYSHEV_TRADEOFF_ZH.md)、[审定](PRIMITIVE_CHEBYSHEV_TRADEOFF_REVIEW_ZH.md)、[峰高resultant](PRIMITIVE_CRITICAL_RESULTANT_ZH.md)、[审定](PRIMITIVE_CRITICAL_RESULTANT_REVIEW_ZH.md)。

2026-09-30。源稿 PRIMITIVE_CHEBYSHEV_TRADEOFF_ZH.md，SHA
d04ccd62970362d1d19234417a7bb3659d170a4774c4ba4a86e3ea6ff0393737。

结论：主链通过；§3“区间等长”须明确为角坐标θ下，X坐标的相邻Chebyshev根区间一般不等长。其余数学无需修改。

## 1. 两侧等号刚性

已核NIST DLMF18.5.2的U_R三角式。U_R(X/2)首一，故p=f−U_R degree≤R−1。源稿在R+1个峰点使用的Lagrange最高项恒等式正确；分母符号恰为(−1)^{R−i}。弱交错足够迫每一非负（或非正）项为0，不要求预先严格交错。因此µ_min≥4和µ_max≤4分别都迫f=U_R，不能漏掉仅部分lobe达到4的情况。

## 2. M分类和均匀网格

f_M根是完整2L实网格的一个子集，最大根确为2cos(π/L)。最大根比较给R+1=L；反向因degree相同且根集为子集，迫完整Chebyshev多项式。

R公式逐类解得：奇M只能奇素数；M≡2mod4只能两倍奇素数；4|M只剩M4。角θ区间此时等长，W=4sin²(Lθ)，moment条件唯一性给S_n=1/binom(2n,n)，进而F_n=H_L^{2n}/b_n。注意等长发生在θ，不在X。

## 3. 圆周率与最终变号

依赖的REPORT系数极限已经审定。固定维系数收敛给上界；对任意靠近最大峰但避开S_*有限零点的固定X，点值给下界，再令X逼近峰即可。因此即使S_*在最大峰正好为0，也不影响指数率µ_max/µ_min。

非负三角多项式的Fourier系数受常数项1控制，其频率只有O(n)，所以sup≤O(n)；与严格大于1的指数率矛盾。由此每个充分大n都变号，不只是一个子列。

结论仅为圆周角权变号及系数代价；源稿正确保留三角形径向抑制、真实有符号积分和净量尚未解决的边界。

最终读回：源稿9aaad979988bf5ca86cd0ec43512b798a5bdf7f0310e138940301d40e4659830已按本审稿只更新审定状态；Chebyshev稿另将等长区间明确为θ角坐标。其余数学未变，最终审定通过，可冻结。
