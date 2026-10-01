# Non-complementary forcing 字段门槛：独立复核

结论：PASS（修正后的字段范围）。2026-10-01。

源 EULER_NONCOMPLEMENTARY_PARAMETER_FIELD_REPAIR_GATE_ZH.md
SHA256：58622c28c228e07b52e30728f5c84ce55ae23a713cf3888ef7c95a60ed77aca4。

审查所需唯一修正：number-field/linear-disjointness 部分须 β,γ 为有理数，使 E=Q(z,w) 真为有限 Abelian Galois extension。作者已明确加入此条件；纯矩阵及 norm 论证仍允许任意实 β,γ。

## Complex rows 与 real-input norm

完整独立参数 update 已在配套 one-origin 审查中逐块重算。β=γ=1/3、r=2 时 t=ω、u=2ω²、f=3+3ω，精确得到 A=−3−2ω、B=8+7ω，以及 conjugate(A)B=−22−5ω。Q 与 I 为独立实 operators，因此确无一个共同 phase 使整条 row 为实。rational Taylor kernel coefficients 本身不保证 monodromy entries 为实。

对 real c,d，已审 cross coefficient C_g 是实数并在 g↦g⁻¹ 下变号。complex R 的 R*R coefficients 则在此变换下互为共轭。逐对之和因此纯虚，其实部为零；positive Hermitian norm 给所写 exact norm splitting。这允许 arbitrary complex rows，但需要两类输入系数为实。它与先前 real-row、complex-input 定理的假设交换准确，没有把两者错误合并成 arbitrary complex R,c,d 的结论。

## 字段下降的确切条件

对最终明确的 rational parameters，E 与固定 finite-array coefficient field K 均为 Abelian Galois number fields；F=E∩K 后 E/F、K/F 线性无关。将 R 用 E/F basis 展开，在实际 faithful finite coefficient model 上 R(A+B)=0 迫每个 R_i(A+B)=0。F totally real 使 R_i 是 real rows，即使 c,d 在 K 中非实，前置 real-row 定理仍适用。所以 RA、RB 分别为零。

此处仅对已知 finite matrix entries 作字段分解，不对未知 η/Ξ 关系取共轭。K 必须确实包含当前 normalization 的 torsion coefficient arrays；不能只按缩小后的 Taylor-ratio field 判定 E∩K。最终源已保留该限制。

prime p 且 parameter denominators 与p互素时，cyclotomic disjointness 给 E∩K=Q。因此 β=γ=1/3 对 p≠3 在所述同-field范围不能救活 affine forcing。扩域后条件可能不再成立；原文未将其宣布为绝对不可能。共享非实 intersection 与允许非实 neutral coefficients 只是越过现有两条 noncancellation 论证的必要门槛，不证明 kernel 存在。

## Normalization 与 embeddings

原 Lambert coefficients 为纯虚代数数，选非零 α₀ 后 base 的 coefficient ratios 为实。用已知非实代数 scalar 乘 rational Bernoulli-neutral basis 保持其独立零 target period，不引入 π²；但必须保留它在 finite-array field 中的真实值。

若 raw neutral scalar 为√−3，整体除α₀ 后 multiplier 为√−3/α₀，虽为实数，也不能删去可能出现的第二 embedding。其可能的二次字段说明与 Abelian original coefficient field 相容：固定所有 normalized ratios 的 automorphism 对全部原 coefficients 只能乘一个共同实有限阶 scalar，即±1，因此 α₀² 已在 normalized field 中。实际两种 embeddings 的 mixed-word 条件仍须分别证明。

Taylor kernel 的 rational 参数本身不因代数 embedding 改变；不能把 parameter-field conjugation 偷换成另一个 β、γ 的 Taylor kernel。

## 完整核费用与批准范围

对约分 a/b，p|b 时 (a/b)_n/n! 的 denominator slope 为 v_p(b)+1/(p−1)，而 p∤b 没有新的正线性 kernel slope，故 C(b)=b∏_(p|b)p^(1/(p−1))。两核费用相乘：C(3)C(2)=(3√3)·4=12√3；相应4p^(p/(p−1))及p^(2p/(p−1))也正确。

这些是 kernels 的费用。parameter prime 与 conductor 重合时，尚未证明完整输入乘积的 exact local radius；不得套用 coprime 情形。受控 quadratic extension 必支付真实 degree、全部 embeddings 和各自 domains。没有把一个候选的失败推广为 all-word theorem。

批准 complex-row/real-input norm 排除、明确字段交条件下的 descent 排除与所示受控 escape 门槛及核成本。未证明新 scalar-fixed loop、完整 forcing kernel 可解或 capacity 增益；更长 words、其它 neutral images 和完整原单η low-log 行仍需审查。
