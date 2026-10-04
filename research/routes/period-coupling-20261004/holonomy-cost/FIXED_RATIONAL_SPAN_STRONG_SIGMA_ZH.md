# 固定有理张成的 strong-σ 下限

2026-10-03。此命题只限制所述 strong-σ 接口，不排除较细 holonomic relaxed 判据。

## 11. 固定有理张成的 strong-σ 费用下限：完整证明附录

设g为专稿的实际非零germ，或通用稿的固定weight germ，其first-crossing常数为β_l=1/t_l。设有限个Z_i∈K[[t]]满足g=Σ_i r_i(t)Z_i(t)，r_i∈K(t)固定。各Z_i具有合法共同staircase LCM array和各自固定coefficient-index指数E_i。

1. 取c≥0，使全部r_i在0的pole阶≤c
2. 清掉固定代数分母，把r_i写成t^(−c)A_i(t)/B_i(t)，A_i,B_i∈O_K[t]、B_i(0)≠0
3. 排除B_i(0)、清分母常数的素理想支持；剩余每处r_i的全部Laurent系数都整
4. 因而g前n项的共同分母指数≤全部Z_i前n+c项的共同分母指数
5. 对每层l，取good p→∞、n_l=ceil(t_l p)+R，其中R是该固定germ的block长度
6. 已证g的这个prefix共同分母至少含p^l；故Z族前n_l+c的共同分母也至少p^l
7. p充分大时n_l+c<p；这些prefix中每个k≥1的k^(E_i)均为p-unit，常数项只产生固定坏素数
8. 由staircase列单调性，最后行的LCM乘积在索引n_l+c处覆盖所有Z_i的整个prefix
9. 每个固定β列的LCM在此至多含一层p，因此至少l个最后行参数≥p/(n_l+c)
10. 令p→∞，得到最高行的排序参数γ_l≥1/t_l，尤其σ_m≥Σβ_l；专稿中σ_m≥13/2

它涵盖固定K(t)换基与固定有理diff-gauge后仍生成原g的情形，不需要变换在0为unit，但只允许固定的有限prefix损失。没有证明每一行仍收费13/2，也没有证明τ^(♭♭)或任意finer profile下界。因此只能据此约束直接strong-σ版本的入口；不能把它登记成全部holonomy方法的失败定理。
