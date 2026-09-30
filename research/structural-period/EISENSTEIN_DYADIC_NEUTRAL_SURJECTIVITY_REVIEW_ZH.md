# 有限 dyadic 可填集合的 neutral 满射：独立审稿

相关：[一般zero-cusp条件](EISENSTEIN_GENERAL_ZERO_CUSP_CRITERION_ZH.md)、[dyadic中性满射](EISENSTEIN_DYADIC_NEUTRAL_SURJECTIVITY_ZH.md)、[真实曲面与全共轭账本](EISENSTEIN_DYADIC_SURFACE_LEDGER_ZH.md)。单一关系的合法运输及逐嵌入cusp条件仍须保留。

2026-09-30。全文终审通过。半区间网格的奇周期反射说明已修正并读回。最终源 SHA256：`208a73e42b7b78a19f6afc233eaa8b89b51249098f4c8a7285277c0a2907c8e6`。源 [EISENSTEIN_DYADIC_NEUTRAL_SURJECTIVITY_ZH.md](EISENSTEIN_DYADIC_NEUTRAL_SURJECTIVITY_ZH.md)。

## 1. 实际评估与独立行计数

偶 dilation 把 cusp a/2^h 约化到 a/2^{h-1}，局部变量变成2ε。因此 pole确带1/2，而常数 R不带1/2；稿中两条评估函数正确。h=1时整数 cusp的pole为0、R为0。每层pole与numerator无关，只能列一行；R的 a↦−a 反对称去重后有2^{h-2}行，总数 E=H+2^{H-1}−1正确。

所有新增 U 的 η恒为0，所以线性方程的目标是原方向的完整P/R向量；原η的系数严格保留为1。

## 2. Jump矩阵的符号与全参数可逆性

P的B₃ cubic项在两个尺度精确抵消，留下C¹的分段二次函数。R的二次项抵消，留下连续分段一次函数。在最高层奇knot k/c：

- r的一阶jump为4(−1)^k B̄₁(a⁻¹k/c)，所以 lower−r 的jump为+4B̄₁(a⁻¹k/c)
- p的二阶jump为+4/c，所以 lower/2−p 的jump为−4/c

这些符号均已独立复算。

R最高层矩阵在单位群的奇函数空间上为乘法卷积，其全部特征值为非零规范因子乘 −L(0,χ)。已直接核读 [DLMF §25.15](https://dlmf.nist.gov/25.15)：有限Hurwitz式、imprimitive Euler因子、primitive functional equation和L(1,χ)非消失，分别见25.15.3、4、5、9。奇字符的primitive conductor为至少4的2幂，提升到更高2幂没有新增素因子，所以不会出现imprimitive Euler零因子。functional equation在s=1给L(0,χ*)为非零Gauss因子乘L(1,χ̄*)，故全部谱非零。

最高层jump先消去全部R系数；P是C¹，不会干扰这一步。随后用P的最高层二阶jump归纳，消去全部P系数。没有使用待证的L(2)独立性。

## 3. 半区间网格与满射

所有P/R行都是奇的1周期函数。网格只覆盖0<x<1/2，应先在这个半区间的每个dyadic小区间利用至少三个内部点，再用奇周期反射得到另一半的恒等式。这样也允许最后h=1时检查x=1/2的端点jump；不能字面上说原网格已覆盖整个(0,1)。

补足这一说明后，任一在网格消失的行组合在每段恒零，再由jump独立性知系数全部为零。因此有限有理矩阵满行秩，对任何原有理方向都有精确特解。这是全参数构造，不是有限H扫描。

## 4. 共同核中的两个非零要求

q首项映射的像是Q(ζ_L)的反共轭子空间，维数恰φ(L)/2。该数大于E，故q首项不可能在整个ker𝓐上消失。

coordinate λ₁也不是row组合：假如某个分段二次行组合在网格上等于第一coordinate的delta，它在首个小区间的0、2/L、3/L有三个零，但在1/L非零，矛盾。0处的零来自全部行的奇周期性，确实可作为多项式延拓的零点。

两种坏集合都是共同kernel中的真有理线性子空间。用两条已检出的kernel向量及至多三个有理组合，能得到同时具有非零q首项和非零第一coordinate的方向。再对任一特解作ρ∈{0,1,2}的选择，最多排除两个值，严格保证最终两个非零条件。这里使用证明支持的有限选择，不是generic假设。

共同root-order2L的root₁系数为2λ₁，原root和未dilate项只占偶指标，故目标primitive jet为4iλ₁δ^{1/(2L)}，未被最终操作杀掉。原η仍系数1。

## 5. 成本及未完成范围

字段Q(ζ_L)、安全principal level8L、显示共同分母率1均正确；root2L只是distribution展开记法，不能据此误增Taylor字段，也不能冒称稀疏1/2率。

任意固定H可构造一份对应forcing，但H变化时forcing与level都改变。没有证明一份固定函数在全部dyadic cusps正则；更没有由局部可填条件推出全finite-index群的scalar单值性。实际parabolic群、所有其余cusps、全共轭和能量必须另行核定。

最终裁决：半区间反射已补明，满射、原单一period保留与两个非零条件全部成立。
