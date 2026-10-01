# 平方弦 Ind 不可约与同一 ordinary Mellin：独立审稿

2026-10-01。独立审读 PRIMITIVE_INDUCED_IRREDUCIBILITY_ZH.md 全文，源 SHA256 e32ddf9eeefc07a7f5d179b2bf471e77e305c5625638f31a63fa94af426d3b39。

**裁决：全部数学通过。** 新证确实补上先前“单coset向量循环”没有提供的两个子群表示不同构条件，得到全部2幂导子的完整平方覆盖 wreath 群与实际 ordinary Mellin 不可约性。它尚未给 ordinary 与 circle 的 joint PV 群，原稿对此范围保留正确。

## 1. 全实线、根与有界 lobe 的独立核算

对最小角 θ=π/(2R)、α=θ/2，直线 z(v)=1+(ζ−1)v 的极坐标满足

ρ cos(φ−α)=cosα，v=sinφ/[2sinα cos(φ−α)]。

求导得 dv/dφ=cosα/[2sinα cos²(φ−α)]>0。因此整条实线 v∈R 与 φ∈(α−π/2,α+π/2) 一一对应。代入 g=v Re(z^R) 给

g=Cα sinφ cos(Rφ)/cos^(R+1)(φ−α)，Cα=cos^(R+1)α/sinθ>0。

区间内 cos(Rφ) 的零点恰为 ±θ,±3θ,…,±(R−1)θ，另有 sinφ=0 的根0；再往外的 ±(R+1)θ 超出该 φ 范围。故恰有 R+1 个简单实根，次数已耗尽。

这些根的 R 个相邻有界区间各由 Rolle 给一个不同的 g′ 根。g′ 次数R，故每个恰有一个且全部简单，没有额外 complex critical points，也没有无界段上的 critical point。该区间中 |g| 端点为0、内部正，因此这个唯一驻点就是严格正最大值。

## 2. 首半 lobe 及负外峰严格主导

写 ψ=|φ|，两侧区间列表为 I₀=[0,θ] 及 I_j=[(2j−1)θ,(2j+1)θ]，1≤j≤r−1。其最大 ψ 是 (R−1)θ=π/2−θ，所以 ψ+α<π/2，所有分母确正。

正负两侧包络分别是

A₊=sinψ/cos^(R+1)(ψ−α)，A₋=sinψ/cos^(R+1)(ψ+α)。

对 ψ>0，cos(ψ+α)<cos(ψ−α)，故 A₋>A₊。同时

(log A₋)′=cotψ+(R+1)tan(ψ+α)>0。

每个正侧峰点代入同索引负侧，得到严格更大值。对负侧完整 I_j，平移 2(r−1−j)θ 到最后 I_(r−1) 时 |cos Rψ| 保持，而 A₋ 严格增加。首半 I₀ 平移 2(r−1)θ 后位于最后 lobe 的右半段 [(R−2)θ,(R−1)θ]，其内部峰点也严格增大。r=1 时没有其它负侧 lobe，直接用正负比较即可。

因此负侧最外有界 lobe 的一个 critical value c* 的绝对值严格大于所有其它 critical values。它非零、只由一个简单 critical point给出，且 −c* 不是 critical value。证明没有把无界段 |g|→∞ 误算入 finite critical values。

## 3. Galois 谓词与 S_e

g_a 的系数由 cyclotomic automorphism σ_a(ζ)=ζ^a 从 g₁ 得到：复共轭与 cyclotomic Galois 作用交换，故 Re 项也正确运输。判别式 D_a(T)=disc_v(g_a−T) 的变换因此确为 σ_a(D₁)=D_a。

选 c* 的任一代数闭包延拓像 c_a。三项

D_a(c_a)=0，D_a′(c_a)≠0，D_a(−c_a)≠0

全为被 Galois 保持的代数谓词。没有要求 Galois 保持某一实 embedding 的大小关系。

已审前置给每个 g_a 的2-transitive monodromy。D_a 在 c_a 的简单根给一个且只有一个简单分歧，局部置换是 transposition。2-transitivity 使其共轭覆盖所有两元素交换；它们生成 S_e。因此无需任何有限群分类就得到完整 S_e。

## 4. Mackey 与 wreath 的同一覆盖核验

在 s 平面删去0、critical values及其负值，使平方映射 t=s² 成为实际 index2 étale cover，两个 g-cover均无分歧。额外删 ordinary点不会降低 monodromy像：原 loops可保持，因此 reduced permutation L_a 仍是 S_e 的不可约 rank e−1 标准表示。

c_a 处 L_a 有非平凡 rank-one reflection，负拉回 L_a^σ 却为恒等，故两者不可能同构。在 index2 子群上 Ind(L_a) 的限制是 L_a⊕L_a^σ。两项不可约且不同构；有限monodromy保证完全可约，任何 invariant子空间只可为两个块之一、0或全空间。sheet交换排除单块，因此 Ind不可约。等价地，Mackey给 End维数1，再用 Maschke 得不可约。

对 g(v)=s 与 g(w)=−s 的联合 splitting group，两投影都是 S_e。c_a 小圈给 (τ,1)。共轭及第一投影满射生成 S_e×1；再利用任意 (a,b) 并左乘 (a⁻¹,1)，得到 1×S_e。故联合群是完整 direct product。t=s² 的 block商再是C₂，完整群包含这个完整 kernel，因而恰是 S_e≀C₂；不需要另外寻找一个指定 order2 lift。

## 5. 两端局部数据与 Mellin 维数

H=g² 的完整置换表示 rank2e：

- 0处每个简单g根给一次两sheet交换，故±1各e次
- ∞处是degree2e多项式的单个2e-cycle，特征值为全部2e次根各一次

完整表示分解为平方cover的常数/sign两线加 Ind(L)。减去这两线后，0处±1各e−1，∞处正好删去±1。c_a²处只有一处简单分歧，因为 c_a 唯一且 −c_a 无分歧，故rank-one reflection确作用于剩余Ind；两被删线在那里都不分歧。

有限map的直接像取对应 middle extension，不引入点支撑 summand。其平凡及半整数Kummer两项经 n=−t∂_t 的 Ore localization消失。剩余简单N的 Mellin以 projection formula识别为原源端 d+2n dg/g。

这个 rank1系统在 P¹ 去掉e个g根及∞上，generic finite residues为2n、∞为−2en，全部非整数。H⁰为0，Euler characteristic给H¹维数e−1。多项式 exact关系 gQ′+(2n+1)g′Q 的最高系数 degQ+(2n+1)e 在 C(n)非零，给同一基 1,v,…,v^(e−2)。这与原ordinary contiguity 完全相同；κ^n只是rank1 twist。

简单D模局部化若非零仍简单：有理子模清n分母与原模相交，产生原子模。这里由维数e−1明确非零，所以原ordinary C(n)模不可约。此证是在C常数域上完成，因而兼容原K；没有声称任意代数函数扩张后的不可约性。

## 6. 范围与下一接口

本稿实际证明有限cover S_e≀C₂、Ind不可约、原ordinary Mellin不可约。有限cover群不是 convolution群或difference PV群；把有限域Katz criterion、char0特化及Mellin tensor商桥继续接上，需要各自完整假设。原稿没有提前作这一步。

单lobe I₀(n)>0使其尾序列求值非零，因此不可约性另给已审单lobe忠实性。对 circle-dual tensor，单个factor不可约不能代替joint群独立性；对实际bad组，还要保持同一period、原K和完整有限处预算。所有边界在原稿保留，审稿无扩大结论。

## 7. 最终状态版读回

正文最终 SHA256 459969eec7324e42471617b3204eca9b1541b606c0e39b0f71bc56c50fe91e0a 已读回。恢复首段状态句后 hash 精确回到初审 e32ddf9e…，故全部数学逐字未变。此正文与本 review 正式冻结；在研 ordinary Katz/good-p 稿不在本次审定范围。
