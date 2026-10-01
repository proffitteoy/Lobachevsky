# p² neutral修正的真实像：不是任意ambient短轨道kernel

2026-10-01。已独立审读通过的接口。明确给出合法correction和实际top-level input像；尚未证明exchange残差在该像上有核。

## 0. 固定level，禁止暗中改变word

固定原奇M，选择奇prime p∤M，预先把共同level定为N=p²M，并按此N重新选择偶r,s满足2r≡2s≡1 modN。exchange word仍是

A^r B^s A² B⁻s A⁻r B⁻²。

不能在pM的旧word上添加p² forcing，却继续引用其mod4pM恒等作用。

## 1. 一条可任意输入方向的已知零period修正

对任意有理odd primitive M方向d，即d∈Q^((Z/M)×)、d_(−a)=−d_a（无需η_d=0），定义

J_d(τ)=[−pG_d(τ)+(p+1)G_d(pτ)−G_d(p²τ)]/[p(p−1)]。

它等于先作Kubert零映射D_p，再作已审half-mode消除映射P_p，因此

η(J_d)=0，C∞(R^k J_d)=0 对所有整数k。

也可直接核：三个η权重之和−p+(p+1)−1=0；三个infinity线性权重之和−p+p(p+1)−p²=0。R重标与odd dilation/trace相容。

再在N阶torsion表示上应用已审A_N=−2R_N(I−2R_N)⁻¹、B_N=(I−2R_N)⁻¹，形成

Ξ_d=H[G_(A_N J_d)(τ)+G_(B_N J_d)(2τ)]。

这里A_N J_d表示对其明确torsion系数方向作用，不对函数值随意相乘。该修正的原η恒为0、全部infinity half-mode为0、forcing与原scalar均满足C^N固定；故可加到原Kubert输入而不引入任何未知η关系。

全部odd scales只是1,p,p²，even scales再乘2。用完整trace公式，Taylor仍在原Q(ζ_M)，只加固定有理分母；实际forcing level至4p²M。是否能解决exchange行必须另验，不能由这些合法性条件推断。

## 2. local p² top-new输入的确切形状

在p局部的primitive additive forcing表示中，本trace方向对local单位缩放是平凡角色（原输入p∤M，trace系数对p-local unit相同）。因此其local部分位于

Y=P¹(Z/p²Z)

的置换模块。令red:Y→P¹(F_p)，E_old为沿red pullback的old子空间，E_new为每个fiber系数和为0的正交补。

最高p²尺度项的local axis线给point向量e_∞；其它较低p尺度项全部落在old部分。投影到new部分后，得到非零固定标量乘

t_∞=e_∞−(1/p)Σ_(y∈red⁻¹(∞))e_y。              (2.1)

这里可以精确核算系数，不借未标定的“权重只改标量”推断。去掉共同forcing因子4/[(1−x)H³]，记U_L(w)=Σ_a w_a Σ_(j=0)^(L−1) A_((a+jM)/(LM),0)，则A_a(Lτ)=U_L(e_a)/L。完整Ξ_d中唯一同时通过mod4 (+1,−1)投影与p²-new投影的项是F_(B_Md)(4p²τ)：原系数为2/[p(p−1)]，二阶τ导数乘(4p²)²，改写为U后除4p²，所以系数精确为8p/(p−1)。所有更低even尺度都属于mod2 old部分，更低p尺度都属于p-old部分，分别被两个投影杀掉。

在U_(4p²)中，numerator为even或被p整除的项本来也属于被杀掉的lower level；余下primitive项按CRT严格因子化。取mod4基向量eχ为e_(1,0)+e_(3,0)在(+1,−1)角色的投影，p² projective line向量为其所有unit倍数的和；若odd-M标签采用共同level numerator直接modM的约定，则投影精确为

[8p/(p−1)] eχ⊗t_∞⊗v_M(B_Md)。

换用按原M-root嵌入对齐的CRT标签时会出现一个固定unit重标，它可逆，不改变input像或以下结论。这里B_M=(I−2R_M)⁻¹明确有理可逆；没有把不明系数算子直接叫作可逆。

因此对同一M方向空间允许d变化时，top-new的合法origin input像是

J(d)=t_∞⊗v_M(d')，                                  (2.2)

其中v_M(d')是odd-M primitive轴向量Σ_a d'_a e_(a,0)，在上述literal-numerator convention下d'=B_Md；其他固定CRT约定只增加可逆unit重标。可将其吸收为d的重新参数。特别它不是整个E_new⊗W_M，也不是所有infinity-fixed短轨道方向。对固定原d、只调1,p,p²三个scalar dilation系数时，top-new local方向更仅是一条线。

这里描述的是input像；完整Γ(2)轨道张成的module可以大得多，不能把两者混同。

## 3. ambient averaging kernel确实存在，但位置不同

在local p² projective模型，X沿horizontal shear。记U∞=−X_p S_p，其固定cusp为a+b=0。对t∈F_p，定义projective line

L_t={((pt−1)b,b):b∈(Z/p²)^×}。

每个L_t在U∞下不变；它们都约化到同一个modp cusp −1。其line向量e_(L_t)满足

P_X e_(L_t)=P_X e_(L_0)，

因为对于b为unit的每条horizontal orbit均恰有一个交点，而b非unit的primitive orbit没有交点。故

e_(L_t)−e_(L_0)∈Fix(U∞)∩kerP_X，t≠0。          (3.1)

这些p−1个向量线性独立，并处于new fiber red⁻¹(−1)。它们与合法input的new fiber red⁻¹(∞)不同。这解释squarefree证明的单射为何在p²失效，却不提供免费neutral解。

## 4. 必须真正解决的矩阵，而不是ambient rank

把已审exchange完整残差的五步group-ring算子作用到(2.2)，记返回(a₂,b₂,k₂)。其top-new必要forcing行仍严格为

𝓡_(N,σ)J(d)=((XS−I)k₂,
                P_X[(S−I)b₂−k₂])=0。           (4.1)

(3.1)只说明在某些向量上第二行可以和第一行的目标空间相容；它没有证明L(d)或完整k₂(d)落入这个kernel。即使(4.1)有解，还要同时匹配old部分与全部原low-log F3–F5。

因此可执行的精确剩余问题是：计算(4.1)在固定input map J上的kernel，并与old层、原η保留及low-log行求交。不是计算整个ambient Fix(U∞)∩kerP_X 的维数。现阶段未证明其kernel非零，也未证明为零。

## 5. 成本范围

Ξ_d的Taylor字段保持，但forcing cover/rank增加至真实4p²M层；(2.2)只减少允许input参数，并不减少完整branch模块收费。多个corrections合成后的首frequency必须从实际有效Lambert numerator重算，不能继续引用原m₀或先前m*。参数bad-prime成本及非cyclic新群的全部root/cusp预算也须等真的固定环成立后计算。

本稿提供一条严格合法的p² correction和其受限actual input像；没有把它当作新填点或CDT证书。

## 阅读导航

[独立审读与准确范围](EULER_EXCHANGE_P_SQUARE_NEUTRAL_TRACE_IMAGE_REVIEW_ZH.md)；[本轮综合结论](ACTIVE_PROOF_MAP_ZH.md#11-r32abel完整格exchange残差与4d素数分层)。
