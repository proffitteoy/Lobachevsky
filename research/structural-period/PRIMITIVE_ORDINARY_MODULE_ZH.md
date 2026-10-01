# 普通弦与物理圈的 constituent 障碍：中央单峰准则及全部 2 幂导子

2026-10-01。独立续稿，已通过独立审读，见 [PRIMITIVE_ORDINARY_MODULE_REVIEW_ZH.md](PRIMITIVE_ORDINARY_MODULE_REVIEW_ZH.md)。本文只证明 relative triangle 分析的前两步：圈偶 difference 模不可约，以及 ordinary chord 与它没有共同 constituent。没有把总 residue 为零升级成完整坏 cyclic 模的核条件；radial extension 的 exact sequence/对偶方向仍待另证。

## 0. 对象和结论

f(X)=f̂(X²)，R=2r≥2，d=2r+1，Ŵ(u)=(4−u)f̂(u)²。物理圈的 rank r+1 contiguity 模记 C_+。精确约定是：右行 period 满足 E_(n+1)=E_n A_+(n)；Loeser–Sabbah 左模列基 m=(u^k) 满足 τm=A_+(n)^T m，故其 dual 列矩阵为 A_+(n)^−1，与实际 s_n 递推一致。ordinary chord 同样以 C_a(n)^T 作左模矩阵。以下 determinant、轨道 degree 和极限谱用未转置 A_+、C_a 计算，数值不变；不可约与共同 constituent 比较均按这套一致左模约定，不把任意矩阵裸转置当作模同构。圈中央峰为 M₀=Ŵ(0)>0，另外 r 个峰为 M₁,…,M_r。

中央单峰条件指

M₀ 不等于任何 M_i（1≤i≤r）。 (U)

在 (U) 下：

1. C_+ 在 C(n) 上不可约，因而在原 K(n) 上绝对不可约
2. 对每个原本原角，同一 ordinary chord 模 C_a 的任何非零 constituent，其整数 shift 轨道 determinant degree 等于其 rank；但 C_+ 的该 degree 为 r−1，而 rank为r+1。因此 C_a 与 C_+ 没有共同 constituent
3. 所以 C_a⊗C_+^∨ 不含平凡 constituent。结合已审 q-pole 排除，整个弦 forcing 模均无平凡 constituent

所有 M=2^k、k≥3 满足 (U)，所以这是一个真实无限导子族的结构结论。它尚不推出完整 primitive 坏谱可被保留 period 的算子消去：最后还需要把原 radial extension、circle residue、具体 cycle 的 n-shift 闭包严格对齐。

## 1. 中央单峰给符号置换局部系统不可约

取有理曲线的双覆盖 z²=u(4−u)。其反不变 rank1 局部系统 L 在 u=0、4 的局部 monodromy为−1，其余普通点为1。沿多项式映射 t=Ŵ(u) 推前，在避开有限 branch 集合的 t 平面上得到 rank d 局部系统。

可在普通 t 上按 d 个 u 逆分支选基；解析延拓矩阵是有符号置换矩阵。底层置换作用传递，因为多项式覆盖 Ŵ(u)=t 连通（Ŵ(U)−t 在 C(t)[U] 不可约）。

Ŵ′=f̂[−f̂+2(4−u)f̂′]。其非零 critical values 恰为 M₁,…,M_r：f̂ 的根给 critical value0，另一个 degree r 因子在各 (b_i,b_(i+1))、1≤i≤r，有唯一简单根，来自已审 log Ŵ 的严格凹性。没有其它复 critical点可漏计，因为次数已耗尽。

u=0 本身不是 Ŵ 的 critical点，且

(log Ŵ)′(0)=−1/4−2Σ_j1/b_j<0。

在 (U) 下，t=M₀ 的 d 个逆分支全部 unramified；其中恰一个经过 u=0，因而该处局部 monodromy是一个坐标的纯 sign-flip，所有其它坐标不变。用传递的有符号置换群共轭，得到每个坐标的独立 sign-flip。

若一个非零复子空间在全 monodromy下不变，它在所有独立 sign-flip下不变，故是若干坐标轴之和；底层置换传递又迫使这些坐标轴是全部。因此推前局部系统不可约。

这不要求其它 M_i彼此不同；只要求中央M₀与其余值分离。也没有从不同实指数直接推差分模块独立。

## 2. 从同一圈积分到 Mellin 后的不可约模

在 t≠0 上取上述推前局部系统的 middle extension，记 N。它是简单的 holonomic D-module：这是不可约局部系统的唯一无点支撑 submodule/quotient 的延拓。

这里 N 确为源 rank1 Kummer系统沿有限 Ŵ 的直接像，而无额外点支撑成分。可在每个分支值的局部圆盘逐有限逆像核验：有限覆盖的局部延拓取对应 monodromy 的不变量/余不变量，恰等于推前局部系统的 middle extension；源端点0、4的−1 monodromy没有多余不变量。不是把一个任意非最小 scalar 方程直接称为简单模块。

Loeser–Sabbah, Equations aux différences finies et déterminants d’intégrales de fonctions multiformes（作者41页稿），§1.2第7–9页 Theorem1.2.1、Lemma1.2.2，将代数 Mellin定义为环同构 t↔S、−t∂_t↔n，随后对 C[n] 局部化。§1.3把同一变换识别为乘法扭曲的 Aomoto/de Rham复形。本文只用这一同对象识别，不使用其 determinant 公式替代已审 Dixon式。

源端 Mellin twisted de Rham 为

u^(−1/2)(4−u)^(n−1/2)f̂(u)^(2n) du。

其 exact quotient正是已审 E_n 的圈偶 contiguity空间。generic n 下所有有限 punctures0、4、b_j及无穷远均非平凡 monodromy，H⁰为0；r+3个 punctures 的 rank1 Euler characteristic给 H¹ dimension r+1。原 u^k（0≤k≤r）基的独立/生成也由已审圈降度与非零 determinant核准。因此 Mellin局部化非零，且准确给 C_+，没有换成更大的 period系统。

简单模块在这个 Ore局部化后仍为简单或0：任何局部化后的非零 proper submodule与原简单模块相交，清 C[n] 分母可得非零 proper submodule，矛盾。此处不是0，故 C_+不可约。

所有步骤可先在 C完成绝对不可约性，再回原K；没有为了构造合法滤波而免费扩大系数域。

## 3. 普通弦的逆 contiguity 及两个完整 pole

把实际弦写为 H(v)=κ g(v)²，其中 g首一、degree e≥2、全部根实且简单，κ∈K×。e=d，或 M≡2 mod4时e=d−1。先去掉不影响 n-pole 的非零常数κ。

ordinary chord 的 twisted算子为∇_n=∂+2n g′/g；可用多项式 degree<e−1为基，其 exact算子是

T_n^g(Q)=gQ′+(2n+1)g′Q，

因为 (gQ·g^(2n))′=T_n^g(Q)g^(2n)。正向 contiguity C_a(n)由乘 g²后模 T_n^g 降度得到。

完全同于已审两极点 CRT，在 g 每个根α指定

Q(α)=P(α)/[(2n+1)g′(α)]，
Q′(α)=[P′−g″P/g′] (α)/[(2n+2)g′(α)]。

这唯一决定 degree<2e 的Q。由(P−T_n^gQ)/g²构造逆矩阵，得到

C_a(n)^(−1)=B∞^g+U_g/(2n+1)+V_g/(2n+2)。 (3.1)

κ只给整体非零标量，不改变下述 pole/zero。

为核 V_g可逆，取 g 的 e−1 个相邻根区间的 moment determinant。Dixon–Anderson参数全为2n+1，故（常数Δ_g^(1/2)不影响比率）

D_n^g=κ^(n(e−1)) Δ_g^(2n+1/2) ((2n)!)^e/(2en+e−1)!。

所以

det C_a(n)=κ^(e−1)Δ_g²[(2n+1)(2n+2)]^e /
 ∏_(j=1)^(2e)(2en+e−1+j)。 (3.2)

在 n=−1，分母恰一个简单零，分子e重零，所以det逆矩阵有pole e−1阶。由于(3.1)每项至多简单pole，V_g必须满rank e−1。于是 C_a(n)在−1恰为(n+1)乘可逆解析矩阵。

(3.1)和(3.2)还说明 C_a(n)/(n+1) 及其逆在每个整数 n=j 都 regular、可逆：唯一整数奇点−1已完全消去，(3.2)其余零/pole均非整数。

## 4. 整数 shift 轨道 degree 是 subquotient 障碍

对原域 rational difference矩阵 B(n)，定义

ι_Z(B)=Σ_(j∈Z) ord_(n=j)det B(n)。 (4.1)

只有有限项非零。有理 gauge B↦G(n+1)BG(n)^(−1)不改变它，因为ord detG的整数轨道和 telescopes。它对短 exact sequences可加。

**稳定轨道引理。** 如果 B(n)和B(n)^(−1)在所有整数点regular，则每个 subquotient的ι_Z都为0。

证明：在整数j处取原自由局部格，与 invariant子空间相交并取饱和。B给相邻整数局部格的同构；子格及商格同样如此。若以某个全局rational基表示这些局部格，其体积valuation只在有限多个j非零，而相邻变换determinant的ord正是这些体积之差；对j求和为0。对子商重复即得。

由于 C_a/(n+1)满足该引理，C_a每个 rank h 的非零 subquotient均有

ι_Z=h。 (4.2)

这是每个 constituent的限制，不仅是完整 determinant的一个平均值。

## 5. 与物理圈的指数差2

已审偶 determinant比率给

det A_+(n)=B²C³Δ̂²[(2n+1)(2n+2)]^(r+1) /
 [(n+1)∏_(j=1)^d(dn+r+j)]。

其唯一整数零/pole在n=−1：分子r+1重零，分母两个简单零。因此

ι_Z(C_+)=r−1，rank C_+=r+1。 (5.1)

在(U)下 C_+不可约。若它是 ordinary chord 的 constituent，则(4.2)要求ι_Z=r+1，与(5.1)矛盾。所以无共同 constituent。

在 characteristic0 difference模的有限生成 tensor范畴中，可取共同 Picard–Vessiot群。其 irreducible因子上的 unipotent radical作用平凡；在 reductive quotient上 tensor为半单。因此 C_a⊗C_+^∨的平凡 composition factor只能来自 C_a的一份与不可约C_+同构的因子。上一段已排除，故不存在。

结合已审 rank2 q-residue quotient排除，整个弦forcing模（ordinary kernel加q quotient）与圈dual配对后都无平凡 constituent。这一断言只覆盖弦状态，不覆盖先前的 radial accumulator extension。

## 6. 全部 2 幂导子满足中央单峰条件

取 M=2^k、k≥3，则 R=2^(k−2)为偶数，f(X)=2T_R(X/2)。所以

W(2cosφ)=16 sin²φ cos²(Rφ)。

在φ=π/2，R偶，值为16。其它φ∈(0,π)有sin²φ<1，因此W<16。故中央峰16严格独有，满足(U)。该证明对所有k成立，不以有限导子扫描代替。

因此 §§1–5 给全部 M=2^k≥8 的实际 ordinary chord/circle constituent排除。在其它M，只要独立证明(U)，同一结论也适用；本文未对全部本原 f_M 的(U)做无证推广。

## 7. 尚未完成的最后一步

原三角形行满足 V_(n+1)=V_n A_++C_n，而J=V_n s_n^+。因此完整relative对象还包含 homogeneous circle 部分和径向1/(1−r²)造成的accumulator extension。它与圈dual配对后出现End(C_+)；不可约性只说明其平凡trace因子的重数为1，不能单凭此识别具体off-diagonal积分的全部n-shift闭包。

要把本稿升级为实际坏谱可分离，必须另行给出：relative cohomology与solution对偶的 exact sequence方向；τ或归一化1在其中的位置；circle-residue是否为该具体原域difference模的真实morphism；所选off-diagonal总residue为0是否在完整cyclic闭包上仍成立。本文没有代替这项核验，也未把period系数存活当作过滤误差非零。

即使后续通过，固定阶过滤仍受到已审大M显示预算障碍；真正有限处最小理想和同对象全部嵌入净量仍须独立完成。
