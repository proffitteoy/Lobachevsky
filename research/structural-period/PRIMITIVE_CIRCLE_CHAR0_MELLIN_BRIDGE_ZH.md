# 从良好有限域到原圈差分模：固定 mixed tensor 与 Mellin Serre 商

2026-10-01。独立审定稿；特化部分见 [PRIMITIVE_CIRCLE_CHAR0_SPECIALIZATION_REVIEW_ZH.md](PRIMITIVE_CIRCLE_CHAR0_SPECIALIZATION_REVIEW_ZH.md)，Mellin/PV部分见 [PRIMITIVE_CIRCLE_MELLIN_BRIDGE_REVIEW_ZH.md](PRIMITIVE_CIRCLE_MELLIN_BRIDGE_REVIEW_ZH.md)。只使用已审 FINITE_FIELD_KATZ 的良好有限域结论；下列两座桥分别证明，不由有限域结论直接认同差分群或实际周期求值。

## 0. 定理、对象及仍未包含的结论

沿用 R=2r，d=2r+1，f(X)=f̂(X²)，Ŵ(u)=(4−u)f̂(u)²。假定中央非零值 Ŵ(0) 与其它非零 critical values 不同，记为条件 (U)。全部 M=2^k≥8 已满足 (U)。

取 u 线上平方根局部系统 L 对应 1/√(u(4−u))，作 t=Ŵ(u) 的有限推前及 middle extension，得简单 perverse 对象 N。忽略在几何纤维上平凡的 half Tate twist。其 convolution 维数为 N₀=r+1。原圈偶 Aomoto 模 C_+ 是 N 对应 regular holonomic D 模的有理 Mellin 变换；已审右行 period 方程是 E(n+1)=E(n)A_+(n)，左模基列用 A_+(n)^T。

**定理。** 在 (U) 下：

1. 复数域的 intermediate-convolution Tannakian 群 G_conv(N) 在其标准 N₀ 维表示上为 GL_(N₀)。
2. 原 C(n) 差分模 C_+ 的 Picard–Vessiot 群亦为 GL_(N₀)；其 dual 同样成立。

这里是抽象差分模的几何群。没有断言某个具体 triangle×circle-dual period 列给出的求值是忠实 fiber functor，没有断言实际 bad cyclic quotient 看见 formal trace Ext，也没有跨过 finite-place 整格或原 K 下降的后续问题。

## 1. 卷积商的精确模型：一维 middle image 足够

使用 Gabber–Loeser《Faisceaux pervers ℓ-adiques sur un tore》Duke 83 (1996), 501–606，作者 PDF：
https://webusers.imj-prg.fr/~francois.loeser/gabber_loeser.pdf

印刷第505页明确说明 §§2–7 及附录在代数闭 characteristic 0 上仍成立。以下使用第528–534页 §§3.5–3.7：

- negligible Serre 子类 S 由 Euler characteristic 0 的 perverse 对象组成
- 一维时，它们恰由 Kummer perverse 对象 L_χ[1] 作有限次扩张而成
- Perv_int 是既无非零 negligible subobject、亦无非零 negligible quotient 的满子类
- 3.7.2 给 Perv/S ≃ Perv_int，并保留原 perverse Hom
- 3.6.4 给 !→* convolution 的 cone negligible，及所有非零次 perverse cohomology negligible
- 3.7.3–3.7.5 给 intermediate convolution、单位 δ₁、dual inv*D 和 Tannakian 结构

为使后面的特化真正作用于一个有限图，还需把 *int 写成明确 image。若 A,B∈Perv_int(G_m)，3.5.3 识别 L! 为无 Kummer quotient 的对象、L* 为无 Kummer subobject 的对象；3.5.2 给这两类的相应 convolution 闭包及与任意 perverse 对象卷积的 perversity。因此 A*!B 与 A**B 均 perverse，且

C=im(A*!B → A**B)

作为前者的 quotient 无 Kummer quotient，作为后者的 subobject 无 Kummer subobject。所以 C∈Perv_int，并由 3.6.4 的 negligible kernel/cokernel 得 C=A*intB。

因此任意有限 mixed tensor 都能由外积、Rm!、Rm*、natural map、perverse image、Verdier dual、inversion 的有限图得到；不必把“最大 negligible 子对象”的抽象选取跨特化。特别

Hom_(Perv/S)(δ₁,T)=Hom_Perv(δ₁,T)

对其 int 代表成立。

## 2. 一个固定 mixed tensor 的特化引理

### 2.1 陈述

设 N 来自 number field 上的有限 cover 和有限阶局部系统。给定一个有限表达式 T，由 N、N^∨、δ₁ 经有限次 direct sum 和 *int 构造。存在依赖 T 的有限坏素数集，使任一剩余良好几何有限域纤维满足

 dim_C Hom(δ₁,T_C) = dim_Q̄_ℓ Hom(δ₁,T_F̄p)。 (2.1)

不要求对全部 tensor 同时有一个统一坏集合。右边的 T 是同一表达式对特化的 N 计算的对象，而非另一个任选模型。

### 2.2 一手 base-change 输入与适用范围

Shenghao Sun，arXiv:1511.01393v1，2015，后刊 J. Algebraic Geom. 26 (2017), 513–555：
https://arxiv.org/abs/1511.01393

所读 v1 的具体位置：

- §2.1–2.2，第3页：base 的 (LO) 条件及 generic base change 定义
- Theorem 2.5，第7页：stratifiable complexes 的 direct-image generic base change；其 RHom 一项仅以有限 Λ_n 系数陈述，本文不把这一句单独误引成 adic Hom 定理
- Corollary 3.4.3 与 Proposition 3.5.9，第18及23页附近：complex analytic/étale/adic comparison
- Proposition 4.1.1，第25–28页：对一个固定有限 pair (stratification, mod-ℓ simple lisse constituents)，在缩小有限型 base 后，经 strict henselian DVR 的 generic/special restriction 给 bounded stratified derived categories 的等价，有限 Λ_n 和 adic Λ 都成立
- Remark 4.1.3，第28页：有限 pair 在六运算下仍可由有限 pair 控制，且可一次缩小 base 处理所需全部 Ext；其 adic Hom 证明通过有限系数的 Mittag–Leffler 极限，故没有只知逐 ℓ^n 好素数却需要取无限交集的漏洞

这里只处理 schemes（tori、其有限次乘积与点），已是这些定理的特殊情形。base 可取 Spec O_F[1/Dℓ]，满足 (LO)。选一个有限 ℓ-adic coefficient extension 的整数环 Λ；源有限局部系统有 Λ 模型，有限运算图亦有此模型，最后 tensor Frac(Λ)。

### 2.3 有限图的构造与 perverse image

把有限 cover、所有 multiplication/inversion、源的有限局部系统、单位 δ₁、有限图的 maps spread 到上述 base。对每个中间空间选一个 finite smooth stratification，使全部中间 complexes、其 dual、stratum 的 * 与 ! restriction 都 constructible；Remark 4.1.3 保证只需有限 pairs。缩小 base，使 strata 光滑且纤维维数恒定、所需六运算的 base-change maps 成为同构。

Proposition 4.1.1 提供同一固定图上的 derived equivalence 和 Hom 同构，但其原文直接保留的是 standard t-structure。这里先通过 generic restriction u* 的等价，从复纤维将 perverse 心运输到 strict henselian trait 上的固定 stratified 类；使用的是每个纤维 stratum 的维数 d_s 所规定的 relative *、! cohomological bounds，绝不使用 trait 总空间的绝对维数 d_s+1。再由 stratum 的 *、! restrictions 的 base change 和两个几何纤维的同一维数 d_s，证明 special restriction i* 把此运输的心送到特殊纤维的 perverse 心。因此在这个固定图上两种 restriction 尊重 perverse cohomology、kernels、cokernels 和 images。第1节的 middle-image 描述便保证：在 C 和 F̄_p 上算出的 T 确为同一有限图的两纤维。

对 δ₁ 与最终 T 应用 Prop 4.1.1 的 adic Hom 同构，再用 Artin comparison，得到 (2.1)。源 N 的 Betti 模型有 Q 结构；有限运算及 Hom 的 coefficient base change 给 dim_C=dim_Qℓ，不需要把任意复数周期值传播到有限域。

## 3. 为何只需一个 mixed tensor，及 reductivity 从哪里来

N 在 char0 的原 perverse 类中简单：已审的 signed permutation 论证给不可约 local system，middle extension 保持简单。χ(N)>0，故它在 Serre 商中仍简单。令 H 为 <N> 的 convolution Tannakian 群；其 N₀ 维标准表示 faithful 且 irreducible。

H 的连通 unipotent radical U 在任何非零有限维表示中有非零固定向量。因 U⊲H，固定空间 V^U 对 H 稳定；irreducibility 给 V^U=V，faithfulness 迫 U=1。所以 H reductive。这是针对本对象的群论证明，不是声称任意 perverse convolution 半单。

若 H⊊GL(V)，则某个有限 direct sum 的 mixed tensor

T(V)=⊕_j V^(⊗a_j)⊗(V^∨)^(⊗b_j)

满足 dim T(V)^H > dim T(V)^GL(V)。可这样核验此常用 invariant criterion：Chevalley 定理给一个有限维 rational GL(V)-表示 W 和一条 line，其 stabilizer 为 H。该 line 不可能对全 GL(V) 稳定。H reductive，故可选 H-stable complement，投影到此 line 是 End(W) 中的 H-invariant、但不是 GL(V)-invariant。rational GL(V)-表示都是有限 mixed tensors 的 subquotient；GL(V) reductive 使之为 direct summand。因此将该投影嵌入有限 mixed tensor 的 End 表示，便得到严格多出的 invariant。只用纯 tensor 而不用 dual 并不足够。

把这个唯一固定的 T 用第2节特化，排去其有限坏集合；再避开已审 FINITE_FIELD_KATZ 的有限坏集合。任选一个剩余有限域纤维，G_geom=GL_(N₀)，因此

 dim T(V)^H = dim Hom(δ₁,T_C)
 = dim Hom(δ₁,T_F̄p) = dim T(V)^GL(V)，

矛盾。故 char0 convolution 群 H=GL_(N₀)。

此反证不要求对所有 tensors 同时比较，也不把 finite-field arithmetic Frobenius 直接视为 char0 difference automorphism。

## 4. 原 Mellin localization 的 kernel 与 fullness

### 4.1 明确环、符号与作用

令 θ=t∂_t。Loeser–Sabbah《Équations aux différences finies et déterminants d'intégrales de fonctions multiformes》，作者 PDF
https://perso.pages.math.cnrs.fr/users/claude.sabbah/articles/det.pdf

所读第7–9页 Theorem 1.2.1、Lemma 1.2.2 给

D=C[t,t^−1]⟨θ⟩ ≅ C[n]⟨S,S^−1⟩，n=−θ，S=t，
S a(n)=a(n+1) S。

对 holonomic D 模 M，

Mell(M)=C(n)⊗_(C[n]) Γ(G_m,M)

是有限维 C(n) 差分模。这里是 dt/t convention；对 dt-density 的 moment 写法则 n 对应 −(θ+1)，两者由 a=tρ 一致，不丢 +1。

### 4.2 kernel 恰为全部 Kummer extensions

C[n]\{0} 是上述 skew ring 的 Ore 集：S 仅把多项式平移，故可清有限个平移分母。localization exact。

一个简单 holonomic M 的 Mellin 为0，等价于 χ(G_m,M)=0；Gabber–Loeser Theorem 9.1（印刷第590页）给 rank=χ，Theorem 9.2 在一维给这样的简单 M 必为 D/D(θ−α)，即 Kummer 模。反方向直接见 Kummer 的每个向量被某个 n 多项式杀掉。有限长度及 exactness 因此给：整个 kernel 正好是 Kummer 模的有限次 extensions、subquotients。

在 Riemann–Hilbert 对应下，它恰是第1节的 negligible Serre 类，不是一个更大的未知 kernel。

### 4.3 Serre quotient 上 fully faithful

设 ψ:Mell(M)→Mell(N) 为任意 rational difference morphism。先将 N 的 localization-torsion 子模商掉，得到 N_tf⊂Mell(N)。置

M'={m∈M:ψ(m)∈N_tf}。

这是 D 子模，M/M' 被 localization 杀掉：每个 m 都可清其像的有限 n 分母。D noetherian 且 M holonomic，故 M' holonomic；在 regular 类中 subobject 仍 regular。ψ|_(M') 是实际 D 模 morphism M'→N_tf，代表 Serre 商中的一个 morphism。反过来，localization 为0的 morphism，其 image 在 kernel 类中，因此在 Serre 商中为0。

这证明 quotient 上 full faithfulness，而非仅仅证明 faithful。任意 rational difference submodule U⊂Mell(M)，取 localization map M→Mell(M) 对 U 的逆像（若先商掉 M 的 torsion，则可写 U∩M_tf），得到 holonomic D 子模；清分母后其 localization 就是 U，quotients 同理。所以 essential image 对所有 rational difference subquotients 关闭。后面由 Mellin(N) 生成的完整差分 Tannakian 子范畴不会偷偷增加本 Serre 商没有看到的 subobjects。

## 5. tensor 相容与 nonproper 边界

LS Lemma 1.2.2 还给具体同构

Mell(M)=H⁰ p_+(M⊗t^n)，且 H^i p_+(M⊗t^n)=0（i≠0），

其中 n 是 generic 参数，p:G_m→point；它在原文用 θ+n 的两项 de Rham complex 直接证明，并非 analytic moment 的无边界分部积分。

对 multiplication μ(x,y)=xy，有 μ*(t^n)=x^n y^n。projection formula、pμ 的复合 direct image 及 de Rham Künneth 给

Mell(μ_+(M⊠N)) ≅ Mell(M)⊗_(C(n)) Mell(N)。 (5.1)

因两个 factor 的 generic de Rham 都集中在0次，右边是普通 tensor；S 的作用在外积上是同时乘 x 与 y，正好给 diagonal shift，故(5.1)是差分模而不只是 vector-space 同构。

不擅自忽略 nonproper μ 的边界。第1节的 3.6.4 已证明 !→* cone 及非零 perverse degrees 全 negligible；第4节恰证明 Mellin localization 杀掉这个类。因此 Riemann–Hilbert 下 μ_+ 所得模型、! 模型和 *int 模型在 localized Mellin 后相同。单位 δ₁ 的 Mellin 是一维平凡 shift 模；exact tensor functor 保持 canonical evaluation/coevaluation，因此 dual 为真正差分 dual。

所以在由 N 生成的子范畴上，Mellin 给一个 exact、fully faithful、tensor 且 image 对 subquotient 封闭的 equivalence，目标正是由原 C_+ 生成的完整差分模类。

## 6. 从范畴到 PV 群；实际 period 仍另需证明

C(n) 的 shift 常数域是 C。有限维差分模的 PV fiber functor使其生成类为中性 Tannakian；与第5节的 convolution 类张量等价。有限型 Tannakian 群的两种 C-valued fiber functors 在代数闭 C 上的 Isom torsor 有 C 点，因此群在标准表示上共轭。第3节给 convolution 群 GL_(N₀)，故原 C_+ 的 PV 群就是 GL_(N₀)。按 A_+^T、右行 period、dual 的一致规范，转置/dual 的选择不改变这个 GL 结论。

原矩阵定义于 K(n)，本结果对其给定 complex embedding 后的 C(n) 几何差分群成立；不靠 critical-root splitting field 里未经下降的 Ore 算子。若以后构造某个实际 filter，仍须另证其在 K(n) 上或执行共轭 LCLM 并重验 target survival。

这里没有将具体 meromorphic period 列、整数 tail 序列或 triangle lobe cycle 认作上述抽象 PV fiber。特别 ordinary×circle-dual 的 joint group、具体 tensor 求值 kernel、trace Ext 在 bad quotient 的像和最终误差非零，均不由本定理单独得到。finite-place 完整真实格也未改变。

## 7. 依赖与可复核资料

新步骤是将固定有限 tensor 的 generic base change 接入本几何对象，并给出 Mellin 商的 fullness 与 tensor 同一对象核验；一般 Tannakian、generic base change 和 Mellin 定理均为上述原文结果，不声称其为新颖一般理论。

本目录 sources 中只下载、阅读 PDF，没有执行外来源码：

- gabber_loeser1996.pdf，SHA256 b3c6fc4c73b437814e0358516961e4d7ad150f246f0aa99d2572c795d9a6d10d
- sun_generic_base_change.pdf，SHA256 2088ab527ddb44918a9508e9da70d918f15d55c056c04d63ffc9799db4784485
- Katz finite-field 原文定位见已审 FINITE_FIELD_KATZ
- LS作者稿由第4节原文链接提供，公式与第7–9页逐项核读
