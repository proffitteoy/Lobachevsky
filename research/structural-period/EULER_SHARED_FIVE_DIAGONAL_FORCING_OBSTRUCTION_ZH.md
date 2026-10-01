# p=5 shared-field diagonal 候选的结构性 forcing 障碍

2026-10-01。已独立审读通过。本文不是 finite scan：用 √5-adic reduction、一个 characteristic-5 Sym² 子模块和四条 primitive axis 支撑，排除所选 diagonal word的第一 forcing row。

## 0. 真实输入与范围

取原 odd conductor 5M₀，5∤M₀、M₀≥3。其 even quadratic 5-sector supplies α₅⊗u，其中 u 在其 M₀ 因子上支持于 primitive axis (a,0)、a unit。可以另含与5M₀互素的辅助 odd factors，例如已审 Kubert q₀：允许 u 是 V_aux⊗axis(M₀) 中满足实际 X_old u=u 的任意非零 rational vector，不要求 V_aux 是 axis。这个 origin-invariance 条件由原点全纯的 reviewed base/Kubert 输入保证；不能省略它来扩张到任意 auxiliary coefficient vector。

全部 odd level记 N=5L，5∤L。old factor的有限 monodromy满足 X_old^L=I、S_old^L=−I、C_old^L=I。M₀是L的一个与 auxiliary factors互素的因子。实际 mod4 (+1,−1) sector与上述 odd 模块相容。

对已审 quadratic determinant intertwiner J₀（J₀²=5I），取 selected input

v_ε=(I+εJ₀/√5)(α₅⊗u)，ε=±1，
σ=(5+ε√5)/2。

这是 β=1/5 或2/5的匹配选择。整体 rational scaling可使 u 在5-adic整且模5非零。

取全部允许 integer lifts

r,t even，8r≡1 modN，4t≡−1 modN，K=N+4，
W=A^r B A^t B A^(−t) B⁻¹ A^(−r) B^(−K)。

结论：若 M₀≠3，则 W的完整 origin forcing 第一行 F1=(XS−I)k 无法为零。因此它不能给新的 origin填点，不论剩余 rational/η rows如何。特别覆盖 diagonal word原目标范围 3∤N。

M₀=3 不由本文支撑分离处理；不能将该例删去。也不把任意 auxiliary input当成 primitive-axis input。

## 1. 为什么实际 σ 的零会强迫一阶 coefficient 模5为零

令 π=√5，在 Q(√5) 的 ramified prime处工作。σ=(π²+επ)/2，故 v_π(σ)=1。

乘 selected input以π得到

πv_ε=π(α₅⊗u)+εJ₀(α₅⊗u)。

完整 complementary-Euler compressed recurrence的 k-state从零开始，故对任何 word

k(σ;v)=σk^[1](v)+σ²k^[2](v)+…，

各 coefficient是 integer group-ring operator；r,t负数也由 Laurent H_j、T_j 保持整性。F1同样是 σ倍的 integral polynomial，没有 origin平均的1/N分母。

若 F1(σ;v_ε)=0，先乘π、除σ，再模π，必要得到

(XS−I)k^[1](β₅⊗ū)=0 in characteristic5，             (1.1)

因为 J₀α₅=β₅，且 ū≠0。

这里不是把最高或最低 formal σ row当成完整 monodromy；是从实际 shared-field参数的零，经过一个合法地方的赋值，推出必要 reduction。

## 2. β₅ reduction 是明确的 Sym²，不是任意 ambient 向量

模5时 quadratic character χ₅(b)=b²。因此 β₅ 的 coefficient function是 b²，位于

span{a²,ab,b²}⊂Fun(F₅²\{0},F₅)。

SL₂(F₅)作用为 pullback f(v)↦f(g⁻¹v)，故这是一个 invariant Sym² 子模块。所有 group-ring operators继续留在其中。

p-local C=−X_pS_p 的 fixed line是 (a+b)²；其 unipotent Jordan block在这个三维模块中只有一维 kernel。old C的阶整除L，与5互素，所以old C semisimple。于是 (1.1)强迫

k^[1]=(a+b)²⊗h， C_old h=h。

old S无特征值1，且 p-local S为unipotent，故 S−I在该 tensor上可逆。若记

Q=(S−I)k^[1]，

则 p-local S把 (a+b)²送到(a−b)²，因此 Q的 a² 与 b² coefficients必须相同。以下证明它们实际不相同。

## 3. 一阶 coefficient 的精确 Fox-sum 恒等式

对一般 word，定义

J=(X−I)²a+(X−I)(S−I)b+(S−I)k。

由完整 compressed recurrence直接核：A^j使 J↦X^jJ；B^j使

J↦S^jJ+σ(S^j−I)(Xa−b)。

初值 a=v、b=k=0，且Xv=v。在σ=0时始终a=v、b=k=0。因此 J^[1]+v沿 word严格按有限 monodromy g传播。每个 B^j block对 k^[1]的增量是 H_j(S)g_pre v，故

(S−I)k^[1]=Σ_(B-blocks)(g_after−g_before)v。          (3.1)

这是由 full recurrence证明的 exact coefficient identity。

## 4. 对指定 diagonal word的六项实际矩阵

去掉左端 A^r不影响origin可填性，也不改变k。由于所有congruences在N中成立，以下 matrices在modN的作用精确。

设 g₀=S^(−K)，g_A1=X^(−r)g₀，g₁=S⁻¹g_A1，
g_A2=X^(−t)g₁，g₂=Sg_A2，g_A3=X^t g₂。

以 S 的 actual odd-matrix −[[1,0],[2,1]]表示，得到

g₀=[[-1,0],[8,-1]]，
g_A1=[[1,-1/4],[8,-1]]，
g₁=[[-1,1/4],[-6,1/2]]，
g_A2=[[2,0],[-6,1/2]]，
g₂=[[-2,0],[2,-1/2]]，
g_A3=[[-1,-1/4],[2,-1/2]]。

最终 Sg_A3=[[1,1/4],[0,1]]=X^(−r)，固定初始v。因此 (3.1)恰为

Q=(g₀+g₁−g_A1+g₂−g_A2−g_A3)(β₅⊗ū)。               (4.1)

所有1/2、1/4均在odd N及mod5中可逆；这一步与 lifts 的大小、符号无关。

## 5. 四条 axis 支撑给出矛盾

若 g的第一列是 (u,w)，其作用在 b²上是 (−wa+ub)²。因此 a² coefficient减b² coefficient是 w²−u²。

对 (4.1)六项在mod5计算，g₁、g₂贡献0，其余给

Q_(a²)−Q_(b²)
 =3(g₀−g_A1+g_A2−g_A3)ū。                          (5.1)

在 primitive M₀ axis上，这四个 matrices的第一列分别是

(-1,8)，(1,8)，(2,-6)，(-1,2)。

g₀ axis与其余三条axis的 determinants依次是 −16、−10、6。两条 primitive-axis supports相交会迫 M₀整除对应determinant，因为原axis label为unit。M₀奇、5∤M₀且M₀≠3时，三个divisibility都不成立。

所以 g₀ū 的 M₀ support与另外三项完全不交。它的 auxiliary coefficient任意也不能改变这个事实；g₀可逆且ū≠0，所以 (5.1)非零。

这与§2迫使 a²、b² coefficients相同矛盾。于是完整F1无法为零。

## 6. 结论与边界

已审 same-conductor selection在p=5确实保留 η、下降到原selected field并降低局部forcing rank，但它不能救活这里的 diagonal candidate。此排除直接来自实际允许input的primitive M₀-axis factor及实际parameter valuation，不靠period独立性，也不需要F3–F5。

对 original two-scale base，u是primitive M₀-axis，故直接适用。加入coprime odd Kubert trace时，其distribution只改变auxiliary factor或unit重标M₀ labels，仍不产生M₀非axis coordinates，所以也在§0的明确范围内。

本文不排除 M₀=3 的其他用途、其他 mixed words、非primitive-axis old input，或其它参数/neutral modules。没有新增root填点、capacity或CDT正量。

## 阅读导航

[独立审读与准确范围](EULER_SHARED_FIVE_DIAGONAL_FORCING_OBSTRUCTION_REVIEW_ZH.md)；[本轮综合结论](ACTIVE_PROOF_MAP_ZH.md#15-r36实际frobenius层字段门槛与条件carry递归)。
