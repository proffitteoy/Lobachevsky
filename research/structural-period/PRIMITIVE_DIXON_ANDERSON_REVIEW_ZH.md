# Dixon–Anderson 原 determinant 与 Ore 接口独立审稿

同一原 moment/Ore 接口：[Dixon–Anderson](PRIMITIVE_DIXON_ANDERSON_ZH.md)、[精确可分离性](PRIMITIVE_ORE_SEPARABILITY_ZH.md)、[传递与residue](PRIMITIVE_EXACT_TRANSFER_AND_RESIDUE_ZH.md)、[显示证书边界](PRIMITIVE_FILTER_BUDGET_BOUND_ZH.md)、[通用目标模块](PRIMITIVE_UNIVERSAL_TARGET_MODULE_ZH.md)。目标系数存活与过滤误差最终非零须分别核准。

2026-09-30。审读源 PRIMITIVE_DIXON_ANDERSON_ZH.md，SHA256 `47115f2d231c0616389d25f5e64c243986aa36c8ca5d02e1301e1355dec7196d`。

结论：全文 §§0–7 数学链通过。精确 determinant、原域平方根、全部固定 shift 的有理比率及其有限处多项式成本均成立。period 是否能避开完整坏谱 annihilator 仍是明确未解的模块条件；本审稿未替代该条件。

## 1. 原定理和残数证明

独立读取 Rains, Annals 171 (2010), 印刷第175页 Theorem 2.1：有序实节点、全部正 s 参数、交错积分域与源稿完全匹配。
https://annals.math.princeton.edu/wp-content/uploads/annals-v171-n1-p03-p.pdf

残数坐标 t_j 为正且和1；反向 Stieltjes 有理函数在每个节点间严格递减，唯一简单零点给双射。Cauchy determinant 的绝对 Jacobian 为 Δ(x)/Δ(b)，遗漏最后 t_d 只是在标准单纯形选择坐标，没有额外 d!。Dirichlet 密度展开的节点差指数确为 s_j+s_k−1。参数 n=0 时端点 s=1/2 仍正且可积。

## 2. Gamma、端点和 Vandermonde 的全参数账目

原 moment determinant 逐行积分后只有一次正 Vandermonde，不是平方。其参数和为 2(R+1)n+R+1，所以 Gamma 分母是 (2(R+1)n+R)!。

两个端点配对给 4^{2n}=16^n；端点与内根配对给 V^{3n+1/2}；内根两两配对给 Δ^{2n+1/2}。Γ(n+1/2)^2 的16^{-n}恰好消去。故 (0.1)–(0.2) 的所有阶乘、π 和代数幂均正确。

直接取比给 (0.3)，无遗漏的 n+1 因子。其极限为 4V³Δ²/(R+1)^{2(R+1)}，与已审 critical resultant 的峰高乘积完全一致。Stirling 的 n 幂为 −(R+1)/2，亦与 signed saddle 的 β 一致。

## 3. 固定平方根确在原域

f 的奇偶对称给 V=f(2)²，且 f(2)>0。排序根全部属于原实圆分域 K（取负不离开 K），因此正 √Δ 是这些根差的 Vandermonde，属于 K。于是 α_M=f(2)√Δ∈K。没有为这个常数增加域次数。

de Rham 交叉核验 (3.2) 的符号也正确：d[√(4−X²)P]/dX=−𝒟(P)/√(4−X²)。因此原矩阵每列仅有一个 π 方向，加代数端点差；源稿同时保留了单个 sine 边界项未必在 K 的范围限制。

## 4. 一阶右余式与同对象有限 shift

令 H=S−r(n)。由于 τ 非零且不被任何非零零阶算子湮灭，其最小 monic annihilator 确为一阶 H。右除 L=QH+R 给 R=(Lτ)/τ，等于 (0.4) 的显式有限和。

若 R≠0，c_j=p_j τ_{n+j}/(τ_nR) 的和严格为1，故 (5.3) 保留同一 period 系数；不是只在渐近层保留。有限例外整数零点/极点可从最终序列排除。

固定 K、固定算子阶及固定有理函数系数时，取固定整基并乘所有分母多项式的范数，可以由一个固定整系数多项式的值清去所有共轭分母；其对数为 O(log n)。全部嵌入的系数大小也只有多项式尺度。最终 s 稳定后，有限 shift 只把 L_{2m} 移动固定长度；E_m 的外侧素数削层也只改变两端固定长度的窗口。故原指数预算不增加。源稿正确排除了阶数随 n 增长的情形。

## 5. 模块判据的准确范围

在 skew Laurent 域的左理想中，L_bad 为生成元时，H 右整除 L_bad 当且仅当所有左倍数都杀掉 τ；反向直接用 L_bad 自身。因此 (7.1) 成立。

系数域下降采用正规闭包中的共轭 monic 公共左倍数，仍需重新测 R≠0：该步骤可能杀掉 τ。某个非最小算子 R=0 不能推出整个坏理想包含 H。源稿均明确保留这些边界，也未从不同渐近指数推断精确模块可分离。全文可在仅更新审定状态后冻结。

## 最终状态版读回

已读回源稿 `adafeccb38ba510f1b0e9d1d477ee10d1b94445738f9211cec1bb5ad47e7334d`。仅审定状态和审稿链接更新，数学内容与上述审定相同。正文与本审稿现可冻结。
