# Reduced-cutoff 的完整平衡：relation-conditioned 最大 Schur 节省仍不足

2026-10-01。已独立审读通过。固定同一 T=2D homogenized family，J≥D、κ=lim J/D≥1。使用 FOUR_D_CUTOFF 的新p≤4D费用，不能混用旧p≤4(J+D) saving-limit结论。本稿的对象仍是明确的充分上界证书，不是实际辅助乘积下界。

## 1. 现有完整upper与允许的最大改进

令r=[K:Q]，μ=2L(κ+1)，a₀=4(κ+1)。新完整 Γ upper 已是

r[2μ+4+∫₄^(a₀)R_κ(u)A_κ(u)du+Σχ_hA_h]。

它与C_new+(r−1)C_B配合仍不能为负：即使丢掉所有非负积分，使用logS_q≥log4−2−2logL，其下界在κ≥1递增，κ=1时≥8L+2−2logL>0。因此需要真实额外节省，不能仅以cutoff下降宣称可行。

现在给予p>4D所有未知Schur数据最乐观值：消掉所有未强制的负层，并实现B允许的全部正内容。记这些prime的实际B determinant rate为

Δ₄(κ)=∫₄^(2μ)[2−R_κ(u)−A_κ(u)]du。

这是已证0/1/2 Smith profile的准确总量，因此

C_B−Δ₄≥0。                                           (1)

只保留旧高区间已经强制的−2质量2rΣχ_hA_h，而忽略更宽区间可能还强制的负层，这只让假想证书更乐观。继续支付新small band上界8r，则最乐观表达式为

F_opt=8r+2rΣχ_hA_h+C_new−C_B+r(C_B−Δ₄)。              (2)

如果(2)仍正，则单独优化p>4D的Schur rank/content不能令这个证书胜出。

## 2. 真正 relation 不能任取 χ=0

设原非零q确满足Ξ_q=0，支撑大小k。已证严格完全单调/divided-difference定理给

2≤k≤r，且某个χ_H=1满足H≤k−1。

实际cyclotomic参数满足r≤L/2。因而H+1≤k≤L/2，其旧高区间完整，

A_H=(μ−H−1/2)/[H(H+1)]。

该表达式在1≤H≤k−1递减，所以

2rΣχ_hA_h≥2rA_(k−1)
=4rL(κ+1)/[k(k−1)]−r(2k−1)/[k(k−1)]。               (3)

这里并未对无relation的q强加这个限制。

## 3. 支持敏感的 chord capacity

k个非零角均取自mπ/L，1≤m≤L−1，所以最小支撑角≤(L−k)π/L。已审W最大值严格递减，故

S_q≥4 sin(kπ/(2L))^(2L)
       /sin(kπ/(2(L−1)))^(2L−2)
   ≥4e^(−2)(k/L)²。                                 (4)

最后一步使用sin(kπ/(2L))≥k/L，sin x/x递减给两正弦之比≥(L−1)/L，以及(1−1/L)^(L−1)≥e⁻¹。条件k≤L/2确保所有使用的角处于合法区间。

## 4. 新period determinant的明确upper

H的diagonal Hadamard给C_Hankel≤(2κ+1)log4。

径向binomial determinant为
P_s=∏_(i=0)^D∏_(j=0)^(D−1)(m+i−j)·i!/(D+i)!。

逐因子上界m+i−j≤m+D，且∏_(i,j)(i+j+1)≥(D!)^s，故

C_K≤log(μ+1)+1。

所以

C_B≤(2κ+1)log4+log(μ+1)+1。                           (5)

(4)、S_q<4、V̄≥1和C_new=(2κ−1)logS_q+logV̄−log4给

C_new−C_B
≥−4κ[1+log(L/k)]−3log4−log(μ+1)−1。                  (6)

此处需要的是C_B的upper，因为它带负号；方向不能反用。

## 5. 最乐观表达式仍对全部κ≥1为正

置x=L/k≥2。由(1)–(3)、(6)，

F_opt≥F_low:=8r+4rL(κ+1)/[k(k−1)]
 −r(2k−1)/[k(k−1)]−4κ(1+logx)
 −3log4−log(2L(κ+1)+1)−1。                           (7)

因为r≥k，κ的线性系数≥4(x−1−logx)，而log项导数<1/(κ+1)≤1/2。于是

∂κF_low≥4(1−log2)−1/2>0。

在κ=1时，先用r≥k（r的系数为正），再用4kx+1≤5kx，得到

F_low(1)
≥8k+(8L−2k+1)/(k−1)−5−4logx−3log4−log(4L+1)
≥(8k−logk)+(8x−5logx)−7−3log4−log5
≥25−12log2−log5>0。                                 (8)

最后一步因k,x≥2，两个括号函数均递增。

因此：在真正relation方向上，即使p>4D的全部未知Schur层都达到理论上最有利的极端，保留现有8r small-prime charge与当前全部嵌入analytic bound的证书仍不可能为负。

## 6. 下一步必须改变什么

(8)是对所选upper-bound费用体系的统一正gap，不是实际Γ或实际乘积下界。它不能排除原period relation，也不排除同一family在更强估计下成功。

但它确定了下一步：p>4D的Schur-rank-only优化再次不足；必须减少剩余p≤4D的实际费用，或显著加强同一矩阵analytic capacity。要改变D³系数，所需额外总节省至少超过实际F_opt；较弱的统一阈值已经是25−12log2−log5。旧cutoff的障碍并未直接移植，本稿是用新的完整prime profile和relation-conditioned支持约束重新证明。

## 阅读导航

[独立审读与准确范围](BROWN_HOMOGENIZED_REDUCED_CUTOFF_BALANCE_REVIEW_ZH.md)；[本轮综合结论](ACTIVE_PROOF_MAP_ZH.md#12-r33真实渐近受限排除与cofactor理想)。
