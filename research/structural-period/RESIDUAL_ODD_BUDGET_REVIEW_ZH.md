# 同一 Catalan minor 全 odd 证书预算的独立审定

相关：[真实半周期接口](ANTIPERIODIC_RESIDUAL_INTERFACE_ZH.md)/[审定](ANTIPERIODIC_RESIDUAL_REVIEW_ZH.md)、[全 odd 预算](RESIDUAL_ODD_BUDGET_ZH.md)/[审定](RESIDUAL_ODD_BUDGET_REVIEW_ZH.md)、[同 p 全层优化](RESIDUAL_ALL_LEVEL_GCD_ZH.md)/[审定](RESIDUAL_ALL_LEVEL_GCD_REVIEW_ZH.md)。

2026-09-30。审定 [RESIDUAL_ODD_BUDGET_ZH.md](RESIDUAL_ODD_BUDGET_ZH.md)，初始 SHA256：80c807331041e6fa232b9d3fd10c97f078f6cdfe005d0264f9cdc7666de9d045。全文通过：显示证书的乐观未截断预算有严格正二次下界 L(1/20)>0.2，合法正部证书只会更大。这是否定该显示预算的有效性，不是否定真实最小分母、Catalan 无理性或一般猜想。

## 1. 原文对象与可恢复内容

核读 [Sun v1](https://arxiv.org/pdf/2609.04176v1) 印刷 pp.8–10，式(4.5)、(5.7)–(5.11)，以及已审真实固定 A₀ minor 的 Selberg 主项。正文 C_Q、全行范围 U=2B+S+2 与 λ_Q 精确匹配，未使用 Sun Proposition9.5。

原 Cauchy–Binet 项恰含固定 V(J)=F_S、两份 V(I)、行阶乘、Π_i、Cauchy 分母及两份列阶乘；原局部层丢弃了 V(J) 与整数 Ψ_A。恢复 V(J) 的奇部在每个 p 的全部层均合法，给 D_p=v_p(F_S)+Σm_(p^ν)。2 部已经在 C_S=S(S−1)+2v₂(F_S) 中，不能再恢复一次。

上述赋值解释处于原 G=a/q 的假设下。若最终计入 q^S 的实因子，只额外出现 Slogq=O(B)，不改变本篇的 B² 裁决。

## 2. 正部及 primitive 的方向

完整 primitive scalar 是 2^(−v₂(F_D)−C_S)qhat；保留同一个原 P_B 和 F_D。奇素数的 baseline 为 A_p=v_p(P_B)−v_p(F_D)。合法分母成本必须取 [A_p−D_p]_+，不能沿用旧的逐层非负保证到恢复内容之后。

直接恒等式

[A_p−D_p]_+−A_p+D_p=[D_p−A_p]_+≥0

核准 K_clip≥K_opt。故只要乐观量有正的 B² 下界，正部只能强化该显示证书的失败，不能把它翻成负预算。这里没有把“上界证书为正”误称为“真实整数化净量必为正”。

## 3. I_top 的全层有限不等式

I_top={2B,…,2B+S−1} 对应 Pascal 矩阵下三角且对角全1，det=1；它属于原全行允许范围。连续块 collision 精确为 Φ_Q(S)。Σfloor(i/Q)=C_Q，另一个阶乘层是 Φ_Q(S+3)−Φ_Q(3)，从而 λ_Q(I_top)+Φ_Q(S) 正好等于正文(2.2)。

δ_Q=−Σ_(r=0)^2[floor((S+r)/Q)−floor(r/Q)]≤0，对全部整数 Q≥1 成立。m_Q≤λ_Q(I_top) 给每层的上界，不要求这个测试集是任何一层的实际最优集。

全部奇 prime powers 求和时，2Φ_Q 给 2logF_S−2v₂(F_S)log2，2N_B 给 logΠ_i，N_S 给真实奇线性 Cauchy 因子，两个指示项给完整 ψ_odd。故(2.3)没有遗漏外侧素数区间。将其代入带负号的 K_opt，得到的是下界(2.4)。C_S 中的 2v₂(F_S) 与右侧精确抵消，余下 −S(S−1)log2；没有 dyadic 内容的重复剥离。

## 4. 全二次主项和固定常数

逐项核算得到：log minor 的 B²logB 系数 2ρ；−2logF_S 的系数 −ρ²；−ΣlogΠ_i 的系数 −2ρ；Cauchy 奇因子的系数 +ρ²。四项精确抵消。

PNT 的 [DLMF 25.16.3](https://dlmf.nist.gov/25.16.E3) 确为 ψ(x)=x+o(x)，删去 2 幂只差 O(logx)。i∈[2B,2B+S) 上可统一使用该误差，S 项总和仍为 o(B²)。两倍 ψ_odd 总主项是 8ρ+2ρ²。

余下 −ρ²logρ、阶乘的 +3ρ²/2、ψ 的 +2ρ²，以及 dyadic −ρ²log2 与 Cauchy +ρ²log2 的相消，恰给(3.2)。I_P、I_C 的积分原函数 J″(x)=logx，四角差分(3.3)正确。取 S=floor(B/20) 的差异为 O(BlogB)，不改 liminf。

已检查并重跑 [verify_budget_constant.py](residual-minor-constants/verify_budget_constant.py)：有理区间算术正确处理负乘数及区间减法；400 项 atanh log 级数采用明确余项。它严格认证

0.20184182725<L(1/20)<0.20184182726。

此数字是已经证明的下界系数 L 的值，不是 K_opt/B² 完整极限的声称，更不是实际最小分母成本。常数认证不使用 prime/minor 参数扫描。

若不恢复 V(J)，需加 logF_S−v₂(F_S)log2；其 B²logB 主项为 ρ²/2，在 ρ=1/20 为1/800。v₂(F_S)=O(S²)，不会抵消这个对数增长项。

## 5. 其它可见内容及边界

固定 A₀ 的精确 Pascal minor (4.1) 可由提取阶乘后下降次数多项式的 Vandermonde 得到，两个排列符号互相抵消。I_top 的值1证明整个 Pascal minor 家族 gcd=1，但不排除它与其它因子的联合 p-adic 内容。

U−U₀=3 只增加 Ψ_A(I)=∏(U−i)(U−1−i)(U−2−i)。其全体 gcd 整除 I_top 取值，该正整数对数 O(BlogB)，不能独自改变 B² 主常数。两份 V(I) 的赋值已经在 λ_Q 的 collision 项中，不能额外重复提取；其 dyadic 贡献也不能无理由增加到三份 v₂(F_S)。

同 p 不同层不能同时极小的改进、真实尾的额外赋值、最终 Cauchy–Binet 求和消去，均不由此证书排除。本篇没有计算这些真实额外 gcd。结论只关闭“现有 Selberg 实主项配这套 termwise 显示证书会自动为负”这一接法，范围准确。

最终读回：正文仅更新审定状态及审稿引用，数学未变。最终 SHA256：d32ba1183233efc0bb1bd14a6d9cc348a3450459db51c4c831edeed28364bd50。完整通过并冻结。
