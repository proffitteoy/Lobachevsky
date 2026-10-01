# Balanced-pole 实际双层窗口复核

2026-10-01。受审源 SHA256：b0d19c16b969ef55d22a6e61b70e9612d9982c39921fe046357488dbc2e637f4

结论：通过所列条件；不是全部参数失败或完整范数不等式的结论。

- 原 entry 展开后的所有 scalar terms 满足 t≤4(J+D)、m₀≤m≤m₁。所列 prime 区间保证每一项 floor(m/p)=H 相同，且 t<p、p²>2m+2。故可以对已审 scalar residue 做整个整数有限差分，而非移植旧矩阵秩。
- 固定非零 c_H 的 norm/分母仅排除有限素数；good p 不分歧，ν_p 为单位。矩阵首层等于单位 γ 乘新 B，p>4(J+D) 确强于新 B 的单位阈值。因此实际 A=p⁻²U，U 在整个地方整数环可逆，stack 全部指数精确为−2。
- 窗口端点除以 D 后为 a,b。固定全部参数再令 D→∞，PNT 与 N=(D+1)² 给2[K:Q](b−a)D³。有限坏素数及平方条件不改主项。
- 对 Γ 的 covolume 符号正确：负 Smith 指数增加费用，正指数减少费用。用整个新 period determinant 上界扣除全部可能正内容，得到真实 covolume 下界，而非只拿显示清分母代替实际格。
- K₀ 的线性增长系数是在每个 K₀ 先固定后取 D 极限得到；没有混用 K₀随D增长的误差。下界尚未与完整解析 determinant 的成本合并，故只能排除把强 localization 当作免费这一说法。

依赖：已审原 scalar 首层式、前稿已核新 period determinant 和全素数正内容上界。没有共轭任何未知实 period 关系。
