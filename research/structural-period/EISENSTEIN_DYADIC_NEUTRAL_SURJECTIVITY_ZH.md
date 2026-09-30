# 有限dyadic zero-cusp集合：period-neutral评估矩阵的全参数满射

相关：[一般zero-cusp条件](EISENSTEIN_GENERAL_ZERO_CUSP_CRITERION_ZH.md)、[dyadic中性满射](EISENSTEIN_DYADIC_NEUTRAL_SURJECTIVITY_ZH.md)、[真实曲面与全共轭账本](EISENSTEIN_DYADIC_SURFACE_LEDGER_ZH.md)。单一关系的合法运输及逐嵌入cusp条件仍须保留。

2026-09-30。新增证明，已通过独立审定。输入为GENERAL_ZERO_CUSP_CRITERION的两条有理可填条件；没有假设其它η方向为零。

## 0. 结果与明确row space

固定M≥3、原有理方向c，以及任意整数H≥1。对全部zero cusps a/2^h（1≤h≤H、a奇），可以显式加入有限个已知distribution-zero函数 U_w=G_w(2τ)−G_w(τ)，使在原η_c=0下所有这些cusps经有限覆盖后全纯。原η的系数仍严格为1。

精确独立目标行如下：
- 每层h=1,…,H仅一个pole行P_h，因为pole不依numerator；
- R行仅h≥2、a奇且0<a<2^(h−1)。去掉a↦−a反对称重复；c=2的R恒零不列。

总行数 E=H+2^(H−1)−1。下面证明满行秩，不将重复条件冒算为自由度。

还能在这些条件的共同核中调节，保证最终q首项和一个明确primitive目标jet均非零。因此forcing不是靠‘η系数1’空口保证非零。

## 1. 全部矩阵entries是明确有理数

对x∈Q，w=e(x)，记

p_c(x)=P_c(w)/π²=2/(3c³)[8B₃({cx/2})−B₃({cx})]，c偶；p₁=0。

对c偶、(a,c)=1，记d≡a⁻¹ modc，

r_{a,c}(x)=Σ_{l=1}^{c−1}(−1)^l B̄₁(dl/c)
 [B₂({l/c+x})−B₂({l/c−x})].                         (2.1)

其中B̄₁在整数取0。等价为2Σ_l(−1)^lB̄₁(dl/c)B₂({x+l/c})。这由GENERAL有限和的离散Fourier直接给出，**不要求root-order整除c**。

U_w在c=2^h处的两个normalized评估函数为

p̃_h(x)=½p_{2^(h−1)}(x)−p_{2^h}(x)，
r̃_{h,a}(x)=r_{a,2^(h−1)}(x)−r_{a,2^h}(x)。          (2.2)

a在较低分母按模约化；r_{a,2}=r_{a,1}=0。U的η恒零，未引入新的period值。

取显式网格

L=2^(H+2)M，x_j=j/L，1≤j<L/2。

矩阵𝓐的列j就是所有独立row函数(2.2)在x_j处的值。原方向的目标向量y由同样的p、r公式得到。全部entries与y均在Q。

## 2. 为什么piecewise degree只有2

p_c的B₃立方项在两个尺度中精确相消；它是C¹的piecewise quadratic，knots在k/c。r_{a,c}是连续piecewise linear：式(2.1)中二次项相消。

所以所有(2.2)都在dyadic小区间(k/2^H,(k+1)/2^H)上是次数≤2多项式。所取网格覆盖0<x<1/2，即0≤k<2^(H−1)的各区间；每个这样的区间有4M−1个内部点，至少3个。全部row函数同时是奇的1周期函数，半区间恒等式可由x↦1−x反射到另一半；并非把一般piecewise cubic误用三个点插值。

## 3. R行的最高dyadic层jump矩阵

在c=2^h≥4的最高层奇knots x=k/c（k奇），较低分母项无jump。r̃_{h,a}的一阶导数jump为

4 B̄₁(a⁻¹k/c)。                                    (3.1)

取a、k均在odd units模±1的代表集中。这是odd函数空间上的乘法卷积矩阵。其character Fourier特征值（差一个非零固定规范因子）为

Σ_{u∈(Z/cZ)^×}χ(u)B̄₁(u/c)=−L(0,χ)，χ(−1)=−1。

全部非零：oddχ的primitive conductor是≥4的2-power；提升到更大2-power没有新的Euler因子，Dirichlet L-function本身不变。primitive odd情形由functional equation及L(1,χ̄)≠0得L(0,χ)≠0。故(3.1)在Q上可逆。

所用标准公式可逐项核于[DLMF25.15.3–5、25.15.9](https://dlmf.nist.gov/25.15)，分别是Hurwitz有限和、imprimitive Euler因子、functional equation、Dirichlet非消失。这里是L(0)/L(1)的已知非消失，不是所研究的非临界L(2)独立性。

若全部R行有线性关系，取最高非零h，观察该层奇knots的jump，(3.1)迫使该层所有系数为0；降层归纳即全为0。因此R行作为函数线性独立。

## 4. 加入P行仍独立

P行是C¹，而R行可能有一阶导数jump。任何P/R混合函数恒等式先取一阶jump，按§3逐层消掉全部R系数。

在最高c=2^h的奇knots处，p_c的二阶导数jump为4/c，故p̃_h的jump为−4/c；低层P没有这个knot。再按最高层归纳消掉全部P系数。于是E个row函数在Q上线性独立。

## 5. 显式网格满射

若这些row在网格上的某个Q线性组合为零，则对应piecewise quadratic在0<x<1/2的每个dyadic区间至少有三个内部零点，因而在这些段恒为零。利用奇性和1周期性反射到1/2<x<1，再由连续性补上knots（包括h=1所需的1/2端点）。由§§3–4知全部row系数为0。因此rank𝓐=E。

所以可用精确有理高斯消元解

𝓐λ=−y。

这是对任意M、H、c的完整矩阵构造及满射证明，不是有限参数扫描或generic-rank猜测。加入Σ_jλ_j U_{e(j/L)}后，全部P/R条件同时为0，η仍为原η_c。

## 6. 共同kernel内确保q首项及primitive root₁

列空间上的q首项映射为

Qfirst(λ)=−Σ_jλ_j(ζ_L^j−ζ_L^(−j))。

它在Q上的rank是φ(L)/2≥2^H>E。若ker𝓐⊂kerQfirst，则Qfirst会经E维商因子化，与rank矛盾。因此存在有理v∈ker𝓐，Qfirst(v)≠0。实际可取精确kernel基，按cyclotomic基检验各首系数，保证找到。

同时，coordinate λ₁不在𝓐的row space：若有row组合在网格上等于第一个coordinate的delta，则它在第一个dyadic区间于x=0、2/L、3/L为零（所有row函数在0为0），却在1/L非零；这与degree≤2矛盾。因此ker𝓐中也存在v₁≠0的方向。

两个真线性条件的坏集合是ker𝓐中的两个真Q子空间，故可用至多三个明确有理组合选择一个同时满足Qfirst(v)≠0及v₁≠0的kernel向量。对任意特解λ，加ρv后，最终q首项与λ₁各至多排除一个ρ；ρ∈{0,1,2}的精确代数选择保证二者同时非零。

所有roots按distribution展开到共同阶2L，ζ_{2L}^1的系数恰为2λ₁。原M|L，其primitive roots及未dilate的auxiliary roots都不占这个residue。因此目标的primitive jet为4iλ₁δ^(1/(2L))，非零，精确目标周期J=2L。

这给出实际非零forcing与非零q首项。显示共同分母率仍为1；没有稀疏dilation收益。

## 7. 字段、level与全局范围

Taylor字段为K=Q(ζ_L)，不是原Q(ζ_M)；新增λ仅增加一次固定有理分母。一个安全principal level为8L。代数行数、全共轭与有限处成本须按这个真实字段/level重新计算。

本构造对每个有限H改变forcing与level。它没有产生一份在所有dyadic cusps同时正则的固定函数，也没有断言其它非dyadic cusp或λ=∞ cusp都正则。故不与全局cohomology或holomorphic-modular-form维数限制冲突。

可由每个已证明的局部Puiseux周期取得相应parabolic scalar symmetry；实际surface仍需选择这些生成元、核所有cusps/ends与宽度。大量可填点不自动给足够大的conformal radius，更不自动控制CDT全能量。
