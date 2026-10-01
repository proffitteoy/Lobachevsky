# winding −2 的exchange lift：完整Euler残差与实际第一障碍行

2026-10-01。已独立审读通过；尚未解出该word的neutral image。本文不给新固定环。

## 0. 指定输入和word

使用已审Kubert all-directions输入，奇N=pM，原η_c=0，实际原向量v，完整原矩阵X₀,S₀，有限forcing矩阵X,S。原输入满足X₀v=v、(S₀X₀)^Nv=v；target阶2N。

取偶整数r,s，均满足2r≡2s≡1 modN。令D=A^rB^sA^r，取

W=D A² D⁻¹ B⁻²
 =A^r B^s A² B⁻s A⁻r B⁻²。

有限参数矩阵D modN为[[0,−1],[1,0]]，mod4为I。故W≡I mod4N，而其B-winding严格为−2，与所有奇N互素。这个congruence事实只保证原forcing作用为恒等，**不保证Euler forcing、原cocycle或scalar返回为零**。

左端A^r只旋转origin局部支，不改变有限覆盖可填性。故可填测试等价于测试

W'=B^s A² B⁻s A⁻r B⁻²。

## 1. 本实际forcing模块的额外结构

共同torsion level为4N。原odd N方向及其trace/dilation展开，在CRT分解中属于“odd N因子为odd、mod4因子为even”的sector；这一性质由distribution的等变性保留。

在Γ(2) mod4的abelian作用中，X^N及(SX)^N均为中心算子。前者固定指定输入（Xv=v），后者也固定它（已审N阶∞恒等式），所以二者在整个实际循环模块W上都为I。

在上述odd/even sector，直接CRT矩阵比较给

(SX)^N=−X^N S^N。

因而本实际W上

X^N=I，S^N=−I。                                 (1.1)

尤其Fix(S)=0。这里不是从nominal level猜测无S不变量；使用的是已审输入的两个实际固定事实和其CRT parity。

## 2. 精确压缩递推，原模块和forcing模块均可用

为避免Euler参数与整数s混淆，记σ=2−z−z⁻¹=4sin²πβ。

H_j(U)=(U^j−I)/(U−I)，
T_j(U)=(U^j−I−j(U−I))/(U−I)²，j∈Z，

均按Laurent多项式理解，包括负j，无谱逆假设。

对压缩状态(a,b,k)，完整双Euler矩阵严格给

A^j:
 a↦X^j a+H_j(X)(S−I)b+T_j(X)(S−I)k，
 b↦b+jk，k↦k；

B^j:
 a↦a，b↦b，
 k↦S^j k+H_j(S)[F_σ a+G_σ b]，

F_σ=(X−I)²+σX，G_σ=(X−I)(S−I)−σI。

同一式用X₀,S₀即为完整原模块的κ递推。它没有丢掉η-cocycle，也无需构造c,d后再猜κ。

## 3. W'的全参数closed group-ring残差

以下X,S先可理解为完整原矩阵；最后应用π得到forcing。初始v满足Xv=v。按右至左定义

k₀=σ H_(−2)(S)v，
a₁=v+T_(−r)(X)(S−I)k₀，
b₁=−r k₀，

k₁=S^(−s)k₀+H_(−s)(S)[F_σ a₁+G_σ b₁]，

a₂=X²a₁+(I+X)(S−I)b₁+(S−I)k₁，
b₂=b₁+2k₁，

k₂=S^s k₁+H_s(S)[F_σ a₂+G_σ b₂]。              (3.1)

返回状态精确为(a₂,b₂,k₂)。a₂,b₂的σ次数≤2，k₂次数≤3。所有r,s,N均保留为参数，不是固定conductor/word表。

若使用原X₀,S₀，记结果(a₂⁰,b₂⁰,κ₂)；若使用forcing X,S，记结果(ā₂,b̄₂,k₂)。二者由π相容。

## 4. E1在此模块的严格化简

取P=N⁻¹ΣX^j。因为Fix(S)=0，已审偶level forcing常数period推导中的q=p−Sk必为0。因此E1等价于以下**两条完整函数向量条件**：

F1=(XS−I)k₂=0，
F2=P[(S−I)b̄₂−k₂]=0。                           (4.1)

证明：若E1成立，k₂=X p、p=S k₂，故F1；且Pp=P(S−I)b̄₂、Pk₂=Pp，故F2。

反之，F1给(S−I)k₂=(I−X)S k₂，故R=P(S−I)k₂=0。用 (T/N)(I−X)=I−P，E1定义的p等于

S k₂+P[(S−I)b̄₂−S k₂]。

而F1还给P S k₂=P k₂，故F2使p=S k₂。随即SXp=p，E1成立。

F1、F2都在已审实际faithful forcing模块判零。W在原finite congruence quotient为I并不蕴含其中任何一条。

## 5. 全部剩余原period行，未省略低log

为把全部残差定义成全空间上的线性算子，令E_C为forcing Fix(SX)的有限平均投影，J_C为该空间到唯一(S₀X₀)-固定原lift的线性映射；对任意输入先定义ρ=J_C E_C(S k₂)。当F1、F2均零时，E_C(S k₂)=S k₂，故这正是所需唯一lift。完整origin可填还恰须

F3=(S₀−I)κ₂−(I−X₀)ρ=0（实际原函数），
F4=4f₂a₂⁰−Tc((S₀−I)b₂⁰−ρ)=0，
F5=2Tc(a₂⁰)−4f₂a₂⁰+Hc((S₀−I)b₂⁰−ρ)=0。       (5.1)

这就是已审E2–E4的具体输入。(3.1)、(4.1)、(5.1)合起来给该word的完整closed residual。原单η及所有known distribution恒等式均可使用；没有引入新的Euler finite parts，也没有把原η的共轭分别置零。

## 6. 尚未解决的neutral image与一个合法修正族

本稿尚未证明(4.1)对所有非零允许输入无核，也未找到同时满足(4.1)、(5.1)的非零输入。尤其F2只是目前最明确的第一障碍行，不是一个已经证明无法消除的标量。

可合法扩大输入的方式是：预先固定共同奇level N，取完整odd Kubert distribution零方向D_d c=T_d c−d⁻¹Ic（d为选定odd divisor的相应trace），使其η严格为0。再用已审R-compatible两尺度算子与一个已知Kubert half-mode清除算子，得到真正的neutral修正函数Ξ_d。所有roots必须先放入同一N，(3.1)才能对这些修正一同计算；不能每次增加level却保留旧word的congruence核判断。

必须实际验证

(F1,F2,F3,F4,F5)(v₀) 位于这些Ξ_d的残差像中，

且修正系数有理、最终输入非零。已审原cusp行的满射不证明这里的像满射。若加入新的odd scales，原Taylor字段可借完整trace公式保留，但实际forcing cover/rank与新的m*及参数bad-prime账本仍须全部重算。

目前没有取得该像包含，故本稿不是新CDT证书或新scalar稳定子。它将exchange候选从“finite congruence identity”落实为五条精确actual residual，后续必须解这些行，不能回退到只检查最高symbol或有限jet。

## 阅读导航

[独立审读与准确范围](EULER_EXCHANGE_LIFT_COMPLETE_EULER_RESIDUAL_REVIEW_ZH.md)；[本轮综合结论](ACTIVE_PROOF_MAP_ZH.md#11-r32abel完整格exchange残差与4d素数分层)。
