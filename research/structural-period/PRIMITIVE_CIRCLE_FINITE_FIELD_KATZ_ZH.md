# 圈偶模的有限域convolution群：Kummer twist后的Katz入口

2026-10-01。独立续稿，已通过独立审读，见 [PRIMITIVE_CIRCLE_FINITE_FIELD_KATZ_REVIEW_ZH.md](PRIMITIVE_CIRCLE_FINITE_FIELD_KATZ_REVIEW_ZH.md)。本稿只涉及良好有限域纤维的ℓ-adic convolution Tannakian群；不把它直接等同原C(n) difference-Galois群，也不由复杂绝对值等分布推modp不消失。

## 1. 对象与有限域定理

沿用f(X)=f̂(X²)，R=2r，d=2r+1，Ŵ(u)=(4−u)f̂(u)²，全部根0<b₁<⋯<b_r<4。假定中央值M₀=Ŵ(0)与其它r个非零critical values都不同。全部M=2^k≥8已证明满足此条件。

在u线上取二阶Kummer局部系统L，其形式对应1/√(u(4−u))，沿t=Ŵ(u)有限推前并作middle extension，得rank d局部系统F及perverse对象N=F(1/2)[1]。在特征p避开有限固定坏集合、并取足够大有限域以定义全部所需系数和character后，结论是

G_geom,N=G_arith,N=GL(r+1)。 (1.1)

下面列出逐项证明入口；它是一套固定M、所有良好p的论证，不是有限p扫描。

## 2. 有限域irreducibility与无乘法平移稳定

避开2、d、f̂和Ŵ的相关discriminant/resultant，使根不碰撞、中央纤维unramified。与已审char0证明相同，F的monodromy为有符号置换；底层degree d polynomial cover连通，所以传递；在M₀只有经过u=0的一支有−1 monodromy，给纯坐标sign-flip。共轭得到每个独立sign-flip，故F几何不可约。该论证在奇characteristic中直接成立，不依赖未证的generic Galois群稳定。

G_m上的singular support在char0是有限非空正实集合S，由中央值和其它非零critical values组成。若zS=S，则z为正实且为根单位，故z=1。此无平移稳定性可spread到除有限多个素数以外：对S的每个非恒等置换，取候选z由一对元素之比确定；保持其它元素给有限个代数等式。char0中至少一式非零，排去这些非零代数数的norm素因子后，modp也不可能出现该置换。点碰撞同样排除。

所以良好有限域上的N不与任何非平凡乘法translate同构。

源L具有有限单值群，选其标准有限阶算术结构后pure weight0。有限映射pushforward及middle extension保持此纯性，故F是pure weight0；非空非零singular support排除F为Kummer sheaf。选定有限域基数的一个ℓ-adic平方根给half Tate twist，N=F(1/2)[1]于是pure weight0，满足Katz使用的规范。

## 3. 0与∞的全部局部特征

在t=0，Ŵ的每个f̂根为double且源L在那里regular，给一个swap的±1；u=4为simple根而源L的monodromy为−1。于是

F(0)≅1^[r] ⊕ (−1)^[r+1]，semisimple。 (3.1)

在∞，源L的monodromy为1，polynomial map完全ramified degree d，故

F(∞)的特征值为全部d次单位根，各一次。 (3.2)

取一个非平凡order d Kummer character χ（d奇，故χ≠±1）。扭曲F⊗Lχ后，旧0处没有unipotent部分；旧∞处恰有一个特征值1，其Jordan块大小1。再用t↦1/t交换两端，即满足“一端单一Unip(1)，另一端无unipotent”的局部条件。

非零finite critical每点的drop贡献按相应simple swap计，central贡献1，总Euler characteristic为r+1；若其它critical values合并，把各独立swap的drop相加，仍为r。因此N的convolution维数是r+1。

Kummer twist与乘法inversion都是convolution tensor自同构：multiplicativity给twist对卷积的相容，单位δ₁保持。因此它们不改变所求Tannakian群的抽象线性表示类型。

## 4. 一手定理与确切适用范围

已下载Nicholas Katz官方作者预印本 [Convolution and Equidistribution](https://web.math.princeton.edu/~nmk/mellin329.pdf)，第81–82页Theorem17.1。该定理对不可约pure对象要求无非平凡乘法translate，并要求交换两端后F(0)_unip为单一Jordan块、F(∞)_unip=0，然后给GL(n)。本稿§2–3正是逐项对照这些假设。所读作者版本Chapter27讨论跨有限域的等分布，Chapter28为Deligne fiber functor；不把它误当一个已证明所有char0/charp convolution群稳定的定理。

以上规范和假设均已逐项列明，所以(1.1)是良好有限域纤维的严格结论。它可作为后续finite-place几何研究的输入，但不直接证明characteristic p代数系数的valuation层非零。

## 5. 没有跨过的两个桥

第一，尚未证明上述ℓ-adic convolution群与原C(n) Mellin difference模块的PV群一致。不能用有限域GL结果免费宣布原circle-dual tensor有独立GL作用，更不能据此推出具体周期tensor求值忠实。

第二，即使有复杂数值的Mellin trace等分布，也不能由trace非零推其在p-adic整格中的residue非零；ordinary/central-carry、模p² lift与原raw共同分母仍是另一套同对象账目。

本文不改变已审ordinary单lobe忠实性与trace Ext非分裂的范围；实际bad quotient是否看见该Ext类仍未证明。
