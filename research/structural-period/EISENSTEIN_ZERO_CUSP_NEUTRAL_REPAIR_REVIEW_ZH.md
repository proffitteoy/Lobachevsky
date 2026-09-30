# 最近zero cusps修复：独立严审

相关：[有理cocycle下降](EISENSTEIN_RATIONAL_COCYCLE_DESCENT_ZH.md)、[mixed rank2](EISENSTEIN_MIXED_NEUTRAL_RANK_ZH.md)、[mixed曲面](EISENSTEIN_MIXED_STABILIZER_SURFACE_ZH.md)、[原blind族Euclidean算法](EISENSTEIN_EUCLIDEAN_BLIND_REDUCTION_ZH.md)、[保留γ的zero-cusp修复](EISENSTEIN_ZERO_CUSP_NEUTRAL_REPAIR_ZH.md)。各稿有对应独立审定。

2026-09-30。独立审定。源 EISENSTEIN_ZERO_CUSP_NEUTRAL_REPAIR_ZH.md SHA dce9b10214bdf6fe65f908c9436f3d53ae05cd1d85eba841a90d2cfd48d856a9。结论：主构造与所声明范围全部通过。

## 1. 实际theta prefactor与完整余项

本审特别补全不能仅写O(ε)的部分。令u=−1/ε，采用
F_w(ε)=−A_w/ε−η_w+ε[C_w−R_w(u)]。
该精确式可由绝对收敛weight3 lattice Eisenstein的S变换及Bol identity得到；其Laurent三项由Mellin在s=1,0,−1的留数固定，所以没有未定线性period。平凡root的F、A、η、C、R均单独取零。

代入源文的半平移恒等式，完整得到

G_w(1/2+ε)=P(w)/ε+η_w+εJ_w(u)，
J_w(u)=−C_w−C_{w²}+R_w(u)−R_{w²}(u/2)+2R_{w²}(u/4)。

J是明确收敛cusp级数，而非未控制的O(1)。P(w)=A_w−A_{w²}/8，0<x<1/2时P/π²=x/4−x²/2，均直接复算通过。

另一方面，实际A_theta不是纯1/ε：

A_theta(±1/2+ε)=θ₄(2ε)²=i/(2ε)·θ₂(u/2)²。

θ₂(u/2)²=4e^(πiu/4)(1+2e^(πiu)+…)含指数小prefactor。对−1/2 cusp，z=U⁻¹τ=u/4+1/2，r_z=e^(πiz)=i e^(πiu/4)，且t(τ)=t(z)=r_z+O(r_z²)。故P、η项实际分别是t·log²t、t·logt，虽趋0仍不可能通过有限覆盖变全纯。

当总P=总η=0时，完整乘积恰为

B(±1/2+ε)=(i/2)θ₂(u/2)²J_total(u)，

是某个有限r_z-cover上的收敛普通幂级数。由此确实证明有限Puiseux全纯，且没有混用τ与2τ的模参数。

## 2. 三个条件的同时修复

奇n的U_j pole为(1/n−1)P(w_j)，V_j二阶差分pole为π²(1−1/n)/L²。λ₀唯一消去P时仍保留γ核及原η，符号正确。

第三列k=3的三角DFT在d≥5下合法；同样只有两个边界位置，r₀=2dt₃+3。μ的determinant恒等式给两cocycle坐标同时0，而减去Σμ·V₁给pole0。

j₁=2的primitive系数已独立展开：w₁/H=H(1+3v)−14ds−5+7u−8v。u=0时奇数非零；u=1,v=1若零将迫d|3，与d≥5矛盾；u=1,v=2严格正。j₁=3时L>3H保证V₂也在核，V₂−V₁的primitive系数为3。

q首项由非零有理Laurent多项式给出，清负幂后degree≤24<φ(L)≥32，故确不消失。两个非恒零仿射条件至多排除两个ρ，{0,1,2}中的精确选择为证明支持的有限构造步骤，不是参数扫描。

## 3. 单一period与几何范围

η_{w²}在半平移式精确相消，全部新增U/V/W的η恒为0。因此最终仅使用原η_c=0，没有额外共轭/Γ轨道的数值关系。

T周期、TU=U⁻¹T⁻¹（PSL）和t(Tτ)=t/(16t−1)核准；±1/2两分支均合法，规范root相位为±1。安全parabolic宽度可取4nL；具体群的全部cusps/ends、实际容量、全共轭与能量尚未证明，源文没有越界声称这些已完成。
