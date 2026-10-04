# 完整混合source的分组可观测 Smith 上界

2026-10-04。此上界立即使用已证A1惯性结果，不必等待A7第二image。仍是同一个实际stripe辅助数，保原顶部、整权及全部内部深层素数。

## 1. 分组minor引理

消所有h0、h1单位层后，内部按source分块为p²H_i，cross为pZ_i，scaled top为

C−Σ_i w_i Z_iᵀ H_i⁻¹Z_i，C整，w_i整。

把source分成组g，令t_g=rank((纵向合并的Z_i)_(i∈g) modp)。组g尚余的h≥2按降序为h_(g,1),h_(g,2),…，原p²D的指数为h，故H的指数为h−2。

若determinant展开选取组g的j_g个方向，共Σj_g≤s，那么任何对应cross minor沿组行作Laplace展开时，都至少含

p^(Σ_g max(j_g−t_g,0))。

理由是每组任意j_g阶minor的模p秩≤t_g；选取哪些顶部列不影响该整除性。左右两个cross都满足该界，source内左右Smith整基变换亦保持它。故完整实际scalar满足

v_𝔭 den(b_q) ≤2s+
 max_(j_g≥0,Σj_g≤s) {Σ_g Σ_(l≤j_g)(h_(g,l)−2)
                         −2Σ_g max(j_g−t_g,0)}。          (1)

零阶项使最大值至少0。各j_g不超过该组剩余方向数。不同组可能共享同一boundary，但这里未假定它们的图像直和；Laplace给的是合法upper，可能还存在更强的联合抵扣。

等价地：对每组，将最大的前t_g个h赋成本max(h−2,0)，其余赋成本max(h−4,0)；将全部组的成本合并后，只取最大的至多s项。若对某组仅知道t_g≤s，则它暂保全部max(h−2,0)。此等价性来自各组所列成本本来随h降序，最优选择总可取组内prefix。

## 2. N12已证的完整全类带版本

固定原混合符号q₁>0、q₅<0；source为A1与A7，均用原实际D_i。其他整体反号按原符号规范处理。全带仍为p>3、p≠241、(2L+9)/3<p≤L+1。

现在已有严格的完整upper：

- p≡1：两source第二image都成立。全部方向成本max(h−4,0)
- p≡7或11：A1第二image成立。A1成本max(h−4,0)；A7仍用max(h−2,0)
- p≡5：A1实际第二boundary仅支撑±r两列，共同rank≤2。A1仅最大的前两个h保max(h−2,0)，其余用max(h−4,0)；A7仍用max(h−2,0)

每一行最终均将两source合并，只取顶部s个最大成本，再加2s。没有按每source各取s后冒充最精确共同截断。

A1不同共轭source若同处一个实际prime计算，其column support仍为相同±r，故合并A1组的rank界仍是2；惯性 residue field Fp²不改变证明。这里没有把A7的数例rank0当成全阶定理。

## 3. 审定输入和全prime拼接

p1第二image由 EXACT_ARM_RADICAL_AND_SECOND_IMAGE 及其独审；A1的e5/e7由 INERT_A1_SECOND_BOUNDARY_RANK 及独审；A1的e11由 A1_ELEVEN_SECOND_IMAGE_ADDENDUM 及独审。第一image及局部整性来自全剩余类带定理。

在全prime denominator ideal上，将(1)及上述各类版本与原完整理想upper逐place取min。所有带外prime、241、固定原坏prime、新numerator primes一概保留原完整处理。

本改进控制了完整混合aux的一部分真实共同约消，即使A7后续image仍开放也已有效。它没有证明总norm费用低于 C_J，也没有把displayed upper的2s基项当作actual lower。
