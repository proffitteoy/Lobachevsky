# Higher multiplicity feasibility：独立范围与公式审查

2026-10-01。结论：通过，作为探索性 phase 与指定 clearing/cofactor certificate 的比较；不认证全 m 的实际 fundamental determinant theorem 或 dominant-saddle error theorem。源稿无需修改。

源稿 `BISECTOR_HIGHER_MULTIPLICITY_FEASIBILITY_ZH.md` SHA256：`e2ebceca84adce362055af97f98de784f7ece0cd3b0e6f476e8032c6fe47fadc`。

## 1. 原函数、residues 与 clearing

对偶数 m≥2，L=2mN，分子次数 2mN、分母次数 2mN+1，degree 精确为 −1。实际 simple-pole coefficients 是

a_j=(−1)^j binom(2mN,j) binom(N+j,N)^m binom((2m+1)N−j,N)^m。

它们是 integers，且 a_(L−j)=a_j。故 −Σz^kR′(k) 的 proper partial fractions 只引入 Li₂ 与有限 harmonic tails；不包含需要另加假设的 Li₁ period。m 固定时，L_L² 清除完整 target remainder；实投影、原 ν 权、原有理 q 与 conductor denominators 仅添加固定 m、M、q 常数。这里不把对未知 period relation 的共轭当成新关系。

若采用源稿所述 higher companion bookkeeping，第 r 阶 derivative 除以其固定 factorial 后的有限 tails 由 L_L^(r+1) 清除；polynomial parts 与 real projection 的附加分母在固定 m、M 下固定。两列每级 L,…,L^m 的显示 column clearing 总指数 m(m+1) 正确。不过“所有这些列构成全 m 的实际可逆 fundamental matrix、具有所列 determinant”并未在本稿证明，源稿也明确把相应 transfer determinant 称为候选。不能引用本稿替代那个尚缺的 construction/boundary theorem。

系数 ratio 给出通常 2m+1 阶 hypergeometric equation 的自然状态表示；此处的 rank 说法按这一表示理解，不是声称单个 polynomial solution 在 K(z) 上的最小 scalar differential order。

显示 factorial W_(m,N) 满足 W_(m,0)=1，其相邻 ratio 确为源稿 rising-factor expression。因此**若**该候选 transfer determinant 成立，其 product 就是 W^(m²)。这一 telescoping 算术恒等式已独立核验，但不能反向证明 actual transfer determinant。

## 2. Leading phase、分支与一致展开

固定 m 后用 gamma ratios 对 t=Nx 作 Stirling，N log N 项与 linear terms 抵消，得到源稿 f_m。右侧 x>1 的 real branches 决定随后 analytic continuation。对远离其 branch interval 的 compact，leading phase 定义无歧义。

由 log((u−a)/(u+a))=−2Σ_(j≥0)a^(2j+1)/((2j+1)u^(2j+1))，f′ 的 u⁻¹ 项精确消去；u⁻³ 系数为

2[m(m+1)³−(m+1)m³]/3=2m(m+1)(2m+1)/3。

其始终非零。积分并由 f_m(∞)=β_m 定常数，得 f_m=β_m−A_m/(2u²)+O_m(u⁻⁴)。设 u=mv，A_m/m³ 保持在固定正 compact，全部更高 scaled coefficients 在 |v| 大于固定常数时一致受控。因此小 θ 的范围及源稿 relative O(θ^(2/3)) 均可与 m 无关。

由 iθ=−A_m/u³，stationary action 的首修正为 −3A_m/(2u²)。右上 u 的 argument 为 π/6，给 −3A_m^(1/3)θ^(2/3)/4；下方 u 的 argument 为 −π/2，给 +3A_m^(1/3)θ^(2/3)/2。下一阶为 O(mθ^(4/3))。两者相减的 9/4 系数，以及化为 3(3/4)^(2/3)m 的 leading coefficient，均正确。

G_m 的导数极限为 log((v−1)/(v+1))+2v/(v²−1)，在固定 compact 上可逐阶微分；由无穷远归一化得到 G_∞=2+v log((v−1)/(v+1))。取 v=−iy、y>0 时 log ratio=−2i arctan(1/y)，代入 stationary equation 得源稿 θ 参数式及 action 2/(1+y²)。θ 随 y 从 π 严格降至 0，涵盖声明的开区间。该公式不提供 θ→π 端点的统一 finite-m saddle approximation；源稿没有声称这种 uniformity。

## 3. 指定 certificate 的比较及限度

固定 m 后 N→∞，log L_(2mN)/N→2m。因此 target L² 的显示 norm charge 为 4hm，其中 h=[K:Q]。固定小原角 θ=2π/M 时，候选 action gap 仅 O(mM⁻²/³)。即使暂免其余 costs，增加 m 并不会产生 m² 级的局部收益。此句仅比较该 named clearing 与候选 action，不给出真实误差率。

全 column cofactor bookkeeping 的显示 LCM charge 是 2m²(m+1)。w_m=O(log m)，故候选 balanced factorial 的 charge 为 O(m²log m)。真实 residue content g divides a₀=binom((2m+1)N,N)^m；固定 m 下取 Stirling 再令 m 增大，log g/N≤O(m log m)。即使允许每个状态列都除去该 content，乘上 2m+1 后也只有 O(m²log m)，不能在这个特定粗 expression 中抵消 2m³ 项。

这里的 LCM 是一个已选充分 clearing，不是实际 denominator 的下界。其他 cancellation、不同 cofactor rows、未知 optimal isolation 都没有被排除。也不能把 m 随 N 同时增长代入上述固定-m remainder estimates。源稿开头与结尾对此范围的限定正确。

## 4. 独立校验与可引用结论

独立精确核算（辅助脚本指纹见本轮来源记录；正文证明自足） 对 m=2,4,6,8、N=1,2,3 独立校验全部 residues、reciprocity、endpoint content bound 与 W 的 telescoping ratio；并符号校验 linear cancellation 与 cubic coefficient。

批准引用：exact leading phase、uniform small-angle stationary-action expansion、顺序极限，以及指定现成 clearing/cofactor expression 随 m 的不利比较。不得引用为 contour deformation、其他 saddles 压制、signed pair noncancellation、实际 period/error 的完整渐近式、全 m fundamental determinant theorem 或 actual-family impossibility。
