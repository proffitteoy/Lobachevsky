# 直接 LCM 上界证书的全参数正预算

2026-10-01。已独立审读通过。这里只证明已明确写出的充分上界无法成为负数，不证明 balanced family 或实际 Γ 失败。

采用 K₀=0、κ≥1/2，r=[K:Q]≥1。直接分母稿的精化实际 Γ 上界与已审 norm 上界合起来给预算

F(κ)=r{6Lκ+(9L+3)/2}+C₀(κ,q)+(r−1)C_Hankel(κ)。

设 q 非零；S_q 为其非零支撑角的最大 W 值。所有实际角是 mπ/L，1≤m≤L−1。由已审严格 chord-max 顺序，

S_q≥S_* =4 sin²(π/(2L)) [sin(π/(2L))/sin(π/(2(L−1)))]^(2L−2)。

sin(π/(2L))≥1/L；函数 sin x/x 在 (0,π/2] 递减，故方括号≥(L−1)/L。又 (1−1/L)^(L−1)≥e⁻¹。因此

log S_q≥log4−2−2logL=:b_L。

V̄≥1，所以 C₀≥(2κ+1/2)b_L−log16。Hankel determinant 是非零整数，其已审渐近系数 C_Hankel≥0。因此

F(κ)≥6Lκ+(9L+3)/2+(2κ+1/2)b_L−log16。

右边对 κ 的导数 6L+2b_L=6L+2log4−4−4logL>0（L≥2；在 L=2 为8，且导数对 L 为6−4/L>0）。故 κ≥1/2 时最小值在1/2，并为

(15/2)L−3/2−log2−3logL>0。

在 L=2 此值=27/2−4log2>0，对 L 的导数为15/2−3/L>0。于是 F(κ)>0 对所有 L≥2、r≥1、κ≥1/2 成立。

结论：即使去掉所有增长的坏素数基数，当前直接双 LCM 子格上界也不能提供任何可行 finite κ。该结论没有使用未知 period relation，不是实际 determinant 或实际 Γ 的下界。要继续这一 family，必须严格改进实际有限位净内容或 analytic 上界；仅调 κ 或引用该子格不足。

## 阅读导航

[独立审读与准确范围](BROWN_BALANCED_POLE_DENOMINATOR_LIMITS_REVIEW_ZH.md)；[本轮综合结论](ACTIVE_PROOF_MAP_ZH.md#9-r30精确局部分母与新矩阵边界)。
