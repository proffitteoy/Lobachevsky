# 普通弦／圈偶模块与 Mellin 接口：独立严格审读

2026-10-01。审读对象为本目录 `PRIMITIVE_ORDINARY_MODULE_ZH.md`，源 SHA256：

`c3b4dc0173015f1e649f0078218f585469dbe67a9c983d178c2077a642d1ec47`。

## 0. 审定结果和矩阵约定

**本文声称的两个实际 difference-module 结果通过。** 在原本原族的假设下，中央峰与其它峰分离足以证明物理圈偶模块不可约；ordinary chord 的任意非零 subquotient 的整数轨道 determinant degree 等于其 rank，因而它与该不可约圈偶模块无共同 constituent。全部 `M=2^k≥8` 满足中央峰分离。未发现需要增加“其它峰两两不同”之类假设的缺口。

须在正文终修时明确一个记号约定；这是同对象识别的说明，不是增加数学假设：

- 物理 period 采用右行约定 `E_(n+1)=E_n A_+(n)`
- 采用 Loeser–Sabbah 左模及列出的基向量列 `m=(u^k)` 时，`τm=A_+^T m`；ordinary 同样是 `C_a^T`
- 圈 dual 的左模列矩阵为 `A_+^(-1)`，与实际 `s_(n+1)^+=A_+^(-1)s_n^+` 相合
- 不可约性、共同 constituent 和 tensor 均在这一套一致的左模约定下理解；determinant、极点阶和整数轨道 degree 可照正文用未转置矩阵计算

不能把一个一般 difference 矩阵与其裸转置称作同构。作者已确认上述正是预期约定。以下审读在此统一约定下进行。

**本审定不证明 relative triangle 的完整 trace/exact sequence，也不证明具体 bad cyclic 模位于正确 kernel，更不证明 Milnor/Lobachevsky 主猜想。** 原稿 §7 的边界应完整保留。

## 1. 代数覆盖及 signed monodromy

原本原偶多项式满足 `f(X)=f̂(X²)`，其中 `f̂` 首一、degree r、具有 `0<b₁<⋯<b_r<4` 的互异实根。双覆盖

`z²=u(4−u)`

的反不变 rank-one 局部系统在0、4处的 monodromy 都是−1，在无穷远是1；其代数连接可用 `φ=u^(-1/2)(4−u)^(-1/2)` 表示。这里没有在无穷远漏一个额外−1。

置 `Ŵ=(4−u)f̂²`，degree 是 `d=2r+1`。除去全部分支值以及0、M₀后，源端只是仿射直线去掉有限多个点，仍连通。因此 degree-d 覆盖的置换 monodromy 传递。等价地，`Ŵ(U)−t` 在 `C(t)[U]` 不可约。推前反不变 rank-one 系统的 monodromy 是有符号置换矩阵，符号来自这个真实双覆盖。

导数为

`Ŵ′=f̂[−f̂+2(4−u)f̂′]`。

第二因子最高项系数为 `−(2r+1)`，degree恰为r。在每个 `(b_i,b_(i+1))`，`1≤i≤r`，对数导数从正无穷降至负无穷，且

`(log Ŵ)″=−1/(4−u)²−2Σ_j1/(u−b_j)²<0`。

故每区间恰有一个简单根；已找到r个，因此没有遗漏其它复根。`f̂` 的r个简单根对应critical value0。中央区间 `(0,b₁)` 的对数导数严格负，特别 `Ŵ′(0)≠0`。

若 `M₀=Ŵ(0)` 不等于其它r个峰值，则 `t=M₀` 的所有d个原像都是非临界点，且只有一个原像是u=0。足够小的局部回路在这个坐标产生−1，而其它坐标的提升回路均在不含0、4的普通小圆盘内，产生+1；其置换部分是恒等。因此这里确实获得**单坐标纯 sign-flip**，不是带另一 transposition 的元素。

共轭单坐标 sign-flip 时，有符号置换中的符号互相消掉，只把翻转的坐标搬到其它坐标。传递性因而给全部独立坐标反射。任何不变子空间都被投影 `(1−D_i)/2` 保持，所以是若干坐标轴之和；传递性迫使非零不变子空间为全空间。这一步严格证明不可约，不需要其余峰值互异。

## 2. middle extension 没有隐藏点支撑部分

应明确有限映射的源为

`X₀=A¹_u \ Ŵ^(-1)(0) → G_m,t`。

它仍是有限映射；源中保留u=0的rank-one middle extension，u=4和各b_j因t=0已被去掉。不能把从更小开集的任意非最小 `j_*` 延拓直接当作简单对象。

对本源对象，可以在每个目标小圆盘逐原像验证：有限映射局部形如 `t−c=s^m`，推前在穿孔圆盘上的monodromy是循环诱导表示，其不变量／余不变量与源延拓的同一局部数据相符。普通分支原像给常局部系统的最小延拓；u=0的−1 monodromy给零不变量和零余不变量。多个critical点共享一个值，只是这些局部块的直和，不产生额外skyscraper。

所以有限直接像确为所述不可约局部系统的 middle extension N。N 是简单 regular holonomic D-module。不可约性来自上一节，不是仅凭有限直接像或局部系统的名字推定。

## 3. Loeser–Sabbah 原文的实际适用内容

已逐项核读41页作者稿。一手公开版本是 [作者网页上的 det.pdf](https://perso.pages.math.cnrs.fr/users/claude.sabbah/articles/det.pdf)；作者出版目录将其明确列为41页 preprint。不能与出版版页码混用。

实际使用的是：

1. §1.2，作者稿印刷页7：`τ=t, s=−t∂_t` 的环同构，以及取全局截面的代数 Mellin 定义
2. Theorem1.2.1(1)：holonomic 对象经 `C[s]→C(s)` 局部化后成为有限秩 rational difference 模
3. Lemma1.2.2，页8–9：该局部化恰为 generic `t^s` 扭曲 de Rham 直接像，并说明位移对应乘t
4. §1.3.1–1.3.3，页11：任意 holonomic 源对象的 Aomoto 复形与其直接像的 Mellin 对象相同

这里可取光滑proper紧化 `X=P¹_u`，上述 `X₀` 是affine open，`Ŵ` 延拓为 `P¹→P¹`，源对象是所述Kummer middle extension。因此 §1.3 的实际hypotheses具备；不需要另加“全部critical values互异”、非退化Newton条件或该文后面的determinant定理。

原文给的是同对象识别及有限秩性。简单性在非零局部化后保留的论证仍须另做，正文已经提供，下节核验。

## 4. Mellin 后正是物理 rank r+1，不是更大的 period 系统

投影公式给源扭曲形式

`φ Ŵ^n du=u^(-1/2)(4−u)^(n−1/2) f̂(u)^(2n) du`。

这是已审 `E_n(i,k)` 的同一权，没有额外 `Ŵ′`、没有把n改成−n，也没有不明常数shift。位移正是乘 `Ŵ`，所以按§0约定得到同一物理contiguity模。

下面直接核 rational twisted quotient，避免仅靠“rank看起来相同”。令

`β_n=−1/(2u)−(n−1/2)/(4−u)+2n f̂′/f̂`，`∇_n=∂_u+β_n`，

`h=u(4−u)f̂`。

在0、4、各b_j的留数分别为 `−1/2, n−1/2, 2n`。在 `C(n)` 上，任意高阶pole均可由局部主部降阶，因为所需系数“留数减正整数”非零。剩余simple poles可用多项式插值规定primitive在这些点的值，一次消去。随后只剩多项式。

多项式exact项可取 `∇_n(h u^k)`。其degree为 `r+1+k`，最高项系数为 `lc(h)(dn+r+1+k)`，在 `C(n)` 中非零。因此全部多项式可降为degree≤r。

反过来，若 `∇_n R` 为degree≤r的多项式，则pole阶比较迫使R没有任何有限pole；在上述各点无simple pole又迫使h整除R。非零R=hQ的输出degree至少r+1，矛盾。所以

`[1],[u],…,[u^r]`

严格构成r+1维基。这个证明同时排除了generic rational exact quotient中隐藏的额外关系和额外维数。

拓扑核对也相符：punctures为 `0,4,b₁,…,b_r,∞` 共r+3个；generic n 时各局部monodromy非平凡，无穷远指数由 `φŴ^n∼u^(dn−1)` 给出，H⁰=0，rank-one Euler characteristic给H¹维数r+1。源在u=0的最小延拓与其meromorphic realization相同，因为−1 monodromy无不变量，故此次puncture计算没有改变N。

已审 `E_n` 的非零Dixon–Anderson determinant进一步说明这些形式在实际r+1个区间period上的矩阵非退化；contiguity降度正是原 `A_+`。因此Mellin局部化非零且确为目标物理块。

简单模块对 `C[n]\{0}` 的Ore局部化为简单或零：本局部化非零，故原简单模块的torsion kernel为0。若局部化后有非零真子模，清一个非零向量的 `C[n]` 分母给与原模非零交；交是原环子模，简单性迫使包含原模，继而包含整个局部化，矛盾。因此得到 `C(n)` 上不可约，特别在原数域的任意常数代数扩张后仍不可约。

## 5. ordinary chord 的实际degree，含降1类

前置实际弦是齐次实直线因子乘积在一条不通过原点的弦直线上的限制。不同零线只在原点相交，所以不同有限根不会碰撞，有限根均实且简单。因子y的零线不与原角弦平行。

弦方向角为 `π/2+θ/2`，`θ=2πa/M` 为原本原角。与前置稿的根角网格逐一对比：

- M奇时，对应索引 `(M+2a)/2` 非整数
- 4整除M时，对应索引 `M/4+a/2` 非整数，因为a奇
- `M=2L, L奇` 时，对应索引 `(L+a)/2` 为整数，且与L互素

最后一类恰有一条平行零线，其限制成为非零常数；没有第二条平行零线。因此实际 `e=deg g` 只在 `M≡2 mod4` 时从d降为d−1，而不是保持旧rank d−1。其ordinary rank为e−1，后续证明全部按e书写，正确覆盖降degree情形。最小 `M=6` 给e=2，也在证明范围内。

把非零leading coefficient吸入κ后，`H=κg²`、g首一。κ只对正向contiguity乘非零常数，对整数点valuation没有作用。

## 6. ordinary 逆矩阵的两个pole与determinant

`T_n^g(Q)=gQ′+(2n+1)g′Q` 是 `∇_n(gQ)`，且

`(gQ·g^(2n))′=T_n^g(Q)g^(2n)`。

对degree<e−1的P，要求 `P−T_n^g(Q)` 被g²整除，在每个根α给

`Q(α)=P(α)/[(2n+1)g′(α)]`，

`Q′(α)=[P′−g″P/g′] (α)/[(2n+2)g′(α)]`。

第二式中的系数2n+2经直接求导核准。Hermite插值唯一给degree<2e的Q；商 `(P−T_n^g(Q))/g²` 的degree≤e−2，确在同一ordinary基空间。因Q的n分母只含2n+1、2n+2，所得逆矩阵确有常数项加两个简单pole的形式，不会另生第三个n-pole或更高阶pole。

在e−1个相邻根区间取moment矩阵。Dixon–Anderson节点数e、参数均2n+1，Gamma分母是 `Γ(e(2n+1))`，故

`D_n^g=κ^(n(e−1)) Δ_g^(2n+1/2) Γ(2n+1)^e/Γ(2en+e)`。

对整数n即原稿阶乘式。其shift比率给式(3.2)，没有少一个Gamma shift，也没有额外(e−1)!。此处Δ_g是通常discriminant，即根差平方乘积。

在n=−1，分母的2e个线性因子中只有 `j=e+1` 为零，分子有e重零，因此 `ord_(−1)det C_a=e−1`。逆矩阵每项至多simple pole，而determinant恰有pole e−1阶，所以该simple-pole留数矩阵满rank e−1；否则det最高pole阶达不到e−1。因此

`C_a(n)=(n+1)U(n)`，其中U在−1处regular且可逆。

其余整数点也无奇点：逆矩阵除了−1/2、−1没有pole；determinant的其余零／pole均非整数，因为其分母零处在 `−3/2<n≤−1/2`，唯一整数为−1。故 `C_a/(n+1)` 及逆在整个整数轨道regular、可逆。这个论证同时控制矩阵和逆；仅determinant非零本身不够。

## 7. 任意subquotient的整数轨道degree

定义 `ι_Z(B)=Σ_(j∈Z)ord_j det B`。rational gauge造成的变动是相邻整数点valuation之差，有限支撑求和为零。短exact sequence取适配基变成block triangular，给可加性。

稳定轨道引理的证明正确，可以补足如下局部格细节。令 `O_j=C[n]_(n−j)`，原自然格为 `O_j^h`。shift把相邻点的局部环相互识别；B和B逆在整数点为unit，故给相邻ambient格的同构。对不变子空间W，交格 `W∩O_j^h` 已经饱和：若非零局部标量乘v属于W，则v属于W。因O_j是DVR，这个交格及ambient商格均free，且相邻同构同时保持它们。

给W或商固定一个rational全局基，其与上述局部格的volume valuation只有有限多个j非零；原因是该有限组rational基向量及其某个非零maximal minor只有有限零／pole。诱导difference矩阵的determinant valuation正是相邻volume valuation之差，沿全部整数求和为0。对子空间和商依次操作，即覆盖所有subquotients。

对 `B=C_a/(n+1)` 应用该引理。rank-one twist在subquotient中仍同样分离，所以C_a的每个rank-h subquotient的degree为

`0+h·ι_Z(n+1)=h`。

因此原稿(4.2)是逐subquotient结论，绝不是仅凭总determinant/rank的平均值作推断。

## 8. 圈degree、tensor判据与2幂范围

物理偶determinant的分子在n=−1有r+1重零。分母显式因子n+1贡献一重，另在 `j=r+1` 的 `dn+r+j` 贡献一重。其余分母零都严格介于−3/2和−1/2，无其它整数。因此

`ι_Z(C_+)=r−1`，而 `rank(C_+)=r+1`。

在中央峰条件下C_+不可约；若ordinary与它有共同simple constituent，该因子就是C_+，必须同时满足degree=rank，与上式相差2，矛盾。此证明不依赖峰值渐近谱相异，也不以总rank较小作替代。

tensor结论也成立。过C(n)为有限个所涉difference模取共同Picard–Vessiot群G。G的unipotent radical在每个不可约表示上平凡，故两个不可约因子的tensor经过characteristic-zero reductive quotient而半单。于是 `S⊗C_+^∨` 含平凡composition factor当且仅当 `Hom_G(C_+,S)≠0`，即S与C_+同构。对ordinary的composition series逐项tensor，即得所称无平凡constituent。它不要求ordinary本身半单。

对 `M=2^k≥8`，`R=2^(k−2)` 为偶数，`f=2T_R(X/2)` 首一，且

`W(2cosφ)=16 sin²φ cos²(Rφ)`。

φ=π/2给16；其余φ∈(0,π)有sin²φ<1，而cos²≤1，故严格小于16。这证明中央峰唯一，无需有限M扫描。结合上面的critical点全数证明，也没有漏掉一个复critical value恰等于16的可能性。

前置q-residue商的已审排除与这里的ordinary kernel排除可沿exact sequence相加，故弦forcing与圈dual的tensor确无平凡constituent。此处结论仅及弦forcing。

## 9. 精确核算附件及保留的最后障碍

另用SymPy有理函数域作过以下独立exact reduction验证：

- M=8的真实圈基 `[1,u]` 给 `det A_+=128(2n+1)²/[3(3n+2)(3n+4)]`，整数轨道degree为0，与r−1=0一致
- ordinary roots `(0,1)`、`(0,1,3)`、`(0,1,2,4)`，即e=2、3、4，全部核准一般determinant式及 `C_a/(n+1)` 在−1的可逆性

这些只作计算sanity check；一般证明是上述各节，绝不以样本替代无限范围结论。

最终剩余问题仍是原稿§7列出的具体同对象接口：relative cohomology／solution的对偶方向、trace/residue是真实difference morphism、实际off-diagonal cyclic闭包是否全在kernel，以及径向accumulator extension中period项的位置。不可约性只控制 `End(C_+)` 的平凡因子重数，不能自动定位具体cycle或消除extension。即使这一接口以后补齐，有限处分母与所有原域嵌入的净量、最终误差非零仍各需独立证明。

**审定结论：在本审读§0明确的统一矩阵约定下，两项module结构结果通过；任何完整bad谱可分离或主猜想已证的升级均不在此次审定范围。**
