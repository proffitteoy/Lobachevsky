# K₀=0 新族精确角最大值与全嵌入预算复核

2026-10-01。受审源：
- ZERO_RADIAL_LOCALIZATION SHA256：ed3c81c74c31241be5ed4d096f1d016386fe0fc5d2342836508616f4f9b3d990
- K0_ZERO_NORM SHA256：e2bb8b90bff499ec07686f8fd4872577e3c1fabcf16251e863e60b9b30dbed7d

结论：通过所述精确角排序、signed localization 和范数上界；未证明可行算术净量。

## 精确角最大值

H_L及其负值的调和最大值均在边界，原两条径向边为零。弦上 r=cos(θ/2)/cos(φ−θ/2)，微分给(L−1)φ+θ/2=(k+1/2)π。全部m个临界点位于弦内，|u|最大的两个给最大绝对值；m=1时为同一点，L=2亦适用。原端点为零。所得Sθ通式正确，其连续log导数严格负，故所有实际本原角严格排序且无需径向shift。原稿signed Gram证明可直接用此排序，X^(−D)成本仍保留。

## 独立K₀=0估计

1. 取S<a<b<4，H的权在[a,b]至少a^(2J)/(2π)。shifted Legendre系数经仿射代换的增长由T_ab逐次幂控制，C_ab=64T_ab²提供有效平方界。结合已经审定的Toeplitz逆系数，式(2)保留全部变基成本。
2. 实际几何权 W^(2J)X^(−D)=W^(2J−D/2)V^(D/2)，指数非负，给所有嵌入式(3)。η₀含精确(S/a)^(2κ)，充分大固定κ确可令其小于1。这一步并不宣称最终算术阈值同时满足。
3. 双变量monic Chebyshev变换是行列式1的三角解析变换；没有改变原算术格。两个次数和贡献logS_q−log16，权重贡献(2κ−1/2)logS_q+(1/2)logV̄，合为所列C₀。常数和degree0例外仅O(D²)。
4. 非目标嵌入的Ξσ是独立真实period组合，只用其有界常数；没有扩散唯一指定关系。mixed determinant受detB乘exp(O(N))控制，得到全Norm上界。
5. 归一化A B⁻¹时，算术格同时变为BΓ，其covolume乘完整Norm detB，方向和因子正确，未免费删除period determinant。

剩余是同一Γ的足够好的covolume上界；实际双层窗口下界不能替代它。本文未认证任何有限κ使总净量为负。
