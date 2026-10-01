# CHAR0_MELLIN_BRIDGE §§4–6 独立审读

2026-10-01。源稿 SHA256：
`3578e8b2bf72fc54ee5ddecb0e62d51d6b08776a9f9bf01eac679e6a3ec64b8e`。

**结论：§§4–6 通过。** 本审只核 Mellin localization、Serre 商的 fullness/subquotients、tensor 与 dual 相容、到原 C(n) 差分 PV 群的同对象桥。§§1–3 的 finite-field 到 characteristic-zero convolution 群结论由另一份审稿负责；这里以其 char0 convolution 类和群结论为前提，不重复审定特化引理。

## 1. 实际读取的原文

1. Loeser–Sabbah, *Équations aux différences finies et déterminants d'intégrales de fonctions multiformes*，作者稿 §1.2，Theorem1.2.1 与 Lemma1.2.2，作者页码7–9。
   https://perso.pages.math.cnrs.fr/users/claude.sabbah/articles/det.pdf
2. Gabber–Loeser, *Faisceaux pervers ℓ-adiques sur un tore*，Duke83 (1996)，印刷pp528–534 的 §§3.5–3.7，以及p590 Theorems9.1–9.2；同时核p505关于 characteristic zero 的范围声明。
   https://webusers.imj-prg.fr/~francois.loeser/gabber_loeser.pdf
3. Chatzidakis–Hardouin–Singer, *On the Definitions of Difference Galois Groups*，作者稿 §2 的一般 PV 环设置、§3 开头的差分模生成类与 PV fiber functor，以及该节末 fiber functor 比较。本文只用其一般 PV/Tannakian 背景，不把其中专门的 q-difference analytic comparison 直接套成 shift 定理。
   https://singer.math.ncsu.edu/papers/Difference_Groups_Newton_Proc.pdf

只下载、阅读原文；没有执行外来代码。

## 2. 环、符号、generic de Rham 与 +1

LS原文恰以 s_i=−t_i∂_(t_i)、τ_i=t_i 给环同构。单变量有

D=C[t,t⁻¹]⟨θ⟩=C[n]⟨S,S⁻¹⟩，n=−θ，S=t，
S a(n)=a(n+1)S。

C[n] 的全部非零多项式对 S 的平移稳定，形成左右 Ore denominator set。其 localization 也是 C(n) 对 C[n] 的平坦张量，因此在 D 模类别中 exact。

LS Lemma1.2.2 并不是对某条实际积分路径忽略边界。原证明对 generic 参数 n 写出两项 algebraic de Rham complex，微分为 θ+n，右端置在 degree0。最高参数次数表明 θ+n 在多项式参数上单射；取 cokernel 将参数 n 识别为 −θ；局部化保持 exact，于是高低非零 degree 全消。Theorem1.2.1 再保证其 degree0 是有限维 C(n) 差分模。

这里是 dt/t 的代数规范。若以普通 density ρ(t)dt 写 moment，则令 a=tρ，满足相同 dt/t 规范，n=−(θ+1) 的写法与源稿相容。没有因省略 density shift 把原 Aomoto 参数改成另一族。

## 3. localization kernel 的充分必要性

Gabber–Loeser Theorem9.1 明确给 generic Mellin rank=algebraic de Rham Euler characteristic。Theorem9.2 在一维对 χ=0 的 irreducible holonomic 模给唯一可能的 Kummer 形式 D/D(θ−α)。所以原稿的引用与量词正确，不只是“已知 Kummer 被杀”这一方向。

还可给一个不依赖 Euler-characteristic 分类的直接交叉证明。若非零 simple D 模 M 被 localization 杀掉，取非零 m，其最小 n 多项式因子分解后产生一个非零 n-eigenvector e。simplicity 保证 e 生成 M，故 M 是 D/D(n−α) 的非零商。后者有 Laurent 基 S^k e（k∈Z），其 n-eigenvalues 为 α−k，两两不同；任一非零有限和可用 n 多项式投影到某个基向量，再用 S±移动，故此 Kummer 模 simple。因此该商就是 Kummer。

反之，Kummer 模中每个向量是有限个 n-eigenvectors 的和，均被某个非零多项式杀掉，localization 为0。holonomic 模的有限长度与 localization exactness 遂说明整个 kernel 恰为 Kummer simples 的有限 extensions/subquotients。

在 regular Riemann–Hilbert 类中，这正是 negligible Serre 子类；没有把一般 irregular 对象或未证明更大 kernel 混入。

## 4. Fullness 的真正 Serre roof 与 subquotient 闭包

设 ψ:Mell(M)→Mell(N) 是任意 C(n)-linear、S-equivariant morphism。取 N_tor 为 localization kernel，N_tf=N/N_tor 嵌入 Mell(N)。定义

M'={m∈M:ψ(loc(m))∈N_tf}。

这里若 M 本身有 torsion，明确使用 localization map，而不假装 M 已嵌入 Mell(M)。ψ与 n、S、S⁻¹相容，所以 M' 是 D 子模。任意 m 的像在 Mell(N) 中均可写成 a(n)⁻¹v；因此 a(n)m∈M'，M/M' 为 localization torsion。

D noetherian，M' 是 coherent holonomic 子模，regular 类对子商封闭。限制 ψ 给出真正的 D morphism M'→N_tf；M'→M 与 N→N_tf 都在 Serre 商中可逆，因此构成一个合法 roof。这证明的是 **fullness**，没有仅证明某个已给 morphism 的像 faithful。

若一个该类 morphism 的 localization 为0，其 image 位于 kernel Serre 类，所以它在商中为0，给 faithfulness。

对任意 rational difference submodule U⊂Mell(M)，取 localization map 的逆像 M_U⊂M。若 u∈U 写成 a(n)⁻¹m，则 m=a(n)u∈U，故 Mell(M_U)=U。M_U仍 holonomic regular；quotients 由 exactness 得到。源稿写 U∩M 时可按先除 torsion 或此逆像理解，数学无误。因此 essential image 对目标类别中的全部 rational difference subquotients 封闭，未留下“生成子类可能漏了某些子对象”的缺口。

## 5. tensor、diagonal shift 与 nonproper boundary

令 multiplication μ(x,y)=xy。对 **同一个** generic 参数 n，μ* t^n=x^n y^n。projection formula、direct-image composition 与 algebraic de Rham Künneth 给

Mell(μ_+(M⊠N))≅Mell(M)⊗_(C(n))Mell(N)。

两个因子的 generic de Rham complex 均集中在0次，因此右边不是隐藏的 derived tensor。这里直接在 C(n) 上对两个 generic twisted factors 作 Künneth，不先取两个独立参数再作可能出错的对角特化。

S 的动作在第一因子是乘x并平移 n，在第二因子是乘y并平移 n；外积同时乘xy，恰为 tensor difference 模的 diagonal semilinear shift。因此这是差分模同构，而非仅 vector-space 维数相等。上述同构来自 derived functor 的自然映射，保持 associativity 与 symmetry；perverse/de Rham degree 规范已在 generic H⁰ 中统一。

非 proper μ 的边界也被正确保留：GL3.6.4(ii) 说 !→* 的 cone 的 perverse cohomology 全 negligible；3.6.4(iii) 说 convolution 的非零 perverse degrees negligible；3.7.3 定义 middle convolution 为对应 quotient 代表。上一节证明这些对象恰被 localized Mellin 杀掉，所以 μ_+、! 与 *int 的像相同。这不是用无边界分部积分代替 !/* 比较。

单位 δ₁ 的 Mellin 是 C(n)e 且 Se=e。可直接以 D/D(t−1) 验证；故 tensor unit 确实对应平凡 shift。GL3.7.4–3.7.5 的 evaluation/coevaluation 映射通过 exact tensor functor 保持，dual 因而是实际差分 dual。

## 6. 原生成类、PV 群与实际 period 的边界

以上给 regular holonomic Serre 商到 rational difference 类的 exact、fully faithful tensor functor，且 image 对 subquotients 封闭。在 N 所生成的有限 tensor 类上，其目标恰为原 Mellin(N)=C_+ 所生成的完整差分类；无需声称所有 rational difference 模均由 regular 对象产生。

C(n) 对 shift n→n+1 的常数域是 C。PV 环构造给该生成类一个 C-valued fiber functor。反过来也可先将它与上述等价复合，直接给 convolution 生成类一个 C-valued fiber functor，因此不必将某个 generic Mellin value 的扩域 fiber 误当成已给的数值周期。

由一个对象及其 dual 生成的 Tannakian 群是有限型。两种 C-valued fiber functors 的 Isom torsor 非空且有限型，在代数闭 C 上有 C点；故相应群在指定标准表示上共轭。因此若 §§1–3 的 char0 convolution 群为 GL_(r+1)，同一 C_+ 的 PV 群也为 GL_(r+1)。转成相应 dual 或 period convention 不改变此 GL结论。

这只识别 **抽象原差分模**。具体 circle/triangle period、整数 tail 序列或 lobe cycle 的求值 kernel 没有因此自动消失；joint tensor 群、bad cyclic quotient 的 trace Ext、生存的原 K 滤波和全部 finite-place 格仍需另证。源稿 §6 对这些界限的限定正确。

## 7. 审定意见

本审未发现 §§4–6 的结论级缺口。无需改动显示公式；如希望进一步避免读者疑义，可把 U∩M 明写为 localization map 的逆像，或声明先除 localization torsion。这只是 source embedding 的明确化，本 review §4 已给完整证明。

该审定不替代 §§1–3 的独立核验，尤其不单独认证固定 mixed tensor 的全特化比较。两部分均通过后，源稿完整定理才可合并发布。

## 8. 最终读回与冻结

最终源 SHA256：`d29844764c3b0778dbd8d4590ede2ebcefaa325e46d5205b6b19bdaa6b445dc9`。精确恢复三处修订（首段审定状态/链接、§2.3 的 perverse 心运输说明、§4.3 的 localization 逆像说明）后，源 hash 恰回初审 `3578e8b2bf72fc54ee5ddecb0e62d51d6b08776a9f9bf01eac679e6a3ec64b8e`。

本审范围内只有 §4.3 的明确化：它与本 review §4 的逆像证明完全一致；其余 §§4–6 逐字未变。§2.3 的更新由前半部分审稿负责，不混同本审范围。最终 Mellin/PV 读回通过，本审稿冻结。
