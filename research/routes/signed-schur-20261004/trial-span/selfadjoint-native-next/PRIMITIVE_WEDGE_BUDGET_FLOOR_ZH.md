# Native 全部 primitive wedge 的可提取指数上界与明确clearer的成本底线

2026-10-04。本文限制一种明确的算术路线：保持当前native内部有理空间、当前top C_k与bottom ell_k，以及已证第一F层和plus反射双层，只通过把多项式列格换成更完整的整格来改善。结论是这条路线即使做到完全饱和，其已写出的整数clearer仍有至少(294+4pi)k²的Norm费用。

这不是最终最小den(b)的下界，不排除真正moment矩阵的Γ/Δ共同理想、新的行clearer、其它prime层或不同trial。它提供的是停止继续以whole-wedge小区段填平11.82836缺口的严格范围。

## 1. 完整原多项式格的一个整数 axis minor

沿用alpha1/6的新族，两sector分别N=2K，K=k、k−1。原raw trial P_(K,j)先乘安全2/3整数clearer c_(K,j)，得到真正整数多项式列。记其格为E_raw，完整同一有理eigenspace中的整数格为E_sat。

Y=0后，原列精确为

`c_(K,j) phi_m P_(2j)(X)`，
`m=2(K−j)`，`phi_m=(1/6)_m/m!`。

取even-X系数形成三角整数矩阵，对角是

`c_(K,j) phi_m d_j^L`，`d_j^L=binom(4j,2j)/4^j`。

所以该sector的整个eigenlattice指数整除非零整数

`A_K=∏_(j=0)^K c_(K,j) phi_m d_j^L`。                         (1)

不是以各列content代替whole index；(1)由一个满阶整数minor直接控制整个饱和指数。Minus乘primitive A1=X²−Y²不改变该指数。

已证clearer之和是 `Σ_all logc=2log(24sqrt3)k²+O(klogk)`。固定alpha的phi_m实大小仅为多项式，所以Σlogphi_m=O(klogk)。中央binomial给

`Σ_all log d_j^L=2log2·k²+O(klogk)`。

故两sector合并

`log(A_k A_(k−1))=2log(48sqrt3)k²+O(klogk)`。                  (2)

## 2. 从eigenlattice到实际correction只多次二次指数

把原生PDE乘6，得到全Z系数operator

`6A_alpha=6D_(alpha,X)+6D_(alpha,Y)+L_N(X+Y)`，
`L_N=6lambda=N(6N+7)∈Z`。

Plus对边界B=b0+Σb_j(X^(2j)+Y^(2j))，mixed系数直接恢复L_N b_j，X系数为L_N b0+14b1。因此整数恢复矩阵det=L_N^(K+1)。

Minus先以首一A1作整数除法；其axis恢复式为

`S=L_N h0+14(h0−h0(0))/X²`。

这在全部even coefficients上是对角L_N的整数三角矩阵，同样det=L_N^(K+1)。

令Phi(P)=B(P)−P（minus使用实际A1P的边界再除A1）。对实际correction的整数饱和格G_sat，映射g→其边界坐标modZ的kernel恰为Phi(E_sat)，且像嵌入C^−1Z^(K+1)/Z^(K+1)。所以

`[G_sat:Phi(E_sat)]≤|L_N|^(K+1)`。                            (3)

这个全局论证包括2、3：已经把PDE乘6，不偷偷将alpha当成Z上的unit。

最后plus/minus的完整整数拼接最多多2^s：对任意整g，g±g^swap为各sector整向量，所以商被2杀，秩至多s。结合(1)(3)，当前完整内部原格Lambda在其有理span中的饱和指数I_sat满足

`I_sat≤2^s A_k A_(k−1) [L_(2k)]^(k+1)[L_(2k−2)]^k`，

从而

`log I_sat≤2log(48sqrt3)k²+O(klogk)`。                         (4)

这是整个primitive index的上界，不仅是目前已提取scalar或反射pair之和。对任意中间整数列格，index I≤I_sat。

全部因子的prime支持至多12k+7：c仅含2、3，phi分子的progression项≤12k，d_j^L的binomial参数≤4k，L_N的最大prime因子≤12k+7。这也保证所有p>18k的既有高带证书在完全饱和后仍以unit换基保留。

由于所有内部多项式系数原本在Q中，整数coefficient矩阵可作Z上的Smith变换。张量到O_K后，完整多项式饱和格恰为Z饱和格的base extension；不会凭增加K系数再获得未计的整格指数。因此上述I界也控制本问题O_K整数多项式格的相应Norm指数。

还有一个独立于原行clearer的直接推论：对任何完整primitive整数内部基，其真实Gram D_sat满足

`log|Norm detD_sat|≥[2CJ−16log2]k²+O_q(klogk)`
`                        =4pi k²+O_q(klogk)`。

这里也只约束实际内部Gram的Arch Norm，不等同b的denominator。

## 3. 对当前明确完整clearer的真正下界

设从原整列取任一中间整数格，index为I。它不改变辅助数b，而实际内部determinant精确除I²；数域Norm除I^4。原C_k、ell_k仍清这个新整数多项式基的全部moments。

令F_tot包含已证原第一F及native plus新增层，总rational logarithmic rate为

`log F_tot=9k²+o(k²)`。

因I的prime支持低于高带，F_tot与此格指数没有重复支付。对应的非零完整整数clearer是

`A_clear=C_k det(ell_k D_int)/[I² F_tot]∈O_K`。                (5)

利用实际raw D的已证精确Arch率、精确列缩放及(4)，得到

`log|Norm A_clear|`
`=2logC_k+2slogell_k+log|Norm D_raw|+4Σlogc−4logI−2logF_tot`
`≥[312+(2CJ−8log2)+8log(24sqrt3)−8log(48sqrt3)−18]k²+o_q(k²)`
`=(294+4pi)k²+o_q(k²)`
`=306.5663706143592…k²+o_q(k²)`。                             (6)

特别，所有已有scalar及whole-wedge区段都必须作为I的组成部分计入，不能在(6)之外重复减去。任意进一步多项式格饱和也不能把这个明确clearer的费用降到CJ。

### 3.1 一个不依赖C、ell粗选法的内部numerator门槛

对完整primitive内部Gram写其主分式理想为 `(detD_sat)=a/b`，a、b互素且整。由第2节真实Norm下界与乘积公式，

`log N(a)=log|Norm detD_sat|+log N(b)≥4pi k²+O_q(klogk)`。

因此只要仍把整个内部determinant numerator理想a计入辅助数分母，其本身就已超过CJ；即使其它clearer费用全部消掉，也至少还需要在a与真正完整分子之间找到

`(4pi−CJ)k²=(2pi−8log2)k²≈0.73800786 k²`

的真实共同理想质量。这个门槛不依赖本节312或294的粗行费用。但它依旧不是den(b)的下界，因为目标正是允许完整分子与a共同约消。它说明下一实质输入必须进入实际moment矩阵的共同理想，不能仅由更完整的多项式格饱和代替。

## 4. 精确范围和仍可改变的结构

(6)约束的是当前C、ell、F_tot与同一内部空间所定义的非零代数整数clearer的Norm大小。它没有说den(b)等于这个整数的主理想；完整Z仍可能与它发生其它共同约消。

因此可继续产生实质收益的对象是：实际moment整数block的联合理想、低prime上的原Schur配对、更多全阶source抵扣、或更紧的真实行/列整化。单纯继续补whole-wedge prime子区段，即使最后补到完整primitive格，也无法跨越(6)给出的费用门槛。
