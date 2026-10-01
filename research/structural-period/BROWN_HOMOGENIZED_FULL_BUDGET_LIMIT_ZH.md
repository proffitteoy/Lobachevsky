# 完整 prime-budget 充分上界的明确限制

2026-10-01。已独立审读通过。依赖 BROWN_HOMOGENIZED_FULL_PRIME_BUDGET_ZH.md 的式(12)。本稿只检验该特定上界证书，不给实际 Γ 或实际辅助乘积下界。

固定 L≥2、r≥1、κ≥1。完整充分预算为

F=r[2μ+a₀+Σχ_hA_h]+C_new+(r−1)C_B，
μ=2L(κ+1)，a₀=4(κ+1)，
C_new=(2κ−1)log S_q+log V̄−log4。

A_h为非负积分，χ_h∈{0,1}，V̄≥1。period determinant为非零整数，故已存在的渐近系数 C_B≥0。已审实际角排序及最小 chord maximum 估计给

S_q≥4e⁻²/L²。

因为 2κ−1>0，且 r≥1，得

F≥4(L+1)(κ+1)+(2κ−1)(log4−2−2logL)−log4。          (1)

右边对κ的导数为4L+2log4−4logL>0：在L=2为8，且对L的导数4−4/L>0。κ=1时右边等于8L+6−2logL>0。因此 F>0 对所有允许参数成立，甚至不需要任何 χ_h 非零。

结论：当前完整上界证书仍无可行κ≥1。它已包含窗口外及小素数成本，所以不能把局部低-rank窗口的节省解释为全局可行性。由于 (1) 只下界一个人为选择的充分上界表达式，不能据此断言实际辅助 family 失败；若要继续，必须改进尚未确定的实际单层/小素数内容，或得到严格更强的同一矩阵 analytic capacity。

## 阅读导航

[独立审读与准确范围](BROWN_HOMOGENIZED_FULL_BUDGET_LIMIT_REVIEW_ZH.md)；[本轮综合结论](ACTIVE_PROOF_MAP_ZH.md#10-r31新辅助族与完整预算边界)。
