# 有限dyadic neutral 混合的infinity机制保留原奇导子

2026-10-01。已独立审读通过的短结构界；不排除任意mixed word。

固定奇 M≥3、非零有理奇primitive c，记a₀=min{a:0<a<M/2,c_a≠0}。取任意非零有限dyadic混合

f=H Σ_(j=0)^J λ_j G_c(2^jτ)，λ_J≠0，λ_j∈Q。

若要求保留原η系数1，另令Σλ_j=1；以下导子观察本身不依赖该归一化。

原η_c=0时，已审精确infinity展开为

f=iθ₂(T)² Σ_j 2^jλ_j[−3C_c−R_c(T/2^j)+4R_c(T/2^(j+1))]，

T=−1/(τ+1)，Q=e^(πiT)，θ₂²=4Q^(1/2)(1+O(Q²))。

R_c(U)的第一非零项为非零常数乘 exp(2πiU·a₀/M)。这是完整torsion cusp级数；最小a₀排除其它direction的更低项及该首项抵消。

最高尺度j=J的最后一项给唯一的非half首项

const·Q^λ，λ=1/2+a₀/(2^J M)，const≠0。

同尺度的R_c(T/2^J)以及一切低尺度项首指数都更大，θ₂后续项亦不能抵消它。因此λ既约分母含完整M：对每个p|M，分子2^(J−1)M+a₀与p互素（J=0时直接用分母2M和分子M+2a₀）。

结论：原指定f的任何infinity monodromy周期n必须满足M|n。它的精确周期可以包含额外2-power，neutral线性组合能去掉这些dyadic因子，例如已构造2G−G(2τ)的特殊doubling-invariant方向，但不能通过有限2-power dilation消掉这个原primitive奇因子。

本陈述说的是实际原输入。将其用于已审**非共振有限cyclic-span逆算子**构造时，Euler infinity固定指数N取原周期与参数分母的公倍数，故仍有M|N。这里没有宣称任意Euler period kernel都不可能额外缩短周期，更不排除其它mixed-word固定环。

原target同理：最高尺度R_c(T/2^(J+1))给非零primitive指数a₀/(2^J M)，故其实际有限target周期也含M。若只采用base origin A、这些已证target整阶幂、以及同一base infinity (BA)的已证cyclic幂，生成群始终落在modM winding核中。

对于固定输入、固定参数，多个同类target幂和infinity幂可分别以指数gcd替代；得到⟨A,B^K,(BA)^N⟩，M|K,N。其非退化折叠core只有base A-cycle、宽K的B-cycle及交替桥，因此所有origin cusp的M-root相位仍为1，而不只是群的winding为0。只填有限cusps、不填∞时，同一root-M省点界适用。M≥5给已审R<e；M=3另保留小参数范围，不强套该数值。

因此这类finite-dyadic/cyclic-infinity协议可以真正消掉原有效level的2-power相位限制，却仍保留primitive奇导子屏障。要再突破，必须找到这个协议之外的实际mixed-word返回，或改变实际奇导子/neutral输入；不能继续靠同一infinity周期缩短。

## 阅读导航

[独立审读与准确范围](EULER_DYADIC_INFINITY_ODD_CONDUCTOR_BOUNDARY_REVIEW_ZH.md)；[本轮综合结论](ACTIVE_PROOF_MAP_ZH.md#10-r31新辅助族与完整预算边界)。
